"""snd.py: the sound workshop of films 3 and later: every effect is made here from sines and noise (nothing sampled), music by Kevin MacLeod (CC BY 4.0), soft on the ear, voice always on top.
   RR = folder of the clock, FF = folder of the voice and the result"""
import json,os,sys,numpy as np,soundfile as sf,subprocess,librosa
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
sys.path.insert(0,'/tmp/w/src/fisabil/anime/ep1');from soft import soft_voice,soft_fx
RR=os.environ['RR'];FF=os.environ['FF'];S=48000;J=json.load(open(RR+'/timeline.json'));E=J['E'];N=int(E*S);T={s['shot']:s for s in J['shots']};R=np.random.default_rng(5);fx=np.zeros((N+S*6,2),np.float32);wet=np.zeros_like(fx)
ar=lambda d:np.arange(int(d*S))/S
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=S,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=S,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=S,output='sos'),x)
nz=lambda d:R.standard_normal(int(d*S))
def env(t,a,d): return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def put(t,x,g=1,pan=0.,rv=.15):
    a=int(t*S)
    if a<0: x=x[-a:];a=0
    x=x[:max(0,len(fx)-a)].astype(np.float32);p=np.broadcast_to(np.asarray(pan,np.float32)[:len(x)] if np.ndim(pan) else pan,x.shape);p=np.clip(p,-1,1);q=np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*g*1.414;fx[a:a+len(x)]+=q;wet[a:a+len(x)]+=q*rv
def sweep(d,f0,f1,p=1.,w=0): t=ar(d);f=f0*(f1/f0)**((t/d)**p);return np.sin(2*np.pi*np.cumsum(f)/S)*(1-w)+w*2/np.pi*np.arcsin(np.sin(2*np.pi*np.cumsum(f)/S))
def moving(d,f0,f1,bw=.5):      # noise whose colour slides from f0 to f1
    x=nz(d);n=1024;h=256;w=np.hanning(n);y=np.zeros(len(x)+n);fr=np.fft.rfftfreq(n,1/S)
    for i in range(0,len(x)-n,h): u=i/len(x);c=f0*(f1/f0)**u;y[i:i+n]+=np.fft.irfft(np.fft.rfft(x[i:i+n]*w)*np.exp(-(np.log2(np.maximum(fr,20)/c)/bw)**2),n)*w
    return y[:len(x)]/(np.abs(y).max()+1e-9)
def whoosh(t,d,f0,f1,g=.3,pan=(-.6,.6),pk=.6,rv=.25): x=moving(d,f0,f1);u=np.linspace(0,1,len(x));e=np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.5);put(t,x*e,g,np.linspace(*pan,len(x)),rv)
def shutter(t,g=.5,pan=0):
    for dt,f,k in((0,1500,1),(.055,1050,.8)): q=ar(.05);put(t+dt,(bp(nz(.05),500,4200)*env(q,.0008,.009)*1.2+np.sin(2*np.pi*f*.35*q)*env(q,.001,.012)*.5),g*k,pan,.2)
    q=ar(.9);put(t,np.sin(2*np.pi*1975*q)*env(q,.004,.22)*.09+np.sin(2*np.pi*2960*q)*env(q,.004,.12)*.04,g,pan,.5)
def boom(t,g=.8,f=52,d=.55,rub=0): q=ar(2.2);x=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-q/.045)))/S)*env(q,.004,d)+lp(nz(2.2),240)*env(q,.003,.16)*1.6;put(t,np.tanh(x*1.2)*.8,g,0,.35); 
def rubble(t,d,g=.3,n=60):
    for _ in range(n): u=R.random()**1.6*d;f=R.uniform(120,700);q=ar(.12);put(t+u,(bp(nz(.12),f*.7,f*2.4)*1.6+np.sin(2*np.pi*f*q)*.4)*env(q,.002,R.uniform(.012,.035)),g*R.uniform(.25,1)*(1-u/d*.7),R.uniform(-.8,.8),.3)
def bell(t,f,g=.15,d=.7,pan=0,rv=.5): q=ar(d*4);put(t,sum(a*np.sin(2*np.pi*f*m*q)*env(q,.003,d/k) for m,a,k in((1,1,1),(2.01,.35,1.8),(3.02,.14,3))),g,pan,rv)
def pop(t,f=420,g=.3,pan=0): q=ar(.14);put(t,np.sin(2*np.pi*np.cumsum(f*(1+1.2*np.exp(-q/.018)))/S)*env(q,.002,.035),g,pan,.2)
def boing(t,g=.3,f=150,pan=0): q=ar(.9);put(t,np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*11*q)*np.exp(-q*3.2)+.5*np.exp(-q*14)))/S)*env(q,.004,.24),g,pan,.2)
def tick(t,f=1100,g=.12,pan=0): q=ar(.05);put(t,np.sin(2*np.pi*f*q)*env(q,.001,.009)+bp(nz(.05),900,3000)*env(q,.0006,.004)*.5,g,pan,.2)
def pad(t,d,fs,g=.1,a=.5,rl=.6,pan=0,br=0): q=ar(d);x=sum(np.sin(2*np.pi*f*q+R.random()*6)+.5*np.sin(2*np.pi*f*1.003*q+R.random()*6) for f in fs)/len(fs);e=np.minimum(1,q/a)*np.minimum(1,(d-q)/rl);put(t,x*np.clip(e,0,1)*(1+br*np.sin(2*np.pi*q/1.5)),g,pan,.4)
inv=lambda a,b,v:a+(b-a)*v
io=lambda u:np.where(u<.5,4*u**3,1-(-2*u+2)**3/2)
def sea_(a,b,g=.3,f=420,per=3.4,sw=.6):      # waves: slow swells of soft noise, left and right not the same
    d=b-a+.6;q=ar(d)
    for p,ph in((-.6,0.),(.6,1.9)): put(a,lp(nz(d),f)*((1-sw)+sw*np.sin(np.pi*q/per+ph)**2)*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.6),g,p,.2)
