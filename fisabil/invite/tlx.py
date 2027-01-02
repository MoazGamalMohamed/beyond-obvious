# [LINES WP OUT TL] tl.py picks.json ("only":[first,last] = one scene) -> final mastered voices, vo.wav, tl.json (word times, mouth openness and shape per frame)
import sys,json,os,subprocess,re,numpy as np,soundfile as sf,torch,torchaudio,librosa
sys.path.insert(0,'/home/user/src_ugoeus/fisabil/topology/engine/voice');import ear
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
torch.set_num_threads(int(os.environ.get("TLTH","3")))
E=os.environ.get;pk=json.load(open(sys.argv[1]));J0=json.load(open(E('LINES','s1.json')));J=[J0['lines'][i] for i in J0.get('order',range(len(J0['lines'])))];WP=E('WP','w');J=[l for l in J if 'only' not in pk or pk['only'][0]<=l[0]<=pk['only'][1]];gap=pk['gap'];take=pk['take'];o=E('OUT','final');os.makedirs(o,exist_ok=True)
P=Wav2Vec2Processor.from_pretrained(ear.REPO2);M=Wav2Vec2ForCTC.from_pretrained(ear.REPO2).eval();V=P.tokenizer.get_vocab();blank=V.get('[PAD]',V.get('<pad>'))
CH={'Y':"highpass=f=80,equalizer=f=2600:t=q:w=0.8:g=2",'N':"highpass=f=70,equalizer=f=170:t=q:w=0.9:g=-2,equalizer=f=2300:t=q:w=0.8:g=2.5",'A':"highpass=f=75,equalizer=f=2400:t=q:w=0.8:g=2",'R':"highpass=f=75,equalizer=f=180:t=q:w=0.9:g=-1.5,equalizer=f=2500:t=q:w=0.8:g=2",'K':"highpass=f=70,equalizer=f=170:t=q:w=0.9:g=-1.5,equalizer=f=2300:t=q:w=0.8:g=2.5",'T':"rubberband=pitch=1.12:formant=shifted,highpass=f=130,equalizer=f=3000:t=q:w=0.8:g=2"}
for l in J: CH.setdefault(l[1],"highpass=f=110,equalizer=f=2700:t=q:w=0.8:g=1.5" if l[1] in E('FEM','') else "highpass=f=72,equalizer=f=175:t=q:w=0.9:g=-1.5,equalizer=f=2350:t=q:w=0.8:g=2.2") # guests: FEM = letters of the women's voices
if subprocess.run("ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband",shell=True).returncode: CH['T']="asetrate=48000*1.12,aresample=48000,atempo=1/1.12,".replace('1/1.12',str(1/1.12))+"highpass=f=130,equalizer=f=3000:t=q:w=0.8:g=2"
WH=''.join(dict.fromkeys('YNT'+''.join(l[1] for l in J)));t=pk['lead'];L=[];au=[];FIX={l['i']:l['t0'] for l in json.load(open(E('FIX')))['lines']} if E('FIX') else {}
OLD={l['i']:(l['t0'],l['t1']) for l in json.load(open(E('SHIFT')))['lines']} if E('SHIFT') else {};sh_=0.  # SHIFT=old_tl.json: finished film, a few lines replaced: the others move by whole frames only, so their pictures stay valid
CF=o+'/cache.json';CA=json.load(open(CF)) if os.path.exists(CF) else {}
def key(l): f=f"{WP}{take.get(str(l[0]),0)}/raw_{l[0]:02d}.wav";return f'{f}|{os.path.getmtime(f)}|{l[2]}|{CH[l[1]]}'
def master(l):
    i,who=l[:2]
    if CA.get(str(i),{}).get('k')==key(l) and os.path.exists(f'{o}/{i:02d}.wav'): return
    CA.pop(str(i),None)
    src=f"{WP}{take.get(str(i),0)}/raw_{i:02d}.wav";dst=f'{o}/{i:02d}.wav';F=CH[who]+",acompressor=threshold=-22dB:ratio=2.2:attack=10:release=150:makeup=3"
    pre=['ffmpeg','-hide_banner','-nostats','-y','-i',src,'-ar','48000','-ac','1'];r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',src,'-af','aresample=48000,'+F+',apad=pad_dur=1.2,ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'aresample=48000,{F},volume={-14.5-I}dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000','-ac','1',dst],check=True)
