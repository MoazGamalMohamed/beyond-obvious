"""film.py OUT.json [quick]: the building of building.py from the inside. The numbers of the board against the full matrix of the film, floor by floor.

chain    the whisper between the two faces: the smallest level of the film at the centre k = 0 without a magnet, against  t_z = t2 (1 - r^2) r^N,  r = t1 / t2
cone     bands of 24 floors along k_x, without and with the magnet; where every state lives (weight on the lower half of the film); the lone cone of a face  E = +- s |sin k|  lives only where t1(k) < t2
levels   the four levels at the centre against the magnet J:  E = +- t_z +- J
floors   push all floors with the same force and count the current to the side in every floor: a half collects near each face
map      the whole number C of films with N floors under the magnet J, counted on tiles, against  C = - [sgn(J - t_z) + sgn(J + t_z)] / 2"""
import json, sys, time, numpy as np
from building import P, chern, film, inside, layers
Q = 'quick' in sys.argv; T0 = time.time(); s0, t1, t2, t3 = (P[k] for k in ('s', 't1', 't2', 't3')); r = t1 / t2; J8 = .12
near = lambda N, **q: float(np.sort(abs(np.linalg.eigvalsh(film(0., 0., np.zeros(N), **q))))[0]); say = lambda *a: print(f'{time.time() - T0:5.1f} s ', *a, flush=True)

# ---------- the whisper
N = np.arange(1, 13); tz = [near(n) for n in N]; law = [t2 * (1 - r * r) * r ** n for n in N]; far = [near(n, t1=t) / (t2 * (1 - (t / t2) ** 2) * (t / t2) ** n) for t in (.3, .5, .7) for n in (8, 12, 16)]
chain = dict(N=N.tolist(), tz=tz, law=law, slope=float(np.polyfit(N[5:], np.log(tz[5:]), 1)[0]), slope_law=float(np.log(r)), ratio=far)
say('whisper / law at 8, 12, 16 floors for r = .3, .5, .7:', np.round(far, 4), ' slope', round(chain['slope'], 4), 'law', round(chain['slope_law'], 4))

# ---------- the cone on every face
M = 24; k = np.linspace(-1.6, 1.6, 65 if Q else 129); cone = dict(k=k.tolist(), edge=float(np.arccos(1 - (t2 - t1) / t3)), s=s0, floors=M)
for name, J in (('bare', 0.), ('magnet', J8)):
    E, U = np.linalg.eigh(film(k, 0. * k, np.full(M, J)) + (np.diag(np.repeat(np.r_[np.full(M // 2, -1e-7), np.full(M // 2, 1e-7)], 4)) if J == 0 else 0)); w = (abs(U) ** 2).reshape(len(k), M, 4, 4 * M).sum(2); out = 2 * M; s = slice(out - 22, out + 22)
    cone[name] = dict(E=np.round(E[:, s], 5).tolist(), low=np.round(w[:, :M // 2].sum(1)[:, s], 4).tolist(), face=np.round((w[:, 0] + w[:, -1])[:, s], 4).tolist())
m = 24; q = np.linspace(-.6, .6, 13); X, Y = np.meshgrid(q, q); ok = t1 + t3 * (2 - np.cos(X) - np.cos(Y)) < .9 * t2; E = np.linalg.eigvalsh(film(X[ok], Y[ok], np.zeros(m))); law = s0 * np.hypot(np.sin(X[ok]), np.sin(Y[ok]))
cone['miss'] = float(abs(np.sort(E[:, 2 * m:2 * m + 2], 1) - law[:, None]).max()); say(f'cone of a face, {ok.sum()} momenta: largest difference from s |sin k| =', cone['miss'], ' ends at k =', round(cone['edge'], 3))

# ---------- four levels at the centre
Js = np.linspace(-.3, .3, 61); n4 = 3; E = np.array([np.linalg.eigvalsh(film(0., 0., np.full(n4, J)))[2 * n4 - 2:2 * n4 + 2] for J in Js]); law = np.sort(np.array([[a * near(n4) + c * J for a in (1, -1) for c in (1, -1)] for J in Js]), 1)
levels = dict(floors=n4, J=Js.tolist(), E=np.round(E, 6).tolist(), tz=near(n4), miss=float(abs(E - law).max())); say('four levels: largest difference from +-tz +-J =', levels['miss'])

# ---------- the current to the side in every floor
floors = {}; M = 8
for name, J in (('same', np.full(M, J8)), ('down', np.full(M, -J8)), ('opposite', np.r_[np.full(M // 2, J8), np.full(M // 2, -J8)])):
    s, gap = layers(J, N=48 if Q else 96); floors[name] = dict(J=J.tolist(), s=s.tolist(), sum=np.cumsum(s).tolist(), gap=gap); say(name, 'floors', np.round(s, 3), 'lower half', round(float(s[:M // 2].sum()), 4), 'all', round(float(s.sum()), 5))

# ---------- the whole number of the film
n = [1, 2, 3, 4, 5, 6]; Jm = np.linspace(-.42, .42, 22 if Q else 43); C, G = [], []
for a in n:
    c = [chern(lambda x, y: film(x, y, np.full(a, J)), 2 * a, 16 if a > 3 else 24) for J in Jm]; C.append([round(u[0]) for u in c]); G.append([u[1] for u in c]); say(a, 'floors, tz', round(near(a), 4), ''.join({-1: '-', 0: '0', 1: '+'}[x] for x in C[-1]), 'far from whole', round(max(abs(u[0] - round(u[0])) for u in c), 9))
law = [[-(np.sign(J - near(a)) + np.sign(J + near(a))) / 2 for J in Jm] for a in n]; bad = int(sum(x != y for p, w in zip(C, law) for x, y in zip(p, w))); say('map:', len(n) * len(Jm), 'films, against the law:', bad)
json.dump(dict(P=P, r=r, J=J8, chain=chain, cone=cone, levels=levels, floors=floors, map=dict(N=n, J=Jm.tolist(), C=C, gap=G, tz=[near(a) for a in n], bad=bad)), open(sys.argv[1], 'w')); say('done')
