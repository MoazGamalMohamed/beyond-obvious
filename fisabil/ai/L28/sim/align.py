"""align.py OUT.json : Lecture 28, part 3. Teaching a model what people prefer, on synthetic data small enough to solve exactly.
One question, K possible answers y. The reference model pi_ref(y) (what pre-training gives). A true reward r(y) (what people like).
1) KL-regularised goal  J(pi) = E_pi[r] - beta KL(pi || pi_ref).  Claim: the best pi is the Gibbs (Boltzmann) distribution pi*(y) = pi_ref(y) e^{r(y)/beta} / Z.
   Check: plain gradient ascent on the K logits, started far away, must reach the same pi*, and J(pi*) = beta ln Z.
2) DPO (Rafailov et al. 2023): pairs (y1, y2) drawn from pi_ref, the person prefers y1 with chance sigmoid(r1 - r2) (Bradley-Terry).
   Loss -ln sigmoid(beta [ln pi(yw)/pi_ref(yw) - ln pi(yl)/pi_ref(yl)]), no reward model. Claim: as pairs grow, beta ln(pi/pi_ref) -> r + const.
3) Over-optimisation (Goodhart; Gao, Schulman & Hilton 2023; the length effect: Singhal et al. 2024): answers have a quality and a length, people like length
   only up to a point, and people compared mostly short answers. Reward model A (quality + length) cannot say "too long"; B (with length^2) can.
   As beta falls the policy moves away (KL grows): the estimated reward always increases (exact: its derivative with respect to lambda = 1/beta is a variance); the true reward follows
   it only while their covariance under the policy is positive. 32 reward models per case; the decrease is measured run by run (paired), with its standard error."""
import json, sys, numpy as np
OUT = sys.argv[1]; R = {}
sig = lambda z: 1 / (1 + np.exp(-z))
def gibbs(lref, r, beta): a = lref + r / beta; a -= a.max(); p = np.exp(a); return p / p.sum()
KL = lambda p, q: float((p * (np.log(p) - np.log(q))).sum())
g = np.random.default_rng(1); K = 50
lref = g.normal(0, 1.5, K); lref -= np.log(np.exp(lref).sum()); pref = np.exp(lref); r = g.normal(0, 1, K)
# 1) Gibbs against gradient ascent
beta = 0.5; ps = gibbs(lref, r, beta); th = g.normal(0, 3, K)
for it in range(400000):
    p = np.exp(th - th.max()); p /= p.sum(); u = r - beta * (np.log(p) - lref); th += 2.0 * p * (u - (p * u).sum())   # dJ/dtheta_k = p_k (u_k - E_p u)
p = np.exp(th - th.max()); p /= p.sum(); J = lambda p: float((p * r).sum()) - beta * KL(p, pref); Z = float((pref * np.exp(r / beta)).sum())
R['gibbs'] = dict(K=K, beta=beta, max_diff=float(np.abs(p - ps).max()), J_ascent=J(p), J_gibbs=J(ps), beta_lnZ=beta * np.log(Z),
                  limits=dict(beta_big_KL=KL(gibbs(lref, r, 1e3), pref), beta_small_top=float(gibbs(lref, r, 1e-3)[np.argmax(r)])))
print('gibbs', R['gibbs'])
# 2) DPO from pairs
def dpo(n, beta=0.5, seed=0, steps=3000):
    h = np.random.default_rng(seed); y1 = h.choice(K, n, p=pref); y2 = h.choice(K, n, p=pref); w = h.random(n) < sig(r[y1] - r[y2])
    yw, yl = np.where(w, y1, y2), np.where(w, y2, y1); th = lref.copy(); m = np.zeros(K); v = np.zeros(K)
    for t in range(1, steps + 1):
        lp = th - np.log(np.exp(th - th.max()).sum()) - th.max(); z = beta * ((lp[yw] - lref[yw]) - (lp[yl] - lref[yl])); c = -(1 - sig(z)) * beta / n
        G = np.bincount(yw, c, K) - np.bincount(yl, c, K)           # d lp_k / d th_j = delta_kj - p_j: the softmax part cancels between winner and loser
        m = .9 * m + .1 * G; v = .999 * v + .001 * G * G; th -= 0.05 * (m / (1 - .9 ** t)) / (np.sqrt(v / (1 - .999 ** t)) + 1e-8)
    lp = th - np.log(np.exp(th - th.max()).sum()) - th.max(); est = beta * (lp - lref); seen = np.bincount(np.r_[y1, y2], minlength=K) > 0
    e, tr = est[seen] - est[seen].mean(), r[seen] - r[seen].mean(); return float(np.sqrt(((e - tr) ** 2).mean())), float(np.corrcoef(e, tr)[0, 1]), int(seen.sum())
