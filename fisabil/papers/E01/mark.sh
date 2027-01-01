# mark.sh : listens to new takes, marks all, writes m/marks.json + flacs
cd /home/user/work/eng/tmpE01; V=/home/user/work/eng/fisabil/papers/engine/voice; P=/home/user/work/vv/bin/python; O=$PWD/l0; export LINES=$PWD/full.json TH=2 HOWPUZZLE=$V PYTHONPATH=$V
R=$1; for f in takes/*.wav; do ln -sf $PWD/$f t0/; done
NEW=$($P - <<'X'
import json,glob,os,re
J={l[0]:l[2] for l in json.load(open('full.json'))['lines']}
for f in sorted(glob.glob(os.getcwd()+'/t0/*.wav')):
    i=int(os.path.basename(f).split('_')[0]); k=f'{f}:{i}'
    if re.search('[\u0621-\u064a]',J.get(i,'')) and os.path.exists(f): print(k)
X
)
for w in gop leak; do S=$(python3 -c "
import json,glob
print('\n'.join(k for f in glob.glob('$O/$w*.json') for k in json.load(open(f))))"); N=$(echo "$NEW" | grep -vxF "${S:-none}"); A=$(echo "$N" | awk 'NR%2'); B=$(echo "$N" | awk 'NR%2==0'); q=$w; [ $w = gop ] && q=gop2
[ -n "$A" ] && { $P $V/$q.py $O/${w}_${R}a.json $A > $O/${w}_${R}a.log 2>&1 & }; [ -n "$B" ] && { $P $V/$q.py $O/${w}_${R}b.json $B > $O/${w}_${R}b.log 2>&1 & }; wait; done
c() { ls $O/$1 | paste -sd,; }; $P $V/pick.py $PWD/t0 $LINES $(c 'leak*.json') $(c 'gop*.json') $(c 'gop*.log') l0/best.json l0/all.json > l0/pick.txt
(cd $V; SPK=/tmp/wes/spk.onnx NARRATOR=$V/narrator.npy JOBS=4 $P kaggle/voice_marks.py $O/../voice.json $O/../t0 2>&1 | tail -3)
$P - <<'X'
import json,glob,os,sys,soundfile as sf
sys.path.insert(0,os.environ['HOWPUZZLE']); from choose import rank
MK=json.load(open('l0/all.json')); VO=json.load(open('voice.json')); M={}; os.makedirs('m',exist_ok=True)
for f in sorted(glob.glob('t0/*.wav')):
    t=os.path.basename(f)[:-4]; i,k=t.split('_'); m=MK.get(t); M.setdefault(int(i),[]).append(dict(take=k,words=m[0] if m else None,why=m[1] if m else [],**VO.get(t,{})))
    if not os.path.exists(f'm/{t}.flac') or os.path.getmtime(f'm/{t}.flac')<os.path.getmtime(f): y,s=sf.read(f); sf.write(f'm/{t}.flac',y,s,subtype='PCM_16')
for i in M: M[i].sort(key=rank)
json.dump(M,open('m/marks.json','w'),ensure_ascii=False)
for i,r in sorted(M.items()): print(i,' | '.join(f"{x['take']}: {rank(x):.1f} l{x.get('line',0):.2f} w{x.get('low',0):.2f} t{x.get('tone')}" for x in r), r[0]['why'][:3] if rank(r[0])>1.5 else '')
X
