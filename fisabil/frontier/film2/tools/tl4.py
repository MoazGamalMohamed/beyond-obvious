"""tl4.py: film 2's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r4/timeline.json + f3/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/f3';FAKE=os.environ.get('FAKE');K={'N':1.07,'A':1.05,'B':1.05}
G=[.35,.4,.45,1.5,.9,4.7,.3,1.7,.4,1.0,1.0,.9,.9,.5,1.4,1.5,.35,.9,1.2,.5,1.6,.9,.35,.9,.15,2.0,.5,.35,1.7,.9,.7,1.5,1.5,.8,1.8,1.0,1.7,4.9,.8,2.6,4.7,1.3,1.5,1.9,.45,2.0,1.6,.5,.6,2.6];O=[(i+1,g) for i,g in enumerate(G)]
X={4:{1:.25,2:.45},8:{},12:{3:.25,4:.35},20:{3:.25},41:{0:1.0,1:.45},42:{3:.25},44:{3:.45,4:.35},50:{1:.3}}
if FAKE:
    AL={}
    for l in json.load(open(F+'/full.json'))['lines']:
        t=.1;W=[];sh=l[3].split()
        for w in sh: d=.12+.062*len(w);W.append([t,t+d]);t+=d+(.35 if w.endswith('...') else .04)
        AL[l[0]]={'i':l[0],'who':l[1],'d':t+.1,'show':sh,'w':W}
else: AL={l['i']:l for l in json.load(open(F+'/lines.json'))}
def tempo(i):
    l=AL[i];k=K[l['who']];w=[[a/k,b/k] for a,b in l['w']]
    if FAKE: x=np.zeros(int(l['d']/k*48000),np.float32)
    else: o=f'{F}/fin/{i:02d}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f'{F}/ln/{i:02d}.wav','-af',f'rubberband=tempo={k}:pitchq=quality:transients=smooth:window=short','-ar','48000','-ac','1',o],check=True);x,_=sf.read(o,dtype='float32')
    for q,e in sorted(X.get(i,{}).items(),reverse=True):
        a,b=w[q][1],w[q+1][0];seg=x[int(a*48000):max(int(a*48000)+1,int(b*48000))];n=480;c=int(a*48000)+int(np.argmin([np.sum(seg[j:j+n]**2) for j in range(0,max(1,len(seg)-n),120)])*120)+n//2;f=240;h=x[:c].copy();t=x[c:].copy();h[-f:]*=np.linspace(1,0,f);t[:f]*=np.linspace(0,1,f);x=np.concatenate([h,np.zeros(int(e*48000),np.float32),t]);w=[[u,v] if j<=q else [u+e,v+e] for j,(u,v) in enumerate(w)]
    return i,{**l,'x':x,'w':w,'d':len(x)/48000}
os.makedirs(F+'/fin',exist_ok=True)
with ThreadPoolExecutor(3) as T: D=dict(T.map(tempo,[i for i,_ in O]))
t=.7
for i,g in O: D[i]['t']=t;t+=D[i]['d']+g
E=round(t,2);w=lambda i,k,e=0:D[i]['t']+D[i]['w'][k][e];s=lambda i:D[i]['t'];e=lambda i:D[i]['t']+D[i]['d'];S=[];C=[0.]
R=lambda v:[round(q,3) for q in v] if isinstance(v,list) else round(v,3)
def sh(n,b,/,**k): S.append({'shot':n,'a':round(C[0],3),'e':round(b,3),**{q:R(v) for q,v in k.items()}});C[0]=b
sh('pair',s(6)-.3,n=s(3),m=w(4,1),h=w(4,4)+.22)
sh('leave',e(6)+1.3)
sh('title2',s(7)-.25)
sh('lake',s(9)-.25,b=w(8,1)-.1)
sh('desk',s(12)-.35,p2=s(10)-.05,p3=w(11,3)-.05)
sh('city',s(14)-.25,s1=w(12,4),s2=w(12,5),c=s(13)+.5)
sh('tape',s(15)-.15,g=w(14,2))
sh('hair',s(16)-.4)
sh('snowwall',s(17)-.35,u=w(16,0)+.1)
sh('oldsea',s(19)-.2)
sh('dino',s(20)-.2,v=w(19,3)-.15)
sh('windowUp',s(22)-.3,w=w(20,4)+.4)
sh('board',s(23)-.15,w0=w(22,3)-.05,w1=e(22)+.2)
sh('split',s(25)-.25,i=w(24,2)-.05)
g=e(26)+.2
sh('run',s(28)-.2,t0=s(25),t0e=e(25),t1=s(26),t1e=e(26),g=g,h=max(g+1.3,w(27,2)),b=e(27)+.1)
sh('dark',s(30)-.3,m=w(29,2)+.25)
sh('warp',s(32)-.2,w=w(30,3)-.05,k=s(31)-.1)
sh('light',s(33)-.3,o=w(32,1)-.02)
sh('ears',s(34)-.3)
sh('wait',s(36)-.4,u=s(35)-.05)
sh('night',s(38)-.35,w=s(37)+.02)
p=e(38)+.3
sh('chirp',s(39)-.25,p=[p,p+.95,p+2.0],d=[.18,.18,1.35])
sh('room',e(40)+1.0,m=w(39,2)-.05,r=w(40,1)-.05)
sh('fall',s(42)-.3,f=w(41,0)-.05,c=w(41,1)-.05,x=w(41,2)+.1)
sh('merge',s(43)-.2,s=[w(42,6),w(42,7),w(42,8)])
sh('brighter',s(44)-.35,b=w(43,0)+.25)
sh('silent',s(45)-.3,b=w(44,5)-.02)
sh('gold',s(47)-.25,h=w(45,2)+.15,g=w(46,0)-.25,r=w(46,2)+.05)
sh('events',s(48)-.35)
sh('finale',s(50)-.45,q=s(49)-.2)
sh('next',E,d=w(50,1))
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r4/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
