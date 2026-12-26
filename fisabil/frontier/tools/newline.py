"""newline.py DIR ID ... : puts lines that were spoken again (fix/) into a finished film. Each is fitted to the exact length of the old one, so nothing else in the film moves."""
import sys,json,subprocess,os,shutil,numpy as np,soundfile as sf
D=sys.argv[1];M={v:int(k) for k,v in json.load(open('/tmp/w/fix/map.json')).items()};T=json.load(open('/tmp/w/fix/new.json'));R={o['i']:o for o in json.load(open('/tmp/w/fix/lines.json'))}
P=f'/tmp/w/{D}';lj=json.load(open(P+'/lines.json'));fj=json.load(open(P+'/full.json'))
for q in ('lines','full'):
    if not os.path.exists(f'{P}/{q}.before'): shutil.copy(f'{P}/{q}.json',f'{P}/{q}.before')
for i in map(int,sys.argv[2:]):
    k=f'{D}:{i}';n=M[k];new=R[n];old=next((o for o in lj if o['i']==i),None);src='/tmp/w/vo' if old is None else P
    if old is None: old=next(o for o in json.load(open('/tmp/w/vo/lines.json')) if o['i']==i)
    L=len(sf.read(f'{src}/ln/{i:02d}.wav')[0]);x,_=sf.read(f'/tmp/w/fix/ln/{n:02d}.wav',dtype='float32')
    e=np.abs(x)>.004;a,b=np.where(e)[0][[0,-1]];b=min(len(x),b+int(.06*48000));y0,_=sf.read(f'{src}/ln/{i:02d}.wav',dtype='float32');eo=np.where(np.abs(y0)>.004)[0];lo=eo[0];hi=min(L,eo[-1]+int(.06*48000))
    wt=[list(q) for q in new['w']]
    if (b-a)/(hi-lo)>1.06:                    # too long: first take time out of the pauses (never below .18 s), only then speak faster
        q=np.convolve(np.abs(x)>.004,np.ones(480),'same')<1;g=[];j=a
        while j<b:
            if q[j]:
                k2=j
                while k2<b and q[k2]: k2+=1
                if k2-j>.18*48000: g.append((j,k2))
                j=k2
            j+=1
        free=sum(v-u-.18*48000 for u,v in g);need=min(free,(b-a)-1.04*(hi-lo));cut=[(int((u+v)/2-(v-u-.18*48000)*need/free/2),int((v-u-.18*48000)*need/free)) for u,v in g] if free>0 else []
        for c0,c1 in cut[::-1]: x=np.concatenate([x[:c0],x[c0+c1:]]);b-=c1;wt=[[t-c1/48000 if t*48000>c0+c1 else min(t,c0/48000) for t in q2] for q2 in wt]
    r=(b-a)/(hi-lo);tp=float(np.clip(r,.94,1.25));sf.write('/tmp/w/fix/_c.wav',x[a:b],48000)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/fix/_c.wav','-af',f'rubberband=tempo={tp}:pitchq=quality:transients=smooth:window=short','-ar','48000','-ac','1','/tmp/w/fix/_d.wav'],check=True);y,_=sf.read('/tmp/w/fix/_d.wav',dtype='float32')
    z=np.zeros(L,np.float32);m=min(len(y),L-lo);z[lo:lo+m]=y[:m];z[-480:]*=np.linspace(1,0,480)
    f=lambda t:round(float(np.clip((t*48000-a)/tp+lo,0,L))/48000,3)
    for q in ('ln','ln0'): shutil.copy(f'{P}/{q}/{i:02d}.wav',f'/tmp/w/fix/old_{D}_{q}_{i:02d}.wav') if os.path.exists(f'{P}/{q}/{i:02d}.wav') else None;sf.write(f'{P}/{q}/{i:02d}.wav',z,48000)
    o={**old,'show':new['show'],'w':[[f(u),f(v)] for u,v in wt]};lj=[q for q in lj if q['i']!=i]+[o]
    for q in fj['lines']:
        if q[0]==i: q[2]=T[k][0];q[3]=' '.join(new['show'])
    print(k,'spoken',round((b-a)/48000,2),'place',round((hi-lo)/48000,2),'speed',round(tp,3),'| first words',old['w'][:3],o['w'][:3])
json.dump(sorted(lj,key=lambda o:o['i']),open(P+'/lines.json','w'),ensure_ascii=False);json.dump(fj,open(P+'/full.json','w'),ensure_ascii=False)
