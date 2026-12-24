"""mix.py: every effect is made here from sines and noise (nothing sampled), music by Kevin MacLeod (CC BY 4.0) + Mixkit, soft on the ear, voice always on top"""
import json,sys,numpy as np,soundfile as sf,subprocess,librosa
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
sys.path.insert(0,'/tmp/w/src/fisabil/anime/ep1');from soft import soft_voice,soft_fx
S=48000;J=json.load(open('/tmp/w/r/timeline.json'));E=J['E'];N=int(E*S);T={s['shot']:s for s in J['shots']};R=np.random.default_rng(5);fx=np.zeros((N+S*6,2),np.float32);wet=np.zeros_like(fx)
ar=lambda d:np.arange(int(d*S))/S
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=S,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=S,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=S,output='sos'),x)
nz=lambda d:R.standard_normal(int(d*S))
def env(t,a,d): return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def put(t,x,g=1,pan=0.,rv=.15):
    a=int(t*S)
    if a<0: x=x[-a:];a=0
    x=x[:max(0,len(fx)-a)].astype(np.float32);p=np.broadcast_to(np.asarray(pan,np.float32)[:len(x)] if np.ndim(pan) else pan,x.shape);q=np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*g*1.414;fx[a:a+len(x)]+=q;wet[a:a+len(x)]+=q*rv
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
# 1 balloon
B=T['balloon'];q=ar(B['e']+.2);put(0,lp(nz(B['e']+.2),130)*np.minimum(1,(B['e']+.2-q)/.5),.5,0,.1);boom(.0,.3,60,.3);whoosh(0,1.5,300,900,.22,(-.7,.5),.25)
for f in('f1','f2'): shutter(B[f],.55,-.35)
whoosh(B['s2'],B['f2']-B['s2']+.1,250,1500,.5,(0,.7),.85);
for _ in range(38): u=R.random();pop(inv(B['s2'],B['f2'],u),R.uniform(500,1500),.05,R.uniform(-.7,.7))
# 2 chase
C=T['chase'];d=C['k']-C['a'];q=ar(d);a=q*2*np.pi*1.75;put(C['a'],(np.sin(2*np.pi*np.cumsum(330+90*np.sin(a))/S)*.35+lp(nz(d),900)*.35)*(.55+.45*np.sin(a+.8))*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.15),.17,np.sin(a)*.8,.25)
for dt in(.35,.95,1.5,2.1):
    if C['a']+dt<C['p']+.2: shutter(C['a']+dt,.32,-.4)
