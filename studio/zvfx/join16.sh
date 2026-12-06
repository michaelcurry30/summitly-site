#!/bin/bash
# join16.sh clip1 clip2 out.mp4 -> 16 s ZEVRA video with end caption
F=studio/zvfx/mont900.ttf
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "\
[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24[v0];[1:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24[v1];\
[v0][v1]xfade=transition=fade:duration=0.25:offset=7.68,\
drawtext=fontfile=$F:text='GET YOUR FIT':fontsize=96:fontcolor=white:borderw=7:bordercolor=black:x=(w-text_w)/2:y=h*0.70:alpha='if(lt(t,14.1),0,min(1,(t-14.1)/0.4))',\
drawtext=fontfile=$F:text='ZEVRAATHLETICS.STORE':fontsize=64:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=h*0.70+120:alpha='if(lt(t,14.1),0,min(1,(t-14.1)/0.4))',format=yuv420p[v];\
[0:a][1:a]acrossfade=d=0.25,loudnorm=I=-14:TP=-1.5[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset veryfast -c:a aac -b:a 192k -movflags +faststart "$3"
