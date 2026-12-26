"""hand.py OUT.json : the small examples of the lecture, whole numbers only: (1) three examples solved by hand on the board, (2) the lamp on the stairs ("or" that excludes both), where the rule goes round for ever, (3) three neurons that solve the lamp."""
import itertools, json, sys, numpy as np


def run(P, y, n=60):
    w = np.zeros(3, int); H = []; still = 0
    for t in range(n):
        i = t % len(y); x = np.array([*P[i], 1]); s = int(w @ x); a = 1 if s > 0 else -1
        if a != y[i]: w = w + y[i] * x; still = 0
        else: still += 1
        H.append((i, s, a, int(a != y[i]), *w.tolist(), int(sum((1 if w @ [*q, 1] > 0 else -1) != v for q, v in zip(P, y)))))
        if still >= len(y): break
    return H


if __name__ == '__main__':
    G = list(itertools.product(range(4), repeat=2)); best = []
    for P in itertools.permutations(G, 3):
        y = [1, -1, 1]; H = run(P, y); M = sum(h[3] for h in H); c = [h[7] for h in H if h[3]]
        if H[-1][3] == 0 and len(H) < 60 and M in (3, 4) and any(q > p for p, q in zip(c, c[1:])) and len({abs(v) for h in H for v in h[4:7]}) <= 4: best.append((len(H), sum(abs(v) for h in H for v in h[4:7]), P, H))
    best.sort(key=lambda b: b[:2]); best = [b[1:] for b in best]
    for b in best[:6]: print(b[1], [(h[0] + 1, 's', h[1], 'WRONG' if h[3] else 'ok', h[4:7], 'wrong now', h[7]) for h in b[2]])
    X = [(0, 0), (1, 0), (0, 1), (1, 1)]; yx = [-1, 1, 1, -1]; H = run(X, yx, 60); W = [tuple(h[4:7]) for h in H]; ends = W[3::4]; k = next(j for i in range(len(ends)) for j in range(i + 1, len(ends)) if ends[i] == ends[j]); print('lamp: weights after each round', ends[:k + 1], 'corrections in 60 looks', sum(h[3] for h in H), 'fewest wrong', min(h[7] for h in H))
    f = lambda s: 1 if s > 0 else -1
    for (a, b), v in zip(X, yx): h1, h2 = f(2 * a + 2 * b - 1), f(2 * a + 2 * b - 3); o = f(h1 - h2 - 1); print((a, b), 'h1', h1, 'h2', h2, 'out', o, 'ok' if o == v else 'WRONG')
    json.dump(dict(P=best[0][1], H=best[0][2], lamp=H), open(sys.argv[1], 'w'), default=int)
