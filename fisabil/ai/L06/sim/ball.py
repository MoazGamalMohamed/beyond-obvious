"""ball.py OUT.json: a ball with the drag of air is thrown at a ring. The program of the flight runs on the machine of tape.py; the two numbers of the throw go down the slope of the miss."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from tape import T
GX, GY, N, DT, k, g = 6.0, 1.05, 120, .01, .021, 9.81          # ring 6 m away, 1.05 m above the hand (3.05 m and 2 m); flight 1.2 s; drag k v^2 per unit mass: rho C A / 2m = 1.2*.48*.045/(2*.62)
def fly(vx, vy, path=None):
    x = y = 0.
    for i in range(N): s = (vx ** 2 + vy ** 2) ** .5; ax, ay = s * vx * -k, s * vy * -k - g; x, y = x + vx * DT, y + vy * DT; vx, vy = vx + ax * DT, vy + ay * DT; path is None or path.append([float(getattr(x, 'v', x)), float(getattr(y, 'v', y))])
    return x, y
def miss(vx, vy): x, y = fly(vx, vy); return (x - GX) ** 2 + (y - GY) ** 2
v = np.array([3., 5.]); eta = .3; hist = []
for it in range(12):
    p = []; fly(*v, p); a, b = T(v[0]), T(v[1]); L = miss(a, b); L.backward(); g_ = np.array([float(a.g), float(b.g)]); h = 1e-5; c = np.array([(miss(v[0] + h, v[1]) - miss(v[0] - h, v[1])) / 2 / h, (miss(v[0], v[1] + h) - miss(v[0], v[1] - h)) / 2 / h])
    hist.append(dict(v=v.tolist(), L=float(L.v), g=g_.tolist(), path=[[0, 0]] + p[4::5])); print('throw %2d: vx %.3f vy %.3f  miss %.4f m  gradient %s  checker differs by %.0e' % (it, *v, float(L.v) ** .5, g_.round(3), abs(c - g_).max())); v = v - eta * g_
print('operations of one flight:', len(L.order())); free = [GX / 1.2, (GY + g * 1.2 ** 2 / 2) / 1.2]; print('without air: %.3f %.3f' % tuple(free))
json.dump(dict(hist=hist, ops=len(L.order())), open(sys.argv[1], 'w'))
