# -*- coding: utf-8 -*-
"""«حصل فعلاً» — FS true-story short #2: Harrison Okene (2013), 3 days alive in an air pocket in a sunken tug.

Same cinematic silhouette look as the pilot (story.py) but a DISTINCT underwater world: teal murk darkening with
depth, cold diver torch-cones, a claustrophobic flooded cabin with a shrinking air pocket, and ONE warm moment —
a diver's hand clasped by a warm, living hand. Reuses story.py's generic primitives (sky, silo, captions, grade,
score, the voice-driven timeline); only the scene set, the 10-beat timeline and the story data are new here.

    python story_t002.py frame  T OUT.png [PKGDIR PRE]
    python story_t002.py sheet  OUT.png [a b]  |  [PKGDIR PRE]
    python story_t002.py render OUT.mp4 [PKGDIR PRE]

Verified true (BBC/press, 2013): the tug Jascon-4 capsized ~30 m down off Nigeria; cook Harrison Okene survived
~2.5-3 days in a ~1.2 m air pocket; divers recovering bodies after ~60 h found him alive; 11 of 12 crew died.
"""
import math, os, sys
import numpy as np
import skia
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story as S                                     # noqa: E402  (executes story.py; primitives + voice pipeline)
from story import (W, H, FPS, CX, CY, PAPER, GOLD,
                   sky, soft_rect, blob, glow, rays, motes, grade, flash, cam,
                   caption, bigcap, tag, silo, pose_curl, lerp3,
                   col, seg, smooth, eout, ein, back, lerp, clamp, ar_num, N, rig)   # noqa: E402

INK  = (6, 10, 14)
COLD = (150, 210, 230)            # cold diver / water light
WARM = (255, 170, 110)           # the living hand — the one warm note in a cold film

# underwater sky gradients (top -> bottom); depth darkens downward
SEA_SURF = [(0.0, (20, 22, 36)), (0.4, (34, 38, 56)), (0.7, (52, 58, 76)), (1.0, (40, 64, 76))]   # stormy dusk sea
SEA_MID  = [(0.0, (26, 82, 90)), (0.45, (16, 54, 62)), (0.8, (8, 28, 34)), (1.0, (4, 14, 18))]    # teal murk
SEA_DEEP = [(0.0, (12, 34, 40)), (0.5, (7, 20, 26)), (1.0, (2, 8, 12))]                           # deep / near dark
SEA_VOID = [(0.0, (8, 18, 24)), (0.6, (5, 11, 15)), (1.0, (2, 5, 8))]

RND = np.random.RandomState(2013)


# ================================================================== underwater scene elements
def bubbles(c, t, n, y0, y1, speed=70, seed=1, a=0.5, color=(200, 235, 240)):
    r = np.random.RandomState(seed)
    xs = r.uniform(0, W, n); ys = r.uniform(y0, y1, n); ph = r.uniform(0, 7, n)
    sz = r.uniform(2.5, 7, n); sp = r.uniform(0.7, 1.4, n); span = max(1.0, y1 - y0)
    for i in range(n):
        y = y0 + (ys[i] - y0 - t * speed * sp[i]) % span
        x = xs[i] + 12 * math.sin(t * 0.9 + ph[i]); rr = sz[i]
        pr = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=col(color, a))
        pr.setBlendMode(skia.BlendMode.kPlus); c.drawCircle(x, y, rr, pr)
        blob(c, x - rr * 0.3, y - rr * 0.3, rr * 0.4, rr * 0.4, (255, 255, 255), 0.5 * a, add=True)


def torch(c, ox, oy, ang, length=900, spread=240, a=0.5, color=COLD):
    """A diver's volumetric light-cone through the murk."""
    dx, dy = math.cos(ang), math.sin(ang); nx, ny = -dy, dx
    p = skia.Path(); p.moveTo(ox, oy)
    p.lineTo(ox + dx * length - nx * spread, oy + dy * length - ny * spread)
    p.lineTo(ox + dx * length + nx * spread, oy + dy * length + ny * spread); p.close()
    pt = skia.Paint(AntiAlias=True); pt.setBlendMode(skia.BlendMode.kPlus)
    pt.setShader(skia.GradientShader.MakeRadial((ox, oy), length, [col(color, 0.5 * a), col(color, 0.0)]))
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 34))
    c.drawPath(p, pt)
    glow(c, ox, oy, 70, color, 0.7 * a)


