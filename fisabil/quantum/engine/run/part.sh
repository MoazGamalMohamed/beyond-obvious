# part.sh BLD Q JOB TAG [id=take ...] : choose, cut the new lines, transcribe the doubtful ones not heard before (list kept in work/heard_BLD)
B=$1; Q=$2; J=$3; T=$4; H=/home/user/work/heard_$B; touch $H; . /home/user/work/bld$B.sh; python3 engine/script.py $Q/script.txt $TMPD/full.json >/dev/null
bash /tmp/choose.sh $B $Q $J "${@:5}" > /tmp/ch_$B.txt 2>&1; grep -E "chosen|changed" /tmp/ch_$B.txt | cut -c1-250; bash /tmp/addlines.sh $B $Q $T
I=$(grep "look at" /tmp/ch_$B.txt | grep -oE "at [0-9]+" | cut -c4- | grep -vxFf $H | tr '\n' ' '); [ -z "$I" ] && exit; bash /tmp/hearlist.sh $B $Q "$I"; echo $I | tr ' ' '\n' >> $H
n=1; for i in $I; do grep "look at $i:" /tmp/ch_$B.txt | cut -c1-60; sed -n ${n}p /tmp/hl_$B.txt | cut -c12-520; grep "^$i|" $Q/script.txt; n=$((n+1)); done
