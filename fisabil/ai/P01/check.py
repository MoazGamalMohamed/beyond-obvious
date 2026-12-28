"""check.py: the numbers of problem video 1 that are worked out on the board. The others come from L01/sim and L02/sim (limits.py)."""
import numpy as np
w, b = np.array([-1, -3]), 2; s = lambda x: w @ x + b; print('1. sums at (0,0), (1,1):', s([0, 0]), s([1, 1]), 'distance', round(2 / np.sqrt(10), 3))
P = np.array([[0, 0], [1, 0], [0, 1], [1, 1]]); print('2. sums with the third input:', [int(2 * x + 2 * y - 4 * x * y - 1) for x, y in P])
X = np.c_[P, np.ones(4, int)]; y = np.array([-1, 1, 1, 1]); v = np.zeros(3, int); M = 0; rows = []
for r in range(1, 9):
    bad = 0
    for x, k in zip(X, y):
        q = int(v @ x); e = k * (1 if q > 0 else -1) < 0; rows.append((r, q, bool(e)))
        if e: v = v + k * x; M += 1; bad += 1
    if not bad: break
print('3. rows (round, sum, wrong):', rows, 'mistakes', M, 'weights', v)
g = min((y[:, None] * X) @ np.array([2, 2, -1])) / 3; best = max((min((y[:, None] * X) @ (u / np.linalg.norm(u))), tuple(u)) for u in np.random.default_rng(0).standard_normal((200000, 3))); print('   margin', g, 'best of 200 000 random vectors', round(best[0], 4), 'upper bound', 3 / g ** 2)
A = np.array([[5, 4], [1, 5]]); print('4. weights', np.linalg.solve(A, [13, 11]), np.linalg.solve(A, [3, 9]))
