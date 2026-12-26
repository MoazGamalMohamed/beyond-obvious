"""pictures.py BAR.json OUT.json [quick] : pictures of the electrons in the six-wire bar of bar.py, solved again with the wave kept.

clean    arrows up everywhere: six pictures, one for every wire that sends electrons in
flip     one film whose spots turn one after the other (33 shares): the map of the arrows, the electrons from wire 1, and what the meters show
walls    three of the 64 walls of bar.py: the one nearest to p = 1/2, one with a small and one with a large share; electrons from wire 2 and from wire 3, the last two wires before the wall"""
import base64, json, sys, time, numpy as np
from multiprocessing import Pool
from bar import J0, Bar, hills, noise, read, wall

Q = 'quick' in sys.argv; SEED = 7; b8 = lambda a: base64.b64encode(np.asarray(a, dtype=np.uint8).tobytes()).decode()


def one(a):
    kind, k = a
    if kind == 'clean': b = Bar(90, 36, w=8); T, d = b.between(b.matrix(J0), wave=k); return kind, k, d.T, None, None
    if kind == 'flip': b = Bar(90, 36, w=8); m = noise(90, 36, 4.6, SEED) < k; T, d = b.between(b.matrix(np.where(m, -J0, J0), hills(90, 36, 2., SEED, .15)), wave=0); return kind, k, d.T, m.T, read(T)
    b = Bar(84, 30); J, U = wall(b, k[0]); T, d = b.between(b.matrix(J, U), wave=k[1]); return kind, k, d.T, (J < 0).T, read(T)


def pack(L):
    """pictures as bytes; row 0 lies at the bottom; 255 = the brightest place of all of them (the wires themselves are cut at the brightness of the street)"""
    a = np.array(L); top = np.quantile(a, .985); a = np.clip(a / top, 0, 1); return dict(n=a.shape[0], ny=a.shape[1], nx=a.shape[2], d=b8(np.round(255 * a)))


if __name__ == '__main__':
    t0 = time.time(); B = json.load(open(sys.argv[1]))['wall']['each']; p = np.array([w[1] for w in B]); near = [int(B[int(np.argmin(abs(p - x)))][0]) for x in (.5, .12, .88)]
    ps = [round(float(x), 4) for x in np.linspace(0, 1, 9 if Q else 33)]; todo = [('clean', j) for j in range(6)] + [('flip', x) for x in ps] + [('wall', (s, j)) for s in near for j in (1, 2)]
    with Pool(4) as pool: R = pool.map(one, todo, chunksize=1)
    G = lambda k: [r for r in R if r[0] == k]; F, W = G('flip'), G('wall')
    out = dict(clean=pack([r[2] for r in G('clean')]), flip=dict(p=ps, film=pack([r[2] for r in F]), map=dict(n=len(F), ny=36, nx=90, d=b8(255 * np.array([r[3] for r in F]))), read=[{k: round(float(v), 3) for k, v in r[4].items()} for r in F]),
               walls=[dict(seed=s, p=round(float(p[[int(w[0]) for w in B].index(s)]), 3), film=pack([r[2] for r in W if r[1][0] == s]), map=dict(n=2, ny=30, nx=84, d=b8(255 * np.array([next(r[3] for r in W if r[1][0] == s)] * 2))), read={k: round(float(v), 3) for k, v in next(r[4] for r in W if r[1][0] == s).items()}) for s in near])
    json.dump(out, open(sys.argv[2], 'w')); print(f'{time.time() - t0:.0f} s', len(R), 'pictures; walls', [(w['seed'], w['p'], w['read']['up'], w['read']['down']) for w in out['walls']])
    for r in F[::4]: print(f"flipped {r[1]:.2f}: along {r[4]['up']:.2f} {r[4]['down']:.2f}  Hall {(r[4]['left'] + r[4]['right']) / 2:+.2f}")
