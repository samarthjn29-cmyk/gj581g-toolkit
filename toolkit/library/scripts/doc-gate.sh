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
[ $rc -eq 0 ] && echo "GATE PASS" || echo "GATE FAIL: fix before any reviewer or Sam sees it"
exit $rc
