# music + effects + voices -> mix.wav (48 kHz stereo). Every effect is synthesised here; music: "Investigations" Kevin MacLeod, CC BY 4.0
import json,math,subprocess,sys
import numpy as np, soundfile as sf
from scipy.signal import stft,istft,butter,sosfilt,fftconvolve
import os
S=48000;T=json.load(open(os.environ.get('TL','tl.json')));L=T['lines'];END=T['end'];N=int(END*S);R=np.random.default_rng(4)
A=lambda i:L[i]['t0'];B=lambda i:L[i]['t1'];w=lambda i,k:L[i]['words'][k][0]
fx=np.zeros((N+S*4,2),np.float32)
def put(x,t,g=1,pan=0):
    i=max(0,int(t*S));x=np.asarray(x,np.float32);n=min(len(x),len(fx)-i);a=(pan+1)*math.pi/4;fx[i:i+n,0]+=x[:n]*g*math.cos(a)*1.3;fx[i:i+n,1]+=x[:n]*g*math.sin(a)*1.3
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
# --- cold open: heart, drone, steel
z=A(0)-.04;drone=pad([55,82.4,110,116.5],z+.05,.8,.03);put(drone,0,.42)
for k in range(int(z/.62)+1):
    t0=.25+k*.62
    if t0<z-.15: put(thump(95,48,.3,14),t0,.8);put(thump(80,42,.3,15),t0+.17,.55)
put(sweep(1.5,[5200,9000],.25,[0,.4,.2,1,0]),.9,.10);put(bell(3100,1.1,3.2),.42*z,.13,.3);put(bell(4150,.9,3.6),z*.86,.16,.2);put(riser(1.3),z-1.3,.35)
put(impact(),z,.95);put(sweep(.4,[600,4500],.8),z-.12,.4)
put(sweep(.32,[2500,700],.8),w(0,1)-.14,.28)
# circles
c=w(1,2)-.05;put(sweep(.9,[400,3800],.7),c-.15,.35)
for i,f in enumerate([523,659,784,988,1175,1319,1568]): put(bell(f,1.3,3),c+i*.075,.17,(-1)**i*.5)
put(pop(300),B(1)+.5,.5);put(boing(.5,230),A(2)-.1,.32,.2)
# name card
a=A(3)-.06;put(impact(),a,.8);put(sweep(.3,[900,5000],.7),a,.4,-.4);put(thump(170,60,.3,12),w(3,1)-.05,.5);put(bell(1568,.7,5),w(3,3),.14);put(chirp(900,300,.35,5),w(3,5),.22);put(sweep(.3,[3000,600],.8),A(4)-.22,.28)
k=w(4,4)-.08;put(impact(),k,.9);put(pad([98,116.5,138.6,196],1.3,.02,1.0),k,.5)
# painter
p=w(5,5)-.1;d=(p-A(5))/6
for i in range(6): put(thump(210,120,.07,40),A(5)+i*d,.32,-.5+.12*i);put(clack(.35),A(5)+i*d,.05,-.5+.12*i)
D=B(5)+.1-p
for i in range(7): put(sweep(max(.2,D*.3),[700,1700,900],.7),p+D*i*.11,.24,-.3+.1*i);put(bell([523,587,659,698,784,880,988][i],.6,6),p+D*i*.11,.10)
# interrogation
q=A(6)-.06;put(sweep(.25,[500,3500],.8),q-.06,.42,-.6);put(clack(.6),q+.1,.5,-.5)
q=A(7)-.1;put(sweep(.2,[500,3500],.8),q-.04,.35,.5)
for i in range(7): put(clack(.85+.07*i),A(7)+i*.11+.04,.62,.35)
put(sweep(.2,[700,3000],.8),A(8)-.12,.28,-.5);put(sweep(.22,[500,3500],.8),A(9)-.14,.4,.5);put(clack(.45),A(9)+.04,.8,.5);put(sweep(.7,[300,2600],.7),w(9,4)-.35,.35)
# skinny
q=w(10,len(L[10]['words'])-1);put(boing(.6,150),q,.42);put(chirp(500,1500,.25,6),q,.12)
# darkness and the light
q=A(11)-.45;put(thump(110,40,.8,6),q,.7);put(clack(.5),q,.4);l=A(11)-.28
put(riser(.7),l-.15,.3);put(impact(),l+.5,.6);put(sweep(.5,[800,7000],.7),l+.1,.35,.4);put(pad([130.8,196,261.6,329.6,392],A(12)-l-.2,.25,.9),l+.5,.40)
for i,f in enumerate([523.3,587.3,659.3,784,880,1046.5,1174.7]): put(bell(f,2.2,1.9),l+.55+i*.11,.19,-.6+.2*i);put(bell(f*2,1.8,2.4),l+1.5+i*.085,.08,.6-.2*i)
# taste
q=A(12)-.7;put(chirp(380,1500,.16,6),q+.12,.4,.1);put(sweep(.1,[2500,900],.9,[1,.4,0]),q+.33,.55,.5);put(chirp(1400,420,.18,6),q+.42,.3,.2);put(chirp(420,140,.5,3),q+.72,.26,-.1)
# colours on me
q=A(13)-.1;put(pad([261.6,329.6,392,523.3],A(14)-q,.2,.5),q,.22)
for i in range(9): put(bell([1046,1318,1568,1760][i%4],.5,7),q+.15+i*.17,.09,math.sin(i))
# discovery + flight
q=A(14)-.12;put(sweep(.35,[6000,1200],.6),q,.3);put(bell(1760,1.2,3),q,.18);f=w(14,4)-.12;put(sweep(A(15)-f,[300,1500,4200,900],.9),f,.62);put(riser(A(15)-f-.1),f,.25)
q=A(15)-.1;put(impact(),q,.7);put(bell(1318,2.2,1.6),q+.05,.24);put(bell(1975,2,1.8),q+.12,.14)
# case
q=A(16)-.12;put(clack(.5),q,.9);put(clack(.42),q+.12,.7);put(thump(140,45,.6,8),q,.7);q=w(16,2)-.08
for i in range(4): put(thump(190+20*i,70,.3,12),q+i*.12+.03,.6,.6-.4*i);put(pop(420+90*i),q+i*.12+.03,.25,.6-.4*i)
q=w(16,4)-.1;put(pad([55,58.3,82.4,110],B(16)-q+.3,.4,.3),q,.55);put(riser(B(16)-q),q,.42)
for k in range(5): put(thump(90,46,.3,14),q+.1+k*.5,.6)
put(clack(1.4),A(17)-.1,.3);put(pop(700),A(17),.4);put(boing(.5,260),B(17)+.05,.35)
q=A(18)-.1;put(sweep(.45,[500,5000],.8),q,.4);put(thump(120,50,.5,8),q+.2,.6);t1=B(18)+.12
put(riser(.6),t1-.6,.3);put(impact(),t1,1);put(sweep(.6,[7000,900],.8),t1,.3);put(thump(200,60,.4,10),t1+.42,.8)
for i,f in enumerate([523.3,659.3,784,1046.5,1318.5,1568,2093]): put(bell(f,1.8,2.4),t1+.05+i*.06,.17,-.6+.2*i)
# --- music, shaped to the story
def mus(ss,d): r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i','../mus/Investigations.mp3','-af','acompressor=threshold=-26dB:ratio=3:attack=8:release=220:makeup=4','-f','f32le','-ar','48000','-ac','2','-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).copy()
M=np.zeros((N+S*4,2),np.float32)
def lay(x,t): i=int(t*S);n=min(len(x),len(M)-i);M[i:i+n]+=x[:n]
def fade(x,a,b):
    n=int(a*S);x[:n]*=np.linspace(0,1,n)[:,None];n=int(b*S);x[-n:]*=np.linspace(1,0,n)[:,None];return x
