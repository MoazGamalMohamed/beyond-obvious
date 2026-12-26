"""strip.py OUT.json [quick]: the borders of the sheet of the two copies.

bands     a sheet that repeats along x and ends below and above.  All its energies against k, the turn of the clock from one house to the next; for every level the border on which it sits and its arrow.
          Five sheets: as it is; beyond the border of the map (|m| > 3 sqrt(3) s2: an ordinary insulator); with bridges that turn the arrow; the same with a magnet across the axis of the arrows; with a magnet along this axis.
crossing  the two levels of ONE border at k = pi, the turn that is its own opposite.   Theory (Kramers): they stay together whatever the bridges do, as long as nothing changes when the film runs backwards.
          Magnet across the axis: they part by 2 J times the overlap of the two states.  Magnet along the axis: up goes down, down goes up, and the crossing only moves along k.
slow      the two lines of the upper border and the energies of the inside while something changes slowly: bridges that turn the arrow, a magnet, two different atoms."""
import json, sys, numpy as np
from math import pi, sqrt
from sheet import SX, SY, SZ, S0, atoms, cell, matrix, trim
Q = 'quick' in sys.argv; out = {}; s2 = .1; EDGE = 3 * sqrt(3) * s2; ROWS = 16 if Q else 24; say = lambda *a: print(*a, flush=True)
keep = trim(1, ROWS, wrap=(True, False)); y = atoms(1, ROWS)[1][keep]; y2 = np.repeat(2 * (y - y.min()) / (y.max() - y.min()) - 1, 2); Z = np.tile([1., -1.], len(y))                  # height from -1 to 1; arrow


def levels(k, states=False, **o):
    """energies at one k with height (-1 ... 1) and arrow (-1 ... 1), and the states if wanted.  Levels closer than .002 are sorted by their height first and by their arrow second: the two borders of a strip of finite height mix a little"""
    H = matrix(1, ROWS, s2, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -k / sqrt(3) * dx, **o).toarray(); e, u = np.linalg.eigh(H); i = 0
    while i < len(e):
        j = i + 1
        while j < len(e) and e[j] - e[i] < 2e-3: j += 1
        if j - i > 1: w = u[:, i:j]; u[:, i:j] = w @ np.linalg.eigh(w.conj().T @ ((y2 + 1e-3 * Z)[:, None] * w))[1]
        i = j
    p = abs(u)**2; return (e, y2 @ p, Z @ p) + ((u,) if states else ())


SHEETS = [('bare', {}), ('ordinary', dict(m=1.6 * EDGE)), ('turning', dict(s=.15)), ('across', dict(s=.15, J=[.08, 0, 0])), ('along', dict(s=.15, J=[0, 0, .08]))]; n = 61 if Q else 181; ks = np.linspace(0, 2 * pi, n); out['k'] = ks.round(5).tolist(); out['bands'] = {}
for name, o in SHEETS:
    rec = [levels(k, **o) for k in ks]; out['bands'][name] = dict(E=[r[0].round(4).tolist() for r in rec], height=[r[1].round(2).tolist() for r in rec], arrow=[r[2].round(2).tolist() for r in rec]); e, h, a = levels(pi, **o); top = h > .5; i = np.flatnonzero(top); i = i[np.argsort(abs(e[i]))[:2]]; gap = min(abs(r[0]).min() for r in rec); say('%-9s the two levels of the upper border at k = pi: %+.4f %+.4f, arrows %+.2f %+.2f;  level closest to zero, over all k: %.3f' % (name, *np.sort(e[i]), *a[i][np.argsort(e[i])], gap))


def pair(**o):
    e, h, a = levels(pi, **o); i = np.flatnonzero(h > .5); i = i[np.argsort(abs(e[i]))[:2]]; return float(abs(np.diff(e[i]))[0])


S_ = np.linspace(0, .3, 4 if Q else 13); J_ = np.linspace(0, .1, 3 if Q else 11); out['crossing'] = dict(s=S_.tolist(), free=[pair(s=s) for s in S_], J=J_.tolist(), across=[pair(s=.15, J=[j, 0, 0]) for j in J_], bare=[pair(J=[j, 0, 0]) for j in J_])
say('distance of the pair at k = pi: largest for s from 0 to %.1f: %.0e;  magnet across J = %.2f: %.4f (bare sheet %.4f, 2 J = %.4f)' % (S_[-1], max(out['crossing']['free']), J_[-1], out['crossing']['across'][-1], out['crossing']['bare'][-1], 2 * J_[-1]))


def open_(o):
    """smallest distance between the upper and the lower level of the upper border near the crossing: the gap that a magnet opens"""
    from scipy.optimize import minimize_scalar
    def f(k):
        e, h, a = levels(k, **o); d = np.sort(e[(h > .3) & (abs(e) < .5)]); return float(np.diff(d).min()) if len(d) > 1 else 9.
    g = np.linspace(pi - .4, pi + .4, 81); v = [f(k) for k in g]; j = int(np.argmin(v)); r = minimize_scalar(f, bounds=(g[max(j - 1, 0)], g[min(j + 1, 80)]), method='bounded', options=dict(xatol=1e-7)); return float(min(r.fun, v[j])), float(r.x)


