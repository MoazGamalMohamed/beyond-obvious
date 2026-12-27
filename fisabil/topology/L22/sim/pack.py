"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 22 in the short form that the board pages read (energies in units of the bridge b, tables as bytes in base64). The two films of the wave are made here again from splash.py, because their pictures are not stored with the results."""
import base64, json, os, sys
import numpy as np

R, O = sys.argv[1:3]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
C, W, X, S, H = (J(n) for n in ('cube', 'wrap', 'face', 'splash', 'half'))


def table(a, power=1., top=None):
    """numbers from 0 to top as bytes; v = top * (byte / 255) ** (1 / power)"""
    a = np.asarray(a, float); top = float(top or a.max()); b = np.rint(255 * np.clip(a / top, 0, 1) ** power).astype(np.uint8); return dict(shape=list(b.shape), top=round(top, 4), power=power, d=base64.b64encode(b.tobytes()).decode())


def film(face, V0, R0, n=40, N=256, x=(-50, 46), y=48):
    from splash import run, grid
    F = np.array(run(face, V0, R0, N, frames=n)[1]); g = grid(N)[0]; i = (g >= x[0]) & (g <= x[1]); j = abs(g) <= y; F = F[:, i][:, :, j].transpose(0, 2, 1); t = table(F, .5, np.quantile(F[0], .9995)); return dict(n=n, nx=int(i.sum()), ny=int(j.sum()), x=list(x), y=y, d=t['d'])


def threads(T):
    """places of the two packets, step by step (whole numbers of cells do not count) -> for every sheet two lines without jumps, and neighbouring sheets with the same names for them"""
    out = []; near = lambda a, b: a + np.rint(b - a)
    for S in T:
        S = np.array(S); L = [S[0]]
        for q in S[1:]: L.append(min((np.array([near(q[i], L[-1][0]), near(q[1 - i], L[-1][1])]) for i in (0, 1)), key=lambda c: abs(c - (2 * L[-1] - L[-2] if len(L) > 1 else L[-1])).sum()))
        L = np.array(L).T
        if out: L = min(([L[i] + np.rint((out[-1][0] - L[i]).mean()), L[1 - i] + np.rint((out[-1][1] - L[1 - i]).mean())] for i in (0, 1)), key=lambda c: abs(np.array(c) - out[-1]).sum())
        out.append(np.array(L))
    return out


out = dict(trip=dict(kz=[q['kz'] for q in C['trip']], y=[r(q) for q in threads([q['y'] for q in C['trip']])], gap=[q['gap'] for q in C['trip']], apart=[q['apart'] for q in C['trip']]))
out['dice'] = dict(kinds=C['kinds'], thrown=len(C['dice']), open=sum(q['gap'] > .02 for q in C['dice']), broken=[sum(bool(q['rule']) == 0 and q['gap'] > .02 for q in C['dice']), sum(bool(q['rule']) == 0 and q['gap'] <= .02 for q in C['dice'])])
out['block'] = {k: dict(W=table(W[k]['W'], .5), faces=r(W[k]['faces'], 2)) for k in ('strong', 'broken', 'weak')}
out['maps'] = {k: dict(table(q['D'], .5), pairs=q.get('pairs')) for k, q in X['maps'].items() if k in ('strong 001', 'strong 110', 'strong 111', 'corner 001', 'pile 001', 'pile 110', 'broken 001')}
out['field'] = dict(table(X['maps']['field 001']['D'], .5, np.quantile(X['maps']['field 001']['D'], .995)), ratio=X['maps']['field 001']['ratio'])
out['photo'] = dict(table(X['photo']['D'], .5), k=X['photo']['k'], e=X['photo']['e']) if 'photo' in X else None
out['fence_count'] = X['fence_count']; out['cone'] = X['cone']
q = S['0.9 1.5']; out['rose'] = dict(angle=r(q['angle'], 4), face=q['face'], ordinary=q['ordinary']); q = S['0.03 1']; out['weak'] = {k: q[k] for k in q}
out['splash'] = dict(face=film(True, .9, 1.5), ordinary=film(False, .9, 1.5))
out['half'] = {k: dict(phi=r([0] + [q['phi'] for q in H[n]['rows']], 4), top=r([0] + [q['top'] for q in H[n]['rows']], 4), floor=r([0] + [q['floor'] for q in H[n]['rows']], 4)) for k, n in (('odd', 'odd'), ('up', 'odd, both magnets up'), ('even', 'even'))}; out['half']['thick'] = r(H['thick'], 4)
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