def sea(c, t, y, amp=80, color=(44, 74, 86)):
    """A stormy sea surface seen from just above the water."""
    path = skia.Path(); path.moveTo(-60, y)
    for i in range(0, W + 120, 40):
        yy = y + amp * math.sin(i * 0.004 + t * 0.9) + 0.35 * amp * math.sin(i * 0.011 - t * 1.3)
        path.lineTo(i, yy)
    path.lineTo(W + 60, y); path.lineTo(W + 60, H); path.lineTo(-60, H); path.close()
    sh = skia.GradientShader.MakeLinear([(0, y - amp), (0, H)], [col(color, 0.92), col((8, 22, 28), 0.98)])
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
    for i in range(0, W, 70):                                   # whitecaps on the crests
        s = math.sin(i * 0.004 + t * 0.9)
        if s > 0.6:
            blob(c, i, y + amp * s - 6, 38, 6, (200, 224, 224), 0.4, blur=6, add=True)


def _rot(lx, ly, cx, cy, deg, s):
    a = math.radians(deg)
    return (cx + (lx * s) * math.cos(a) - (ly * s) * math.sin(a),
            cy + (lx * s) * math.sin(a) + (ly * s) * math.cos(a))


def tug(c, x, y, s, roll, rim=WARM, rim_a=0.42, light=True):
    """A small tug/boat silhouette. roll (deg) rolls it over for the capsize / lays it on its side as a wreck."""
    def draw(cc):
        cc.save(); cc.translate(x, y); cc.rotate(roll); cc.scale(s, s)
        hull = skia.Path(); hull.moveTo(-160, -6); hull.lineTo(160, -6); hull.lineTo(120, 72); hull.lineTo(-120, 72); hull.close()
        cc.drawPath(hull, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cab = skia.Path(); cab.addRoundRect(skia.Rect.MakeLTRB(-72, -86, 44, -6), 10, 10)
        cc.drawPath(cab, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(56, -74, 96, -6), skia.Paint(Color=col(N.WHITE)))     # funnel
        cc.drawRect(skia.Rect.MakeLTRB(-8, -182, 2, -86), skia.Paint(Color=col(N.WHITE)))    # mast
        cc.restore()
    silo(c, draw, rim=rim, rim_a=rim_a, tint=(10, 16, 20))
    if light:
        wx, wy = _rot(-16, -46, x, y, roll, s)
        glow(c, wx, wy, 34 * s, GOLD, 0.7)
        soft_rect(c, wx - 10 * s, wy - 10 * s, wx + 10 * s, wy + 10 * s, GOLD, 0.85)


def cabin(c, t, wl, headup=0.0):
    """Interior cutaway of the flooded cabin: a dark chamber, a shrinking trapped-air gap at the ceiling,
    a rising water surface (wl = its y), and Harrison's head+shoulders pressed up into the last of the air."""
    x0, y0, x1, y1 = 206, 452, 874, 1540
    soft_rect(c, x0, y0, x1, y1, (7, 13, 17), 0.99)                                           # dark chamber
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, wl), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, y0), (0, wl)], [col((70, 120, 130), 0.16), col((70, 120, 130), 0.0)])))          # faint trapped air
    soft_rect(c, x0, y0 - 2, x1, y0 + 10, (120, 170, 180), 0.4, blur=7)                        # ceiling catch-light
    for xx in (x0, x1):
        soft_rect(c, xx - 7, y0, xx + 7, y1, (20, 34, 40), 0.5, blur=5)                        # wall edges
    c.drawRect(skia.Rect.MakeLTRB(x0, wl, x1, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, wl), (0, y1)], [col((26, 70, 78), 0.92), col((6, 18, 22), 0.98)])))               # water body
    hx = CX + 8
    def draw(cc):
        sh = skia.Path(); sh.moveTo(hx - 120, wl + 44); sh.quadTo(hx, wl - 150 - 24 * headup, hx + 120, wl + 44); sh.close()
        cc.drawPath(sh, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.drawCircle(hx, wl - 150 - 24 * headup, 54, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
    silo(c, draw, rim=COLD, rim_a=0.5, tint=(9, 16, 20), rim_off=(5, -6))
    wline = skia.Path(); wline.moveTo(x0, wl)                                                   # bright waterline
    for i in range(int(x0), int(x1) + 24, 24):
        wline.lineTo(i, wl + 7 * math.sin(i * 0.05 + t * 2.2))
    c.drawPath(wline, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4,
               Color=col((190, 228, 224), 0.7), ImageFilter=skia.ImageFilters.Blur(4, 4)))
    bubbles(c, t, 10, wl + 20, y1 - 20, speed=60, seed=4, a=0.4, color=(150, 210, 210))


def diver(c, x, y, s, t, ang=96, rim=COLD):
    def draw(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang - 90); cc.scale(s, s)
        body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(-34, -50, 34, 72), 22, 22)
        cc.drawPath(body, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.drawCircle(0, -76, 28, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))               # hooded head
        cc.drawRect(skia.Rect.MakeLTRB(22, -46, 52, 42), skia.Paint(Color=col(N.WHITE)))        # tank
        for lx in (-18, 18):
            cc.drawRect(skia.Rect.MakeLTRB(lx - 11, 68, lx + 11, 152), skia.Paint(Color=col(N.WHITE)))
            fin = skia.Path(); fin.moveTo(lx - 22, 152); fin.lineTo(lx + 26, 152); fin.lineTo(lx + 2, 200); fin.close()
            cc.drawPath(fin, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.restore()
    silo(c, draw, rim=rim, rim_a=0.5, tint=(10, 18, 22))


def _forearm(cc, fromx, y, dirn, reach):
    L = 300 * reach; hx = fromx + dirn * L
    cc.drawRect(skia.Rect.MakeLTRB(min(fromx, hx), y - 22, max(fromx, hx), y + 22), skia.Paint(Color=col(N.WHITE)))
    cc.drawCircle(hx, y, 48, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
    for k in range(4):
        fy = y - 34 + k * 20
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(hx + dirn * 20, fy, hx + dirn * 92, fy + 13), 6, 6)
        cc.drawPath(f, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))


