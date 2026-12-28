"""checks.py LETTERS.npy OUT.json RESULTS_DIR : every number of the lecture that is not read off a training, checked by a second way.
start : the loss of a model with random weights. With scores s_j that are small, -log2 p_y = log2 V + (log sum_j e^{s_j} - log V - s_y)/ln 2
        ~ log2 V + (mean_j s_j - s_y + var_j(s)/2)/ln 2 (second order of the exponential); on average over y the first difference is 0, so the excess is var/(2 ln 2).
count : letters seen = steps x batch x letters; part of the text; passes of the little training over its million letters
cost  : C = 6 N D (forward 2 N D, backward 4 N D, Kaplan et al. 2020) for the big training, and the time GPT-3 (N = 1.75e11, D = 3e11) would need at the same speed
copy  : chance of a correct random choice in the copy test = 1/36 (the 24 letters are drawn from the 36 letters, never space or full stop)
ladder: first measured step at which the test loss is below each counting model (tables.json); bench: the same models on the test of Lecture 19 (bench.json)"""
import json, math, sys, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
torch.manual_seed(0); Z = np.load(sys.argv[1], mmap_mode='r'); R = sys.argv[3]; O = {}; V, T = 38, 128
x = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in np.random.default_rng(7).integers(len(Z) - 3_000_000, len(Z) - T - 1, 200)]).astype(np.int64))
f = GPT(V, T, 256, 8, 6); f.eval()
with torch.no_grad(): s = f(x[:, :-1])
real = float(F.cross_entropy(s.transpose(1, 2), x[:, 1:]) / math.log(2)); var = float(s.var(2, unbiased=False).mean())
O['start'] = dict(log2V=math.log2(V), predicted=math.log2(V) + var / (2 * math.log(2)), real=real, var=var)
big = json.load(open(f'{R}/big.json')); little = json.load(open(f'{R}/little.json'))
D = big['steps'] * big['batch'] * T; O['count'] = dict(seen=D, part=D / big['data'], little_passes=little['steps'] * little['batch'] * T / little['data'], letters=len(Z), exam=3_000_000)
O['cost'] = dict(N=big['weights'], D=D, C=6 * big['weights'] * D, seconds=big['seconds'], gpt3_years=6 * 1.75e11 * 3e11 / (6 * big['weights'] * D / big['seconds']) / (365.25 * 86400))
O['copy'] = dict(chance=1 / 36, big=big['log'][-1]['copy'], ratio=big['log'][-1]['copy'] * 36)
tab = json.load(open(f'{R}/tables.json')); O['ladder'] = [dict(k=t['k'], bits=t['bits'], step=next((u['step'] for u in big['log'] if u['val'] < t['bits']), None)) for t in tab]
m = min(little['log'], key=lambda u: u['val']); O['little'] = dict(best_step=m['step'], best_val=m['val'], end_val=little['log'][-1]['val'], end_train=little['log'][-1]['train'])
print(json.dumps(O, indent=1)); json.dump(O, open(sys.argv[2], 'w'))
