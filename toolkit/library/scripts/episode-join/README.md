# Joining an episode's locked acts (WCL-E01, 1 Dec 2026)

Run in a work folder. Order of work:
1. Per act: `ffmpeg -i ACT.mp4 -vn -af "apad=whole_len=N,atrim=end_sample=N" -c:a pcm_s24le wav/aK.wav`, N = video frames x 1600 (act audio runs up to 92 ms off its picture).
2. Check that no narration falls in the last ~1.3 s of any act (act SRTs; whisper for acts without one).
3. `python3 join_audio.py`: equal-power fades on bare music ends (FADES table per episode) plus a dark-hall reverb tail of each act's last bars carried across the cut at about -43 dBFS, so the bed never drops out. Writes episode_audio_v2.wav and bounds.npy.
4. `python3 check_joins.py episode_audio_v2.wav` and `../act-join-check.py` on 8 s either side of each join: no click, quietest 50 ms above -50 dBFS. Loudness-step flags are expected where an act ends on music alone and the next act's voice comes in.
5. Picture: `[0:v]...[6:v]concat=n=7:v=1:a=0,fps=30` (never settb/setpts N/TB, which duplicated frames), encode once, mux the joined audio; check frame count = sum of act frames and the frames either side of each join against the source acts.
6. Device transfers cap files at 400 MB: deliver 1080p by two-pass (~2.2 Mbps video for 21 min), 720p by CRF 22.
7. `python3 join_srt.py` joins the act captions by exact frame offsets (edit FR).