def hand_grab(c, t, k):
    """A cold gloved hand (left) and a warm living hand (right) clasping at centre, a warm burst growing with k."""
    y = CY + 30; reach = lerp(0.55, 1.0, k)
    silo(c, lambda cc: _forearm(cc, 120, y, +1, reach), rim=COLD, rim_a=0.5, tint=(10, 18, 22))
    silo(c, lambda cc: _forearm(cc, W - 120, y, -1, reach), rim=WARM, rim_a=0.6, tint=(22, 15, 10))
    glow(c, CX, y, lerp(40, 210, k), (255, 180, 110), 0.6 * k)
    glow(c, CX, y, lerp(20, 90, k), (255, 235, 195), 0.85 * k)


def seabed(c, t):
    ridge = skia.Path(); ridge.moveTo(-40, 1500)
    for i in range(0, W + 80, 80): ridge.lineTo(i, 1480 + 26 * math.sin(i * 0.004 + 1.2))
    ridge.lineTo(W + 40, H); ridge.lineTo(-40, H); ridge.close()
    c.drawPath(ridge, skia.Paint(AntiAlias=True, Color=col((6, 16, 18), 0.99)))


def hand_reach(c, x, y, s, t, warm=True):
    rim = WARM if warm else COLD
    def draw(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s); cc.rotate(-24 + 4 * math.sin(t * 1.3))
        cc.drawRect(skia.Rect.MakeLTRB(-10, -18, 150, 18), skia.Paint(Color=col(N.WHITE)))
        cc.drawCircle(150, 0, 40, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        for k in range(4):
            fy = -30 + k * 17
            r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(166, fy, 220, fy + 11), 5, 5)
            cc.drawPath(r, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.restore()
    silo(c, draw, rim=rim, rim_a=0.6, tint=((22, 15, 10) if warm else (10, 18, 22)))


def sound_rings(c, cx, cy, t, a, n=3):
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1.0; r = lerp(30, 520, ph); aa = a * (1 - ph) * 0.5
        c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                     Color=col((120, 180, 190), aa)))


def fish(c, t, n, y0, y1, seed=2, a=0.5):
    r = np.random.RandomState(seed); ys = r.uniform(y0, y1, n); ph = r.uniform(0, 7, n)
    sp = r.uniform(40, 90, n); sc = r.uniform(0.6, 1.3, n); dr = r.choice([-1, 1], n)
    for i in range(n):
        x = (t * sp[i] + ph[i] * 160) % (W + 200) - 100
        if dr[i] < 0: x = W - x
        y = ys[i] + 18 * math.sin(t * 0.8 + ph[i])
        blob(c, x, y, 26 * sc[i], 10 * sc[i], (12, 26, 30), a)
        tail = skia.Path(); tail.moveTo(x - dr[i] * 26 * sc[i], y)
        tail.lineTo(x - dr[i] * 48 * sc[i], y - 12 * sc[i]); tail.lineTo(x - dr[i] * 48 * sc[i], y + 12 * sc[i]); tail.close()
        c.drawPath(tail, skia.Paint(AntiAlias=True, Color=col((12, 26, 30), a)))
        blob(c, x + dr[i] * 8 * sc[i], y - 2, 3, 3, (150, 200, 205), 0.4 * a, add=True)


