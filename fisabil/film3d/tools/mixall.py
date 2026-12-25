"""mixall.py M002 M003 ...: sound for each scene; the one music track runs on from scene to scene."""
import sys,json,importlib.util,re,inspect,subprocess,glob,os
sys.path.insert(0,'/home/user/film3d')
ALL=['K1','M002','M003','M004','M005','M006','M007','M008','M009','M010','M011','M012'];LEN=267.755
end=lambda c: json.load(open(f'/tmp/film/{c}/final/timeline.json'))['end']
class T:
    def __init__(s,p): d=json.load(open(p));s.lines,s.k,s.dur=d['lines'],d['knocks'],d['end']
    def w(s,i,k=0): return s.lines[i]['words'][k]['t0']
    def we(s,i,k=-1): return s.lines[i]['words'][k]['t1']
P=[]
for c in sys.argv[1:]:
    src=glob.glob(f'/home/user/film3d/m{c[1:]}_*.py')[0];txt=open(src).read();D=f'/tmp/film/{c}'
    open(D+'/ep.py','w').write('\n'.join(re.findall(r'^[A-Z]+ = [-\d.]+.*$',txt,re.M))+"\nexec(open(%r).read().split('# ---------- sound')[1].split('\\n',1)[1])\n"%src)
    b=txt[txt.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
    for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
    exec(b,ns);t=T(D+'/final/timeline.json')
    json.dump({'shots':[dict(t0=max(0,s['t0'])) for s in ns['shots'](t)]},open(D+'/shots.json','w'))
    off=sum(end(q) for q in ALL[:ALL.index(c)])%LEN
    P.append((c,subprocess.Popen(['python3','/tmp/film/K1/mixk.py',D+'/ep.py',D+'/final/timeline.json',D+'/final/vo.wav','/tmp/film/music/The_Complex.mp3',D+'/shots.json',D+'/sound.wav','--music-start',f'{off:.2f}'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
    if len(P)>=4: 
        for c_,p in P: print(c_,p.communicate()[0][-300:].strip())
        P=[]
for c_,p in P: print(c_,p.communicate()[0][-300:].strip())
print('film', sum(map(end,ALL))/60)
