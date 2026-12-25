"""tl9.py: film 7's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r9/timeline.json + s7g/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/s7g';FAKE=os.environ.get('FAKE');K={'N':1.07,'G':1.05,'E':1.03}
G=[.8,.9,.7,.35,4.6,.6,.5,1.5,.6,1.3,1.6,.9,1.0,1.5,1.0,.9,.5,1.5,1.5,1.0,.9,1.2,6.2,1.2,1.4,.5,1.0,1.0,1.4,1.1,2.0,.5,2.5];O=[(i+1,g) for i,g in enumerate(G)]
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
sh('flood',s(2)-.45,p=w(1,3)-.1,n=w(1,6)-.05)
sh('through',s(3)-.4,w=w(2,1)-.05,m=w(2,2)-.05,g=w(2,3)-.05)
sh('tease',s(4)-.35,q=s(3),q2=e(3))
sh('lead',e(5)+1.3,i=w(4,2)+.3,y=w(5,1)-.05,o=w(5,3)-.05)
sh('title7',s(6)-.35)
sh('sorry',s(8)-.35,r=w(6,4)-.05,q=w(7,1),n=w(7,6)-.05)
sh('nope',s(9)-.4,w=w(8,1)-.02)
sh('wire',s(10)-.5,m=w(9,4)-.05)
sh('reactor',s(11)-.45,h=w(10,1)+.1,n=w(10,2))
sh('answer',s(12)-.5,w=w(11,2)-.05,k=w(11,5)-.05)
sh('far',s(13)-.45,d=w(12,3)-.05,r=w(12,5)-.05)
sh('trap',s(14)-.5,m=w(13,2)-.05,d=w(13,5)-.05)
sh('dive',s(15)-.5,d=w(14,0),b=w(14,2)-.05)
sh('lines',s(16)-.45,m=w(15,2)-.05,g=w(15,5)-.05)
sh('bored',s(17)-.4,q=s(16),q2=e(16))
sh('spark',s(19)-.5,h=w(17,1)-.05,f=w(17,5)-.05,b=w(18,2)-.05)
sh('waiting',s(20)-.5,w=w(19,1)-.05)
sh('night7',s(21)-.4)
sh('lightup',s(22)-.4,l=w(21,0)+.05)
sh('saw',s(23)-1.0,q=s(22),q2=e(22))
sh('fall7',s(24)-.5,c=w(23,0)+.3,x=e(23)+.5)
sh('seesaw',s(25)-.45,s=w(24,0),h=w(24,5)-.05)
sh('ballfall',s(26)-.5,d=w(25,3)-.05,g=w(25,4)+.1)
sh('jet',w(27,4)-.25,w=w(26,1),b=w(27,1)-.05)
sh('unknown',s(29)-.45,n=w(28,2)-.05,y=w(28,3)-.05)
sh('grow',s(30)-.45,g=w(29,2)-.05,x=w(29,3)-.05)
sh('bye',s(31)-.5,q=s(30),q2=e(30))
sh('finale7',s(32)-.5,d=w(31,6)-.1)
sh('next7',E,m=w(32,3)-.05,w=w(33,5)-.05)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r9/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