def _person(c, x, y, a, color, rim, sc=2.0):
    """A clear person icon for the 12->1 payoff grid (bigger than story._mini since only 12 cells)."""
    if a <= 0.02: return
    pr = skia.Paint(AntiAlias=True, Color=col(rim, 0.5 * a)); pr.setBlendMode(skia.BlendMode.kPlus)
    pr.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))
    c.drawCircle(x - 3, y - 29 * sc, 15 * sc, pr)
    pb = skia.Paint(AntiAlias=True, Color=col(color, a))
    c.drawCircle(x, y - 26 * sc, 13 * sc, pb)
    b = skia.Path(); b.moveTo(x - 15 * sc, y + 24 * sc); b.quadTo(x, y - 14 * sc, x + 15 * sc, y + 24 * sc); b.close()
    c.drawPath(b, pb)


# ================================================================== timeline + captions (10 beats, A..I + endcard Z)
DUR = 46.0
A0, B0, C0, D0, E0, F0, G0, H0, I0, END0 = 0.0, 4.6, 8.8, 13.4, 18.0, 22.0, 26.4, 30.8, 35.2, 40.2
BOUNDS = [B0, C0, D0, E0, F0, G0, H0, I0, END0]
LEAK = [(150, 212, 255), (120, 200, 220), (160, 220, 235), (140, 210, 225),
        (170, 224, 240), (130, 205, 225), (255, 196, 150), (150, 215, 235), (255, 210, 160)]

SUB_A  = "قصة حقيقية — حصلت فعلاً"
CAP_A  = "مركب غرقت لتحت البحر، وبعد ٣ أيام الغطاسين لقوا راجل... لسه عايش"
CAP_B  = "سنة ٢٠١٣، موجة عالية قلبت مركب صغير قدام شط نيجيريا"
CAP_C  = "هاريسون الطباخ كان في الحمام لما المركب نزل ٣٠ متر تحت البحر"
CAP_D  = "لقى نفسه في أوضة صغيرة فيها شوية هوا... بس مفيش أكل، ولا نور، ولا دفا"
CAP_E  = "المية الساقعة بتعلى عليه، والهوا بيخلص شوية شوية"
CAP_F  = "فضل في الضلمة ٣ أيام، سامع صوت السمك حواليه"
CAP_G  = "بعد ٦٠ ساعة، غطاسين نزلوا عشان يطلعوا اللي ماتوا بس"
CAP_H  = "غطاس مد إيده... فإيد دافية مسكتها. الراجل كان عايش!"
CAP_I  = "من ١٢ راكب كانوا في المركب... عاش واحد بس... هاريسون"

CAPS      = [CAP_A, CAP_B, CAP_C, CAP_D, CAP_E, CAP_F, CAP_G, CAP_H, CAP_I, None]   # None = endcard
LINE_BEAT = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"]
FLOOR     = {"A": 4.8, "B": 3.8, "C": 4.2, "D": 4.8, "E": 3.8, "F": 4.2, "G": 4.3, "H": 4.5, "I": 4.8, "Z": 5.4}
VO        = None


def transition(c, t):
    for bi, b in enumerate(BOUNDS):
        d = abs(t - b)
        if d < 0.22:
            k = 1 - d / 0.22; color = LEAK[bi % len(LEAK)]
            cx = lerp(-260, W + 260, (t - (b - 0.22)) / 0.44)
            pt = skia.Paint(AntiAlias=True); pt.setBlendMode(skia.BlendMode.kPlus)
            pt.setShader(skia.GradientShader.MakeLinear([(cx - 340, 0), (cx + 340, 0)],
                         [col(color, 0), col(color, 0.6 * k), col(color, 0)], [0, 0.5, 1]))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), pt)
            c.drawPaint(skia.Paint(Color=col(color, 0.1 * k)))


