# ends.sh SCENE.py CODE fracs : small stills at fractions of every shot
cd /home/user/film3d; D=/tmp/film/$2; rm -rf $D/e; mkdir -p $D/e
AT=$(python3 - "$1" $D/final/timeline.json "$3" <<'P'
import json,sys,re
L=json.load(open(sys.argv[2]));s=open(sys.argv[1]).read()
class T:
    k=L['knocks'];dur=L['end']
    w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')]
ns={'live':lambda f:f}
for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
exec(b,ns);t=[x['t0'] for x in ns['shots'](T)]+[T.dur]
print(','.join(f'{t[i]+.06+(t[i+1]-t[i]-.12)*float(f):.2f}' for i in range(len(t)-1) for f in sys.argv[3].split()))
P
)
timeout 590 /opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py -- $1 $D/final/timeline.json $D/e --at $AT --res ${4:-480x270} --spp 8 2>&1 | grep -E 'rror|line '
cd $D/e; ls c_*|wc -l; montage $(ls c_*.png) -tile ${5:-4}x -geometry 480x270+3+3 $D/sheet.jpg
