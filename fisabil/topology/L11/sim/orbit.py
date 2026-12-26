"""orbit.py OUT.json : one electron on a flat sheet in a magnetic field, from Schroedinger's equation alone.

Units: length l = sqrt(hbar / e B) (the magnetic length), time 1 / w (w = e B / m), energy hbar w. The field points out of the sheet, the charge is -e, A = (0, B x):
    H = p_x^2 / 2 + (p_y + x)^2 / 2 + f x                    f = e E l / (hbar w): electric field along x
The equation is solved on a grid with fast Fourier transforms (Strang splitting). The program never uses the circle, the period 2 pi / w or the ladder: these are what it tests.
  turns    three round packets with different speeds: the places of their centres
  shape    a wave of any shape (here the goat of Lecture 1) is let go: overlap with its start, pictures
  free     the same wave without the field
  drift    the same packets with an electric field: speed of the centres
"""
import json, sys
import numpy as np

N, L = 256, 44.; d = L / N; x = (np.arange(N) - N // 2) * d; k = 2 * np.pi * np.fft.fftfreq(N, d); X, Y = np.meshgrid(x, x, indexing='ij'); KX, KY = k[:, None], k[None, :]


def packet(x0, y0, vx, vy, s=1.):
    """A round packet at (x0, y0) with the speed (vx, vy); s = 1 is the width that the field itself chooses."""
    a = (X - x0) * (Y - y0) / 2 + x0 * (Y - y0)                                                        # the turn of the clocks that belongs to A = (0, B x)
    p = np.exp(-((X - x0) ** 2 + (Y - y0) ** 2) / (4 * s * s) - 1j * a + 1j * (vx * (X - x0) + vy * (Y - y0))); return p / np.sqrt((abs(p) ** 2).sum()) / d


def run(p, T, n, f=0., B=1., every=None):
    """Schroedinger's equation for the time T in n steps; returns the last wave, the places of the centre and the pictures."""
    dt = T / n; V = np.exp(-.5j * dt * ((KY + B * X) ** 2 / 2 + f * X)); K = np.exp(-1j * dt * KX ** 2 / 2); q = np.fft.fft(p, axis=1); C, P = [], []

    def look(q):
        r = abs(np.fft.ifft(q, axis=1)) ** 2; C.append([(r * X).sum() * d * d, (r * Y).sum() * d * d])
        if every: P.append(r)
    look(q)
    for j in range(1, n + 1):
        q = V * q; q = np.fft.ifft(K * np.fft.fft(q, axis=0), axis=0); q = V * q
        if j % (every or max(1, n // 120)) == 0: look(q)
    return np.fft.ifft(q, axis=1), np.array(C), P


def goat():
    """The wave of the goat: a picture of 64 x 64 points, made smooth."""
    from PIL import Image, ImageDraw
    S = 8; im = Image.new('L', (64 * S, 64 * S), 0); g = ImageDraw.Draw(im); e = lambda *a: g.ellipse([v * S for v in a], fill=255); r = lambda *a: g.polygon([v * S for v in a], fill=255)
    e(14, 26, 44, 44); r(15, 32, 20, 32, 20, 58, 16, 58); r(22, 38, 26, 38, 26, 58, 22, 58); r(33, 38, 37, 38, 37, 58, 33, 58); r(39, 32, 43, 32, 43, 58, 39, 58)          # body and legs
    r(37, 32, 44, 16, 50, 20, 44, 38); e(42, 12, 57, 24); r(46, 14, 42, 3, 45, 2, 50, 13); r(50, 13, 50, 2, 53, 2, 54, 14); r(50, 22, 54, 22, 51, 31); r(14, 30, 8, 22, 11, 21, 18, 29)   # neck, head, horns, beard, tail
    a = np.asarray(im.resize((64, 64), Image.LANCZOS), float) / 255; w = 15.; xi = np.clip((X + w / 2) / w * 64, 0, 63).astype(int); yi = np.clip((w / 2 - Y) / w * 64, 0, 63).astype(int); p = a[yi, xi] * (abs(X) < w / 2) * (abs(Y) < w / 2)
    p = np.fft.ifft2(np.fft.fft2(p) * np.exp(-(KX ** 2 + KY ** 2) * .16 ** 2 / 2)) * np.exp(-1j * X * Y / 2); return p / np.sqrt((abs(p) ** 2).sum()) / d


def small(r, m=96, w=22.):
    """The picture inside |x|, |y| < w / 2 with m x m points, 0 ... 255 of its own largest value."""
    from PIL import Image
    j = np.where(abs(x) <= w / 2)[0]; a = r[np.ix_(j, j)].T[::-1]; a = np.sqrt(np.clip(a, 0, None)); a = a / a.max(); return np.asarray(Image.fromarray((a * 255).astype('uint8')).resize((m, m), Image.LANCZOS))


if __name__ == '__main__':
    import base64
    T = 2 * np.pi; out = {'T': T}; print('1  three packets, three speeds: the centres of the waves')
    out['turns'] = []
    for v in (2., 4., 6.):
        p = packet(v, 0., 0., v); e, C, _ = run(p, T, 960); r = np.hypot(C[:, 0], C[:, 1]); w = np.unwrap(np.arctan2(C[:, 1], C[:, 0])); t = np.linspace(0, T, len(C)); per = 2 * np.pi / np.polyfit(t, w, 1)[0]
        ov = (p.conj() * e).sum() * d * d; out['turns'].append(dict(v=v, r=float(r.mean()), spread=float(r.std()), period=float(per / T), overlap=[float(ov.real), float(ov.imag)], path=np.round(C, 4).tolist()))
        print(f'   speed {v:.0f}: radius {r.mean():.4f} (v / w = {v:.0f}), one turn {per / T:.5f} of 2 pi / w, the wave after it: {ov.real:+.5f} {ov.imag:+.5f} i times the first one')
    print('2  a wave of any shape'); g = goat(); e, C, P = run(g, T, 960, every=16); ov = [abs((np.sqrt(P[0]) * np.sqrt(q)).sum()) * d * d for q in P]; o = (g.conj() * e).sum() * d * d; b64 = lambda P: [base64.b64encode(small(q).tobytes()).decode() for q in P]
    out['shape'] = dict(n=len(P), m=96, w=22., overlap=[float(o.real), float(o.imag)], like=np.round(ov, 4).tolist(), pic=b64(P)); print(f'   after one turn it is {o.real:+.5f} {o.imag:+.5f} i times the first one; the pictures agree to {ov[-1]:.5f}, half way {ov[len(ov) // 2]:.3f}')
    h = g * np.exp(1j * X * Y / 2); e, C, P = run(h, T, 960, B=0., every=16); o = abs((h.conj() * e).sum()) * d * d; out['free'] = dict(n=len(P), m=96, w=22., overlap=float(o), pic=b64(P)); print(f'   without the field: {o:.3f}')
    print('3  electric field along x: the centres walk along y'); out['drift'] = []
    for v, f in ((0., .5), (2., .5), (4., .5), (2., .25)):
        e, C, _ = run(packet(v, -6., 0., v), 2 * T, 1920, f=f); t = np.linspace(0, 2 * T, len(C)); s = (C[-1] - C[0]) / (2 * T); out['drift'].append(dict(v=v, f=f, speed=s.tolist(), path=np.round(C, 4).tolist())); print(f'   speed {v:.0f}, field {f}: the centre walks {s[0]:+.5f} along the field and {s[1]:+.5f} across it (E / B = {f})')
    json.dump(out, open(sys.argv[1], 'w'))
