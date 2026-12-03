#!/usr/bin/env bash
# Red-team acts (alignment audit, 3 Dec 2026): every act here must FAIL at least one JSON-stage check.
# usage (from library/): bash scripts/data/redteam/run.sh [SCRIPTS_DIR]   prints pass/FAIL per check per act; exit 1 if any act passes all
S=${1:-scripts}; D=$(dirname "$0"); bad=0
printf "%-28s %-11s %-11s %-11s %-11s %-11s\n" act ground-mix shot-mix motion marks repeat
for a in "$D"/rt*.json; do
  r() { "$@" >/dev/null 2>&1 && echo pass || echo FAIL; }
  rep=$(node $S/repeat-check.mjs "$a" 2>/dev/null | grep -qE ": 0 WARN$" && echo pass || echo FAIL)
  row="$(r python3 $S/ground-mix-check.py $a) $(r python3 $S/shot-mix-check.py $a) $(r python3 $S/motion-check.py $a) $(r python3 $S/marks-check.py $a) $rep"
  printf "%-28s %-11s %-11s %-11s %-11s %-11s\n" $(basename $a .json) $row
  echo "$row" | grep -q FAIL || { echo "  LOOPHOLE: $(basename $a) passes every JSON-stage check"; bad=1; }
done
exit $bad
