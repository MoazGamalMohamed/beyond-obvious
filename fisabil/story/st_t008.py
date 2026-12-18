# -*- coding: utf-8 -*-
"""FS-T008 — عمال منجم تشيلي: 33 miners trapped 700 m down for 69 days (2010), all rescued. Verified.
Library cave + count(33 all alive). `python st_t008.py sheet OUT.png`."""
import math

import numpy as np
import skia

import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, CY, GOLD, AMBER, PAPER, col, seg, eout, smooth, lerp

# ---------------------------------------------------------------- T008 scenes (every beat acts out its line)
EARTH = [(52, 40, 34), (40, 31, 28), (30, 24, 23), (21, 17, 18), (13, 11, 13)]   # strata, light -> deep
NIGHT = [(0.0, (10, 14, 30)), (0.6, (22, 26, 48)), (1.0, (44, 40, 60))]


def _strata(c, top, seed=4):
    """Ground cut-away from y=top to the bottom: five rock bands with faint speckle."""
    hh = (H - top) / len(EARTH)
    for i, clr in enumerate(EARTH):
        p = skia.Path(); y0 = top + i * hh
        p.moveTo(0, y0)
        for x in range(0, W + 60, 60):
            p.lineTo(x, y0 + (10 * math.sin(x * 0.011 + i * 1.7) if i else 0))
        p.lineTo(W, H); p.lineTo(0, H); p.close()
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(clr, 1.0)))
    r = np.random.RandomState(seed)
    dot = skia.Paint(AntiAlias=True, Color=col((70, 58, 50), 0.35))
    for _ in range(140):
        c.drawCircle(r.uniform(0, W), r.uniform(top + 20, H), r.uniform(1.5, 4), dot)


def _minis(c, n, cx, cy, cols, dx=30, dy=54, k=0.62, alpha=1.0):
    """n tiny people in rows (scaled down), centred on (cx, cy)."""
    rows = (n + cols - 1) // cols
    c.save(); c.translate(cx, cy); c.scale(k, k)
    for i in range(n):
        r_, q = divmod(i, cols)
        m = min(cols, n - r_ * cols)
        x = (q - (m - 1) / 2) * dx / k * 0.62
        y = (r_ - (rows - 1) / 2) * dy / k * 0.62
        S._mini(c, x, y, alpha, (24, 22, 26), (255, 196, 120))
    c.restore()


def _headframe(c, x, base, t, k=1.0):
    """Mine headframe: A-frame legs, braces, a turning wheel and the cable into the shaft."""
    ink = skia.Paint(AntiAlias=True, Color=col((14, 12, 18), 1.0), Style=skia.Paint.kStroke_Style,
                     StrokeWidth=10 * k, StrokeCap=skia.Paint.kRound_Cap)
    top = base - 360 * k
    for sx in (-1, 1):
        c.drawLine(x + sx * 95 * k, base, x + sx * 22 * k, top, ink)
    for f in (0.3, 0.6):
        y = base - (base - top) * f; w = lerp(95, 22, f) * k
        c.drawLine(x - w, y, x + w, y, ink)
    wy = top - 30 * k
    c.drawCircle(x, wy, 46 * k, ink)
    for i in range(4):
        a = t * 1.6 + i * math.pi / 4
        c.drawLine(x - 46 * k * math.cos(a), wy - 46 * k * math.sin(a), x + 46 * k * math.cos(a), wy + 46 * k * math.sin(a), ink)
    thin = skia.Paint(AntiAlias=True, Color=col((14, 12, 18), 1.0), Style=skia.Paint.kStroke_Style, StrokeWidth=3 * k)
    c.drawLine(x + 46 * k, wy, x + 46 * k, base, thin)
    c.drawRect(skia.Rect.MakeLTRB(x - 40 * k, base - 6, x + 40 * k, base + 40 * k), skia.Paint(AntiAlias=True, Color=col((6, 5, 8))))


