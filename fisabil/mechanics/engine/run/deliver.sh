# deliver.sh LNN QNN BLD : page, voice package, copy to the project folder, compare
W=/home/user/work; L=$1; S=$W/stage/$L; . $W/bld$3.sh; H=$PWD; D=/mnt/project-files/studio/mechanics_course
python3 engine/webpage.py $L $S 2>&1 | tail -1 | cut -c1-120; B=$W/stage/${L}_build; mkdir -p $B; cp $TMPD/tl.json $B/; cp $W/voice3/pick$3.json $B/pick.json; rm -rf $B/lines; cp -r $TMPD/lines $B/
cd $W/stage; sh $H/engine/packlines.sh $L | tail -1; mkdir -p $D/$L; cp $S/* $D/$L/; cp ${L}_build.tar $D/_work/; sleep 12
for f in $S/*; do cmp -s $f $D/$L/$(basename $f) && echo ok $(basename $f) || echo DIFF $(basename $f); done; cmp ${L}_build.tar $D/_work/${L}_build.tar && echo tar ok
for f in $S/${L}_video.mp4 $D/$L/${L}_video.mp4; do ffmpeg -v error -i $f -map 0 -c copy -f md5 -; done; ls $S
