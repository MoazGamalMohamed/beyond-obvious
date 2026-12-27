"""dance.py OUT.json : two equal particles in a plane change places; the number of half turns of the arrow between them

r(t) = arrow from the first to the second, from (1, 0) to (-1, 0): the two places are the same afterwards. Its angle, followed without jumps, has turned by n half turns; n is a whole (odd) number for every dance in which the two never meet.
bend    one dance is bent slowly into another: n and the smallest distance on the way. n can change only where the distance is zero
space   the same bending in space, one step up in the middle of the dance: the distance never falls to zero, although the dance ends as the opposite one: in space the number has no meaning
random  2000 random dances (sums of a few waves): n is always a whole number; how often each number comes"""
import json, sys
import numpy as np

t = np.linspace(0, 1, 6001)


def turns(z): """half turns of the closed or half closed way z(t) in the plane (complex numbers)"""; return float(np.angle(z[1:] / z[:-1]).sum() / np.pi)


def way(n, wob=0., k=3): """smooth dance with n half turns (n odd), radius wavering by wob"""; return np.exp(1j * np.pi * n * t) * (1 + wob * np.sin(k * np.pi * t))


if __name__ == '__main__':
    R = {}; A, B = way(3, .25, 4), way(-3, .35, 5); S = np.linspace(0, 1, 481); n, d, d3 = [], [], []
    for s in S:
        z = (1 - s) * A + s * B; up = 1.2 * np.sin(np.pi * t) * np.sin(np.pi * s); n.append(turns(z)); d.append(float(abs(z).min())); d3.append(float(np.sqrt(abs(z) ** 2 + up ** 2).min()))
    n = np.array(n); j = [float(S[i]) for i in range(1, len(S)) if abs(n[i] - n[i - 1]) > .5]; near = [min(d[max(0, int(round(x * 480)) - 2):int(round(x * 480)) + 2]) for x in j]
    R['bend'] = dict(s=S.round(5).tolist(), n=n.round(3).tolist(), d=np.round(d, 4).tolist(), d3=np.round(d3, 4).tolist(), jumps=j, near=near); print('bending: n from', n[0].round(6), 'to', n[-1].round(6), 'farthest from a whole number %.1e' % abs(n - n.round()).max(), 'jumps at s =', np.round(j, 3), 'smallest distance there', np.round(near, 4), 'in space never below %.3f' % min(d3))
    rng = np.random.default_rng(2); N = []; worst = 0
    for _ in range(2000):
        z = np.exp(1j * np.pi * t); c = (rng.normal(size=5) + 1j * rng.normal(size=5)) * .8 / np.arange(1, 6); z = z + sum(c[k] * np.sin((k + 1) * np.pi * t) for k in range(5)); m = turns(z); worst = max(worst, abs(m - round(m))); N.append(round(m))
    N = np.array(N); R['random'] = {str(k): int((N == k).sum()) for k in sorted(set(N.tolist()))}; R['worst'] = float(worst); print('2000 random dances: numbers', R['random'], 'farthest from a whole number %.1e' % worst)
    json.dump(R, open(sys.argv[1], 'w'))