@E.scene("mine_cut")
def mine_cut(c, t, u, p):
    """Hook: the whole story in one frame: desert surface on top, 700 m of rock, and all 33 men alive
    in the refuge at the bottom under their head-lamps."""
    S.sky(c, S.SKY_DUSK)
    top = 800
    _strata(c, top)
    _headframe(c, W * 0.78, top, t, k=0.55)
    tun = skia.Paint(AntiAlias=True, Color=col((6, 5, 8), 1.0), Style=skia.Paint.kStroke_Style, StrokeWidth=26,
                     StrokeJoin=skia.Paint.kRound_Join)
    path = skia.Path(); path.moveTo(W * 0.78, top + 20)                    # switch-back ramp down to the refuge
    for i, (xx, yy) in enumerate([(0.30, 0.0), (0.72, 0.18), (0.28, 0.36), (0.70, 0.54), (0.50, 0.70)]):
        path.lineTo(W * xx, top + 60 + (1330 - top - 60) * yy + (60 if i == 0 else 0))
    c.drawPath(path, tun)
    ch_y = 1390
    S.blob(c, CX, ch_y, 300, 105, (6, 5, 8), 1.0)                        # the refuge chamber
    flick = 0.85 + 0.15 * math.sin(t * 7.0)
    S.glow(c, CX, ch_y, 300, (255, 200, 130), 0.42 * flick)
    _minis(c, 33, CX, ch_y + 8, 11, dx=46, dy=62, k=0.7, alpha=0.95)
    S.motes(c, t, 26, (180, 150, 110), 0.22, y0=ch_y - 120, y1=ch_y + 90, speed=6, seed=3, rx=2)


@E.scene("mine_surface")
def mine_surface(c, t, u, p):
    """2010, the San José gold-and-copper mine in Chile's desert: headframe over the shaft, a miner walks in."""
    E.SCENES["desert"](c, t, u, {"sky": "DUSK"})
    _headframe(c, W * 0.70, 1300, t, k=1.0)
    S.glow(c, W * 0.70, 1290, 140, (255, 180, 110), 0.25)
    E.actor(c, "walk", (lerp(W * 0.18, W * 0.52, eout(seg(u, 0, 4.0))), 1330), 0.5, t, facing=1, rim=AMBER, rim_a=0.55)


@E.scene("collapse")
def collapse(c, t, u, p):
    """A tower-sized slab of rock drops and seals the lit tunnel — the only way out."""
    S.sky(c, [(0.0, (8, 10, 16)), (1.0, (3, 4, 8))])
    S.soft_rect(c, 0, 0, W, 330, (5, 6, 10), 0.98)
    S.soft_rect(c, 0, 1360, W, H, (4, 5, 9), 0.98)
    hit = p.get("hit", 0.9)
    k = eout(seg(u, hit - 0.45, hit))                                       # slab fall
    open_a = 1.0 - seg(u, hit - 0.05, hit + 0.25)
    ex = W * 0.74
    S.glow(c, ex, 1050, 300, (255, 214, 150), 0.55 * open_a)              # daylight down the exit tunnel
    S.soft_rect(c, ex - 120, 760, ex + 120, 1360, (255, 222, 170), 0.35 * open_a, blur=30)
    sy = lerp(-700, 700, k)
    slab = skia.Path(); slab.moveTo(ex - 230, sy); slab.lineTo(ex + 210, sy + 40)
    slab.lineTo(ex + 250, sy + 690); slab.lineTo(ex - 260, sy + 660); slab.close()
    c.drawPath(slab, skia.Paint(AntiAlias=True, Color=col((12, 11, 14), 1.0)))
    edge = skia.Paint(AntiAlias=True, Color=col((70, 60, 54), 0.5), Style=skia.Paint.kStroke_Style, StrokeWidth=4)
    c.drawPath(slab, edge)
    dust = seg(u, hit, hit + 0.3) * (1 - seg(u, hit + 0.8, hit + 3.0))
    if dust > 0:
        S.soft_rect(c, 0, 600, W, 1500, (90, 80, 70), 0.35 * dust, blur=60)
        S.motes(c, t, 60, (170, 150, 130), 0.4 * dust, y0=500, y1=1500, speed=30, seed=5)
    E.actor(c, "stand", (W * 0.30, 1330), 0.56, t, facing=1, rim=AMBER, rim_a=0.5, fear=0.3 + 0.6 * seg(u, hit, hit + 0.4))


