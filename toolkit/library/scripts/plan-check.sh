#!/usr/bin/env bash
# plan-check.sh ACT.json  -- every check that reads only the act JSON, in seconds, before any still is rendered.
# Why (WCL-E02 act 3 Gate 2, 6 Dec 2026): gate2-qa ran five times (about 6 min each) to find, one run at a time, failures
# the JSON already showed: push > 0.03, LayerStage zoom > 1.5, missing Director's briefs, unregistered sound files, too many
# things on top, an asset repeated without a callback, captions past the frame edge. Rule: run this after every
# make_act*.py change and fix to PLAN PASS before gate2-qa / look-sheet / preflight (WORKFLOW_GUARDS "Plan before stills").
set -u; ACT=$1; fail=0
echo "== gate2-qa, checks without stills"; node scripts/gate2-qa.mjs "$ACT" --plan-only 2>/dev/null | sed -n '/--- critical/,$p'; node scripts/gate2-qa.mjs "$ACT" --plan-only >/dev/null 2>&1 || fail=1
for c in marks-check.py ground-mix-check.py shot-mix-check.py motion-check.py overlay-check.py episode-repeat-check.py text-clash-check.py title-safe-check.py card-overlap-check.py specificity-check.py yardstick-check.py footage-res-check.py devices-check.py look-system-check.py; do
  out=$(python3 scripts/$c "$ACT" 2>&1); rc=$?
  if [ $rc != 0 ]; then fail=1; echo "== $c FAIL"; echo "$out" | grep -E "FAIL|OUTSIDE|CLASH|WARN|^  " | head -12; else echo "== $c ok"; fi
done
node scripts/repeat-check.mjs "$ACT" 2>/dev/null | grep -qE ": 0 WARN$" && echo "== repeat-check ok" || { echo "== repeat-check WARN"; fail=1; }
echo; [ $fail = 0 ] && echo "PLAN PASS (now render stills: gate2-qa, look-sheet, preflight)" || echo "PLAN FAIL"; exit $fail
