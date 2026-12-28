"""count.py OUT.json : the weights of the real GPT-2 (small, 2019) and GPT-3 (2020), counted matrix by matrix from the sizes in their papers; and the same number from our own code."""
import json, sys, torch
from gpt import GPT
def parts(V, T, d, L): return dict(embedding=V * d, positions=T * d, attention=L * 4 * (d * d + d), feed_forward=L * (8 * d * d + 5 * d), norm=(2 * L + 1) * 2 * d)
R = {}
for n, a in dict(gpt2=(50257, 1024, 768, 12), gpt2xl=(50257, 1024, 1600, 48), gpt3=(50257, 2048, 12288, 96)).items(): p = parts(*a); R[n] = dict(p, all=sum(p.values()), size=a, short=12 * a[3] * a[2] ** 2)
with torch.device('meta'): R['code'] = {n: sum(p.numel() for p in GPT(a[0], a[1], a[2], h, a[3]).parameters()) for n, a, h in (('gpt2', R['gpt2']['size'], 12), ('gpt3', R['gpt3']['size'], 96), ('ours', (38, 64, 128, 4), 4))}
assert R['code']['gpt2'] == R['gpt2']['all'] and R['code']['gpt3'] == R['gpt3']['all']; json.dump(R, open(sys.argv[1], 'w'), indent=1); print(json.dumps(R))
