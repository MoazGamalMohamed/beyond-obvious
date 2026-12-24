"""tl.py: tempo, places every line on the film's clock, writes timeline.json (words + shot cues) and the voice track"""
import json,subprocess,numpy as np,soundfile as sf
R=json.load(open('/tmp/w/vo/lines.json'));K={'N':1.14,'E':1.08};D={}
for l in R:
    k=K[l['who']];o=f"/tmp/w/vo/fin/{l['i']:02d}.wav";subprocess.run(['ffmpeg','-v','error','-y','-i',f"/tmp/w/vo/ln/{l['i']:02d}.wav",'-af',f'rubberband=tempo={k}:pitchq=quality:transients=smooth:window=short','-ar','48000','-ac','1',o],check=True);x,_=sf.read(o,dtype='float32');l['d']=len(x)/48000;l['w']=[[a/k,b/k] for a,b in l['w']];l['x']=x;D[l['i']]=l
t=.22;G={}                      # silence after a line (default .16)
gap={1:.14,2:.2,3:.12,4:.3,25:.18,26:.32,27:.3,8:.1,9:.95,30:.3,11:.1,12:.1,13:.3,14:2.95,36:.2,37:1.25,15:.35,18:.95,19:1.6}
for l in R: l['t']=t;t+=l['d']+gap[l['i']]
E=round(t,2);w=lambda i,k,e=0:D[i]['t']+D[i]['w'][k][e];s=lambda i:D[i]['t'];e=lambda i:D[i]['t']+D[i]['d']
S=[]
def sh(n_,a_,b_,**k): S.append({'shot':n_,'a':round(a_,3),'e':round(b_,3),**{q:round(v,3) for q,v in k.items()}})
c3=s(3)-.08;sh('balloon',0,c3,f1=w(1,2)+.05,s2=w(2,0)+.1,f2=w(2,3)+.05)
c4=s(25)-.1;sh('chase',c3,c4,p=w(3,5)-.1,k=s(4)-.05,z=e(4)-.05)
c5=w(25,2)-.12;sh('card',c4,c5)
c6=s(26)-.08;sh('lap',c5,c6,l0=w(25,2)+.1,l1=w(25,4,1)-.05)
c7=s(27)-.14;sh('galaxy',c6,c7,b=w(26,3)-.1)
c8=s(8)-.12;sh('strobe',c7,c8,l0=w(27,1)-.05,l1=w(27,3)+.15,q0=w(27,6)-.02)
c9=s(9)-.06;sh('squeeze',c8,c9,q0=w(8,2),q1=w(8,6,1)+.05,w=w(8,7)-.05)
c10=s(30)-.1;sh('wallfall',c9,c10,h=w(9,5)+.12)
c11=s(11)-.12;sh('culprit',c10,c11,sp=w(30,4)-.05,m=w(30,8)-.05)
c12=s(14)-.14;sh('sea',c11,c12,tear=w(11,1)+.1,b=s(12)-.08,hit=w(13,1)+.18)
z=e(14)+.1;c13=z+.72;sh('stack',c12,c13,m=w(14,3)-.1,o=w(14,9)-.02,z=z)
c14=s(36)+.5;sh('breakwall',c13,c14,f=c13+.62,x=c13+1.05)
c15=s(15)-.14;sh('atom',c14,c15,k=w(37,2)+.05)
c16=s(18)-.14;sh('slices',c15,c16,n=w(15,2),f=w(15,6)+.02)
c17=s(19)-.12;sh('selfie',c16,c17,g=w(18,1)-.05,p=e(18)+.12)
sh('logo',c17,E,h=c17+.08,q=w(19,5)-.05)
V=np.zeros(int(E*48000)+4800,np.float32)
for l in R: a=int(l['t']*48000);V[a:a+len(l['x'])]+=l['x']
sf.write('/tmp/w/vo/voice.wav',V,48000);J={'E':E,'shots':S,'lines':[{'i':l['i'],'who':l['who'],'t0':round(l['t'],3),'t1':round(l['t']+l['d'],3),'words':[[q,round(l['t']+a,3),round(l['t']+b,3)] for q,(a,b) in zip(l['show'],l['w'])]} for l in R]}
json.dump(J,open('/tmp/w/r/timeline.json','w'),ensure_ascii=False);print('length',E)
for q in S: print(q)
