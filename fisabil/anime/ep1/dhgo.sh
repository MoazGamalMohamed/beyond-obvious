#!/bin/bash
# dhgo.sh N : dhfilm.sh, then the checked film + teaser go to the shared folder, own copies are removed
N=$1; cd /home/user/anim; D=/mnt/project-files/samples/fs_detective; L=/tmp/dhgo_$N.log
if [ $N = 1 ]; then bash /tmp/dhfilm1.sh > $L 2>&1; else bash /tmp/dhfilm.sh $N > $L 2>&1; fi
python3 - $N <<'P' >> $L || exit 1
import re,sys
t=open(f'/tmp/dhgo_{sys.argv[1]}.log').read();m=float(re.search(r'median likeness ([\d.]+)',t)[1]);fr=re.findall(r'^(\d+) (\d+) ',t,re.M);ok=m>.985 and fr and all(a==b for a,b in fr) and 'WRONG' not in t and 'DHDONE' in t and 'not found in vo.wav: []' in t
print('CHECK',ok,m,fr);sys.exit(0 if ok else 1)
P
m() { ffmpeg -v error -i $1 -map 0:v -map 0:a -c copy -f md5 - | cut -c5-; }
for f in ep$N/dh/*.mp4; do b=$(basename $f); cp $f $D/$b; sleep 9; x=$(m $f); y=$(m $D/$b); [ "$x" = "$y" ] && echo "PUT $b $y" >> $L && rm $f || { echo "DIFFERS $b" >> $L; }; done
echo GODONE $N >> $L
