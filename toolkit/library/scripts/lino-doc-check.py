#!/usr/bin/env python3
"""WCL-FILM documentary rules check (8 Dec 2026): camera and on-screen text, per shot, from a *_meta.json that the
builder writes ({"fps", "shots": [{"id", "type", "dur", "move": {...}, "text": [{kind, text, t_in, t_out, box, anim}]}]}).
Rules: library/rules/WCL_FILM_HARMONY.md, section 'Documentary: camera and text' (D1-D9). Exit 1 on any FAIL."""
import json, re, sys

W, H = 1920, 1080
SAFE = (96, 54, W - 96, H - 54)
FADE = 8 / 30
EXCLUSIVE = {"lower_third", "quote_card", "chapter_card", "pull_quote", "number"}
TYPES = {"place", "document", "portrait", "painting", "object", "reconstruction", "diagram", "quote_card", "chapter_card", "footage"}


def need(words, kind):                             # D4: time fully visible to read it (a name or place is a glance)
    return max(2.0, words / 3.0 + 0.8) if kind == "lower_third" else max(3.0, words / 3.0 + 1.0)


def check(meta):
    fails, warns = [], []
    shots = meta["shots"]
    for s in shots:
        sid, dur, tx, mv = s["id"], s["dur"], s.get("text", []), s.get("move", {})
        F = lambda m: fails.append(f"{sid}: {m}")
        if s.get("type") not in TYPES: F(f"D1 unknown shot type {s.get('type')}")
        lo, hi = (2.4, 9.0) if s.get("type") not in ("quote_card", "chapter_card") else (3.0, 12.0)
        if not lo <= dur <= hi: F(f"D2 shot lasts {dur:.1f}s (band {lo}-{hi}s)")
        src = [t for t in tx if t["kind"] == "source_label"]
        if s.get("type") not in ("quote_card", "chapter_card"):
            if len(src) != 1 or src[0]["t_in"] > 0.01 or src[0]["t_out"] < dur - 0.01: F("D3 needs one source label for the whole shot")
        for t in tx:
            b = t["box"]
            if b[0] < SAFE[0] or b[1] < SAFE[1] or b[2] > SAFE[2] or b[3] > SAFE[3]: F(f"D6 '{t['text'][:30]}' outside the 5% safe area {b}")
            if t.get("anim", "fade") not in ("fade", "none", "print"): F(f"D7 '{t['text'][:30]}' animates ({t['anim']}); fade only")
            if t["kind"] in EXCLUSIVE:
                full = t["t_out"] - t["t_in"] - (2 * FADE if t.get("anim") == "fade" else 0)
                if full < need(len(re.findall(r"[A-Za-z0-9]+", t["text"])), t["kind"]) - 1e-6: F(f"D4 '{t['text'][:30]}' fully visible {full:.1f}s < {need(len(re.findall(r"[A-Za-z0-9]+", t['text'])), t['kind']):.1f}s")
            if t["kind"] == "lower_third" and (t["t_in"] < 0.4 or t["t_out"] > dur - 0.3): F("D5 lower third must start >=0.4s after the cut and end >=0.3s before it")
        ex = sorted([t for t in tx if t["kind"] in EXCLUSIVE], key=lambda t: t["t_in"])
        for a, b in zip(ex, ex[1:]):
            if b["t_in"] < a["t_out"]: F(f"D8 two text elements at once: '{a['text'][:20]}' and '{b['text'][:20]}'")
        sc = mv.get("scale", [1, 1]); sh = mv.get("shift_px", [0, 0])
        if mv.get("rot", 0): F("D9 the camera never rotates")
        if abs(sc[1] - sc[0]) > 0.10: F(f"D9 scale change {abs(sc[1]-sc[0]):.2f} > 0.10")
        if max(abs(sh[0]), abs(sh[1])) > 0.15 * W: F(f"D9 shift {sh} > 15% of the frame")
        if mv.get("kind") not in ("push", "pull", "drift", "locked", "reveal"): F(f"D9 one move per shot; got {mv.get('kind')}")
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
