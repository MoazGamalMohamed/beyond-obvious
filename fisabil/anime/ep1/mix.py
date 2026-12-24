# mix.py: shared sound tools for the cases (effects, music cues that land on a move, ducking, loudness). Use:  from mix import *  ...  finish()   |  python epN/sound.py TL.json VOICEDIR
# Music: Kevin MacLeod (incompetech.com), CC BY 4.0.
import json,math,subprocess,re,sys,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sfx import *
import librosa
from soft import soft_voice,soft_fx
T=json.load(open(sys.argv[1]));VOD=sys.argv[2];L={l['i']:l for l in T['lines']};END=T['end'];N=int(END*S)
A=lambda i:L[i]['t0'] if i else .08;B=lambda i:L[i]['t1'];w=lambda i,k:L[i]['words'][k][0]
fx=np.zeros((N+S*6,2),np.float32)
def put(x,t,g=1,pan=0):
    i=max(0,int(t*S));x=np.asarray(x,np.float32);n=min(len(x),len(fx)-i)
    if n<=0: return
    a=(pan+1)*math.pi/4;fx[i:i+n,0]+=x[:n]*g*math.cos(a)*1.3;fx[i:i+n,1]+=x[:n]*g*math.sin(a)*1.3
wh=lambda t,g=.34,p=0,up=1: put(sweep(.3,[600,4200] if up else [3800,600],.8),t-.12,g,p)
def chime(t,f=(523.3,659.3,784,1046.5),g=.14,st=.06,d=1.4):
    for i,q in enumerate(f): put(bell(q,d,2.8),t+i*st,g,(-1)**i*.4)
def crossed(t): put(impact(),t,.62);put(clack(.5),t+.02,.6);put(sweep(.18,[4000,900],.8),t-.05,.4)
def suspect(t): wh(t,.4,.5);put(impact(),t+.12,.6);put(pad([110,130.8,164.8],.9,.02,.7),t+.12,.32);put(clack(.7),t+.5,.4)
def heart(t,n,g=.55,st=.55):
    for k in range(n): put(thump(92,46,.3,14),t+k*st,g);put(thump(80,42,.3,15),t+k*st+.16,g*.6)
def splat(t,g=.5,p=0): put(thump(260,70,.16,22),t,g,p);put(sweep(.12,[2600,500],.9,[1,.4,0]),t,g*.8,p)
def gulp(t,g=.5): put(chirp(420,130,.13,9),t,g);put(chirp(160,310,.10,12),t+.13,g*.8)
def coo(t,g=.3): 
    for a,d in ((0,.16),(.2,.34),(.6,.2)):
        q=tt(d);put(np.sin(2*np.pi*(430*q+3.2*np.sin(2*np.pi*24*q)/6))*np.sin(np.pi*q/d)**.7,t+a,g)
def tick(t,n,d,g=.3):
    for k in range(n): put(clack(1.3 if k%2 else 1.05),t+k*d/n,g,(-1)**k*.3)
def rainfx(t,d,g): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[1200,9000],'band',fs=S,output='sos'),x);x*=np.minimum(1,np.minimum(tt(d)[:len(x)]/.25,(d-tt(d)[:len(x)])/.25));put(x/np.abs(x).max(),t,g)
def paper(t,g=.3,p=0): put(sweep(.22,[2500,7000,3000],.5,[0,1,.3,.8,0]),t,g,p)
def zap(t,d=.5,g=.3): q=tt(d);put(np.sign(np.sin(2*np.pi*92*q))*np.random.default_rng(3).random(len(q))*np.minimum(1,(d-q)/.1),t,g*.35);put(sweep(d,[3000,8000],.6),t,g)
snap=lambda t,g=.5:put(clack(1.6),t,g)


def hissfx(t,d,g=.2): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[2600,7600],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.3,(d-q)/.35).clip(0))*(.75+.25*np.sin(2*np.pi*3.1*q));put(x/np.abs(x).max(),t,g)
def flap(t,n=5,g=.3,p=0): [put(sweep(.09,[900,300],.6,[0,1,0]),t+i*.085,g*(1-.08*i),p) for i in range(n)]
def ring(t,n=1,g=.2):
    for k in range(n): q=tt(.42);put((np.sin(2*np.pi*440*q)+np.sin(2*np.pi*480*q))*.5*np.minimum(1,(.42-q)/.02)*(np.sin(2*np.pi*20*q)>-.3),t+k*.55,g)
