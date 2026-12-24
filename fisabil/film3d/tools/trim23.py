"""cut stray sounds that come after the last word (first real silence after the last word began)."""
import json,soundfile as sf,numpy as np,shutil,os
b=json.load(open('/tmp/film/F23W/best.json'))
for g in range(1,16):
    for l in json.load(open(f'/tmp/film/E{g:02d}/final/timeline.json'))['lines']:
        w=l['words'];tail=l['t1']-w[-1]['t1'];lw=w[-1]['t1']-w[-1]['t0']
        if tail<=.3 and lw<=1.35: continue
        i=l['i'];p=f"/tmp/film/F23W/t_{b[str(i)]}/line_{i:02d}.wav";x,s=sf.read(p);n=s//50
        r=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x)-n,n)]);a=int((w[-1]['t0']-l['t0']+.28)*50);q=r<.02*1.0
        c=next((k for k in range(a,len(r)-9) if q[k:k+9].all()),None)
        print(g,i,l['text'][-22:],'len %.2f'%(len(x)/s),'cut',c and c/50,(100*r[a:]).astype(int).tolist() if c is None else (100*r[c:]).astype(int).max())
        if c is None: continue
        if not os.path.exists(p+'.org'): shutil.copy(p,p+'.org')
        e=min(len(x),(c+3)*n);y=x[:e].copy();f=int(.05*s);y[-f:]*=np.linspace(1,0,f);sf.write(p,y,s,subtype='PCM_16')
