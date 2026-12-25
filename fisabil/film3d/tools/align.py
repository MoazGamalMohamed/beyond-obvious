"""New-voice package: trim + shorten long pauses + tempo, CTC word times, vo.wav + timeline.json (same shape as vo.py)."""
import sys,json,os,numpy as np,soundfile as sf,torch,torchaudio,librosa
sys.path.insert(0,'/tmp/wt/l6/fisabil/howpuzzle')
import vo,ear
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
src,out,tempo=sys.argv[1],sys.argv[2],float(sys.argv[3]);os.makedirs(out,exist_ok=True)
ep=json.load(open('/tmp/film/M001_open.json'));P=Wav2Vec2Processor.from_pretrained(ear.REPO2);M=Wav2Vec2ForCTC.from_pretrained(ear.REPO2).eval()
V=P.tokenizer.get_vocab();blank=V.get('[PAD]',V.get('<pad>'));print('blank',blank)
S=json.load(open('/tmp/film/M001/timeline.json'))['lines']
t=0;tl=[];buf=[]
for i,ln in enumerate(ep['lines']):
    w=f'{out}/line_{i:02d}.wav'
    vo.MAXP=.34
    vo.to_wav(f'{src}/line_{i:02d}.wav',w,[],tempo)
    x,_=sf.read(w,dtype='float32');d=len(x)/48000
    a=librosa.resample(x,orig_sr=48000,target_sr=16000)
    with torch.no_grad(): lp=M(**P(a,sampling_rate=16000,return_tensors='pt')).logits.log_softmax(-1)
    ws=ear.g2p_line(ln['tts']);ids=[];own=[]
    for k,(_,ph) in enumerate(ws):
        for p in ph:
            q=p if p in V else p[0]
            if q in V: ids.append(V[q]);own.append(k)
            else: print('no',p)
    al,_s=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=blank)
    sp=torchaudio.functional.merge_tokens(al[0],_s[0],blank=blank)
    st=d/lp.shape[1];W=[]
    old=S[i]['words'];assert len(old)==len(ws),(i,len(old),len(ws))
    for k in range(len(ws)):
        s=[z for z,o in zip(sp,own) if o==k];W.append([max(0,s[0].start*st-.03),s[-1].end*st+.04])
    for k in range(len(W)-1): W[k][1]=min(max(W[k][1],W[k+1][0]-.012 if W[k+1][0]-W[k][1]<.15 else W[k][1]),W[k+1][0])
    W[-1][1]=d-.05
    tl.append({**{k:S[i][k] for k in('i','text','tts')},'t0':round(t,3),'t1':round(t+d,3),'words':[{'w':o['w'],'show':o['show'],'t0':round(t+z[0],3),'t1':round(t+z[1],3)} for o,z in zip(old,W)]})
    buf+=[x,np.zeros(4800,np.float32)];t+=d+.1;print(i,round(d,2),[(o['show'],round(z[0],2)) for o,z in zip(old,W)])
sf.write(f'{out}/vo.wav',np.concatenate(buf),48000,subtype='PCM_16')
json.dump({'code':'FS-M001','voice':'VoxCPM2 designed voice A','rate':'','dur':round(t,3),'lines':tl,'ear_ok':[]},open(f'{out}/timeline.json','w'),ensure_ascii=False,indent=1);print('total',t)
