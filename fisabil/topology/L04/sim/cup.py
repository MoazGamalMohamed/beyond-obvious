"""cup.py OUT : one full turn cannot be undone, two can (Lecture 4).
Rotations are written as unit vectors q of four numbers: q and -q are the same rotation; the turn by the angle a about the axis n is (cos(a/2), n sin(a/2)).
A cube hangs in the middle of a ball on ribbons that are fixed outside. The cube turns about the vertical by the angle a; the piece of a ribbon at the distance r (0 = cube, 1 = outside) has turned by R(r, a).
Two full turns, a from 0 to 4 pi, are one great circle of the q. It is moved over the pole of the sphere of the q until it is a point (a circle cannot be caught on a ball: Lecture 3). The program checks:
   the ribbon is fixed outside and follows the cube inside; neighbouring pieces are always close (nothing tears); after two turns every piece is back where it was
   one turn: the path of q starts at 1 and ends at -1. For 2000 random smooth changes of the path with fixed ends the last q is followed step by step: it always stays -1, so one turn never becomes no turn"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cup'; quick = 'quick' in sys.argv
mul = lambda p, q: np.stack([p[..., 0] * q[..., 0] - p[..., 1] * q[..., 1] - p[..., 2] * q[..., 2] - p[..., 3] * q[..., 3], p[..., 0] * q[..., 1] + p[..., 1] * q[..., 0] + p[..., 2] * q[..., 3] - p[..., 3] * q[..., 2], p[..., 0] * q[..., 2] - p[..., 1] * q[..., 3] + p[..., 2] * q[..., 0] + p[..., 3] * q[..., 1], p[..., 0] * q[..., 3] + p[..., 1] * q[..., 2] - p[..., 2] * q[..., 1] + p[..., 3] * q[..., 0]], -1)


def ribbon(r, a):                                                                     # q at the distance r when the cube has turned by a: circles through the point 1 that shrink, u = 0 great circle, u = pi/2 a point
    r, a = np.broadcast_arrays(np.asarray(r, float), np.asarray(a, float)); u = np.pi / 2 * r * r * (3 - 2 * r); c, s = np.cos(u), np.sin(u); return np.stack([s * s + c * c * np.cos(a / 2), s * c * (1 - np.cos(a / 2)), 0 * a, c * np.sin(a / 2)], -1)


def matrix(q): w, x, y, z = np.moveaxis(q, -1, 0); return np.stack([np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], -1), np.stack([2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], -1), np.stack([2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1)], -2)


if __name__ == '__main__':
    t0 = time.time(); r = np.linspace(0, 1, 201); a = np.linspace(0, 4 * np.pi, 401); q = ribbon(r[None], a[:, None]); R = matrix(q); I = np.eye(3); one = np.array([1., 0, 0, 0])
    cube = np.stack([np.stack([np.cos(a), -np.sin(a), 0 * a], -1), np.stack([np.sin(a), np.cos(a), 0 * a], -1), np.stack([0 * a, 0 * a, 1 + 0 * a], -1)], -2); print('length of q: %.1e from 1;  at the cube: %.1e from a plain turn about the vertical;  outside: %.1e from rest' % (abs(np.linalg.norm(q, axis=-1) - 1).max(), abs(R[:, 0] - cube).max(), abs(R[:, -1] - I).max()))
    print('largest step between neighbours along the ribbon %.4f, in time %.4f (grid 201 x 401; half of it on a grid twice as fine: %.4f, %.4f)' % (abs(np.diff(R, axis=1)).max(), abs(np.diff(R, axis=0)).max(), *(lambda S: (abs(np.diff(S, axis=1)).max(), abs(np.diff(S, axis=0)).max()))(matrix(ribbon(np.linspace(0, 1, 401)[None], np.linspace(0, 4 * np.pi, 801)[:, None])))))
    print('after two turns: %.1e from the start on the whole ribbon;  after one turn the middle of the ribbon is away by %.2f' % (abs(R[-1] - I).max(), abs(R[200, 100] - I).max()))
    g = np.random.default_rng(6); M = 200 if quick else 2000; s = np.linspace(0, 1, 201); worst = 0; ends = []
    for _ in range(M):                                                                 # change the path of rotations of one turn smoothly, ends fixed; then follow q by continuity
        k = np.arange(1, 5); f = np.sin(np.pi * np.outer(s, k)) @ (g.normal(size=(4, 3)) / k[:, None]) * g.uniform(.3, 2.5); n = np.linalg.norm(f, axis=1, keepdims=True) + 1e-300; d = np.concatenate([np.cos(n / 2), np.sin(n / 2) * f / n], 1); p = mul(d, np.stack([np.cos(np.pi * s), 0 * s, 0 * s, np.sin(np.pi * s)], -1)); P = matrix(p); w = p[0].copy()
        for i in range(1, len(s)): v = p[i] * g.choice([-1, 1]); v = v if v @ w > 0 else -v; w = v                                                                                            # the sign of q is thrown away at every step and found again from the neighbour
        ends.append(float(w[0])); worst = max(worst, abs(P[-1] - I).max())
    print('one turn, %d random smooth changes: the path is closed (%.1e), and its q ends at %+.6f to %+.6f' % (M, worst, min(ends), max(ends))); json.dump(dict(ends=[min(ends), max(ends)], M=M), open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