def button(t,root=261.6,g=.3): put(sum(bell(root*m,.7,6) for m in(.5,1,1.5,2)),t,g);put(thump(root/2,root/2.2,.3,12),t,g*1.2)     # the little "ta!" that closes a joke
def sting(t,g=.5): put(impact(),t,g);put(pad([110,116.5,164.8],1.3,.02,1.0),t,g*.8)
def zipup(t,d=.35,g=.3): put(sweep(d,[500,4200],.5),t,g)
def servo(t,d,g=.12): q=tt(d);put(np.sin(2*np.pi*np.cumsum(120+60*np.sin(np.pi*q/d))/S)*np.sin(np.pi*q/d)**.5+.3*np.sign(np.sin(2*np.pi*31*q))*np.sin(np.pi*q/d),t,g)
def warp(t,d,g=.4): put(sweep(d,[300,900,5200],.6,[.1,.5,1]),t,g);q=tt(d);put(np.sin(2*np.pi*np.cumsum(60+700*(q/d)**3)/S)*(q/d)**2,t,g*.35)

# shared by cases 4+
def wc(i,k): return w(i,min(k,len(L[i]['words'])-1))     # word k, or the last one
def crowd(t,d,g=.16): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[400,2600],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.3,(d-q)/.5).clip(0))*(.7+.3*np.sin(2*np.pi*2.3*q));put(x/np.abs(x).max(),t,g)
def strokes(t,n,d,g=.3): [put(sweep(.09,[3100,1250],.5,[0,1,0]),t+i*d/n,g*(.75+.25*(i%2)),-.4+.8*i/max(1,n-1)) for i in range(n)]
def steps(t,n,st=.3,g=.4,f=.7): [put(clack(f+.1*(i%2)),t+i*st,g,(-1)**i*.25) for i in range(n)]
def bubbles(t,d,g=.2,n=None):
    n=n or int(d*7)
    for i in range(n): put(chirp(260+90*(i*5%7),520+110*(i*3%5),.07,14),t+i*d/n,g*(.6+.4*math.sin(i*1.7)**2),math.sin(i*2.1)*.6)
def stars(t,n,d,g=.09,f=1318.5): [put(bell(f*2**((i*5%12)/12),1.0,5),t+i*d/n,g,math.sin(i*2.3)*.8) for i in range(n)]
def windfx(t,d,g=.2): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[260,1500],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.5,(d-q)/.6).clip(0))*(.55+.45*np.sin(2*np.pi*.7*q+1.2*np.sin(2*np.pi*.31*q)));put(x/np.abs(x).max(),t,g)
def spring(t,f=300,g=.28,p=0): put(boing(.35,f),t,g,p)
def big(t,g=.8,f=(523.3,659.3,784,1046.5)): put(impact(),t,g);put(sweep(1.2,[900,6000],.7,[1,.6,.3,0]),t,g*.45);chime(t+.05,f,g*.2)     # the moment of a discovery

# ===== music
MD=os.path.dirname(os.path.abspath(__file__))+'/../mus/';CA='/tmp/mcache';os.makedirs(CA,exist_ok=True);META={}
def meta(n):
    if n in META: return META[n]
    c=f'{CA}/{n}.json'
    if not os.path.exists(c):
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',MD+n+'.mp3','-af','ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;y,s=librosa.load(MD+n+'.mp3',sr=22050);o=librosa.onset.onset_strength(y=y,sr=s);_,b=librosa.beat.beat_track(onset_envelope=o,sr=s,units='time');k=librosa.time_to_frames(b,sr=s);st=o[np.minimum(k,len(o)-1)]
        json.dump(dict(I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]),beats=[round(float(x),3) for x in b],st=[round(float(x),2) for x in st],len=len(y)/s),open(c,'w'))
    META[n]=json.load(open(c));return META[n]
