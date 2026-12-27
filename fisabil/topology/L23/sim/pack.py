"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 23 in the short form that the board pages read (energies in units of the strong bridge t2, tables as bytes in base64). The map of the top face of the broken crystal of Lecture 22 is computed here, because its picture is not stored with the results."""
import base64, json, os, sys
import numpy as np

R, O = sys.argv[1:3]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
C, T, A, H, P = (J(n) for n in ('corner', 'taps', 'arc', 'knob', 'trip'))


def table(a, power=1., top=None):
    """numbers from 0 to top as bytes; v = top * (byte / 255) ** (1 / power)"""
    a = np.asarray(a, float); top = float(top or a.max()); b = np.rint(255 * np.clip(a / top, 0, 1) ** power).astype(np.uint8); return dict(shape=list(b.shape), top=round(top, 4), power=power, d=base64.b64encode(b.tobytes()).decode())


S = C['0.03']; out = dict(rest=r(C['rest'], 4), K=A['K'])
out['corner'] = dict(sheets=r(S['sheets'], 5), points=r(np.array(S['points'])[:, [0, 2, 3, 4, 5, 6, 7]], 4), dice={k: C['dice'][k] for k in C['dice']})      # sheets: [gap found, gap of the formula]; points: [which, walk found (3), walk of the formula (3)]
out['census'] = {k: dict(points=q['points'], first=r(q['first'], 4) if q['first'] else []) for k, q in T['census'].items()}
out['growing'] = dict(r=r(T['growing']['r'], 3), flux=r(T['growing']['flux'], 4), apart=T['growing']['apart']); out['water'] = [r(x, 3) for x in T['lines']]
out['slices'] = dict(kz=r(A['slices']['kz'], 4), C=A['slices']['C']); out['strip'] = {k: dict(kz=A['strip'][k]['kz'], E=r(A['strip'][k]['E'], 3), front=r(A['strip'][k]['front'], 2)) for k in ('outside', 'between')}; out['strip']['kx'] = r(A['strip']['kx'], 3)
W = A['walls']; out['walls'] = dict(kx=W['kx'], kz=W['kz'], u=W['u'], line=r(W['line'], 4), maps=[table(np.array(a).T, .5, np.quantile(a, .997)) for a in W['A']])                    # rows = k_z
B = A['broken']; out['broken'] = dict(E=B['E'], points=r(B['points'], 4), paths=B['paths'])
from arc import TOP, broken, density, turned

g = np.linspace(-.8, .8, 161); M = density(turned(broken()[0], TOP), np.stack(np.meshgrid(g, g), -1), B['E'], .012); out['broken']['window'] = .8      # rows = second momentum
out['broken']['map'] = table(M, .5)
q = A['tear']; F = np.array([f['A'] for f in q['frames']]).transpose(0, 2, 1); out['tear'] = dict(window=q['window'], dm=r([f['dm'] for f in q['frames']], 4), gap=r([f['gap'] for f in q['frames']], 4), E=r([f['E'] for f in q['frames']], 4), points=[r(f['points'], 4) if f['points'] else [] for f in q['frames']], maps=table(F, .5, np.quantile(F, .998)))
out['knob'] = dict(rows=[dict(J=k['J'], K=k['K'], hall=round(k['hall'], 4), formula=round(k['formula'], 4), gap=round(k['gap'], 4)) for k in H['rows']], t1=H['t1'], t2=H['t2'])
f = P['film']; G = np.array(f['F']).transpose(0, 2, 1); out['trip'] = dict(L=P['L'], W=P['W'], K=P['K'], Q=P['Q'], v=P['v'], T=f['T'], home=f['home'], dt=f['dt'], back=r(f['back'], 3), mid=r(f['mid'], 2), k=r(f['k'], 3), film=table(G, .5, np.quantile(G, .999)), levels=[dict(W=k['W'], L=k['L'], way=round(k['way'], 2), formula=round(k['formula'], 2)) for k in P['levels']])
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
