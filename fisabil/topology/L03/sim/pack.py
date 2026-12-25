"""pack.py SIMDIR OUT.json : everything the pictures of Lecture 3 need, in one small file.
Films of arrows: two bytes an arrow (angle in the plane, height m_z), base64. Films of the electron wave: one picture that holds all frames side by side.
SIMDIR holds the results of magnet.py (relax.npz, bound_stairs.npz, bound_fall.npz, death.npz, profile.json, bound.json, death.json, phases.json),
electron.py (kick.json, look_*.npz, turn.json) and move.py (move.npz, move.json). What is missing is left out and named."""
import sys, os, io, json, base64, numpy as np
from PIL import Image
D, OUT = sys.argv[1:3]; o, miss = {}, []; P = lambda f: os.path.join(D, f); b64 = lambda b: base64.b64encode(b).decode(); rd = lambda a, n=4: [round(float(x), n) for x in np.ravel(a)]


def film(m, step=1):                                                    # m: frames x N x M x 3 -> bytes, row 0 at the bottom of the picture
    m = np.asarray(m[::step], np.float32); m = m / np.linalg.norm(m, axis=-1, keepdims=True).clip(1e-6); a = np.rint(np.mod(np.arctan2(m[..., 1], m[..., 0]), 2 * np.pi) / (2 * np.pi) * 256).astype(int) % 256; z = np.rint((m[..., 2] + 1) * 127.5).astype(int)
    return dict(F=m.shape[0], N=m.shape[1], M=m.shape[2], a=b64(a.astype(np.uint8).tobytes()), z=b64(z.astype(np.uint8).tobytes()))


def waves(p, cols, lut, q=90):                                          # p: frames x X x Y (uint8, x along the wave) -> one coloured picture
    F, X, Y = p.shape; rows = -(-F // cols); S = np.zeros((rows * Y, cols * X), np.uint8)
    for k in range(F): S[(k // cols) * Y:(k // cols + 1) * Y, (k % cols) * X:(k % cols + 1) * X] = p[k].T[::-1]
    b = io.BytesIO(); Image.fromarray(lut[S]).save(b, 'JPEG', quality=q, subsampling=0); return dict(F=F, X=X, Y=Y, cols=cols, src='data:image/jpeg;base64,' + b64(b.getvalue()))


def lut():                                                              # black board -> blue -> pale: strength of the wave
    k = np.array([[0, 0, 0], [10, 44, 62], [36, 118, 156], [92, 200, 234], [214, 244, 252], [255, 255, 255]], float); x = np.linspace(0, 1, len(k)); u = np.linspace(0, 1, 256) ** .72; return np.stack([np.interp(u, x, k[:, i]) for i in range(3)], 1).round().astype(np.uint8)


J = lambda f: json.load(open(P(f))) if os.path.exists(P(f)) else miss.append(f)
Z = lambda f: np.load(P(f)) if os.path.exists(P(f)) else miss.append(f)
w = Z('relax.npz')
if w is not None:
    o['relax'] = film(w['m'], 2) | dict(Q=[int(x) for x in w['Q'][::2]], T=rd(w['T'][::2], 3), E=rd(w['E'][::2], 3)); o['last'] = film(w['last'][None]); S = np.asarray(w['S'], float); S = np.sqrt(S / S.max()); o['spots'] = dict(N=S.shape[0], M=S.shape[1], s=b64((S * 255).round().astype(np.uint8).tobytes()))
w = Z('bound_stairs.npz')
if w is not None: k = 2; o['stairs'] = film(w['m'], k) | dict(line=[rd(x) for x in w['line'][::k]])
w = Z('bound_fall.npz')
if w is not None: k = 3; n = len(w['m']); o['fall'] = film(w['m'], k) | dict(line=[rd(x) for x in w['line'][::k]])
w = Z('death.npz')
if w is not None: o['death'] = film(w['m']) | dict(line=[rd(x) for x in w['line']])
for n in ('minus', 'plus', 'ring'):
    w = Z(f'look_{n}.npz')
    if w is not None: p = w[n]; m = np.moveaxis(w[f'm_{n}'], 0, -1); o['wave_' + n] = waves(p, 8, lut()) | dict(knot=film(np.swapaxes(m, 0, 1)[None, ::4, ::4]))
j = J('kick.json')
if j: o['kick'] = {k: dict(Q=round(v['Q'], 3), kick=round(v['kick'], 4), P=[rd(x) for x in v['P'][::2]]) for k, v in j.items()}
j = J('profile.json')
if j: s = j['shape']; k = max(1, len(s['r']) // 400); o['profile'] = dict(D=j['D'], points=[[round(q['bd'], 3), round(q['R'] , 4)] for q in j['lattice']], curve=[[round(q['bd'], 4), round(q['R'], 4)] for q in j['curve']], r=rd(s['r'][::k], 3), mz=rd(s['mz'][::k], 3), rc=rd(s['rc'], 3), mzc=rd(s['mzc'], 3))
j = J('bound.json')
if j: o['bound'] = dict(size=[rd(x) for x in j['size']], c=round(j['c'], 4))
j = J('phases.json')
if j: o['phases'] = {k: j[k] for k in ('rows', 'line', 'cross', 'limit', 'continuum', 'disc') if k in j}
j = J('turn.json')
if j: o['turn'] = dict(cones=[rd(x) for x in j['cones']], octant=rd(j['octant']))
j = J('move.json')
if j: o['move'] = {k: dict(track=[rd(x, 3) for x in j[k]['track']], v=rd(j[k]['v'], 5), thiele=rd(j[k]['thiele'], 5)) for k in ('one', 'two')} | dict(mesh=[rd(x, 7) for x in j['mesh']])
w = Z('move.npz')
if w is not None: o['move1'] = film(w['one'][:, 0, ::2, ::2], 2); o['move2a'] = film(w['two'][:, 0, ::2, ::2], 2); o['move2b'] = film(w['two'][:, 1, ::2, ::2], 2)
json.dump(o, open(OUT, 'w'), separators=(',', ':')); print('parts:', ', '.join(o), '| missing:', ', '.join(miss) or 'none', '| %.1f MB' % (os.path.getsize(OUT) / 1e6)); [print(k, round(len(json.dumps(v)) / 1e6, 2), 'MB') for k, v in o.items() if len(json.dumps(v)) > 3e5]
