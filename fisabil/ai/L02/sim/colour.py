"""colour.py OUT.json : how three lamps make the eye see a colour that is not there.
The eye answers a light with three numbers, one for each kind of cone: number = sum over wavelengths of (light at that wavelength) x (sensitivity of the cone).
Sensitivities: Stockman and Sharpe 2000 (2 degrees, linear energy). Matches measured with people: Wright 1928 and Guild 1931, lamps of 700, 546.1 and 435.8 nm.
Both tables come from the package colour-science (BSD licence): table.json, cut out by table.py."""
import json, os, sys
import numpy as np

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'table.json')))
W = np.array(T['wavelength']); CONE = np.array(T['cones']); MATCH = np.array(T['matches'])       # rows = wavelengths; columns = long, middle, short cone / red, green, blue lamp


def eye(nm): return np.array([np.interp(nm, W, CONE[:, k]) for k in range(3)])


LAMPS = {'red': 625, 'green': 525, 'blue': 460}                                                   # pure lamps, as in a laser projector
A = np.array([eye(x) for x in LAMPS.values()]).T                                                  # column = one lamp, row = one cone
R = dict(lamps=LAMPS, eye_of_lamps=A.T.round(4).tolist(), ratio_long_to_middle={k: round(float(eye(v)[0] / eye(v)[1]), 3) for k, v in LAMPS.items()}, match={})
for name, nm in dict(yellow=580, orange=590, turquoise=500).items():
    x = np.linalg.solve(A, eye(nm)); two = np.linalg.solve(A[:2, :2], eye(nm)[:2]); left = A @ x - eye(nm)
    R['match'][name] = dict(nm=nm, eye=eye(nm).round(4).tolist(), ratio=round(float(eye(nm)[0] / eye(nm)[1]), 3), weights=x.round(4).tolist(), red_and_green_only=two.round(4).tolist(), error=float(abs(left).max()))
fine = np.arange(560, 621, .1); q = np.array([eye(x)[0] / eye(x)[1] for x in fine])
R['by_hand'] = dict(red=[5, 1], green=[4, 5], note='whole numbers close to the true ratios', yellow_1_1=dict(eye=[9, 6], nm=round(float(fine[abs(q - 9 / 6).argmin()]), 1)), orange_2_1=dict(eye=[14, 7], nm=round(float(fine[abs(q - 14 / 7).argmin()]), 1)))
i = list(W).index(500); R['people_500nm'] = MATCH[i].tolist(); neg = W[MATCH[:, 0] < 0]; R['red_negative_from_to'] = [int(neg.min()), int(neg.max())]
s = [int(w) for w, m in zip(W, MATCH) if m.min() < -.0005]; R['share_of_wavelengths_with_a_negative_lamp'] = round(sum(1 for w, m in zip(W, MATCH) if 435 < w < 700 and m.min() < 0) / sum(1 for w in W if 435 < w < 700), 3)
# Does the law of adding hold inside the calculation of the eye? Two mixed lights against the sum of their answers.
rng = np.random.default_rng(1); a, b = rng.random((2, len(W))); R['adding_error'] = float(abs((a + b) @ CONE - (a @ CONE + b @ CONE)).max())
# Four lights are always dependent for an eye with three kinds of cone; two lamps are enough for a dog (cones near 429 and 555 nm).
F = np.array([eye(x) for x in (460, 525, 580, 625)]).T; w = np.linalg.svd(F)[2][-1]; R['four_lights'] = dict(weights=(w / w[2]).round(3).tolist(), sum=float(abs(F @ w).max()), rank=int(np.linalg.matrix_rank(F)))
# Every single wavelength from 435 to 700 nm: can the three lamps show it without a negative weight?
ok = [int(w) for w in W if 435 <= w <= 700 and np.linalg.solve(A, eye(w)).min() >= -1e-9]; R['shown_exactly_without_negative'] = ok
json.dump(R, open(sys.argv[1], 'w'), indent=1); print(json.dumps(R, indent=1))
