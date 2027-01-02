"""lift.py OUT.json : what somebody inside a lift sees. The balls obey Newton's second law over the ground, and nothing else (m y'' = -m g, small steps); the floor of the lift moves by itself.
The height above the floor is only measured afterwards. Then the acceleration seen inside is compared with -(g + a), the result of the Euler-Lagrange equation of step 5.
Also: a cloud of atoms (random velocities, a little Gaussian) in a laboratory on the ground and in a capsule that falls."""
import json, sys
import numpy as np
G, DT = 10., 1e-3; rng = np.random.default_rng(3)


def run(a, y0, v0, T):
    """heights over the ground and above the floor; the floor starts at 0 at rest and has the acceleration a"""
    n = round(T / DT); y, v, f, u = np.array(y0, float), np.array(v0, float), 0., 0.; Y, Z = [y.copy()], [y - f]
    for _ in range(n): v = v - G * DT / 2; y = y + v * DT; v = v - G * DT / 2; u += a * DT / 2; f += u * DT; u += a * DT / 2; Y.append(y.copy()); Z.append(y - f)
    return np.array(Y), np.array(Z)


if __name__ == '__main__':
    R = {}
    for name, a in (('rest', 0.), ('up', 2.), ('fall', -G)):
        Y, Z = run(a, [1.5], [0.], .5); z = Z[:, 0]; seen = np.polyfit(np.arange(len(z)) * DT, z, 2)[0] * 2; print('%-5s a = %5.1f: acceleration seen inside %7.3f, equation %7.3f m/s^2' % (name, a, seen, -(G + a))); assert abs(seen + G + a) < 1e-3; R[name] = np.round(Z[::10, 0], 4).tolist()
    N = 260; x0 = rng.normal(0, .004, (N, 2)); v0 = rng.normal(0, .02, (N, 2)); T = 1.; Y, Z = run(-G, x0[:, 1], v0[:, 1], T); print('cloud after %g s: falls %.1f m over the ground, %.3f m in the capsule; width %.3f m' % (T, -Y[-1].mean(), Z[-1].mean(), Z[-1].std()))
    json.dump(dict(rest=R, cloud=dict(x0=np.round(x0, 5).tolist(), v0=np.round(v0, 5).tolist())), open(sys.argv[1], 'w'), separators=(',', ':'))
