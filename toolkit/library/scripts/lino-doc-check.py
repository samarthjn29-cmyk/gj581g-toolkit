#!/usr/bin/env python3
"""WCL-FILM documentary rules check (8 Dec 2026): camera and on-screen text, per shot, from a *_meta.json that the
builder writes ({"fps", "shots": [{"id", "type", "dur", "move": {...}, "text": [{kind, text, t_in, t_out, box, anim}]}]}).
Rules: library/rules/WCL_FILM_HARMONY.md, section 'Documentary: camera and text' (D1-D9). Exit 1 on any FAIL."""
import json, re, sys

W, H = 1920, 1080
SAFE = (96, 54, W - 96, H - 54)
FADE = 8 / 30
EXCLUSIVE = {"lower_third", "quote_card", "chapter_card", "pull_quote", "number"}
TYPES = {"burst", "footage", "map", "place", "collage", "document", "portrait", "painting", "object", "reconstruction", "diagram", "quote_card", "chapter_card", "footage"}


def need(words, kind):                             # D4: time fully visible to read it (a name or place is a glance)
    return max(2.0, words / 3.0 + 0.8) if kind == "lower_third" else max(3.0, words / 3.0 + 1.0)


def check(meta):
    fails, warns = [], []
    shots = meta["shots"]
    for s in shots:
        sid, dur, tx, mv = s["id"], s["dur"], s.get("text", []), s.get("move", {})
        F = lambda m: fails.append(f"{sid}: {m}")
        if s.get("type") not in TYPES: F(f"D1 unknown shot type {s.get('type')}")
        spoken = any(t.get("spoken") for t in tx)
        lo, hi = (2.4, 9.0) if s.get("type") not in ("quote_card", "chapter_card") else ((2.0 if spoken else 3.0), 12.0)
        if s.get("scale") == "detail":   # D2b (Sam, 8 Dec: closer to big channels): a detail insert of the picture just shown
            lo, hi = 1.2, 3.0
            prev = shots[shots.index(s) - 1] if shots.index(s) else None
            if not prev or not s.get("detail_of") or prev.get("src_file") != s.get("detail_of"): F("D2b a detail insert must follow a shot of the same picture")
        if s.get("build"):   # v7 (Sam, 9 Dec): a held build (channels hold 10-35 s, a new thing every 2-5 s)
            hi = 35.0; pts = [0.0] + sorted(s["build"]) + [dur]
            if max(b - a for a, b in zip(pts, pts[1:])) > 5.5: F("D2c a held build needs a new thing at least every 5.5 s")
        if s.get("burst"):   # v7: a rhythmic burst (Search Party: 10-13 cuts at 0.12-0.4 s), at most 2 s
            lo, hi = 0.6, 2.0
        if not lo <= dur <= hi: F(f"D2 shot lasts {dur:.1f}s (band {lo}-{hi}s)")
        src = [t for t in tx if t["kind"] == "source_label"]
        if s.get("type") not in ("quote_card", "chapter_card"):
            tab_ok = s.get("tab_once") and s.get("type") in ("reconstruction", "diagram") and any(t["kind"] in ("print_label", "lower_third") for t in tx)
            if not tab_ok and (len(src) != 1 or src[0]["t_in"] > 0.01 or src[0]["t_out"] < dur - 0.01): F("D3 needs one source label for the whole shot")
        for t in tx:
            b = t["box"]
            if b[0] < SAFE[0] or b[1] < SAFE[1] or b[2] > SAFE[2] or b[3] > SAFE[3]: F(f"D6 '{t['text'][:30]}' outside the 5% safe area {b}")
            if t.get("anim", "fade") not in ("fade", "none", "print", "words"): F(f"D7 '{t['text'][:30]}' animates ({t['anim']}); fade only")
            if t["kind"] in EXCLUSIVE:
                full = t["t_out"] - t["t_in"] - (2 * FADE if t.get("anim") == "fade" else 0)
                if t.get("spoken"): need_ = 0.8 if t.get("anim") == "words" else 1.5    # spoken as it shows; word cards are read as each word arrives (v6)
                else: need_ = None
                if need_ is not None:
                    if full < need_: F(f"D4 spoken card '{t['text'][:30]}' fully visible {full:.1f}s < {need_}s")
                elif full < need(len(re.findall(r"[A-Za-z0-9]+", t["text"])), t["kind"]) - 1e-6: F(f"D4 '{t['text'][:30]}' fully visible {full:.1f}s < {need(len(re.findall(r"[A-Za-z0-9]+", t['text'])), t['kind']):.1f}s")
            if t["kind"] == "lower_third" and (t["t_in"] < 0.4 - 1e-6 or t["t_out"] > dur - 0.3 + 1e-6): F("D5 lower third must start >=0.4s after the cut and end >=0.3s before it")
        ex = sorted([t for t in tx if t["kind"] in EXCLUSIVE], key=lambda t: t["t_in"])
        for a, b in zip(ex, ex[1:]):
            if b["t_in"] < a["t_out"]: F(f"D8 two text elements at once: '{a['text'][:20]}' and '{b['text'][:20]}'")
        if s.get("type") in ("reconstruction", "diagram") and not any(t["kind"] in ("print_label", "lower_third") for t in tx):
            F("D13 a reconstruction must say what it shows (a printed caption): the viewer cannot know otherwise")
        sc = mv.get("scale", [1, 1]); sh = mv.get("shift_px", [0, 0])
        if mv.get("rot", 0): F("D9 the camera never rotates")
        if abs(sc[1] - sc[0]) > (0.80 if s.get("type") == "map" else 0.35 if mv.get("kind") == "pull" else 0.10): F(f"D9 scale change {abs(sc[1]-sc[0]):.2f} too big")   # a map may travel; a pull-back may reveal
        if max(abs(sh[0]), abs(sh[1])) > (1.5 * W if mv.get("kind") in ("pan", "tilt") else 0.15 * W): F(f"D9 shift {sh} too far for a {mv.get('kind')}")
        if mv.get("kind") not in ("push", "pull", "drift", "locked", "reveal", "tilt", "pan", "rack"): F(f"D9 one move per shot; got {mv.get('kind')}")
    # D10/D11 rhythm (8 Dec 2026): no more than two documents in a row; two shots of one type in a row change scale
    run_ = 0
    for a, b in zip(shots, shots[1:]):
        run_ = run_ + 1 if b.get("type") == "document" and a.get("type") == "document" else 0
        if run_ >= 2: fails.append(f"{b['id']}: D10 three documents in a row")
        if a.get("type") == b.get("type") and a.get("type") not in ("quote_card", "chapter_card") and a.get("scale") == b.get("scale"):
            fails.append(f"{b['id']}: D11 two {b['type']} shots in a row at the same scale ({b.get('scale')})")
    # D12 (Sam, 8 Dec 2026: "we are using pages of books for frames a little too much"): documents are at most 20% of
    # shots and of screen time, and one page is shown at most once in a sequence (same source label)
    docs = [x for x in shots if x.get("type") == "document"]
    if shots and len(docs) / len(shots) > 0.20: fails.append(f"film: D12 {len(docs)} of {len(shots)} shots are documents (max 20%)")
    tot = sum(x["dur"] for x in shots)
    if tot and sum(x["dur"] for x in docs) / tot > 0.20: fails.append(f"film: D12 documents fill {sum(x['dur'] for x in docs) / tot:.0%} of the time (max 20%)")
    seen = {}
    for x in docs:
        lab = [t["text"] for t in x.get("text", []) if t["kind"] == "source_label"]; ph = x.get("phrase")
        key_ = (lab[0] if lab else "", x.get("page", ""))
        if x.get("page") and key_ in seen: fails.append(f"{x['id']}: D12 page {x['page']} already shown at {seen[key_]}")
        seen.setdefault(key_, x["id"])
    # Long-doc study (styles/LONGDOC_STUDY_2026-12-09.md; Sam, 9 Dec 2026: "A, B, D now (Recommended)").
    # Chapter-level, from meta: "science" (chapters 2-9), "returns_carry" (s since the last through-line return before
    # this chapter, default 0), "ref_mean_shot" (chapter 1's story mean shot). Shots may carry "returns": map|board|jar,
    # with "adds" (the new piece shown on that return).
    tot_t = sum(x["dur"] for x in shots)
    # D14 (A): LEMMiNO holds 83-85% of time in shots >= 10 s, JH 11-38%, Fern 0-21%, ours 13%: science chapters 25-40%
    held_t = sum(x["dur"] for x in shots if x["dur"] >= 10)
    if meta.get("science") and tot_t and not 0.25 <= held_t / tot_t <= 0.40:
        warns.append(f"chapter: D14 {held_t / tot_t:.0%} of the time is in held shots of 10 s+ (science band 25-40%)")
    # D15 (B): a through-line (map, suspects board, eye jar) returns at least every 6 min of film, adding a piece
    t, last = 0.0, -float(meta.get("returns_carry", 0.0))
    for x in shots:
        if x.get("returns"):
            if x["returns"] not in ("map", "board", "jar"): fails.append(f"{x['id']}: D15 unknown through-line {x['returns']}")
            if t - last > 360: fails.append(f"{x['id']}: D15 {t - last:.0f}s since the last through-line return (max 360 s)")
            if not x.get("adds"): warns.append(f"{x['id']}: D15 a return should add a new piece ('adds')")
            last = t
        t += x["dur"]
    if tot_t and t - last > 360: fails.append(f"chapter: D15 {t - last:.0f}s without a through-line return at the end (max 360 s; carry it with returns_carry)")
    # D16 (D): one pace across the film: story shots (not builds, bursts, details or cards) average 3-5 s, and no
    # chapter more than 1.5x slower than chapter 1
    # v8.2: a shot whose camera travels (pan, tilt, pull, rack) is paced by its motion, like a build (the channels hold a
    # moving map 10-17 s, LONGDOC study); D22 checks it never sits idle instead
    story = [x["dur"] for x in shots if not x.get("build") and not x.get("burst") and x.get("scale") != "detail"
             and x.get("type") not in ("quote_card", "chapter_card") and x.get("move", {}).get("kind") not in ("pan", "tilt", "pull", "rack")]
    if story:
        m = sum(story) / len(story)
        if not 3.0 <= m <= 5.0: warns.append(f"chapter: D16 story shots average {m:.1f}s (band 3-5 s)")
        if meta.get("ref_mean_shot") and m > 1.5 * meta["ref_mean_shot"]:
            fails.append(f"chapter: D16 story shots average {m:.1f}s, more than 1.5x chapter 1 ({meta['ref_mean_shot']:.1f}s)")
    # Colour-science demonstrations (styles/COLOUR_SCIENCE_VISUALS_STUDY_2026-12-09.md; Sam, 9 Dec 2026: "Yes" to A and C)
    for x in shots:
        d = x.get("demo")
        if not d: continue
        has_cap = any(t["kind"] in ("print_label", "lower_third") for t in x.get("text", []))
        if d == "probe":   # D17 (A): L/M/S curves print in spoken order, then a probe prints the mixed colour as a dot
            if x.get("type") != "diagram" or not x.get("build"): fails.append(f"{x['id']}: D17 a probe demo is a diagram held build")
            if not 15 <= x["dur"] <= 30: fails.append(f"{x['id']}: D17 probe demo lasts {x['dur']:.1f}s (band 15-30 s)")
            if not has_cap: fails.append(f"{x['id']}: D17 probe demo needs a printed caption")
        elif d == "surround":   # D18 (C): one patch held still while only its surround changes; pixels checked by patch-hold-check.py
            if not 20 <= x["dur"] <= 40: fails.append(f"{x['id']}: D18 surround test lasts {x['dur']:.1f}s (band 20-40 s)")
            if not x.get("patch_box") or not x.get("patch_rgb"): fails.append(f"{x['id']}: D18 needs patch_box and patch_rgb for patch-hold-check.py")
            if not has_cap: fails.append(f"{x['id']}: D18 needs the caption that says the patch has not changed")
        else: fails.append(f"{x['id']}: unknown demo {d} (only probe, surround)")
    for d, n in (("probe", 1), ("surround", 1)):
        k = sum(1 for x in shots if x.get("demo") == d)
        if k > n: fails.append(f"chapter: {d} demo used {k} times (max {n} a chapter)")
    # D23 move variety (Sam, 10 Dec 2026: "showing something on screen and then zooming in more on that ... reduce that
    # and have some different types of effects"; chapters 2-3 v1 were 66% push-ins and zoom-in inserts): over the
    # chapter's picture shots (not cards), push-ins + detail inserts <= 30%, never two push-ins in a row, detail inserts
    # <= 1 per 60 s, at least 4 kinds of move (push, pull, pan, tilt, drift, rack, reveal, locked with moving things).
    pic = [x for x in shots if x.get("type") not in ("quote_card", "chapter_card")]
    if pic:
        isz = lambda x: x.get("scale") == "detail" or x.get("move", {}).get("kind") == "push"
        nz = sum(1 for x in pic if isz(x))
        if nz / len(pic) > 0.30: fails.append(f"chapter: D23 {nz}/{len(pic)} picture shots push in or zoom in ({nz / len(pic):.0%}; max 30%)")
        for a_, b_ in zip(pic, pic[1:]):
            if isz(a_) and isz(b_) and abs(a_["t0"] + a_["dur"] - b_["t0"]) < 0.05: fails.append(f"{b_['id']}: D23 two push-ins/zoom-ins in a row")
        nd = sum(1 for x in pic if x.get("scale") == "detail"); mins = max(1.0, tot_t / 60)
        if nd > mins + 1e-6: fails.append(f"chapter: D23 {nd} detail inserts in {tot_t:.0f} s (max 1 a minute)")
        kinds = {("detail" if x.get("scale") == "detail" else x.get("move", {}).get("kind")) for x in pic}
        if len(kinds - {"detail"}) < 4: fails.append(f"chapter: D23 only {len(kinds - {'detail'})} kinds of move ({sorted(k for k in kinds if k)}; need 4+)")
    locked = sum(1 for s in shots if s.get("move", {}).get("kind") == "locked") / max(1, len(shots))
    if len(shots) >= 8 and locked < 0.2: warns.append(f"film: only {locked:.0%} of shots are locked (aim >= 20%)")
    return fails, warns


if __name__ == "__main__":
    tot = 0
    for p in sys.argv[1:]:
        f, w = check(json.load(open(p)))
        for m in f: print("FAIL", m)
        for m in w: print("WARN", m)
        tot += len(f)
        print(f"{p}: {len(json.load(open(p))['shots'])} shots, {len(f)} FAIL, {len(w)} WARN")
    print("PASS" if tot == 0 else "FAIL"); sys.exit(1 if tot else 0)
