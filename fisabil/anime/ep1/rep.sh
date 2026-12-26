#!/bin/bash
# [NOTEASE=1 (no changed line in the teaser: leave it alone)] [TL=tl2.json VOD=final2 (cases 2-4)] rep.sh N FILMNAME TEASERNAME LINE=take.wav ... : puts re-read lines into a finished film (cases 5 on): sound, pictures of these scenes, teaser, checks. Log /tmp/rep_N.log, ends with REPDONE
N=$1; FN=$2; TN=$3; shift 3; D=/mnt/project-files/samples/fs_detective; cd /home/user/anim; export NODE_PATH=$(npm root -g); P=/home/user/voice/v/bin/python; K=$((N+1)); T=${TL:-tl.json}; V=${VOD:-final}; L=""; for a in "$@"; do L="$L ${a%%=*}"; done
F=$D/$FN; [ "${FN#/}" != "$FN" ] && F=$FN; U=$D/$TN; [ "${TN#/}" != "$TN" ] && U=$TN # an absolute path = a film that is not delivered yet
L="$L $PIC $(cat /tmp/pic$N 2>/dev/null)" # /tmp/picN or PIC="l l l": lines whose picture changed, voice the same
[ -f ep$N/mix.wav ] || (cd ep$N; $P sound.py $T $V > /tmp/snd$N.log 2>&1)
# DONEMIX=1: the sound is already repaired (tl_a.json = old timeline), only the pictures are left
if [ -z "$DONEMIX" ]; then cp ep$N/$T ep$N/tl_a.json
MOVE=1 FEM=${FEM:-T} $P ep1/onefix.py ep$N $T $V mix.wav mix.wav sound.py "$@" || exit 1; fi
python3 ep1/rate.py ep$N $T | tail -3
npx esbuild src/main$K.js --bundle --outfile=/tmp/m$K.js --log-level=error && mv /tmp/m$K.js out/main$K.js; npx esbuild src/tease$N.js --bundle --outfile=/tmp/t$N.js --log-level=error && mv /tmp/t$N.js out/tease$N.js
rm -rf segO$N segN$N segT$N; node splitfilm.js main$K.js ../ep$N/tl_a.json $F segO$N || exit 1
node regroup.js main$K.js ../ep$N/tl_a.json ../ep$N/$T segO$N segN$N "${L# }" || exit 1
python3 ep1/badlen.py segO$N segN$N $T $N
# teaser: keep its groups without a changed line too (falls back to drawing all of it)
if [ -z "$NOTEASE" ]; then rm -rf segP$N; E=$(node splitfilm.js tease$N.js ../ep$N/tl_a.json $U segP$N 2>/dev/null | tee /dev/stderr | grep -o 'wrong length 0 end') && node regroup.js tease$N.js ../ep$N/tl_a.json ../ep$N/$T segP$N segT$N "${L# }" > /tmp/rgt_$N.txt 2>&1 || rm -rf segT$N; cat /tmp/rgt_$N.txt; mkdir -p segT$N; fi
while pgrep -f "[s]ayb.py" > /dev/null; do sleep 3; done # never beside the voice recorder
for i in 1 2 3; do (node render3.js main$K.js ../ep$N/$T segN$N 1 150 18; [ $i -lt 3 ] && [ -z "$NOTEASE" ] && node render3.js tease$N.js ../ep$N/$T segT$N 1 150 18) & sleep 1; done; wait
ls segN$N/*.lock segT$N/*.lock 2>/dev/null && exit 1
rm -f ep$N/pre.wav ep$N/p2.wav; bash joinf.sh segN$N ep$N/mix.wav ep$N/film$N.mp4 ep$N/$T
[ -z "$NOTEASE" ] && ffmpeg -v error -y -f concat -safe 0 -i segT$N/list.txt -i ep$N/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ep$N/case${N}_teaser.mp4
for f in film$N $([ -z "$NOTEASE" ] && echo case${N}_teaser); do VOD=$V TL=$T LINES=ep$N/full.json $P ep1/chkmix.py ep$N ep$N/$f.mp4 | tail -1; done
echo REPDONE $N
