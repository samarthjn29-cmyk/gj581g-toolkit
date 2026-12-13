#!/usr/bin/env bash
# Film documentary gate (first built for WCL-FILM) (Sam, 10 Dec 2026: "How will you make sure that this doesn't get repeated?").
# Enforces library/rules/CHANNEL_RULEBOOK.md plus the film's style sheet library/rules/films/<film>_STYLE.md (13 Dec 2026). Every chapter cut passes this before any reviewer or Sam
# sees it; the hand-off pastes its output.
# usage: CUT=chapter_cut.mp4 WORDS=voice_words.json BUILDER=doc_chN.py MIX=mix_chN.py REGISTRY_DUMP=registry_dump.json [ALLOW=12.0-14.5,...] \
#        [VOICE=voice_stem.wav VOICE_AT=0 JOINS=joins.json FACTCHECK=film_factcheck.csv] \
#        doc-gate.sh RENDER_DIR FILM_SO_FAR.mp4 [chapter metas...]   (defaults: RENDER_DIR/ch*_meta.json)
# D40 (rulebook v9, 13 Dec 2026): taste review of the stills (STILLS_DIR=), required from chapter 7.
# D34-D37 (rulebook v8, 13 Dec 2026): cut scan, sound sync, on-screen numbers, voice splices. Required from chapter 7;
# for earlier chapters they run when their inputs are set. VOICE is the voice exactly as the mix lays it (film time from
# VOICE_AT, default 0, matching WORDS); JOINS the splice times in the voice file's own time (a JSON list, or "none").
# CUT is the chapter's own mixed cut (or the voice-only picture draft, with DRAFT=1); the motion watch (D27) and its signed watch
# sheet (D28, CUT's folder/watch/WATCH.md) are part of the gate: without them the gate cannot pass.
set -u
R="$1"; FILM="$2"; shift 2
METAS=("$@"); [ ${#METAS[@]} -eq 0 ] && METAS=("$R"/ch*_meta.json)
HERE="$(cd "$(dirname "$0")" && pwd)"; rc=0
RULES="$HERE/../rules"; RB="$RULES/CHANNEL_RULEBOOK.md"
ver() { sed -n 's/^\*\*\(Rulebook\|Style sheet\) version:\*\* *\([^ ]*\).*/\2/p' "$1" | head -1; }
RBV=$(ver "$RB")
FILMID=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1])).get('film','WCL-FILM'))" "${METAS[0]}")
SS="$RULES/films/${FILMID}_STYLE.md"; SSV=$( [ -f "$SS" ] && ver "$SS" )
# machine overrides from the style sheet's ```gate block (rulebook: only where the sheet says so)
gate_opt() { [ -f "$SS" ] && awk '/^```gate/{f=1;next} /^```/{f=0} f' "$SS" | sed -n "s/^$1: *//p" | head -1; }
PAUSE_MAX=$(gate_opt pause_max); TRANS_MAX=$(gate_opt trans_max); MARKING=$(gate_opt marking_rgb | tr -d " ")
echo "== D0 (two layers read: rulebook $RBV + ${FILMID} style sheet ${SSV:-MISSING}${PAUSE_MAX:+, pause_max $PAUSE_MAX}${TRANS_MAX:+, trans_max $TRANS_MAX})"
[ -f "$SS" ] || { echo "FAIL D0 no style sheet $SS: start one from films/_TEMPLATE_STYLE.md"; rc=1; }
for m in "${METAS[@]}"; do
  read -r v sv < <(python3 -c "import json,sys; j=json.load(open(sys.argv[1])); print(j.get('rulebook','none'), j.get('style_sheet','none'))" "$m")
  if [ "$v" != "$RBV" ] || [ "$sv" != "$SSV" ]; then
    echo "FAIL D0 $(basename "$m") built against rulebook $v / style sheet $sv; current: $RBV / $SSV. Read both, apply what changed, then set META['rulebook'] and META['style_sheet']"; rc=1
  else echo "  ok $(basename "$m")"; fi
