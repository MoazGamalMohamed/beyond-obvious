# st.sh SCENE.py CODE [tile] [frac] : a still of every shot, two Blender processes, a new folder each run -> /tmp/st_CODE.jpg
cd /home/user/film3d
TL=/tmp/film/$2/final/timeline.json; O=$(mktemp -d /tmp/st_$2.XXXX)
python3 - "$1" $TL "${4:-.55}" > /tmp/at_$2 <<'P'
import json,sys,re
L=json.load(open(sys.argv[2]));s=open(sys.argv[1]).read()
class T:
    k=L['knocks'];dur=L['end'];lines=L['lines']
    w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
exec(b,ns);S=ns['shots'](T);t=[x['t0'] for x in S]+[T.dur]
assert all(a<b for a,b in zip(t,t[1:])),[(S[i]['f'],t[i],t[i+1]) for i in range(len(S)) if t[i]>=t[i+1]]
a=[f'{t[i]+(t[i+1]-t[i])*float(sys.argv[3]):.2f}' for i in range(len(S))];h=len(a)//2;print(','.join(a[:h]));print(','.join(a[h:]))
P
for i in 1 2; do timeout 175 nice -n 5 /opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py -- $1 $TL $O --at $(sed -n ${i}p /tmp/at_$2) --res 480x270 --spp 8 > /tmp/st_$2_$i.log 2>&1 & done; wait
grep -hE "^\w*Error|line [0-9]+, in s_|line [0-9]+, in anim" /tmp/st_$2_*.log | head
cd $O; montage $(ls c_*.png) -tile ${3:-4}x -geometry 480x270+3+3 /tmp/st_$2.jpg; ls c_*png | wc -l
