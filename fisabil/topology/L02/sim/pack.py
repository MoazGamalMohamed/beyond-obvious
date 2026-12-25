"""pack.py SIMDIR OUT.json : everything the pictures of Lecture 2 need, in one small file (angles and densities as bytes, base64).
SIMDIR holds the results of vortex.py (vortex.json, or the four parts v_disc, v_rest, v_flow, v_gl .json), xy.py (mc.json, corr.json, warm.npz) and sheet.py (sheet.npz). What is missing is left out and named."""
import sys, os, json, base64, numpy as np
D, OUT = sys.argv[1:3]; o, miss = {}, []; P = lambda f: os.path.join(D, f); b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
rd = lambda a, n=4: [round(float(x), n) for x in a]
v = {}; [v.update(json.load(open(P(f)))) for f in ('vortex.json', 'v_disc.json', 'v_rest.json', 'v_flow.json', 'v_gl.json') if os.path.exists(P(f))]
for k in ('disc', 'rest', 'split', 'flow', 'gl'):
    if k not in v: miss.append(k)
if 'disc' in v: o['disc'] = {k: (rd(x) if isinstance(x, list) else round(x, 4)) for k, x in v['disc'].items()}
for k in ('rest', 'split'):
    if k in v: o[k] = v[k]
if 'flow' in v: f = v['flow']; o['flow'] = dict(Tc=round(f['Tc'], 5), T=rd(f['T'], 5), Js=rd(f['Js'], 5), lines={k: dict(l=rd(q['l'], 3), K=rd(q['K']), y=rd(q['y'], 5)) for k, q in f['lines'].items()})
if 'gl' in v: o['gl'] = [{k: (rd(x) if isinstance(x, list) else x) for k, x in q.items()} for q in v['gl'] if q['kappa'] in (2, 5, 20)]
if os.path.exists(P('corr.json')):
    R = json.load(open(P('corr.json'))); r = [1, 2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40, 50, 64]; r = [x for x in r if x < len(R[0]['G'])]
    o['corr'] = dict(r=r, T=[q['T'] for q in R], C=[rd([q['G'][x] for x in r], 5) for q in R], eta=rd([q['T'] / (2 * np.pi * q['rho']) if q['rho'] > .05 else 0 for q in R]), slope=rd([q['eta'] for q in R]), xi=rd([q['xi'] for q in R], 3), A=rd([q['A'] for q in R]))
else: miss.append('corr')
if os.path.exists(P('mc.json')):
    R = json.load(open(P('mc.json'))); L = sorted({q['L'] for q in R}); T = sorted({q['T'] for q in R}); g = {(q['L'], q['T']): q for q in R}
    o['mc'] = dict(L=L, T=T, rho=[rd([g[l, t]['rho'] for t in T]) for l in L], drho=[rd([g[l, t]['drho'] for t in T], 5) for l in L], nv=[rd([g[l, t]['nv'] for t in T], 5) for l in L], m=[rd([g[l, t]['m'] for t in T]) for l in L])
else: miss.append('mc')
if os.path.exists(P('warm.npz')):
    w = np.load(P('warm.npz')); print('warm:', {k: w[k].shape for k in w.files})
    a = w['a'] if 'a' in w.files else w[w.files[0]]; T = w['T'] if 'T' in w.files else w[w.files[1]]; n = len(a); s = max(1, n // 240); a = a[::s]; T = T[::s]; N = a.shape[1]; a8 = (np.mod(a, 2 * np.pi) / (2 * np.pi) * 256).astype(np.uint8)
    wr = lambda d: d - 2 * np.pi * np.round(d / (2 * np.pi)); r, u = np.roll(a, -1, 2), np.roll(a, -1, 1); c = np.roll(u, -1, 2); q = np.rint((wr(r - a) + wr(c - r) + wr(u - c) + wr(a - u)) / (2 * np.pi)).astype(int)
    o['warm'] = dict(N=N, frames=len(a), T=rd(T, 4), a=b64(a8), V=[[[int(i), int(j), int(q[k, i, j])] for i, j in zip(*np.nonzero(q[k]))] for k in range(len(a))])
else: miss.append('warm')
if os.path.exists(P('sheet.npz')):
    w = np.load(P('sheet.npz')); f, b = w['psi'].astype(np.float32), w['b'].astype(np.float32); s = max(1, len(f) // 150); f, b, H, Z = f[::s], b[::s], w['H'][::s], w['N'][::s]; bm = float(np.nanmax(b))
    o['sheet'] = dict(N=f.shape[1], frames=len(f), side=float(w['side']), h=float(w['h']), kappa=float(w['kappa']), H=rd(H, 4), Z=[int(x) for x in Z], f=b64((np.clip(f, 0, 1) * 255).astype(np.uint8)), b=b64((np.clip(b / bm, 0, 1) * 255).astype(np.uint8)), bmax=round(bm, 4), lx=rd(w['lx'], 3), lb=rd(w['lb']), lth=rd(w['lth']), show=int(w['show']) // s)
else: miss.append('sheet')
json.dump(o, open(OUT, 'w'), separators=(',', ':')); print('parts:', ', '.join(o), '| missing:', ', '.join(miss) or 'none', '| %.1f MB' % (os.path.getsize(OUT) / 1e6))
