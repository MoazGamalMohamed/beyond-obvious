"""python3 pair.py TIMELINE.json CLIPS_DIR : Proton and Electron as they look in their own Shorts (fs_cartoon.py), acting to line 15 -> CLIPS_DIR/pe (1920x1080, 24 a second)
python3 pair.py --door WIN_DIR : the same pair waving, square, 12 a second -> WIN_DIR/d1_NNN.jpg"""
import math
import os
import shutil
import sys

import cairo
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import fs_cartoon as C  # noqa: E402
CORAL, CORAL2, TEAL, TEAL2 = (.93, .33, .22), (1., .56, .26), (.10, .66, .68), (.35, .86, .82)


def canvas(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def rgb(s):
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, bytes(s.get_data()), strides=(s.get_stride(), 4, 1))
    return Image.fromarray(a[..., 2::-1].copy())


def rgba(s):
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, bytes(s.get_data()), strides=(s.get_stride(), 4, 1)).astype(np.float32)
    al = np.maximum(a[..., 3:], 1)
    return Image.fromarray(np.concatenate([np.clip(a[..., 2::-1] * 255 / al, 0, 255), a[..., 3:]], -1).astype(np.uint8), "RGBA")


def shadow(ctx, x, y, r):
    C.ellipse(ctx, x, y, r, r * .16)
    ctx.set_source_rgba(.12, .03, .05, .30)
    ctx.fill()


def burst(ctx, w, h, t, a, b, rays=16):
    g = cairo.RadialGradient(w / 2, h / 2, 40, w / 2, h / 2, w * .62)
    g.add_color_stop_rgb(0, *C.mix(a, C.WHITE, .22))
    g.add_color_stop_rgb(1, *a)
    ctx.rectangle(0, 0, w, h)
    ctx.set_source(g)
    ctx.fill()
    for i in range(rays):
        q = t * .22 + i * 2 * math.pi / rays
        ctx.move_to(w / 2, h / 2)
        ctx.line_to(w / 2 + 2 * w * math.cos(q), h / 2 + 2 * w * math.sin(q))
        ctx.line_to(w / 2 + 2 * w * math.cos(q + math.pi / rays), h / 2 + 2 * w * math.sin(q + math.pi / rays))
        ctx.close_path()
    ctx.set_source_rgba(*b, .42)
    ctx.fill()
    for y in range(0, h + 40, 40):                       # comic dots towards the edges
        for x in range(0, w + 40, 40):
            r = 9 * C.clamp((math.hypot((x - w / 2) / w, (y - h / 2) / h) - .42) * 2.6)
            if r > .6:
                ctx.new_sub_path()
                ctx.arc(x + (20 if (y // 40) % 2 else 0), y, r, 0, 2 * math.pi)
    ctx.set_source_rgba(*C.mix(a, C.INK, .30), .40)
    ctx.fill()


def scene(T, lt, put, word, card, pic):
    """One picture. Proton strolls in on his name, Electron storms in on hers, two of their Shorts pop up between them, then both laugh."""
    W, H = 1920, 1080
    t0 = T.w(15) - .16
    p, e, laugh, got = (T.w(15, k) - t0 for k in (1, 2, 3, 4))
    s, c = canvas(W, H)
    burst(c, W, H, lt, CORAL, CORAL2)
    im = rgb(s).convert("RGBA")
    k = C.ease_out(C.prog(lt, e + .45, e + .75))
    for i, (n, x, r) in enumerate((("p1", 812, 4), ("p3", 1108, -4))):
        q = C.back(C.prog(lt, e + .42 + .16 * i, e + .72 + .16 * i))
        if q > .02:
            o = card(pic(n, max(0, lt - e - .42))).resize((270, 480), Image.LANCZOS).rotate(r + 1.5 * math.sin(lt * 3 + i), Image.BICUBIC, expand=True)
            put(im, o, x, 392 - 12 * math.sin(lt * 4 + i), q)
    s, c = canvas(W, H)
    G, SC = 846, 1.52
    fun = lt >= laugh
    # Proton, from the left
    a = C.ease_out(C.prog(lt, .0, p + .05))
    x = C.lerp(-260, 440, a)
    hop = abs(math.sin((lt - laugh) * 10.5)) * .22 if fun else 0
    shadow(c, x, G + 8, 150 - 40 * hop)
    walk = a < .98
    C.character(c, "P", x, G, SC, lt, mood="happy" if fun else "smug", talk=(.62 + .3 * math.sin(lt * 21)) if fun and lt < got + .3 else 0, look=(.7, 0), run=lt * 11 if walk else None, hop=hop,
                lean=.06 * math.sin(lt * 10.5) if fun else 0, arms="run" if walk else ("hips" if not fun else "cheer"))
    # Electron, from the right, too fast
    a = C.ease_out(C.prog(lt, e - .42, e + .04))
    x = C.lerp(2200, 1480, a)
    j = C.prog(lt, e + .02, e + .42)
    hop = 4 * j * (1 - j) * .75 + (abs(math.sin((lt - laugh) * 12 + .8)) * .42 if fun else 0)
    shadow(c, x, G + 8, 130 - 50 * min(1, hop))
    run = a < .97
    if 0 < a:
        C.character(c, "E", x, G, SC * 1.02, lt, mood="panic" if run else ("happy" if fun or lt > e + .5 else "shock"), talk=(.68 + .3 * math.sin(lt * 25)) if fun and lt < got + .35 else 0, look=(-.6, 0), facing=1, run=lt * 24 if run else None, hop=hop,
                    lean=-.10 if run else (.10 * math.sin(lt * 12) if fun else 0), arms="run" if run else "up", squash=-.10 * math.exp(-((lt - e - .46) / .05) ** 2))
        C.dust(c, 1500, G, lt, e - .02, n=9, s=1.3)
    if fun:
        C.confetti(c, lt, laugh, W / 2, 260, n=46, dur=2.0, spread=1.7)
    im.alpha_composite(rgba(s))
    for n, x, t1, col in (("بروتون", 440, p, (255, 214, 40)), ("إلكترون", 1480, e, (150, 246, 238))):
        q = C.back(C.prog(lt, t1 - .04, t1 + .22))
        if q > .02:
            put(im, word(n, 150, col, 12, 9), x, 150, q)
    return im.convert("RGB")


def door(out):
    W = 640
    for i in range(44):
        t = i / 12
        s, c = canvas(W, W)
        burst(c, W, W, t, TEAL, TEAL2)
        for x, who, m, a, ph in ((205, "P", "happy", ((-.95, -.75), (.25, .85)), 0), (440, "E", "happy", "up", 1.1)):
            hop = abs(math.sin(t * 5.2 + ph)) * (.12 if who == "P" else .34)
            shadow(c, x, 500, 58)
            C.character(c, who, x, 494, .80, t, mood=m, look=(.2, .1), arms=a, hop=hop, lean=.05 * math.sin(t * 6 + ph))
        rgb(s).save(os.path.join(out, "d1_%03d.jpg" % i), quality=93)


if __name__ == "__main__":
    if sys.argv[1] == "--door":
        door(sys.argv[2])
    else:
        import intro_cut as I
        T_, clips = I.T(sys.argv[1]), sys.argv[2]
        d = os.path.join(clips, "pe")
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        n = int((T_.w(16) - T_.w(15)) * 24) + 2
        one = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(n)
        for i in one:
            scene(T_, i / 24, I.put, I.word, I.card, lambda name, t: I.pic(clips, name, t)).save(os.path.join(d, "%03d.jpg" % i), quality=94, subsampling=0)
