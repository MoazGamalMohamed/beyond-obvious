#!/bin/bash
# zput.sh N NAME : pictures of the redrawn groups, copy to the shared folder, compare the streams, remove own intermediates
N=$1; F=/mnt/project-files/samples/fs_detective/$2; cd /home/user/anim; Z=ep$N/filmZ.mp4; grep -q "ZDONE $N" /tmp/zf$N.log || { echo not done; exit 1; }
[ $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $Z) = $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $F) ] || { echo frames differ; exit 1; }
rm -f /tmp/zp_*; i=0; for g in $(grep -o '\[.*\]' /tmp/zf$N.log | head -1 | tr -d '[],'); do for s in 1.2 4; do ffmpeg -v error -y -ss $s -i segZ$N/g_$(printf %05d $g).mp4 -frames:v 1 -vf scale=480:-1 /tmp/zp_$(printf %02d $i).jpg; i=$((i+1)); done; done
/home/user/voice/v/bin/python /tmp/mont.py /tmp/zput$N.jpg 4 480 /tmp/zp_*.jpg
A=$(ffmpeg -v error -i $Z -map 0:v -map 0:a -c copy -f md5 -); cp $Z $F; sleep 3; B=$(ffmpeg -v error -i $F -map 0:v -map 0:a -c copy -f md5 -); [ "$A" = "$B" ] && { rm -rf segZ$N $Z; echo "copied $N $B"; } || echo "COPY DIFFERS $N"
