# say.py lines.json OUT takes(0,1,2) [only 3,5]  -> OUT/NNN_k.wav  (one model load)
import sys,os,json,time
import torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,*a,**k: f if f else (lambda g:g)
torch.set_num_threads(int(os.environ.get('TH','4')))
from voxcpm import VoxCPM
import soundfile as sf
V=os.environ.get('VREF','/home/user/anim/voice/'); J=json.load(open(sys.argv[1]))['lines'];o=sys.argv[2];os.makedirs(o,exist_ok=True);K=[int(x) for x in sys.argv[3].split(',')];only={int(x) for x in sys.argv[4].split(',')} if len(sys.argv)>4 else None
import re
cap=lambda t:min(220,int(6.25*(len(re.sub('[^\u0621-\u064a]','',t))*.17+2.5)))   # stops the endless talking after a line early (leakfix.sh cuts what is left)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False)
for k in K:
  for i,who,tts,show,note in J:
    p=f'{o}/{i:03d}_{k}.wav'
    if os.path.exists(p) or (only and i not in only): continue
    t=time.time();torch.manual_seed(1000*k+i);w=m.generate(text=f"({note}){tts}",reference_wav_path=V+who+'_ref.wav',cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=cap(tts))
    sf.write(p+'.part',w,m.tts_model.sample_rate,format='WAV');os.replace(p+'.part',p);print(k,i,round(len(w)/m.tts_model.sample_rate,1),round(time.time()-t),flush=True)
