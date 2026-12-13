#!/usr/bin/env bash
# Self-test for film_engine.py: caching, a line moving, a param change, a killed render, a time budget.
# usage: engine_demo/test-film-engine.sh   (about 1 minute; needs ffmpeg, numpy, Pillow)
set -u; cd "$(dirname "$0")"; OUT=$(mktemp -d); fail=0
FE="python3 ../film_engine.py plan.json --builder doc_demo.py --out $OUT --timeline"
n() { grep -c "^  rendered" <<<"$1"; }
check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 (got $2, want $3)"; fail=1; fi; }
r=$($FE timeline.json render);            check "first render renders all 4 shots" "$(n "$r")" 4
r=$($FE timeline.json render);            check "second run renders nothing" "$(n "$r")" 0
r=$($FE timeline_b.json render);          check "line d-02 moves 0.5 s: only S01 (longer) and S02 (its dissolve shows S01) re-render" "$(n "$r")" 2
r=$($FE timeline.json render);            check "moving it back: all cached" "$(n "$r")" 0
cp plan.json "$OUT/plan.bak"; sed -i 's/"mark_word": "red"/"mark_word": "geranium"/' plan.json
r=$($FE timeline.json render);            check "one param changed on S03: only S03 re-renders" "$(n "$r")" 1
cp "$OUT/plan.bak" plan.json
$FE timeline.json render --force S01 >/dev/null & P=$!; sleep 2.5; kill -9 $P 2>/dev/null; wait $P 2>/dev/null
r=$($FE timeline.json render);            check "killed mid-shot: the next run cleans up and renders S01 again" "$(n "$r")" 1
$FE timeline.json render --force S00,S01,S02,S03 --budget 3 >/dev/null; check "a 3 s budget stops early with exit 3" "$?" 3
r=$($FE timeline.json all);               check "all: finishes the rest, writes meta and picture" "$(grep -c 'picture.mp4: 292 frames (ok)' <<<"$r")" 1
check "meta carries the plan's job and the recipe's underline" "$(python3 -c "import json;s=json.load(open('$OUT/ch99_meta.json'))['shots'][1];print(s['job'], s['text'][0]['kind'])")" "show the page underline"
check "the ink sound sits on 'window' in film time" "$(python3 -c "import json;print(json.load(open('$OUT/cues.json'))['sfx'][0]['t'])")" "3.75"
rm -rf "$OUT"; [ $fail = 0 ] && echo "ENGINE TEST PASS" || echo "ENGINE TEST FAIL"; exit $fail
