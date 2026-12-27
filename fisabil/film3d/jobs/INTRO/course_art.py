"""python3 course_art.py sign|board|atom|qubit OUT   (numpy, scipy, matplotlib, PIL with raqm)
Pictures of the courses part of the introduction: the sign over the door, the blackboard of the class, and two small calculated films (24 pictures a second):
atom   the electron cloud of hydrogen in the superposition (2p + 3d)/sqrt(2), m = 0: |psi|^2 swings at the transition frequency (slowed down), colour = phase of psi
qubit  the Bloch vector: |0>, then a Hadamard gate (half a turn round x+z), then a steady turn round z"""
import io
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LAL = os.path.join(HERE, "..", "..", "..", "howpuzzle", "fonts", "Lalezar-Regular.ttf")
RUQ = os.path.join(HERE, "ArefRuqaa-Bold.ttf")            # SIL Open Font License
CREAM, AMBER, CYAN, GREEN = (255, 240, 208), (255, 200, 84), (110, 214, 232), (150, 226, 150)


def rtl(d, xy, s, f, fill, anchor="mm", **k):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, direction="rtl", language="ar", **k)


def formula(s, size, col):
    """a formula as its own transparent picture (mathtext, Computer Modern)"""
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import mathtext
    from matplotlib.font_manager import FontProperties
    matplotlib.rcParams["mathtext.fontset"] = "cm"
    b = io.BytesIO()
    mathtext.math_to_image(s, b, prop=FontProperties(size=size), dpi=100, format="png")
    a = 255 - np.asarray(Image.open(b).convert("L"), int)
    im = np.zeros(a.shape + (4,), np.uint8)
    im[..., :3], im[..., 3] = col, a
    return Image.fromarray(im)


