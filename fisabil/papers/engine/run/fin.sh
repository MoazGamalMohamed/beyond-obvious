# fin.sh EN : sheet of last moments + ends ; render ; join ; final file. Recorder stopped meanwhile by the caller
E=$1; cd /home/user/work/eng/tmp$E; export NODE_PATH=$(npm root -g) BUILD=/home/user/work/eng/dist$E TMPD=$PWD; P=../fisabil/papers; V=/home/user/work/vv/bin/python
$V $P/engine/mix.py $P/$E tl.json lines /home/user/work/eng/music sound.wav > mix.log 2>&1; rm -rf film; mkdir -p film out
for i in 0 1 2 3; do node $P/engine/render.js $PWD/film > film$i.log 2>&1 & done; wait
sh $P/engine/join.sh $PWD/film $PWD/sound.wav $PWD/out/full.mp4 > join.log 2>&1; $V $P/engine/run/clicks.py sound.wav out/full.mp4 > clicks.log 2>&1
ffmpeg -v error -y -i out/full.mp4 -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a copy -movflags +faststart out/${E}_video.mp4; $V $P/engine/srt.py --help >/dev/null 2>&1; echo FILMED > filmed
