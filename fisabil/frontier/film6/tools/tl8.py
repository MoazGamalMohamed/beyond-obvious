"""tl8.py: film 6's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r8/timeline.json + e6/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/e6';FAKE=os.environ.get('FAKE');K={'N':1.07,'T':1.05,'P':1.05}
G=[.9,.7,.8,4.7,.5,1.1,.4,1.0,.6,1.0,.5,1.0,.5,.9,1.1,1.0,.9,1.4,.6,1.3,.4,.9,.6,1.3,.5,2.1,5.6,1.9,1.5,2.0,.35,.5,1.8,1.5,2.0,.4,2.5];O=[(i+1,g) for i,g in enumerate(G)]
X={}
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
sh('swallow',s(4)-.4,s=w(1,2),n=w(3,0))
sh('ask',e(4)+1.35,f=w(4,1)+.2,p=w(4,3))
sh('title6',s(5)-.35)
sh('gas',s(7)-.45,g=w(5,3)-.05,d=w(6,4)-.05)
sh('orange',s(9)-.45,o=w(8,2)-.05,m=w(8,3)-.05)
sh('wide',s(11)-.45,d=w(9,2)-.05,w=w(10,1)-.05)
sh('pieces',s(13)-.5,c=w(11,2)-.05,p=w(11,5)-.05,n=w(12,0)-.05)
sh('peaks',s(14)-.3,q=s(13),q2=e(13))
sh('pole',s(15)-.45,q=s(14),q2=e(14))
sh('spin',s(16)-.45,f=w(15,2)-.05)
sh('clocks',s(17)-.45,o=w(16,4)-.05)
sh('clouds',s(18)-.4,k=w(17,2)-.05,l=w(17,4)-.05)
sh('look',s(19)-.4,l=w(18,2)-.05)
sh('drives',s(20)-.3,n=w(19,3)-.05)
sh('plane',s(21)-.45)
sh('doubt',s(23)-.45,v=w(22,1)-.05,w=w(22,3)-.05)
sh('rooms',s(25)-.5,w=w(23,1)-.05,n=w(23,3)-.05,d=w(24,0)-.1)
sh('reveal',s(27)-1.15,u=w(25,1)+.05,o=w(26,2)-.05)
sh('fall6',s(28)-.55,c=w(27,0)+.25,x=e(27)+.5)
sh('photo',s(29)-.4)
sh('room',s(30)-.45,p=w(29,2)-.05)
sh('eq',s(31)-.45,m=w(30,5)-.05)
sh('machine',s(34)-.45,n=w(32,0)-.05,d=w(33,0)-.05)
sh('movie',s(35)-.5,w=w(34,3)-.05)
sh('finale6',s(36)-.5,n=w(35,6)-.1)
sh('next6',E,p=w(37,2)-.05)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r8/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
