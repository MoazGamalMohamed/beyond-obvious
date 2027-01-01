# out.sh EN : captions, cover, publish text with chapter times, copy to the project folder, compare
E=$1; cd /home/user/work/eng/tmp$E; P=../fisabil/papers; export NODE_PATH=$(npm root -g) BUILD=/home/user/work/eng/dist$E TMPD=$PWD; D=/mnt/project-files/studio/fisabil_papers/$E
python3 $P/engine/srt.py full.json tl.json out/${E}_ar.srt; python3 $P/engine/srt.py full.json tl.json out/${E}_en.srt $P/$E/en.txt
python3 $P/engine/chapters.py tl.json $P/$E/publish.txt > out/${E}_publish.txt; sh $P/engine/b.sh $E | tail -1; node $P/engine/poster.js $PWD/out/${E}_cover.jpg 1
mkdir -p $D; for x in video.mp4 cover.jpg ar.srt en.srt publish.txt; do cp out/${E}_$x $D/; done; ls -la $D; sleep 10; for f in out/${E}_video.mp4 $D/${E}_video.mp4; do ffmpeg -v error -i $f -map 0 -c copy -f md5 -; done
