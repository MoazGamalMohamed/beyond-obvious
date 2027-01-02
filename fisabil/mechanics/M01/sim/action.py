"""action.py OUT.json : the action of a thrown ball, computed from its definition alone.

A path is a table of heights y_0, y_1, ..., y_N at equal time steps. The only physics given to the program is the definition

    S = sum over the steps of (T - U) dt,      T = m v^2 / 2,      U(y) = the potential energy,

with v = (change of height)/dt. Neither Newton's law, nor the parabola, nor any formula of the lecture is used to find a path.
The formulas of the board appear at the very end, for the comparison.

  1. the four paths of the lecture, and straight-line paths with more and more corners
  2. the action of a whole family of triangles (height h)
  3. the action of the true path plus a small deviation (three shapes)
  4. the search: a random path is improved point by point until no small change lowers S any more (gradient descent)
  5. the same program with another potential energy: a spring
  6. the same program with T + U in place of T - U
  7. the running meter: T, U, T - U and S along the flight"""
import json, sys
import numpy as np

M, G, TAU = 0.24, 10.0, 1.0                     # mass of the ball (kg), acceleration of gravity (m/s^2, rounded), duration of the flight (s)
K_SPRING, TAU_S = 0.24 * 2.2 ** 2, 1.0          # spring constant (N/m): the natural angular frequency is sqrt(k/m) = 2.2 rad/s
fall = lambda y: M * G * y                      # potential energy near the ground
spring = lambda y: .5 * K_SPRING * y ** 2       # potential energy of a spring


def action(y, tau=TAU, U=fall, sign=-1):
    """S of the path y (heights at equal time steps, straight lines in between). Simpson's rule in every step: exact for U up to the third power of y."""
    y = np.asarray(y, float); dt = tau / (len(y) - 1); v = np.diff(y) / dt; a, b = y[:-1], y[1:]
    mean_U = (U(a) + 4 * U((a + b) / 2) + U(b)) / 6
    return float(np.sum(.5 * M * v ** 2 + sign * mean_U) * dt)


def means(y, tau=TAU):
    dt = tau / (len(y) - 1); v = np.diff(y) / dt; a, b = np.asarray(y[:-1]), np.asarray(y[1:])
    return float(np.mean(.5 * M * v ** 2)), float(np.mean(M * G * (a + b) / 2))


def gradient(y, tau, U, sign, d=1e-5):
    """How much does S change when ONE point is moved by a little? Only the two steps beside the point are affected, so only they are added up again."""
    dt = tau / (len(y) - 1)
    def two(c): a, b = y[:-2], y[2:]; return (.5 * M * (((c - a) / dt) ** 2 + ((b - c) / dt) ** 2) + sign * ((U(a) + 4 * U((a + c) / 2) + U(c)) / 6 + (U(c) + 4 * U((c + b) / 2) + U(b)) / 6)) * dt
    return (two(y[1:-1] + d) - two(y[1:-1] - d)) / (2 * d)


def search(y, tau=TAU, U=fall, sign=-1, steps=20000, keep=()):
    """Every step moves each inner point a little in the direction that lowers S. The two ends never move."""
    y = y.copy(); dt = tau / (len(y) - 1); rate = .24 * dt / M; hist, frames = [], {}
    for k in range(steps + 1):
        if k in keep: frames[k] = y.copy()
        if k in keep or k % 50 == 0: hist.append([k, action(y, tau, U, sign)])
        y[1:-1] -= rate * gradient(y, tau, U, sign)
    return y, hist, frames


