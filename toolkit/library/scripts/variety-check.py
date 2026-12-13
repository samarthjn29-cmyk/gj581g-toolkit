"""D25 variety gate (Sam, 13 Dec 2026: "How do we become creative with every frame? How do we enforce it?").
Fails a chapter cut that looks samey, from its meta and its rendered frames:
  V1  two neighbouring shots' key frames look alike (picture similarity >= 0.90)
  V2  the same layout comes back within three shots (similarity >= 0.93, shots i and i+2 / i+3)
  V3  more than four shots in a row on the same ground (dark / paper / cyan / photo)
  V4  more than a third of the shots have nothing moving in them (measured, not the meta's word)
  V5  transitions (rulebook T1-T4; Sam, 8 + 13 Dec 2026: hard cuts by default): more than 1 in 4 cuts transitioned, any sweep
      (tear, whip, lift, register/lay, slide, push, wipe), a kind outside the motivated set (match, metamorphosis, iris, halftone,
      ink, breath, dissolve for time passing), or the same kind on two transitions in a row
  V6  the chapter brings fewer than 2 moves new to the film (ledger: library/rules/MOVES_LEDGER.json)
usage: variety-check.py META.json FRAMES_DIR [--chapter N]
Shots are counted as the plan's shots (a split shot's parts share an id prefix, D04 / D04b, and are scored as segments)."""
import json, sys, os, glob, argparse
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser(); ap.add_argument("meta"); ap.add_argument("frames"); ap.add_argument("--chapter", type=int, default=None); ap.add_argument("--trans-max", type=float, default=0.25)
a = ap.parse_args()
M = json.load(open(a.meta)); fps = M.get("fps", 30); shots = M["shots"]
HERE = os.path.dirname(os.path.abspath(__file__)); LEDGER = os.path.join(HERE, "..", "rules", "MOVES_LEDGER.json")  # WCL-FILM; another film keeps rules/films/<FILM>_MOVES.json
if M.get("film", "WCL-FILM") != "WCL-FILM": LEDGER = os.path.join(HERE, "..", "rules", "films", M["film"] + "_MOVES.json")


def frame(t):
    k = int(round(t * fps)); p = os.path.join(a.frames, f"{k:05d}.jpg")
    if not os.path.exists(p):
        fs = sorted(glob.glob(os.path.join(a.frames, "*.jpg")))
        if not fs: sys.exit("no frames")
        p = min(fs, key=lambda q: abs(int(os.path.basename(q)[:5]) - k))
    return np.asarray(Image.open(p).convert("RGB").resize((192, 108)), np.float32)


def sim(x, y):
    gx, gy = x.mean(-1), y.mean(-1); gx = (gx - gx.mean()) / (gx.std() + 1e-6); gy = (gy - gy.mean()) / (gy.std() + 1e-6)
    s_struct = float((gx * gy).mean())
    hx = np.histogramdd(x.reshape(-1, 3), bins=6, range=[(0, 256)] * 3)[0].ravel(); hy = np.histogramdd(y.reshape(-1, 3), bins=6, range=[(0, 256)] * 3)[0].ravel()
    s_col = float(np.minimum(hx / hx.sum(), hy / hy.sum()).sum())
    return 0.5 * max(0.0, s_struct) + 0.5 * s_col


def ground(x):
    b = np.concatenate([x[:8].reshape(-1, 3), x[-8:].reshape(-1, 3), x[:, :8].reshape(-1, 3), x[:, -8:].reshape(-1, 3)])
    r, g, bl = b.mean(0); L = b.mean()
    if bl > r + 25 and bl > 80: return "cyan"
    if L > 170: return "paper"
    if L < 70: return "dark"
    return "photo"


keys, grounds, moving = [], [], []
for s in shots:
    t0, d = s["t0"], s["dur"]
    k = frame(t0 + d * 0.5); keys.append(k); grounds.append(ground(k))
    f1, f2 = frame(t0 + d * 0.3), frame(t0 + d * 0.8)
    moving.append(float(np.abs(f1 - f2).mean()) > 2.0)

fails, notes = [], []
for i in range(1, len(shots)):
    v = sim(keys[i - 1], keys[i])
    if v >= 0.90: fails.append(f"V1 {shots[i-1]['id']} -> {shots[i]['id']} look alike ({v:.2f})")
for i in range(len(shots)):
    for j in (i + 2, i + 3):
        if j < len(shots) and shots[j]["id"][:3] != shots[i]["id"][:3]:
            v = sim(keys[i], keys[j])
            if v >= 0.93: fails.append(f"V2 {shots[i]['id']} and {shots[j]['id']} repeat a layout ({v:.2f})")
run_, best = 1, (1, 0)
for i in range(1, len(shots)):
    run_ = run_ + 1 if grounds[i] == grounds[i - 1] else 1
    if run_ > best[0]: best = (run_, i)
if best[0] > 4: fails.append(f"V3 {best[0]} shots in a row on the {grounds[best[1]]} ground, ending {shots[best[1]]['id']}")
still = [s["id"] for s, m in zip(shots, moving) if not m]
if len(still) > len(shots) / 3: fails.append(f"V4 {len(still)}/{len(shots)} shots have nothing moving: {', '.join(still)}")
tk = [s.get("transition_in", {}).get("kind") for s in shots[1:]]; tk_ = [k for k in tk if k]
SWEEP = {"tear", "whip", "lift", "register", "lay", "slide", "push", "wipe"}
if len(tk_) > a.trans_max * len(tk): fails.append(f"V5 {len(tk_)}/{len(tk)} cuts have a transition (hard cuts by default; at most {a.trans_max:.0%})")
if tk_:
    kinds = {k: tk_.count(k) for k in set(tk_)}
    bad = sorted(k for k in kinds if k in SWEEP)
    if bad: fails.append("V5 sideways sweeps used: " + ", ".join(bad))
    MOTIVATED = {"match", "metamorphosis", "iris", "halftone", "ink", "breath", "black", "dissolve"}
    odd = sorted(k for k in kinds if k not in MOTIVATED and k not in SWEEP)
    if odd: fails.append("V5 not a motivated carry (rulebook T2): " + ", ".join(odd))
    seq = [k for k in tk if k]
    rep = [seq[i] for i in range(1, len(seq)) if seq[i] == seq[i - 1]]
    if rep: fails.append("V5 the same transition twice in a row: " + ", ".join(sorted(set(rep))))
    notes.append("transitions: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
if a.chapter is not None and os.path.exists(LEDGER):
    L = json.load(open(LEDGER)); new = [m for m in L.get("moves", []) if m.get("first_chapter") == a.chapter]
    if len(new) < 2: fails.append(f"V6 chapter {a.chapter} brings {len(new)} new moves to the film (need 2+); add them to MOVES_LEDGER.json")
    notes.append(f"new moves this chapter: {', '.join(m['name'] for m in new)}")
notes.append("grounds: " + " ".join(g[0] for g in grounds))
for n in notes: print("  " + n)
for f in fails: print("FAIL " + f)
print("  ok" if not fails else f"D25 variety: {len(fails)} problem(s)")
sys.exit(1 if fails else 0)
