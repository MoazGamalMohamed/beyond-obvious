"""mixs.py TL.json VOICEDIR MUSIC.mp3 START OUT.wav CUES.py : voice on top, music under it, small effects. TL = {end, lines:[{i,t0,t1,words}]}"""
import sys,json,re,subprocess,math,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/src_wp3isv/fisabil/anime/ep1')
from sfx import *
from scipy.signal import butter,sosfilt
TL,VD,MU,ST,OUT,CU=sys.argv[1:7];T=json.load(open(TL));L={l['i']:l for l in T['lines']};END=T['end'];N=int(END*S)
A=lambda i:L[i]['t0'];B=lambda i:L[i]['t1'];w=lambda i,k:L[i]['words'][k][0]
fx=np.zeros((N+S*6,2),np.float32)
def put(x,t,g=1,pan=0):
    i=max(0,int(t*S));x=np.asarray(x,np.float32);n=min(len(x),len(fx)-i);a=(pan+1)*math.pi/4
    if n>0: fx[i:i+n,0]+=x[:n]*g*math.cos(a)*1.3;fx[i:i+n,1]+=x[:n]*g*math.sin(a)*1.3
wh=lambda t,g=.3,p=0,up=1: put(sweep(.3,[600,4200] if up else [3800,600],.8),t-.12,g,p)
def chime(t,f=(523.3,659.3,784,1046.5),g=.13,st=.06,d=1.4): [put(bell(q,d,2.8),t+i*st,g,(-1)**i*.4) for i,q in enumerate(f)]
pop=lambda t,g=.3,p=0: put(chirp(320,760,.09,16),t,g,p)
tick=lambda t,g=.3: put(clack(1.3),t,g)
hit=lambda t,g=.5: put(impact(),t,g)
exec(open(CU).read())
vo=np.zeros(N,np.float32);rs=[]
for i,l in L.items():
    x,_=sf.read(f'{VD}/{i}.wav' if __import__('os').path.exists(f'{VD}/{i}.wav') else f'{VD}/{i:02d}.wav',dtype='float32');a=int(l['t0']*S);x=x[:N-a];vo[a:a+len(x)]+=x;rs.append(np.sqrt((x**2).mean()))
V=float(np.median(rs));raw=subprocess.run(['ffmpeg','-v','error','-ss',ST,'-t',str(END+.2),'-i',MU,'-f','f32le','-ac','2','-ar',str(S),'-'],capture_output=True).stdout
m=np.frombuffer(raw,np.float32).reshape(-1,2)[:N].copy();m=np.pad(m,((0,N-len(m)),(0,0)))
dull=sosfilt(butter(2,[900,3600],'band',fs=S,output='sos'),m,axis=0);m=m-.45*dull;m*=V/np.sqrt((m**2).mean())*10**(-17/20)
d=np.ones(N//480+2)
for l in L.values(): d[max(0,int(l['t0']*100)-15):int(l['t1']*100)+15]=0
k=np.hanning(40);d=np.convolve(np.pad(d,20,'edge'),k/k.sum(),'same')[20:-20];d=np.interp(np.arange(N)/480,np.arange(len(d)),d);m*=(1+.6*d)[:,None]
n=int(.25*S);m[-n:]*=np.linspace(1,.3,n)[:,None];f=fx[:N]*V/.12*.55
mix=vo[:,None]+m+f*(.55+.45*d)[:,None];sf.write(OUT+'.t.wav',mix,S,subtype='FLOAT')
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',OUT+'.t.wav','-af','ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;g=-14-float(re.findall(r'I:\s+(-[\d.]+)',e)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'.t.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:level=false:attack=3:release=70,aresample=48000','-c:a','pcm_s16le',OUT],check=True);subprocess.run(['rm',OUT+'.t.wav'])
v=lambda x:20*np.log10(np.sqrt((x**2).mean())/V);print('music',round(v(m),1),'fx',round(v(f),1),'dB; gain',round(g,1),'end',END)
