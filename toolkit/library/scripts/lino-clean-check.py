#!/usr/bin/env python3
"""Cleanliness check for linocut stills (WCL-FILM v4; study styles/LINOCUT_CLEANLINESS_STUDY_2026-12-08.md).
  python3 scripts/lino-clean-check.py STILLS_DIR
Reads the "layout" block the generator writes in still_<shot>_<pct>.json (every visible piece's footprint):
  CL2 a cut-out (figure / reink / rgba) has no straight crop edge of 60 px or more and no stray fragments;
  CL5 two pieces either keep 40 px apart or are declared touching (touch(S, a, b): held, stacked, a highlight on its
      page); a word block keeps 30 px from every other piece; a piece keeps 40 px from the frame edge unless it bleeds
      10% of its size off it (no tangents);
  CL6 at most 3 made elements (pieces of one photo, one repeated group, tags and highlights count once / not at all);
  CL9 no camera push in a shot with a word block (the push crops the words).
Exit 1 on any FAIL; an empty input FAILs."""
import glob, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D = sys.argv[1]; fails = n = 0
def mask(p):
    a = np.asarray(Image.open(p["alpha"]), float) > 127; m = np.zeros((270, 480), bool)
    x0, y0 = p["box"][0] // 4, p["box"][1] // 4; h, w = a.shape
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(480, x0 + w), min(270, y0 + h)
    if X1 > X0 and Y1 > Y0: m[Y0:Y1, X0:X1] = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    return m
for jp in sorted(glob.glob(os.path.join(D, "still_*.json"))):
    J = json.load(open(jp)); L = J.get("layout")
    if not L: continue
    n += 1; tag = os.path.basename(jp)[6:-5]; issues = []
    hole = L.get("hole")                                                  # v4.2 print on its mat (study B): the window is the frame,
    P = [p for p in L["pieces"] if not p["name"].startswith("hl") and not p.get("is_mat") and not p.get("on_mat")]   # margin words sit outside the picture
    FX0, FY0, FX1, FY1 = hole if hole else (0, 0, 1920, 1080)
    touch = {tuple(t) for t in L["touch"]}
    for p in P:
        if p["kind"] in ("figure", "reink", "rgba"):
            x0_, y0_, x1_, y1_ = p["box"]
            inside = [y0_ >= FY0, y1_ <= FY1, x0_ >= FX0, x1_ <= FX1]          # top, bottom, left, right edge of the piece inside the frame
            worst = max([r for r, ins in zip(p["cut_runs"], inside) if ins] or [0])
            if worst >= 60 and not p.get("allowed_cut"): issues.append(f"CL2 {p['name']}: straight cut edge {worst} px inside the frame")
            if p["frags"]: issues.append(f"CL2 {p['name']}: {p['frags']} stray fragment(s)")
        x0, y0, x1, y1 = p["box"]; w, h = x1 - x0, y1 - y0
        if w >= (FX1 - FX0) - 100 or h >= 0.9 * (FY1 - FY0): continue         # a full-bleed picture (or a page filling the window)                               # a full-bleed picture
        for lo, hi, size, e0, edge in ((x0, x1, w, FX0, FX1), (y0, y1, h, FY0, FY1)):
            for near, out in ((lo - e0, e0 - lo), (edge - hi, hi - edge)):
                if 0 <= near < 40 and not p["tag"]: issues.append(f"CL5 {p['name']}: {near} px from the frame edge (keep 40 or bleed)")
                elif 0 < out < 0.10 * size and p["kind"] not in ("figure", "reink") : issues.append(f"CL5 {p['name']}: bleeds only {out} px (a tangent)")
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    g_of = {p["name"]: p["group"] for p in P}                            # touches name pieces; elements are counted by group
    for a_, b_ in touch:
        par[f(g_of.get(a_, a_))] = f(g_of.get(b_, b_))
    import re as _re
    groups = {}
    for p in P: groups.setdefault(p["group"], []).append(p)
    G = list(groups)
    M = {g: np.any([mask(p) for p in groups[g]], axis=0) for g in G}
    for i in range(len(G)):
        for k in range(i + 1, len(G)):
            a, b = G[i], G[k]
            if any(tuple(sorted((x["name"], y["name"]))) in touch for x in groups[a] for y in groups[b]): continue
            words = any(p["kind"] in ("caption", "words") for p in groups[a] + groups[b])
            need = (30 if words else 40) / 4
            if (M[a] & M[b]).any(): issues.append(f"CL5 {a} and {b} overlap"); continue
            dist = nd.distance_transform_edt(~M[a])[M[b]]
            if dist.size and dist.min() < need: issues.append(f"CL5 {a} and {b}: {int(dist.min() * 4)} px apart (< {int(need * 4)})")
    made = {f(g) for g in G if not any(p["tag"] for p in groups[g])}
    if len(made) > 3: issues.append(f"CL6 {len(made)} elements: {', '.join(sorted(made))}")
    if L["camera"] and not hole and any(p["kind"] == "caption" and not p["tag"] for p in P): issues.append("CL9 a camera push in a shot with a word block")
    if issues: fails += 1; print(f"FAIL {tag}: " + " | ".join(issues))
if n == 0: print("FAIL: no layout blocks found"); sys.exit(1)
print(f"\n{n} stills checked, {fails} FAIL" + ("" if fails else ": PASS")); sys.exit(1 if fails else 0)
