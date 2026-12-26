"""trust.py OUT.json : how far to trust the line. 1. bootstrap: draw 24 rows from the 24 rows, with repetition, and fit again, many times. 2. a nebula outside the table, NGC 7619. 3. one point pulls the line."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from data import *
def line(x, y): dx, dy = x - x.mean(), y - y.mean(); w = (dx @ dy) / (dx @ dx); return w, y.mean() - w * x.mean()
N, rng = 20000, np.random.default_rng(7); n = len(r); S = []
for _ in range(N): i = rng.integers(0, n, n); S.append(line(r[i], v[i]))
S = np.array(S); w, b = line(r, v)
out = dict(N=N, w5=float(np.percentile(S[:, 0], 5)), w95=float(np.percentile(S[:, 0], 95)), up=float((S[:, 0] > 0).mean()), smallest=float(S[:, 0].min()), sample=S[:120].round(1).tolist(), bins=np.arange(150, 801, 25).tolist(), hist=np.histogram(S[:, 0], np.arange(150, 801, 25))[0].tolist())
out['ngc7619'] = dict(measured=3779, corrected=3910, r_K500=3910 / 500, r_line=(3779 - b) / w, other_way=7, times_farthest=3910 / 500 / r.max())
one = []                                                             # leave each nebula out in turn
for k in range(n): m = np.arange(n) != k; one.append((HUBBLE[k][0], line(r[m], v[m])[0] - w))
out['leave_one_out'] = [min(one, key=lambda t: t[1]), max(one, key=lambda t: t[1])]
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k not in ('sample', 'bins', 'hist')}, indent=1))
