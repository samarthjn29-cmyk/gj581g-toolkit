#!/usr/bin/env python3
"""close-step.py -- the end-of-step bookkeeping in one command (Sam, 7 Dec 2026: "apply your suggestion").

Why: after every version the Drive copies, the register rows and the log line were done by hand, one by one. They lagged
(SRC-157..159 waited a whole version while the computer was offline), the act kept repo names while Drive got new names
(a fresh session restoring from Drive would have fetched the OLD cone curves, disc and cards), and three Drive links in
the local registry were wrong (a truncated ID; SRC-157 pointing at the retired Noto zip). This script computes all of it
from the toolkit's own files, so the only manual work left is running the tool calls it prints.

Files it keeps (in git):
  scripts/data/drive_names.json   repo path -> {"drive": Drive file name in 11_Sources, "sha1": of the file copied}
                                  restore-session.py reads it, so a fresh session always fetches the CURRENT copy.
  scripts/data/sheet_sync.json    asset id -> hashes of the A:G, J:K and W blocks last written to the sheet
  qa/close_queue.json             what is still to do (Drive copies, sheet writes); survives an offline computer

usage:
  python3 scripts/close-step.py plan src/episodes/ep02-act03.json [--drive-index FILE] [--commit MSG]
      FILE: {"<Drive title>": "<file id>"} from a Drive search_files of 11_Sources (fills column W with real links).
      Prints, ready to run: ONE device_commit_files list, the update_values calls, and a draft activity-log line.
  python3 scripts/close-step.py done drive|sheet|all       after the tool calls succeeded: updates the two ledgers
  python3 scripts/close-step.py pending                    prints the queue (restore-session.py calls this)
Rules kept: a Drive copy is never overwritten (a changed file gets a new name, SRC-###_<stem>_<yyyymmdd>[_n]);
register writes are A:G, J:K and W only (H and I are formulas)."""
import csv, datetime, glob, hashlib, json, os, re, shutil, subprocess, sys

LIB = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(LIB)
SHEET_ID = "1r_YXrgUdbRgWtdKjFXHQwkrSV0NoqQOiBwWN-XkKBR0"
TAB = "Master_Asset_Registry"
G_SRC = r"G:\My Drive\Video Reference Library\11_Sources"
OUT = "/mnt/user-data/outputs/close"
NAMES, SYNC, QUEUE = "scripts/data/drive_names.json", "scripts/data/sheet_sync.json", "qa/close_queue.json"
REG = "scripts/data/registry_values.json"


def load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d