def align(i,who,tts,show,x): # word times inside the clip, kept in CA
    d=len(x)/48000
    a=librosa.resample(x,orig_sr=48000,target_sr=16000)
    with torch.no_grad(): lp=M(**P(a,sampling_rate=16000,return_tensors='pt')).logits.log_softmax(-1)
    ws=ear.g2p_line(tts);tk=tts.split();sh=show.split();assert len(tk)==len(ws)==len(sh),(i,tk,ws,sh);ids=[];own=[]
    for n,(_,ph) in enumerate(ws):
        for p in ph:
            q=p if p in V else p[0]
            if q in V: ids.append(V[q]);own.append(n)
    al,s_=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=blank);sp=torchaudio.functional.merge_tokens(al[0],s_[0],blank=blank);u=d/lp.shape[1];R=[]
    for n in range(len(ws)): z=[y for y,q in zip(sp,own) if q==n];R.append([max(0,z[0].start*u-.03),min(d,z[-1].end*u+.05)])
    CA[str(i)]=dict(k=key((i,who,tts)),w=R)
    return R
import glob
PRE=E('PRE') # PRE=0/3 1/3 2/3 : three processes master and align a third of the lines each; the run without PRE takes their results over
if PRE:
    _a,_n=map(int,PRE.split('/'));J=J[_a::_n]
else:
    for _f in glob.glob(CF+'.p*'): CA.update(json.load(open(_f)));os.remove(_f)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as X: list(X.map(master,J))
if PRE:
    for i,who,tts,show,_ in J:
        if str(i) not in CA: align(i,who,tts,show,sf.read(f'{o}/{i:02d}.wav',dtype='float32')[0])
    json.dump({str(l[0]):CA[str(l[0])] for l in J},open(CF+'.p'+PRE[0],'w'),ensure_ascii=False);sys.exit()
for i,who,tts,show,_ in J:
    t+=gap.get(str(i),pk['g'])
    if i in FIX: t=max(FIX[i],round((t-gap.get(str(i),pk['g'])+.13)*24)/24) if L else FIX[i] # keep the old start; a longer line pushes the next ones until the pauses have absorbed it
    if i in OLD: t=OLD[i][0]+sh_
    dst=f'{o}/{i:02d}.wav'
    x,_s=sf.read(dst,dtype='float32');d=len(x)/48000;
    if i in OLD and abs(d-(OLD[i][1]-OLD[i][0]))>.003: import math;q_=math.ceil((d-(OLD[i][1]-OLD[i][0]))*24-1e-6)/24;sh_+=q_;print('SHIFT',i,round(q_,3))
    hit=CA.get(str(i))
    R=hit['w'] if hit else align(i,who,tts,show,x)
    W=[[round(t+a_,3),round(t+b_,3)] for a_,b_ in R]
    L.append(dict(i=i,who=who,show=show,t0=round(t,3),t1=round(t+d,3),words=W));au.append((t,x,who));t+=d
json.dump(CA,open(CF,'w'),ensure_ascii=False);end=round(t+pk['tail'],3) if not OLD else round(json.load(open(E('SHIFT')))['end']+sh_,3);n=int(end*24)+3;vo=np.zeros(int(end*48000)+10,np.float32);env={k:[0]*n for k in WH};vis={k:[0]*n for k in WH}
cen={k:[] for k in WH};tmp=[]
for a,x,who in au:
    j=int(a*48000);vo[j:j+len(x)]+=x;p=np.percentile(np.abs(x),99)
    for f in range(int(a*24),int((a+len(x)/48000)*24)+1):
        c=int((f/24-a)*48000);s=x[max(0,c-1000):max(0,c+1000)]
        if len(s)<200: continue
        e=min(1,np.sqrt((s**2).mean())/p*1.9);env[who][f]=round(float(e),2);sp=np.abs(np.fft.rfft(s*np.hanning(len(s)),2048))[4:150];cc=float((sp*np.arange(len(sp))).sum()/(sp.sum()+1e-9));tmp.append((who,f,cc));
        if e>.15: cen[who].append(cc)
for who,f,c in tmp: q=np.sort(cen[who]);vis[who][f]=round(float(np.searchsorted(q,c)/max(1,len(q))),2)
sf.write(o+'/vo.wav',vo,48000,subtype='PCM_16');L.sort(key=lambda l:l['i']);json.dump(dict(end=end,lines=L,env=env,vis=vis,mus0=pk.get('mus0',0)),open(E('TL','tl.json'),'w'),ensure_ascii=False)
for l in L: print(l['i'],l['who'],l['t0'],l['t1'],l['show'],[w[0] for w in l['words']])
print('end',end)
