# dehum.py epN TL VOD OUTDIR [TH=-28] : takes the voice model's steady hum (0.8-4 kHz, in the pauses and under the words) out of the clips of a film. Same length, nothing moves.
# Measure = studio/tools/voice_hum/hum.py (level of the pauses against speech, band 0.9-3.8 kHz). Under the words: spectral subtraction with the clip's own pause noise as the profile.
import sys,json,os,glob,numpy as np,soundfile as sf
from scipy.signal import stft,istft
from scipy.ndimage import uniform_filter,gaussian_filter1d,median_filter
sys.path.insert(0,'/mnt/project-files/studio/tools/voice_hum');import clean as C
from concurrent.futures import ProcessPoolExecutor
def meas(y,s,words=()): # a pause must lie between the words: the s, f or kh inside a word is no hum
    h=int(.01*s);n=len(y)//h;low,mid,high=(C.level(y,s,h,n,*b) for b in ((90,600),(900,3800),(4200,9000)))
    hum=(low<np.percentile(low,85)-24)&(high<mid+3);m=np.zeros(n,bool);R=[]
    for a,b in C.runs(hum):
        if b-a<16: continue
        k=np.zeros(n,bool);k[a+4:b-5]=1
        for p,q in words: k[max(0,int((p+.03)/.01)):max(0,int((q-.05)/.01))]=0
        for u,v in C.runs(k):
            if v-u>=6: m[u:v]=1;R.append((u,v))
    d=float(np.median(mid[m])-np.percentile(mid,85)) if m.sum()>8 else None
    return d,R
def dehum(y,s,words,mild=0):
    d,R=meas(y,s,words)
    if d is None: return y,d,None,[]
    N=1024;H=256;f,t,Z=stft(y,s,nperseg=N,noverlap=N-H);A=np.abs(Z)**2;tt=t/.01
    q=np.zeros(len(t),bool)
    for a,b in R: q|=(tt>=a+1)&(tt<=b-1)
    if q.sum()<4: return y,d,None,[]
    B=(f>500)&(f<9000);lv=10*np.log10(A[B].sum(0)+1e-14);q&=lv<=np.median(lv[q])+2           # the hum itself, not the f or k that closes a word
    prof=np.percentile(A[:,q],70,axis=1);prof=np.maximum(prof,gaussian_filter1d(prof,1.0));hl=float(np.median(lv[q]))
    P=uniform_filter(A,(1,3));G=np.sqrt(np.clip(1-(.8 if mild else 2.0)*prof[:,None]/(P+1e-14),0,1));band=np.clip((f-500)/250,0,1)*np.clip((7000-f)/1500,0,1)
    fl=10**((-9 if mild else -20)/20);G=np.maximum(G,fl);G=uniform_filter(G,(3,3));G=1-(1-G)*band[:,None]
    x=istft(Z*G,s,nperseg=N,noverlap=N-H)[1][:len(y)].astype(np.float32);x=np.pad(x,(0,len(y)-len(x)))
    # the pauses go quiet (30 dB down), but only where nothing except the hum is heard: the closing f, k, h, ayn of a word is louder than the hum or has another colour, it stays
    h=int(.01*s);n=len(y)//h;g=np.ones(n);X=uniform_filter(A*(A>3.5*prof[:,None]),(1,3));ex=10*np.log10(X[B].sum(0)+1e-14);louder=np.interp(np.arange(n),tt,((ex>hl-7)|(lv>hl+3.5)).astype(float))>.34
    for a,b in R:
        u,v=a,b # only at the two edges of the pause: up to .2 s after a word, .12 s before the next one
        while u<min(b,a+20) and louder[u:u+3].any(): u+=1
        while v>max(u,b-12) and louder[max(u,v-3):v].any(): v-=1
        if v-u>=5: g[u+1:v-1]=.03
    k=np.hanning(int(.03*s));w=np.repeat(g,h);w=np.pad(w,(0,len(y)-len(w)),mode='edge');z=x*np.convolve(w,k/k.sum(),'same').astype(np.float32)
    st=C.clean(z,s,words)[2];z=cut(z,s,st)
    return z,d,meas(z,s,words)[0],st
def cut(z,s,st):
    g=np.ones(len(z),np.float32)
    for a,b,_ in st: g[max(0,int((a-.03)*s)):int((b+.06)*s)]=0
    k=np.hanning(int(.05*s));return (z*np.clip(np.convolve(g,k/k.sum(),'same'),0,1)).astype(np.float32)
def one(a):
    F,o,w,th,mild=a;y,s=sf.read(F,dtype='float32');y=y if y.ndim==1 else y[:,0];d0=meas(y,s,w)[0]
    if d0 is None or d0<th: # no hum: only a syllable that belongs to no word is taken out
        z,_,st=C.clean(y,s,w)
        if not st: return F,d0,None,[],0
        z=cut(y,s,st);sf.write(o,z,s,subtype='PCM_16');return F,d0,None,st,1
    z,d,e,st=dehum(y,s,w,mild);r=float((z*y).sum()/np.sqrt((z*z).sum()*(y*y).sum()+1e-12));sf.write(o,z,s,subtype='PCM_16');return F,d0,e,st,r
if __name__=='__main__':
    E,TL,V,O=sys.argv[1:5];th=float(sys.argv[5]) if len(sys.argv)>5 else -28;os.makedirs(O,exist_ok=True);T=json.load(open(f'{E}/{TL}'));J=[];MILD=set(map(int,os.environ.get('MILD','').split()))  # MILD="41 101": only these lines, softly (the listeners lost a sound of theirs)
    for l in T['lines']:
        F=f"{E}/{V}/{l['i']:02d}.wav"
        if MILD and l['i'] not in MILD: continue
        if os.path.exists(F): J.append((F,f"{O}/raw_{l['i']:02d}.wav",[(a-l['t0'],b-l['t0']) for a,b in l['words']],th,bool(MILD)))
    with ProcessPoolExecutor(int(os.environ.get('NP','2'))) as ex: R=list(ex.map(one,J,chunksize=8))
    D=[r for r in R if r[4]];n=lambda F:int(os.path.basename(F)[:-4])
    print(E,len(R),'clips, cleaned',len(D),'| after: worst',sorted([(round(r[2],1),n(r[0])) for r in D if r[2] is not None],reverse=True)[:4],'| likeness lowest',sorted((round(r[4],3),n(r[0])) for r in D)[:5])
    json.dump({n(r[0]):dict(before=r[1],after=r[2],stray=r[3]) for r in D},open(O+('/log_mild.json' if MILD else '/log.json'),'w'))
    S={l['i']:l for l in T['lines']}
    for r in D:
        for a,b,g in r[3]: l=S[n(r[0])];print('  stray',l['i'],l['who'],f'{a:.2f}-{b:.2f} of {l["t1"]-l["t0"]:.2f} {g:.0f} dB',l.get('show','')[-22:],'%.2f'%(l['words'][-1][1]-l['t0']))
