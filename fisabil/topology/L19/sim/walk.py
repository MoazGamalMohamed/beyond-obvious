"""walk.py OUT.json [quick]: electrons that walk on the border of the sheet, with Schroedinger's equation in time (Chebyshev series, exact to the last digits).

island   a finite piece, 84 x 64 houses.  A packet in the middle of the upper border, half arrow up, half arrow down (the second half is the first one with the film played backwards), energies near the middle of the gap (a sieve on energies).  Nothing says where to go.
         Theory: the two halves part and walk round the piece in opposite directions, and pass one another below.
rock     a long border with a bite, hills and bridges that turn the arrow; the packet has its arrow up.   Theory: nothing comes back.
magnet   the same border with a magnet across the axis of the arrows on 10 bridges.   What comes back has its arrow turned over.
For every picture: how many electrons with arrow up and with arrow down stand in every spot."""
import base64, json, sys, time, numpy as np
from math import pi, sqrt
from multiprocessing import Pool
from sheet import atoms, go, matrix, sieve, smooth, trim
Q = 'quick' in sys.argv; s2, BOUND = .1, 4.8


def picture(x, y, box, gx, gy):
    """sums on a net of gx x gy spots, divided by the number of atoms in a spot"""
    bx = np.floor((x - box[0]) / (box[1] - box[0]) * gx).astype(int); by = np.floor((y - box[2]) / (box[3] - box[2]) * gy).astype(int); c = by * gx + bx; n = np.bincount(c, minlength=gx * gy).clip(1); return lambda d: (np.bincount(c, d, gx * gy) / n).reshape(gy, gx)


def pack(F):
    """pictures as bytes: square root of the density, brightest spot of the whole film = 255"""
    F = np.array(F); return dict(n=F.shape[0], ny=F.shape[2], nx=F.shape[3], up=base64.b64encode(np.round(255 * np.sqrt(F[:, 0] / F.max())).astype(np.uint8).tobytes()).decode(), down=base64.b64encode(np.round(255 * np.sqrt(F[:, 1] / F.max())).astype(np.uint8).tobytes()).decode())


def walk(kind):
    t0 = time.time()
    if kind == 'island': nx, ny, T, FR, gx, gy = 84, 64, 470., 24 if Q else 48, 84, 56
    else: nx, ny, T, FR, gx, gy = 170, 26, 330., 24 if Q else 48, 150, 24
    x, y = atoms(nx, ny); X, Y = x.max(), y.max(); N = 2 * nx * ny; keep, hills, s, J = None, None, 0., None; mid = X / 2
    if kind == 'rock': keep = np.hypot(x - mid, y - Y) > 9.; g = np.random.default_rng(4); near = np.exp(-((x - mid) / 26)**2); hills = .35 * near * smooth(nx, ny, 1.6, 4); s = .25 * near * g.random(N)
    if kind == 'magnet': J = np.zeros((N, 3)); J[(abs(x - mid) < 5) & (y > Y - 7)] = [.45, 0, 0]
    keep = trim(nx, ny, keep); H = matrix(nx, ny, s2, s=s, hills=hills, J=J, keep=keep); x, y = x[keep], y[keep]; x0 = mid if kind == 'island' else X * .2; f = np.exp(-((x - x0) / 11)**2 - ((y - Y) / 5)**2 + 1j * pi / sqrt(3) * x); psi = np.stack([f, f.conj() if kind == 'island' else 0 * f], 1).ravel(); psi = sieve(H, psi, 0., .1, BOUND); psi /= np.linalg.norm(psi)
    box = (-1., X + 1, -1., Y + 1); pic = picture(x, y, box, gx, gy); F, up, dn, right, left = [], [], [], [], []
    for i in range(FR + 1):
        r = (abs(psi)**2).reshape(-1, 2); F.append([pic(r[:, 0]), pic(r[:, 1])]); up.append(float(r[:, 0].sum())); dn.append(float(r[:, 1].sum())); right.append(float(r[x > mid + 12].sum())); left.append([float(r[x < mid - 12, k].sum()) for k in (0, 1)])
        if i < FR: psi = go(H, psi, T / FR, BOUND)
    o = dict(kind=kind, T=T, box=[round(float(b), 2) for b in box], up=np.round(up, 5).tolist(), down=np.round(dn, 5).tolist(), right=np.round(right, 5).tolist(), left=np.round(left, 5).tolist(), film=pack(F), sec=round(time.time() - t0, 1)); border = float((abs(psi)**2).reshape(-1, 2).sum(1)[np.minimum.reduce([x, X - x, y, Y - y]) < 9].sum())
    print('%-7s at the end: arrow up %.4f, down %.4f; beyond the middle %.4f, before it: arrow up %.4f, arrow down %.4f; near the outer border %.4f  (%.0f s)' % (kind, up[-1], dn[-1], right[-1], *left[-1], border, o['sec']), flush=True); return o


if __name__ == '__main__':
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else None) as P: json.dump({o['kind']: o for o in P.imap(walk, ('island', 'rock', 'magnet'), 1)}, open(sys.argv[1], 'w'), separators=(',', ':'))
