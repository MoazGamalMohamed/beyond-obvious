"""tl7.py: film 5's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r7/timeline.json + s5/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/s5';FAKE=os.environ.get('FAKE');K={'N':1.07,'A':1.05,'B':1.0}
G=[1.3,1.0,.8,.9,1.1,3.6,.7,.6,.9,1.0,.7,.9,.9,.9,.8,1.0,.5,.8,.35,.7,1.2,1.7,1.6,2.0,2.6,.7,.9,.6,1.0,.6,1.2,6.5,2.2,.4,2.6];O=[(i+1,g) for i,g in enumerate(G)]
X={2:{1:.25},21:{1:.25},24:{1:.9},32:{0:.3,3:.3},30:{3:.3},35:{1:.3}}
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
sh('drum',s(3)-.55,h=[1.0+1.16*k for k in range(12)])
sh('rainboy',s(4)-.35)
sh('crown',s(5)-.35,h=[s(4)-.1,s(4)+1.55,s(4)+3.4])
sh('shore',s(6)-.45,q=w(5,2)-.1,n=w(5,3))
sh('gene',e(6)+.55,w=w(6,2)-.05)
sh('title5',s(7)-.35)
sh('canal',s(8)-.35)
sh('bones',s(9)-.35,b=w(8,2)-.05)
sh('snail',s(10)-.4,w=w(9,6))
sh('dance',s(11)-.35,d=w(10,2)-.05)
sh('same',s(12)-.35,y=w(11,4)-.05)
sh('stuck',s(13)-.4,n=w(12,2)-.05)
sh('vacancy',s(14)-.35,n=w(13,4)-.1)
sh('wallup',s(15)-.45,w=w(14,4)-.05)
sh('menace',s(16)-.45,v=w(15,3)-.05)
sh('tame',s(17)-.35,o=w(16,0),c=w(16,3)-.05)
sh('big',s(18)-.35,q=s(17),q2=e(17))
sh('cut',s(19)-.3,x=w(18,2)-.05)
sh('duo',s(21)-.4,q=s(19),q2=e(19),r=s(20),r2=e(20))
sh('plunge',s(22)-.4,d=w(21,2)-.05)
sh('join',s(23)-.45,m=w(22,2)-.05)
sh('days',s(24)-.5,d=1)
sh('fall5',s(26)-.45,c=w(24,2)-.05,x=w(25,1)+.35)
sh('hears',s(27)-.35,h=w(26,0)-.05)
sh('street',w(27,2)-.12)
sh('snip',s(28)-.35)
sh('ten',s(29)-.35,k=w(28,3)-.1)
sh('hush',s(30)-.35,w=w(29,1)-.05)
sh('vial',s(31)-.35)
sh('doors',s(32)-.4,o=w(31,2)-.05)
q0=w(32,1,1)+.4
sh('listen',s(33)-.5,s=[q0+.3,q0+1.1,q0+2.0,e(32)+.4,e(32)+1.2,e(32)+2.0,e(32)+2.9,e(32)+3.7,e(32)+4.5,e(32)+5.2])
sh('finale5',s(34)-.45,n=w(33,4)-.1)
sh('next5',E,w=w(35,3)-.1)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r7/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