def sign(out):
    """as the sign of the channel: navy, a golden line, cream letters"""
    W, H = 2200, 550
    y = np.linspace(0, 1, H)[:, None, None]
    im = Image.fromarray(np.broadcast_to(np.array((20, 44, 88)) * (1 - y) + np.array((10, 24, 56)) * y, (H, W, 3)).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((28, 28, W - 28, H - 28), 34, outline=(255, 190, 70), width=11)
    f = ImageFont.truetype(LAL, 300)
    rtl(d, (930, 268 + 10), "المقرّرات", f, (6, 12, 30))
    rtl(d, (922, 268), "المقرّرات", f, CREAM)
    x, y = 1820, 262                                      # a graduation cap
    d.polygon([(x - 105, y + 10), (x - 105, y + 78), (x, y + 122), (x + 105, y + 78), (x + 105, y + 10)], fill=(74, 214, 210))
    d.polygon([(x - 205, y - 8), (x, y - 96), (x + 205, y - 8), (x, y + 80)], fill=(255, 200, 84), outline=(10, 24, 56), width=7)
    d.line([(x, y - 8), (x + 168, y + 18), (x + 168, y + 112)], fill=(255, 244, 220), width=11, joint="curve")
    d.ellipse((x + 146, y + 104, x + 190, y + 162), fill=(255, 244, 220))
    im.save(out)


def chalk(a, seed=3):
    """chalk is never even: bite small grains out of the alpha"""
    r = np.random.default_rng(seed)
    n = np.asarray(Image.fromarray((r.random(a.shape) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)), float)
    n = (n - n.mean()) / n.std()
    return np.clip(a * np.clip(1.02 + .22 * n, .35, 1.0), 0, 255).astype(np.uint8)


def board(out):
    """Three lectures on one blackboard, right to left: the wave function, one artificial neuron, the winding number."""
    W, H = 2400, 1200
    r = np.random.default_rng(1)
    dust = np.asarray(Image.fromarray((r.random((30, 60)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), float) / 255 - .5
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1 - .28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
    bg = (np.array((20, 62, 62))[None, None] * vig[..., None] + 11 * dust[..., None]).clip(0, 255)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)

    def put(im, x, y):
        lay.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    rtl(d, (W / 2, 128), "من الصفر", ImageFont.truetype(RUQ, 190), AMBER)
    for x in (800, 1600):
        for y in range(300, 1080, 46):
            d.line([(x, y), (x, y + 22)], fill=(*CREAM, 90), width=4)
    # right: a wave packet and the Schrodinger equation
    x = np.linspace(-3.2, 3.2, 500)
    px, py = 2000 + 100 * x, 520 - 150 * np.exp(-x ** 2 / 1.7) * np.cos(6.5 * x)
    d.line([(1660, 520), (2340, 520)], fill=(*CREAM, 120), width=5)
    e = 150 * np.exp(-x ** 2 / 1.7)
    for s in (1, -1):
        d.line(list(zip(px, 520 - s * e)), fill=(*AMBER, 120), width=5)
    d.line(list(zip(px, py)), fill=(*CYAN, 255), width=11, joint="curve")
    put(formula(r"$i\hbar\,\frac{\partial\psi}{\partial t}=\hat{H}\psi$", 100, CREAM), 2000, 880)
    # middle: one neuron
    c = (1290, 520)
    for y0, col in ((370, CYAN), (520, AMBER), (670, CYAN)):
        d.line([(935, y0), (c[0], c[1])], fill=(*col, 255), width=9)
        d.ellipse((935 - 44, y0 - 44, 935 + 44, y0 + 44), fill=(18, 56, 56, 255), outline=(*col, 255), width=8)
    d.line([c, (1500, 520)], fill=(*CREAM, 255), width=9)
    d.polygon([(1500, 494), (1550, 520), (1500, 546)], fill=(*CREAM, 255))
    d.ellipse((c[0] - 82, c[1] - 82, c[0] + 82, c[1] + 82), fill=(*AMBER, 255))
    put(formula(r"$s=\mathbf{w}\cdot\mathbf{x}+b$", 92, CREAM), 1200, 880)
    # left: arrows that turn once round a circle
    for ring, n in ((92, 8), (185, 14)):
        for k in range(n):
            a = 2 * math.pi * k / n
            q = a + math.pi / 2
            X, Y, l = 400 + ring * math.cos(a), 520 - ring * math.sin(a), 32
            v = np.array((math.cos(q), -math.sin(q)))
            p0, p1 = np.array((X, Y)) - l * v, np.array((X, Y)) + l * v
            u = np.array((-v[1], v[0]))
            col = (*(CYAN if ring > 100 else GREEN), 255)
            d.line([tuple(p0), tuple(p1 - 14 * v)], fill=col, width=9)
            d.polygon([tuple(p1 + 6 * v), tuple(p1 - 20 * v + 15 * u), tuple(p1 - 20 * v - 15 * u)], fill=col)
    d.ellipse((386, 506, 414, 534), fill=(*AMBER, 255))
    put(formula(r"$n=\frac{1}{2\pi}\oint\,\,\nabla\theta\cdot d\mathbf{r}$", 84, CREAM), 400, 880)
    a = np.asarray(lay).astype(float)
    al = chalk(a[..., 3])[..., None] / 255.
    im = Image.fromarray((bg * (1 - al) + a[..., :3] * al).clip(0, 255).astype(np.uint8))
    im.save(out)


def dots(px, py, w, col, W, H, blur=(1.2, 9)):
    """add glowing points"""
    from scipy.ndimage import gaussian_filter
    out = np.zeros((H, W, 3), np.float32)
    ok = (px >= 0) & (px < W - 1) & (py >= 0) & (py < H - 1)
    ix = (py[ok].astype(int) * W + px[ok].astype(int))
    for c in range(3):
        g = np.bincount(ix, (w * col[:, c])[ok], W * H).reshape(H, W).astype(np.float32)
        out[..., c] = gaussian_filter(g, blur[0]) + .55 * gaussian_filter(g, blur[1])
    return out


def back(W, H):
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot((xx - W / 2) / W, (yy - H * .52) / H)
    k = np.clip(1.25 - 1.35 * r, .25, 1.2)[..., None]
    return np.array((15., 41., 50.))[None, None] * k


def atom(out, n=120, W=840, H=1040):
    os.makedirs(out, exist_ok=True)
    r = np.random.default_rng(5)
    N = 260000
    s = r.gamma(4.2, 2.3, N)                              # radius in Bohr radii: an envelope that covers both states
    pdf = s ** 3.2 * np.exp(-s / 2.3) / (math.gamma(4.2) * 2.3 ** 4.2)
    mu, ph = r.uniform(-1, 1, N), r.uniform(0, 2 * np.pi, N)
    R21 = s * np.exp(-s / 2) / math.sqrt(24)
    R32 = 4 / (81 * math.sqrt(30)) * s ** 2 * np.exp(-s / 3)
    a = R21 * math.sqrt(3 / (4 * np.pi)) * mu / math.sqrt(2)
    b = R32 * math.sqrt(5 / (16 * np.pi)) * (3 * mu ** 2 - 1) / math.sqrt(2)
    env = pdf / (4 * np.pi * s ** 2)                      # density of the sampled points per volume
    assert abs(((a * a + b * b) / env).mean() - 1) < .02  # the state is normalised
    st = np.sqrt(1 - mu ** 2)
    X, Y, Z = s * st * np.cos(ph), s * st * np.sin(ph), s * mu
    ax, ay = np.array((255, 170, 50)) / 255, np.array(CYAN) / 255
    for i in range(n):
        t = i / 24
        psi = a + b * np.exp(-1j * 2 * np.pi * t / 2.6)
        w = np.abs(psi) ** 2 / env
        c = .5 + .5 * np.cos(np.angle(psi))
        col = c[:, None] * ax + (1 - c[:, None]) * ay
        q, tl = .5 * t, .36
        x1, y1 = X * math.cos(q) - Y * math.sin(q), X * math.sin(q) + Y * math.cos(q)
        y2, z2 = y1 * math.cos(tl) - Z * math.sin(tl), y1 * math.sin(tl) + Z * math.cos(tl)
        ro = -.30
        x3, z3 = x1 * math.cos(ro) - z2 * math.sin(ro), x1 * math.sin(ro) + z2 * math.cos(ro)
        f = 17.5 * 60 / (60 + y2)
        g = dots(W / 2 + f * x3, H * .55 - f * z3, w, col, W, H)
        g = 1 - np.exp(-1.05 * g)
        im = Image.fromarray((back(W, H) * (1 - .6 * g) + 255 * g).clip(0, 255).astype(np.uint8))
        e = formula(r"$i\hbar\,\frac{\partial\psi}{\partial t}=\hat{H}\psi$", 62, CREAM)
        im.paste(e, (int(W / 2 - e.width / 2), 118), e)
        im.save("%s/%03d.jpg" % (out, i), quality=94)


def qubit(out, n=96, W=840, H=1040):
    os.makedirs(out, exist_ok=True)
    S, R, cx, cy = 2, 300, W / 2, H * .50
    az, el = .55, .32

    def pr(v):
        x, y, z = v
        x1, y1 = x * math.cos(az) - y * math.sin(az), x * math.sin(az) + y * math.cos(az)
        return (S * (cx + R * x1), S * (cy - R * (z * math.cos(el) + y1 * math.sin(el)))), y1 * math.cos(el) - z * math.sin(el)

    def turn(v, k, a):
        k = np.array(k, float) / np.linalg.norm(k)
        v = np.array(v, float)
        return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * k.dot(v) * (1 - math.cos(a))
    f = ImageFont.truetype(LAL, 10)
    trail = []
    for i in range(n):
        t = i / 24
        im = Image.fromarray(back(W, H).clip(0, 255).astype(np.uint8)).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.ellipse((S * (cx - R), S * (cy - R), S * (cx + R), S * (cy + R)), fill=(60, 150, 170, 46), outline=(*CYAN, 230), width=5 * S)
        for fn in [lambda q, h=h: (math.sqrt(1 - h * h) * math.cos(q), math.sqrt(1 - h * h) * math.sin(q), h) for h in (-.5, 0, .5)] + [lambda q, m=m: (math.cos(q) * math.cos(m), math.cos(q) * math.sin(m), math.sin(q)) for m in (0, math.pi / 4, math.pi / 2, 3 * math.pi / 4)]:
            P = [pr(fn(2 * math.pi * j / 120)) for j in range(121)]
            for (p, b), (q, _) in zip(P, P[1:]):
                d.line([p, q], fill=(*CYAN, 120 if b < 0 else 45), width=3 * S)
        u = min(1, max(0, (t - .15) / .75))
        u = u * u * (3 - 2 * u)
        v = turn((0, 0, 1), (1, 0, 1), math.pi * u)        # Hadamard: |0> goes to (|0> + |1>)/sqrt(2)
        if t > 1.0:
            v = turn(v, (0, 0, 1), 1.7 * (t - 1.0))
        trail.append(v)
        for j, (p, q) in enumerate(zip(trail[-26:], trail[-25:])):
            d.line([pr(p)[0], pr(q)[0]], fill=(*AMBER, 20 + 8 * j), width=8 * S)
        o, tip = np.array(pr((0, 0, 0))[0]), np.array(pr(v)[0])
        L = np.linalg.norm(tip - o) + 1e-6
        e, m = (tip - o) / L, np.array(((tip - o)[1], -(tip - o)[0])) / L
        d.line([tuple(o), tuple(tip - 30 * S * e * min(1, L / 200))], fill=(*AMBER, 255), width=13 * S)
        d.polygon([tuple(tip), tuple(tip - 46 * S * e + 24 * S * m), tuple(tip - 46 * S * e - 24 * S * m)], fill=(*AMBER, 255))
        d.ellipse((*(o - 13 * S), *(o + 13 * S)), fill=(*CREAM, 255))
        im.alpha_composite(lay)
        im = im.resize((W, H), Image.LANCZOS).convert("RGB")
        for s, z in ((r"$|0\rangle$", 1), (r"$|1\rangle$", -1)):
            k = formula(s, 64, CREAM)
            p = np.array(pr((0, 0, z))[0]) / S
            im.paste(k, (int(p[0] - k.width / 2), int(p[1] - k.height / 2 - z * 62)), k)
        im.save("%s/%03d.jpg" % (out, i), quality=94)


if __name__ == "__main__":
    dict(sign=sign, board=board, atom=atom, qubit=qubit)[sys.argv[1]](sys.argv[2])
