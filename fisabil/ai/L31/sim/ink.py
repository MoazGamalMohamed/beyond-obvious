"""ink.py OUT.json : Lecture 31. A word written in ink spreads in water, and comes back.
p0 = the ink of the word (M points of a drawing). Forward: every particle takes small kicks drawn from the normal distribution, so after a while p_s = p0 blurred by a normal distribution of standard deviation s (variances add; Einstein: s^2 = 2Dt).
Back: from s to a smaller t a particle at x drifts by (s^2 - t^2) grad ln p_s(x) and gets a new kick of variance s^2 - t^2 (Anderson 1982, small steps). The score function of a mixture of normal distributions is known exactly:
grad ln p_s(x) = (x0_hat - x)/s^2, x0_hat = sum_i softmax_i(-|x - y_i|^2 / 2 s^2) y_i.
The particles start the way back from new random numbers: nothing of the first journey is used. Two runs of the way back: with the drift, and with the kicks alone."""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
WORD, FONT = 'حبر', '/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf'; g = np.random.default_rng(1)
im = Image.new('L', (900, 700)); ImageDraw.Draw(im).text((450, 350), WORD, font=ImageFont.truetype(FONT, 330), fill=255, anchor='mm', direction='rtl', language='ar')
v, u = np.nonzero(np.array(im) > 128); Y = np.stack([u, v], 1).astype(float); Y = (Y - Y.mean(0)) / Y.std(); print('points of ink', len(Y))                                                        # spread 1
Y = Y[g.choice(len(Y), 6000, replace=False)]


def force(x, s, B=500):
    out = np.empty_like(x)
    for i in range(0, len(x), B): d = -((x[i:i + B, None] - Y[None]) ** 2).sum(-1) / (2 * s * s); d -= d.max(1, keepdims=True); w = np.exp(d); out[i:i + B] = (w @ Y / w.sum(1, keepdims=True) - x[i:i + B]) / s ** 2
    return out


n, STEPS, TOP, LOW = 1500, 400, 3., .02; S = np.exp(np.linspace(np.log(LOW), np.log(TOP), STEPS + 1)); start = Y[g.choice(len(Y), n, replace=False)]
x = start.copy(); out = [x.copy()]
for a, b in zip(np.r_[0, S[:-1]], S): x = x + np.sqrt(b * b - a * a) * g.normal(size=x.shape); out.append(x.copy())
spread = [(float(s), float(np.sqrt(((o - start) ** 2).mean()))) for s, o in zip(S[::80], out[1::80])]; print('spread wanted and found', np.round(spread, 3).tolist())
runs = {}
for name in ('score', 'kicks'):
    x = TOP * g.normal(size=(n, 2)); back = [x.copy()]
    for s, t in zip(S[::-1][:-1], S[::-1][1:]): v2 = s * s - t * t; x = x + (v2 * force(x, s) if name == 'score' else 0) + np.sqrt(v2) * g.normal(size=x.shape); back.append(x.copy())
    near = np.sqrt(((back[-1][:, None] - Y[None]) ** 2).sum(-1).min(1)); runs[name] = back; print(name, 'at the end: share of particles within 0.06 of the ink %.3f' % (near < .06).mean())
# is it the same word? the share of particles in each of 12 x 8 windows, against the share of the ink
H = lambda p: np.histogram2d(p[:, 0], p[:, 1], bins=(12, 8), range=((-2.4, 2.4), (-1.6, 1.6)))[0] / len(p); d = .5 * np.abs(H(runs['score'][-1]) - H(Y)).sum(); lot = np.mean([.5 * np.abs(H(Y[g.choice(len(Y), n)]) - H(Y)).sum() for _ in range(50)])
print('distance between the share of particles and of ink: %.3f; for %d particles drawn from the ink itself %.3f' % (d, n, lot))
q = lambda F: [np.round(np.asarray(F[k]) * 100).astype(int).tolist() for k in np.linspace(0, STEPS, 41).astype(int)]
json.dump(dict(s=[float(S[max(k - 1, 0)]) if k else 0. for k in np.linspace(0, STEPS, 41).astype(int)], out=q(out), back=q(runs['score']), kicks=q(runs['kicks']), spread=spread, distance=float(d), lot=float(lot)), open(sys.argv[1], 'w'))
