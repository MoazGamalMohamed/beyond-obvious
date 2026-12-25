"""tl4.py: film 3's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r5/timeline.json + g3/voice.wav
   FAKE=1: made-up word times (to look at the pictures before the voices are ready)"""
import json,os,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
F='/tmp/w/g3';FAKE=os.environ.get('FAKE');K={'N':1.07,'D':1.03}
G=[.9,.7,.35,1.1,.9,3.9,.6,.9,1.3,.7,.6,.7,1.3,.35,1.3,.55,1.2,1.6,.8,1.1,.35,1.5,.9,.45,1.1,.5,.5,.6,1.3,.5,1.5,1.7,1.5,.5,1.1,2.6,1.2,4.7,1.5,1.7,.4,.9,1.5,.5,1.6,2.6];O=[(i+1,g) for i,g in enumerate(G)]
X={4:{2:.2},12:{1:.2},16:{1:.2},18:{0:.7},23:{1:.2},26:{3:.4},27:{2:.6},30:{2:.3},32:{1:.3},33:{1:.6},36:{1:.5},38:{0:.35},40:{5:.4}}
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
sh('dry',s(3)-.2,b=w(2,2)-.1)
sh('hello',s(5)-.3,n=s(3),q=e(3))
sh('veil',s(6)-.25,w=w(5,0)+.1)
sh('gulp',e(6)+.55)
sh('title3',s(7)-.3)
sh('house',s(8)-.1,r=w(7,3)+.5)
sh('tap',s(10)-.35,w=w(8,4)-.2)
sh('library',s(14)-.3,b=w(11,0)-.05,m=w(12,1))
sh('blocks',s(16)-.35)
sh('crumble',s(19)-.25,c=w(17,0)+.2,r=w(18,0)-.1,c2=w(18,2)+.45)
sh('stands',s(21)-.3)
sh('pitch',s(23)-.3,u=s(22)-.25,f=e(22)+.6)
sh('grain',s(26)-.35,l=w(23,2)-.05,g=s(25)-.1,q=e(25))
sh('nightin',s(30)-.1,h=w(27,1),p=w(27,4),q=s(28),q2=e(28),f=w(29,1))
sh('sunout',s(32)-.35,q=s(31),q2=e(31),g=w(31,3)-.05)
sh('cold',s(33)-.55,c=w(32,2)-.05)
sh('device',s(34)-.45,k=w(33,0),c=w(33,2))
sh('death',s(37)-.55,s=s(36)-.1,m=w(36,2))
sh('fall3',s(39)-.3,d=s(37)-.05,c=w(38,1)-.05,x=w(38,2)+.1)
sh('cup',s(40)-.35,f=w(39,2)+.6,d=e(39)+.05)
sh('hill',s(41)-.35,w=w(40,6)-.1)
sh('smoke',s(42)-.1)
sh('fuel',s(43)-.3)
sh('home',s(44)-.35)
sh('finale3',s(46)-.5,v=w(44,4)-.1,q=s(45)-.2)
sh('next3',E)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
if not FAKE: sf.write(F+'/voice.wav',V,48000)
J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r5/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
