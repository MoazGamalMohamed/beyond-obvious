"""gop.py : stricter pronunciation check. For every written sound of a line it asks two phoneme recognisers how much better
the written sound explains the voice than ANY other sound in its place (or none, or an extra one). Margin < 0 = the ear prefers something else.
    [LINES=full.json] python gop.py OUT.json file.wav:LINE [file.wav:LINE ...]
"""
import json, os, sys, hashlib
import numpy as np, torch, soundfile as sf, librosa
sys.path.insert(0, os.environ.get('HOWPUZZLE', os.path.dirname(os.path.abspath(__file__))))  # folder with ear.py (from fisabil/howpuzzle)
import ear
torch.set_num_threads(int(os.environ.get('TH', '2')))
from transformers import Wav2Vec2BertForCTC, Wav2Vec2BertProcessor, Wav2Vec2ForCTC, Wav2Vec2Processor
EARDEV = os.environ.get('EARDEV', 'cpu')   # cuda:0 = the recognisers run on a graphics card
SKIP = ("|", "[UNK]", "[PAD]", "<s>", "</s>", "sil")

class Ear:
    def __init__(s, k):
        s.k = k; s._m = None   # the model is only loaded when a sound has not been heard before (EMC = folder of heard sounds)
        if k == 0: s.p = Wav2Vec2BertProcessor.from_pretrained(ear.REPO); s.f = s.p.feature_extractor
        else: s.p = Wav2Vec2Processor.from_pretrained(ear.REPO2); s.f = s.p
        voc = s.p.tokenizer.get_vocab(); ph = sorted({ear.fold(t) for t in voc if t not in SKIP}); s.ph = ph; s.ix = {t: i + 1 for i, t in enumerate(ph)}
        s.map = torch.zeros(max(voc.values()) + 1, dtype=torch.long)
        for t, i in voc.items(): s.map[i] = 0 if t in SKIP else s.ix[ear.fold(t)]
    @property
    def m(s):
        if s._m is None: s._m = (Wav2Vec2BertForCTC.from_pretrained(ear.REPO) if s.k == 0 else Wav2Vec2ForCTC.from_pretrained(ear.REPO2)).eval().to(EARDEV)
        return s._m
    def emit(s, a):
        d = os.environ.get('EMC', '/tmp/emc'); os.makedirs(d, exist_ok=True); f = f"{d}/{s.k}_{hashlib.md5(np.ascontiguousarray(a, dtype='float32').tobytes()).hexdigest()}.npy"
        if os.path.exists(f): return torch.from_numpy(np.load(f))
        E = s.emit0(a); np.save(f + f'.{os.getpid()}.npy', E.numpy()); os.replace(f + f'.{os.getpid()}.npy', f); return E
    def emit0(s, a):
        with torch.no_grad(): lg = s.m(**{k: v.to(EARDEV) for k, v in s.f(a, sampling_rate=16000, return_tensors='pt').items()}).logits[0].float().cpu()
        pr = lg.softmax(-1)[:, :len(s.map)]; out = torch.zeros(len(pr), len(s.ph) + 1).index_add_(1, s.map[:pr.shape[1]], pr); return (out + 1e-8).log()
    def ll(s, E, seqs):
        n = len(seqs); L = torch.tensor([len(q) for q in seqs]); T = len(E); pad = torch.zeros(n, max(L), dtype=torch.long)
        for i, q in enumerate(seqs): pad[i, :len(q)] = torch.tensor(q)
        return -torch.nn.functional.ctc_loss(E[:, None].expand(T, n, E.shape[1]), pad, torch.full((n,), T), L, blank=0, reduction='none', zero_infinity=True)

def fam(p): b = ear.base(p)[0]; return b
def score(e, E, exp):
    """margin per sound + the alternative the ear likes best; length/doubling only differences are reported apart"""
    q = [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in exp]; seqs = [q]; tag = [None]
    for i, p in enumerate(exp):
        for t, j in e.ix.items():
            if j != q[i]: seqs.append(q[:i] + [j] + q[i + 1:]); tag.append((i, t, fam(t) == fam(p)))
        seqs.append(q[:i] + q[i + 1:]); tag.append((i, '-', False))
        for t, j in e.ix.items():
            if j != q[i] and (i + 1 >= len(q) or j != q[i + 1]): seqs.append(q[:i + 1] + [j] + q[i + 1:]); tag.append((i, '+' + t, fam(t) == fam(p)))
    L = torch.cat([s_ for s_ in (e.ll(E, seqs[k:k + 1500]) for k in range(0, len(seqs), 1500))]).numpy(); c = L[0]; m = [(1e9, '')] * len(exp); mq = [(1e9, '')] * len(exp)
    for (i, t, same), v in zip(tag[1:], L[1:]):
        d = c - v
        if same: mq[i] = min(mq[i], (d, t))
        else: m[i] = min(m[i], (d, t))
    return m, mq

if __name__ == '__main__':
    J = {l[0]: l for l in json.load(open(os.environ.get('LINES', 'full.json')))['lines']}; out = sys.argv[1]; ears = [Ear(0), Ear(1)]; R = json.load(open(out)) if os.path.exists(out) else {}
    for a in sys.argv[2:]:
        w, i = a.rsplit(':', 1); i = int(i)
        if a in R: continue
        y, sr = sf.read(w, dtype='float32'); y = y if y.ndim == 1 else y.mean(1); y = librosa.resample(y, orig_sr=sr, target_sr=16000) if sr != 16000 else y
        W = ear.g2p_line(J[i][2]); exp = [p for _, ph in W if ph for p in ph]; own = [k for k, (_, ph) in enumerate(W) if ph for p in ph]; r = []
        for e in ears: r.append(score(e, e.emit(y), exp))
        rows = [[W[own[k]][0], exp[k]] + [[round(float(r[n][z][k][0]), 2), r[n][z][k][1]] for n in (0, 1) for z in (0, 1)] for k in range(len(exp))]; R[a] = rows; json.dump(R, open(out, 'w'), ensure_ascii=False)
        s = sorted(((x[2][0] + x[4][0]) / 2, x[0], x[1], x[2], x[4]) for x in rows)[:4]; print(a, ' | '.join(f'{v:.1f} {wd} {p}->{x[1]}/{y_[1]}' for v, wd, p, x, y_ in s), flush=True)
