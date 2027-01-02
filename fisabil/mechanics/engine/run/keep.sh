# keep.sh LNN BLD : like deliver.sh while the project folder is nearly full: everything but the video goes there, the video waits in /home/user/work/films
W=/home/user/work; L=$1; S=$W/stage/$L; . $W/bld$2.sh; H=$PWD; D=/mnt/project-files/studio/mechanics_course
python3 engine/webpage.py $L $S 2>&1 | tail -1 | cut -c1-120; B=$W/stage/${L}_build; mkdir -p $B; cp $TMPD/tl.json $B/; cp $W/voice3/pick$2.json $B/pick.json; rm -rf $B/lines; cp -r $TMPD/lines $B/
cd $W/stage; sh $H/engine/packlines.sh $L | tail -1; mkdir -p $D/$L; for f in $S/*; do case $f in *_video.mp4) ;; *) cp $f $D/$L/;; esac; done; cp ${L}_build.tar $D/_work/; sleep 11
for f in $S/*; do case $f in *_video.mp4) ;; *) cmp -s $f $D/$L/$(basename $f) && echo ok $(basename $f) || echo DIFF $(basename $f);; esac; done; cmp ${L}_build.tar $D/_work/${L}_build.tar && echo tar ok
cp $S/${L}_video.mp4 $W/films/ && cmp $S/${L}_video.mp4 $W/films/${L}_video.mp4 && echo film kept
