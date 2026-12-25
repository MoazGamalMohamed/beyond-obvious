"""mix4.py (film 2): every effect is made here from sines and noise (nothing sampled, except the real signal of 14 September 2015: LIGO data from gwosc.org, CC BY 4.0), music by Kevin MacLeod (CC BY 4.0) + Mixkit, soft on the ear, voice always on top"""
import json,sys,numpy as np,soundfile as sf,subprocess,librosa
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
sys.path.insert(0,'/tmp/w/src/fisabil/anime/ep1');from soft import soft_voice,soft_fx
S=48000;J=json.load(open('/tmp/w/r4/timeline.json'));E=J['E'];N=int(E*S);T={s['shot']:s for s in J['shots']};R=np.random.default_rng(5);fx=np.zeros((N+S*6,2),np.float32);wet=np.zeros_like(fx)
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
# two black holes: only a deep hum that rises with their turning; the meeting itself is a soft deep swell, not a bang
Z=T['pair'];pad(Z['a'],Z['e']-Z['a'],[41.2,61.7,82.4],.16,1.2,1.);d=Z['h']-Z['a'];q=ar(d);le=np.maximum(0,d-q);ph=-5.2*(le+.03)**.62;x=np.sin(2*ph*1.0);put(Z['a'],np.sin(2*np.pi*np.cumsum(46+60*np.exp(-le/1.1))/S)*(.55+.45*x)*np.minimum(1,q/2)*(.35+.65*(q/d)**2)*np.minimum(1,le/.03),.22,.5*np.cos(ph),.4)
whoosh(Z['h']-1.4,1.45,160,620,.34,(-.4,0),.96);boom(Z['h']+.02,.62,38,1.2);whoosh(Z['h']+.05,2.6,420,110,.36,(0,0),.15,.5);chord(Z['h']+.5,[196,293.7,392],.05,1.6,.16)
Z=T['leave'];whoosh(Z['a']-.1,Z['e']-Z['a']+.2,140,520,.30,(-.7,.3),.7,.5);n=12
for i in range(n): bell(Z['a']+.4+(Z['e']-Z['a']-.6)*i/n,PENTA[(i*4)%9],.028,.8,inv(-.7,.4,i/n),.9)
Z=T['title2'];boom(Z['a']+.12,.6,41,1.3);whoosh(Z['a'],1.0,200,900,.26,(0,0),.75);sea_(Z['a'],Z['e'],.18,480);pad(Z['a']+.1,Z['e']-Z['a']+.3,[82.4,123.5,164.8],.14,.05,1.2);chord(Z['a']+.5,[329.6,493.9,659.3,987.8],.05,1.1,.14)
Z=T['lake'];sea_(Z['a'],Z['e'],.13,620,3.0);pad(Z['b'],Z['e']-Z['b'],[65.4,98],.12,.8,.8)
for i in(0,1): t=Z['b']+.05+i*.10;q=ar(.6);put(t,lp(nz(.6),500)*env(q,.01,.14),.6,[-.2,.2][i],.4);plink(t+.06,.26,300+90*i,[-.2,.2][i])
for i in range(int((Z['e']-Z['b'])/.62)): whoosh(Z['b']+.5+i*.62,.8,300,600,.09,(0,.6),.5)
# Einstein's desk
Z=T['desk'];
for i in range(int(Z['e']-Z['a'])): tick(Z['a']+.5+i,[760,620][i%2],.05,.5)
scratch(Z['a']+.35,1.5,.055,rate=7,pan=-.2);whoosh(Z['p2']-.25,.45,1200,500,.18,(.6,0));scratch(Z['p2']+.5,2.4,.05,rate=6.5);scratch(Z['p3'],.28,.13,1100,3600,3.5);scratch(Z['p3']+.33,.24,.13,1100,3600,4);bell(Z['p3']+.62,784,.06,.6)
# the city breathes in and out
Z=T['city'];wind(Z['a'],Z['e'],.13,(160,420));whoosh(Z['s1']-.5,.9,180,500,.24,(-.8,0),.8);tone(Z['s1'],.62,130,235,.11,.8,.04,.12);tone(Z['s2'],.62,250,110,.11,.8,.04,.15);boing(Z['s2']+.55,.12,120);whoosh(Z['s2']+.5,1.0,500,180,.18,(0,.8),.3)
Z=T['tape'];d=Z['e']-Z['g'];pop(Z['g'],340,.22)
for i in range(34): tick(Z['g']+d*(i/34)**.7,700+14*i,.07,inv(0,.3,i/34))
whoosh(Z['g'],d,300,1500,.24,(0,0),.9)
Z=T['hair'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.15,.4,.5);d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),190)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.4),.30,0,.3);plink(Z['a']+d*.55,.17,1500)
Z=T['snowwall'];wind(Z['a'],Z['e'],.26,(170,560));boom(Z['u']+.25,.34,44,.8)
# the long way: old sea, dinosaurs, Einstein's window
Z=T['oldsea'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),240)*(.7+.3*np.sin(q*1.7))*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.3),.42,0,.4)
for i in range(int(d*4)): u=R.random();pop(Z['a']+u*d,R.uniform(300,900),.035,R.uniform(-.8,.8))
Z=T['dino'];wind(Z['a'],Z['e'],.12);i=0
while Z['a']+.25+i*.62<Z['v']+.2: step(Z['a']+.25+i*.62,.34);i+=1
whoosh(Z['v']-.1,Z['e']-Z['v']+.3,220,600,.34,(-.6,.6),.55)
Z=T['windowUp'];scratch(Z['a']+.2,1.6,.05,rate=6.5);wind(Z['a']+1,Z['e'],.08);whoosh(Z['w']-.4,2.2,200,900,.18,(-.7,.3),.55);[bell(Z['w']+.2+i*.45,PENTA[(i*3+2)%9],.03,1.0,.4-.1*i,.9) for i in range(8) if Z['w']+.2+i*.45<Z['e']-.2]
# the exercise and the race
Z=T['board'];d=Z['w1']-Z['w0'];scratch(Z['w0'],d*.68,.10,1300,3800,6,-.1);scratch(Z['w0']+d*.72,d*.28,.08,1300,3800,2.2,-.3);[tick(Z['w0']+d*u,900,.07,-.1) for u in(.04,.2,.33,.5,.62)];pop(Z['w1']+.02,480,.2,.2)
Z=T['split'];whoosh(Z['i']-.7,.75,500,1800,.20,(-.9,0),.95);bell(Z['i'],1046.5,.09,.9);bell(Z['i']+.02,784,.08,.9,-.4);bell(Z['i']+.12,1318.5,.07,.9,.4);pop(Z['i']+.05,420,.24,-.4);pop(Z['i']+.16,540,.24,.4)
Z=T['run'];whoosh(Z['g'],.8,400,1500,.30,(-.2,.4),.4);d=Z['b']-Z['g'];[tick(Z['g']+i*.095,[620,740][i%2],.06,[-.35,.35][i%2]) for i in range(int(d/.095))];bell(Z['h'],1174.7,.10,.6,-.5);bell(Z['h'],1568,.09,.6,.5);whoosh(Z['h'],Z['b']-Z['h']+.1,600,1600,.26,(.4,0),.9);pop(Z['b'],420,.26)
Z=T['dark'];pop(Z['m'],260,.36);whoosh(Z['m']-.02,.7,1600,500,.18,(0,0),.1);[bell(Z['m']+.05+R.random()*.8,R.uniform(1200,2400),.022,.15,R.uniform(-.6,.6),.6) for _ in range(22)];tone(Z['m']+.1,1.1,300,70,.10,.7,.03,.3)
Z=T['warp'];whoosh(Z['w']-.45,1.5,180,700,.34,(-.9,.7),.4,.4);tone(Z['w'],Z['k']-Z['w'],110,150,.07,1,.3,.3);d=Z['k']-Z['a'];[tick(Z['a']+i*.095,[620,740][i%2],.05,[-.35,.35][i%2]) for i in range(int(d/.095))];pop(Z['k'],560,.3,.4);bell(Z['k']+.03,1318.5,.08,.5,.4);boing(Z['k']+.12,.12,230,.3)
Z=T['light'];bell(Z['o'],523.3,.12,1.2);chord(Z['o'],[261.6,392,523.3,784,1046.5],.07,1.3,.05);d=Z['e']-Z['o'];pad(Z['o'],d,[130.8,196,261.6],.12,.05,.5);whoosh(Z['o']-.05,.8,400,1600,.20,(0,0),.2)
# the ears
Z=T['ears'];wind(Z['a'],Z['e'],.2);pad(Z['a'],Z['e']-Z['a'],[65.4,98,130.8],.10,.8,.6);boom(Z['a']+.1,.3,46,.6)
Z=T['wait'];d=Z['u']-.5-Z['a']-.1;[tick(Z['a']+.1+d*i/40,[880,740][i%2],.045,[-.3,.3][i%2]) for i in range(40)];wind(Z['a'],Z['u'],.2,(160,460));tone(Z['u'],1.6,98,196,.10,1,.5,.4);whoosh(Z['u'],1.6,250,1200,.24,(-.4,.4),.6);chord(Z['u']+.1,[392,493.9,587.3],.06,.7,.12)
Z=T['night'];wind(Z['a'],Z['w']+.3,.12,(150,380));q=ar(Z['w']-Z['a']);put(Z['a'],np.sin(2*np.pi*3100*q)*(np.sin(2*np.pi*15*q)>.2)*(np.sin(2*np.pi*.8*q)>.1)*np.minimum(1,q)*np.minimum(1,(q[-1]-q+.01)/.6),.006,.5,.3)
whoosh(Z['w']-.35,.55,130,420,.4,(-.6,.2),.7,.4);boom(Z['w']+.03,.42,40,.9);whoosh(Z['w']+.1,1.2,380,130,.24,(.2,.6),.2,.5)
# THE REAL SIGNAL. Twice as it was: Hanford's published trace, at its own speed and pitch. Then the same trace 7.5 times slower and its pitch lifted.
Z=T['chirp'];from scipy.signal import hilbert,resample_poly
D=np.loadtxt('/tmp/w/gw/fig1-observed-H.txt',comments='#');D=D[[not np.isnan(v).any() for v in D]];fs0=1/np.diff(D[:,0]).mean();sel=(D[:,0]>=.25)&(D[:,0]<=.46);h=D[sel,1];tt=D[sel,0]
u=np.arange(tt[0],tt[-1],1/S);x=np.interp(u,tt,h);x/=np.abs(x).max();n=int(.012*S);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
for p in Z['p'][:2]: put(p-(.27-.25),x,.95,0,.12)
zc=hilbert(x);am=uniform_filter1d(np.abs(zc),int(.004*S));phs=np.unwrap(np.angle(zc));phs=uniform_filter1d(phs,int(.003*S));k=Z['d'][2]/.18;m=int(len(x)*k);v=np.arange(m)/k;A2=np.interp(v,np.arange(len(x)),am);P2=np.interp(v,np.arange(len(x)),phs)*k*2.6;y=(np.sin(P2)+.25*np.sin(2*P2))*A2;n=int(.05*S);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);put(Z['p'][2]-(.27-.25)*k,lp(y,2400),.42,0,.35)
print('signal: played %.2f s, then %.2f s, pitch x2.6'%(len(x)/S,m/S))
Z=T['room'];[pop(Z['a']+.15+i*.21,[660,784,587][i%3],.05,[-.5,.5][i%2]) for i in range(int((Z['m']-Z['a']-.1)/.21))];d=Z['r']-Z['m'];[tick(Z['m']+d*(i/36),[880,740][i%2],.05,[-.3,.3][i%2]) for i in range(36)];[whoosh(Z['m']+.1+i*.35,.5,900,2200,.09,[(-.8,.5),(.8,-.5)][i%2],.5) for i in range(int(d/.35))];chord(Z['r'],[523.3,659.3,784,1046.5],.09,1.0,.06);pop(Z['r'],420,.3)
# the wall: a whisper touches it, a hair crack runs, silence, then all of it gives way
Z=T['fall'];wind(Z['a'],Z['e'],.18);tone(Z['a']+.2,Z['f']-Z['a']-.2,180,420,.05,1.6,.5,.05,0,.6);bell(Z['f'],659.3,.12,1.2,0,.9);d=Z['c']-Z['f'];[tick(Z['f']+.15+d*R.random(),R.uniform(300,700),.10,R.uniform(-.5,.5)) for _ in range(12)];rubble(Z['c'],Z['x']-Z['c']+.2,.24,40);d=Z['x']-Z['c'];whoosh(Z['c'],d,120,700,.45,(0,0),.97);boom(Z['x'],.72,36,1.2);rubble(Z['x']+.05,3.6,.27,150);whoosh(Z['x'],2.8,800,120,.36,(-.4,.4),.45,.5);boom(Z['x']+1.4,.6,33,1.3);chord(Z['x']+.5,[261.6,392,523.3,659.3,784,1046.5],.06,1.4,.11)
Z=T['merge'];pad(Z['a'],Z['e']-Z['a'],[49,73.4,98],.15,.4,.5);[pop(Z['a']+.15+.12*i,330+70*i,.18,.3-.3*i) for i in range(3)]
for i,t in enumerate(Z['s']): whoosh(t-.4,.45,300,900,.24,(.4-.4*i,0),.93);boom(t,.4,46-3*i,.6);whoosh(t,1.3,600,180,.22,(0,0),.2,.5)
Z=T['brighter'];boom(Z['b'],.6,38,1.2);whoosh(Z['b']-.02,2.6,1200,160,.36,(-.3,.3),.12,.5);[bell(Z['b']+.2+R.random()*2.5,R.choice(PENTA),.03,.8,R.uniform(-.8,.8),.9) for _ in range(20)]
# a silent film: only the projector; then the sound opens
Z=T['silent'];n=int((Z['b']-.45-Z['a'])*14);[put(Z['a']+.05+i/14,bp(nz(.03),500,1700)*env(ar(.03),.001,.007),.10*(1-.3*(i%2)),.2,.05) for i in range(n)]
chord(Z['b'],[130.8,196,261.6,392,523.3,659.3,784,1046.5],.08,1.8,.03);boom(Z['b'],.4,52,.8);pad(Z['b'],Z['e']-Z['b']+.3,[130.8,196,261.6,329.6],.14,.05,.8);[bell(Z['b']+.5+i*.21,PENTA[(i*5)%9],.035,.9,np.sin(i*2.1)*.8,.9) for i in range(int((Z['e']-Z['b']-.5)/.21))]
Z=T['gold'];d=Z['h']-Z['a'];tone(Z['a'],d,70,420,.09,2.2,.3,.03,0,.5);boom(Z['h'],.5,50,.7);whoosh(Z['h'],2.4,1500,300,.3,(-.4,.4),.12,.5);[bell(Z['h']+.15+R.random()**1.3*3.0,R.uniform(1500,3000),.022,.25,R.uniform(-.8,.8),.8) for _ in range(46)];whoosh(Z['g'],Z['r']-Z['g'],400,1500,.07,(-.5,0),.9);bell(Z['r'],1046.5,.12,1.4,0,.9);bell(Z['r']+.1,1568,.08,1.4,.2,.9)
Z=T['events'];L0=Z['e']-Z['a']
for i in range(46): t=Z['a']+.15+(L0-.4)*(i/46)**.72;tone(t,.14,PENTA[(i*4)%9]*.5,PENTA[(i*4)%9],.045,1.5,.01,.03,R.uniform(-.8,.8),.7)
Z=T['finale'];wind(Z['a'],Z['e'],.13);[tone(Z['a']+.6+i*.95,.5,220,440,.03,2,.1,.05,-.4,.8) for i in range(int((Z['q']-Z['a']-.6)/.95))];chord(Z['a']+.4,[261.6,329.6,392,523.3,659.3],.05,1.1,.08);bell(Z['q']+.3,659.3,.06,.6,-.3);bell(Z['q']+.5,1046.5,.07,.9,-.3)
Z=T['next'];wind(Z['a'],E-.5,.2,(170,480));i=0
while Z['d']+i*.30+.45<E-.5: plink(Z['d']+i*.30+.45,.24*(1-.05*i),680+40*(i%4),.1*(-1)**i);i+=1
ir=np.stack([lp(R.standard_normal(int(2.2*S)),4200)*np.exp(-ar(2.2)/.45) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(fx)] for c in(0,1)],1).astype(np.float32);fx=soft_fx((fx+rv*.9)[:N])
# ---- music
def seg(name,t0,t1,at,g,fi=.25,fo=.35):
    x,_=librosa.load(f'/tmp/w/{name}.mp3',sr=S,mono=False,offset=at,duration=t1-t0+fo);x=np.atleast_2d(x);x=(x if x.shape[0]==2 else np.repeat(x,2,0)).T.copy();x*=.1*10**(g/20)/np.sqrt((x**2).mean());n=len(x);a=int(fi*S);b=int(fo*S);x[:a]*=np.linspace(0,1,a)[:,None]**.5;x[-b:]*=np.linspace(1,0,b)[:,None];i=int(t0*S);m=min(n,N-i);mu[i:i+m]+=x[:m]
