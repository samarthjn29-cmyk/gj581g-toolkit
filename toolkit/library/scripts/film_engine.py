#!/usr/bin/env python3
"""Film engine: the chapter's edit as data, rendered shot by shot into a cache (Sam, 13 Dec 2026: "If something can
improve our workflow then use it"; from WCL-FILM chapter 7 on; rulebook D1, A2).

Why: up to chapter 6 a builder held every cut time in code (CUT = [0.0, 3.3, ...]), wrote one JPEG per frame, and a fix
meant finding the changed shots by hand (ONLY=...). A voice trim shifted every later time (mix_ch5's TM()), and on
13 Dec the chapter 6 render was lost twice to machine restarts and ran out of memory with two parts in parallel.

What it does:
  1. The approved beat sheet's plan.json IS the edit. Each row already carries id, type, lines, job, changes, layers,
     label, files, real_share. The builder adds how to draw it: "recipe" (a function name in the builder), "params",
     and optionally "at" (an anchor), "transition_in" and "sfx". No cut time is written anywhere: a shot starts at its
     first line (minus "lead", default 0.3 s) or at its "at" anchor, and ends where the next shot starts. Re-record or
     trim one line, rebuild the timeline, and every later shot moves with it.
  2. Each shot renders to its own clip, cache/clips/<key>.mp4. The key is a hash of everything that changes its pixels:
     recipe code, params, files (content), frame count, the words inside the shot (times relative to the shot), the
     transition and the shot it comes from. A shot whose key exists is never rendered again; a timing shift that leaves
     a shot's length and words alone keeps its clip.
  3. Restarts lose at most one shot: a clip is written to a temporary name, its frame count checked, then renamed.
     Rerun the same command and it carries on. --budget SEC stops before the turn ends (renders run in foreground
     chunks; background jobs die when a turn ends, 13 Dec lesson). Two processes may share one cache (shot locks), never
     more (OOM, 7 and 13 Dec).
  4. The cut is the clips joined with ffmpeg's concat demuxer (no re-encode), then the mix laid under it.
  5. META comes from the plan rows plus what each recipe reports (move, text items), with the current rulebook and
     style-sheet versions read from the rule files (D0), so plan-merge.py is not needed for engine chapters.
  6. Sound cues ("sfx" on a row, anchored to a word or a time inside the shot) resolve to cues.json in film time, so
     sounds move with the edit. The mix script reads cues.json (load_cues()) instead of hard-coded times.

Builder contract (doc_chN.py):
    import film_engine as FE
    @FE.recipe("page_markup", deps=[doc_layers])          # deps: modules/files/functions whose code also counts
    def page_markup(shot):                                 # shot.params, shot.n, shot.dur, shot.word_t("dalton")
        plate = ...                                        # build once per shot
        def render(t, d): return frame_at(plate, t, d)     # PIL image or HxWx3 uint8, 1920x1080
        return render, {"move": {...}, "text": [...]}      # extras merged into this shot's META (optional)
    @FE.transition("iris")
    def iris(A, B, u, at=(960, 540), r0=100): ...          # float arrays in, float array out
Shared helpers that are not listed in deps: bump the plan's "kit_version" (all shots re-render) or use --force IDS.

usage: film_engine.py PLAN.json --builder doc_chN.py --timeline timeline_chN.json --out RENDER_DIR [--media DIR,...] CMD
  CMD: plan      resolve times, check anchors and files, print the shot table, write RENDER_DIR/edit.resolved.json
       status    which shots are cached, missing or being rendered
       stills    STILLF=0.5,1.0 frames of each shot (cached) + RENDER_DIR/stills/sheet_NN.jpg, for the frame sheet (A5)
       render    render missing shots [--only S03,S07] [--force S03] [--budget 900]; exit 3 while shots are left
       stitch    join the clips -> RENDER_DIR/picture.mp4 [--audio mix.wav -> RENDER_DIR/cut.mp4, cut_720p.mp4]
                 [--frames: RENDER_DIR/f/%05d.jpg for the frame checks D19-D25]
       meta      write RENDER_DIR/chN_meta.json and RENDER_DIR/cues.json
       all       plan, render (within --budget), then meta, then stitch when nothing is left
"""
import argparse, hashlib, importlib.util, inspect, json, os, re, socket, subprocess, sys, time