def scene(c, t):
    # -------- A hook: a wreck on the seabed; a diver's torch finds a reaching warm hand
    if t < B0:
        u = t - A0
        sky(c, SEA_DEEP)
        motes(c, t, 40, (90, 150, 160), 0.22, speed=-16, seed=3)
        seabed(c, t)
        tug(c, CX - 150, 1430, 0.64, roll=102, rim=(140, 196, 214), rim_a=0.5, light=False)   # wreck on its side
        torch(c, 150, 70, math.radians(66) + 0.05 * math.sin(u * 0.8), length=1600, spread=360, a=0.5)
        hand_reach(c, CX + 130, 1286, 0.95, t, warm=True)
        bubbles(c, t, 14, 700, 1460, speed=80, seed=7, a=0.4)

    # -------- B capsize: a high wave rolls the tug over at the dusk surface
    elif t < C0:
        u = t - B0
        sky(c, SEA_SURF)
        for (bx, by, br) in ((W * 0.2, 240, 170), (W * 0.65, 170, 150), (W * 0.9, 300, 130)):
            blob(c, bx, by, br, br * 0.5, (14, 16, 28), 0.7, blur=26)
        roll = lerp(-8, -98, smooth(seg(u, 1.2, 3.0)))
        ty = 940 + 40 * math.sin(u * 1.2) - 70 * smooth(seg(u, 1.2, 3.0))
        tug(c, CX + 20, ty, 0.6, roll=roll, rim=WARM, rim_a=0.42, light=(u < 1.4))
        sea(c, t, 980, amp=118, color=(44, 74, 86))
        motes(c, t, 50, (210, 224, 224), 0.4, y0=760, y1=1080, speed=120, seed=9)          # spray
        if 1.0 < u < 1.6: flash(c, 0.3 * (1 - abs(u - 1.3) / 0.3), (210, 230, 235))

    # -------- C the sink: the boat descends ~30 m, the murk darkening around it
    elif t < D0:
        u = t - C0
        sky(c, SEA_MID)
        rays(c, W * 0.4, -200, (150, 205, 215), 0.12, t)                                    # surface shafts fade with depth
        depth = eout(seg(u, 0.1, 4.0))
        ty = lerp(360, 1360, depth)
        tug(c, CX + 10, ty, lerp(0.64, 0.5, depth), roll=-64, rim=WARM, rim_a=0.42 * (1 - 0.6 * depth), light=(depth < 0.6))
        bubbles(c, t, 24, ty - 60, ty + 700, speed=130, seed=9, a=0.45)
        motes(c, t, 40, (70, 120, 130), 0.2, speed=46, seed=11)

    # -------- D the air pocket: a tiny dark cabin with a sliver of trapped air
    elif t < E0:
        sky(c, SEA_DEEP)
        cabin(c, t, wl=1090, headup=0.0)

    # -------- E the cold water rises, the air runs out
    elif t < F0:
        u = t - E0
        sky(c, SEA_DEEP)
        p = smooth(seg(u, 0.4, 4.2))
        cabin(c, t, wl=lerp(1090, 770, p), headup=p)

    # -------- F alone in the dark for 3 days, hearing the sea around him
    elif t < G0:
        u = t - F0
        sky(c, SEA_VOID)
        glow(c, CX, CY + 120, 420, (14, 30, 40), 0.5)
        fish(c, t, 5, 620, 1200, seed=5, a=0.4)
        sound_rings(c, CX - 36, 1120, t, 0.5)
        silo(c, lambda cc: pose_curl(cc, (CX - 36, 1120), 0.92, t), rim=(140, 196, 214), rim_a=0.48)
        motes(c, t, 26, (70, 120, 135), 0.18, speed=-10, seed=13)

    # -------- G divers descend through the murk for the dead
    elif t < H0:
        u = t - G0
        sky(c, SEA_MID)
        motes(c, t, 44, (80, 140, 155), 0.22, speed=36, seed=15)
        for (dx, delay, sd) in ((-130, 0.0, 21), (150, 0.6, 22)):
            dy = lerp(240, 760, eout(seg(u, delay, delay + 4.0)))
            torch(c, CX + dx, dy + 40, math.radians(90) + 0.06 * math.sin(u + sd), length=900, spread=230, a=0.4)
            diver(c, CX + dx, dy, 0.6, t, ang=96)
            bubbles(c, t, 8, dy - 260, dy, speed=70, seed=sd, a=0.4)
        tug(c, CX - 20, 1540, 0.5, roll=90, rim=(90, 150, 170), rim_a=0.3, light=False)

    # -------- H the hand grab — he is alive
    elif t < I0:
        u = t - H0
        sky(c, SEA_DEEP)
        glow(c, CX, CY + 30, 360, (20, 36, 46), 0.5)
        bubbles(c, t, 14, 600, 1300, speed=70, seed=17, a=0.35)
        hand_grab(c, t, k=smooth(seg(u, 0.4, 2.6)))

    # -------- I payoff: 12 aboard, 11 go dark, 1 stays lit
    elif t < END0:
        u = t - I0
        sky(c, SEA_VOID)
        glow(c, CX, CY + 120, 520, (24, 40, 52), 0.5)
        grid_count(c, u)

    # -------- END card: series mark + follow nudge + open loop (Yamaguchi, both atomic bombs)
    else:
        u = t - END0
        sky(c, SEA_VOID)
        glow(c, CX, CY, 560, (26, 42, 54), 0.5)
        endcard(c, u)