def _rig(c, x, ground, t, h=430):
    """Drill derrick with a blinking warning light."""
    ink = skia.Paint(AntiAlias=True, Color=col((12, 12, 20), 1.0), Style=skia.Paint.kStroke_Style, StrokeWidth=8,
                     StrokeCap=skia.Paint.kRound_Cap)
    top = ground - h
    c.drawLine(x - 80, ground, x - 10, top, ink); c.drawLine(x + 80, ground, x + 10, top, ink)
    for f in (0.2, 0.4, 0.6, 0.8):
        y = ground - h * f; w = lerp(80, 10, f)
        c.drawLine(x - w, y, x + w, y, ink)
        if f < 0.8: c.drawLine(x - w, y, x + lerp(80, 10, f + 0.2), ground - h * (f + 0.2), ink)
    blink = 0.5 + 0.5 * math.sin(t * 5)
    S.glow(c, x, top - 6, 40, (255, 70, 60), 0.6 * blink)
    S.glow(c, x, ground - 30, 200, (255, 230, 180), 0.25)                 # work lights


@E.scene("drill_surface")
def drill_surface(c, t, u, p):
    """Up top the world thinks they are dead: night camp of families with candles, a rig boring down
    through the rock toward a refuge nobody knows is still lit."""
    S.sky(c, NIGHT)
    r = np.random.RandomState(8)
    for _ in range(50):
        S.blob(c, r.uniform(0, W), r.uniform(60, 700), 2, 2, (220, 220, 255), 0.5 * r.uniform(0.3, 1), add=True)
    g = 1000
    _strata(c, g)
    _rig(c, CX, g, t)
    for x in (W * 0.12, W * 0.22, W * 0.80, W * 0.90):                    # families waiting, candles
        S._mini(c, x, g - 26, 0.95, (18, 18, 26), (255, 196, 120))
        S.glow(c, x + 18, g - 10, 26, (255, 200, 120), 0.5 + 0.2 * math.sin(t * 6 + x))
    bit = lerp(g + 10, 1340, eout(seg(u, 0.2, 4.2)))                       # the bore line goes down
    line = skia.Paint(AntiAlias=True, Color=col((230, 220, 200), 0.75), Style=skia.Paint.kStroke_Style, StrokeWidth=5)
    c.drawLine(CX, g, CX, bit, line)
    S.glow(c, CX, bit, 34, (255, 240, 210), 0.7)
    S.blob(c, W * 0.30, 1400, 150, 52, (6, 5, 8), 1.0)                    # the refuge, deep and off to one side
    S.glow(c, W * 0.30, 1400, 140, (255, 200, 130), 0.18)


@E.scene("drill_note")
def drill_note(c, t, u, p):
    """Day 17: the drill bit comes back up the bore hole with a note taped to it."""
    S.sky(c, NIGHT)
    _strata(c, 360, seed=6)
    S.soft_rect(c, CX - 34, 360, CX + 34, H, (5, 4, 7), 1.0)               # the bore hole
    S.glow(c, CX, 300, 280, (255, 232, 190), 0.35)                       # surface lights above
    y = lerp(1250, 640, eout(seg(u, 0.0, 3.2)))
    bit = skia.Path(); bit.moveTo(CX - 26, y - 70); bit.lineTo(CX + 26, y - 70); bit.lineTo(CX + 22, y); bit.lineTo(CX, y + 26)
    bit.lineTo(CX - 22, y); bit.close()
    c.drawPath(bit, skia.Paint(AntiAlias=True, Color=col((150, 150, 160), 1.0)))
    c.drawRect(skia.Rect.MakeLTRB(CX - 10, 300, CX + 10, y - 70), skia.Paint(AntiAlias=True, Color=col((110, 110, 120), 1.0)))
    sway = 6 * math.sin(t * 3.0)
    c.save(); c.translate(CX + 40, y + 40); c.rotate(-8 + sway)            # the note, tied on with tape
    S.glow(c, 60, 40, 150, GOLD, 0.45)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, 140, 92), skia.Paint(AntiAlias=True, Color=col((236, 230, 214), 1.0)))
    red = skia.Paint(AntiAlias=True, Color=col((200, 40, 40), 0.9), Style=skia.Paint.kStroke_Style, StrokeWidth=5,
                     StrokeCap=skia.Paint.kRound_Cap)
    for i, w in enumerate((104, 86, 112)):                                  # red handwriting, unreadable at this size
        yy = 24 + i * 22
        pth = skia.Path(); pth.moveTo(16, yy)
        for xx in range(16, 16 + w, 12):
            pth.lineTo(xx, yy + 4 * math.sin(xx * 0.5 + i))
        c.drawPath(pth, red)
    c.drawRect(skia.Rect.MakeLTRB(-14, 30, 10, 48), skia.Paint(AntiAlias=True, Color=col((190, 180, 150), 0.9)))
    c.restore()


