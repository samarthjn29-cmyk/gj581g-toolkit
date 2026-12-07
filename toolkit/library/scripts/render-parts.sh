#!/usr/bin/env bash
# Render an act in parts (Sam, 2 Dec 2026: "Going forward always do the render in parts").
# Each part is its own render job (well under the 2 h background limit), muted; the sound track is built
# separately with ffmpeg from the act's audio cues; the parts are joined losslessly.
# usage: scripts/render-parts.sh ACT.json OUTNAME [FRAMES_PER_PART=2000]   (run each part as its own background job:
#        scripts/render-parts.sh ACT.json OUTNAME 2000 --part N  renders only part N; --join joins existing parts)
set -euo pipefail
ACT=$1; NAME=$2; PER=${3:-2000}; MODE=${4:-all}; N=${5:-}
TOTAL=$(python3 -c "import json;d=json.load(open('$ACT'));print(round(max(b.get('endSec',b.get('end',0)) for b in d['beats'])*30))" 2>/dev/null || echo 0)
mkdir -p out
parts=$(( (TOTAL + PER - 1) / PER ))
render(){ s=$(( ($1-1)*PER )); e=$(( $1*PER-1 )); [ $e -ge $((TOTAL-1)) ] && e=$((TOTAL-1));
  # one render at a time on this box (7 Dec 2026: three part jobs started together, part 2 was SIGKILLed at frame 2626); later parts queue on the lock
  flock /tmp/remotion-render.lock npx remotion render Episode out/${NAME}_part$1.mp4 --props=$ACT --concurrency=1 --gl=swangle --muted --frames=$s-$e; }
if [ "$MODE" = "--part" ]; then render $N; exit; fi
if [ "$MODE" = "all" ]; then for i in $(seq 1 $parts); do render $i; done; fi
: > out/${NAME}_parts.txt; for i in $(seq 1 $parts); do echo "file '${NAME}_part$i.mp4'" >> out/${NAME}_parts.txt; done
ffmpeg -loglevel error -y -f concat -safe 0 -i out/${NAME}_parts.txt -c copy out/${NAME}_video.mp4
echo "parts=$parts total_frames=$TOTAL -> out/${NAME}_video.mp4 (now build the sound track and run mix-act-bed.py)"
