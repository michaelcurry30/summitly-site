#!/bin/bash
# joinN.sh out.mp4 clip1 clip2 [clip3 ...] -> joins 8 s Flow clips (0.25 s crossfades) + end caption over the last 1.6 s
OUT="$1";shift;F=studio/zvfx/mont900.ttf;N=$#;IN="";FC="";i=0
for c in "$@";do IN="$IN -i $c";FC="$FC[$i:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24[v$i];";i=$((i+1));done
prev="v0";pa="0:a";off=0
for ((k=1;k<N;k++));do off=$(python3 -c "print(round(${k}*8-0.25*${k}-0.07,2))");FC="$FC[$prev][v$k]xfade=transition=fade:duration=0.25:offset=$off[x$k];[$pa][$k:a]acrossfade=d=0.25[a$k];";prev="x$k";pa="a$k";done
T=$(python3 -c "print(round(${N}*8-0.25*(${N}-1),2))");S=$(python3 -c "print(round($T-1.7,2))")
A="alpha='if(lt(t,$S),0,min(1,(t-$S)/0.4))'"
FC="$FC[$prev]drawtext=fontfile=$F:text='GET YOUR FIT':fontsize=96:fontcolor=white:borderw=7:bordercolor=black:x=(w-text_w)/2:y=h*0.70:$A,drawtext=fontfile=$F:text='ZEVRAATHLETICS.STORE':fontsize=64:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=h*0.70+120:$A,format=yuv420p[v];[$pa]loudnorm=I=-14:TP=-1.5[a]"
ffmpeg -v error -y $IN -filter_complex "$FC" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset veryfast -c:a aac -b:a 192k -movflags +faststart "$OUT"