whoosh(C['p'],.45,1400,500,.2);whoosh(C['k']-.3,.4,400,1500,.28,(.3,.1),.8);boing(C['k']+.05,.22,210,.2);whoosh(C['z'],.4,700,2600,.34,(.2,.95),.45)
# 3 card, lap, galaxy
K=T['card'];boom(K['a']+.02,.26,75,.16);whoosh(K['a']-.12,.3,600,1800,.22,(-.4,.4),.5);pop(K['a']+.1,380,.3,-.3);pop(K['a']+.38,520,.26,-.3)
L=T['lap'];u=np.linspace(0,1,4000);p=io(u)
for i in range(15): v=u[np.argmax(p>=i/15)] if i else 0;tick(inv(L['l0'],L['l1'],v),520*2**(i/12),.16,np.sin(i/15*2*np.pi)*.6)
bell(L['l1'],1046.5,.13,.5)
G=T['galaxy'];n=25
for i in range(n): tick(inv(G['a']+.3,G['b']-.1,i/n),1500+R.uniform(-120,120),.05,inv(-.6,.6,i/n))
whoosh(G['b']-.05,1.7,160,900,.42,(-.5,.5),.35,.5);pad(G['b'],G['e']-G['b']+.5,[130.8,196,261.6,392],.13,.5,.5);boom(G['b']+.02,.3,48,.5)
for i in range(16): bell(G['b']+.4+R.random()*2.2,R.choice([1046.5,1318.5,1568,2093]),.018,.4,R.uniform(-.8,.8),.8)
# 4 strobe, squeeze
D=T['strobe'];d=D['l1']-D['l0'];q=ar(d+.15);put(D['l0'],(np.sin(2*np.pi*98*q)*.6+np.sin(2*np.pi*196*q)*.3+lp(nz(d+.15),700)*.25)*np.minimum(1,q/.05)*np.minimum(1,(d+.15-q)/.15),.2,-.2,.2);whoosh(D['l1'],.45,900,500,.16);shutter(D['q0'],.62,-.3);whoosh(D['q0']+.12,.4,700,1500,.2);bell(D['q0']+.45,1318.5,.09,.4)
Q=T['squeeze'];d=Q['q1']-Q['q0'];q=ar(d);x=sweep(d,150,420,1.6,.6);put(Q['q0'],x*(.7+.3*np.sin(2*np.pi*23*q*(1+q)))*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.03)*(q/d),.14,0,.2);boing(Q['q1'],.42,120);whoosh(Q['w']-.05,.7,300,1000,.26)
for i in range(18): pop(Q['w']-.05+i/14,440*2**(i/18),.13,inv(-.5,.5,i/18))
# 5 wall
W=T['wallfall'];st=(W['h']-.1-W['a'])*2.6
for i in range(int(st*2)): t=W['a']+i/5.2;q=ar(.08);put(t,(np.sin(2*np.pi*170*q)+bp(nz(.08),300,1200)*.5)*env(q,.002,.018),.14,-.1,.25)
for i in range(int((W['h']-.6-W['a'])/.125)): tick(W['a']+.15+i*.125,[1250,950][i%2],.09,[-.3,.3][i%2])
x=sweep(.62,520,150,.8);q=ar(.62);put(W['h']-.6,x*(q/.62)**2,.13,0,.4);whoosh(W['h']-.45,.47,1300,180,.45,(0,0),.95);boom(W['h'],1.05,43,.75);rubble(W['h']+.03,1.3,.34,55);pad(W['h']+.1,W['e']-W['h']+.2,[55,82.4],.24,.2,.4)
U=T['culprit'];q=ar(.1);put(U['sp'],(np.sin(2*np.pi*240*q)+bp(nz(.1),500,2600))*env(q,.001,.016),.3,-.3,.4);whoosh(U['a'],U['sp']-U['a'],350,900,.13)
for i in range(26): bell(U['m']+R.random()**1.4*1.0,R.uniform(1200,2600),.03,.12,R.uniform(-.6,.6),.5)
whoosh(U['m']-.06,.5,700,2200,.24,(0,0),.25)
# 6 sea: laser hum, tear, brakes, crash
X=T['sea'];d=X['b']-X['a'];q=ar(d);put(X['a'],(np.sin(2*np.pi*73.4*q)+.5*np.sin(2*np.pi*146.8*q)+.25*np.sin(2*np.pi*220*q))*(.6+.4*np.sin(2*np.pi*q*.55-1))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.3),.16,.1,.25);pop(X['tear'],300,.4,-.1);whoosh(X['tear'],1.3,350,1300,.4,(.1,-.8),.2)
d=X['hit']-X['b'];q=ar(d);put(X['b'],sweep(d,260,880,1.3,.3)*np.minimum(1,q/.15)*(.35+.65*q/d)*(1+.12*np.sin(2*np.pi*8*q)),.085,np.linspace(-.8,0,len(q)),.25);whoosh(X['b'],d,400,1700,.42,(-.9,0),.97)
boom(X['hit'],.85,56,.5);whoosh(X['hit'],1.4,2200,350,.32,(0,0),.05,.5)
for i,f in enumerate([523.3,659.3,784,1046.5,1318.5,1568]): bell(X['hit']+.05+i*.07,f,.075,.7,inv(-.7,.7,i/5),.7)
# 7 stack: nineteen overtones of one low C, one after the other, exactly like the waves on screen
Y=T['stack'];t0,t1=Y['a'],Y['m']-.25;end=Y['o']-.1
for i in range(19):
    n=i+2;t=inv(t0,t1,i/19);d=end-t;q=ar(d);f=65.41*n;put(t,np.sin(2*np.pi*f*q)*np.minimum(1,q/.03)*(.35+.65*np.exp(-q/.35))*np.clip((d-q)/(end-Y['m']+.1),0,1)**1.5,.07/(1+i*.07),inv(-.6,.6,i/18),.35)
