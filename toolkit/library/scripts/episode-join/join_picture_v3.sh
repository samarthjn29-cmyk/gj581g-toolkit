#!/usr/bin/env bash
# WCL-E01 v3 (1 Dec 2026, viewer fix pass): picture-only changes, so the joined episode audio of v2 is reused as it is
# (copied, never re-encoded) and only the picture is joined again from the seven act clips (README step 5), then
# delivered by README step 6. usage: join_picture_v3.sh OUT_DIR ACT1 ACT2 ... ACT7 V2_FULL.mp4
set -euo pipefail
out=$1; shift
acts=("${@:1:7}"); v2=${8}
mkdir -p "$out"
in=(); fl=""
for i in "${!acts[@]}"; do in+=(-i "${acts[$i]}"); fl+="[$i:v]"; done
fl+="concat=n=7:v=1:a=0,fps=30[v]"
cd "$out"
# 1080p: two-pass, ~2.2 Mbps video (under 400 MB for ~21 min with the 200 kbps audio)
ffmpeg -v error -y "${in[@]}" -filter_complex "$fl" -map "[v]" -c:v libx264 -preset medium -b:v 2150k -pass 1 -passlogfile p3 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -v error -y "${in[@]}" -i "$v2" -filter_complex "$fl" -map "[v]" -map 7:a -c:v libx264 -preset medium -b:v 2150k -pass 2 -passlogfile p3 -pix_fmt yuv420p -c:a copy -movflags +faststart WCL-E01_full_v3_1080p.mp4
# 720p: CRF 22 from the 1080p master's sources (same concat), same audio
ffmpeg -v error -y "${in[@]}" -i "$v2" -filter_complex "${fl%\[v\]}[c];[c]scale=1280:720:flags=lanczos[v]" -map "[v]" -map 7:a -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart WCL-E01_full_v3_720p.mp4
ls -la WCL-E01_full_v3_*.mp4
