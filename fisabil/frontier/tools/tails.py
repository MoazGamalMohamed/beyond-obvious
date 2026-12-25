"""tails.py DIR...: hum still left inside or beside a word: no voice below 600 Hz for a quarter of a second, yet the middle band is loud"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
for d in sys.argv[1:]:
    for o in json.load(open(f'/tmp/w/{d}/lines.json')):
        y,s=sf.read(f"/tmp/w/{d}/ln/{o['i']:02d}.wav",dtype='float32');h=int(.01*s);n=len(y)//h
        def lev(a,b):
            z=sosfiltfilt(butter(4,[a,b],'band',fs=s,output='sos'),y);return 10*np.log10(np.convolve([np.mean(z[k*h:(k+1)*h]**2) for k in range(n)],np.ones(4)/4,'same')+1e-10)
        L=lev(90,600);M=lev(900,3800);H=lev(4200,9000);q=(L<np.percentile(L,85)-24)&(M>np.percentile(M,85)-16)&(H<M-4);a=0
        while a<n:
            b=a
            while b<n and q[b]: b+=1
            if b-a>=20:
                w=[t for t,(u,v) in zip(o['show'],o['w']) if u<b*.01 and v>a*.01];print(f"{d}:{o['i']}:{a*.01:.2f}-{b*.01:.2f} M{M[a:b].max()-np.percentile(M,85):.0f} of {n*.01:.2f} {' '.join(w)}")
            a=max(b,a+1)