def wind(a,b,g=.2,f=(180,520)):
    d=b-a+.5;q=ar(d);put(a,bp(nz(d),*f)*(.55+.45*np.sin(2*np.pi*q*.21+1)*np.sin(2*np.pi*q*.13))*np.minimum(1,q/.6)*np.minimum(1,(d-q)/.6),g,.3*np.sin(q*.5),.3)
def plink(t,g=.2,f=900,pan=0): q=ar(.5);put(t,np.sin(2*np.pi*np.cumsum(f*(1+.55*np.minimum(1,q/.05)))/S)*env(q,.003,.07),g,pan,.8)

def scratch(t,d,g=.1,lo=1500,hi=4200,rate=9,pan=0):      # a pen or a piece of chalk: short soft strokes
    q=ar(d);x=bp(nz(d),lo,hi)*np.abs(np.sin(np.pi*rate*q+np.sin(q*7)))**1.6*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.05);put(t,x,g,pan,.15)
def step(t,g=.4,f=44): q=ar(.8);put(t,lp(nz(.8),150)*env(q,.006,.12)*1.6+np.sin(2*np.pi*f*q)*env(q,.005,.16),g,0,.35)
def tone(t,d,f0,f1,g=.1,p=1.,a=.2,r=.2,pan=0,rv=.3,h2=.3): q=ar(d);f=f0*(f1/f0)**((q/d)**p);h=2*np.pi*np.cumsum(f)/S;put(t,(np.sin(h)+h2*np.sin(2*h))*np.minimum(1,q/a)*np.minimum(1,(d-q)/r),g,pan,rv)
def chord(t,fs,g=.07,d=1.2,gap=.07): [bell(t+i*gap,f,g,d,inv(-.6,.6,i/max(1,len(fs)-1)),.8) for i,f in enumerate(fs)]
PENTA=[523.3,587.3,659.3,784,880,1046.5,1174.7,1318.5,1568]
# ---- music
mu=np.zeros((N,2),np.float32)
def seg(name,t0,t1,at,g,fi=.25,fo=.35):
    x,_=librosa.load(f'/tmp/w/mus/{name}.mp3',sr=S,mono=False,offset=at,duration=t1-t0+fo);x=np.atleast_2d(x);x=(x if x.shape[0]==2 else np.repeat(x,2,0)).T.copy();x*=.1*10**(g/20)/np.sqrt((x**2).mean());n=len(x);a=int(fi*S);b=int(fo*S);x[:a]*=np.linspace(0,1,a)[:,None]**.5;x[-b:]*=np.linspace(1,0,b)[:,None];i=int(t0*S);m=min(n,N-i);mu[i:i+m]+=x[:m]
A=lambda n:T[n]['a']
def finish():
    global fx,mu
    ir=np.stack([lp(R.standard_normal(int(2.2*S)),4200)*np.exp(-ar(2.2)/.45) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(fx)] for c in(0,1)],1).astype(np.float32);fx=soft_fx((fx+rv*.9)[:N])
    b=int(1.0*S);mu[-b:]*=np.linspace(1,0,b)[:,None]**.7;mu=np.stack([hp(mu[:,c],60) for c in(0,1)],1).astype(np.float32)
    # ---- voice, ducking, master
    V,_=sf.read(FF+'/voice.wav',dtype='float32');V=np.pad(V,(0,max(0,N-len(V))))[:N];V=soft_voice(V,J['lines'],mute='none')
    k=np.zeros(N,np.float32)
    for l in J['lines']: k[max(0,int((l['t0']-.1)*S)):int((l['t1']+.12)*S)]=1
    k=uniform_filter1d(k,int(.22*S));vo=np.stack([V,V],1)*1.05;vr=np.stack([fftconvolve(V,ir[:,c])[:N] for c in(0,1)],1)*.012
    mix=vo+vr+mu*(10**(-(3.5+8.7*k)/20))[:,None]+fx*(10**(-(1.0+6.5*k)/20))[:,None];sf.write(FF+'/mix_raw.wav',mix*.7,S,subtype='FLOAT')
    f='loudnorm=I=-14.5:TP=-1.5:LRA=11';r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',FF+'/mix_raw.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    g=-14.5-float(q['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i',FF+'/mix_raw.wav','-af',f'volume={g}dB,alimiter=limit=0.82:level=false:attack=4:release=80','-ar','48000',FF+'/final.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',FF+'/final.wav','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;print(r[-420:])
    sf.write(FF+'/mu.wav',mu,S);sf.write(FF+'/fx.wav',fx,S)
    rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    for l in J['lines']: a,b=int(l['t0']*S),int(l['t1']*S);print(l['i'],'voice %.1f music %.1f fx %.1f'%(rm(vo[a:b]),rm(mu[a:b]*10**(-13/20)),rm(fx[a:b]*10**(-6/20))))