out['open'] = {}
for name, J in (('across', [.08, 0, 0]), ('along', [0, 0, .08])):
    for s in (0., .15): d, k = open_(dict(s=s, J=J)); out['open']['%s %.2f' % (name, s)] = [d, k]; say('magnet %-6s J = .08, s = %.2f: smallest distance %.5f at k = %.4f' % (name, s, d, k))
def axis(s, E=.05):
    """direction of the arrows of the upper border at the energy E: angle from the normal of the sheet, in the plane across the border (degrees)"""
    from scipy.optimize import brentq
    def arrow(k, sign):
        H = matrix(1, ROWS, s2, s=s, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -k / sqrt(3) * dx).toarray(); e, u = np.linalg.eigh(H); w = u[:, abs(e) < .3]; d, c = np.linalg.eigh(w.conj().T @ (y2[:, None] * w)); w = w @ c[:, d > .3]; e, c = np.linalg.eigh(w.conj().T @ H @ w); w = w @ c; v = w.reshape(len(y), 2, -1); az = (abs(v[:, 0])**2 - abs(v[:, 1])**2).sum(0); ay = 2 * (v[:, 0].conj() * v[:, 1]).imag.sum(0); q = int(np.argmax(sign * az)); return e[q], float(ay[q]), float(az[q])
    r = []
    for sign in (1, -1): f = lambda k: arrow(k, sign)[0] - E; a, b = pi - .25, pi + .25; k = brentq(f, a, b); _, ay, az = arrow(k, sign); r.append((np.degrees(np.arctan2(ay, az)) + 90) % 180 - 90)
    return [float(v) for v in r]


out['axis'] = {'%.2f' % s: axis(s) for s in (0., .15)}; say('axis of the arrows of the upper border at the energy .05, angle from the normal, for the two directions of travel: %s' % {k: np.round(v, 1).tolist() for k, v in out['axis'].items()})


def inside(k, s=0., m=0., J=(0, 0, 0), n=240):
    """the endless sheet seen from the border: highest full and lowest empty energy at one k, over all turns q across the border"""
    q = np.arange(n) * 2 * pi / n; e = np.linalg.eigvalsh(cell(q + k / 2, q - k / 2, s2, s, m) - np.kron(S0, J[0] * SX + J[1] * SY + J[2] * SZ)); return [float(e[:, 1].max()), float(e[:, 2].min())]


def follow(kk, **o):
    """the two lines of the upper border, lower and upper one: from the pair at k = pi outwards, step by step to the state that is most like the last one, until the state leaves the border.  Rows: energy, height, arrow"""
    c = len(kk) // 2; L = np.full((2, 3, len(kk)), np.nan); e, h, a = levels(kk[c], **o); i = np.flatnonzero(h > .5); i = np.sort(i[np.argsort(abs(e[i]))[:2]]); mean = e[i].mean(); L[:, :, c] = [[e[j], h[j], a[j]] for j in i]
    for side in (1, -1):
        w = None
        for j in range(c + side, len(kk) if side > 0 else -1, side):
            e, h, a, u = levels(kk[j], states=True, **o)
            if w is None: i = np.flatnonzero(h > .5); i = np.sort(i[np.argsort(abs(e[i] - mean))[:2]])
            else: i = [int(np.argmax(abs(v.conj() @ u)**2)) if v is not None else -1 for v in w]
            w = [None if q < 0 or h[q] < .35 else u[:, q] for q in i]
            for l in (0, 1):
                if w[l] is not None: L[l, :, j] = e[i[l]], h[i[l]], a[i[l]]
            if w[0] is None and w[1] is None: break
    return L


# three slow changes: the bridges begin to turn the arrow;  then a magnet across the axis of the arrows;  and, from the bare sheet, two different atoms until the sheet is an ordinary insulator
kk = np.linspace(0, 2 * pi, 41 if Q else 121); F = 3 if Q else 9; out['slow'] = dict(k=kk.round(5).tolist()); tidy = lambda L: [[[None if np.isnan(v) else round(float(v), 4) for v in r] for r in l] for l in L]
for name, V in (('turning', [dict(s=float(v)) for v in np.linspace(0, .15, F)]), ('magnet', [dict(s=.15, J=[float(v), 0, 0]) for v in np.linspace(0, .08, F)]), ('ordinary', [dict(m=float(v) * EDGE) for v in np.linspace(0, 1.6, 5 if Q else 17)])):
    out['slow'][name] = [dict(at={q: (v / EDGE if q == 'm' else v) for q, v in o.items()}, inside=np.round([inside(k, **o) for k in kk], 4).T.tolist(), lines=tidy(follow(kk, **o))) for o in V]; l = out['slow'][name][-1]['lines']; say('slow change %-8s: at its end the two lines stand %.4f apart at k = pi and leave the border after %d and %d of %d steps' % (name, l[1][0][len(kk) // 2] - l[0][0][len(kk) // 2], *[sum(v is not None for v in l[j][0]) for j in (0, 1)], len(kk)))
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
