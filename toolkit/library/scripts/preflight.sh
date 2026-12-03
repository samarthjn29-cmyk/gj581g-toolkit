#!/usr/bin/env bash
# Look-sheet preflight (Sam, 3 Dec 2026: "make sure these mistakes go away"). Run before ANY look sheet goes to Sam.
# usage: scripts/preflight.sh src/episodes/epXX-actYY.json qa/<EP>-actYY [stills_dir]
# Exit 0 only when every hard check passes. Claude never sends a look sheet that fails it.
set -u; ACT=$1; QA=$2; ST=${3:-$QA/stills}; fail=0
echo "== marks leave before the cut"; python3 scripts/marks-check.py "$ACT" || fail=1
echo "== what is behind the subject (ground mix)"; python3 scripts/ground-mix-check.py "$ACT" | grep -E "FAIL|ground mix" || true; python3 scripts/ground-mix-check.py "$ACT" >/dev/null || fail=1
echo "== repeats"; node scripts/repeat-check.mjs "$ACT" 2>/dev/null | tail -3; node scripts/repeat-check.mjs "$ACT" 2>/dev/null | grep -q "0 WARN" || { echo "repeat check not clean"; fail=1; }
echo "== grounds (look-sheet tiles)"; rm -rf /tmp/pf_tiles; mkdir -p /tmp/pf_tiles
python3 - "$QA/look_sheet.jpg" <<'PY'
import sys
from PIL import Image
im=Image.open(sys.argv[1]); W,H=im.size; cw=W//4; k=0
for r in range(H//300):
    for c in range(4):
        t=im.crop((c*cw,r*300,c*cw+cw,r*300+270))
        if t.convert('L').getextrema()[1]>20: k+=1; t.save(f'/tmp/pf_tiles/t{k:02d}.png')
PY
python3 scripts/ground-flat-check.py /tmp/pf_tiles | grep -E "PLAIN|frames"; python3 scripts/ground-flat-check.py /tmp/pf_tiles | tail -1 | grep -q "^0 " || fail=1
echo "== colour and contrast (dull frames, act palette)"; python3 scripts/colour-range-check.py /tmp/pf_tiles | grep -E "FLAT|ONE-TONE|NO-ACCENT|ACT FAIL|dull frames" || true; python3 scripts/colour-range-check.py /tmp/pf_tiles >/dev/null || fail=1
echo "== frame fill (FAIL on SPARSE, Sam 3 Dec)"; python3 scripts/frame-fill-check.py /tmp/pf_tiles | grep -E "SPARSE|frames"; python3 scripts/frame-fill-check.py /tmp/pf_tiles | grep -q SPARSE && fail=1
echo "== six-channel table present"; test -s "$QA/six_channel_check.md" && ! grep -q "| FIX" "$QA/six_channel_check.md" || { echo "six_channel_check.md missing or has FIX rows"; fail=1; }
echo; [ $fail = 0 ] && echo "PREFLIGHT PASS" || echo "PREFLIGHT FAIL"; exit $fail