done
echo "== D1-D18, D23 (camera, text, pace, move variety)"; python3 "$HERE/lino-doc-check.py" "${METAS[@]}" || rc=1
for m in "${METAS[@]}"; do
  echo "== D19-D22 (repeats, dull, cards, idle): $(basename "$m")"
  python3 "$HERE/doc-picture-check.py" "$m" "$R/f" --film "$FILM" || rc=1
done
for m in "${METAS[@]}"; do
  chn=$(basename "$m" | sed -n 's/^ch\([0-9]*\)_meta.json$/\1/p')
  echo "== D25 (variety: lookalikes, grounds, stillness, hard cuts by default, new moves): $(basename "$m")"
  python3 "$HERE/variety-check.py" "$m" "$R/f" ${chn:+--chapter $chn} ${TRANS_MAX:+--trans-max $TRANS_MAX} || rc=1
done
echo "== D32 registry refresh (from a fresh Master_Asset_Registry dump, so the check never runs on a stale copy)"
if [ -z "${REGISTRY_DUMP:-}" ]; then
  echo "FAIL D32 set REGISTRY_DUMP=<today's get_values dump of Master_Asset_Registry!A1:Y (Sheets connector)>"; rc=1
elif [ -n "$(find "$REGISTRY_DUMP" -mmin +720 2>/dev/null)" ]; then
  echo "FAIL D32 $REGISTRY_DUMP is more than 12 hours old: dump the registry again"; rc=1
else (cd "$HERE/.." && node scripts/registry-build.mjs "$REGISTRY_DUMP" | head -1) || rc=1; fi
REAL_TYPES=$(gate_opt real_types | tr -d " "); REAL_MIN=$(gate_opt real_min); REAL_MIN_SCI=$(gate_opt real_min_science)
for m in "${METAS[@]}"; do
  echo "== D30-D33 (real material share, dated pictures, registry, shot plan: job / what changes / layers): $(basename "$m")"
  python3 "$HERE/rules-check.py" "$m" ${WORDS:+--words "$WORDS"} ${BUILDER:+--builder "$BUILDER"} ${MIX:+--mix "$MIX"} ${REAL_TYPES:+--real-types $REAL_TYPES} \
    ${REAL_MIN:+--real-min $REAL_MIN} ${REAL_MIN_SCI:+--real-min-science $REAL_MIN_SCI} || rc=1
done
echo "== D26 (colour harmony vs the film: families <= 3, loud <= 25%; report): $(basename "$FILM")"
python3 "$HERE/harmony-check.py" "$FILM" --every 2 | tail -1
echo "== D24 (no light sweeps)"
python3 -c "
import sys, numpy as np; sys.path.insert(0, '$HERE/../../episodes_src/WCL-FILM/gate2')
from PIL import Image; import doc_life as L
im = Image.new('RGB', (1920, 1080), (200, 190, 170)); out = L.glint(im, (0, 0, 1920, 1080), 0.5)
d = np.abs(np.asarray(out, float) - np.asarray(im, float)).max(); print('  ok' if d == 0 else 'FAIL D24 glint draws a light sweep (retired by Sam, 10 Dec 2026)'); sys.exit(1 if d else 0)" || rc=1
if [ -z "${CUT:-}" ]; then
  echo "FAIL D27/D28 not run: set CUT=<the chapter cut .mp4> (and WORDS=<voice words .json>); nothing reaches a reviewer or Sam without the motion watch"; rc=1
else
  W="$(dirname "$CUT")/watch"
  echo "== D27 (motion watch: sweeps, particles, tilt, pauses, silence, underline sync, named colours) -> $W"
  python3 "$HERE/motion-watch.py" "$CUT" --out "$W" ${WORDS:+--words "$WORDS"} --meta "${METAS[0]}" ${ALLOW:+--allow "$ALLOW"} ${PAUSE_MAX:+--pause-max $PAUSE_MAX} ${MARKING:+--marking $MARKING} || rc=1
  echo "== D28 (every shot watched in motion and signed: $W/WATCH.md)"
  python3 "$HERE/motion-watch.py" --signoff "$W/WATCH.md" || rc=1
  if [ -n "${DRAFT:-}" ]; then echo "== D29 loudness skipped (DRAFT=1: picture draft, no sound)"
  else
    echo "== D29 (loudness -16 LUFS +-1, true peak <= -1.5 dB)"
    ffmpeg -nostats -hide_banner -i "$CUT" -af ebur128=peak=true -f null - 2>&1 | python3 -c "
