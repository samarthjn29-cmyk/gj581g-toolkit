#!/usr/bin/env bash
# WCL-E02 act 3 Gate 3 (7 Dec 2026): picture parts -> joined -> 3 s last-frame hold (music-only tail, as act 2)
# -> raw sound from the act file -> MUS-022 bed in the 300-4000 Hz pocket -> -16 LUFS, TP <= -1.5.
# Run from toolkit/library. Needs: out/<NAME>_part1..4.mp4 (scripts/render-parts.sh, one part at a time),
# public/music/E02_act3_bed_suno.wav (MUS-022 flac extended: scripts/extend-bed.py BED OUT 204.12 -> 207.6 s).
# Dips: four short ones where the phone check heard the bed over the voice (50.4, 56.6, 72.0, 128.0-134.0 s);
# with them the phone check misses 7 of 541 words, fewer than with no bed at all (15: transcription noise).
set -euo pipefail
NAME=${1:-WCL-E02-act03_v8}
ACT=src/episodes/ep02-act03.json
HOLD=3.0
if [ -f out/${NAME}_part1.mp4 ]; then   # a full render in parts; a render-changed splice is passed as out/${NAME}_video.mp4 instead
  : > out/${NAME}_parts.txt; for i in 1 2 3 4; do echo "file '${NAME}_part$i.mp4'" >> out/${NAME}_parts.txt; done
  ffmpeg -loglevel error -y -f concat -safe 0 -i out/${NAME}_parts.txt -c copy out/${NAME}_video.mp4
fi
ffmpeg -loglevel error -y -i out/${NAME}_video.mp4 -vf "tpad=stop_mode=clone:stop_duration=${HOLD}" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -r 30 -an out/${NAME}_held.mp4
python3 scripts/act-audio.py $ACT out/${NAME}_raw.wav
ffmpeg -loglevel error -y -i out/${NAME}_held.mp4 -i out/${NAME}_raw.wav -af apad -c:v copy -c:a aac -b:a 320k -shortest out/${NAME}_rawmux.mp4
python3 scripts/mix-act-bed.py out/${NAME}_rawmux.mp4 out/${NAME}_raw.wav out/${NAME}_1080.mp4 \
  --bed public/music/E02_act3_bed_suno.wav --sweep 61.74 --lift 203.9 \
  --dip 50.4:52.4:-4,56.6:57.5:-4,72.0:73.2:-4,128.0:134.0:-4 --bed-only out/${NAME}_stem_music.wav
ffmpeg -loglevel error -y -i out/${NAME}_1080.mp4 -vf scale=1280:720 -c:v libx264 -preset slow -crf 26 -c:a copy out/${NAME}_720.mp4   # review copy under 30 MB (producer rule)
# stems: voice (narration alone), sfx (cues without the narration), music (the processed bed)
ffmpeg -loglevel error -y -i public/episodes/wcl-e02/03_numbers.mp3 -af "apad,atrim=0:207.12" -ar 48000 -ac 2 out/${NAME}_stem_voice.wav
ffmpeg -loglevel error -y -i out/${NAME}_raw.wav -i out/${NAME}_stem_voice.wav -filter_complex "[1:a]volume=-1[n];[0:a]apad[a];[a][n]amix=inputs=2:normalize=0:duration=first" -t 207.12 out/${NAME}_stem_sfx.wav
cp $ACT out/${NAME}_1080.mp4.act.json
echo "done: out/${NAME}_1080.mp4, _720.mp4, stems"
