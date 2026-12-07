#!/bin/sh
# One command for the act checks Sam asked to be routine (7 Dec 2026): story counts R1-R4 + END (story_metrics.py)
# and the repeat check R8 with the U2 callback and U3 handle notes (repeat_check.py). Exit 1 if either fails.
# Usage: act_check.sh SCRIPT.json [ACTS e.g. 4,5,6,7]
S="$1"; A="${2:-}"; D="$(dirname "$0")"; rc=0
[ -n "$A" ] && AA="--acts $A" || AA=""
python3 "$D/story_metrics.py" "$S" $AA --lines || rc=1
echo; python3 "$D/repeat_check.py" "$S" $AA --lines || rc=1
exit $rc
