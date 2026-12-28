"""theory.py OUT.json : the formulas of Lecture 29 checked without any network.
1. forget : a swap of two cups drawn at random multiplies what we know about the place of the ball (chance above random guessing) by 1/2.
2. round  : a chain of k steps, every step wrong with chance e (to one of the 4 other cups). Among the chains whose LAST place is right, a step is wrong with chance
            e' = e (1 - lam^(k-1)) / (1 + 4 lam^k),  lam = 1 - 5e/4.   Checked by summing over all histories (transfer matrices), step by step, and by 400 000 drawn chains.
3. joins  : how many different rearrangements can m swaps make (the table that a layer needs to join two halves)?
   traces : a b a^-1 b^-1 (do a, do b, undo a, undo b) is what is left when the order matters. All such traces of all n! rearrangements, then the traces of these, and so on:
            for 4 cups the sets shrink to 1 (a solvable group), for 5 cups they stay at 60 (Barrington 1989 needs exactly this).
4. tree   : the example of the board: the most probable path does not lead to the most probable answer.
5. votes  : exact chance that the right cup wins among n votes, all counts written out (n <= 9), against 400 000 drawn votes."""
import itertools, json, sys
import numpy as np
from cups import PAIRS, MOVE, follow, questions
import torch
R = {}; M = MOVE.numpy()
T = np.zeros((5, 5));                                                                 # 1. the average swap as a matrix: from cup p to cup M[s, p]
for s in range(10): T[M[s], np.arange(5)] += .1
v = np.array([1, 0, 0, 0, 0.]); R['forget'] = [float((np.linalg.matrix_power(T, t) @ v)[0]) for t in range(9)]; R['forget_rule'] = [.2 + .8 * .5 ** t for t in range(9)]
R['forget_error'] = float(max(abs(a - b) for a, b in zip(R['forget'], R['forget_rule'])))


def rule(e, k): lam = 1 - 1.25 * e; return e * (1 - lam ** (k - 1)) / (1 + 4 * lam ** k)


def exact(e, k):                                                                      # 2. the offset from the truth, 0..4; a right step keeps it, a wrong step moves it to one of the 4 others
    A, W = (1 - e) * np.eye(5), e * (np.ones((5, 5)) - np.eye(5)) / 4; S = A + W; end = np.linalg.matrix_power(S, k)[0, 0]
    return np.mean([(np.linalg.matrix_power(S, k - 1 - j) @ W @ np.linalg.matrix_power(S, j))[0, 0] / end for j in range(k)]), end, (1 - e) ** k


err = 0; rows = []
for k in (2, 4, 8, 16, 32):
    for e in (.4, .2, .1, .05, .01): a, end, clean = exact(e, k); err = max(err, abs(a - rule(e, k)), abs(end - (.2 + .8 * (1 - 1.25 * e) ** k))); rows.append(dict(k=k, e=e, rule=rule(e, k), right=end, clean=clean, clean_kept=clean / end))
R['round'] = rows; R['round_error'] = float(err); g = torch.Generator().manual_seed(3); mc = []
for k, e in ((8, .2), (32, .2), (8, .05)):
    p0, S, P = questions(400000, k, g); A = follow(p0, S, e, g); ok = A[:, -1] == P[:, -1]; prev = torch.cat([p0[:, None], A[:, :-1]], 1); w = MOVE[S, prev] != A; mc.append(dict(k=k, e=e, drawn=float(w[ok].float().mean()), rule=rule(e, k)))
R['round_drawn'] = mc
seen = {tuple(range(5))}; R['joins'] = []                                             # 3. all rearrangements after exactly m swaps
for m in range(1, 7): seen = {tuple(M[s][list(q)]) for q in seen for s in range(10)}; R['joins'].append(len(seen))


def traces(n):
    G = set(itertools.permutations(range(n))); mul = lambda a, b: tuple(b[i] for i in a); inv = lambda a: tuple(sorted(range(n), key=a.__getitem__)); out = [len(G)]
    for _ in range(3): V = {a: inv(a) for a in G}; G = {mul(mul(a, b), mul(V[a], V[b])) for a in G for b in G}; out.append(len(G))
    return out


R['traces'] = {n: traces(n) for n in (3, 4, 5)}
paths = [(.4, 5), (.3, 7), (.3, 7)]; R['tree'] = dict(paths=paths, most_probable_path=max(paths)[1], answers={a: sum(p for p, b in paths if b == a) for a in (5, 7)})    # 4.


def plural(q, n):                                                                     # 5. exact: all ways to share n votes among 5 cups
    from math import factorial as F
    p = [q] + [(1 - q) / 4] * 4; tot = 0
    for c in itertools.product(range(n + 1), repeat=4):
        z = n - sum(c)
        if z < 0: continue
        C = (z,) + c; top = max(C)
        if z == top: tot += F(n) / np.prod([float(F(i)) for i in C]) * np.prod([a ** b for a, b in zip(p, C)]) / C.count(top)
    return tot


q = .2 + .8 * .75 ** 8; h = np.random.default_rng(1); R['votes'] = []
for n in (1, 3, 5, 9): D = h.multinomial(n, [q] + [(1 - q) / 4] * 4, 400000); R['votes'].append(dict(n=n, exact=float(plural(q, n)), drawn=float(((D + h.random(D.shape) * .5).argmax(1) == 0).mean())))
json.dump(R, open(sys.argv[1], 'w')); print('forget', R['forget_error'], '| round', R['round_error'], mc, '| joins', R['joins'], '| traces', R['traces'], '| votes', R['votes']); print([(r['k'], r['e'], round(r['rule'], 4), round(r['clean_kept'], 3)) for r in rows])