mu=np.zeros((N,2),np.float32);A=lambda n:T[n]['a']
seg('mus/Impact_Andante',.2,T['pair']['h']-.1,50-T['pair']['h'],0,1.2,.25);seg('mus/Air_Prelude',T['pair']['h']+.6,A('title2')+.2,96,-1,1.2,.5)
seg('mus/Floating_Cities',A('title2'),A('desk')+.3,2,0,.4,.8);seg('mus/Frost_Waltz',A('desk'),A('city')+.3,24,-.5,.5,.8);seg('mus/Floating_Cities',A('city'),A('snowwall')+.4,66,-.3,.5,1.0)
seg('mus/Echoes_of_Time_v2',A('snowwall'),A('windowUp')+.4,4,-.5,.8,1.2);seg('mus/Dreams_Become_Real',A('windowUp'),A('board')+.3,48,-.5,.8,1.0)
seg('Investigations',A('board'),T['run']['g']+.1,0,-.5,.3,.3);seg('mus/Take_the_Lead',T['run']['g']-.1,T['dark']['m']+.05,54,-.5,.1,.35);seg('Investigations',T['dark']['m']+.9,T['warp']['w'],54,-1,.6,.3);seg('mus/Take_the_Lead',T['warp']['w']-.1,A('ears')+.4,78,-.5,.2,1.2)
seg('mus/Majestic_Hills',A('ears'),A('night')+.4,2,0,.4,1.2);seg('mus/Long_Note_Two',A('night')-.2,T['night']['w']-.35,28,-1,.8,.3)
seg('mus/Prelude_and_Action',A('room')-.1,A('fall')-.1,16,0,.3,.5);hs=56-(T['fall']['x']-A('fall')-.9)
seg('mus/Heroic_Age',A('fall')+.9,A('silent')+.1,hs,1.2,1.2,.9);seg('mus/Dreams_Become_Real',T['silent']['b'],A('events')+.4,160,.5,.05,1.0);seg('mus/Take_the_Lead',A('events'),A('finale')+.5,126,-.5,.4,1.0)
seg('mus/Ascending_the_Vale',A('finale')-.1,A('next')+.3,60,.3,.6,1.0);seg('mus/Echoes_of_Time',A('next')-.1,E,24,-.5,.6,.6)
b=int(1.0*S);mu[-b:]*=np.linspace(1,0,b)[:,None]**.7;mu=np.stack([hp(mu[:,c],60) for c in(0,1)],1).astype(np.float32)
# ---- voice, ducking, master
V,_=sf.read('/tmp/w/f3/voice.wav',dtype='float32');V=np.pad(V,(0,max(0,N-len(V))))[:N];V=soft_voice(V,J['lines'],mute='none')
k=np.zeros(N,np.float32)
for l in J['lines']: k[max(0,int((l['t0']-.1)*S)):int((l['t1']+.12)*S)]=1
k=uniform_filter1d(k,int(.22*S));vo=np.stack([V,V],1)*1.05;vr=np.stack([fftconvolve(V,ir[:,c])[:N] for c in(0,1)],1)*.012
mix=vo+vr+mu*(10**(-(3.5+8.7*k)/20))[:,None]+fx*(10**(-(1.0+6.5*k)/20))[:,None];sf.write('/tmp/w/f3/mix_raw.wav',mix*.7,S,subtype='FLOAT')
f='loudnorm=I=-14.5:TP=-1.5:LRA=11';r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','/tmp/w/f3/mix_raw.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):r.rindex('}')+1])
g=-14.5-float(q['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/f3/mix_raw.wav','-af',f'volume={g}dB,alimiter=limit=0.82:level=false:attack=4:release=80','-ar','48000','/tmp/w/f3/final.wav'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','/tmp/w/f3/final.wav','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;print(r[-420:])
sf.write('/tmp/w/f3/mu.wav',mu,S);sf.write('/tmp/w/f3/fx.wav',fx,S)
rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for l in J['lines']: a,b=int(l['t0']*S),int(l['t1']*S);print(l['i'],'voice %.1f music %.1f fx %.1f'%(rm(vo[a:b]),rm(mu[a:b]*10**(-13/20)),rm(fx[a:b]*10**(-6/20))))
