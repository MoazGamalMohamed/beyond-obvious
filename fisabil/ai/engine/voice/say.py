"""say.py LINES.json OUT TAKES [IDS] : records lines with VoxCPM2 -> OUT/NNN_k.wav (48 kHz).

LINES.json = {"lines": [[id, voice, vowelled text, shown text, manner], ...]}; TAKES = 0,1,2 ...; IDS = 3,5 records only these lines.
Many lines are spoken at the same time (N): the processor is limited by its memory and a graphics card by its overhead, so a batch costs little
more than one line. A finished line makes room for the next one.
  VREF  folder with the reference voice N_ref.wav and its vowelled text N_ref.txt
  MODE  ref  = the voice is cloned from the reference (default)
        cont = the line continues the reference: the model hears the narrator speak until the moment the line begins, so the colour of the voice stays
  NOTE  replaces the manner of speaking of every line ("" = none); in MODE cont there is none
  DEV   cpu (default) or cuda:0;  N = 8 lines at a time;  TH = threads
  HALF  1 = numbers of 16 bits: half the memory, for computers without a graphics card
  STOP  after so many seconds no new line is begun (the takes come round by round, so every line then has a few takes less)
"""
import json, math, os, re, sys, time
import torch
if not hasattr(torch.jit, 'script'): torch.jit.script = lambda f=None, *a, **k: f if f else (lambda g: g)
torch.set_num_threads(int(os.environ.get('TH', '4')))
import soundfile as sf, torch.nn.functional as F
from voxcpm import VoxCPM
from voxcpm.modules.minicpm4.model import rotate_half

DEV = torch.device(os.environ.get('DEV', 'cpu')); V = os.environ['VREF']; CONT = os.environ.get('MODE', 'ref') == 'cont'; N, LMAX = int(os.environ.get('N', '8')), int(os.environ.get('LMAX', '1024')); NOTE = os.environ.get('NOTE'); END = float(os.environ.get('STOP', 'inf'))
J = json.load(open(sys.argv[1]))['lines']; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True); K = [int(x) for x in sys.argv[3].split(',')]; only = {int(x) for x in sys.argv[4].split(',')} if len(sys.argv) > 4 else None
cap = lambda t: min(220, int(6.25 * (len(re.sub('[^\u0621-\u064a]', '', t)) * .17 + len(re.sub('[^A-Za-z]', '', t)) * .1 + 2.5)))       # longest answer: 6.25 steps a second (English names count too: a long one was cut)
Q = [(k, i, who, tts, note if NOTE is None else NOTE) for k in K for i, who, tts, show, note in J if not (only and i not in only) and not os.path.exists(f'{OUT}/{i:03d}_{k}.wav')]
if not Q: print('nothing to do'); sys.exit()
W = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device=str(DEV)); m = W.tts_model; DT = torch.bfloat16 if os.environ.get('HALF') else torch.float32; m = m if os.environ.get('HALF') else m.float()
PATCH = m.patch_size * m._decode_chunk_size; TEXT = {}


class Got(Exception): pass


def grab(*a, **k): raise Got(a, k)


m._inference = grab; lmA, lmB = m.base_lm, m.residual_lm; T0 = time.time()


def cachefor(lm):
    c = lm.config; d = c.hidden_size // c.num_attention_heads if c.kv_channels is None else c.kv_channels
    return torch.zeros(2, c.num_hidden_layers, N, c.num_key_value_heads, LMAX, d, dtype=DT, device=DEV)


for lm in (lmA, lmB): lm.kv_cache = None
CA, CB = cachefor(lmA), cachefor(lmB)


def step(lm, C, x, pos):
    """One new token for every line of the batch; pos = its place in each line."""
    n = x.size(0); L = int(pos.max()) + 1; ix = torch.arange(n, device=DEV); mask = (torch.arange(L, device=DEV)[None] <= pos[:, None])[:, None, None, :]
    if lm.rope_emb is not None: cos = lm.rope_emb.cos_cached[pos][:, None, None, :]; sin = lm.rope_emb.sin_cached[pos][:, None, None, :]
    for j, ly in enumerate(lm.layers):
        a = ly.self_attn; r = x; h = ly.input_layernorm(x)
        q = a.q_proj(h).view(n, 1, a.num_heads, a.head_dim).transpose(1, 2); k = a.k_proj(h).view(n, 1, a.num_key_value_heads, a.head_dim).transpose(1, 2); v = a.v_proj(h).view(n, 1, a.num_key_value_heads, a.head_dim).transpose(1, 2)
        if lm.rope_emb is not None: q = q * cos + rotate_half(q) * sin; k = k * cos + rotate_half(k) * sin
        C[0, j, ix, :, pos] = k[:, :, 0].to(DT); C[1, j, ix, :, pos] = v[:, :, 0]
        h = F.scaled_dot_product_attention(q.to(DT).contiguous(), C[0, j, :n, :, :L].contiguous(), C[1, j, :n, :, :L].contiguous(), attn_mask=mask, enable_gqa=True)
        h = a.o_proj(h.transpose(1, 2).reshape(n, -1)); s = ly.scale_depth / math.sqrt(ly.num_hidden_layers) if ly.use_mup else 1.
        x = r + h * s; r = x; x = r + ly.mlp(ly.post_attention_layernorm(x)) * s
    return lm.norm(x)


