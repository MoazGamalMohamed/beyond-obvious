"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 21 in the short form that the board pages read (k from 0 to pi, places in cells, energies in units of the bridge b, conductance in microsiemens)."""
import json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist(); F, W, X, S, V = (J(n) for n in ('fei', 'flow', 'flux', 'signs', 'four'))


def threads(L, far=.09):
    """lists of levels, one list for each step -> threads [first step, [levels]] that follow the nearest level with its slope"""
    T = [[0, [e]] for e in L[0]]; live = T[:]
    for i, l in enumerate(L[1:], 1):
        free = list(l); keep = []
        for t in sorted(live, key=lambda t: t[1][-1]):
            g = t[1][-1] + (t[1][-1] - t[1][-2] if len(t[1]) > 1 else 0); b = min(free, key=lambda e: abs(e - g), default=None)
            if b is not None and abs(b - g) < far: t[1].append(b); free.remove(b); keep.append(t)
        new = [[i, [e]] for e in free]; T += new; live = keep + new
    return [[a, r(t)] for a, t in T if len(t) > 1]


out = dict(fei=F['low'])
out['join'] = dict(k=W['join_k'], c=[q['c'] for q in W['join']], open=[q['open'] for q in W['join']], E=[q['lv_E'] for q in W['join']], P=[q['lv_P'] for q in W['join']], T=[q['lv_T'] for q in W['join']], lo=r([q['lo'] for q in W['join']]), hi=r([q['hi'] for q in W['join']]))
for n in ('odd', 'even'): q = W[n]; out[n] = dict(k=r(q['k']), y=r(q['y'], 4), mid=r(q['mid'], 4), lo=r(q['border']['lo'][::2]), hi=r(q['border']['hi'][::2]), E=q['levels']['E'], P=q['levels']['P'], T=q['levels']['T'], w=q['fall']['w'], fall=q['fall']['x'])
out['flux'] = dict(phi=r(X['phi'], 4), **{n: threads(X[n]['E']) for n in ('one', 'none', 'two')})
out['vote'] = dict(free=[q['flow'] for q in V['free']], centre=[q['flow'] for q in V['centre']])
out['road'] = [dict(m=q['m'], s=q['s'], nu=q.get('nu'), gap=q['gap']) for q in S['road']]; out['film'] = S['film']; out['pair'] = dict(odd=r(S['pair_odd'], 4), even=r(S['pair_even'], 4)); out['map'] = {'m': S['map']['m'][::2], 'x': S['map']['x'][::2], **{n: [q[::2] for q in S['map'][n][::2]] for n in ('nu', 'gap')}}; out['hgte'] = S['hgte']
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
