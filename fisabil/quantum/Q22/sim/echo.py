"""The phase of a qubit beside many defects that flip at random times (telegraph noise, rates spread evenly on a logarithmic scale, which gives noise of the type 1/f).
The qubit of Bylander et al. (2011) at flux detuning 0.4 m Phi_0: noise strength, sensitivity and T1 are taken from their Table 1 and text; no filter function and no decay formula is used:
every run follows its own frequency in time, the pulses turn the sign of the phase, and we average many runs.  python echo.py out.json"""
import json, sys
import numpy as np
EPS, DEL, SIG, T1 = 430., 5366.2, 10., 12.          # MHz, MHz, MHz (noise in eps between 1 Hz and 1 MHz), microseconds
SENS = EPS / np.hypot(EPS, DEL); A = SIG ** 2 / (2 * np.log(1e6)); LO, HI = 2 * np.pi * 1e-6 / 2, 1e2          # flip rates in 1/us


def noise(runs, steps, dt, M, rng):
    """frequency error of the qubit in MHz for every run: M defects, each +v or -v"""
    v = np.sqrt(2 * A * np.log(HI / LO) / M) * SENS; out = np.zeros((runs, steps), np.float32); rate = np.exp(rng.uniform(np.log(LO), np.log(HI), M))
    for g in rate:
        p = -np.expm1(-2 * g * dt) / 2; s = np.where(rng.random(runs) < .5, 1, -1).astype(np.int8)
        if p * steps < .02:                         # almost never flips: at most one flip, at a random step
            f = rng.random(runs) < p * steps; k = np.where(f, rng.integers(0, steps, runs), steps); out += v * (s[:, None] * np.where(np.arange(steps) < k[:, None], 1, -1)).astype(np.float32)
        else: out += (v * s[:, None]).astype(np.float32) * (1 - 2 * (np.cumsum(rng.random((runs, steps), np.float32) < p, 1, dtype=np.int32) & 1)).astype(np.float32)
    return out


def signs(N, tau, steps, dt):
    """+1 or -1 between the pulses; the mean over a step in which a pulse falls"""
    e = np.arange(steps + 1) * dt; cuts = np.r_[0, (np.arange(N) + .5) / N * tau if N else [], tau]; W = np.zeros(steps)
    for k in range(len(cuts) - 1): W += (-1) ** k * np.clip(np.minimum(e[1:], cuts[k + 1]) - np.maximum(e[:-1], cuts[k]), 0, dt)
    return W


def cross(t, y, level=np.exp(-1)):
    k = int(np.argmax(y < level)); return t[k - 1] + (y[k - 1] - level) / (y[k - 1] - y[k]) * (t[k] - t[k - 1])


if __name__ == '__main__':
    rng = np.random.default_rng(7); steps, dt = 2400, .0085; NS = [0, 1, 2, 4, 6, 8, 10, 16, 24, 36, 48, 72, 100, 140, 200, 250]; acc = {N: 0 for N in NS}; B = 10; res = []
    taus = {N: np.linspace(.02, 1.0, 40) if N == 0 else np.linspace(.3, 6, 40) if N < 7 else np.linspace(1, 20, 40) for N in NS}; W = {N: np.array([signs(N, x, steps, dt) for x in taus[N]], np.float32) for N in NS}; keep = None
    for b in range(B):
        x = noise(400, steps, dt, 120, rng); one = {N: np.cos(2 * np.pi * x @ W[N].T).mean(0) for N in NS}; keep = x[:4, ::12] if b == 0 else keep
        res.append(one)
    R = {'curves': {}, 'te': [], 'trace': (keep / SENS * SENS).tolist(), 'dt': dt * 12, 'sens': SENS, 'T1': T1}
    for N in NS:
        all_ = np.array([r[N] for r in res]); y = all_.mean(0) * np.exp(-taus[N] / 2 / T1); te = cross(taus[N], y); bs = [cross(taus[N], all_[rng.integers(0, B, B)].mean(0) * np.exp(-taus[N] / 2 / T1)) for _ in range(60)]
        R['te'].append([N, te, float(np.std(bs))]); R['curves'][N] = [[a, c] for a, c in zip(taus[N], y)]; print(N, round(te, 3), '+-', round(float(np.std(bs)), 3))
    json.dump(R, open(sys.argv[1], 'w'), default=float)