ENGINE_V = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = os.path.join(HERE, "..", "rules")
RECIPES, TRANSITIONS = {}, {}
DRAW_KEYS = ("recipe", "params", "files", "label", "transition_in", "draw")  # row fields that change pixels


# ---------------------------------------------------------------- registry (used by builders)
def recipe(name, deps=()):
    def wrap(fn):
        RECIPES[name] = (fn, tuple(deps))
        return fn
    return wrap


def transition(name):
    def wrap(fn):
        TRANSITIONS[name] = fn
        return fn
    return wrap


@transition("black")
def _black(A, B, u, hold=0.35):
    """a black breath: out to black, hold, back in (rulebook T2: only at a big turn)"""
    a = max(0.0, 1 - u / ((1 - hold) / 2)); b = max(0.0, (u - (1 + hold) / 2) / ((1 - hold) / 2))
    return A * a if u < 0.5 else B * min(1.0, b)


@transition("dissolve")
def _dissolve(A, B, u):
    """time passing only (rulebook T2)"""
    return A + (B - A) * u


def load_cues(render_dir):
    """for mix scripts: [{"file", "t" (film s), "gain_db", "shot", ...}] from the last `meta` run"""
    return json.load(open(os.path.join(render_dir, "cues.json")))["sfx"]


# ---------------------------------------------------------------- helpers
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


def code_hash(x):
    if isinstance(x, str) and os.path.exists(x):
        return hashlib.sha256(open(x, "rb").read()).hexdigest()
    try:
        return hashlib.sha256(inspect.getsource(x).encode()).hexdigest()
    except (TypeError, OSError):
        return sha(repr(x))


class FileHashes:
    """content hashes of media files, remembered by (size, mtime) so big files are read once"""
    def __init__(self, path):
        self.path = path
        self.d = json.load(open(path)) if os.path.exists(path) else {}

    def get(self, p):
        st = os.stat(p); k = f"{os.path.abspath(p)}|{st.st_size}|{int(st.st_mtime)}"
        if k not in self.d:
            h = hashlib.sha256()
            with open(p, "rb") as f:
                for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
            self.d[k] = h.hexdigest()
        return self.d[k]

    def save(self):
        tmp = self.path + ".tmp"; json.dump(self.d, open(tmp, "w")); os.replace(tmp, self.path)


class Shot:
    """what a recipe sees. Use relative times only (shot.word_t, shot.words): absolute film times would tie the clip to
    its place in the chapter and stop it being reused when earlier lines move."""
    def __init__(self, row, i, t0, n, fps, words, size):
        self.row, self.i, self.id = row, i, row["id"]
        self.params = row.get("params", {})
        self.t0, self.n, self.fps, self.dur = t0, n, fps, n / fps
        self.words = words                       # [(word, start, end)] relative to the shot start, may be < 0 or > dur
        self.W, self.H = size

    def file(self, name):
        """the media file's path (searched in --media and the plan's folder)"""
        p = self.finder(name)
        if not p: raise FileNotFoundError(f"{self.id}: {name}")
        return p

    def word_t(self, word, nth=1, end=False, default=None):
        """time (s, from the shot start) the nth occurrence of word is spoken inside the shot"""
        k = norm(word); hits = [(a, b) for w, a, b in self.words if norm(w) == k and -0.05 <= a <= self.dur]
        if len(hits) < nth:
            if default is not None: return default
            raise KeyError(f"{self.id}: word '{word}' (#{nth}) is not spoken inside this shot")
        return hits[nth - 1][1 if end else 0]

    def words_of(self, text, t_from=0.0):
        """the time each word of text is spoken, matched in order from t_from (cards, underlines)"""
        seq = [(norm(w), a) for w, a, b in self.words if a >= t_from - 0.05]; out, j, last = [], 0, t_from
        for wd in text.split():
            k = norm(wd); hit = next((x for x in range(j, min(j + 6, len(seq))) if seq[x][0] == k), None) if k else None
            if hit is not None: last, j = seq[hit][1], hit + 1
            out.append(last)
        return out


