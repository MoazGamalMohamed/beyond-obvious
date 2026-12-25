#!/bin/bash
# regr.sh N "lines" : picture change after REPDONE: redraw the groups of these lines in film and teaser, join again, check the sound
N=$1; K=$((N+1)); cd /home/user/anim; export NODE_PATH=$(npm root -g)
python3 ep1/rmg.py segN$N ep$N/tl.json "$2"; python3 ep1/rmg.py segT$N ep$N/tl.json "$2"
node render3.js main$K.js ../ep$N/tl.json segN$N 1 150 18 > /tmp/regr$N.a 2>&1 & sleep 1; node render3.js main$K.js ../ep$N/tl.json segN$N 1 150 18 > /tmp/regr$N.c 2>&1 & node render3.js tease$N.js ../ep$N/tl.json segT$N 1 150 18 > /tmp/regr$N.b 2>&1 & wait
ls segN$N/*.lock segT$N/*.lock 2>/dev/null && exit 1
bash joinf.sh segN$N ep$N/mix.wav ep$N/film$N.mp4 ep$N/tl.json
ffmpeg -v error -y -f concat -safe 0 -i segT$N/list.txt -i ep$N/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ep$N/case${N}_teaser.mp4
for f in film$N case${N}_teaser; do VOD=final TL=tl.json LINES=ep$N/full.json /home/user/voice/v/bin/python ep1/chkmix.py ep$N ep$N/$f.mp4 | tail -1; done; echo REGRDONE $N
