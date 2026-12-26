#!/bin/bash
# autorep.sh N FEM "LINES" "TAKES" : reads LINES again (new take numbers), listens, picks the mildest take per line, puts them into ep N's film that is drawn but not delivered yet, listens to these lines in the finished sound. Log /tmp/arN.txt
N=$1; FEM=$2; L=$3; T=$4; P=/home/user/voice/v/bin/python; B=/home/user/anim; cd $B/ep1; : > /tmp/ar$N.txt
V=../voice/ep${N}b/; env N=12 VREF=$V $P sayb.py ../ep$N/full.json ${V}v ${T// /,} ${L// /,} > /tmp/ars$N.log 2>&1
for l in $L; do for t in $T; do [ -f ${V}v/$(printf %03d $l)_$t.wav ] || { echo "NOT RECORDED $l $t" >> /tmp/ar$N.txt; exit 1; }; done; done
/tmp/ck.sh $N $T; A=""
for l in $L; do K=$(python3 /tmp/pick1.py $N $l ${T// /,} 2>> /tmp/ar$N.txt); echo "line $l take $K" >> /tmp/ar$N.txt; A="$A $l=$B/voice/ep${N}b/w$K/raw_$(printf %02d $l).wav"; done
cd $B; D=/mnt/project-files/samples/fs_detective # F=case29_von_frisch : the film is delivered already, start from the delivered files
if [ -n "$F" ]; then cp $D/${F}_full_film.mp4 ep$N/prev$N.mp4; cp $D/${F}_teaser_vertical.mp4 ep$N/prevt$N.mp4; else cp ep$N/film$N.mp4 ep$N/prev$N.mp4; cp ep$N/case${N}_teaser.mp4 ep$N/prevt$N.mp4; fi
FEM=$FEM bash ep1/rep.sh $N $B/ep$N/prev$N.mp4 $B/ep$N/prevt$N.mp4 $A > /tmp/rep_$N.log 2>&1
cd ep1; rm -rf /tmp/op${N}b; $P opcut.py $N "$L" /tmp/op${N}b > /dev/null 2>&1; rm -f ../ep$N/gop_op${N}b.json; bash hear.sh ep$N _op${N}b /tmp/op${N}b/raw_*.wav > /tmp/xop${N}b.txt 2>&1; python3 /tmp/strict.py $N _op${N}b > /tmp/st${N}b.txt 2>&1
rm -rf $B/ep$N/prev$N.mp4 $B/ep$N/prevt$N.mp4 $B/segO$N $B/segP$N $B/segN$N; echo "ARDONE $N" >> /tmp/ar$N.txt
