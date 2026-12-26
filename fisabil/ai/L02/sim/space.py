"""space.py OUT.json [quick] : arrows in many directions. The average of cos^2 of the angle between two random arrows with n numbers is 1/n (proof in the notes)."""
import json, sys
import numpy as np

rng = np.random.default_rng(2); N = 4000 if len(sys.argv) > 2 else 20000; R = {}
for n in (2, 3, 10, 100, 784):
    a, b = rng.standard_normal((2, N, n)); c = (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1)); g = np.degrees(np.arccos(c))
    R[n] = dict(mean_cos2_times_n=round(float((c * c).mean() * n), 3), typical_cos=round(float(np.sqrt((c * c).mean())), 4), angle_mean=round(float(g.mean()), 2), angle_spread=round(float(g.std()), 2), inside_10_degrees=round(float((abs(g - 90) < 10).mean()), 4), hist=np.histogram(g, np.arange(0, 181, 3))[0].tolist())
# How many random arrows fit so that every pair stays within 10 degrees of a right angle? (n = 784)
n = 784; V = rng.standard_normal((1500, n)); V /= np.sqrt((V * V).sum(1))[:, None]; G = abs(V @ V.T) - np.eye(len(V)); R['784_all_pairs_of_1500'] = dict(largest_cos=round(float(G.max()), 3), smallest_angle=round(float(np.degrees(np.arccos(G.max()))), 1))
json.dump(R, open(sys.argv[1], 'w')); print({k: {a: b for a, b in v.items() if a != 'hist'} for k, v in R.items()})
