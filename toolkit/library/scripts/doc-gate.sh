#!/usr/bin/env bash
# WCL-FILM documentary gate (Sam, 10 Dec 2026: "How will you make sure that this doesn't get repeated?").
# Every chapter cut passes this before any reviewer or Sam sees it; the hand-off pastes its output.
# usage: doc-gate.sh RENDER_DIR FILM_SO_FAR.mp4 [chapter metas...]   (defaults: RENDER_DIR/ch*_meta.json)
set -u
R="$1"; FILM="$2"; shift 2
METAS=("$@"); [ ${#METAS[@]} -eq 0 ] && METAS=("$R"/ch*_meta.json)
HERE="$(cd "$(dirname "$0")" && pwd)"; rc=0
echo "== D1-D18, D23 (camera, text, pace, move variety)"; python3 "$HERE/lino-doc-check.py" "${METAS[@]}" || rc=1
for m in "${METAS[@]}"; do
  echo "== D19-D22 (repeats, dull, cards, idle): $(basename "$m")"
  python3 "$HERE/doc-picture-check.py" "$m" "$R/f" --film "$FILM" || rc=1
done
echo "== D24 (no light sweeps)"
python3 -c "
import sys, numpy as np; sys.path.insert(0, '$HERE/../../episodes_src/WCL-FILM/gate2')
from PIL import Image; import doc_life as L
im = Image.new('RGB', (1920, 1080), (200, 190, 170)); out = L.glint(im, (0, 0, 1920, 1080), 0.5)
d = np.abs(np.asarray(out, float) - np.asarray(im, float)).max(); print('  ok' if d == 0 else 'FAIL D24 glint draws a light sweep (retired by Sam, 10 Dec 2026)'); sys.exit(1 if d else 0)" || rc=1
[ $rc -eq 0 ] && echo "GATE PASS" || echo "GATE FAIL: fix before any reviewer or Sam sees it"
exit $rc
