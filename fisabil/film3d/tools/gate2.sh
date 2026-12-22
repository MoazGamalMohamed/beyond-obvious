# gate2.sh : new film-2 takes -> master, ear; best.json + failures
W=/tmp/film/${F:-F2}W; O=${VOUT:-/tmp/vout}
for f in $O/*.wav; do b=$(basename $f .wav); i=$((10#${b%_*}-1001)); k=${b#*_}; o=$W/raw/$(printf %02d $i)_$k.wav; [ -f $o ] || ffmpeg -v error -y -i $f -ac 1 -ar 48000 $o; done
for k in ${@:-0 1 2}; do ls $W/raw/*_$k.wav >/dev/null 2>&1 || continue; mkdir -p $W/done_$k
 L=""; for f in $W/raw/*_$k.wav; do i=$(basename $f _$k.wav); [ -f $W/done_$k/$i ] || L="$L,$((10#$i))"; done; L=${L#,}; [ -z "$L" ] && continue
 python3 /tmp/tools/pick.py $W $k > $W/pick_$k.log 2>&1
 (cd /tmp/wt/l6/fisabil/howpuzzle; python3 ear.py $W/t_$k --lines $L >> $W/ear_$k.log 2>&1)
 for i in ${L//,/ }; do touch $W/done_$k/$(printf %02d $i); done; done
W=$W/ python3 /tmp/tools/sum2.py
