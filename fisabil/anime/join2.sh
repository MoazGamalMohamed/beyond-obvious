#!/bin/bash
# join2.sh : opening + film -> film.mp4 (pictures copied as drawn, sound = the two mixes one after the other)
cd /home/user/anim; set -e
(cd segO && sed "s#file '#file '/home/user/anim/segO/#" list.txt) > /tmp/all.txt; (cd segF && sed "s#file '#file '/home/user/anim/segF/#" list.txt) >> /tmp/all.txt
A=$(python3 -c "import json;print(round(json.load(open('ep1/tl.json'))['end']*24)/24)"); B=$(python3 -c "import json;print(round(json.load(open('ep1/tlF.json'))['end']*24)/24)")
ffmpeg -v error -y -f concat -safe 0 -i /tmp/all.txt -i ep1/mix.wav -i ep1/mix2.wav -filter_complex "[1:a]apad,atrim=0:$A,asetpts=N/SR/TB[a];[2:a]apad,atrim=0:$B,asetpts=N/SR/TB[b];[a][b]concat=n=2:v=0:a=1[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 256k -movflags +faststart film.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=duration,size -of csv film.mp4
