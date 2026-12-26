"""pack.py RESULTS OUT.json : the numbers of the five simulations of Lecture 16 in the short form that the board pages read. Films are kept as bytes, every second picture."""
import base64, json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist()
F, M, S, P, H = (J(n) for n in ('fountain', 'map', 'street', 'push', 'shake')); bytes_ = lambda a: base64.b64encode(np.asarray(a, dtype=np.uint8).tobytes()).decode()


def nice(x): return [nice(v) for v in x] if isinstance(x, list) else round(x, 4) if isinstance(x, float) else x                 # rows with words and numbers


def film(rec, **o):
    """every second picture of a film, brightest point = 255 in the whole film"""
    a = np.asarray(rec['pic'], float)[::2]; return dict(n=a.shape[0], ny=a.shape[1], nx=a.shape[2], d=bytes_(np.round(255 * a / a.max())), **o)


def signed(a):
    """a picture with both signs: 128 = zero, the largest amount = 255 (or 1)"""
    a = np.asarray(a, float); t = np.abs(a).max(); return dict(ny=a.shape[0], nx=a.shape[1], top=round(float(t), 4), d=bytes_(np.round(128 + 127 * a / t)))


def strip(b): return dict(height=r(b['height'], 1), rec=[[r(k, 4), r(e, 3), r(y, 1)] for k, e, y in b['rec']], low=b['low'], up=b['up'], **{k: b[k] for k in ('name', 'm', 's', 'phi') if k in b})          # step, energies, height of each state in the strip


out = {}
out['fountain'] = dict(bridge=r(F['bridge']), short=r(F['short']), t=r(F['t'], 3), t2=r(F['t2'], 4), mass=r(F['mass'], 4), border=r(F['border'], 3), count=F['count'],
                       map=[[b, w, None if b == 0 and w == 0 else int(round(c))] for b, w, c, *_ in F['map']])                      # at the middle of the map both cones are closed: no number there
out['map'] = dict(phi=r(M['map']['phi'], 3), m=r(M['map']['m'], 3), C=[[int(round(c)) for c in row] for row in M['map']['C']], border=r(M['border'], 3), closing=nice(M['closing']), valleys=nice(M['valleys']), half=nice(M['half']), overlap=nice(M['overlap']))
out['curv'] = dict(q=r(M['picture']['q'], 3), mass=signed(M['picture']['mass']), shortcut=signed(M['picture']['shortcut']))
out['bands'] = [strip(b) for b in S['bands']]; out['seam'] = strip(S['seam'])
out['walk'] = [film(w, C=w['C'], T=w['T'], box=r(w['box'], 1), hole=r(w['hole'], 1), near=r(np.array(w['near'])[::2], 3)) for w in S['walk']]
out['rough'] = dict(table=[[v['kind'], v['r'], r(v['back'], 4)] for v in S['rough']], films=[film(v, kind=v['kind'], r=v['r'], T=v['T'], v=r(v['v'], 3)) for v in S['rough'] if v['r'] == 3.5])
out['push'] = dict(s=P['s'], T=P['T'], round=P['round'], stairs=r(P['stairs'], 4), angle=r(P['angle'], 4), film=[dict(m=v['m'], phi=v['phi'], end=r(v['end'], 4), rows=r(v['rows'], 2), film=r(v['film'], 4), count=r(v['count'], 4)) for v in P['film']])
out['shake'] = dict(a=H['a'], w=H['w'], m0=r(H['m0']), tips=nice(H['tips']), curve=r(H['curve'], 4), light=r(H['light'], 5), hamburg=r(H['hamburg'], 4))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
