"""bench.py LETTERS.npy OUT.json NAME=MODEL.pt ... : the trained models of this lecture on the same test as the counting models and networks of Lecture 19:
the next letter of each of the last 1,000,000 letters of the text. Windows of 128 letters move by 64, and only the last 64 letters of each window are scored,
so every scored letter sees at least 64 letters of context (the first 64 of the test see what comes before them in the text).
Kept: bits per letter, at word starts (after a space) and inside words."""
import json, math, sys, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
torch.set_num_threads(4); Z = np.load(sys.argv[1], mmap_mode='r'); M = 1_000_000; X = torch.from_numpy(np.array(Z[-M - 64:]).astype(np.int64)); O = {}
for a in sys.argv[3:]:
    name, path = a.split('='); S = torch.load(path); T = S['positions.weight'].shape[0]; d = S['embedding.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S if k.startswith('layers.'))
    f = GPT(38, T, d, 8 if d >= 256 else 4, L); f.load_state_dict(S); f.eval(); b, prev, nxt = [], [], []
    st = torch.arange(0, len(X) - T, T // 2); W = torch.stack([X[s:s + T + 1] for s in st.tolist()])
    with torch.no_grad():
        for w in W.split(64):
            e = F.cross_entropy(f(w[:, :-1]).transpose(1, 2), w[:, 1:], reduction='none')[:, T // 2:] / math.log(2); b.append(e); prev.append(w[:, T // 2:-1]); nxt.append(w[:, T // 2 + 1:])
    b, prev, nxt = torch.cat(b).flatten(), torch.cat(prev).flatten(), torch.cat(nxt).flatten(); s = prev == 0; i = (~s) & (nxt > 1)
    O[name] = dict(weights=sum(p.numel() for p in f.parameters()), bits=float(b.mean()), start=float(b[s].mean()), inside=float(b[i].mean()), letters=len(b)); print(name, O[name], flush=True)
json.dump(O, open(sys.argv[2], 'w'))
