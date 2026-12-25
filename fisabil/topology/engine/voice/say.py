# say.py LINES.json OUT 0,1,2 [3,5]  -> OUT/NNN_k.wav : records the lines (takes 0, 1, 2; only lines 3 and 5) with VoxCPM2 on the processor. VREF = folder with the reference voice N_ref.wav.
# env N (default 8) lines are spoken at the same time:
# the machine is limited by its memory speed, so a batch costs little more than one line. A finished line makes room for the next one.
import sys,os,json,time,re
import torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,*a,**k: f if f else (lambda g:g)
torch.set_num_threads(int(os.environ.get('TH','4')))
from voxcpm import VoxCPM
from voxcpm.modules.minicpm4.model import rotate_half
import soundfile as sf, math
import torch.nn.functional as F
N=int(os.environ.get('N','8'));LMAX=640
V=os.environ['VREF'];J=json.load(open(sys.argv[1]))['lines'];o=sys.argv[2];os.makedirs(o,exist_ok=True)
K=[int(x) for x in sys.argv[3].split(',')];only={int(x) for x in sys.argv[4].split(',')} if len(sys.argv)>4 else None
cap=lambda t:min(220,int(6.25*(len(re.sub('[^\u0621-\u064a]','',t))*.17+2.5)))
Q=[(k,i,who,tts,note) for k in K for i,who,tts,show,note in J if not(only and i not in only) and not os.path.exists(f'{o}/{i:03d}_{k}.wav')]
if not Q: print('nothing to do');sys.exit()
W=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False);m=W.tts_model
class Got(Exception): pass
def grab(*a,**k): raise Got(a,k)
m._inference=grab
for n_ in ('base_lm','residual_lm','feat_decoder','feat_encoder','audio_vae'): print(n_,round(sum(p.numel() for p in getattr(m,n_).parameters())/1e6),'M',next(getattr(m,n_).parameters()).dtype,flush=True)
FL=os.environ.get('FL','1')=='1'
DT=torch.float32 if FL else torch.bfloat16
if FL: m.float()
PT={}
def clock(k,t): PT[k]=PT.get(k,0)+time.time()-t
def cachefor(lm):
    c=lm.config;d=c.hidden_size//c.num_attention_heads if c.kv_channels is None else c.kv_channels
    return torch.zeros(2,c.num_hidden_layers,N,c.num_key_value_heads,LMAX,d,dtype=DT)
lmA,lmB=m.base_lm,m.residual_lm
for lm in (lmA,lmB): lm.kv_cache=None
CA,CB=cachefor(lmA),cachefor(lmB)
def step(lm,C,x,pos):                     # one new token for every line of the batch; pos = its place in each line
    n=x.size(0);L=int(pos.max())+1;ix=torch.arange(n);mask=(torch.arange(L)[None]<=pos[:,None])[:,None,None,:]
    if lm.rope_emb is not None: cos=lm.rope_emb.cos_cached[pos][:,None,None,:];sin=lm.rope_emb.sin_cached[pos][:,None,None,:]
    for j,ly in enumerate(lm.layers):
        a=ly.self_attn;r=x;h=ly.input_layernorm(x)
        q=a.q_proj(h).view(n,1,a.num_heads,a.head_dim).transpose(1,2);k=a.k_proj(h).view(n,1,a.num_key_value_heads,a.head_dim).transpose(1,2);v=a.v_proj(h).view(n,1,a.num_key_value_heads,a.head_dim).transpose(1,2)
        if lm.rope_emb is not None:
            dt=q.dtype;q=q.float();k=k.float();q=((q*cos)+(rotate_half(q)*sin)).to(dt);k=((k*cos)+(rotate_half(k)*sin)).to(dt)
        C[0,j,ix,:,pos]=k[:,:,0];C[1,j,ix,:,pos]=v[:,:,0]
        h=F.scaled_dot_product_attention(q.contiguous(),C[0,j,:n,:,:L].contiguous(),C[1,j,:n,:,:L].contiguous(),attn_mask=mask,enable_gqa=True)
        h=a.o_proj(h.transpose(1,2).reshape(n,-1));s=ly.scale_depth/math.sqrt(ly.num_hidden_layers) if ly.use_mup else 1.
        x=r+h*s if ly.use_mup else r+h;r=x;h=ly.mlp(ly.post_attention_layernorm(x));x=r+h*s if ly.use_mup else r+h
    return lm.norm(x)
