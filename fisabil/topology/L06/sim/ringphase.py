"""ringphase.py OUT : what the electron of Lecture 5 remembers after one round of the momentum ring (Lecture 6; Zak 1989, Atala et al. 2013).
  sheet   the crystal of Lecture 5, d(kx, ky) = ( -b sin kx, b sin ky, 1 + b (cos kx + cos ky) ), lower band. A slow push along y leads the electron once round the ring of ky, for 49 values of kx. Schroedinger's equation;
          phase after the round less the clock part, gamma(kx). Then kx goes round as well: by how many whole turns has gamma changed? For b = 1 (covering number 1) and b = 0.45 (covering number 0)
  chains  Munich 2013: two chains with alternating bridges t1, t2; the same two bridges in the other order. The difference of the two phases
  check   the same phases without any time: product of the overlaps of neighbouring states along the ring"""
import sys, json, time, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from slow import eig, lead, smooth, wrap, arrow
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ringphase'; quick = 'quick' in sys.argv; PI = np.pi
sheet = lambda b, kx: (lambda ky: np.stack([-b * np.sin(kx), np.broadcast_to(b * np.sin(ky), kx.shape), 1 + b * (np.cos(kx) + np.cos(ky))], -1))
chain = lambda t1, t2: (lambda k: np.array([[t1 + t2 * np.cos(k), t2 * np.sin(k), 0.]]))


def push(d, T): road = lambda u: d(2 * PI * smooth(u)); p0 = eig(road(0.), -1); psi, E, _ = lead(road, T, p0, n=120); return wrap(np.angle((p0.conj() * psi).sum(-1)) - E)       # lower level: its energy is -|d|


def still(d, n=400): s = eig(np.array([d(k) for k in 2 * PI * np.arange(n + 1) / n]), -1); s[-1] = s[0]; o = (s[:-1].conj() * s[1:]).sum(-1); return wrap(-np.angle(np.prod(o / np.abs(o), axis=0)))


if __name__ == '__main__':
    t0 = time.time(); R = {}; kx = np.linspace(-PI, PI, 25 if quick else 49)
    for name, b in (('b1', 1.), ('b045', .45)):
        g = push(sheet(b, kx), (400 if quick else 3000) * PI); s = still(sheet(b, kx)); u = np.unwrap(g); turns = (u[-1] - u[0]) / 2 / PI; R[name] = dict(kx=kx.tolist(), gamma=u.tolist(), still=(u + wrap(s - g)).tolist(), turns=float(turns)); print('b = %.2f: gamma(kx) turns by %+.4f while kx goes round once; against the product of overlaps: largest difference %.3f' % (b, turns, np.abs(wrap(s - g)).max()))
    a = [float(push(chain(*t), 400 * PI)[0]) for t in ((1., .4), (.4, 1.))]; R['chains'] = a; print('two chains: phases %.3f and %.3f, difference %.3f pi (Munich 2013: 0.97(2) pi)' % (*a, abs(wrap(a[1] - a[0])) / PI))
    q = np.linspace(-PI, PI, 97); R['loops'] = {n: [np.round((lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True))(sheet(b, np.array([k]))(x))[0], 4).tolist() for k in (-2.2, -1.1, 0., 1.1, 2.2) for x in q] for n, b in (('b1', 1.), ('b045', .45))}
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