boom(Y['o'],.55,65.4,.45)
for n in(4,8,12,16,20): bell(Y['o'],65.41*n,.11/(1+n*.03),.9,0,.8)
whoosh(Y['z'],Y['e']-Y['z'],600,2600,.36,(-.1,.6),.85);pop(Y['e']-.06,700,.3,.5)
# 8 the wall breaks
Z=T['breakwall'];d=Z['f']-Z['a'];q=ar(d);put(Z['a'],(sweep(d,130,520,1.5,.4)*(q/d)**1.3)*(1+.25*np.sin(2*np.pi*18*q)),.16,0,.3);shutter(Z['f'],.55);boom(Z['f']+.01,1.15,38,.95);rubble(Z['f']+.05,2.6,.42,120);whoosh(Z['f'],.6,250,1600,.5,(0,0),.7);whoosh(Z['x'],2.3,900,130,.55,(-.4,.4),.12,.5);boom(Z['x']+.02,.7,34,1.1)
for i,f in enumerate([261.6,392,523.3,659.3,784,1046.5]): bell(Z['x']+.1+i*.09,f,.07,1.2,inv(-.6,.6,i/5),.8)
# 9 atom: a soft picture tick every 19 attoseconds, the cloud breathes
A=T['atom'];i=0
while A['a']+.25+i*np.pi/4/1.55<A['k']-.3: t=A['a']+.25+i*np.pi/4/1.55;tick(t+.12,900,.13,np.cos(-.7+(t-A['a'])*1.55)*.7);bell(t+.12,[523.3,587.3,659.3,784,880,1046.5,1174.7,1318.5][i%8],.04,.35,np.cos(-.7+(t-A['a'])*1.55)*.7,.6);i+=1
pop(A['k'],300,.4);whoosh(A['k']-.05,1.5,500,2600,.3,(-.5,.5),.2,.6);d=A['e']-A['k'];q=ar(d);put(A['k'],lp(nz(d),700)*(.5-.5*np.cos(2*np.pi*q/1.5))*np.minimum(1,(d-q)/.3),.12,np.sin(2*np.pi*q/1.5)*.5,.4)
for i in range(14): bell(A['k']+.1+R.random()*d*.8,R.choice([784,1046.5,1318.5,1568,2093]),.022,.5,R.uniform(-.8,.8),.8)
# 10 slices, picture, title
I=T['slices']
for i in range(8): tick(I['n']+(i+.5)*.11,620*2**(i*2/12),.2,inv(0,.6,i/7))
shutter(I['f'],.6,-.3);boom(I['f'],.3,80,.2);bell(I['f']+.12,784,.12,.6,.3);bell(I['f']+.2,1174.7,.1,.6,.3)
P=T['selfie'];pop(P['a']+.05,360,.3,-.3);pop(P['a']+.16,480,.26,.3);shutter(P['p'],.6,.2);q=ar(.45);put(P['p']+.08,bp(nz(.45),300,1100)*(.6+.4*np.sign(np.sin(2*np.pi*38*q)))*np.minimum(1,(.45-q)/.1),.1,0,.1)
O=T['logo']
for i in range(10): q=ar(.2);put(O['h']+.24+i*.035,np.sin(2*np.pi*(130+i*9)*q)*env(q,.002,.05),.2,inv(.6,-.6,i/9),.3)
for i,f in enumerate([261.6,329.6,392,523.3,659.3]): bell(O['h']+.3+i*.05,f,.08,1.0,inv(.5,-.5,i/4),.7)
bell(O['q']+.95,659.3,.08,.6,-.3);bell(O['q']+1.13,1046.5,.1,.9,-.3)
ir=np.stack([lp(R.standard_normal(int(1.7*S)),4200)*np.exp(-ar(1.7)/.34) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(fx)] for c in(0,1)],1).astype(np.float32);fx=soft_fx((fx+rv*.9)[:N])
# ---- music
def seg(name,t0,t1,at,g,fi=.25,fo=.35):
    x,_=librosa.load(f'/tmp/w/{name}.mp3',sr=S,mono=False,offset=at,duration=t1-t0+fo);x=np.atleast_2d(x);x=(x if x.shape[0]==2 else np.repeat(x,2,0)).T.copy();x*=.1*10**(g/20)/np.sqrt((x**2).mean());n=len(x);a=int(fi*S);b=int(fo*S);x[:a]*=np.linspace(0,1,a)[:,None]**.5;x[-b:]*=np.linspace(1,0,b)[:,None];i=int(t0*S);m=min(n,N-i);mu[i:i+m]+=x[:m]
