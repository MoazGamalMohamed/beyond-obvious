#!/bin/bash
# zfix.sh N "lines" NAME : cut the finished film into its groups, redraw the groups of these lines, join with the film's own sound
N=$1; K=$((N+1)); F=/mnt/project-files/samples/fs_detective/$3; cd /home/user/anim; export NODE_PATH=$(npm root -g)
[ -f segZ$N/list.txt ] || { node splitfilm.js main$K.js ../ep$N/tl.json $F segZ$N; (cd segZ$N; ls g_*.mp4 | sed "s/.*/file '&'/" > list.txt); }; python3 ep1/rmg.py segZ$N ep$N/tl.json "$2"
python3 ep1/badlen.py segZ$N segZ$N tl.json $N
nice -n 10 node render3.js main$K.js ../ep$N/tl.json segZ$N 1 150 18 & nice -n 10 node render3.js main$K.js ../ep$N/tl.json segZ$N 1 150 18 & wait
ls segZ$N/*.lock 2>/dev/null && exit 1
sed "s#file '#file '/home/user/anim/segZ$N/#" segZ$N/list.txt > /tmp/jz$N.txt; ffmpeg -v error -y -f concat -safe 0 -i /tmp/jz$N.txt -i $F -map 0:v -map 1:a -c copy -movflags +faststart ep$N/filmZ.mp4
for f in $F ep$N/filmZ.mp4; do ffprobe -v error -count_packets -show_entries stream=nb_read_packets,duration -of csv=p=0 $f | tr '\n' ' '; echo; done; echo ZDONE $N