M=np.zeros((N+S*6,2),np.float32);CUES=[]
def fade(x,a,b):
    n=max(1,min(int(a*S),len(x)//2));x[:n]*=np.linspace(0,1,n)[:,None]**1.0;n=max(1,min(int(b*S),len(x)//2));x[-n:]*=np.linspace(1,0,n)[:,None];return x
def cue(n,a,b,hit=None,ss=0,g=0,fi=.03,fo=.25,exact=False):
    """play tune n from a to b (seconds of the film); one of its strong beats near ss + (hit-a) falls exactly on `hit`"""
    m=meta(n);hit=a if hit is None else hit;want=ss+hit-a
    if not exact:
        c=[(abs(t-want)-.12*s_/(max(m['st'])+1e-6)*4,t) for t,s_ in zip(m['beats'],m['st']) if abs(t-want)<1.6 and t-(hit-a)>=0]
        if c: ss=min(c)[1]-(hit-a)
    d=b-a
    if ss+d>m['len']-.5: d=m['len']-.5-ss;print('SHORT',n,a,b)
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',f'{d+fo:.3f}','-i',MD+n+'.mp3','-af',f"volume={-21-m['I']+g:.2f}dB,acompressor=threshold=-24dB:ratio=2.5:attack=12:release=240:makeup=2",'-f','f32le','-ar','48000','-ac','2','-'],capture_output=True).stdout
    x=fade(np.frombuffer(r,np.float32).reshape(-1,2).copy(),fi,fo);i=int(max(0,a)*S);k=min(len(x),len(M)-i);M[i:i+k]+=x[:k];CUES.append((round(a,1),round(b,1),n,round(ss,2)))
G=lambda i,x=.08:A(i)-x
def calm(SC,least=9.):
    # fewer changes of music: a piece plays at least `least` seconds, or until the scene changes (cases 12-32 were written with a new piece on nearly every line: too restless)
    sc=json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'full.json')))['scene'];o=[SC[0]];t=lambda c:A(c[0])
    for n,c in enumerate(SC[1:],1):
        d=t(c)-t(o[-1]);new=sc[c[0]]!=sc[o[-1][0]];nx=t(SC[n+1]) if n+1<len(SC) else END
        if c[1]!=o[-1][1] and (d>=least or (new and d>=4) or nx-t(c)>=least) and END-t(c)>=4: o.append(c)
    return o
def finish():
    global M
    for c in CUES: print(*c)
    vo=sf.read(VOD+'/vo.wav',dtype='float32')[0];V=np.zeros(len(M),np.float32);n=min(len(vo),len(V));V[:n]=vo[:n];V=soft_voice(V,list(L.values()));fx=soft_fx(globals()['fx'])
    rv=np.zeros((len(V),2),np.float32)
    for d,g,c_ in ((.021,.16,0),(.034,.13,1),(.047,.10,0),(.061,.08,1),(.083,.055,0),(.107,.04,1)): k=int(d*S);rv[k:,c_]+=V[:-k]*g
    rv=sosfilt(butter(2,[250,4200],'band',fs=S,output='sos'),rv,axis=0)
    e=np.abs(V);k=int(.02*S);e=fftconvolve(e,np.ones(k)/k,'same');on=(e>.012).astype(np.float32);k=int(.28*S);on=fftconvolve(on,np.hanning(k)/np.hanning(k).sum()*1.6,'same').clip(0,1)
    duck=1-.62*on;dfx=1-.5*on;bed=M*(.60*duck)[:,None]+fx*(.34*dfx)[:,None]
    mx=(V[:,None]*1.0+rv*.55+bed)[:N]
    sf.write('pre.wav',mx.astype(np.float32),S,subtype='FLOAT')
    def loud(f): return subprocess.run(f"ffmpeg -hide_banner -nostats -i {f} -af ebur128=peak=true:framelog=verbose -f null -",shell=True,capture_output=True,text=True).stderr
    LIM='alimiter=limit=0.84:level=false:attack=4:release=80'
    subprocess.run(f"ffmpeg -v error -y -i pre.wav -af '{LIM}' p2.wav",shell=True,check=True);I=float(re.findall(r'I:\s+(-[\d.]+)',loud('p2.wav'))[-1])
    subprocess.run(f"ffmpeg -v error -y -i pre.wav -af 'volume={-14.5-I:.2f}dB,{LIM}' -c:a pcm_s16le mix.wav",shell=True,check=True);r=loud('mix.wav');print('was',I,'final',re.findall(r'I:\s+(-[\d.]+)',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
    b=bed[:N].mean(1);q=[]
    for l in L.values(): a,z=int(l['t0']*S),int(l['t1']*S);q.append((round(float(20*np.log10(np.sqrt((V[a:z]**2).mean())/(np.sqrt((b[a:z]**2).mean())+1e-6))),1),l['i']))
    print('voice over bed, lowest:',sorted(q)[:10])
