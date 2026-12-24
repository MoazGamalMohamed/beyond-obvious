"""trimleak.py: cut a recording where the written line ends and the nonsense starts (see leak.py). The cut is put at the quietest moment near the place both listeners give.
   LINES=full.json python trimleak.py OUTDIR file.wav:LINE[:seconds] ...    (seconds = force the place)"""
import json,os,sys,numpy as np,soundfile as sf,librosa
from leak import Ear,ear,heard,runs
if __name__=='__main__':
    J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};od=sys.argv[1];os.makedirs(od,exist_ok=True);ears=[Ear(0),Ear(1)]
    for q in sys.argv[2:]:
        z=q.split(':');w=z[0];i=int(z[1]);x,s=sf.read(w,dtype='float32');x=x if x.ndim==1 else x.mean(1);exp=[p for _,ph in ear.g2p_line(J[i][2]) if ph for p in ph]
        if len(z)>2: T=float(z[2])
        else:
            y=librosa.resample(x,orig_sr=s,target_sr=16000);c=[]
            for e in ears:
                h=heard(e,e.emit(y));best=min(range(1,len(h)+1),key=lambda n:(sum(runs(exp,h[:n])[k][0] for k in (1,2))*.0+runs(exp,h[:n])[3],n));c.append((h[best][1] if best<len(h) else 1)*len(x)/s);print(i,'ear',round(c[-1],2),' '.join(p for p,_ in h[:best][-7:]),'||',' '.join(p for p,_ in h[best:best+8]))
            T=min(c)
        a=max(0,int((T-.16)*s));b=min(len(x),int((T+.06)*s));k=int(.02*s);r=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'));m=a+int(np.argmin(r[a:b])) if b>a else len(x);y=x[:m+int(.01*s)].copy();n=int(.035*s);y[-n:]*=np.linspace(1,0,n);sf.write(f'{od}/raw_{i:02d}.wav',y,s);print(i,'cut at %.2f of %.2f s, level there %.4f (line %.3f)'%(m/s,len(x)/s,r[m] if m<len(x) else 0,np.sqrt((x**2).mean())),flush=True)
