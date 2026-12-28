"""draft.py LETTERS.npy OUT.json : speculative decoding with the models of Lecture 24. The big model (4.8 million weights) is the writer p;
the small one (0.11 million) or the middle one (0.81 million) is the draft q: it writes gamma letters, and the big model checks all of them in ONE pass:
a draft letter x is kept with chance min(1, p(x)/q(x)); at the first refusal a letter is drawn from max(0, p - q), normalised, and the round ends;
if all gamma are kept, the same pass gives one more letter from p.
Measured, each against its formula:
  overlap  : sum_x min(p, q) = 1 - (total variation distance) on the test text, and on the drafts of real runs
  kept     : the share of draft letters kept in real runs                   against the mean overlap at the same positions
  per pass : letters written per pass of the big model, gamma = 1 ... 8      against (1 - alpha^(gamma+1)) / (1 - alpha), alpha = mean overlap
  exact    : the first two letters after a fixed beginning, 10^4, 10^5, 10^6 times   against p(x1) p(x2 | x1) exactly; the same for plain sampling from p
             and for a lazy rule (keep the draft letter when p(x) >= q(x), otherwise draw from p), which is NOT exact.
             floor: the distance that N draws from the exact table itself show, from the finite sample alone (mean of 20 tries)"""
import json, math, sys, time, numpy as np, torch
from common import *

GAMMAS, PROMPTS, LETTERS = (1, 2, 3, 4, 6, 8), 40, 100


@torch.no_grad()
def table(f, x):
    """next-letter probabilities (float64) after each of the beginnings in the rows of x"""
    return torch.softmax(f(x)[:, -1].double(), -1)


@torch.no_grad()
def speculate(P, Q, x, n, gamma, gen):
    """n letters after the beginning x, written with draft Q and checker P. Returns the letters and counts: passes of P, draft letters, kept, sum of overlaps"""
    x = list(x); start = len(x); passes = prop = kept = 0; over = 0.
    while len(x) - start < n:
        m = len(x); d = list(x); qs = []
        for j in range(gamma): q = table(Q, torch.tensor([d]))[0]; y = int(torch.multinomial(q, 1, generator=gen)); qs.append(q); d.append(y)
        p = torch.softmax(P(torch.tensor([d]))[0, m - 1:].double(), -1); passes += 1          # p after x, after x y1, ..., after x y1..y_gamma: one pass
        for j in range(gamma):
            y = d[m + j]; prop += 1; over += float(torch.minimum(p[j], qs[j]).sum())
            if float(torch.rand(1, generator=gen, dtype=torch.float64)) < min(1., float(p[j, y] / qs[j][y])): x.append(y); kept += 1
            else: r = (p[j] - qs[j]).clamp_min(0); x.append(int(torch.multinomial(r / r.sum(), 1, generator=gen))); break
        else: x.append(int(torch.multinomial(p[gamma], 1, generator=gen)))
    return x[start:start + n], dict(passes=passes, prop=prop, kept=kept, over=over, letters=len(x) - start)


