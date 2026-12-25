"""clean.py DIR [CUT=line:sec,...]: the pauses of a voice become silent.
The recorder sometimes leaves a steady hum (1 to 4 kHz, nothing below 600 Hz) that swells in the pauses, and once it murmured after the last word (CUT = hand-made end of a line).
ln0 = lines as recorded (kept), ln = cleaned; the length of a line never changes, so pictures and captions stay in step."""
import sys,os,json,shutil,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
d=sys.argv[1];D=f'/tmp/w/{d}';cut=dict((int(a.split(':')[0]),float(a.split(':')[1])) for a in (sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else []))
if not os.path.exists(D+'/ln0'): shutil.copytree(D+'/ln',D+'/ln0')
tot=0;rep=[]
for o in json.load(open(D+'/lines.json')):
    i=o['i'];p=f'{D}/ln0/{i:02d}.wav';y,s=sf.read(p,dtype='float32');h=int(.01*s);n=len(y)//h
    def lev(lo,hi,w=.04):
        z=sosfiltfilt(butter(4,[lo,hi],'band',fs=s,output='sos'),y);e=np.array([np.mean(z[k*h:(k+1)*h]**2) for k in range(n)]);m=int(w/.01);return 10*np.log10(np.convolve(e,np.ones(m)/m,'same')+1e-10)
    L=lev(90,600);M=lev(900,3800);H=lev(4200,9000);rl=np.percentile(L,85);rm=np.percentile(M,85)
    hum=(L<rl-24)&(H<M+3)                      # no voice below, and not an s or sh
    G=np.ones(n);a=0
    while a<n:
        if hum[a]:
            b=a
            while b<n and hum[b]: b+=1
            if (b-a)*.01>=.16:
                # keep a short natural decay and the breath before the next word
                a2=a+(4 if a else 0);b2=b-(5 if b<n else 0)
                off=np.zeros(n,bool);off[a2:b2]=True
                for p0,q0 in o['w']:            # a word stays whole: its last k or t must not be lost; only a long hum counted into a word may go
                    u,v=max(0,int((p0-.03)/.01)),min(n,int((q0+.02)/.01))
                    if off[u:v].sum()<30: off[u:v]=False
                if b2>a2 and off.any(): G[off]=0;tot+=off.sum()*.01;rep.append((float(np.max(M[a2:b2])-rm),i,round(a2*.01,2),round(b2*.01,2)))
            a=b
        else: a+=1
    if i in cut: G[int(cut[i]/.01):]=0
    # a sound that stands alone where no word belongs (an 'eh' after the sentence, a breath before it) goes too; every one is printed
    e=np.array([np.sqrt(np.mean((y[k*h:(k+1)*h]*G[k])**2)) for k in range(n)]);e=np.sqrt(np.convolve(e**2,np.ones(2)/2,'same'));on=e>np.percentile(e,85)*.05;I=[];a=None
    for k,v in enumerate(list(on)+[False]):
        if v and a is None: a=k
        if not v and a is not None:
            if I and (a-I[-1][1])*.01<.18: I[-1][1]=k
            else: I.append([a,k])
            a=None
    W=o['w']
    for q,(a,b) in enumerate(I):
        c=[k for k,(p0,q0) in enumerate(W) if min(b*.01,q0)-max(a*.01,p0)>.06];tail=q==len(I)-1 and q and len(c)==1 and W[c[0]][0]<I[q-1][1]*.01-.12 and (a-I[q-1][1])*.01>.38
        if not c and any(p0<a*.01<q0+.05 for p0,q0 in W): continue        # the t or k that closes a word
        if (not c or tail) and b-a<100: G[max(0,a-3):b+6]=0;print(f"  stray {d} {i} {a*.01:.2f}-{b*.01:.2f} of {n*.01:.2f} | {' '.join(o['show'])}")
    g=np.repeat(G,h);g=np.pad(g,(0,len(y)-len(g)),mode='edge');k=int(.05*s);w=np.hanning(k);g=np.clip(np.convolve(g,w/w.sum(),'same'),0,1);sf.write(f'{D}/ln/{i:02d}.wav',y*g,s)
rep.sort(reverse=True);print(d,f'{tot:.1f}s silenced; loudest hums (dB below speech, line, from, to):',rep[:5])
