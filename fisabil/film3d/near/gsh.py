# gsh.py PREFIX LETTER [scene filter] : stills of every shot named in grips.json, 2 times each, -> /tmp/hh/G_*.png + sheet
import json,subprocess,sys,re,os,glob
G=json.load(open('/home/user/film3d/grips.json')); pre,let=sys.argv[1:3]; flt=sys.argv[3].split(',') if len(sys.argv)>3 else None
W=json.loads(sys.argv[4]) if len(sys.argv)>4 else [.3,.8]
os.chdir('/home/user/film3d'); S={}
for k in G:
    sc,sh=k.split('.')
    m=re.match(r'f%s(\d\d)_'%pre,sc)
    if m and (not flt or sh in flt or sc in flt): S.setdefault((sc,m[1]),[]).append(sh)
for q in flt or []:                                       # EXTRA: 'scene.shot' = a shot without a grip
    if '.' in q: S.setdefault((q.split('.')[0],re.match(r'f%s(\d\d)_'%pre,q)[1]),[]).append(q.split('.')[1])
out=[]
for (sc,n),shs in sorted(S.items()):
    p=f'/tmp/film/{let}{n}/final/timeline.json'
    class T:pass
    L=json.load(open(p)); T.k=L.get('knocks',[]);T.dur=L['end'];T.lines=L['lines']
    T.w=staticmethod(lambda i,k=0:L['lines'][i]['words'][k]['t0']);T.we=staticmethod(lambda i,k=-1:L['lines'][i]['words'][k]['t1'])
    s=open(sc+'.py').read();b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
    for q in re.findall(r'live\((\w+)\)',b): ns[q]=q
    exec(b,ns);Q=ns['shots'](T);t=[x['t0'] for x in Q]+[T.dur]
    at=[(x['f'],t[i]+u*(t[i+1]-t[i])) for i,x in enumerate(Q) if x['f'] in shs for u in W]
    O=f'/tmp/hh/o_{sc}'; os.makedirs(O,exist_ok=True)
    for f in glob.glob(O+'/*'): os.remove(f)
    r=subprocess.run(['/opt/blender/blender','-b','--disable-autoexec','-noaudio','--python-exit-code','1','-P','render.py','--',sc+'.py',p,O,'--at',','.join('%.3f'%a[1] for a in at),'--res','640x360','--spp','6'],capture_output=True,text=True,env={**os.environ,'GRIPLOG':'1','PWD':'/home/user/film3d'})
    for l in (r.stdout+r.stderr).split('\n'):
        if l.startswith('[grip]') or 'Error' in l: print(l[:170],flush=True)
    for f in sorted(glob.glob(O+'/c_*.png')): out.append(f)
    subprocess.run(['montage',*out,'-tile','4x','-geometry','500x281+2+2',(sys.argv[5] if len(sys.argv)>5 else f'/tmp/hh/G{pre}.jpg')])
print(len(out))