dk=A(11)-.45;lay(fade(mus(0,dk-z),.004,.05),z);r1=A(12)-.75;r2=w(16,4)-.1;lay(fade(mus(dk-z,r2-r1),.25,.06),r1);lay(fade(mus(0,END-t1+.5),.004,.02),t1);r3=A(17)-.1
lp=sosfilt(butter(2,420,'low',fs=S,output='sos'),M,axis=0);t=np.arange(len(M))/S
muf=np.interp(t,[0,r1,r1+.2,A(14)-.2,A(14)+.1,99],[0,0,.75,.75,.35,0]);M=M*(1-muf[:,None])+lp*muf[:,None]*1.5
# --- voices, a small room, ducking
vo=sf.read(os.environ.get('VOD','final')+'/vo.wav',dtype='float32')[0];V=np.zeros(len(M),np.float32);n=min(len(vo),len(V));V[:n]=vo[:n]
from soft import soft_voice,soft_fx
V=soft_voice(V,L,mute='mute_open.json');fx=soft_fx(fx)
rv=np.zeros((len(V),2),np.float32)
for d,g,c_ in ((.021,.16,0),(.034,.13,1),(.047,.10,0),(.061,.08,1),(.083,.055,0),(.107,.04,1)): k=int(d*S);rv[k:,c_]+=V[:-k]*g
rv=sosfilt(butter(2,[250,4200],'band',fs=S,output='sos'),rv,axis=0)
e=np.abs(V);k=int(.02*S);e=fftconvolve(e,np.ones(k)/k,'same');on=(e>.012).astype(np.float32);k=int(.28*S);on=fftconvolve(on,np.hanning(k)/np.hanning(k).sum()*1.6,'same').clip(0,1)
duck=1-.62*on;dfx=1-.5*on
mx=V[:,None]*1.0+rv*.55+M*(.50*duck)[:,None]+fx*(.34*dfx)[:,None]
mx=mx[:N];n=int(.35*S);mx[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('pre.wav',mx.astype(np.float32),S,subtype='FLOAT')
subprocess.run("ffmpeg -v error -y -i pre.wav -af 'volume=0dB,alimiter=limit=0.84:level=false:attack=4:release=80' p2.wav",shell=True,check=True)
r=subprocess.run("ffmpeg -hide_banner -nostats -i p2.wav -af ebur128=framelog=verbose -f null -",shell=True,capture_output=True,text=True).stderr
import re;I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]);print('LUFS before',I)
subprocess.run(f"ffmpeg -v error -y -i pre.wav -af 'volume={-14.5-I:.2f}dB,alimiter=limit=0.84:level=false:attack=4:release=80' -c:a pcm_s16le {os.environ.get('OUT','mix.wav')}",shell=True,check=True)
r=subprocess.run(f"ffmpeg -hide_banner -nostats -i {os.environ.get('OUT','mix.wav')} -af ebur128=peak=true:framelog=verbose -f null -",shell=True,capture_output=True,text=True).stderr;print('final',re.findall(r'I:\s+(-[\d.]+)',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
# voice against everything else, line by line (dB)
bed=(M*(.50*duck)[:,None]+fx*(.34*dfx)[:,None])[:N].mean(1)
for l in L: a,b=int(l['t0']*S),int(l['t1']*S);print(l['i'],round(20*np.log10(np.sqrt((V[a:b]**2).mean())/(np.sqrt((bed[a:b]**2).mean())+1e-6)),1),end=' | ')
print()
