#!/bin/bash
# tease.sh : vertical teaser of the opening (1080x1920) with its own sound
cd /home/user/anim; export NODE_PATH=$(npm root -g); npx esbuild src/tease.js --bundle --outfile=out/tease.js --log-level=error
for k in 1 2 3; do node render3.js tease.js tl.json segT 1 150 18 > /tmp/rt$k.log 2>&1 & sleep 1; done; wait
(cd segT && sed "s#file '#file '/home/user/anim/segT/#" list.txt) > /tmp/tz.txt; ffmpeg -v error -y -f concat -safe 0 -i /tmp/tz.txt -i ep1/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart teaser.mp4
