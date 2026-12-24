"""tl2.py: the full film's clock: tempo, silence between lines, words set apart where the picture needs time, every shot's cues -> r2/timeline.json + voice.wav"""
import json,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
R1={l['i']:(l,'/tmp/w/vo/ln') for l in json.load(open('/tmp/w/vo/lines.json'))};R2={l['i']:(l,'/tmp/w/f2/ln') for l in json.load(open('/tmp/w/f2/lines.json'))};AL={**R1,**R2};K={'N':1.07,'E':1.06}
# line, silence after it (seconds); words apart: line -> {word: extra seconds after that word}
O=[(1,.35),(40,.55),(3,.18),(4,3.3),(41,.55),(42,3.0),(43,1.0),(44,.45),(25,.35),(26,2.2),(45,.35),(46,1.3),(47,1.7),(27,.45),(48,1.5),(49,.55),(50,1.0),(8,.5),(9,2.0),(51,.5),(52,.7),(53,.45),(54,.5),(55,.7),(56,.9),(57,.45),(58,.85),(59,.15),(12,.12),(13,1.2),(60,.35),(14,.35),(61,2.0),(62,4.6),(36,.45),(63,.3),(37,1.4),(64,.8),(65,1.6),(66,2.2),(15,.7),(67,1.0),(68,1.0),(18,1.25),(69,.7),(19,3.0),(70,.7),(71,2.4)]
X={43:{0:.35,1:.35},66:{1:1.5,2:1.6},71:{0:.35,3:.5},14:{},64:{4:.15}}
def tempo(i):
    l,p=AL[i];k=K[l['who']];o=f'/tmp/w/f2/fin/{i:02d}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f'{p}/{i:02d}.wav','-af',f'rubberband=tempo={k}:pitchq=quality:transients=smooth:window=short','-ar','48000','-ac','1',o],check=True);x,_=sf.read(o,dtype='float32');w=[[a/k,b/k] for a,b in l['w']]
    for q,e in sorted(X.get(i,{}).items(),reverse=True):
        a,b=w[q][1],w[q+1][0];seg=x[int(a*48000):max(int(a*48000)+1,int(b*48000))];n=480;c=int(a*48000)+int(np.argmin([np.sum(seg[j:j+n]**2) for j in range(0,max(1,len(seg)-n),120)])*120)+n//2;f=240;h=x[:c].copy();t=x[c:].copy();h[-f:]*=np.linspace(1,0,f);t[:f]*=np.linspace(0,1,f);x=np.concatenate([h,np.zeros(int(e*48000),np.float32),t]);w=[[u,v] if j<=q else [u+e,v+e] for j,(u,v) in enumerate(w)]
    return i,{**l,'x':x,'w':w,'d':len(x)/48000}
with ThreadPoolExecutor(3) as T: D=dict(T.map(tempo,[i for i,_ in O]))
t=.25
for i,g in O: D[i]['t']=t;t+=D[i]['d']+g
E=round(t,2);w=lambda i,k,e=0:D[i]['t']+D[i]['w'][k][e];s=lambda i:D[i]['t'];e=lambda i:D[i]['t']+D[i]['d'];S=[]
def sh(n_,a_,b_,**k): S.append({'shot':n_,'a':round(a_,3),'e':round(b_,3),**{q:round(v,3) for q,v in k.items()}})
c=[0,s(40)-.45];sh('balloon',0,c[1],f1=w(1,2)+.05,s2=w(1,2)+.35,f2=9999)
c2=s(3)-.1;sh('storm',c[1],c2,f=w(40,2)-.02)
c3=e(4)+.12;sh('chase',c2,c3,p=w(3,5)-.1,k=s(4)-.05,z=e(4)-.05)
c4=s(41)-.25;sh('title',c3,c4)
c5=s(43)-.15;sh('dawn',c4,c5)
c6=s(25)-.05+.0;sh('inside',c5,c6)
c7=w(25,2)-.12;sh('card',c6,c7)
c8=s(26)-.1;sh('lap',c7,c8,l0=w(25,2)+.1,l1=w(25,4,1)-.05)
c9=s(45)-.35;sh('galaxy',c8,c9,b=w(26,3)-.1)
c10=s(47)-.35;sh('orbitLight',c9,c10,l0=w(46,0)-.1,l1=e(46)+.35)
c11=s(27)-.2;sh('virus',c10,c11,l0=w(47,4)-.3,l1=e(47)+.2)
c12=s(48)-.2;sh('strobe',c11,c12,l0=w(27,1)-.05,l1=w(27,3)+.15,q0=w(27,6)-.02)
c13=s(49)-.55;sh('zewail',c12,c13,b0=w(48,5)-.4,b1=e(48)+.35)
c14=s(8)-.3;sh('roadend',c13,c14,u=w(49,5)-.2,z=w(50,2)-.1)
c15=s(9)-.15;sh('squeeze',c14,c15,q0=w(8,2),q1=w(8,6,1)+.05,w=w(8,7)-.05)
c16=s(51)-.3;sh('years',c15,c16,h=e(9)+.9)
c17=w(53,3)-.2;sh('lab',c16,c17,l=w(52,3)-.1,o=w(53,0)+.05)
c18=s(56)-.15;sh('hall',c17,c18,g0=c17+.25,g1=s(55)-.2)
c19=s(57)-.3;sh('culprit',c18,c19,sp=w(56,0)-.05,m=w(56,2)-.05)
c20=s(59)-.2;sh('surf',c19,c20,r=w(57,2)-.02)
c21=s(60)-.25;sh('sea',c20,c21,tear=c20-1.2,b=w(59,1)+.05,hit=w(13,1)+.18)
z=e(61)+.15;c22=z+.8;sh('stack',c21,c22,m=w(14,3)-.1,o=w(14,9)-.02,z=z)
c23=s(36)-.35;sh('fall',c22,c23,f=w(62,0)-.1,c=w(62,3)-.1,x=w(62,4)+.05)
c24=s(64)-.35;sh('atom',c23,c24,k=w(37,2)+.05)
c25=s(66)-.2;sh('cathedral',c24,c25)
d1=w(66,2)-.25;d2=w(66,3)-.3;c26=s(15)-.3;sh('dewback',c25,d1);sh('seadawn',d1,d2);sh('you',d2,c26)
c27=s(67)-.3;sh('slices',c26,c27,n=w(15,2),f=w(15,6)+.02)
c28=s(68)-.35;sh('blood',c27,c28)
c29=s(18)-.3;sh('chip',c28,c29)
c30=s(69)-.25;sh('selfie',c29,c30,g=w(18,1)-.05,p=e(18)+.15)
c31=s(70)-.35;sh('finale',c30,c31,q=w(19,0)-.1)
sh('holes',c31,E)
V=np.zeros(int(E*48000)+4800,np.float32)
for i,_ in O: l=D[i];a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
sf.write('/tmp/w/f2/voice.wav',V,48000);J={'E':E,'shots':S,'lines':[{'i':i,'who':D[i]['who'],'t0':round(s(i),3),'t1':round(e(i),3),'words':[[q,round(s(i)+a,3),round(s(i)+b,3)] for q,(a,b) in zip(D[i]['show'],D[i]['w'])]} for i,_ in O]}
json.dump(J,open('/tmp/w/r2/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q['shot'],round(q['e']-q['a'],2),q)
