#!/bin/bash
mkdir /tmp/tfd$1 2>/dev/null || exit 0
# tfix.sh N NAME : redraw the whole teaser of case N, keep the sound of the delivered file
N=$1; F=/mnt/project-files/samples/fs_detective/$2; cd /home/user/anim; export NODE_PATH=$(npm root -g); rm -rf segT$N; mkdir segT$N
npx esbuild src/tease$N.js --bundle --outfile=/tmp/tb$N.js --log-level=error && mv /tmp/tb$N.js out/tease$N.js
nice -n 10 node render3.js tease$N.js ../ep$N/tl.json segT$N 1 150 18 & nice -n 10 node render3.js tease$N.js ../ep$N/tl.json segT$N 1 150 18 & wait
ls segT$N/*.lock 2>/dev/null && exit 1
ffmpeg -v error -y -f concat -safe 0 -i segT$N/list.txt -i $F -map 0:v -map 1:a -c copy -shortest -movflags +faststart ep$N/teaserZ.mp4
for f in $F ep$N/teaserZ.mp4; do ffprobe -v error -count_packets -show_entries stream=nb_read_packets,duration -of csv=p=0 $f | tr '\n' ' '; echo; done
ffmpeg -v error -y -i ep$N/teaserZ.mp4 -vf "fps=0.9,scale=130:-1,tile=12x4" -frames:v 1 /tmp/tfx$N.jpg; echo TDONE $N
