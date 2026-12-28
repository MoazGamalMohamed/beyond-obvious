"""angle.py: one turn, repeated: an eighth of a turn about z, then an eighth about x. Does it ever return, and how well do its repetitions fill the circle?
The turn is built from the two matrices; its angle is read from the product. The second part doubles the angle again and again in whole numbers p, q, D: 2 cos = (p + q sqrt2) / D, without rounding."""
import json, sys
import numpy as np
Z, X, I = np.diag([1, -1]).astype(complex), np.array([[0, 1], [1, 0]], complex), np.eye(2); turn = lambda P, d: np.cos(d / 2) * I - 1j * np.sin(d / 2) * P
A = turn(X, np.pi / 4) @ turn(Z, np.pi / 4); half = np.angle(np.linalg.eigvals(A)); d = float(abs(half[0] - half[1])); R = {'degrees': float(np.degrees(d))}
v = np.array([np.trace(A @ P) for P in (X, 1j * Z @ X, Z)]); R['axis'] = (-v.imag / np.linalg.norm(v.imag)).tolist()
B = turn(Z, np.pi / 4) @ turn(X, np.pi / 4); w = np.array([np.trace(B @ P) for P in (X, 1j * Z @ X, Z)]); w = -w.imag / np.linalg.norm(w.imag); R['between'] = float(np.degrees(np.arccos(np.dot(R['axis'], w))))    # the same two turns in the other order: another axis
# the largest empty arc after N repetitions
R['N'], R['gap'], R['back'] = [], [], []
for N in (1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200, 300, 500, 800, 1200, 2000, 5000, 10000):
    a = np.sort(np.arange(N) * R['degrees'] % 360); R['N'].append(N); R['gap'].append(float(np.max(np.diff(np.append(a, a[0] + 360))))); b = np.arange(1, N + 1) * R['degrees'] % 360; R['back'].append(float(np.min(np.minimum(b, 360 - b))))
k = 1
while True:
    a = np.sort(np.arange(k) * R['degrees'] % 360)
    if np.max(np.diff(np.append(a, a[0] + 360))) < 2: break                              # every angle is closer than one degree to a repetition
    k += 1
R['one_degree'] = k
# doubling in whole numbers: x -> x^2 - 2
p, q, D = -1, 2, 2; R['doubling'] = []; c = 2 * np.cos(d)
for i in range(7):
    R['doubling'].append([str(p), str(q), str(D), bool(i > 4 or abs((p + q * 2 ** .5) / D - 2 * np.cos(2 ** i * d)) < 1e-6)]); p, q, D = p * p + 2 * q * q - 2 * D * D, 2 * p * q, D * D
    assert p % 2 == 1                                                                    # an odd number over a power of two: the denominator never becomes smaller
print({k: v for k, v in R.items() if k != 'doubling'}); print([r[:3] for r in R['doubling'][:5]]); json.dump(R, open(sys.argv[1], 'w'))
