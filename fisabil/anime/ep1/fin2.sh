# fin2.sh N "lines to listen to" : sound, drawing (film + short version), joining, checks, listening to the opening + these lines in the finished sound
N=$1; K=$((N+1)); P=/home/user/voice/v/bin/python; export NODE_PATH=$(npm root -g); cd /home/user/anim; mkdir -p segC$N segT$N
( (cd ep$N; $P sound.py tl.json final > /tmp/snd$N.log 2>&1); rm -f ep$N/pre.wav ep$N/p2.wav
(cd ep1; $P opcut.py $N "0 1 2 3 4 5 6 7 8 9 10 11 $2" /tmp/op${N}a > /dev/null 2>&1; rm -f ../ep$N/gop_op${N}a.json; bash hear.sh ep$N _op${N}a /tmp/op${N}a/raw_*.wav > /tmp/xop${N}a.txt 2>&1); python3 /tmp/strict.py $N _op${N}a > /tmp/st${N}a.txt 2>&1 ) & SP=$! # sound + listening run beside the drawing
for i in 1 2 3 4; do (node render3.js main$K.js ../ep$N/tl.json segC$N 1 150 18; [ $i -lt 3 ] && node render3.js tease$N.js ../ep$N/tl.json segT$N 1 150 18) > /tmp/dr$N$i.log 2>&1 & R="$R $!"; sleep 1; done; wait $R $SP
ls segC$N/*.lock segT$N/*.lock > /tmp/dr$N.locks 2>/dev/null && { echo LOCKS $N > /tmp/fin2_$N.txt; exit 1; }
{ bash joinf.sh segC$N ep$N/mix.wav ep$N/film$N.mp4 ep$N/tl.json 2>&1 | tail -1
ffmpeg -v error -y -f concat -safe 0 -i segT$N/list.txt -i ep$N/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ep$N/case${N}_teaser.mp4
q=/tmp/f2p$N; rm -f $q.*
(VOD=final TL=tl.json LINES=ep$N/full.json $P ep1/chkmix.py ep$N ep$N/film$N.mp4 2>&1 | tail -1 > $q.1) & (VOD=final TL=tl.json LINES=ep$N/full.json $P ep1/chkmix.py ep$N ep$N/case${N}_teaser.mp4 2>&1 | tail -1 > $q.2) &
($P /tmp/pinkn.py ep$N/film$N.mp4 0 $(python3 -c "import json;print(int(json.load(open('ep$N/tl.json'))['end']))") 2>&1 | tail -2 > $q.3) &
(ffmpeg -v error -y -i ep$N/case${N}_teaser.mp4 -vf "fps=0.8,scale=120:-1,tile=14x4" -frames:v 1 /tmp/fr/te$N.jpg
ffmpeg -v error -y -skip_frame nokey -i ep$N/film$N.mp4 -vf "select='gte(t-prev_selected_t,3.6)+isnan(prev_selected_t)',scale=200:-1,tile=10x9" -vsync 0 -frames:v 2 /tmp/fr/ovh${N}_%d.jpg) & wait # four checks side by side
cat $q.1 $q.2 $q.3
echo FIN2 $N; } > /tmp/fin2_$N.txt 2>&1
