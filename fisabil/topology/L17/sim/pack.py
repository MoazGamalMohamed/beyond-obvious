"""pack.py RESULTS OUT.json : the numbers of the three simulations of Lecture 17 in the short form that the board pages read. Films are kept as bytes, every second picture of the packet."""
import base64, json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist()
P, S, G = (J(n) for n in ('packet', 'sea', 'guards')); bytes_ = lambda a: base64.b64encode(np.asarray(a, dtype=np.uint8).tobytes()).decode()


def film(rec):
    """every second picture of the packet as the board shows it: the push goes up the board, the left of the push is on the left. First row = lowest"""
    a = np.asarray(rec['pic'])[::2, :, ::-1]; return dict(n=a.shape[0], nx=a.shape[2], ny=a.shape[1], box=rec['box'], d=bytes_(a))


def signed(a, top):
    """pictures with both signs: 128 = zero, 255 = the amount top; square root of the amount, so that faint parts are seen"""
    a = np.asarray(a, float); return bytes_(np.round(128 + 127 * np.sign(a) * np.sqrt(np.clip(abs(a) / top, 0, 1))))


out = dict(packet=dict(par=P['par'], up=r(P['up'], 3), down=r(P['down'], 3), flat=r(P['no turn'], 3)[::6], fan=r(P['fan']), slope=round(P['slope'], 3), push=r(P['push']), free=r(P['free']), film_up=film(P['film up']), film_down=film(P['film down'])))
out['sea'] = dict(curve=r(S['curve']), push=r(S['push']), shore=r(S['shore']), low=r(S['low']), two=r(S['two']), turn=r(S['turn']), hole=r(S['hole']), both=dict(v=r(S['both']['v'], 2), s=r(S['both']['s'])), bands=r(S['bands'], 3))
top = max(np.abs(np.array(f['F'])).max() for f in G['film']); N = len(G['film'][0]['F'])
out['guards'] = dict(par=G['par'], count=r(G['count']), petal=r(G['petal'], 3), level={k: r(v) for k, v in G['level'].items()}, turn=r(G['turn']), map={k: r(v) for k, v in G['map'].items()}, path=dict(u=r(G['path']['u'], 3), **{k: r(G['path'][k], 3) for k in ('antiferro', 'alter')}),
                     film=dict(n=len(G['film']), N=N, half=1.8, top=round(float(top), 3), theta=r([f['theta'] for f in G['film']], 2), phi=r([f['phi'] for f in G['film']], 2), s=r([f['s'] for f in G['film']]), shore=[r(f['shore'], 3) for f in G['film']], d=signed(np.swapaxes([f['F'] for f in G['film']], 1, 2), top)))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