mu=np.zeros((N,2),np.float32);gt=T['galaxy']['b']
seg('Voxel_Revolution',0,gt,15.6,0,.05,.5);seg('Mixkit_Vastness',gt-.1,T['strobe']['a']+.2,8,-1,.3,.5);seg('Voxel_Revolution',T['strobe']['a'],T['wallfall']['h']-.05,0,0,.1,.12);seg('Voxel_Revolution',U['sp'],Y['a']+.3,46.8,0,.1,.5);seg('Inspired',Z['x']+.15,E,0,1,.5,.05)
b=int(1.0*S);mu[-b:]*=np.linspace(1,0,b)[:,None]**.7;mu=np.stack([hp(mu[:,c],60) for c in(0,1)],1).astype(np.float32)
# ---- voice, ducking, master
V,_=sf.read('/tmp/w/vo/voice.wav',dtype='float32');V=np.pad(V,(0,max(0,N-len(V))))[:N];V=soft_voice(V,J['lines'],mute='none')
k=np.zeros(N,np.float32)
for l in J['lines']: k[max(0,int((l['t0']-.1)*S)):int((l['t1']+.12)*S)]=1
k=uniform_filter1d(k,int(.22*S));vo=np.stack([V,V],1)*1.05;vr=np.stack([fftconvolve(V,ir[:,c])[:N] for c in(0,1)],1)*.012
mix=vo+vr+mu*(10**(-(3.5+8.7*k)/20))[:,None]+fx*(10**(-(1.0+5.0*k)/20))[:,None];sf.write('/tmp/w/vo/mix_raw.wav',mix*.7,S,subtype='FLOAT')
f='loudnorm=I=-14.5:TP=-1.5:LRA=11';r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','/tmp/w/vo/mix_raw.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):r.rindex('}')+1])
g=-14.5-float(q['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/vo/mix_raw.wav','-af',f'volume={g}dB,alimiter=limit=0.82:level=false:attack=4:release=80','-ar','48000','/tmp/w/vo/final.wav'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','/tmp/w/vo/final.wav','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;print(r[-420:])
sf.write('/tmp/w/vo/mu.wav',mu,S);sf.write('/tmp/w/vo/fx.wav',fx,S)
rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for l in J['lines']: a,b=int(l['t0']*S),int(l['t1']*S);print(l['i'],'voice %.1f music %.1f fx %.1f'%(rm(vo[a:b]),rm(mu[a:b]*10**(-13/20)),rm(fx[a:b]*10**(-6/20))))
