"""lines.py: best takes -> trimmed, levelled lines + the time of every word (both listeners' models are used elsewhere; here only forced alignment)"""
import json,os,sys,re,subprocess,numpy as np,soundfile as sf,librosa,torch,torchaudio
sys.path.insert(0,'/tmp/w/src/fisabil/howpuzzle');import ear
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
PICK={int(a.split("=")[0]):int(a.split("=")[1]) for a in open("/tmp/w/f3/picks.txt").read().split()}
OLD=[]
if sys.argv[1:]: PICK={int(a.split('=')[0]):int(a.split('=')[1]) for a in sys.argv[1:]};OLD=[] if os.environ.get('OUTF') else [o for o in json.load(open('/tmp/w/f3/lines.json')) if o['i'] not in PICK]      # only these lines; the others stay as they are
J={l[0]:l for l in json.load(open('/tmp/w/f3/full.json'))['lines']};P=Wav2Vec2Processor.from_pretrained(ear.REPO2);M=Wav2Vec2ForCTC.from_pretrained(ear.REPO2).eval();V=P.tokenizer.get_vocab();blank=V.get('[PAD]',V.get('<pad>'))
F="highpass=f=70,equalizer=f=170:t=q:w=0.9:g=-3,equalizer=f=2200:t=q:w=0.8:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:makeup=3"
def lufs(p,f):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',f+',ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-[\d.]+)',r)[-1])
out=[]
for i,k in PICK.items():
    x,s=sf.read(f'/tmp/w/f3/raw/{i:03d}_{k}.wav',dtype='float32');n=int(.01*s);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'));on=np.where(e>max(.012,e.max()*.028))[0];a=max(0,on[0]-int(.03*s));b=min(len(x),on[-1]+int(.09*s));x=x[a:b]
    # shorten pauses longer than .42 s
    e=e[a:b];q=e<.008;out_x=[];st=0;j=0
    while j<len(x):
        if q[j]:
            m=j
            while m<len(x) and q[m]: m+=1
            if m-j>.42*s: c=(j+m)//2;h=int(.21*s);out_x.append(x[st:j+h]);st=m-h
            j=m
        else: j+=1
    out_x.append(x[st:]);x=np.concatenate(out_x);f=int(.012*s);x[:f]*=np.linspace(0,1,f);g=int(.05*s);x[-g:]*=np.linspace(1,0,g);x=np.pad(x,(int(.02*s),int(.06*s)));t=f'/tmp/w/f3/ln/_t{os.getpid()}.wav';sf.write(t,x,s);I=lufs(t,F);o=f'/tmp/w/f3/ln/{i:02d}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f'{F},volume={-15.5-I-(0 if J[i][1]=="N" else 1)}dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000','-ac','1',o],check=True)
    y,_=sf.read(o,dtype='float32');d=len(y)/48000;z=librosa.resample(y,orig_sr=48000,target_sr=16000)
    with torch.no_grad(): lp=M(**P(z,sampling_rate=16000,return_tensors='pt')).logits.log_softmax(-1)
    ws=[w for w in ear.g2p_line(J[i][2]) if w[1]];ids=[];own=[]
    for kk,(_,ph) in enumerate(ws):
        for p in ph:
            p=p if p in V else p[0]
            if p in V: ids.append(V[p]);own.append(kk)
    al,sc=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=blank);sp=torchaudio.functional.merge_tokens(al[0],sc[0],blank=blank);st=d/lp.shape[1];sh=J[i][3].split()
    assert len(sh)==len(ws),(i,sh,[w[0] for w in ws])
    W=[]
    for kk in range(len(ws)): zz=[c for c,oo in zip(sp,own) if oo==kk];W.append([round(max(0,zz[0].start*st-.03),3),round(zz[-1].end*st+.04,3)])
    out.append({'i':i,'who':J[i][1],'d':round(d,3),'show':sh,'w':W});print(i,round(d,2),' '.join(f'{a}@{b[0]:.2f}' for a,b in zip(sh,W)))
out=sorted(out+OLD,key=lambda o:o['i']);json.dump(out,open(os.environ.get('OUTF','/tmp/w/f3/lines.json'),'w'),ensure_ascii=False);print('sum',sum(o['d'] for o in out))