import re, sys; t = sys.stdin.read(); s = t[t.rfind('Summary:'):]
I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', s).group(1)); P = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', s).group(1))
bad = abs(I + 16) > 1 or P > -1.5
print(f'  integrated {I:.1f} LUFS, true peak {P:.1f} dBFS' + ('  FAIL D29 (N5: -16 LUFS, TP -1.5)' if bad else '  ok')); sys.exit(1 if bad else 0)" || rc=1
  fi
fi
CHN=$(python3 -c "import json,sys,re; j=json.load(open(sys.argv[1])); print(j.get('chapter') or (re.findall(r'ch(\\d+)_meta', sys.argv[1]) or [0])[0])" "${METAS[0]}")
need() { if [ "${CHN:-0}" -ge 7 ]; then echo "FAIL $1 not run: set $2 (required from chapter 7, rulebook v8)"; rc=1; else echo "  skipped: set $2 to run it (required from chapter 7)"; fi; }
if [ -n "${CUT:-}" ]; then
  echo "== D34 (cut scan: lengths, sound present, unplanned black; held picture, quiet, loud jumps; a frame per sentence) -> $(dirname "$CUT")/scan"
  python3 "$HERE/cut-scan.py" "$CUT" --out "$(dirname "$CUT")/scan" --meta "${METAS[0]}" ${WORDS:+--words "$WORDS"} ${DRAFT:+--draft} || rc=1
fi
echo "== D35 (sound sync: the voice in the cut sits where the word file says, window by window)"
if [ -n "${CUT:-}" ] && [ -n "${VOICE:-}" ] && [ -z "${DRAFT:-}" ]; then python3 "$HERE/av-sync-check.py" "$CUT" "$VOICE" --at "${VOICE_AT:-0}" || rc=1
elif [ -n "${DRAFT:-}" ]; then echo "  skipped (DRAFT=1: no sound)"; else need D35 "CUT= and VOICE=<voice stem as mixed>"; fi
echo "== D36 (every number on screen is said or fact-checked)"
if [ -n "${WORDS:-}" ] && [ -n "${FACTCHECK:-}" ]; then
  for m in "${METAS[@]}"; do python3 "$HERE/onscreen-facts.py" "$m" --words "$WORDS" --factcheck "$FACTCHECK" ${CUT:+--cut "$CUT"} || rc=1; done
else need D36 "WORDS= and FACTCHECK=<the film's factcheck CSV>"; fi
echo "== D37 (voice splices: no clipped or doubled word at a join)"
if [ "${JOINS:-}" = "none" ]; then echo "  no joins in this voice"
elif [ -n "${VOICE:-}" ] && [ -n "${JOINS:-}" ] && [ -n "${WORDS:-}" ]; then python3 "$HERE/splice-check.py" "$VOICE" --joins "$JOINS" --words "$WORDS" --words-offset "-${VOICE_AT:-0}" --out "$(dirname "${CUT:-$VOICE}")/scan" || rc=1
else need D37 "VOICE=, WORDS= and JOINS=<splice times, or none>"; fi
echo "== D40 (taste review: the Sam reviewer passed the stills Sam saw, against the current taste board)"
if [ -n "${STILLS_DIR:-}" ]; then python3 "$HERE/taste/taste-gate.py" check "$STILLS_DIR" || rc=1
else need D40 "STILLS_DIR=<the stills folder Sam approved, holding taste_review.json>"; fi
[ $rc -eq 0 ] && echo "GATE PASS" || echo "GATE FAIL: fix before any reviewer or Sam sees it"
exit $rc
