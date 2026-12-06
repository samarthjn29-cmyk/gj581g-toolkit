#!/usr/bin/env python3
"""Fetch the real 2-degree cone fundamentals (Stockman & Sharpe 2000, CVRL, linear energy, 1 nm) and save them as JSON for the cone-curve plate and the ConeCurveChart.
  python3 scripts/assets/cvrl_cones.py [OUT.json]     default public/assets/data/cvrl_cones_2deg.json
Source: http://www.cvrl.org/database/data/cones/linss2_10e_1.csv  (Colour & Vision Research Laboratory, UCL). Columns: wavelength nm, L, M, S."""
import json, os, sys, urllib.request
URL = "http://www.cvrl.org/database/data/cones/linss2_10e_1.csv"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "public/assets/data/cvrl_cones_2deg.json")
raw = urllib.request.urlopen(URL, timeout=30).read().decode()
rows = []
for ln in raw.splitlines():
    p = [x.strip() for x in ln.split(",")]
    if len(p) >= 3 and p[0].replace(".", "").isdigit():
        f = lambda s: float(s) if s else 0.0
        rows.append([int(float(p[0])), f(p[1]), f(p[2]), f(p[3]) if len(p) > 3 else 0.0])
d = {"source": URL, "credit": "Stockman & Sharpe (2000), 2-degree cone fundamentals, CVRL (cvrl.org)", "columns": ["nm", "L", "M", "S"], "rows": rows}
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); json.dump(d, open(out, "w"))
pk = lambda i: max(rows, key=lambda r: r[i])[0]
print(f"{len(rows)} rows {rows[0][0]}-{rows[-1][0]} nm; peaks L {pk(1)} M {pk(2)} S {pk(3)} nm -> {out}")
