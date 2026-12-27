# soft.py: keeps the sound gentle on the ear (moaz, Dec 23: "sometimes the sounds are little bit aggressive, especially this of the animal").
#   soft_voice(V, lines): a voice whose energy sits in the piercing band (2-5 kHz: Tayf has 45% of it there, the others 2%) is turned down there and made a little warmer
#   soft_fx(fx): effects lose their sharp top and their sudden peaks
import json,os
import numpy as np
from scipy.signal import welch, firwin2, fftconvolve
from scipy.ndimage import maximum_filter1d, uniform_filter1d
S=48000
def _eq(pts,n=1025):
    f=np.array([0]+[p[0] for p in pts]+[S/2],float);g=10**(np.array([pts[0][1]]+[p[1] for p in pts]+[pts[-1][1]],float)/20);return firwin2(n,f,g,fs=S)
def _squash(x,thr,ratio,look=.004,rel=.06):
    m=np.abs(x) if x.ndim==1 else np.abs(x).max(1);e=maximum_filter1d(m,int(2*look*S)+1);e=maximum_filter1d(e,int(rel*S)//2*2+1);e=uniform_filter1d(e,int(look*S));g=np.where(e>thr,(thr/np.maximum(e,1e-9))**(1-1/ratio),1).astype(np.float32);return x*(g if x.ndim==1 else g[:,None])
def _band(y,a,b): f,p=welch(y,S,nperseg=4096);return p[(f>=a)&(f<b)].sum()/p.sum()
def _rms(y): return float(np.sqrt((y**2).mean()+1e-12))
def soft_voice(V,lines,log=print,mute='mute.json'):
    V=V.copy()
    if os.path.exists(mute):                                               # {line: seconds after its start}: a stray sound after the line (burst.py, burstchk.py) is silenced
        O={int(k):v for k,v in json.load(open(mute)).items()};nx=sorted(l['t0'] for l in lines)
        for l in lines:
            if l['i'] in O: a=int((l['t0']+O[l['i']])*S);b=int(min([l['t1']+.12]+[t for t in nx if t>l['t0']+.01])*S);n=int(.03*S);V[a:a+n]*=np.linspace(1,0,n,dtype=np.float32);V[a+n:b]=0
        log('silenced after lines',sorted(O))
    out=V.copy()
    for who in sorted({l['who'] for l in lines}):
        seg=[(int(l['t0']*S),int(l['t1']*S)) for l in lines if l['who']==who];cat=np.concatenate([V[a:b] for a,b in seg]);r=10*np.log10(_band(cat,2000,5000)+1e-9);cut=float(np.clip((r+11)*1.25,0,9.5))
        if cut<1: continue
        k=_eq([(250,0),(450,cut*.25),(1000,cut*.2),(1500,0),(2000,-cut*.8),(2600,-cut),(4000,-cut),(5200,-cut*.8),(8000,-cut*.7),(14000,-cut)]);W=fftconvolve(V,k,'same').astype(np.float32);W=_squash(W,.42,2.2);m=np.zeros(len(V),np.float32)
        for a,b in seg: m[max(0,a-int(.05*S)):b+int(.18*S)]=1
        for l in lines:                                                    # never touch the next speaker
            if l['who']!=who: m[int(l['t0']*S)-int(.01*S):int(l['t1']*S)]=0
        m=uniform_filter1d(m,int(.012*S));w2=np.concatenate([W[a:b] for a,b in seg]);g=_rms(cat)*10**(-.6/20)/_rms(w2);g=min(g,.9/max(1e-6,np.abs(w2).max())) if g>1 else g;out=out*(1-m)+W*g*m
        w3=np.concatenate([out[a:b] for a,b in seg]);log(f'voice {who}: 2-5 kHz {r:.1f} -> {10*np.log10(_band(w3,2000,5000)):.1f} dB of its energy, level {20*np.log10(_rms(w3)/_rms(cat)):+.1f} dB, peak {np.abs(w3).max():.2f}')
    return out
def soft_fx(fx,log=print):
    k=_eq([(1200,0),(2500,-3),(4000,-6),(7000,-10),(14000,-15)],513);y=np.stack([fftconvolve(fx[:,c],k,'same') for c in (0,1)],1).astype(np.float32);y=_squash(y,.22,2.6);p=lambda z:float(np.abs(z).max());log(f'effects: loudest {p(fx):.2f} -> {p(y):.2f}, 2-12 kHz part {20*np.log10(np.sqrt(_band(y.mean(1),2000,12000))/np.sqrt(_band(fx.mean(1),2000,12000)+1e-12)):+.1f} dB');return y