def two(p1, q1, p2, q2, N, rule, rng):
    """N times the first two letters after a fixed beginning, from the tables p1 = p(.), p2[a] = p(.|a) (and q1, q2 of the draft); rule = spec, plain or lazy"""
    def draw(w, u): c = np.cumsum(w, -1); c /= c[..., -1:]; return (u[..., None] > c).sum(-1).clip(0, w.shape[-1] - 1)
    def step(p, q):                                                  # p, q: (N, 38) rows; one letter by the rule
        if rule == 'plain': return draw(p, rng.random(N))
        y = draw(q, rng.random(N)); py, qy = p[np.arange(N), y], q[np.arange(N), y]
        if rule == 'lazy': keep = py >= qy; return np.where(keep, y, draw(p, rng.random(N)))
        keep = rng.random(N) < np.minimum(1, py / qy); r = np.clip(p - q, 0, None); r = r / np.maximum(r.sum(-1, keepdims=True), 1e-300)
        return np.where(keep, y, draw(r, rng.random(N)))
    a = step(np.broadcast_to(p1, (N, V)), np.broadcast_to(q1, (N, V))); b = step(p2[a], q2[a]); return a, b


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('OMP_NUM_THREADS', '4'))); Z = letters(sys.argv[1]); X = test_text(Z); out = dict(gammas=GAMMAS); t0 = time.time()
    P, _ = load('big'); drafts = {n: load(n)[0] for n in ('small', 'mid')}
    pp = torch.cat([probs(P, x).double() for x in X.split(25)])
    for n, Q in drafts.items():
        qq = torch.cat([probs(Q, x).double() for x in X.split(25)]); ov = torch.minimum(pp, qq).sum(-1)
        out[n] = dict(weights=size(Q), overlap_test=float(ov.mean()), tv_test=float(.5 * (pp - qq).abs().sum(-1).mean()), runs=[]); print(n, size(Q), 'overlap on the test %.4f' % float(ov.mean()), flush=True)
        for gamma in GAMMAS:
            gen = torch.Generator().manual_seed(gamma); tot = dict(passes=0, prop=0, kept=0, over=0., letters=0)
            for k in range(PROMPTS):
                _, c = speculate(P, Q, X[k, :8].tolist(), LETTERS, gamma, gen)
                for a in tot: tot[a] += c[a]
            a = tot['over'] / tot['prop']; run = dict(gamma=gamma, **tot, kept_share=tot['kept'] / tot['prop'], overlap=a, per_pass=tot['letters'] / tot['passes'], formula=(1 - a ** (gamma + 1)) / (1 - a))
            out[n]['runs'].append(run); print('  gamma %d  kept %.4f  overlap %.4f  letters per pass %.3f  formula %.3f' % (gamma, run['kept_share'], a, run['per_pass'], run['formula']), flush=True)
    start = enc('. في ال'); x = torch.tensor([start]); p1, q1 = table(P, x)[0].numpy(), table(drafts['small'], x)[0].numpy()
    x2 = torch.tensor([start + [a] for a in range(V)]); p2, q2 = table(P, x2).numpy(), table(drafts['small'], x2).numpy(); exact = p1[:, None] * p2
    lazy1 = q1 * (p1 >= q1) + q1[p1 < q1].sum() * p1; lazy2 = q2 * (p2 >= q2) + (q2 * (p2 < q2)).sum(1, keepdims=True) * p2; lazy = lazy1[:, None] * lazy2   # what the lazy rule gives, exactly
    out['exact'] = dict(start=dec(start), tv_pq=float(.5 * np.abs(p1 - q1).sum()), lazy_tv=float(.5 * np.abs(lazy - exact).sum()), rows=[])
    from scipy.stats import chi2
    for N in (10 ** 4, 10 ** 5, 10 ** 6):
        row = dict(N=N)
        for rule in ('spec', 'plain', 'lazy'):
            a, b = two(p1, q1, p2, q2, N, rule, np.random.default_rng(N + len(rule))); H = np.bincount(a * V + b, minlength=V * V).reshape(V, V) / N; e = exact * N; ok = e >= 5
            stat = float((((H * N - e) ** 2)[ok] / e[ok]).sum()); row[rule] = dict(tv=float(.5 * np.abs(H - exact).sum()), chi2=stat, dof=int(ok.sum() - 1), p=float(chi2.sf(stat, ok.sum() - 1)))
        g0 = np.random.default_rng(N); row['floor'] = float(np.mean([.5 * np.abs(g0.multinomial(N, exact.ravel() / exact.sum()) / N - exact.ravel()).sum() for _ in range(20)]))   # what a perfect sampler gives: N draws from the exact table, 20 times
        out['exact']['rows'].append(row); print('  N %7d' % N, {r: (round(row[r]['tv'], 4), round(row[r]['p'], 3)) for r in ('spec', 'plain', 'lazy')}, 'floor %.4f' % row['floor'], flush=True)
    out['seconds'] = time.time() - t0; json.dump(out, open(sys.argv[2], 'w'), indent=1); print('%.0f s' % out['seconds'])
