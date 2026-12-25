# hush.py CODE.. : silence the hum in the pauses inside the lines (vo.wav -> vo.wav, first original kept as vo_hum.wav). Same length, nothing moves.
# Uses the shared detector studio/tools/voice_hum/clean.py. Stray sounds are only printed, never cut here.
import sys,os,json,shutil,numpy as np,soundfile as sf
sys.path.insert(0,'/mnt/project-files/studio/tools/voice_hum');import clean as C
sys.path.insert(0,'/tmp/tools');from dehum import dehum,pauses   # tone under the words (Wiener filter, profile from the pauses of the same line)
W=np.hanning(int(.03*48000));W/=W.sum()
def hush(y,s,words):
    h=int(C.STEP*s);n=len(y)//h;lo,mi,hi=(C.level(y,s,h,n,*b) for b in ((90,600),(900,3800),(4200,9000)))
    sl,sm=np.percentile(lo,85),np.percentile(mi,85);g=np.ones(n);out=[]
    for a,b in C.runs((lo<sl-24)&(hi<mi+3)):
        if b-a<14: continue
        a2,b2=a+((12 if b>=n-2 else 4) if a else 0),b-(4 if b<n else 0);lv=np.median(np.maximum(mi,hi)[(a2+b2)//2:b2]) if b2-a2>8 else 99   # the breath that closes a word (h, t, k) stays: cut only once the level has come down to the tone
        while a2<b2 and max(mi[a2],hi[a2])>lv+4: a2+=1
        off=np.zeros(n,bool);off[a2:b2]=True
        for p,q in words:
            u,v=max(0,int((p-.03)/C.STEP)),min(n,int((q+.02)/C.STEP))
            if off[u:v].sum()<30: off[u:v]=False
        d=float(np.median(mi[a2:b2])-sm) if b2>a2 else 0
        if b2>a2 and off.any() and ((b2-a2)>=20 or d<-20): g[off]=0;out.append((round(float(np.median(mi[a2:b2])-sm),1),round(a2*C.STEP,2),round(b2*C.STEP,2)))
    G=np.repeat(g,h);G=np.pad(G,(0,len(y)-len(G)),mode='edge')
    return y*np.convolve(G,W,'same').astype('float32'),out
if __name__=='__main__':
    tot=0;H=[]
    for c in sys.argv[1:]:
        D=f'/tmp/film/{c}/final/'
        if not os.path.exists(D+'vo_hum.wav'): shutil.copy(D+'vo.wav',D+'vo_hum.wav')
        v,s=sf.read(D+'vo_hum.wav',dtype='float32');z=v.copy();L=json.load(open(D+'timeline.json'))['lines']
        for k,l in enumerate(L):
            if l['who']!='Z': continue
            nx=L[k+1]['t0'] if k+1<len(L) else len(v)/s
            a,b=int(max(0,l['t0']-.06)*s),int(min(nx-.02,l['t1']+.5)*s);b0=np.flatnonzero(np.abs(v[a:b])>0);b=a+b0[-1]+1
            r=v[a:b].copy();W_=[(w['t0']-a/s,w['t1']-a/s) for w in l['words']];m_,lev=pauses(r);in_=[1 for p,q in C.runs(m_) if q-p>=14 and q<len(m_)-12]
            if not in_: lev=None                                            # a whispered last letter is not a pause
            u,_=dehum(r) if lev is not None else dehum(r,1.2,-8.)          # no pause to measure in: gently
            if lev is None or lev<-15:                                       # soft last letters (h, a, n) keep at least half their strength
                _,o0=hush(r,s,W_);m=np.zeros(len(r),'float32')
                for e in [len(r)/s]+[p for _,p,q in o0]: m[max(0,int((e-.24)*s)):int((e+.02)*s)]=.5
                u=u+np.convolve(m,W,'same').astype('float32')*(r-u)
            y,o=hush(u,s,W_);z[a:b]=y;tot+=sum(q-p for _,p,q in o);H+=[(d,c,l['i'],p,q) for d,p,q in o]
        sf.write(D+'vo.wav',z,s,subtype='PCM_16')
    H.sort(reverse=True);print(f'{len(H)} pauses, {tot:.0f} s silent; loudest',H[:10])
