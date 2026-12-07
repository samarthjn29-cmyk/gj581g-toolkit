#!/usr/bin/env bash
# Look-sheet preflight (Sam, 3 Dec 2026: "make sure these mistakes go away"). Run before ANY look sheet goes to Sam.
# usage: scripts/preflight.sh src/episodes/epXX-actYY.json qa/<EP>-actYY [stills_dir]
# Exit 0 only when every hard check passes. Claude never sends a look sheet that fails it.
# The ground, shot-mix and colour gates are measured on the six channels: rules/CHANNEL_GRAMMAR.md (3 Dec 2026).
set -u; ACT=$1; QA=$2; ST=${3:-$QA/stills}; fail=0
echo "== rulebook age"; python3 - <<'PY'
import json,datetime
d=json.load(open('scripts/data/channel_grammar_bands.json')); m=datetime.date.fromisoformat(d.get('measured_on','2000-01-01'))
age=(datetime.date.today()-m).days
print(f"channel grammar measured {m} ({age} days ago; refresh due after {d.get('max_age_days',60)})" + ("  WARN: STALE - run the grammar refresh before Gate 2 sign-off" if age>d.get('max_age_days',60) else ""))
PY
echo "== marks leave before the cut"; python3 scripts/marks-check.py "$ACT" || fail=1
LINOACT=$(python3 -c "import json,sys;print(1 if json.load(open(sys.argv[1])).get('themeId')=='LOK-039' else 0)" "$ACT")
if [ "$LINOACT" = 1 ]; then echo "== ground mix and shot mix: skipped on a linocut act (LINOCUT_STYLE.md section 6; judged by the paper gate and the Designer)"; else
echo "== what is behind the subject, against the channels (CHANNEL_GRAMMAR tables C, D, F)"; python3 scripts/ground-mix-check.py "$ACT" | grep -E "FAIL|WARN|% of screen|ground mix|^overrides" || true; python3 scripts/ground-mix-check.py "$ACT" >/dev/null || fail=1
echo "== shot-type mix, against the channels (CHANNEL_GRAMMAR table B)"; python3 scripts/shot-mix-check.py "$ACT" | grep -E "^(WARN|FAIL):|shot mix|drawn scene|overrides" || true; python3 scripts/shot-mix-check.py "$ACT" >/dev/null || fail=1
fi
echo "== joins and motion (motion study 3 Dec)"; python3 scripts/motion-check.py "$ACT" | grep -E "^joins|FAIL|WARN" ; python3 scripts/motion-check.py "$ACT" >/dev/null || fail=1
echo "== what sits on top of the picture, against the channels (CHANNEL_GRAMMAR 'What sits on top')"
ov=$(python3 scripts/overlay-check.py "$ACT" $( [ -d "$QA/look_sheet_frames" ] && echo --frames "$QA/look_sheet_frames" )); orc=$?
echo "$ov" | grep -E "^act:|^ACT|^FAIL|pixel helper|^overlay check"; [ $orc = 0 ] || fail=1
echo "== repeats"; node scripts/repeat-check.mjs "$ACT" 2>/dev/null | grep -E "WARN|Repeat check"; node scripts/repeat-check.mjs "$ACT" 2>/dev/null | grep -qE ": 0 WARN$" || { echo "repeat check not clean"; fail=1; }  # ': 0 WARN$' (alignment audit 3 Dec: '0 WARN' also matched '10 WARN')
echo "== repeats across the episode (Sam, 4 Dec 2026: repeat an asset only for a purpose only it can serve; stock never repeats)"; erc=$(python3 scripts/episode-repeat-check.py "$ACT"); [ $? = 0 ] || fail=1; echo "$erc" | grep -vE "^  INFO"
echo "== same subject or look as an earlier act (Sam, 7 Dec 2026: same map, old lab stock, same note style)"; python3 scripts/look-repeat-check.py "$ACT" || fail=1
echo "== texts sharing a spot (Sam, 6 Dec 2026: \"the characters clash with each other\"; exits included)"; python3 scripts/text-clash-check.py "$ACT" || fail=1
echo "== title-safe (WCL-E02 act 3 Gate 2, 6 Dec 2026: captions ran off the bottom edge; every text inside x 96-1824, y 54-1026)"; python3 scripts/title-safe-check.py "$ACT" || fail=1
echo "== one look for the episode (Sam, 7 Dec 2026: look system; acts drift otherwise)"; python3 scripts/look-system-check.py "$ACT" || fail=1
echo "== marks off the cards (Sam, Gate 2 6 Dec 2026: \"Red dot is also coming on Dalton's photo\")"; python3 scripts/card-overlap-check.py "$ACT" || fail=1
echo "== picture specificity (Sam, 6 Dec 2026: generic stock at most 20% of an act, never under a caption; blind-panel study)"; python3 scripts/specificity-check.py "$ACT" || fail=1
echo "== yardstick (Sam, 6 Dec 2026: no honesty tags, one sentence caption per 30 s, no questions on screen, layered maps)"; python3 scripts/yardstick-check.py "$ACT" || fail=1
echo "== footage resolution (Sam, 6 Dec 2026: 1080p+ for anything that fills the frame)"; python3 scripts/footage-res-check.py "$ACT" | grep -v "^WARN" || true; python3 scripts/footage-res-check.py "$ACT" >/dev/null || fail=1
echo "== the channels' devices (Sam, 6 Dec 2026: a person's name in the name chip)"; python3 scripts/devices-check.py "$ACT" || fail=1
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
LINO=$(python3 -c "import json,sys;a=json.load(open(sys.argv[1]));print(1 if a.get('themeId')=='LOK-039' or any(b.get('themeId')=='LOK-039' for b in a['beats'][1:]) else 0)" "$ACT")
if [ "$LINO" = 1 ]; then   # linocut act (LOK-039, LINOCUT_STYLE.md section 6): the dark-frame dull/plain/sparse gates misfire on paper
  echo "== linocut paper gate (inks only, paper ground, inked, value range, saffron share)"; python3 scripts/lino-check.py "$ACT" "$QA" | grep -E "FAIL|WARN|lino check"; python3 scripts/lino-check.py "$ACT" "$QA" >/dev/null || fail=1
