"""pack.py RESULTS sim.json : the results of the five programs in the small form the board pages read (bytes as base64)."""
import sys, json, base64, os, numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
rd = lambda x, n=4: [rd(v, n) for v in x] if isinstance(x, (list, tuple)) else None if x is None else round(float(x), n)
if os.path.exists(D + 'pendulum.json'): J = json.load(open(D + 'pendulum.json')); S['pend'] = dict(dt=J['pair']['dt'], pair=rd(J['pair']['x'], 3), row=rd(J['row']['x'], 3), f=rd(J['pair']['f']), w0=rd(J['w0']))
if os.path.exists(D + 'wells.json'):
    J, Z = json.load(open(D + 'wells.json')), np.load(D + 'wells.npz'); A = Z['A']; S['wells'] = dict(one=rd(J['one']), a=rd(J['fan']['a'], 2), fan={k: rd(v) for k, v in J['fan']['N'].items()}, two=rd([J['two'][k] for k in ('E0', 't', 'E1', 't1')], 5), bridge=rd(J['bridge'], 5), row={k: dict(E=rd(v['E'], 5), F=rd(v['F'], 5)) for k, v in J['row'].items()})
    r = J['ring']; S['ring'] = dict(N=r['N'], E0=rd(r['E0'], 5), t=rd(r['t'], 5), angle=rd(r['angle'], 5), E=rd(r['E'], 5), x=rd(r['x'], 3), re=rd(r['re'], 5), im=rd(r['im'], 5), pick=rd(r['pick'], 5))
    S['light'] = dict(nq=A.shape[0], ne=A.shape[1], q=rd([Z['q'][0], Z['q'][-1]]), e=rd([Z['e'][0], Z['e'][-1]]), A=b64(255 * np.clip(A / np.percentile(A, 99.7), 0, 1) ** .6))
if os.path.exists(D + 'push.json'): J = json.load(open(D + 'push.json')); S['push'] = dict(TB=rd(J['TB_ms'], 2), T=rd(J['T']), v=rd(J['v']), vb=rd(J['vb']), x=rd(J['x_um'], 3), vR=rd(J['vR_mm'], 3), a=rd(J['a_nm'], 1), band=rd(J['band'][0][::4]) and [rd(J['band'][0][::4]), rd(J['band'][1][::4])], free=rd(J['free']), g=rd(J['g'][::2]), peaks=[dict(t=p['t'], F=p['F'][::2]) for p in J['peaks']])
if os.path.exists(D + 'fill.json'): J = json.load(open(D + 'fill.json')); S['fill'] = dict(N=J['N'], T=rd(J['T']), n=J['n'], C=rd(J['C']), top=rd(J['top']), fill=rd(J['fill']))
if os.path.exists(D + 'roads.json'): J = json.load(open(D + 'roads.json')); S['roads'] = dict(Q=J['Q'], share=J['share'], gap=J['gap'], map=J['map'], other={k: v for k, v in J.items() if k not in ('Q', 'share', 'gap', 'map') and len(json.dumps(v)) < 6000})
json.dump(S, open(out, 'w')); print({k: len(json.dumps(v)) for k, v in S.items()})
