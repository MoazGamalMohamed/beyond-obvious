#!/bin/bash
# rput.sh N FILMNAME TEASERNAME : copies the repaired film + teaser + publish text, compares the streams, removes own intermediates
N=$1; D=/mnt/project-files/samples/fs_detective; cd /home/user/anim; grep -q "REPDONE $N" /tmp/rep_$N.log || { echo not done; exit 1; }
[ -f ep$N/.chs ] || { python3 ep1/chshift.py ep$N/tl_a.json ep$N/${TL:-tl.json} pub/publish_case$N.txt; touch ep$N/.chs; }; cp pub/publish_case$N.txt $D/case${N}_publish_text.txt
cp ep$N/film$N.mp4 $D/$2; [ -z "$NOTEASE" ] && cp ep$N/case${N}_teaser.mp4 $D/$3; sleep 9; ok=1; m() { ffmpeg -v error -i $1 -map 0:v -map 0:a -c copy -f md5 - | cut -c5-; }
for q in "film$N.mp4 $2" "case${N}_teaser.mp4 $3"; do [ -n "$NOTEASE" ] && [ "${q#case}" != "$q" ] && continue; set -- $q; a=$(m ep$N/$1); b=$(m $D/$2); echo "$2 $b"; [ "$a" = "$b" ] || { ok=0; echo DIFFERS; }; done
[ $ok = 1 ] && rm -rf segO$N segN$N segT$N segP$N ep$N/film$N.mp4 ep$N/mix.wav ep$N/.chs /tmp/fx_ep${N}_*
