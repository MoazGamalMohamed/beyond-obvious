"""crowd.py OUT.json : a crowd of electrons that push each other, on a perfectly clean sheet: which Hall resistance?

Newton's equations for 36 electrons (charge -e, field B out of the sheet, electric field E along x) in a sheet that is closed at its edges. Every pair repels with the
force of the hill u exp(-r^2 / 2 s^2). Units: m = e = B = 1, so one turn takes 2 pi. Boris steps (they keep the energy of the turning exactly).
The crowd starts with speeds by dice; its mean speed is measured over 40 whole turns. Hall resistance = side voltage / current = E / (n e v); classical line: B / (n e).
"""
import json, sys
import numpy as np

N, L, S = 36, 12., .7


def push(r, u):
    d = r[:, None] - r[None]; d -= L * np.round(d / L); q = (d ** 2).sum(-1); return (u / S ** 2 * np.exp(-q / 2 / S ** 2)[..., None] * d).sum(1), u * (np.exp(-q / 2 / S ** 2).sum() - N) / 2


def walk(u, f, seed, turns=40, n=160):
    """n steps a turn; returns the places (not folded back), the mean speed over whole turns and the largest share of the pushing energy."""
    rng = np.random.default_rng(seed); g = (np.arange(6) + .5) * L / 6; r = np.array([(a, b) for a in g for b in g]) + rng.normal(size=(N, 2)) * .15; v = rng.normal(size=(N, 2)) * .8; dt = 2 * np.pi / n; h = np.tan(dt / 2); P, V = [r.copy()], []
    for k in range(turns * n):
        a, U = push(r, u); v = v + (a + [-f, 0.]) * dt / 2                                                    # half of the push: the crowd and the electric field (force -e E)
        w = v + h * np.array([-v[:, 1], v[:, 0]]).T; v = v + 2 * h / (1 + h * h) * np.array([-w[:, 1], w[:, 0]]).T    # the field turns the speed to the left
        v = v + (a + [-f, 0.]) * dt / 2; r = r + v * dt; V.append((v ** 2).sum() / 2 / max(U, 1e-9)); P.append(r.copy())
    return np.array(P), (P[-1] - P[0]).mean(0) / (turns * 2 * np.pi), 1 / np.median(V)


if __name__ == '__main__':
    out = {'N': N, 'L': L, 'runs': []}; n = N / L ** 2; f = .2
    for u in (0., .5, 2.):
        R, C = [], []
        for seed in range(4): P, v, c = walk(u, f, seed, turns=20 if seed else 40); R.append(f / (n * abs(v[1])) * n); C.append(v[0]); keep = P if seed == 0 else keep
        out['runs'].append(dict(u=u, share=float(c), ratio=[float(q) for q in R], along=[float(q) for q in C], path=np.round(keep[:160 * 6 + 1:8], 3).tolist())); print(f'repulsion {u:.1f} (its energy is {c:.2f} of the energy of motion): Hall resistance over B / (n e) = ' + ' '.join('%.4f' % q for q in R) + '   current along the field ' + ' '.join('%+.4f' % q for q in C))
    json.dump(out, open(sys.argv[1], 'w'))
