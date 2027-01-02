#!/bin/sh
# fin.sh X02 : after the voice is chosen (WORK/tmpX02/tl.json + lines): sound, film (4 side by side), captions, cover, texts, checks -> WORK/tmpX02/out
X=$1; R=$(cd "$(dirname "$0")/.." && pwd); W=${WORK:-/home/user/work/eng}; T=$W/tmp$X; P=$W/fisabil/papers/engine; V=${PY:-/home/user/work/vv/bin/python}; B=${DIST:-/home/user/work/dist}; export NODE_PATH=$(npm root -g); cd $T; mkdir -p film out
cp $R/$X/*.txt $R/$X/sound.json $W/fisabil/papers/$X/; [ -d $R/$X/clips ] && cp $R/$X/clips/* $W/fisabil/papers/$X/; cp $R/engine/mix.py $P/mix.py; $V $P/mix.py $W/fisabil/papers/$X tl.json lines $W/music sound.wav > mix.log 2>&1 || { cat mix.log; exit 1; }
sh $R/engine/build.sh $X $T $B || exit 1; for i in 0 1 2 3; do node $R/engine/render.js $B $T/film > film$i.log 2>&1 & done; wait; cat film?.log | grep '\[' 
sh $P/join.sh $T/film $T/sound.wav $T/out/full.mp4; ffmpeg -v error -y -i out/full.mp4 -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a copy -movflags +faststart out/${X}_video.mp4
python3 $P/srt.py full.json tl.json out/${X}_ar.srt; python3 $P/srt.py full.json tl.json out/${X}_en.srt $R/$X/en.txt; python3 $P/chapters.py tl.json $R/$X/publish.txt > out/${X}_publish.txt; node $R/engine/cover.js $B $T/out/${X}_cover.jpg
ffmpeg -hide_banner -i out/${X}_video.mp4 -vf blackdetect=d=0.15:pix_th=.06,freezedetect=n=.0006:d=4 -af ebur128=peak=true -f null - 2>&1 | tr '\r' '\n' | grep -E 'black_start|freeze_|^ +I:|Peak:' ; $V $P/run/clicks.py sound.wav out/full.mp4 | tail -n 5; ls -la out; echo FILMED