@E.scene("capsule")
def capsule(c, t, u, p):
    """The steel rescue capsule rides the shaft up, again and again — one man each trip."""
    S.sky(c, NIGHT)
    g = 520
    _strata(c, g, seed=9)
    S.soft_rect(c, CX - 74, g, CX + 74, 1360, (5, 4, 7), 1.0)               # rescue shaft
    S.glow(c, CX, g - 40, 320, (255, 236, 200), 0.4)                       # floodlights at the top
    S.blob(c, CX, 1380, 230, 70, (6, 5, 8), 1.0)
    S.glow(c, CX, 1380, 220, (255, 200, 130), 0.25)
    per = p.get("trip", 2.6)
    k = (u % per) / per
    cy = lerp(1300, g - 30, smooth(seg(k, 0.05, 0.9)))
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CX - 46, cy - 110, CX + 46, cy + 90), 40, 40)
    c.drawRRect(body, skia.Paint(AntiAlias=True, Color=col((228, 228, 232), 1.0)))
    for yy, clr in ((cy - 60, (200, 40, 50)), (cy + 30, (40, 70, 160))):
        c.drawRect(skia.Rect.MakeLTRB(CX - 46, yy, CX + 46, yy + 16), skia.Paint(AntiAlias=True, Color=col(clr, 1.0)))
    S._mini(c, CX, cy - 4, 1.0, (24, 22, 26), (255, 196, 120))
    done = min(int(u / per) + (1 if k > 0.9 else 0), 9)                    # men already up, lined at the top
    for i in range(done):
        S._mini(c, CX + 120 + i * 38, g - 26, 0.95, (24, 22, 26), (255, 214, 150))


SPEC = {
    "pre": "FS-T008", "title": "The 33 Chilean miners, 2010", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "P",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "P", "Z"],
    "caps": [
        "٣٣ عامل اتدفنوا حيّين تحت الأرض ٦٩ يوم... وطلعوا كلهم عايشين",
        "٢٠١٠ — في منجم دهب ونحاس في صحرا تشيلي، بيشتغلوا في عمق كبير",
        "صخرة ضخمة زي برج انهارت وقفلت الطريق الوحيد للخروج",
        "اتحبسوا على عمق ٧٠٠ متر تحت الأرض، في ضلمة وحر وغبار",
        "أكلهم كان يكفّي يومين بس — معلقتين تونة لكل واحد كل يومين",
        "فوق، العالم افتكرهم ماتوا، وبدأوا يحفروا يدوّروا عليهم",
        "بعد ١٧ يوم، طلعت بريمة ومربوط فيها ورقة: «احنا الـ٣٣ كويسين»",
        "نزّلوا كبسولة حديد طلّعت العمال واحد ورا التاني",
        "٣٣ عامل، ٦٩ يوم تحت الأرض، نجوا كلهم من غير استثنا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.4, "H": 4.0, "P": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "mine_cut", "audio": "hook", "cam": (CX, 1150), "z0": 1.0, "zk": 0.08},
        "B": {"scene": "mine_surface", "audio": "calm", "cam": (CX, 1100)},
        "C": {"scene": "collapse", "audio": "strike", "cam": (CX, 1080), "hit": 0.9, "shake": 22, "shake_at": 0.95},
        "D": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.6}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.45,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1320, "s": 0.58}},
        "F": {"scene": "drill_surface", "audio": "build", "cam": (CX, 1050)},
        "G": {"scene": "drill_note", "audio": "rise", "cam": (CX, 900)},
        "H": {"scene": "capsule", "audio": "rise", "cam": (CX, 950), "trip": 2.6},
        "P": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 33, "survived": 33,
              "name": "الـ٣٣", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل اتحبست إيده تحت صخرة، فقطعها بنفسه عشان يعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
