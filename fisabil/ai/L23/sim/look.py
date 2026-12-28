"""look.py LETTERS.npy CHEAT.json OUT.json : the trained network with the causal mask, examined.
cause : change one letter (index 30, counted from 0) and measure the change of the scores at every position, with the mask and without it (the same weights, mask off).
layers: the probabilities computed from the vector after every layer (logit lens): mean surprise in bits on new text; and the most probable letters for a few phrases.
stored: generating with stored keys and values gives the same scores; the number of vectors computed in every layer, and the time."""
import json, math, sys, time, numpy as np, torch
from gpt import GPT
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; C = json.load(open(sys.argv[2])); Z = np.load(sys.argv[1], mmap_mode='r'); r = np.random.default_rng(11); T = C['T']; torch.manual_seed(0); torch.set_num_threads(2)
net = lambda mask: (lambda f: (f.load_state_dict(torch.load(sys.argv[2].replace('.json', '.pt'))), f.eval())[1])(GPT(C['V'], T, C['d'], 4, C['L'], mask)); f, u = net(True), net(False)
x = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in r.integers(len(Z) - 2_000_000, len(Z) - T - 1, 1000)]).astype(np.int64)); O = {}
with torch.no_grad():
    a = x[:200, :T]; b = a.clone(); b[:, 30] = (b[:, 30] + 1 + torch.randint(36, (200,))) % 38; m = lambda f: (f(a) - f(b)).abs().amax(2)
    O['cause'] = dict(place=30, mask=m(f).mean(0).tolist(), open=m(u).mean(0).tolist(), past=float(m(f)[:, :30].max()))
    H = f(x[:, :-1], every=True); O['layers'] = [float(torch.nn.functional.cross_entropy(h.transpose(1, 2), x[:, 1:])) / math.log(2) for h in H]
    O['say'] = {}
    for t in ('كانت المدينة جميل', 'ولد في القاهر', 'جمهورية مصر العربي', 'في القرن التاسع عش', 'الولايات المتحد'):
        p = torch.tensor([[ABC.index(c) for c in t]]); O['say'][t] = [[(ABC[int(i)], round(float(v), 2)) for v, i in zip(*torch.softmax(h[0, -1], 0).topk(3))] for h in f(p, every=True)]
    big = GPT(38, 512, 128, 4, 4); big.eval(); O['stored'] = []
    for n in (64, 128, 256, 512):
        s = torch.randint(38, (1, n)); t = time.time()
        for i in range(1, n + 1): y = big(s[:, :i])[:, -1]
        t1 = time.time() - t; t = time.time(); old = None; Y = []
        E = [(torch.zeros(1, 4, 0, 32),) * 2] * 4; old = E
        for i in range(n): z, old = big(s[:, i:i + 1], old=old); Y.append(z)
        t2 = time.time() - t; O['stored'].append(dict(n=n, again=t1, stored=t2, vectors=[n * (n + 1) // 2, n], error=float((torch.cat(Y, 1) - big(s)).abs().max())))
    S = torch.randn(6, 6); w = torch.softmax(S, 1).tril(); O['wrong'] = w.sum(1).tolist()       # a mask after the softmax: the weights of a row no longer add up to 1
json.dump(O, open(sys.argv[3], 'w')); print(json.dumps(O, ensure_ascii=False))