def save(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w"), indent=1, sort_keys=True)
    open(p, "a").write("\n")


def sha1(path):
    h = hashlib.sha1()
    if os.path.isdir(path):                       # a kit folder (e.g. twemoji): hash every file in order
        for f in sorted(glob.glob(os.path.join(path, "**", "*"), recursive=True)):
            if os.path.isfile(f):
                h.update(os.path.relpath(f, path).encode()); h.update(open(f, "rb").read())
    else:
        with open(path, "rb") as fh:
            for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def registry():
    rows = load(REG, {"values": []})["values"]
    head = rows[0]
    return head, {r[0]: (i, r) for i, r in enumerate(rows, 1) if i > 1 and r and r[0]}


def cell(r, i):
    return r[i] if len(r) > i else ""


def act_paths(acts):
    txt = "\n".join(open(a).read() for a in acts)
    paths = set(re.findall(r'"(public/assets/sources/[^"]+)"', txt))
    out = set()
    for p in paths:                                # a file inside a kit folder is copied as the folder's zip
        parts = p.split("/")
        out.add("/".join(parts[:4]) + "/" if len(parts) > 4 else p)
    return sorted(out)


def owner(path, rows):
    for aid, (_, r) in rows.items():
        for e in cell(r, 4).split(";"):
            e = e.strip()
            if e and (e == path or e.rstrip("/") + "/" == path):
                return aid
    return None


def plan(acts, index_file, commit_msg):
    head, rows = registry()
    names, sync = load(NAMES, {}), load(SYNC, {})
    index = load(index_file, {}) if index_file else {}
    taken = set(index) | {v["drive"] for v in names.values()}
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    today = datetime.date.today().strftime("%Y%m%d")
    copies, notes, adopted = [], [], []
    for p in act_paths(acts):
        aid = owner(p, rows)
        if not aid or not aid.startswith("SRC-"):
            notes.append(f"no SRC row owns {p}: register it first"); continue
        if not os.path.exists(p.rstrip("/")):
            notes.append(f"{p} missing here (run restore-session.py first)"); continue
        s = sha1(p.rstrip("/"))
        known = names.get(p)
        if known and known["sha1"] == s:
            continue                                # Drive already holds this exact file
        base = os.path.basename(p.rstrip("/")) + (".zip" if p.endswith("/") else "")
        stem, ext = os.path.splitext(base)
        name = f"{aid}_{base}"
        if not known and (name in index or glob.glob(f"/mnt/user-data/uploads/11_Sources/{name}")):
            names[p] = {"drive": name, "sha1": s}; adopted.append(name)   # copied before the map existed: adopt it
            continue
        if not known and not index:
            notes.append(f"{p}: not in the name map; pass --drive-index to tell whether Drive has it"); continue
        if name in taken:                           # never overwrite: a changed file gets a dated name
            name = f"{aid}_{stem}_{today}{ext}"; n = 2
            while name in taken: name = f"{aid}_{stem}_{today}_{n}{ext}"; n += 1
        staged = os.path.join(OUT, name)
        if p.endswith("/"):
            shutil.make_archive(staged[:-4], "zip", p.rstrip("/"))
        else:
            shutil.copy(p, staged)
        taken.add(name)
        copies.append({"path": p, "asset": aid, "drive": name, "sha1": s,
                       "stagedPath": staged, "devicePath": f"{G_SRC}\\{name}"})
    if adopted:
        save(NAMES, names); notes.append(f"adopted {len(adopted)} existing Drive copies into the name map")
    # column W: the Drive link of each source's CURRENT copy (the act's path), checked against the Drive index
    newest = {**{p: v["drive"] for p, v in names.items()}, **{c["path"]: c["drive"] for c in copies}}
    W = head.index("Drive_Copy")
    want_w = {}
    for p, d in newest.items():
        aid = owner(p, rows)
        if aid and aid not in want_w:
            want_w[aid] = (f"https://drive.google.com/file/d/{index[d]}/view" if d in index else None, d)
    writes, w_missing = [], []
    for aid, (i, r) in sorted(rows.items(), key=lambda kv: kv[1][0]):
        link, dname = want_w.get(aid, (cell(r, W), None))
        if aid in want_w and link is None:
            w_missing.append(dname); link = cell(r, W)
        if link and "/d/" in link and index and aid in want_w:
            fid = link.split("/d/")[1].split("/")[0]
            if fid not in index.values(): w_missing.append(f"{aid}: link id {fid} is not in the Drive index")
        ag, jk = [cell(r, k) for k in range(7)], [cell(r, 9), cell(r, 10)]
        hx = lambda v: hashlib.sha1(json.dumps(v).encode()).hexdigest()[:16]
        h = {"ag": hx(ag), "jk": hx(jk), "w": hx(link)}
        old = sync.get(aid, {})
        # a block is written only when it changed since the last write: the local dump holds shortened text for some
        # rows ("full text in the sheet"), so a whole-row write would overwrite the sheet's real words (7 Dec 2026)
        calls = ([{"range": f"{TAB}!A{i}:G{i}", "values": [ag]}] if old.get("ag") != h["ag"] else []) + \
                ([{"range": f"{TAB}!J{i}:K{i}", "values": [jk]}] if old.get("jk") != h["jk"] else []) + \
                ([{"range": f"{TAB}!W{i}", "values": [[link]]}] if old.get("w") != h["w"] and link else [])
        if not calls:
            continue
        writes.append({"asset": aid, "row": i, "hash": h, "calls": calls})
        if link != cell(r, W) and link:
            r += [""] * (W + 1 - len(r)); r[W] = link   # keep the local dump in step with what the sheet will hold
    if any(c for c in writes):
        reg = load(REG, {}); reg["values"] = [rows[v[0]][1] if v and v[0] in rows else v for v in reg["values"]]
        json.dump(reg, open(REG, "w"))   # same one-line form as the sheet dump
    queue = {"made": datetime.datetime.now().isoformat(timespec="minutes"), "spreadsheetId": SHEET_ID,
             "drive": copies, "sheet": writes}
    save(QUEUE, queue)
    log = draft_log(acts, copies, writes, commit_msg)
    print(f"== close-step plan: {len(copies)} Drive copies, {len(writes)} register rows; queue in {QUEUE}")
    for n in notes: print("NOTE:", n)
    for m in sorted(set(w_missing)): print("W PENDING (Drive search, then rerun with --drive-index):", m)
    if copies:
        print("\n1) ONE device_commit_files call (new names only; nothing is overwritten):")
        print(json.dumps([{"stagedPath": c["stagedPath"], "devicePath": c["devicePath"]} for c in copies], indent=1))
    if writes:
        print(f"\n2) update_values calls on {SHEET_ID} (A:G, J:K, W; never H or I; adjacent rows merged into one call):")
        for c in merged_calls(writes): print(json.dumps(c, ensure_ascii=False))
    print("\n3) activity-log draft (fill in Sam's words and Next):\n" + log)
    print("\nThen: python3 scripts/close-step.py done all   (or 'done drive' / 'done sheet' if only one went through)")


def merged_calls(writes):
    """Adjacent rows writing the same block go in one range (W430:W434 instead of five calls)."""
    cells = {}
    for w in writes:
        for c in w["calls"]:
            col = re.match(r".*!([A-Z]+)\d", c["range"]).group(1) + ("" if ":" not in c["range"] else ":" + re.search(r":([A-Z]+)", c["range"]).group(1))
            cells.setdefault(col, []).append((w["row"], c["values"][0]))
    out = []
    for col, items in cells.items():
        a, b = (col.split(":") + [None])[:2]
        items.sort(); run = [items[0]]
        for it in items[1:] + [None]:
            if it and it[0] == run[-1][0] + 1: run.append(it); continue
            r0, r1 = run[0][0], run[-1][0]
            rng = f"{TAB}!{a}{r0}" + (f":{b or a}{r1}" if (b or r1 != r0) else "")
            out.append({"range": rng, "values": [v for _, v in run]})
            if it: run = [it]
    return out


def draft_log(acts, copies, writes, commit_msg):
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
    br, head = git("rev-parse", "--abbrev-ref", "HEAD"), git("log", "-1", "--format=%h %s")
    bits = []
    for a in acts:
        m = re.search(r"ep(\d+)-act(\d+)", a)
        d = f"qa/WCL-E{m.group(1)}-act{m.group(2)}" if m else ""
        pf = os.path.join(d, "preflight.txt")
        if os.path.exists(pf):
            t = open(pf).read()
            verdict = "PREFLIGHT PASS" if "PREFLIGHT PASS" in t else "PREFLIGHT FAIL" if "PREFLIGHT FAIL" in t else "preflight ?"
            warns = [re.sub(r"\s+", " ", l.split("WARN:")[-1]).strip()[:70] for l in t.splitlines() if l.startswith("ACT WARN") or l.startswith("WARN:")]
            bits.append(f"{verdict}" + (f" ({'; '.join(warns[:3])})" if warns else ""))
        pl = os.path.join(d, "panel_log.csv")
        if os.path.exists(pl):
            last = list(csv.DictReader(open(pl)))[-1:]
            if last: bits.append(f"panel {last[0]['label']}: {last[0]['found']}/{last[0]['trials']}, {last[0]['high']} high")
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    drive = ", ".join(c["drive"] for c in copies) or "none new"
    rows = ", ".join(f"{w['asset']} (row {w['row']})" for w in writes) or "none"
    return (f"- {now} IST | chat | Sam: \"<his words>\". {commit_msg or head.split(' ', 1)[-1]}. " + ". ".join(bits) +
            f". Toolkit {head.split()[0]} on {br}. Drive 11_Sources: {drive}. Register: {rows}. | <where> | Next: <next>")


def done(what):
    q = load(QUEUE, None)
    if not q: print("nothing queued"); return
    names, sync = load(NAMES, {}), load(SYNC, {})
    if what in ("drive", "all"):
        for c in q["drive"]: names[c["path"]] = {"drive": c["drive"], "sha1": c["sha1"]}
        q["drive"] = []; save(NAMES, names)
    if what in ("sheet", "all"):
        for w in q["sheet"]: sync[w["asset"]] = w["hash"]
        q["sheet"] = []; save(SYNC, sync)
    save(QUEUE, q)
    print(f"ledgers updated; still queued: {len(q['drive'])} Drive copies, {len(q['sheet'])} register rows")


def pending():
    q = load(QUEUE, None)
    if not q or not (q["drive"] or q["sheet"]): print("close-step queue: empty"); return
    print(f"close-step queue from {q['made']}: {len(q['drive'])} Drive copies, {len(q['sheet'])} register rows still to do.")
    print("  re-stage with: python3 scripts/close-step.py plan <act.json> (it rebuilds the staged files), then run the calls and 'done'.")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("plan", "done", "pending"): print(__doc__); sys.exit(1)
    if a[0] == "plan":
        opt = lambda k: a[a.index(k) + 1] if k in a else None
        acts = [x for i, x in enumerate(a[1:], 1) if not x.startswith("--") and a[i - 1] not in ("--drive-index", "--commit")]
        plan(acts, opt("--drive-index"), opt("--commit"))
    elif a[0] == "done": done(a[1] if len(a) > 1 else "all")
    else: pending()