if __name__ == '__main__':
    out = {'m': M, 'g': G, 'tau': TAU}; t = np.linspace(0, TAU, 4001); par = .5 * G * t * (TAU - t)            # the parabola is used for comparison only
    tri = lambda h, n=4001: np.interp(np.linspace(0, TAU, n), [0, TAU / 2, TAU], [0, h, 0])
    out['paths'] = {k: [*means(y), action(y)] for k, y in {'rest': 0 * t, 'triangle 1.25 m': tri(1.25), 'triangle 2.5 m': tri(2.5), 'triangle 3.75 m': tri(3.75), 'parabola': par}.items()}
    out['corners'] = [[n, action(.5 * G * (s := np.linspace(0, TAU, n + 1)) * (TAU - s))] for n in (1, 2, 3, 4, 6, 8, 10, 20, 40)]
    hh = np.linspace(0, 3.2, 65); out['triangles'] = [[float(h), action(tri(h))] for h in hh]; out['best_h'] = float(hh[np.argmin([s for _, s in out['triangles']])])
    shapes = {'one': np.sin(np.pi * t), 'two': np.sin(2 * np.pi * t), 'bump': np.where(abs(t - .3) < .15, np.cos(np.pi * (t - .3) / .3) ** 2, 0)}; ee = np.linspace(-.5, .5, 41)
    out['eps'] = [float(e) for e in ee]; out['variation'] = {k: [action(par + e * s) for e in ee] for k, s in shapes.items()}

    N = 40; rng = np.random.default_rng(5); y0 = np.zeros(N + 1); y0[1:-1] = rng.uniform(-.6, 2.4, N - 1); tt = np.linspace(0, TAU, N + 1)
    keep = sorted({0, 1, 2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 130, 190, 270, 390, 560, 800, 1150, 1650, 2400, 3400, 4900, 7000, 10000})
    y, hist, fr = search(y0, steps=keep[-1], keep=keep); th = .5 * G * tt * (TAU - tt)
    out['search'] = {'t': tt.tolist(), 'frames': [[k, action(fr[k]), np.round(fr[k], 4).tolist()] for k in keep], 'hist': hist, 'max_err': float(max(abs(y - th))), 'S_end': action(y)}
    acc = np.diff(y, 2) / (TAU / N) ** 2; out['search']['acceleration'] = [float(acc.min()), float(acc.max())]

    w = np.sqrt(K_SPRING / M); ys = np.zeros(N + 1); ys[-1] = 1.; ys[1:-1] = rng.uniform(-.8, 1.8, N - 1); y, hist, fr = search(ys, TAU_S, spring, steps=keep[-1], keep=keep); th = np.sin(w * tt) / np.sin(w * TAU_S)
    out['spring'] = {'frames': [[k, action(fr[k], TAU_S, spring), np.round(fr[k], 4).tolist()] for k in keep], 'max_err': float(max(abs(y - th))), 'omega': float(w)}
    y, hist, fr = search(y0, sign=+1, steps=keep[-1], keep=keep); out['plus'] = {'frames': [[k, action(fr[k], sign=1), np.round(fr[k], 4).tolist()] for k in keep], 'max_err': float(max(abs(y + .5 * G * tt * (TAU - tt))))}

    n = 200; s = np.linspace(0, TAU, n + 1); yb = .5 * G * s * (TAU - s); v = G * (TAU / 2 - s); T = .5 * M * v ** 2; U = M * G * yb; L = T - U; S = np.concatenate([[0], np.cumsum((L[1:] + L[:-1]) / 2) * TAU / n])
    out['meter'] = {'t': s.round(4).tolist(), 'y': yb.round(4).tolist(), 'T': T.round(4).tolist(), 'U': U.round(4).tolist(), 'S': S.round(4).tolist()}
    json.dump(out, open(sys.argv[1], 'w'))

    u = M * G ** 2 * TAU ** 3; print('m g^2 tau^3 = %.4g J s' % u)
    for k, r in out['paths'].items(): print('%-16s mean T %.4f J   mean U %.4f J   S %.4f J s' % (k, *r))
    print('formula: triangle -1/32 -> %.4f, parabola -1/24 -> %.4f' % (-u / 32, -u / 24)); print('corners', [(n, round(s, 4), round(-u / 24 * (1 - 1 / n ** 2), 4)) for n, s in out['corners']])
    print('best triangle', out['best_h'], 'formula g tau^2/8 =', G * TAU ** 2 / 8)
    for k, s in shapes.items(): d = np.gradient(s, t); c = .5 * M * np.trapezoid(d ** 2, t); q = out['variation'][k]; print('S(eps)-S(0) for', k, 'largest distance from eps^2 * (m/2) * integral of eta-dot^2:', float(max(abs(np.array(q) - action(par) - c * ee ** 2))))
    print('search: largest distance from the parabola %.1e m, S = %.5f (straight pieces: %.5f), acceleration %.4f ... %.4f' % (out['search']['max_err'], out['search']['S_end'], -u / 24 * (1 - 1 / N ** 2), *out['search']['acceleration']))
    print('spring: largest distance from sin(wt)/sin(w tau) %.1e m' % out['spring']['max_err']); print('T + U: largest distance from the parabola turned upside down %.1e m' % out['plus']['max_err'])
    assert out['search']['max_err'] < 2e-3 and out['spring']['max_err'] < 3e-3 and out['plus']['max_err'] < 2e-3
