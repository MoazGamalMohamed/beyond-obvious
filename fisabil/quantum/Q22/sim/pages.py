"""pages.py: puts the results of the simulations and the measured points into the one file that the pages read. Use: python pages.py RESULTS_FOLDER OUT.json
The switching probabilities of the paper are turned into the size of the signal: y = c + A exp(-t/T) is fitted to the relaxation and to the echo, and (y - c)/A is drawn; Ramsey: y - c over the amplitude at the start."""
import json, sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def fit(D, T):
    t, y = np.array(D).T; best = None
    for x in T:
        M = np.c_[np.ones_like(t), np.exp(-t / x)]; p, *_ = np.linalg.lstsq(M, y, rcond=None); e = ((M @ p - y) ** 2).sum()
        if best is None or e < best[0]: best = (e, x, *p)
    return best[1:]


def scaled(P):
    o = {}
    for k in ('relax', 'echo'):
        T, c, A = fit(P[k], [dict(relax=12, echo=23)[k]]); o[k] = [[t, (y - c) / A] for t, y in P[k]]; o[k + 'T'] = fit(P[k], np.linspace(5, 60, 551))[0]            # the times are those of the paper; a free fit gives o[k + 'T']
    t, y = np.array(P['ramsey']).T; best = None                                     # c + A exp(-(t/T)^p) cos(2 pi f t + a)
    for f in np.linspace(2, 4, 401):
        for T in np.linspace(1.6, 3.6, 21):
            for p in (1, 1.5, 2):
                e = np.exp(-(t / T) ** p); M = np.c_[np.ones_like(t), e * np.cos(2 * np.pi * f * t), e * np.sin(2 * np.pi * f * t)]; q, *_ = np.linalg.lstsq(M, y, rcond=None); r = ((M @ q - y) ** 2).sum()
                if best is None or r < best[0]: best = (r, f, T, p, *q)
    _, f, T, p, c, a, b = best; A = np.hypot(a, b); o['ramsey'] = [[u, (v - c) / A] for u, v in zip(t, y)]; o['ramseyfit'] = dict(f=f, T=T, p=p, a=a / A, b=b / A); o['cpmg'] = P['cpmg']; return o


if __name__ == '__main__':
    R = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('decay', 'echo', 'errors')}; S = scaled(json.load(open(os.path.join(HERE, 'paper2011.json')))); print({k: v for k, v in S.items() if k[-1] in 'Tt' and k != 'cpmg'})
    R['paper'] = S; R['decay'].pop('jumps', None); R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: round(float(s), 5)), open(sys.argv[2], 'w'))
