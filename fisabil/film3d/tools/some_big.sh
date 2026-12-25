# some.sh SCENE.py CODE "i:frac i:frac" OUT [TILE] : stills of chosen shots
cd /home/user/film3d; D=/tmp/film/$2; rm -rf $D/$4; mkdir -p $D/$4
AT=$(python3 - "$1" $D/final/timeline.json "$3" <<'P'
import json,sys,re
L=json.load(open(sys.argv[2]));s=open(sys.argv[1]).read()
class T:
    k=L['knocks'];dur=L['end']
    w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')]
ns={'live':lambda f:f}
for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
exec(b,ns);S=ns['shots'](T);t=[x['t0'] for x in S]+[T.dur]
o=[]
for q in sys.argv[3].split():
    n,f=q.split(':');i=[x['f'] for x in S].index('s_'+n);o.append(f'{t[i]+.06+(t[i+1]-t[i]-.12)*float(f):.2f}')
print(','.join(sorted(o,key=float)))
P
)
timeout 590 /opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py -- $1 $D/final/timeline.json $D/$4 --at $AT --res 960x540 --spp 24 2>&1 | grep -E 'rror|line '
cd $D/$4; montage $(ls c_*.png) -tile ${5:-4}x -geometry 480x270+3+3 $D/$4.jpg; ls c_*png | wc -l
