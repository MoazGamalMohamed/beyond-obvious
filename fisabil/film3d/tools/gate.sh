# new takes -> F1W/raw, master, ear; summary of lines still without a clean take
W=/tmp/film/F1W; mkdir -p $W/raw; cp /tmp/film/F1V/lines3.json $W/lines.json
python3 -I /tmp/tools/gd.py 17uicL2fvao4ITvl1HygvD0lfkAal6tEN /tmp/film/pack 'voice.*tar$'
for t in /tmp/film/pack/voice_*.tar; do tar -xf $t -C /tmp/film/F1V/raw2 --no-same-owner --skip-old-files; done
for f in /tmp/film/F1V/raw2/*.wav; do b=$(basename $f .wav); i=$((10#${b%_*})); k=${b#*_}; python3 -c "import json,sys;sys.exit(int($k)<json.load(open('/tmp/film/F1V/mintake.json')).get('$i',0))" || continue; o=$W/raw/$(printf %02d $i)_$k.wav; [ -f $o ] || ffmpeg -v error -y -i $f -ac 1 -ar 48000 $o; done
for k in ${@:-0 1 2}; do ls $W/raw/*_$k.wav >/dev/null 2>&1 || continue; mkdir -p $W/done_$k
 # only lines not checked yet
 L=""; for f in $W/raw/*_$k.wav; do i=$(basename $f _$k.wav); [ -f $W/done_$k/$i ] || L="$L,$((10#$i))"; done; L=${L#,}; [ -z "$L" ] && continue
 python3 /tmp/tools/pick.py $W $k > $W/pick_$k.log 2>&1
 (cd /tmp/wt/l6/fisabil/howpuzzle; python3 ear.py $W/t_$k --lines $L >> $W/ear_$k.log 2>&1)
 for i in ${L//,/ }; do touch $W/done_$k/$(printf %02d $i); done; done
python3 - <<'P'
import re,glob,json
L=json.load(open('/tmp/film/F1W/lines.json'));ok={};bad={}
for p in sorted(glob.glob('/tmp/film/F1W/ear_*.log')):
    k=re.search(r"ear_(\d+)",p)[1]
    MT=json.load(open('/tmp/film/F1V/mintake.json'))
    for m in re.finditer(r'^line (\d+) (OK|XX)\s+both-ears (\d+)\s+one-ear (\d+)(.*?)(?=^line|\Z)',open(p).read(),re.M|re.S):
        i=int(m[1])
        if int(k)<MT.get(str(i),0): continue
        if m[2]=='OK': ok.setdefault(i,[]).append((int(m[4]),k))
        else: bad.setdefault(i,[]).append(k+': '+' ; '.join(re.sub(r'\s+',' ',x) for x in re.findall(r'BOTH\s+(.*)',m[5])))
json.dump({i:sorted(v)[0][1] for i,v in ok.items()},open('/tmp/film/F1W/best.json','w'))
print('clean',len(ok),'not yet',len(set(bad)-set(ok)))
for i in sorted(set(bad)-set(ok)): print(i,L[i][0],L[i][1]);[print('     ',b[:230]) for b in bad[i]]
P
