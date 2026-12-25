"""tl4.py: film 4's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r6/timeline.json + d4/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/d4';FAKE=os.environ.get('FAKE');K={'N':1.07,'A':1.05,'B':1.0}
G=[.9,.55,.9,.7,1.0,3.9,.9,1.0,.7,.6,1.0,1.4,1.0,1.1,.6,.9,1.2,.7,.5,.9,.6,.9,.7,1.6,3.6,2.2,.5,1.3,.8,.8,2.0,4.2,1.0,1.5,1.0,2.0,.9,1.2,2.6,.6,2.8];O=[(i+1,g) for i,g in enumerate(G)]
X={2:{0:.2},9:{2:.4},12:{3:.25},21:{0:.5},27:{1:1.6,2:.2},35:{2:.2},36:{0:.3},38:{0:.2},39:{5:.35},40:{0:.3,2:.3}}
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
sh('morning',s(4)-.75,b=w(2,1)-.05,k=s(3))
sh('pane',s(6)-.35,b=s(4)-.35)
sh('giant',e(6)+.75)
sh('title4',s(7)-.3)
sh('boom',s(9)-.3,b=w(7,2)+.1,s=s(8))
sh('push',s(12)-.5,p=w(9,5)+.05,y=s(10),m=s(11))
sh('quiet',s(15)-.45,w=w(12,3)+.6,q=s(14),q2=e(14))
sh('fridge',s(17)-.35,q=s(16),q2=e(16))
sh('bee',s(18)-.35)
sh('lone',s(21)-.4,s=s(19)-.1,n=w(19,3)-.1,q=s(20),q2=e(20))
sh('dots',s(24)-.3,b=w(21,1)-.05,c=s(22),q=s(23),q2=e(23))
sh('dash',s(25)-.45,b=w(24,2))
sh('real',s(27)-1.35,c=s(26)-.12)
sh('hit',s(29)-.4,i=s(27)-.55,q=s(28),q2=e(28))
sh('watch',s(32)-.9,w=w(30,2)-.05,n=w(31,1)-.05)
sh('fall4',s(33)-.35,c=w(32,2)-.05,x=w(32,3)+.35)
sh('rocket',s(34)-.45,p=w(33,4)-.05,r=w(33,6)-.05)
sh('tail',s(35)-.4)
sh('visit',s(37)-.6,v=w(35,3),r=s(36)-.05)
sh('calm',s(39)-.45,m=w(38,1)-.05)
sh('finale4',s(41)-.45,n=w(39,5)-.1,q=s(40)-.2)
sh('next4',E,h=w(41,6)-.1)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r6/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
