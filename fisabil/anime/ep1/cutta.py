"""cutta.py [LINES=full.json] OUTDIR IN/raw_NN.wav ... : takes a spoken "-tu / -ti" out of words in ة (moaz Dec 23: no damma at their end).
The second listener lines the sounds up with the words written WITH t+vowel; the piece from the closed lips-silence of the t up to the next sound is cut at its quietest points and
joined with a 9 ms cross-fade (PAUSE=ms puts a small breath there). Only words where that listener hears a t (margin > THR, default 0) are touched. Check the result with taml.py + chk3.sh."""
import os,re,sys,json,torchaudio
sys.path.insert(0,'/home/user/anim/ep1');from gop import *
J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};e=Ear(1);THR=float(os.environ.get('THR','0'));PAUSE=float(os.environ.get('PAUSE','0'))
def ids(W): return [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for _,ps in W for p in ps]
def stem(ps):
    q=list(ps)
    while q and q[-1] in('h','t','i','u') and len(q)>2: q.pop()
    return q
def cut(f,outd,only=None):
    i=int(re.search(r'raw_(\d+)',f)[1]);l=J[i];S=l[3].split(' ');y,sr=sf.read(f);y=y if y.ndim==1 else y.mean(1);x=librosa.resample(y,orig_sr=sr,target_sr=16000);E=e.emit(x);W=[(w,[ear.fold(p) for p in ps]) for w,ps in ear.g2p_line(l[2])];cuts=[];msg=[]
    for n in range(len(W)):
        if n>=len(S) or n==len(W)-1 or not re.sub(r'[^\u0621-\u064a]','',S[n]).endswith('ة') or (only and n not in only): continue
        st=stem(W[n][1]);H={v:W[:n]+[(W[n][0],st+v.split())]+W[n+1:] for v in ('t u','t i','t a','t')};C=[W[:n]+[(W[n][0],st+v)]+W[n+1:] for v in ([],['h'])]
        L=e.ll(E,[ids(h) for h in H.values()]+[ids(c) for c in C]).tolist();b=max(range(4),key=lambda k:L[k]);mg=L[b]-max(L[4:]);
        if mg<THR and not only: continue
        h=list(H.values())[b];q=ids(h);a0=sum(len(ps) for _,ps in W[:n])+len(st);a1=a0+len(list(H)[b].split());al,s=torchaudio.functional.forced_align(E[None],torch.tensor([q]),blank=0);sp=torchaudio.functional.merge_tokens(al[0],s[0],blank=0);u=len(y)/sr/len(E)
        tv,tt,te,tn=[(sp[k].start+sp[k].end)/2*u for k in (a0-1,a0,a1-1,a1)] # middle of the vowel before, of the t, of the last extra sound, of the next sound
        w=int(.006*sr);en=np.sqrt(np.convolve(y**2,np.ones(w)/w,'same'));lo=lambda a,b_:int(a*sr)+int(np.argmin(en[int(a*sr):max(int(a*sr)+1,int(b_*sr))]))
        nx=h[n+1][1][0];c0=lo(tv+.02,tt+.03);c1=lo(te if te>tt else tt+.015,tn+.01) if te<tn else int(tn*sr)
        if c1<=c0: msg.append(f'{W[n][0]} no room');continue
        cuts.append((c0,c1));msg.append(f'{W[n][0]} +{list(H)[b]} {mg:+.1f}: cut {c0/sr:.3f}-{c1/sr:.3f} ({(c1-c0)/sr*1000:.0f} ms) before {nx}')
    k=int(.009*sr);r=np.linspace(0,1,k);out=y.copy()
    for c0,c1 in sorted(cuts,reverse=True):
        A=out[:c0+k//2].copy();B=out[c1-k//2:].copy()
        if PAUSE: A[-k:]*=1-r;B[:k]*=r;out=np.concatenate([A,np.zeros(int(PAUSE/1000*sr)),B])
        else: m=A[-k:]*(1-r)+B[:k]*r;out=np.concatenate([A[:-k],m,B[k:]])
    os.makedirs(outd,exist_ok=True);sf.write(f'{outd}/raw_{i:02d}.wav',out,sr);print(f,'|',' ; '.join(msg) or 'nothing to cut',flush=True)
if __name__=='__main__': 
    for f in sys.argv[2:]: cut(f,sys.argv[1])
