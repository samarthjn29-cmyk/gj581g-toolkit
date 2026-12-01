#!/bin/bash
# lift.sh IN OUT [full|soft|warm] — episode-2 "lift" finish test (in RGB): contrast S-curve with true darks, accent vibrance
# (neutrals stay neutral), soft bloom on highlights (screen), edge vignette, fine grain.
IN="$1"; OUT="$2"; MODE="${3:-full}"
F="[0:v]format=gbrp,curves=all='0/0 0.2/0.11 0.5/0.47 0.82/0.87 1/1',vibrance=intensity=0.35,split[c1][c2];[c2]curves=all='0/0 0.78/0 1/1',gblur=sigma=20[gl];[c1][gl]blend=all_mode=screen:all_opacity=0.30,vignette=angle=PI/4.5:mode=forward,noise=alls=4:allf=t,format=yuv420p[o]"
[ "$MODE" = warm ] && F="[0:v]format=gbrp,curves=all='0/0 0.2/0.14 0.5/0.48 0.82/0.86 1/1',vibrance=intensity=0.15,split[c1][c2];[c2]curves=all='0/0 0.8/0 1/1',gblur=sigma=20[gl];[c1][gl]blend=all_mode=screen:all_opacity=0.25,vignette=angle=PI/6:mode=forward,noise=alls=4:allf=t,format=yuv420p[o]"
[ "$MODE" = soft ] && F="[0:v]format=gbrp,vibrance=intensity=0.25,split[c1][c2];[c2]curves=all='0/0 0.6/0 1/1',gblur=sigma=20[gl];[c1][gl]blend=all_mode=screen:all_opacity=0.35,vignette=angle=PI/5:mode=forward,noise=alls=4:allf=t,format=yuv420p[o]"
ffmpeg -v error -y -i "$IN" -filter_complex "$F" -map "[o]" -map "0:a?" -c:v libx264 -preset veryfast -crf 20 -c:a copy "$OUT"
