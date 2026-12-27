# effect makers, all synthesised (no samples)
import math,subprocess,re
import numpy as np, soundfile as sf
from scipy.signal import stft,istft,butter,sosfilt,fftconvolve
S=48000;R=np.random.default_rng(4)
tt=lambda d:np.arange(int(d*S))/S
def sweep(d,f,bw=.5,env=None):
    x=R.standard_normal(int(d*S));F,TT,Z=stft(x,S,nperseg=1024);u=TT/d;fc=np.interp(u,np.linspace(0,1,len(f)),f);G=np.exp(-.5*(np.log2((F[:,None]+20)/fc[None,:])/bw)**2);y=istft(Z*G,S,nperseg=1024)[1][:len(x)];y/=np.abs(y).max()+1e-9;e=np.interp(np.linspace(0,1,len(y)),np.linspace(0,1,len(env)),env) if env else np.sin(np.linspace(0,np.pi,len(y)))**1.5;return y*e
def thump(f0=130,f1=42,d=.5,k=9): t=tt(d);ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*22))/S;return np.sin(ph)*np.exp(-t*k)*np.minimum(1,t*600)
def impact(): x=thump(150,38,1.1,5);n=sweep(.5,[3000,500],1.3,[1,.25,.05,0]);x[:len(n)]+=n*.55;return np.tanh(x*1.6)*.8
def bell(f,d=1.2,k=4,p=((1,1),(2.01,.5),(2.76,.32),(5.4,.18))): t=tt(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(1+.5*i)) for i,(m,a) in enumerate(p))*np.minimum(1,t*900)*.5
def clack(p=1): t=tt(.14);x=(np.sin(2*np.pi*950*p*t)*np.exp(-t*60)+.7*np.sin(2*np.pi*2350*p*t)*np.exp(-t*85)+.9*np.sin(2*np.pi*190*t)*np.exp(-t*38));n=R.standard_normal(len(t))*np.exp(-t*220);return (x+n*.8)*.6
def boing(d=.55,f=170): t=tt(d);fr=f*(1+1.1*t/d+.35*np.sin(2*np.pi*(13-8*t)*t));ph=2*np.pi*np.cumsum(fr)/S;return (np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*np.exp(-t*5)*np.minimum(1,t*200)*.7
def chirp(a,b,d,k=8): t=tt(d);ph=2*np.pi*np.cumsum(a*(b/a)**(t/d))/S;return np.sin(ph)*np.minimum(1,t*300)*np.exp(-t*k)
def pop(f=520): return chirp(f,f*2.4,.07,18)
def pad(ch,d,at=.4,rl=.8): t=tt(d);x=sum(np.sin(2*np.pi*f*(1+.002*j)*t+j)*(1/(1+.35*i)) for i,f in enumerate(ch) for j in (-1,0,1));e=np.minimum(1,t/at)*np.minimum(1,(d-t)/rl);return x*e/len(ch)/2.2
def riser(d): t=tt(d);x=sweep(d,[250,5200],.6,[0,.12,.4,1]);y=np.sin(2*np.pi*np.cumsum(110*2**(2.2*t/d))/S)*(t/d)**2;return x*.6+y*.35

