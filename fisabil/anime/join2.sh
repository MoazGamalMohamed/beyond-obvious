#!/bin/bash
# join2.sh OPENING_SEG FILM_SEG OUT : opening + film (pictures copied as drawn, sound = the two mixes one after the other)
cd /home/user/anim; set -e
O=${1:-segO2}; F=${2:-segF2}; OUT=${3:-pub/case1_film_v2.mp4}
(cd $O && sed "s#file '#file '/home/user/anim/$O/#" list.txt) > /tmp/all.txt; (cd $F && sed "s#file '#file '/home/user/anim/$F/#" list.txt) >> /tmp/all.txt
A=$(python3 -c "import json;print(round(json.load(open('ep1/tlO2.json'))['end']*24)/24)"); B=$(python3 -c "import json;print(round(json.load(open('ep1/tlF2.json'))['end']*24)/24)")
ffmpeg -v error -y -f concat -safe 0 -i /tmp/all.txt -i ep1/mixO2.wav -i ep1/mix2.wav -filter_complex "[1:a]apad,atrim=0:$A,asetpts=N/SR/TB[a];[2:a]apad,atrim=0:$B,asetpts=N/SR/TB[b];[a][b]concat=n=2:v=0:a=1[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 256k -movflags +faststart $OUT
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=duration,size -of csv $OUT