R['dpo'] = [dict(n=n, rms=a, corr=b, seen=c) for n in (100, 1000, 10000, 100000) for a, b, c in [dpo(n)]]
print('dpo', R['dpo'])
# 3) over-optimisation (Goodhart). K answers, each with a quality g and a length l. People like quality, and fuller answers up to a point:
#    true reward r = g + 3 l - l^2 (best length 1.5). The reference model writes mostly short answers, so people compare mostly short answers.
#    Reward model A reads quality and length, r_hat = u g + w l: it cannot say "too long". Reward model B also has l^2. Both fitted by Bradley-Terry
#    maximum likelihood (Newton's method, convex) from n pairs drawn from pi_ref. Policy pi_beta ~ pi_ref e^{r_hat / beta}, beta from 5 down to 0.02.
#    Exact law checked here: d E[r_hat] / d(1/beta) = Var(r_hat) >= 0 and d E[r] / d(1/beta) = Cov(r, r_hat) under pi_beta.
K2 = 400; h = np.random.default_rng(7); ell = 4 * (np.arange(K2) + .5) / K2; qual = h.normal(0, 1, K2)
l2 = -1.5 * ell + h.normal(0, .5, K2); l2 -= np.log(np.exp(l2).sum()); pref2 = np.exp(l2); r2 = qual + 3 * ell - ell ** 2
def bt_fit(F, n, seed):
    h = np.random.default_rng(seed); y1 = h.choice(K2, n, p=pref2); y2 = h.choice(K2, n, p=pref2); w = (h.random(n) < sig(r2[y1] - r2[y2])).astype(float); X = F[y1] - F[y2]; th = np.zeros(F.shape[1])
    for it in range(60):
        p = sig(X @ th); step = np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X, X.T @ (p - w)); th -= step
        if np.abs(step).max() < 1e-12: break
    rh = F @ th; return rh - (pref2 * rh).sum(), th                       # r_hat is known only up to a constant: measure it from its mean under pi_ref
betas = np.geomspace(5, 0.02, 30); best = [gibbs(l2, r2, b) for b in betas]; SEEDS = 32; FEAT = dict(A=np.c_[qual, ell], B=np.c_[qual, ell, ell ** 2])
R['overopt'] = dict(K=K2, seeds=SEEDS, beta=betas.tolist(), ref=dict(length=float((pref2 * ell).sum()), true=float((pref2 * r2).sum()), mass_beyond_best_length=float(pref2[ell > 1.5].sum())),
                    ideal=dict(kl=[KL(q, pref2) for q in best], true=[float((q * r2).sum()) for q in best], length=[float((q * ell).sum()) for q in best]), models={})
for m, F in FEAT.items():
    R['overopt']['models'][m] = {}
    for n in (300, 1000, 10000):
        runs, ths = [], []
        for seed in range(SEEDS):
            rh, th = bt_fit(F, n, seed); ths.append(th.tolist()); runs.append([(KL(q, pref2), float((q * r2).sum()), float((q * rh).sum()), float((q * ell).sum())) for q in (gibbs(l2, rh, b) for b in betas)])
        A = np.array(runs); t = A[..., 1].mean(0); i = int(np.argmax(t)); d = A[:, i, 1] - A[:, -1, 1]
        R['overopt']['models'][m][n] = dict(theta=np.mean(ths, 0).tolist(), kl=A[..., 0].mean(0).tolist(), true=t.tolist(), true_se=(A[..., 1].std(0, ddof=1) / np.sqrt(SEEDS)).tolist(),
                                            proxy=A[..., 2].mean(0).tolist(), length=A[..., 3].mean(0).tolist(),
                                            peak=dict(beta=float(betas[i]), kl=float(A[..., 0].mean(0)[i]), true=float(t[i]), length=float(A[..., 3].mean(0)[i])),
                                            end=dict(kl=float(A[..., 0].mean(0)[-1]), true=float(t[-1]), proxy=float(A[..., 2].mean(0)[-1]), length=float(A[..., 3].mean(0)[-1])),
                                            drop=dict(mean=float(d.mean()), se=float(d.std(ddof=1) / np.sqrt(SEEDS)), runs_falling=int((d > .05).sum())))
        print('reward model', m, 'pairs', n, R['overopt']['models'][m][n]['peak'], R['overopt']['models'][m][n]['end'], R['overopt']['models'][m][n]['drop'], flush=True)
rh, _ = bt_fit(FEAT['A'], 1000, 0); bb = 1 / betas; worst = 0.0                # the slope law, by finite differences in b = 1/beta against the covariance
for b in bb:
    E = lambda b, f: float((gibbs(l2, rh, 1 / b) * f).sum()); e = 1e-5 * b; p = gibbs(l2, rh, 1 / b)
    for f, exact in ((rh, float((p * rh * rh).sum() - (p * rh).sum() ** 2)), (r2, float((p * r2 * rh).sum() - (p * r2).sum() * (p * rh).sum()))):
        worst = max(worst, abs((E(b + e, f) - E(b - e, f)) / (2 * e) - exact) / max(1e-12, abs(exact) + 1e-3))
R['overopt']['slope_law_max_rel_diff'] = worst; print('slope law: largest relative difference', worst)
json.dump(R, open(OUT, 'w'), indent=1)