@torch.inference_mode()
def prefill(job, b):
    """The model reads reference, text and (MODE cont) the end of the spoken reference; its memory goes to row b."""
    k, i, who, tts, note = job; ref = f'{V}/{who}_ref.wav'; kw = dict(reference_wav_path=ref, cfg_value=2.0, inference_timesteps=10, normalize=False, max_len=cap(tts))
    if CONT:
        if who not in TEXT: TEXT[who] = open(f'{V}/{who}_ref.txt', encoding='utf-8').read().strip() + ' '
        kw.update(prompt_wav_path=ref, prompt_text=TEXT[who]); text = tts
    else: text = f'({note}){tts}' if note else tts
    try: list(W._generate(text=text, **kw)) if hasattr(W, '_generate') else W.generate(text=text, **kw)
    except Got as g: (text, tm, feat, fm), kw = g.args
    tm, fm, feat = tm.to(DT), fm.to(DT), feat.to(DT); fe = m.enc_to_lm_proj(m.feat_encoder(feat)); sc = m.config.lm_config.scale_emb if m.config.lm_config.use_mup else 1.
    e = tm.unsqueeze(-1) * (lmA.embed_tokens(text) * sc) + fm.unsqueeze(-1) * fe; h, c = lmA(inputs_embeds=e, is_causal=True); L = h.size(1); assert L + kw['max_len'] < LMAX, L
    for j, (x, y) in enumerate(c): CA[0, j, b, :, :L] = x[0]; CA[1, j, b, :, :L] = y[0]
    h = m.fsq_layer(h) * fm.unsqueeze(-1) + h * tm.unsqueeze(-1); r, c = lmB(inputs_embeds=m.fusion_concat_proj(torch.cat((h, fm.unsqueeze(-1) * fe), -1)), is_causal=True)
    for j, (x, y) in enumerate(c): CB[0, j, b, :, :L] = x[0]; CB[1, j, b, :, :L] = y[0]
    ctx = [feat[0, j] for j in fm[0].nonzero()[-3:, 0]] if CONT else []                                             # the last spoken steps: the decoder starts from them, and they are cut off again
    return dict(job=job, pos=L, h=h[0, -1], r=r[0, -1], cond=feat[0, -1], out=list(ctx), ctx=len(ctx), max=kw['max_len'], min=kw['min_len'], t=time.time())


def finish(s):
    k, i, *_ = s['job']; z = torch.stack(s['out']); w = m.audio_vae.decode(z.reshape(1, -1, z.size(-1)).transpose(1, 2).float()).squeeze().float().cpu().numpy()[s['ctx'] * PATCH:]; p = f'{OUT}/{i:03d}_{k}.wav'
    sf.write(p + '.part', w, m.sample_rate, format='WAV'); os.replace(p + '.part', p); print(k, i, round(len(w) / m.sample_rate, 1), round(time.time() - s['t']), 'all', round(time.time() - T0), flush=True)


@torch.inference_mode()
def run():
    S = []; q = list(Q); torch.manual_seed(1000 * K[0] + Q[0][1])
    while S or (q and time.time() - T0 < END):
        while q and len(S) < N and time.time() - T0 < END: S.append(prefill(q.pop(0), len(S)))
        h, r, cond = (torch.stack([s[a] for s in S]) for a in ('h', 'r', 'cond')); mu = torch.cat((m.lm_to_dit_proj(h), m.res_to_dit_proj(r)), -1)
        p = m.feat_decoder(mu=mu, patch_size=m.patch_size, cond=cond.transpose(1, 2).contiguous(), n_timesteps=10, cfg_value=2.0).transpose(1, 2).to(DT); stop = m.stop_head(m.stop_actn(m.stop_proj(h))).argmax(-1).tolist()
        e = m.enc_to_lm_proj(m.feat_encoder(p.unsqueeze(1)))[:, 0]; pos = torch.tensor([s['pos'] for s in S], device=DEV); h = m.fsq_layer(step(lmA, CA, e, pos)); r = step(lmB, CB, m.fusion_concat_proj(torch.cat((h, e), -1)), pos)
        for b, s in enumerate(S): s['out'].append(p[b]); s['cond'] = p[b]; s['h'] = h[b]; s['r'] = r[b]; s['pos'] += 1
        for b in range(len(S) - 1, -1, -1):
            s = S[b]; n = len(s['out']) - s['ctx']
            if (n - 1 > s['min'] and stop[b] == 1) or n >= s['max']:
                finish(s); l = len(S) - 1
                if b != l: CA[:, :, b] = CA[:, :, l]; CB[:, :, b] = CB[:, :, l]; S[b] = S[l]
                S.pop()


run(); print('done', round(time.time() - T0), 's')
