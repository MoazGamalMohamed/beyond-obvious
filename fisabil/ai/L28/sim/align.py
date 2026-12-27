"""align.py OUT.json : Lecture 28, part 3. Teaching a model what people prefer, on a world small enough to solve exactly.
One question, K possible answers y. The reference model pi_ref(y) (what pre-training gives). A true reward r(y) (what people like).
1) KL-regularised goal  J(pi) = E_pi[r] - beta KL(pi || pi_ref).  Claim: the best pi is the Gibbs (Boltzmann) distribution pi*(y) = pi_ref(y) e^{r(y)/beta} / Z.
   Check: plain gradient ascent on the K logits, started far away, must reach the same pi*, and J(pi*) = beta ln Z.
2) DPO (Rafailov et al. 2023): pairs (y1, y2) drawn from pi_ref, the person prefers y1 with chance sigmoid(r1 - r2) (Bradley-Terry).
   Loss -ln sigmoid(beta [ln pi(yw)/pi_ref(yw) - ln pi(yl)/pi_ref(yl)]), no reward model. Claim: as pairs grow, beta ln(pi/pi_ref) -> r + const.
3) Over-optimisation (Goodhart; Gao, Schulman & Hilton 2023): a reward model r_hat fitted by Bradley-Terry from n pairs; the policy pi_beta ~ pi_ref e^{r_hat/beta}.
   As beta falls the policy moves away (KL grows): the proxy reward keeps rising, the true reward rises, then falls.
   32 reward models per n; the fall is measured run by run (paired), from the peak of the mean curve to the smallest beta, with its standard error."""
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
# 3) over-optimisation with a learned reward model
def reward_model(n, seed, lam=1e-4):
    h = np.random.default_rng(seed); y1 = h.choice(K2, n, p=pref2); y2 = h.choice(K2, n, p=pref2); w = (h.random(n) < sig(r2[y1] - r2[y2])).astype(float); a = np.zeros(K2)
    for it in range(20000):
        z = a[y1] - a[y2]; c = (sig(z) - w) / n; G = np.bincount(y1, c, K2) - np.bincount(y2, c, K2) + lam * a; a -= 20 * G
    return a
K2 = 400; h = np.random.default_rng(5); l2 = h.normal(0, 2, K2); l2 -= np.log(np.exp(l2).sum()); pref2 = np.exp(l2); r2 = h.normal(0, 1, K2)
betas = np.geomspace(5, 0.02, 30); best = [gibbs(l2, r2, b) for b in betas]
SEEDS = 32
R['overopt'] = dict(K=K2, seeds=SEEDS, beta=betas.tolist(), ideal_kl=[KL(q, pref2) for q in best], ideal_true=[float((q * r2).sum()) for q in best], ref_true=float((pref2 * r2).sum()), pairs={})
for n in (500, 2000, 20000):
    runs = []
    for seed in range(SEEDS):
        rh = reward_model(n, seed); rh = rh - (pref2 * rh).sum()           # r_hat is known only up to a constant: measure it from its mean under pi_ref
        runs.append([(KL(q, pref2), float((q * r2).sum()), float((q * rh).sum())) for q in (gibbs(l2, rh, b) for b in betas)])
    A = np.array(runs); t = A[..., 1].mean(0); i = int(np.argmax(t)); se = A[..., 1].std(0, ddof=1) / np.sqrt(SEEDS)
    d = A[:, i, 1] - A[:, -1, 1]                                             # paired drop of each run from the peak of the mean curve to the smallest beta
    R['overopt']['pairs'][n] = dict(kl=A[..., 0].mean(0).tolist(), true=t.tolist(), true_sd=A[..., 1].std(0).tolist(), true_se=se.tolist(), proxy=A[..., 2].mean(0).tolist(),
                                    peak=dict(beta=float(betas[i]), kl=float(A[..., 0].mean(0)[i]), true=float(t[i]), last_true=float(t[-1]), last_proxy=float(A[..., 2].mean(0)[-1])),
                                    drop=dict(mean=float(d.mean()), se=float(d.std(ddof=1) / np.sqrt(SEEDS)), runs_falling=int((d > 0).sum())))
    print('pairs', n, R['overopt']['pairs'][n]['peak'], R['overopt']['pairs'][n]['drop'], flush=True)
json.dump(R, open(OUT, 'w'), indent=1)
