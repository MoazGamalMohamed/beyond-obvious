# word endings: how much of the sound just before and after each word end did the cleaning take, beyond the hum itself?
import sys,json,os,numpy as np,soundfile as sf
sys.path.insert(0,'/mnt/project-files/studio/tools/voice_hum');import clean as C
A='/home/user/anim/';V={1:('finalF','tlF2.json'),2:('final2','tl.json'),3:('final2','tl2.json'),4:('final2','tl.json')}
for n in map(int,sys.argv[1:]):
    v,t_=V.get(n,('final','tl.json'));T={l['i']:l for l in json.load(open(f'{A}ep{n}/{t_}'))['lines']};G=json.load(open(f'/tmp/dh{n}/log.json'));out=[]
    for f in sorted(os.listdir(f'/tmp/dh{n}')):
        if not f.startswith('raw_'): continue
        i=int(f[4:-4]);p=f'{A}ep{n}/{v}/pre_dh/{i:02d}.wav';p=p if os.path.exists(p) else f'{A}ep{n}/{v}/{i:02d}.wav';y,s=sf.read(p,dtype='float32');z,_=sf.read(f'/tmp/dh{n}/{f}',dtype='float32');h=int(.01*s);m=len(y)//h;l=T[i]
        E=lambda q:10*np.log10((q[:m*h].reshape(m,h)**2).mean(1)+1e-10);a,b=E(y),E(z);ref=np.percentile(a,85);lost=(a-b>10) # frames that nearly vanished
        S=[(p_,q_) for p_,q_,_ in G[str(i)]['stray']];fl=np.percentile(a,12) if (a>ref-70).mean()>.95 else -90
        for k,(w0,w1) in enumerate(l['words']):
            u=int((w1-l['t0']-.05)/.01);nxt=l['words'][k+1][0]-l['t0'] if k+1<len(l['words']) else 9e9;e=int(min(w1-l['t0']+.13,nxt)/.01);fr=[j for j in range(max(0,u),min(m,e)) if lost[j] and a[j]>ref-32 and not any(p_-.06<=j*.01<=q_+.08 for p_,q_ in S)]
            if len(fr)>=4: out.append((round(float(max(a[j] for j in fr)-ref)),i,l['who'],l.get('show','').split()[k] if k<len(l.get('show','').split()) else k,round(w1-l['t0'],2),(round(fr[0]*.01,2),round(fr[-1]*.01,2))))
    print(n,len(out),sorted(out,reverse=True)[:9])
