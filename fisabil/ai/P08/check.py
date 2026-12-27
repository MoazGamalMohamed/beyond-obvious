"""check.py OUT.json : every number of problem video 8 (Lectures 15 and 16), made by programs that do not use the formula of the solution. Needs only NumPy; about three seconds."""
import base64, itertools, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L16', 'sim'))
from cnn import Walk, Net, Rect
q = np.random.default_rng(3); R = {}
walk = lambda x, w: [int(sum(a * b for a, b in zip(w, x[i:]))) for i in range(len(x) - len(w) + 1)]
byte = lambda D, top: [*D.shape, base64.b64encode((128 + 127 * np.clip(D / top, -1, 1)).round().astype(np.uint8).tobytes()).decode()]
# 1  the second difference: in one walk, and in two
x = [0, 0, 2, 5, 5, 1]; R['curve'] = dict(once=walk(x, [1, -2, 1]), first=walk(x, [-1, 1]), twice=walk(walk(x, [-1, 1]), [-1, 1]), flat=walk([4] * 6, [1, -2, 1]), slope=walk([0, 1, 2, 3, 4, 5], [1, -2, 1]))
# 2  parameters and multiplications, counted one by one: every weight of every neuron at every place where its patch fits
places = sum(1 for i in range(40) for j in range(40) if i + 11 <= 40 and j + 11 <= 40); R['count'] = dict(places=places, old_parameters=(784 + 1) * 128 + (128 + 1) * 10, old_mult=sum(784 for _ in range(128)) + sum(128 for _ in range(10)),
    new_parameters=(121 + 1) * 64 + (64 + 1) * 10, new_mult=sum(121 * places for _ in range(64)) + 64 * 10)
# 3  the letter with two dots: pieces = right dot, left dot, bowl, a third dot above
R['ta'] = {''.join(map(str, c)): max(c[0] + c[1] + c[2] - c[3] - 2.5, 0) for c in itertools.product((0, 1), repeat=4)}; R['ta_without'] = {''.join(map(str, c)): max(c[0] + c[1] + c[2] - 2.5, 0) for c in itertools.product((0, 1), repeat=4)}
R['and'] = {m: sum(sum(c) - m + .5 > 0 for c in itertools.product((0, 1), repeat=m)) for m in range(1, 9)}   # how many of the 2^m cases shout: must be 1
# 4  how far do n small layers see, and how many weights (8 channels): touch the points one by one
def seen(n, F): N = Net([Walk(1, 1, F, q) for _ in range(n)]); x = q.random((1, 1, 21, 21)); s = N.ahead(x)[0, 0, 10, 10]; return int(sum(abs(N.ahead(x + (np.arange(21) == c)[:, None] * (np.arange(21) == 10))[0, 0, 10, 10] - s) > 1e-6 for c in range(21)))
R['small'] = {f'{n}x{F}': [seen(n, F), int(sum(Walk(8, 8, F, q).P[0].size for _ in range(n)) / 64)] for n, F in ((1, 3), (2, 3), (3, 3), (1, 5), (1, 7))}
# "one of the two, not both" in two layers of one input line: dot above a, dot below b
R['either'] = {f'{a}{b}': max(a - b, 0) + max(b - a, 0) for a in (0, 1) for b in (0, 1)}
# 5  the message: by definition, moving every point a little; L = sum delta s
w, d = np.array([1., 2, -1]), np.array([1., 0, 2]); L = lambda x: float(d @ np.array([w @ x[i:i + 3] for i in range(3)])); x0 = q.random(5); R['message'] = [round((L(x0 + 1e-3 * e) - L(x0 - 1e-3 * e)) / 2e-3, 6) for e in np.eye(5)]
# 6  move then ask, against ask then move
def right(a, ring): b = np.roll(a, 1, 3); b[..., 0] = b[..., 0] if ring else 0; return b
def ask(x, W, ring):
    for w in W: p = np.pad(x, ((0, 0), (0, 0), (1, 1), (1, 1)), mode='wrap' if ring else 'constant'); x = np.maximum(np.einsum('bcijuv,uv->bcij', np.lib.stride_tricks.sliding_window_view(p, (3, 3), (2, 3)), w), 0)
    return x
x = q.random((1, 1, 28, 28)); W = [np.abs(q.normal(size=(3, 3))) * .22 for _ in range(4)]; R['edge'] = []; R['noise'] = byte(2 * x[0, 0] - 1, 1); R['ring'] = float(abs(ask(right(x, 1), W, 1) - right(ask(x, W, 1), 1)).max())
for n in range(1, 5): D = (ask(right(x, 0), W[:n], 0) - right(ask(x, W[:n], 0), 0))[0, 0]; R['edge'].append(dict(columns=[int(c) for c in np.where(abs(D).max(0) > 1e-9)[0]], middle=float(abs(D[:, n:28 - n]).max()), map=byte(np.sign(D) * abs(D) ** .4, abs(D).max() ** .4)))
print({k: v for k, v in R.items() if k not in ('noise', 'edge')}); print([(e['columns'], e['middle']) for e in R['edge']]); json.dump(R, open(sys.argv[1], 'w'))
