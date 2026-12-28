"""balance.py OUT.json : pump against leak, the conductivity along the field (step 4 of Lecture 24)

Two Weyl points of opposite hands, both filled up to the energy mu above the point, weak fields E and B along z. Units hbar = v = e = 1.
Boltzmann's equation for the extra electrons g(theta) on the two Fermi surfaces, solved as one system of linear equations (every surface cut into Gauss points):
    E v_z + E B (F.v) = - (1 + B.F) [ (g - <g>_chi) / tau + (<g>_chi - <g>) / tau_chi ]
    <>_chi = mean over the surface of one point, <> = mean over both; tau = time between collisions inside one surface, tau_chi = life time of the difference between the two hands.
    current   j_z = - sum over both of the integral of [v_z + (F.v) B] g
Formulas:  without field  sigma_D = e^2 mu^2 tau / (3 pi^2 hbar^3 v);   the extra part is called sigma_chi, and for tau_chi >> tau it is (Son and Spivak 2013)   sigma_SS = e^4 v^3 tau_chi B^2 / (4 pi^2 hbar mu^2).
moment = 1 keeps the energy chi hbar... of the turning electron, k + chi B cos(theta) / (2 k), in the shape of the surface and in the speed."""
import json, sys
import numpy as np

pi = np.pi


def sigma(mu, B, tau, tauc, moment=True, n=48):
    c, w = np.polynomial.legendre.leggauss(n); cs, src, vel, wt = [], [], [], []
    for chi in (1, -1):
        k = np.full(n, float(mu)); a = chi * B * c / 2 * moment
        for _ in range(60): k = mu - a / k                                                                                     # radius of the surface k + a / k = mu
        vr = 1 - a / k ** 2; vt = -chi * B * np.sqrt(1 - c * c) / 2 / k ** 2 * moment; vz = vr * c - vt * np.sqrt(1 - c * c); F = -chi / 2 / k ** 2   # speed along k and along theta; curvature points along k
        D = 1 + B * F * c; m = k ** 2 / vr * w * 2 * pi / (2 * pi) ** 3; src.append((vz + B * F * vr) / D); vel.append(vz + B * F * vr); wt.append(D * m); cs.append(m)
    W = np.concatenate(wt); N = 2 * n; one = [np.r_[np.ones(n), np.zeros(n)], np.r_[np.zeros(n), np.ones(n)]]; mean = [np.outer(o, o * W) / (o * W).sum() for o in one]; both = np.outer(np.ones(N), W) / W.sum()
    A = (np.eye(N) - mean[0] - mean[1]) / tau + (mean[0] + mean[1] - both) / tauc; g = np.linalg.lstsq(np.r_[A, [W / W.sum()]], np.r_[-np.concatenate(src), 0.], rcond=None)[0]
    return float(-(np.concatenate(cs) * np.concatenate(vel) * g).sum())


if __name__ == '__main__':
    rows = []
    for mu, tauc in ((1., 50.), (1., 400.), (1.7, 400.), (.6, 400.), (1., 4000.)):
        s0 = sigma(mu, 0., 1., tauc); f0 = mu ** 2 / 3 / pi ** 2; B = np.array([.01, .02, .04, .08]) * mu ** 2; s = np.array([sigma(mu, b, 1., tauc) for b in B]); f = tauc * B ** 2 / 4 / pi ** 2 / mu ** 2; bare = np.array([sigma(mu, b, 1., tauc, False) for b in B])
        rows.append(dict(mu=mu, tauc=tauc, B=B.tolist(), s0=s0, extra=(s - s0).tolist(), formula=f.tolist(), bare=(bare - s0).tolist())); print('mu %.1f  tau_chi / tau %5d : sigma(0) / formula %.6f ;  extra part / formula' % (mu, tauc, s0 / f0), ((s - s0) / f).round(4), ' without the moment', ((bare - s0) / f).round(4))
    json.dump(dict(rows=rows), open(sys.argv[1], 'w'))
