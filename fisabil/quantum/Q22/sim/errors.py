"""Which error happened?  One qubit of a Bell pair decays and loses its phase, the other is kept safe; then the pair is measured in the four Bell states.
Each Bell state is reached from the first one by nothing, X, Y or Z on the first qubit, so the four outcomes count the errors.  python errors.py out.json"""
import json, sys
import numpy as np
T1, TPHI, SHOTS, DT = 12., 20., 40000, .1

if __name__ == '__main__':
    rng = np.random.default_rng(5); t = np.arange(0, 48.01, DT); r = 2 ** -.5
    a = np.zeros((SHOTS, 4), complex); a[:, 0] = a[:, 3] = r                       # order 00, 01, 10, 11: the first digit is the noisy qubit
    s = np.sqrt(-np.expm1(-DT / T1)); c = np.sqrt(1 - s * s); out = []; bell = np.array([[r, 0, 0, r], [0, r, r, 0], [0, r, -r, 0], [r, 0, 0, -r]])          # I, X, Y, Z
    for tt in t:
        out.append([tt, *np.mean(abs(a @ bell.T) ** 2, 0)])
        up = a[:, 2:]; p = (abs(up) ** 2).sum(1) * s * s; hit = rng.random(SHOTS) < p; b = np.empty_like(a); b[:, :2] = np.where(hit[:, None], up * s, a[:, :2]); b[:, 2:] = np.where(hit[:, None], 0, up * c)
        b[:, 2:] *= np.exp(1j * rng.normal(0, np.sqrt(2 * DT / TPHI), SHOTS))[:, None]; a = b / np.sqrt((abs(b) ** 2).sum(1))[:, None]
    T2 = 1 / (1 / 2 / T1 + 1 / TPHI); o = np.array(out); e1, e2 = np.exp(-t / T1), np.exp(-t / T2); th = np.array([(1 + e1 + 2 * e2) / 4, (1 - e1) / 4, (1 - e1) / 4, (1 + e1 - 2 * e2) / 4]).T
    print('T2', T2, 'at 12 us', o[120], th[120], 'largest difference', abs(o[:, 1:] - th).max()); json.dump({'T1': T1, 'Tphi': TPHI, 'T2': T2, 'p': o[::10].tolist()}, open(sys.argv[1], 'w'), default=float)