def grid_count(c, u):
    cols, rows = 4, 3
    total = 12; gw, gh = 560, 620; x0, y0 = CX - gw / 2, 700
    survivor = 6
    for i in range(total):
        cx = x0 + (i % cols) * (gw / (cols - 1)); cy = y0 + (i // cols) * (gh / (rows - 1))
        appear = seg(u, 0.2 + (i % cols) * 0.04, 0.8 + (i % cols) * 0.04)
        if i == survivor:
            a = appear; lit = smooth(seg(u, 2.4, 3.4))
            glow(c, cx, cy - 10, 80 + 26 * lit, GOLD, 0.5 * lit * a)
            _person(c, cx, cy, a, color=lerp3(PAPER, GOLD, lit), rim=GOLD)
        else:
            fall = smooth(seg(u, 2.2 + i * 0.03, 3.1 + i * 0.03)); a = appear * (1 - 0.86 * fall)
            _person(c, cx, cy + 26 * fall, a, color=(70, 90, 100), rim=(90, 120, 135))
    n = int(lerp(0, total, eout(seg(u, 0.2, 1.6)))) if u < 2.2 else 1
    N.text(c, ar_num(n), CX, 460, 150, GOLD if u > 2.4 else PAPER, seg(u, 0.1, 0.5), wt="Black")


def endcard(c, u):
    af = smooth(seg(u, 0.2, 0.7))                               # follow nudge FIRST, tied to a reason
    if af > 0.01:
        c.drawRoundRect(skia.Rect.MakeLTRB(CX - 330, 300, CX + 330, 414), 56, 56,
                        skia.Paint(AntiAlias=True, Color=col((214, 70, 64), 0.94 * af)))
        N.text(c, "تابِعنا — كل يوم حكاية جديدة", CX, 358, 46, PAPER, af, wt="ExtraBold", maxw=600)
    N.text(c, "حصل فعلاً", CX, 700, 150, PAPER, smooth(seg(u, 0.9, 1.5)), 0.84 + 0.16 * back(seg(u, 0.9, 1.6)), wt="Black")
    soft_rect(c, CX - 150, 790, CX + 150, 796, GOLD, smooth(seg(u, 1.2, 1.7)))
    N.text(c, "أغرب من الخيال", CX, 884, 74, GOLD, smooth(seg(u, 1.5, 2.1)), wt="ExtraBold")
    al = smooth(seg(u, 2.4, 2.9))                               # open loop -> tomorrow (Yamaguchi: both A-bombs)
    if al > 0.01:
        for dx in (-78, 78):
            glow(c, CX + dx, 1300, 94, (255, 210, 150), 0.5 * al)
            glow(c, CX + dx, 1300, 42, (255, 245, 210), 0.85 * al)
        N.text(c, "بكرة: راجل عاش بعد ما اتضرب قصاده قنبلتين نوويتين", CX, 1480, 46, GOLD, al, wt="Bold", maxw=W * 0.84)


# ================================================================== frame
VF = S.VF


def cap_vo(c, t):
    lst = VO["lst"]; n = VO["n"]
    for i in range(n - 1):                                     # 0..8 (line 9 = endcard)
        t0 = 0.0 if i == 0 else lst[i] - 0.1
        t1 = lst[i + 1] - 0.15
        if t < t0 - 0.05 or t > t1 + 0.5: continue
        if i == 0:
            bigcap(c, CAP_A, t, 0.0, t1, sub=SUB_A, y=1120)
        elif i == 8:
            caption(c, CAPS[i], t, t0, t1, y=1520, px=74)
        else:
            caption(c, CAPS[i], t, t0, t1)
            if i == 2: tag(c, "٣٠ متر تحت سطح البحر", t, lst[2] + 0.9)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(col(INK))
    c.save()
    if t < B0:            cam(c, 1.04 + 0.12 * eout(seg(t, 0.3, 4.2)), CX + 40, 1200, t=t)
    elif t < C0:
        u = t - B0; sh = 20 * max(0, 1 - abs(u - 1.4) / 0.5)
        cam(c, 1.02 + 0.04 * math.sin(u * 0.8), CX, 980, shake=sh, t=t)
    elif t < D0:          cam(c, 1.14 - 0.1 * eout(seg(t - C0, 0, 4)), CX, 760, t=t)
    elif t < E0:          cam(c, 1.08 + 0.04 * math.sin((t - D0) * 0.5), CX, 980, t=t)
    elif t < F0:          cam(c, 1.06 + 0.08 * eout(seg(t - E0, 0, 4.2)), CX, 900, t=t)
    elif t < G0:          cam(c, 1.02 + 0.02 * math.sin((t - F0) * 0.3), CX, CY + 60, t=t)
    elif t < H0:          cam(c, 1.1 - 0.08 * eout(seg(t - G0, 0, 4)), CX, 620, t=t)
    elif t < I0:
        u = t - H0; sh = 10 * max(0, 1 - abs(u - 0.8) / 0.4)
        cam(c, 1.0 + 0.3 * ein(seg(u, 0.3, 2.4)), CX, CY + 30, shake=sh, t=t)
    elif t < END0:        cam(c, 1.0 + 0.04 * math.sin((t - I0) * 0.4), CX, CY, t=t)
    else:                 cam(c, 1.0 + 0.02 * (t - END0), CX, CY, t=t)
    scene(c, t)
    c.restore()

    if abs(t - (B0 + 1.4)) < 0.07: flash(c, 1 - abs(t - (B0 + 1.4)) / 0.07, (220, 235, 240))
    if abs(t - H0) < 0.07:         flash(c, 1 - abs(t - H0) / 0.07, (255, 220, 180))

    grade(c, t, fade_in=1 - seg(t, 0, 0.5), fade_out=seg(t, DUR - 0.6, DUR))
    transition(c, t)

    if VO:
        cap_vo(c, t)
    elif t < B0:     bigcap(c, CAP_A, t, 0.6, B0 - 0.2, sub=SUB_A, y=1120)
    elif t < C0:     caption(c, CAP_B, t, B0 + 0.3, C0 - 0.2)
    elif t < D0:     (caption(c, CAP_C, t, C0 + 0.3, D0 - 0.2), tag(c, "٣٠ متر تحت سطح البحر", t, C0 + 1.9))
    elif t < E0:     caption(c, CAP_D, t, D0 + 0.4, E0 - 0.2)
    elif t < F0:     caption(c, CAP_E, t, E0 + 0.4, F0 - 0.2)
    elif t < G0:     caption(c, CAP_F, t, F0 + 0.4, G0 - 0.2)
    elif t < H0:     caption(c, CAP_G, t, G0 + 0.4, H0 - 0.2)
    elif t < I0:     caption(c, CAP_H, t, H0 + 0.5, I0 - 0.2)
    elif t < END0:   caption(c, CAP_I, t, I0 + 2.9, END0 - 0.2, y=1520, px=74)

    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ================================================================== voice-driven timeline + score + render
BED = S.BED
BED_START = 0.0


def load_vo(pkgdir, pre):
    """Drive the whole timeline from the voice package (generalized beat order from LINE_BEAT)."""
    import wave
    global VO, DUR, A0, B0, C0, D0, E0, F0, G0, H0, I0, END0, BOUNDS
    HEAD, GAP, TAIL = 0.5, 0.30, 0.35
    segs = []; sr = S.SR
    for i in range(len(LINE_BEAT)):
        with wave.open(os.path.join(pkgdir, "%s_%02d.wav" % (pre, i))) as w:
            sr = w.getframerate(); nch = w.getnchannels()
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
        segs.append(a.reshape(-1, 2).mean(axis=1) if nch == 2 else a)
    lst = [0.0] * len(segs); ldur = [len(a) / sr for a in segs]
    bstart = {}; cur = HEAD; bs = 0.0
    for b in list(dict.fromkeys(LINE_BEAT)):                    # generalized: whatever beats this story uses, in order
        bstart[b] = bs; cur = max(cur, bs)
        for j, i in enumerate([k for k in range(len(LINE_BEAT)) if LINE_BEAT[k] == b]):
            if j: cur += GAP
            lst[i] = cur; cur += ldur[i]
        bs = max(cur + TAIL, bs + FLOOR[b]); cur = bs
    DUR = bs
    A0, B0, C0, D0, E0 = bstart["A"], bstart["B"], bstart["C"], bstart["D"], bstart["E"]
    F0, G0, H0, I0, END0 = bstart["F"], bstart["G"], bstart["H"], bstart["I"], bstart["Z"]
    BOUNDS = [B0, C0, D0, E0, F0, G0, H0, I0, END0]
    buf = np.zeros(int(DUR * sr) + sr, dtype=np.float32)
    for i, a in enumerate(segs):
        s = int(lst[i] * sr); buf[s:s + len(a)] += a
    buf = np.clip(buf / (float(np.max(np.abs(buf))) or 1.0) * 0.97, -1, 1)
    narr = os.path.join(pkgdir, "_narration_built.wav")
    with wave.open(narr, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    VO = {"path": narr, "lst": lst, "ldur": ldur, "n": len(segs)}
    print("[t002] voice loaded: %d lines, DUR=%.2fs" % (len(segs), DUR))
    return VO


def score(out):
    """DUR-long excerpt of the licensed bed, shaped by a beat-keyed volume envelope: mysterious at the hook,
    SWELL on the capsize, dread on the sink, pull back and tense for the flooded cabin, lowest in the dark,
    lift as the divers come, PEAK (warm) on the grab, settle under the payoff + endcard."""
    import wave, subprocess
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), BED)
    tmp = out + ".raw.wav"; fo = max(0.0, DUR - 2.7)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", "%.3f" % BED_START, "-t", "%.3f" % DUR, "-i", src,
         "-af", "afade=t=in:st=0:d=0.9,afade=t=out:st=%.2f:d=2.7" % fo,
         "-ar", str(S.SR), "-ac", "1", tmp], check=True)
    with wave.open(tmp) as w:
        sr = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    tt = np.arange(len(data)) / sr
    xs = [0.0,  B0,   B0 + 1.6, C0 + 0.4, D0,   E0,   F0,   F0 + 2.0, G0,   H0,   H0 + 1.3, I0,   I0 + 2.2, END0, DUR]
    ys = [0.80, 0.62, 1.0,      0.86,     0.46, 0.50, 0.40, 0.40,     0.62, 0.78, 1.0,      0.92, 0.70,     0.60, 0.55]
    data = np.clip(data * np.interp(tt, xs, ys), -32768, 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(data.tobytes())
    os.remove(tmp)


def render(out, pkgdir=None, pre=None):
    import subprocess
    if pkgdir: load_vo(pkgdir, pre)
    music = out + ".music.wav"; score(music)
    n = int(DUR * FPS)
    head = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-"]
    tail = ["-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    if VO:
        fc = ("[0:v]" + VF + "[v];"
              "[2:a]apad,atrim=0:%.3f,volume=1.1,asplit=2[vo1][vo2];" % DUR +
              "[1:a][vo1]sidechaincompress=threshold=0.05:ratio=6:attack=25:release=350[duck];"
              "[duck][vo2]amix=inputs=2:normalize=0:dropout_transition=0,"
              "loudnorm=I=-16:TP=-1.5:LRA=11[a]")
        cmd = head + ["-i", music, "-i", VO["path"], "-filter_complex", fc, "-map", "[v]", "-map", "[a]"] + tail
    else:
        cmd = head + ["-i", music, "-vf", VF, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                      "-map", "0:v", "-map", "1:a"] + tail
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
        if i % 120 == 0: print("[t002] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(music); print("[t002] wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":
        render(*sys.argv[2:5]) if len(sys.argv) > 4 else render(sys.argv[2])
    else:
        if len(sys.argv) > 4 and cmd in ("frame", "sheet") and os.path.isdir(sys.argv[-2]):
            load_vo(sys.argv[-2], sys.argv[-1]); del sys.argv[-2:]
        if cmd == "frame":
            Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
        elif cmd == "sheet":
            a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
            b = float(sys.argv[4]) if len(sys.argv) > 4 else DUR - 0.5
            ts = [lerp(a, b, i / 11) for i in range(12)]
            ims = [Image.fromarray(frame(x)).resize((360, 640)) for x in ts]
            sh = Image.new("RGB", (360 * 6, 640 * 2))
            for i, im in enumerate(ims): sh.paste(im, ((i % 6) * 360, (i // 6) * 640))
            sh.save(sys.argv[2]); print("sheet", [round(x, 1) for x in ts])
