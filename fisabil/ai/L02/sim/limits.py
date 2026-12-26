"""limits.py DATADIR OUT.json : the experiments of the problems of Lecture 2, and two checks of what the lecture says about distance.
moved: right answers of the nearest average when every picture of the test moves by 0..8 points; centred: the same after every picture is first put with its centre of mass in the middle.
mixed: the same shuffling of the 784 points in all pictures. stroke: a vertical stroke against itself moved. fair: the average is the arrow with the least sum of squared distances.
walk: the length of a sum of N random arrows. crowd: how many nearly perpendicular arrows the bound of problem 7 promises."""
import json, sys
import numpy as np

D, OUT = sys.argv[1:3]; tr, te = np.load(D + '/train.npz'), np.load(D + '/test.npz'); y, t = tr['y'].astype(int), te['y'].astype(int); I, J = tr['X'] / 255., te['X'] / 255.; R = {}
mean = lambda A: np.array([A.reshape(-1, 784)[y == d].mean(0) for d in range(10)]); right = lambda A, M: round(100 * float((((A.reshape(-1, 784) ** 2).sum(1)[:, None] - 2 * A.reshape(-1, 784) @ M.T + (M * M).sum(1)).argmin(1) == t).mean()), 2)


def move(A, dx, dy=0):
    """moves pictures to the right by dx and down by dy points; what leaves the frame is lost, new points are paper"""
    B = np.zeros_like(A); h = lambda d: (slice(max(d, 0), 28 + min(d, 0)), slice(max(-d, 0), 28 - max(d, 0))); (a, b), (c, e) = h(dy), h(dx); B[:, a, c] = A[:, b, e]; return B


def centre(A):
    """moves every picture so that the centre of mass of its ink is the middle of the frame, to the nearest whole point"""
    m = A.sum((1, 2)); k = np.arange(28); cx = (A.sum(1) @ k) / m; cy = (A.sum(2) @ k) / m; dx, dy = np.rint(13.5 - cx).astype(int), np.rint(13.5 - cy).astype(int); B = np.zeros_like(A)
    for a, b in {(a, b) for a, b in zip(dx, dy)}: q = (dx == a) & (dy == b); B[q] = move(A[q], a, b)
    return B


M, Mc = mean(I), mean(centre(I)); R['moved'] = [[k, right(move(J, k), M)] for k in range(9)]; R['centred'] = [[k, right(centre(move(J, k)), Mc)] for k in range(9)]
p = np.random.default_rng(9).permutation(784); F = J.reshape(-1, 784); g = lambda A, B: ((A ** 2).sum(1)[:, None] - 2 * A @ B.T + (B * B).sum(1)).argmin(1); R['mixed_answers_changed'] = int((g(F, M) != g(F[:, p], M[:, p])).sum())
# A stroke of width a and height h against itself moved by d: squared distance 2 h min(a, d)
h, a = 20, 4; S = np.zeros((1, 28, 28)); S[:, 4:4 + h, 6:6 + a] = 1; R['stroke'] = [[d, float(((S - move(S, d)) ** 2).sum()), 2 * h * min(a, d)] for d in range(9)]
# Sum of squared distances to any point c = the same sum to the average + N |c - m|^2
Z = I[y == 7].reshape(-1, 784)[:500]; m = Z.mean(0); c = I[y == 8][0].ravel(); L, Q = ((Z - c) ** 2).sum(), ((Z - m) ** 2).sum() + len(Z) * ((c - m) ** 2).sum(); R['fair'] = [round(float(L), 4), round(float(Q), 4)]
rng = np.random.default_rng(5); R['walk'] = []
for N in (1, 2, 4, 16, 64):
    V = rng.standard_normal((2000 if N < 64 else 500, N, 784)); V /= np.sqrt((V ** 2).sum(2))[:, :, None]; q = np.sqrt((V.sum(1) ** 2).sum(1)); R['walk'].append([N, round(float(q.mean()), 3), round(float(q.std()), 3), round(N ** .5, 3)])
e = np.sin(np.radians(10)); R['crowd'] = {str(n): float(n * e * e / 4 / np.log(10)) for n in (784, 4096, 10000)}                                    # log10 of the promised number
s = rng.choice([-1, 1], (20000, 784)); q = np.abs(s.sum(1)) / 784; R['hoeffding'] = [[x, float((q > x).mean()), float(2 * np.exp(-784 * x * x / 2))] for x in (.02, .04, .06, .08, .1)]
json.dump(R, open(OUT, 'w'), indent=1); print(json.dumps(R))
