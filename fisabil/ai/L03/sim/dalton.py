"""dalton.py OUT.json : the table between the screen and the eye, and what is lost in an eye without the middle cone.
1. A = answers of the three cones (Stockman and Sharpe 2000) to three pure lamps; every column is one lamp. Checked against the direct sum over wavelengths.
2. The whole numbers of the board: A = ((5,4,1),(1,5,1),(0,0,8)): inverse, area, the colours that an eye without the middle row cannot tell apart.
3. A real screen (sRGB lamps, linear light): T of Vienot, Brettel, Mollon, Color Res. Appl. 24, 243 (1999); D replaces the middle cone by the plane through white and blue of the same paper; S = T^-1 D T acts on the screen itself.
"""
import json, os, sys
import numpy as np

Q = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'table.json'))); W, CONE = np.array(Q['wavelength']), np.array(Q['cones']); R = {}
eye = lambda nm: np.array([np.interp(nm, W, CONE[:, k]) for k in range(3)])
A = np.array([eye(x) for x in (625, 525, 460)]).T; R['lamps'] = A.round(4).tolist(); x = np.array([.9, .4, .7])
light = lambda c: sum(v * np.array([np.interp(l, (n - 1, n, n + 1), (0, 1, 0)) for l in np.arange(380, 781)]) for v, n in zip(c, (625, 525, 460)))    # the spectrum of the mixed light
direct = np.array([(light(x) * np.interp(np.arange(380, 781), W, CONE[:, k])).sum() for k in range(3)]); R['table_against_direct_sum'] = float(abs(A @ x - direct).max())

B = np.array([[5, 4, 1], [1, 5, 1], [0, 0, 8]]); DAL = B[[0, 2]]; k = np.array([4, -5, 0]); p, q = np.array([1, 6, 2]), np.array([5, 1, 2])
R['board'] = dict(A=B.tolist(), det=round(float(np.linalg.det(B))), dalton=DAL.tolist(), lost=k.tolist(), dalton_of_lost=(DAL @ k).tolist(), pair=[p.tolist(), q.tolist()], eye=[(B @ p).tolist(), (B @ q).tolist()], dalton_of_pair=[(DAL @ p).tolist(), (DAL @ q).tolist()], rank=[int(np.linalg.matrix_rank(B)), int(np.linalg.matrix_rank(DAL))])

T = np.array([[17.8824, 43.5161, 4.11935], [3.45565, 27.1554, 3.86714], [.0299566, .184309, 1.46709]]); D = np.array([[1, 0, 0], [.494207, 0, 1.24827], [0, 0, 1]]); Ti = np.linalg.inv(T); S = Ti @ D @ T; w = np.ones(3)
v = Ti @ np.array([0, 1, 0]); v /= abs(v).max()
R['screen'] = dict(S=S.round(4).tolist(), white=(S @ w).round(3).tolist(), twice=float(abs(S @ S - S).max()), det=float(np.linalg.det(S)), rank=int(np.linalg.matrix_rank(S, tol=1e-6)), lost=v.round(4).tolist(), S_of_lost=float(abs(S @ v).max()))
srgb = lambda c: [int(round(255 * (12.92 * u if u <= .0031308 else 1.055 * u ** (1 / 2.4) - .055))) for u in np.clip(c, 0, 1)]; lin = lambda c: np.array([(u / 255 / 12.92 if u / 255 <= .04045 else ((u / 255 + .055) / 1.055) ** 2.4) for u in c])
best = None                                                                       # a pink and the colour farthest from it on the line that Dalton cannot see along
for name, c in dict(pink=[245, 130, 170], red=[214, 60, 60]).items():
    c0 = lin(c); t = np.linspace(-1.5, 1.5, 3001); ok = [s for s in t if ((c0 + s * v) >= 0).all() and ((c0 + s * v) <= 1).all()]; R[name] = [dict(t=round(float(s), 3), linear=(c0 + s * v).round(4).tolist(), srgb=srgb(c0 + s * v), dalton=srgb(S @ (c0 + s * v))) for s in (ok[0], 0, ok[-1])]
json.dump(R, open(sys.argv[1], 'w'), indent=1); print(json.dumps(R, indent=1))