# ---------------------------------------------------------------- the edit
class Edit:
    def __init__(self, plan_path, timeline_path, out, media=(), builder=None):
        self.plan_path, self.out = plan_path, out
        self.plan = json.load(open(plan_path))
        tl = json.load(open(timeline_path))
        p = self.plan
        self.fps = p.get("fps", 30); self.size = tuple(p.get("size", (1920, 1080)))
        self.card = float(p.get("card", 0.0)); self.lead = float(p.get("lead", 0.3)); self.tail = float(p.get("tail", 3.0))
        self.words = [(w, a + self.card, b + self.card) for w, a, b in tl["words"]]
        self.lines = {k: (a + self.card, b + self.card) for k, a, b in tl["lines"]}
        self.media = [d for d in media if d] + [os.path.dirname(os.path.abspath(plan_path))]
        self.builder = builder
        os.makedirs(os.path.join(out, "cache", "clips"), exist_ok=True)
        os.makedirs(os.path.join(out, "cache", "locks"), exist_ok=True)
        self.fh = FileHashes(os.path.join(out, "cache", "filehash.json"))
        self.errors, self.warns = [], []
        self.resolve()

    # anchors -> times -> frames
    def word_time(self, word, after=None, nth=1, end=False):
        t_from = self.lines[after][0] - 0.05 if after else 0.0
        hits = [(a, b) for w, a, b in self.words if norm(w) == norm(word) and a >= t_from]
        if len(hits) < nth: raise KeyError(f"word '{word}' (#{nth}) after {after or 'the start'} is not in the timeline")
        return hits[nth - 1][1 if end else 0]

    def anchor(self, i, row, prev_t):
        at = row.get("at")
        if at is None:
            if i == 0: return 0.0
            if not row.get("lines"): raise KeyError(f"{row['id']}: no 'lines' and no 'at' anchor")
            return self.lines[row["lines"][0]][0] - self.lead
        off = float(at.get("offset", 0.0))
        if "t" in at: return float(at["t"]) + off
        if "line" in at: return self.lines[at["line"]][1 if at.get("end") else 0] + off
        if "word" in at: return self.word_time(at["word"], at.get("after", (row.get("lines") or [None])[0]), at.get("nth", 1)) + off
        if "after_prev" in at: return prev_t + float(at["after_prev"])
        raise KeyError(f"{row['id']}: anchor {at} not understood (t / line / word / after_prev)")

    def resolve(self):
        rows = self.plan["shots"]; ts = []
        for i, r in enumerate(rows):
            try: ts.append(self.anchor(i, r, ts[-1] if ts else 0.0))
            except KeyError as e: self.errors.append(f"{r['id']}: {e}"); ts.append(ts[-1] + 3.0 if ts else 0.0)
        end_at = self.plan.get("end")
        self.end = float(end_at) if isinstance(end_at, (int, float)) else (self.words[-1][2] + self.tail if self.words else ts[-1] + 5)
        f = [round(t * self.fps) for t in ts] + [round(self.end * self.fps)]
        self.shots = []
        for i, r in enumerate(rows):
            n = f[i + 1] - f[i]
            if n < round(0.4 * self.fps): self.errors.append(f"{r['id']}: {n} frames (starts {f[i] / self.fps:.2f} s, the next at {f[i + 1] / self.fps:.2f} s): anchors out of order or too close")
            t0 = f[i] / self.fps
            # words relative to the shot's own anchor (not its frame-snapped start), in whole ms: when earlier lines move,
            # the shot's words keep identical relative times and its clip is reused (error at most half a frame)
            ms0 = round(ts[i] * 1000)
            ws = [(w, (round(a * 1000) - ms0) / 1000, (round(b * 1000) - ms0) / 1000) for w, a, b in self.words if b > t0 and a < t0 + n / self.fps]   # only words heard in the shot: neighbours moving must not re-render it
            sh = Shot(r, i, t0, max(n, 1), self.fps, ws, self.size); sh.finder = self.find; self.shots.append(sh)
        for r in rows:
            for fn in r.get("files", []):
                if r.get("recipe") and not self.find(fn): self.errors.append(f"{r['id']}: file {fn} not found in {', '.join(self.media)} (set --media)")
        self.keys = {}
        for s in self.shots: self.keys[s.id] = self.key(s)

    def find(self, fn):
        if os.path.isabs(fn): return fn if os.path.exists(fn) else None
        for d in self.media:
            p = os.path.join(d, fn)
            if os.path.exists(p): return p
        return None

    def key(self, s):
        r = s.row; name = r.get("recipe")
        fn, deps = RECIPES.get(name, (None, ()))
        files = {fn_: (self.fh.get(p) if (p := self.find(fn_)) else "missing") for fn_ in r.get("files", [])}
        prev = None
        if r.get("transition_in") and s.i > 0: prev = self.keys.get(self.shots[s.i - 1].id)
        tr = TRANSITIONS.get((r.get("transition_in") or {}).get("kind"))
        return sha({"v": ENGINE_V, "kit": self.plan.get("kit_version", ""), "size": self.size, "fps": self.fps,
                    "draw": {k: r.get(k) for k in DRAW_KEYS}, "code": code_hash(fn) if fn else None,
                    "deps": [code_hash(d) for d in deps], "files": files, "n": s.n, "words": s.words,
                    "prev": prev, "trans_code": code_hash(tr) if tr else None})[:20]

    def clip(self, sid): return os.path.join(self.out, "cache", "clips", f"{self.keys[sid]}.mp4")

    # ------------------------------------------------------------ commands
    def table(self):
        print(f"{'id':6} {'type':15} {'t0':>8} {'dur':>6} {'frames':>6}  recipe / anchor")
        for s in self.shots:
            r = s.row; at = r.get("at") or ({"line": r["lines"][0]} if r.get("lines") else {"t": 0})
            print(f"{s.id:6} {r.get('type', ''):15} {s.t0:8.2f} {s.dur:6.2f} {s.n:6d}  {r.get('recipe', '-')}  {json.dumps(at)}"
                  f"{'  [cached]' if os.path.exists(self.clip(s.id)) else ''}")
        print(f"END {self.end:.2f} s, {sum(s.n for s in self.shots)} frames, {len(self.shots)} shots")

    def write_resolved(self):
        out = {"plan": os.path.abspath(self.plan_path), "fps": self.fps, "end": self.end,
               "shots": [{"id": s.id, "t0": s.t0, "dur": s.dur, "frames": s.n, "key": self.keys[s.id]} for s in self.shots]}
        json.dump(out, open(os.path.join(self.out, "edit.resolved.json"), "w"), indent=1)

    def renderer(self, s):
        name = s.row.get("recipe")
        if name not in RECIPES: raise KeyError(f"{s.id}: recipe '{name}' is not defined in the builder")
        got = RECIPES[name][0](s)
        render, extra = got if isinstance(got, tuple) else (got, {})
        tr = s.row.get("transition_in")
        if tr and s.i > 0:
            import numpy as np
            prev = self.shots[s.i - 1]; prender, _ = self.renderer_plain(prev)
            fn = TRANSITIONS[tr["kind"]]; td = float(tr.get("dur", 0.5)); o = {k: v for k, v in tr.items() if k not in ("kind", "dur")}
            r0 = render
            def render(t, d, r0=r0):
                B = r0(t, d)
                if t >= td: return B
                A = prender(prev.dur + t, prev.dur)
                return np.clip(fn(np.asarray(A, np.float32), np.asarray(B, np.float32), ease(t / td), **o), 0, 255).astype(np.uint8)
            extra = {**extra, "transition_in": {"kind": tr["kind"], "dur": td}}
        return render, extra

    def renderer_plain(self, s):
        got = RECIPES[s.row["recipe"]][0](s)
        return got if isinstance(got, tuple) else (got, {})

    def lock(self, sid):
        p = os.path.join(self.out, "cache", "locks", f"{self.keys[sid]}.lock")
        try:
            fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try: info = json.load(open(p))
            except Exception: info = {}
            stale = time.time() - info.get("time", 0) > 4 * 3600
            if info.get("host") == socket.gethostname():
                try: os.kill(info.get("pid", -1), 0)
                except (OSError, ProcessLookupError): stale = True
            if not stale: return None
            os.remove(p); return self.lock(sid)
        os.write(fd, json.dumps({"pid": os.getpid(), "host": socket.gethostname(), "time": time.time()}).encode()); os.close(fd)
        return p

    def encode_args(self, out):
        e = self.plan.get("encode", {}); W, H = self.size
        return ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(self.fps), "-i", "-",
                "-c:v", "libx264", "-preset", e.get("preset", "medium"), "-crf", str(e.get("crf", 16)), "-pix_fmt", "yuv420p",
                "-g", str(2 * self.fps), "-video_track_timescale", str(self.fps * 512), out]

    def render_shot(self, s):
        import numpy as np
        from PIL import Image
        render, extra = self.renderer(s)
        final = self.clip(s.id); tmp = final + f".{os.getpid()}.part.mp4"
        p = subprocess.Popen(self.encode_args(tmp), stdin=subprocess.PIPE)
        W, H = self.size
        try:
            for k in range(s.n):
                im = render(k / self.fps, s.dur)
                a = np.asarray(im.convert("RGB") if isinstance(im, Image.Image) else im, np.uint8)
                if a.shape != (H, W, 3): raise ValueError(f"{s.id}: frame {k} is {a.shape}, not {(H, W, 3)}")
                p.stdin.write(a.tobytes())
            p.stdin.close(); p.wait()
            if p.returncode: raise RuntimeError(f"{s.id}: ffmpeg failed ({p.returncode})")
            got = frames_in(tmp)
            if got != s.n: raise RuntimeError(f"{s.id}: clip has {got} frames, expected {s.n}")
            os.replace(tmp, final)
        finally:
            if p.poll() is None: p.kill()
            if os.path.exists(tmp): os.remove(tmp)
        json.dump(extra, open(final + ".extra.json", "w"), default=str)

    def clean_parts(self):
        """a clip half-written when the machine stopped (its process is gone) is deleted; the shot renders again"""
        d = os.path.join(self.out, "cache", "clips")
        for f in os.listdir(d):
            m = re.match(r".*\.(\d+)\.part\.mp4$", f)
            if not m: continue
            try: os.kill(int(m.group(1)), 0)
            except (OSError, ProcessLookupError): os.remove(os.path.join(d, f)); print(f"  removed half-written {f}")

    def render(self, only=None, force=(), budget=None):
        t_start = time.time(); rate = None; done = 0
        todo = [s for s in self.shots if (not only or s.id in only)]
        for sid in force:
            if os.path.exists(self.clip(sid)): os.remove(self.clip(sid))
        self.clean_parts()
        left = [s for s in todo if not os.path.exists(self.clip(s.id))]
        for s in left:
            if budget and rate and time.time() - t_start + s.n / rate > budget:
                break
            lk = self.lock(s.id)
            if not lk: print(f"  {s.id} is being rendered by another process"); continue
            try:
                if os.path.exists(self.clip(s.id)): continue
                t1 = time.time(); self.render_shot(s); dt = time.time() - t1
                rate = s.n / dt if rate is None else 0.7 * rate + 0.3 * s.n / dt; done += 1
                print(f"  rendered {s.id} ({s.n} frames, {dt:.0f} s, {s.n / dt:.1f} fps)", flush=True)
            finally:
                os.remove(lk)
        self.fh.save()
        rest = [s for s in self.shots if not os.path.exists(self.clip(s.id))]
        print(f"rendered {done} shots in {time.time() - t_start:.0f} s; {len(rest)} left ({sum(s.n for s in rest)} frames)"
              + (": run the same command again to carry on" if rest else ""))
        return len(rest)

    def stills(self, fracs):
        from PIL import Image, ImageDraw
        d = os.path.join(self.out, "stills"); os.makedirs(d, exist_ok=True); tiles = []
        for s in self.shots:
            if not s.row.get("recipe"): continue
            render = None
            for fr in fracs:
                k = min(s.n - 1, int(s.n * fr)); p = os.path.join(self.out, "cache", f"still_{self.keys[s.id]}_{k}.jpg")
                if not os.path.exists(p):
                    render = render or self.renderer(s)[0]
                    im = render(k / self.fps, s.dur)
                    (im if isinstance(im, Image.Image) else Image.fromarray(im)).convert("RGB").save(p, quality=90)
                tiles.append((s.id, fr, p))
        cols, tw = 4, 480; th = tw * self.size[1] // self.size[0]
        for n0 in range(0, len(tiles), 16):
            part = tiles[n0:n0 + 16]; rows = (len(part) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * tw, rows * (th + 28)), (20, 20, 20)); dr = ImageDraw.Draw(sheet)
            for j, (sid, fr, p) in enumerate(part):
                x, y = (j % cols) * tw, (j // cols) * (th + 28)
                sheet.paste(Image.open(p).resize((tw, th)), (x, y + 28)); dr.text((x + 6, y + 6), f"{sid} @ {fr:.0%}", fill=(240, 240, 240))
            sheet.save(os.path.join(d, f"sheet_{n0 // 16 + 1:02d}.jpg"), quality=88)
        self.fh.save()
        print(f"stills: {len(tiles)} frames -> {d}/sheet_*.jpg")

    def stitch(self, audio=None, frames=False):
        missing = [s.id for s in self.shots if not os.path.exists(self.clip(s.id))]
        if missing: sys.exit(f"not rendered yet: {', '.join(missing)}")
        lst = os.path.join(self.out, "cache", "concat.txt")
        open(lst, "w").write("".join(f"file '{os.path.abspath(self.clip(s.id))}'\n" for s in self.shots))
        pic = os.path.join(self.out, "picture.mp4")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic], check=True)
        total = sum(s.n for s in self.shots); got = frames_in(pic)
        print(f"picture.mp4: {got} frames ({'ok' if got == total else f'FAIL expected {total}'})")
        if audio:
            cut = os.path.join(self.out, "cut.mp4")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", pic, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                            "-c:a", "aac", "-b:a", "320k", "-t", f"{total / self.fps:.3f}", cut], check=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cut, "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "20",
                            "-preset", "veryfast", "-c:a", "copy", os.path.join(self.out, "cut_720p.mp4")], check=True)
            print(f"cut.mp4 and cut_720p.mp4 written ({total / self.fps:.2f} s)")
        if frames:
            fd = os.path.join(self.out, "f"); os.makedirs(fd, exist_ok=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", pic, "-q:v", "3", "-start_number", "0", os.path.join(fd, "%05d.jpg")], check=True)
            print(f"frames -> {fd}/%05d.jpg")
        return got == total

    def meta(self):
        def ver(path):
            if not os.path.exists(path): return None
            m = re.search(r"^\*\*(?:Rulebook|Style sheet) version:\*\* *(\S+)", open(path).read(), re.M)
            return m.group(1) if m else None
        film = self.plan.get("film", "WCL-FILM"); ch = self.plan.get("chapter", 0)
        skip = {"recipe", "params", "at", "sfx", "transition_in", "draw", "lines_text"}
        shots, sfx = [], []
        for s in self.shots:
            r = s.row; m = {k: v for k, v in r.items() if k not in skip}
            m.update({"id": s.id, "t0": round(s.t0, 3), "dur": round(s.dur, 3), "type": r.get("type"), "lines": r.get("lines", [])})
            ex = self.clip(s.id) + ".extra.json"
            if os.path.exists(ex): m.update(json.load(open(ex)))
            m.setdefault("text", [])
            if r.get("label"):
                m["src"] = r["label"]
                if not any(t.get("kind") == "source_label" for t in m["text"]):
                    m["text"].append({"kind": "source_label", "text": r["label"], "t_in": 0, "t_out": round(s.dur, 2), "box": [1100, 58, 1824, 110], "anim": "none"})
            shots.append(m)
            for c in r.get("sfx", []):
                at = c.get("at", {"t": 0}); off = float(at.get("offset", 0.0))
                t = s.t0 + (s.word_t(at["word"], at.get("nth", 1), default=0.0) if "word" in at else float(at.get("t", 0))) + off
                sfx.append({**{k: v for k, v in c.items() if k != "at"}, "t": round(t, 3), "shot": s.id})
        meta = {"film": film, "chapter": ch, "rulebook": ver(os.path.join(RULES, "CHANNEL_RULEBOOK.md")),
                "style_sheet": ver(os.path.join(RULES, "films", f"{film}_STYLE.md")), "fps": self.fps, "end": round(self.end, 3),
                "engine": {"version": ENGINE_V, "plan": os.path.abspath(self.plan_path), "keys": self.keys}, "shots": shots}
        for k in ("science", "returns_carry", "ref_mean_shot", "title"):
            if k in self.plan: meta[k] = self.plan[k]
        mp = os.path.join(self.out, f"ch{ch}_meta.json"); json.dump(meta, open(mp, "w"), indent=1)
        json.dump({"end": self.end, "sfx": sorted(sfx, key=lambda c: c["t"])}, open(os.path.join(self.out, "cues.json"), "w"), indent=1)
        print(f"wrote {mp} ({len(shots)} shots, rulebook {meta['rulebook']}, style sheet {meta['style_sheet']}) and cues.json ({len(sfx)} sound cues)")


def frames_in(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    return int(out or 0)


def load_builder(path):
    sys.modules.setdefault("film_engine", sys.modules[__name__])
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location("chapter_builder", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("cmd", choices=["plan", "status", "stills", "render", "stitch", "meta", "all"])
    ap.add_argument("--builder", required=True); ap.add_argument("--timeline", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--media", default=os.environ.get("MEDIA", "")); ap.add_argument("--only", default=""); ap.add_argument("--force", default="")
    ap.add_argument("--budget", type=float, default=None, help="seconds: stop starting shots after this (foreground chunks)")
    ap.add_argument("--audio"); ap.add_argument("--frames", action="store_true")
    a = ap.parse_args()
    load_builder(a.builder)
    E = Edit(a.plan, a.timeline, a.out, a.media.split(","), a.builder)
    for w in E.warns: print("WARN " + w)
    if E.errors:
        for e in E.errors: print("FAIL " + e)
        sys.exit(1)
    split = lambda s: {x for x in s.split(",") if x}
    if a.cmd in ("plan", "status", "all"):
        E.table(); E.write_resolved()
    if a.cmd == "stills":
        E.stills([float(x) for x in os.environ.get("STILLF", "0.5,1.0").split(",")])
    if a.cmd in ("render", "all"):
        left = E.render(split(a.only), split(a.force), a.budget)
        if a.cmd == "render": sys.exit(3 if left else 0)
        if left: sys.exit(3)
    if a.cmd in ("meta", "all"):
        E.meta()
    if a.cmd in ("stitch", "all"):
        sys.exit(0 if E.stitch(a.audio, a.frames) else 1)


if __name__ == "__main__":
    main()
