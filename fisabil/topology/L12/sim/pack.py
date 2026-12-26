"""pack.py RESULTS sim.json : the results of the six programs of Lecture 12 in the small form the board pages read.
  python3 hills.py RESULTS/hills.json; python3 walk.py RESULTS/walk.json; python3 lakes.py RESULTS/lakes.json; python3 ring.py RESULTS/ring.json; python3 bar.py RESULTS/bar.json
  python3 dust.py RESULTS/dust.json 48; python3 pack.py RESULTS sim.json"""
import base64, json, sys
import numpy as np

D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}; R = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()


def b64(a, lo, hi, t=np.uint8):
    """value = lo + number / largest number * (hi - lo)"""
    return dict(d=base64.b64encode(np.round((np.clip(a, lo, hi) - lo) / (hi - lo) * np.iinfo(t).max).astype(t).tobytes()).decode(), lo=float(lo), hi=float(hi), shape=list(np.shape(a)))


half = lambda a: a.reshape(a.shape[0] // 2, 2, a.shape[1] // 2, 2, *a.shape[2:]).mean((1, 3)); J = {k: json.load(open(f'{D}{k}.json')) for k in ('hills', 'walk', 'lakes', 'ring', 'bar', 'dust')}; Z = {k: np.load(f'{D}{k}.npz') for k in ('hills', 'walk', 'ring')}

# 225 states on a rough ground: the ground, the energies, the mean height of the ground under every state, and some of the states (first index = x, second = y)
H, z = J['hills'], Z['hills']; w = H['w']; U, P, e = z['U'] / w, z['R'].astype(float), z['E'] / w; under = (P * U[..., None]).sum((0, 1)) / P.sum((0, 1)); pick = np.argsort(e)[np.linspace(4, 220, 28).astype(int)]          # heights and energies in units of hbar w
S['hills'] = dict(S=H['S'], l=H['l'], U=b64(U, U.min(), U.max()), E=R(e), under=R(under), pick=R(e[pick]), R=b64(np.moveaxis(half(P), -1, 0)[pick] / 255, 0, 1)); print('ground under a state against its energy: largest difference %.3f, rms %.3f; ground %.3f rms' % (abs(e - under).max(), (e - under).std(), U.std()))

# three packets: round a hill, round a valley, along the wall
W, z = J['walk'], Z['walk']; k = np.arange(0, 121, 2); pic = z['pic'][k].astype(float); S['walk'] = dict(NX=W['NX'], NY=W['NY'], l=W['l'], hill=W['hill'], valley=W['valley'], post=W['post'], r=W['r'], path=R(np.array(W['path'])[:, ::2], 2), high=R(np.array(W['high'])[:, ::2], 3), ground=b64(z['ground'], z['ground'].min(), z['ground'].max()), pic=b64(np.array([half(p) for p in pic]) / 255, 0, 1))

# the game: where the water wins, for sheets of five sizes
L = J['lakes']; S['lakes'] = dict(sizes=L['sizes'], q=[R(np.quantile(L['levels'][str(n)], np.linspace(.0025, .9975, 200))) for n in L['sizes']], spread=R(L['spread']), sheets=L['sheets'], draws=L['draws'])

# Laughlin's ring: some states of the first step at 11 moments, and how many electrons pass
G, z = J['ring'], Z['ring']; d, c = G['dirt'], G['clean']; f = z['dirt']; mv = np.array(d['move'])[:f.shape[3]]; one = np.array(d['E'])[:f.shape[3]] < 1; ix = np.arange(f.shape[3]); go = ix[one & (np.array(d['Q'])[-1][:f.shape[3]] * 0 + mv > .9)]; rest = ix[one & (abs(mv) < .05)]; go, rest = go[np.linspace(0, len(go) - 1, 4).astype(int)], rest[np.linspace(0, len(rest) - 1, 8).astype(int)]
S['ring'] = dict(LX=G['LX'], LY=G['LY'], l=G['l'], go=b64(np.array([[f[t][..., i] / f[..., i].max() for t in range(len(f))] for i in go]), 0, 1), rest=b64(np.array([[f[t][..., i] / f[..., i].max() for t in range(len(f))] for i in rest]), 0, 1), V=b64(z['V_dirt'], z['V_dirt'].min(), z['V_dirt'].max()), Q=R(d['Q'][-1]), time=R([q[59] for q in d['Q']]), move=R(mv[one]), clean=R(c['Q'][-1]), sum=[float(np.array(q['move'])[np.array(q['E'])[:len(q['move'])] < 1].sum()) for q in (d, c)], warm={k: dict(N=G[k]['warm']['N'], Q=G[k]['warm']['Q']) for k in ('dirt', 'clean')})

# the bar with six wires, and the dirt
B, U = J['bar'], J['dust']; ok = np.array(B['RL']) < 50; S['bar'] = dict(E=R(np.array(B['E'])[ok]), RH=R(np.array(B['RH'])[ok]), RL=R(np.array(B['RL'])[ok]), shape=B['shape']); S['dust'] = {k: U[k] for k in ('dirt', 'nu', 's', 'idle', 'spread', 'KT')}
json.dump(S, open(out, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
