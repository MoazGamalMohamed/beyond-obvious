"""film 29: sound for each scene; the one music track runs on from scene to scene."""
import sys,json,re,subprocess,glob
sys.path.insert(0,'/home/user/film3d')
ALL=[f"d{i:02d}" for i in range(1,16)];TR='/tmp/film/music/Scheming_Weasel_slower.mp3';LEN=110.915925
end=lambda c: json.load(open(f'/tmp/film/{c}/final/timeline.json'))['end']
class T:
    def __init__(s,p): d=json.load(open(p));s.lines,s.k,s.dur=d['lines'],d['knocks'],d['end']
    def w(s,i,k=0): return s.lines[i]['words'][k]['t0']
    def we(s,i,k=-1): return s.lines[i]['words'][k]['t1']
P=[]
def flush():
    for c_,p in P: print(c_,p.communicate()[0][-250:].strip(),p.returncode)
    P.clear()
for c in sys.argv[1:] or ALL:
    src=glob.glob(f'/home/user/film3d/f29{c[1:]}_*.py')[0];txt=open(src).read();D=f'/tmp/film/{c}'
    open(D+'/ep.py','w').write('\n'.join(re.findall(r'^[A-Z]+ = [-\d.]+$',txt,re.M))+f"\nimport sys\nsys.path.insert(0,'/home/user/film3d')\nimport f29_sound as S\nmusic_moves=lambda T:S.SCENES['{c}'](T)[0]\nsfx=lambda T:S.SCENES['{c}'](T)[1]\n")
    b=txt[txt.index('def shots'):];b=b[:b.index('\n\n\n')];ns={'live':lambda f:f}
    for n in re.findall(r'live\((\w+)\)',b): ns[n]=n
    exec(b,ns);t=T(D+'/final/timeline.json');S=ns['shots'](t);ts=[s['t0'] for s in S]
    short=[(S[i]['f'],round(q-p,2)) for i,(p,q) in enumerate(zip(ts,ts[1:]+[t.dur])) if q-p<.8]
    if short: print(c,'short shots',short)
    json.dump({'shots':[dict(t0=max(0,x)) for x in ts]},open(D+'/shots.json','w'))
    off=sum(end(q) for q in ALL[:ALL.index(c)])%LEN
    P.append((c,subprocess.Popen(['python3','/tmp/film/K1/mixk.py',D+'/ep.py',D+'/final/timeline.json',D+'/final/vo.wav',TR,D+'/shots.json',D+'/sound.wav','--music-start',f'{off:.2f}'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
    if len(P)>=4: flush()
flush()
print('film', sum(map(end,ALL))/60)