else
  python3 scripts/ground-flat-check.py /tmp/pf_tiles | grep -E "PLAIN|frames|ACT"; python3 scripts/ground-flat-check.py /tmp/pf_tiles >/dev/null || fail=1   # act rate against the channels (6 Dec 2026 late)
  echo "== colour and contrast (dull frames, act palette)"; SP=$(python3 -c "import json,sys;a=json.load(open(sys.argv[1]));b=a['beats'];import glob;n=len(glob.glob('/tmp/pf_tiles/*.png')) or 1;print(round((b[-1]['start']+b[-1]['dur'] if 'dur' in b[-1] else b[-1].get('end',204))/n,2))" "$ACT" 2>/dev/null || echo 6); EX=$(python3 scripts/dull-exempt-tiles.py "$ACT" "$QA" /tmp/pf_tiles); python3 scripts/colour-range-check.py /tmp/pf_tiles --spacing $SP ${EX:+--exempt $EX} | grep -E "FLAT|ONE-TONE|NO-ACCENT|ACT FAIL|ACT WARN|dull frames" || true; python3 scripts/colour-range-check.py /tmp/pf_tiles --spacing $SP ${EX:+--exempt $EX} >/dev/null || fail=1   # real pages/photos exempt from the dull share (Sam, 7 Dec 2026)   # run in seconds against the channels (6 Dec 2026 late)
  echo "== frame fill (FAIL on SPARSE, Sam 3 Dec)"; python3 scripts/frame-fill-check.py /tmp/pf_tiles | grep -E "SPARSE|frames|ACT"; python3 scripts/frame-fill-check.py /tmp/pf_tiles >/dev/null 2>&1 || fail=1   # act rate against the channels (6 Dec 2026 late)
fi
echo "== six-channel table with reference pairs (DESIGNER.md)"; if test -s "$QA/six_channel_check.md" && ! grep -q "| FIX" "$QA/six_channel_check.md"; then
  grep -qi "reference" "$QA/six_channel_check.md" || { echo "six_channel_check.md has no reference-pair column (closest channel frame per shot, CHANNEL_GRAMMAR examples)"; fail=1; }
else echo "six_channel_check.md missing or has FIX rows"; fail=1; fi
echo "== look-alike frames (non-adjacent shots, incl. map returns by camera)"; python3 scripts/lookalike-check.py "$QA" "$ACT" | tail -4; python3 scripts/lookalike-check.py "$QA" "$ACT" >/dev/null || fail=1
echo "== reference pairs (each frame beside the closest channel frames of its type)"
[ -d /home/claude/reflib ] || python3 scripts/ref-library-build.py >/dev/null 2>&1 || echo "reference library missing: stage REF_frames.zip from G: Video Reference Library"
python3 scripts/reference-pairs.py "$ACT" "$QA" | tail -1; python3 scripts/reference-pairs.py "$ACT" "$QA" >/dev/null || fail=1
echo; [ $fail = 0 ] && echo "PREFLIGHT PASS" || echo "PREFLIGHT FAIL"; exit $fail
