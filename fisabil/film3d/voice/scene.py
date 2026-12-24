"""scene.py DIR PLAN.json : chosen takes -> DIR/final (line wavs with character fx), word times, vo.wav, timeline.json (knocks, env, end)."""
import sys,json,os,subprocess,numpy as np,soundfile as sf,torch,torchaudio,librosa
sys.path.insert(0,'/tmp/wt/l6/fisabil/howpuzzle');import ear
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
D=sys.argv[1];pl=json.load(open(sys.argv[2]));L=json.load(open(D+'/lines.json'));o=D+'/final';os.makedirs(o,exist_ok=True)
P=Wav2Vec2Processor.from_pretrained(ear.REPO2);M=Wav2Vec2ForCTC.from_pretrained(ear.REPO2).eval();V=P.tokenizer.get_vocab();blank=V.get('[PAD]',V.get('<pad>'))
import re
bare=lambda w:re.sub('[\u064b-\u0652\u0670،.!؟…:]','',w)
ROB="[0]asplit=2[a][b];[b]adelay=6.5,volume=.34[b1];[1]adelay=11,volume=.22[c1];[a][b1][c1]amix=3:normalize=0,equalizer=f=1500:t=q:w=1.2:g=2,alimiter=limit=.84"
def vib(src):
    """ffmpeg's vibrato (6 Hz, depth .12) in numpy: the filter itself silences some short lines"""
    x,sr=sf.read(src);n=np.arange(len(x));d=.12*(int(sr*.005+.5)-1)*(.5+.5*np.sin(2*np.pi*6*n/sr+1.5*np.pi));v=o+'/vib.wav'
    sf.write(v,np.interp(n-d,n,x,left=0),sr,subtype='FLOAT');return v
t=0;tl=[];kn=[];au=[]
for st in pl['seq']:
    if st[0]=='gap': t+=st[1]
    elif st[0]=='knock': kn.append([round(t+q,3) for q in st[1]]);t+=st[2]
    else:
        i,k=st[1],st[2];who,tts=L[i][:2];src=f'{D}/t_{k}/line_{i:02d}.wav';w=f'{o}/line_{i:02d}.wav'
        subprocess.run(['ffmpeg','-v','error','-y','-i',src]+(['-i',vib(src),'-filter_complex',ROB] if who=='B' else [])+['-ac','1','-ar','48000',w],check=True)
        x,_=sf.read(w,dtype='float32');d=len(x)/48000;a=librosa.resample(x,orig_sr=48000,target_sr=16000)
        with torch.no_grad(): lp=M(**P(a,sampling_rate=16000,return_tensors='pt')).logits.log_softmax(-1)
        ws=ear.g2p_line(tts);tk=[z for z in tts.split()];ids=[];own=[]
        assert len(tk)==len(ws),(i,tk,ws)
        for n,(_,ph) in enumerate(ws):
            for p in ph:
                q=p if p in V else p[0]
                if q in V: ids.append(V[q]);own.append(n)
        al,s_=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=blank);sp=torchaudio.functional.merge_tokens(al[0],s_[0],blank=blank);u=d/lp.shape[1]
        W=[]
        for n in range(len(ws)):
            z=[y for y,q in zip(sp,own) if q==n];W.append([max(0,z[0].start*u-.03),min(d,z[-1].end*u+.05)])
        tl.append(dict(i=i,who=who,tts=tts,text=' '.join(map(bare,tk)),t0=round(t,3),t1=round(t+d,3),words=[dict(w=c.strip('،.!؟…'),show=bare(c),t0=round(t+z[0],3),t1=round(t+z[1],3)) for c,z in zip(tk,W)]))
        au.append((t,x,who));print(i,k,round(t,2),round(d,2),[(bare(c),round(z[0],2)) for c,z in zip(tk,W)]);t+=d
end=round(t,3);tl.sort(key=lambda l:l['i']);vo=np.zeros(int(end*48000)+10,np.float32);env={'B':np.zeros(int(end*24)+2),'Z':np.zeros(int(end*24)+2)}
for a,x,who in au:
    j=int(a*48000);vo[j:j+len(x)]+=x[:len(vo)-j]
    pk=np.percentile(np.abs(x),99)
    for f in range(int(a*24),min(len(env[who]),int((a+len(x)/48000)*24)+1)):
        s=x[max(0,int((f/24-a-.02)*48000)):max(0,int((f/24-a+.03)*48000))]
        if len(s): env[who][f]=min(1,(np.sqrt((s**2).mean())/pk)*1.9)
sf.write(o+'/vo.wav',vo,48000,subtype='PCM_16')
json.dump(dict(code='FS-M001',voice='VoxCPM2',dur=end,end=end,lines=tl,knocks=kn,env={k:[round(float(q),2) for q in v] for k,v in env.items()},ear_ok=[]),open(o+'/timeline.json','w'),ensure_ascii=False);print('total',end,kn)