@torch.inference_mode()
def prefill(job,b):
    k,i,who,tts,note=job
    try: list(W._generate(text=f"({note}){tts}",reference_wav_path=V+who+'_ref.wav',cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=cap(tts))) if hasattr(W,'_generate') else W.generate(text=f"({note}){tts}",reference_wav_path=V+who+'_ref.wav',cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=cap(tts))
    except Got as g: (text,tm,feat,fm),kw=g.args
    t0=time.time();tm=tm.to(DT);fm=fm.to(DT);feat=feat.to(DT)
    fe=m.enc_to_lm_proj(m.feat_encoder(feat.float() if FL else feat).to(DT));sc=m.config.lm_config.scale_emb if m.config.lm_config.use_mup else 1.
    e=tm.unsqueeze(-1)*(lmA.embed_tokens(text)*sc)+fm.unsqueeze(-1)*fe
    h,c=lmA(inputs_embeds=e,is_causal=True);L=h.size(1);assert L+kw['max_len']<LMAX,L
    for j,(x,y) in enumerate(c): CA[0,j,b,:,:L]=x[0];CA[1,j,b,:,:L]=y[0]
    h=m.fsq_layer(h)*fm.unsqueeze(-1)+h*tm.unsqueeze(-1)
    r,c=lmB(inputs_embeds=m.fusion_concat_proj(torch.cat((h,fm.unsqueeze(-1)*fe),-1)),is_causal=True)
    for j,(x,y) in enumerate(c): CB[0,j,b,:,:L]=x[0];CB[1,j,b,:,:L]=y[0]
    clock('prefill',t0);PT['tokens']=PT.get('tokens',0)+L
    return dict(job=job,pos=L,h=h[0,-1],r=r[0,-1],cond=feat[0,-1],out=[],max=kw['max_len'],min=kw['min_len'],t=time.time())
def finish(s):
    k,i,*_=s['job'];z=torch.stack(s['out'])                                        # t p d
    w=m.audio_vae.decode(z.reshape(1,-1,z.size(-1)).transpose(1,2).to(torch.float32)).squeeze().float().cpu().numpy();p=f'{o}/{i:03d}_{k}.wav'
    sf.write(p+'.part',w,m.sample_rate,format='WAV');os.replace(p+'.part',p);print(k,i,round(len(w)/m.sample_rate,1),round(time.time()-s['t']),'all',round(time.time()-T0),flush=True)
@torch.inference_mode()
def run():
    S=[];q=list(Q);torch.manual_seed(1000*K[0]+Q[0][1])
    while q or S:
        while q and len(S)<N: S.append(prefill(q.pop(0),len(S)))
        h=torch.stack([s['h'] for s in S]);r=torch.stack([s['r'] for s in S]);cond=torch.stack([s['cond'] for s in S])
        t0=time.time();mu=torch.cat((m.lm_to_dit_proj(h),m.res_to_dit_proj(r)),-1);cd=cond.transpose(1,2).contiguous();p=m.feat_decoder(mu=mu.float() if FL else mu,patch_size=m.patch_size,cond=cd.float() if FL else cd,n_timesteps=10,cfg_value=2.0).transpose(1,2).to(DT);clock('dit',t0)
        stop=m.stop_head(m.stop_actn(m.stop_proj(h))).argmax(-1).tolist();t0=time.time();e=m.enc_to_lm_proj(m.feat_encoder(p.unsqueeze(1).float() if FL else p.unsqueeze(1)).to(DT))[:,0];clock('enc',t0);t0=time.time()
        pos=torch.tensor([s['pos'] for s in S]);h=m.fsq_layer(step(lmA,CA,e,pos));r=step(lmB,CB,m.fusion_concat_proj(torch.cat((h,e),-1)),pos);clock('lm',t0)
        for b,s in enumerate(S): s['out'].append(p[b]);s['cond']=p[b];s['h']=h[b];s['r']=r[b];s['pos']+=1
        for b in range(len(S)-1,-1,-1):
            s=S[b];n=len(s['out'])
            if (n-1>s['min'] and stop[b]==1) or n>=s['max']:
                finish(s);l=len(S)-1
                if b!=l: CA[:,:,b]=CA[:,:,l];CB[:,:,b]=CB[:,:,l];S[b]=S[l]
                S.pop()
T0=time.time();run();print('done',round(time.time()-T0),{k:round(v) for k,v in PT.items()})
