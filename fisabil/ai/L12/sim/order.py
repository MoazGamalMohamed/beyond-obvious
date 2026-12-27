"""order.py OUT.json : one row times K square tables of width n. From the left (from the loss) or from the right (from the parameters): the same answer, counted multiplications and measured time."""
import json, sys, time
import numpy as np
R = []; K = 10
for n in (10, 30, 100, 300, 1000):
    q = np.random.default_rng(n); T = [q.normal(size=(n, n)) / n ** .5 for _ in range(K)]; r = q.normal(size=(1, n)); reps = max(1, 2000 // n)
    t0 = time.perf_counter()
    for _ in range(reps * 5):
        a = r
        for M in T: a = a @ M
    t1 = time.perf_counter()
    for _ in range(max(1, reps // 20)):
        P = T[-1]
        for M in T[-2::-1]: P = M @ P
        c = r @ P
    t2 = time.perf_counter(); R.append(dict(n=n, left=K * n * n, right=(K - 1) * n ** 3 + n * n, t_left=(t1 - t0) / (reps * 5), t_right=(t2 - t1) / max(1, reps // 20), same=float(np.abs(a - c).max() / np.abs(a).max()))); print(R[-1], flush=True)
json.dump(R, open(sys.argv[1], 'w'))
