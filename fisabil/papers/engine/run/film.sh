# film.sh EN : from the finished voice to the finished files: reading time, render, captions, cover, copy
E=$1; cd /home/user/work/eng/tmp$E; export NODE_PATH=$(npm root -g) BUILD=/home/user/work/eng/dist$E TMPD=$PWD; P=../fisabil/papers
sh $P/engine/b.sh $E > b.log 2>&1; ends() { for i in 0 1 2; do TW=480 COLS=5 node $P/engine/ends.js /tmp/$E.e$i.jpg $i 3 > e$i.log 2>&1 & done; wait; cat e[012].log > ends.log; }; ends
if grep -qE 'written to|s to read' ends.log; then cp ends.log ends1.log; python3 $P/engine/rest.py $P/$E/script.txt tl.json ends1.log > rest.log 2>&1; python3 $P/engine/script.py $P/$E/script.txt full.json >> rest.log; HEAD=.45 python3 $P/engine/tl.py full.json tl.json lines/lines.json >> rest.log; sh $P/engine/b.sh $E > b.log 2>&1; ends; fi
sh ../fin.sh $E; sh ../out.sh $E > out.log 2>&1
ffmpeg -hide_banner -nostats -i out/${E}_video.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E " I:| Peak:" > loud.log
ffmpeg -v error -y -i out/${E}_video.mp4 -vf "fps=1/12,scale=384:-1,tile=6x8" -frames:v 1 /tmp/$E.sheet.jpg; rm -rf film out/full.mp4 sound.wav; touch DONE
