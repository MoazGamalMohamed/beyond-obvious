import sys, types, os, json, time, re
import torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,*a,**k: f if f else (lambda g:g)
torch.set_num_threads(int(os.environ.get('TH','4')))
from voxcpm import VoxCPM
import soundfile as sf
H=os.environ.get('F3D','/home/user/beyond-obvious/fisabil/film3d')
REF={"Z":H+"/voice/narrator_ref.wav","B":H+"/voice/burghi_ref.wav"}
J=json.load(open(sys.argv[1]));out=sys.argv[2];takes=[int(x) for x in sys.argv[3].split(',')];N=int(sys.argv[4])
HIS=set(re.search(r'HIS = set\("""(.*?)"""',open(H+'/finish.py').read(),re.S)[1].split())
def say(t):
    """a ة word in the middle of a phrase: bare fatha, no ه (with «هْ» the voice says -tu there, measured Dec 23); before a pause the «هْ» stays. The script and the captions keep the ه."""
    w=t.split()
    for k in range(len(w)-1):
        if re.search('\u064e\u0651?\u0647\u0652$',w[k]) and re.sub('[\u064b-\u0652]','',w[k]) not in HIS: w[k]=w[k][:-2]
    return ' '.join(w)
kw={}
t=time.time()
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False)
print('load',time.time()-t,next(m.tts_model.parameters()).dtype,flush=True)
PA,PB=(int(x) for x in os.environ.get("PART","0/1").split("/"))      # PART=1/3: several machines share one film
n=0;LN=set(int(x) for x in os.environ.get("LINES_","").split(",") if x)
for k in takes:
  for i,who,text,note in J['lines']:
    p=f'{out}/{i:03d}_{k}.wav'
    if os.path.exists(p) or (LN and i not in LN) or i%PB!=PA: continue
    if n>=N: sys.exit()
    n+=1;t=time.time()
    w=m.generate(text=f"({note}){say(text)}",reference_wav_path=REF[who],cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=min(300,16+int(1.3*sum(c.isalpha() for c in text))))   # a line that babbles on is cut short instead of costing ten minutes
    sf.write(p+'.part',w,m.tts_model.sample_rate,format='WAV');os.replace(p+'.part',p)
    print(f'[v] {k} {i} {len(w)/m.tts_model.sample_rate:.1f}s in {time.time()-t:.0f}s',flush=True)
