"""pack.py RESULTS OUT.json : the numbers of the four simulations of Lecture 20 in the short form that the board pages read (thickness in nm, energies in meV, k in 1/nm). The pictures of the device are kept as bytes."""
import base64, json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist(); P, L, S, D = (J(n) for n in ('lifts', 'line', 'strip', 'device')); l, n, f = P['ladder'], P['needle'], S['film']
out = dict(ladder=dict(d=r(np.array(l['d']) / 10, 2), E1=r(1e3 * np.array(l['E1']), 2), H1=r(1e3 * np.array(l['H1']), 2)), dc=round(P['dc'] / 10, 2), limits={k: r(1e3 * np.array(v), 0) for k, v in P['limits'].items()}, two=[dict(d=t['d'] / 10, m=round(1e3 * t['m'], 2), v=round(t['v'], 3)) for t in P['two']])
out['needle'] = dict(K=r(10 * np.array(n['K']), 4), thin=r(n['55']['share']), thick=r(n['73']['share']))
out['strip'] = dict(W=f['W'] / 10, k=r(10 * np.array(f['k']), 4), y=r(np.array(f['y']) / 10, 1), frames=[dict(d=q['d'] / 10, m=round(1e3 * q['m'], 2), v=round(q['v'], 3), E=r(1e3 * np.array(q['E']), 2), edge=r(q['edge'], 3), place=r(100 * np.array(q['place']), 3)) for q in f['frames']])
h = len(L['y']) // 2; out['line'] = dict(x=r(np.array(L['y'][h:]) / 10 - L['y'][h] / 10, 1), d=r(np.array(L['d'][h:]) / 10, 3), share=r(L['share'][h:], 5), gap=r(1e3 * np.array(L['gap']), 2), inside=r(1e3 * np.array(L['inside']), 2))      # one of the two lines: thick on the left, thin on the right
W = np.array([q['w'] for q in sorted(D['map'], key=lambda q: q['d'])]); top = np.percentile(W[-1], 99.); B = (np.clip(W / top, 0, 1) * 255).round().astype(np.uint8).transpose(0, 2, 1); m = lambda k: r([np.mean([e[k] for e in q['each']]) for q in D['thick']])      # picture: row 0 = lower side
out['device'] = dict(d=[q['d'] / 10 for q in D['thick']], G=m('G'), up=m('up'), down=m('down'), sixth=m('sixth'), third=m('third'), seven=r(list(D['seven'].values())), film=dict(n=len(B), nx=B.shape[2], ny=B.shape[1], d=base64.b64encode(B.tobytes()).decode()))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
