"""pack.py RESULTS OUT.json : what the boards of Lecture 28 need, read from calib.json, facts.json and align.json.
Two small data sets of align.py are rebuilt here with the same seeds and the same lines (so the boards can draw them as bars):
the 50 answers of the Gibbs check (rng 1) and the 400 answers of the length data (rng 7). Nothing is fitted here."""
import json, sys, numpy as np
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); C, F, A = J('calib'), J('facts'), J('align'); r3 = lambda v: round(float(v), 4)
o = {}
# 1) calibration of the Lecture 24 model at three temperatures: points (confidence, accuracy, share of positions)
o['calib'] = {k: dict(pts=[[r3(b['conf']), r3(b['acc']), r3(b['n'] / C['positions'])] for b in C[k]['rows'] if b['n'] >= 50], ece=r3(C[k]['ece'])) for k in ('0.5', '1.0', '2.0')}
o['calib']['positions'] = C['positions']; o['calib']['acc'] = r3(C['1.0']['acc'])
# 2) the invented facts
bc = F['by_count']
o['facts'] = dict(M=F['M'], N=F['N'], mentioned=F['mentioned'], N1=F['N1'], never=F['M'] - F['mentioned'], gt=r3(F['good_turing']), mm=r3(F['missing_mass']),
                  err=r3(F['error_all']), groups=[[k, r3(bc[k]['share']), r3(bc[k]['error']), r3(bc[k]['conf'])] for k in ('0', '1', '2', '3+')],
                  ex=[e for e in F['examples'] if e['count'] == 0][:1] + [e for e in F['examples'] if e['count'] == 1][:1])
G = F['grading']; keep = list(range(0, 100, 2)) + [99]
o['grade'] = dict(t=[r3(G['t'][i]) for i in keep], binary=[r3(G['binary'][i]) for i in keep], pen=[r3(G['penalized'][i]) for i in keep], ans=[r3(G['answered'][i]) for i in keep],
                  wrong=[r3(G['wrong'][i]) for i in keep], best_b=G['best_binary_t'], best_p=G['best_penalized_t'], t0=G['t0'], penalty=G['penalty'])
i = G['t'].index(min(G['t'], key=lambda v: abs(v - G['best_penalized_t'])))
o['grade']['at_best'] = dict(ans=r3(G['answered'][i]), wrong=r3(G['wrong'][i]), pen=r3(G['penalized'][i]), wrong0=r3(G['wrong'][0]), pen0=r3(G['penalized'][0]))
# 3) Gibbs: the same 50 answers as align.py part 1, the best model at three betas, answers sorted by their reward
g = np.random.default_rng(1); K = 50; lref = g.normal(0, 1.5, K); lref -= np.log(np.exp(lref).sum()); r = g.normal(0, 1, K)
def gibbs(lref, r, beta): a = lref + r / beta; a -= a.max(); p = np.exp(a); return p / p.sum()
s = np.argsort(r); Gb = A['gibbs']
o['gibbs'] = dict(r=[r3(v) for v in r[s]], ref=[r3(v) for v in np.exp(lref)[s]], pi={str(b): [r3(v) for v in gibbs(lref, r, b)[s]] for b in (1e3, .5, 1e-3)},
                  max_diff=Gb['max_diff'], J=r3(Gb['J_gibbs']), kl_big=Gb['limits']['beta_big_KL'], top_small=Gb['limits']['beta_small_top'])
o['dpo'] = [[d['n'], r3(d['corr'])] for d in A['dpo']]
# 4) Goodhart: curves against KL, and the length data of align.py part 3 (rng 7) for the length pages
O = A['overopt']; MA, MB = O['models']['A'], O['models']['B']
cur = lambda m: dict(kl=[r3(v) for v in m['kl']], true=[r3(v) for v in m['true']], se=[r3(v) for v in m['true_se']], proxy=[r3(v + O['ref']['true']) for v in m['proxy']], length=[r3(v) for v in m['length']])
o['good'] = dict(A=cur(MA['1000']), B=cur(MB['1000']), ideal=dict(kl=[r3(v) for v in O['ideal']['kl']], true=[r3(v) for v in O['ideal']['true']]), ref=O['ref'], seeds=O['seeds'],
                 peak=MA['1000']['peak'], end=MA['1000']['end'], drop={n: [r3(MA[n]['drop']['mean']), r3(MA[n]['drop']['se']), MA[n]['drop']['runs_falling']] for n in ('300', '1000', '10000')},
                 thetaA=[r3(v) for v in MA['1000']['theta']], thetaB=[r3(v) for v in MB['1000']['theta']], law=O['slope_law_max_rel_diff'], bmax=r3(max(MB['1000']['true'])))
h = np.random.default_rng(7); K2 = 400; ell = 4 * (np.arange(K2) + .5) / K2; qual = h.normal(0, 1, K2); l2 = -1.5 * ell + h.normal(0, .5, K2); l2 -= np.log(np.exp(l2).sum())
rA = np.c_[qual, ell] @ np.array(MA['1000']['theta']); rA -= (np.exp(l2) * rA).sum()                    # centred so that its mean under the old model is 0, as in align.py
hist = lambda p: [r3(p[(ell >= a) & (ell < a + .2)].sum()) for a in np.arange(0, 4, .2)]
o['good']['hist'] = dict(ref=hist(np.exp(l2)), peak=hist(gibbs(l2, rA, MA['1000']['peak']['beta'])), end=hist(gibbs(l2, rA, O['beta'][-1])))
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False)
print({k: (v if k in ('dpo',) else '...') for k, v in o.items()}, 'peak beta', MA['1000']['peak']['beta'], 'end beta', O['beta'][-1])
print('hist ref', o['good']['hist']['ref'][:10], 'end', o['good']['hist']['end'][-6:])
