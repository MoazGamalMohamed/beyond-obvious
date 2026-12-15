# -*- coding: utf-8 -*-
"""Physics of Danger daily short J78: someone is stuck on a bare live wire. The current already runs through them to
earth; grabbing them makes your own body a second path, and mains current contracts the muscles so the grip closes.
Rules: cut the power at the meter or pull the plug first; if you can't, push them off with dry wood while standing on
something dry; then call the ambulance and start chest compressions if they aren't breathing; never touch them by hand.
    python fisabil/cine/shorts/s78_dontgrab.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s19_bath import current
from s68_wetstrip import mains_box
from s63_cpr import scene as cpr_scene
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S78_dont_grab.md")
PRE = "FS-P078"; SECTION = {3, 6, 10}
ELEC = (120, 220, 255)
WOOD = (190, 130, 70)
VX = 430                                                    # the victim, facing the wire on the left
RX = 700                                                    # the rescuer
JB = (130, FL - 620)                                        # junction box on the wall
_R = np.random.default_rng(78).random((40, 4))


def vhand(x=VX): return point(hip(x), PS, -1, 0, 70, -112)
def vshoulder(x=VX): return point(hip(x), PS, -1, 0, -14, -150)


def wall(c, a=1.0):
    dark(c); floor(c)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(40, FL - 900, 70, FL)); fill(c, w, (30, 32, 42), a); stroke(c, w, DIM, 3, a, glow=0)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(JB[0] - 60, JB[1] - 50, JB[0] + 60, JB[1] + 50), 10, 10)
    fill(c, b, (36, 38, 50), a); stroke(c, b, WHITE, 5, a)


def wire(c, t, end, live=1.0, a=1.0):
    """Bare cable hanging from the box; its stripped copper end crackles while live."""
    p = skia.Path(); p.moveTo(JB[0], JB[1] + 50)
    p.cubicTo(JB[0] + 10, JB[1] + 260, end[0] - 60, end[1] + 120, end[0], end[1])
    stroke(c, p, (60, 60, 70), 12, a, glow=0); stroke(c, p, DIM, 4, a, glow=0)
    glow_blob(c, end[0], end[1], 26, (230, 150, 70), 0.8 * a)
    if live > 0.01:
        pl = live * (0.6 + 0.4 * math.sin(t * 37))
        glow_blob(c, end[0], end[1], 70, ELEC, 0.5 * pl * a)
        for j in range(5):
            q = _R[j]; ang = 6.28 * q[0] + t * 9; r = 30 + 30 * q[1]
            stroke(c, line(end, (end[0] + r * math.cos(ang), end[1] + r * math.sin(ang))), ELEC, 3, pl * a, glow=1.2)


def tinted(c, fn):
    lp = skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 0, 7, 7, skia.Color(*BG)),
                    ColorFilter=skia.ColorFilters.Blend(skia.Color(205, 214, 235), skia.BlendMode.kModulate))
    c.saveLayer(None, lp); fn(); c.restore()


def victim(c, t, live=1.0, x=VX, hold=True, a=1.0, lean=0.0):
    h = vhand(x) if hold else point(hip(x), PS, -1, lean, 26, -10)
    tinted(c, lambda: man(c, x, t, a, facing=-1, lean=lean, gaze=0.4, fear=0.6 * live, tremble=live,
                          hands=(h, point(hip(x), PS, -1, 0, 50, -96)), fist=(hold, hold)))
    return h


def path_victim(x=VX):
    h = vhand(x)
    return [h, point(hip(x), PS, -1, 0, 10, -130), hip(x), (x - 10, FL - 50), (x - 10, FL)]


def path_rescuer(x=RX):
    return [vshoulder(), point(hip(x), PS, -1, 0, 12, -128), hip(x), (x + 6, FL - 50), (x + 6, FL)]


def earth(c, x, t, k, a=1.0):
    """Ground glow where the current leaves the feet."""
    if k <= 0.01: return
    pl = k * (0.6 + 0.4 * math.sin(t * 30))
    glow_blob(c, x, FL + 8, 90, ELEC, 0.45 * pl * a)
    for j in range(3): stroke(c, line((x - 40 + 40 * j, FL + 6), (x - 30 + 40 * j + 14 * math.sin(t * 40 + j), FL + 30)), ELEC, 3, pl * a, glow=1.0)


def rescuer(c, t, x=RX, grab=1.0, trem=0.0, **kw):
    hp = hip(x)
    h1 = mix(point(hp, PS, -1, 0, 24, -10), vshoulder(), grab)
    man(c, x, t, facing=-1, gaze=0.5, tremble=trem, fear=trem, hands=(point(hp, PS, -1, 0, 30, -20), h1), **kw)


def forearm(c, t, k, live, a=1.0):
    """Close-up: forearm with the flexor muscle, hand and fingers closing round the wire (seen end-on).
    k = how far the muscle has contracted (0 relaxed, 1 locked grip)."""
    y0 = 1180
    p = skia.Path(); p.moveTo(1060, y0 - 90); p.lineTo(560, y0 - 70); p.lineTo(560, y0 + 70); p.lineTo(1060, y0 + 100)
    fill(c, p, (30, 32, 42), a); stroke(c, p, WHITE, 6, a)
    mw = lerp(360, 250, k); mh = lerp(56, 84, k)                 # flexor: shorter and fatter as it contracts
    m = skia.Path(); m.addOval(skia.Rect.MakeLTRB(980 - mw, y0 + 10 - mh / 2, 980, y0 + 10 + mh / 2))
    fill(c, m, RED, (0.25 + 0.3 * k) * a); stroke(c, m, RED, 5, a, glow=0.4 + 0.6 * live)
    stroke(c, line((980 - mw, y0 + 10), (560, y0 + 30)), (240, 200, 200), 4, a, glow=0)
    palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(430, y0 - 100, 580, y0 + 100), 40, 40)
    fill(c, palm, (30, 32, 42), a); stroke(c, palm, WHITE, 6, a)
    WX, WY = 340, y0
    glow_blob(c, WX, WY, 80, ELEC, 0.6 * live * a)
    fill(c, circle(WX, WY, 26), (230, 150, 70), a)
    for j in range(4):                                       # open hand: fingers straight; locked: wrapped round the wire
        ky = y0 - 75 + 50 * j; dy = 6 * (j - 1.5)
        pts = [(440, ky), mix((370, ky), (WX + 10, WY - 44 + dy), k), mix((300, ky), (WX - 46, WY + dy), k),
               mix((240, ky), (WX + 4, WY + 46 + dy), k)]
        q = skia.Path(); q.moveTo(*pts[0])
        for pt in pts[1:]: q.lineTo(*pt)
        stroke(c, q, (30, 32, 42), 30, a, glow=0); stroke(c, q, WHITE, 5, a, glow=0)
    if live > 0.01:
        for j in range(6):
            f = ((j / 6) + t * 1.5) % 1.0
            glow_blob(c, lerp(WX, 1060, f), y0 + lerp(20, 0, f), 20, ELEC, 0.8 * live * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # someone holding a bare wire, his body shaking
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.35, 1.15, k), 400, FL - 330, t=t, shake=0.4)
        wall(c); h = victim(c, t); wire(c, t, h)
        current(c, path_victim(), t, 0.8); earth(c, VX - 10, t, 1.0)
    elif i == 1:                                 # you ran and grabbed his arm to pull him
        k = smooth(seg(u, 0.0, 0.7 * d))
        cam(c, 1.1, 520, FL - 330, t=t)
        wall(c); h = victim(c, t); wire(c, t, h)
        x = lerp(1180, RX, k)
        rescuer(c, t, x=x, grab=smooth(seg(u, 0.6 * d, 0.85 * d)), walk=0.9 * (k < 0.98))
        current(c, path_victim(), t, 0.6)
    elif i == 2:                                 # and the current took you too
        k = smooth(seg(u, 0.05 * d, 0.4 * d))
        cam(c, 1.1, 520, FL - 330, t=t, shake=0.8)
        wall(c); h = victim(c, t); wire(c, t, h)
        rescuer(c, t, trem=k)
        current(c, path_victim(), t, 0.8); current(c, path_rescuer(), t, k)
        earth(c, VX - 10, t, 1.0); earth(c, RX + 6, t, k)
        glow_blob(c, 540, 960, 900, RED, 0.12 * k)
    elif i == 3:                                 # the current runs through his body, from the wire to the ground
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.25, 380, FL - 330, t=t)
        wall(c); h = victim(c, t); wire(c, t, h)
        pts = path_victim(); n = max(2, int(2 + k * (len(pts) - 2) + 0.999))
        current(c, pts[:n], t, 1.0)
        earth(c, VX - 10, t, seg(k, 0.8, 1.0))
        text(c, "الأرض", VX + 150, FL + 90, 44, ELEC, seg(k, 0.8, 1.0))
    elif i == 4:                                 # touch him and your body becomes a second path for the current
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.1, 520, FL - 330, t=t)
        wall(c); h = victim(c, t); wire(c, t, h)
        rescuer(c, t, trem=k)
        current(c, path_victim(), t, 0.9); earth(c, VX - 10, t, 1.0)
        pts = path_rescuer(); n = max(2, int(2 + k * (len(pts) - 2) + 0.999))
        current(c, pts[:n], t, k); earth(c, RX + 6, t, seg(k, 0.8, 1.0))
        text(c, "طريق تاني", RX + 40, FL + 90, 44, RED, seg(k, 0.85, 1.0))
    elif i == 5:                                 # the current contracts the muscles: the hand closes on it and can't let go
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.3, 660, 1190, t=t); dark(c)
        forearm(c, t, k, 1.0)
        a2 = seg(u, 0.3 * d, 0.6 * d)
        arrow(c, 990, 1330, 860, 1330, RED, 6, a2, head=18); arrow(c, 600, 1330, 730, 1330, RED, 6, a2, head=18)
    elif i == 6:                                 # one: cut the power first at the meter, or pull the plug
        k = smooth(seg(u, 0.25 * d, 0.5 * d))
        cam(c, 1.05, 560, FL - 380, t=t)
        wall(c); live = 1 - k
        mains_box(c, 780, FL - 520, on=live)
        h = victim(c, t, live=live, hold=live > 0.5); wire(c, t, vhand(), live)
        current(c, path_victim(), t, 0.8 * live); earth(c, VX - 10, t, live)
        man(c, 960, t, facing=-1, gaze=0.3, hands=(None, (790, FL - 470 + 50 * k)))
        check(c, 620, FL - 640, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: if you can't, push him off with dry wood, standing on something dry
        k = smooth(seg(u, 0.25 * d, 0.7 * d))
        cam(c, 1.05, 500, FL - 330, t=t)
        wall(c)
        bd = skia.Path(); bd.addRoundRect(skia.Rect.MakeLTRB(RX - 120, FL - 24, RX + 120, FL), 6, 6); fill(c, bd, WOOD, 0.6); stroke(c, bd, WOOD, 5, 1.0, glow=0.3)
        vx = lerp(VX, VX + 120, k)
        h = victim(c, t, live=1 - k, x=vx, hold=k < 0.5, lean=-8 * k); wire(c, t, vhand(VX), 1.0)
        if k < 0.5: current(c, path_victim(vx), t, 0.8 * (1 - 2 * k))
        tip = (vx + 30, FL - 250); hd = (RX - 40, FL - 270 - 24)
        man(c, RX, t, y=FL - 24, facing=-1, lean=8, gaze=0.6, hands=(mix(hd, tip, 0.25), hd))
        stroke(c, line(tip, (RX + 40, FL - 310)), WOOD, 14, 1.0, glow=0.3)
        check(c, RX + 170, FL - 520, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: call the ambulance, and if he isn't breathing start pressing on his chest
        k = smooth(seg(u, 0.05 * d, 0.35 * d))
        cam(c, 1.0, 600, FL - 300, t=t); dark(c); floor(c)
        cpr_scene(c, t, push=0.5 + 0.5 * math.sin(t * 2 * math.pi * 1.8) if u > 0.45 * d else 0.0)
        phone(c, 900, FL - 640, 0.55 * k + 0.01, t, ringing=k)
    elif i == 9:                                 # and never touch him with your hand while he's still on the current
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.4, 420, FL - 360, t=t)
        wall(c); h = victim(c, t); wire(c, t, h)
        current(c, path_victim(), t, 0.8)
        hx = lerp(760, 520, k)
        stroke(c, line((900, FL - 330), (hx, FL - 330)), WHITE, 22, 1.0, glow=0.3)
        fill(c, circle(hx, FL - 330, 24), WHITE, 1.0)
        xmark(c, 600, FL - 520, 50, seg(u, 0.55 * d, 0.75 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("حد ماسك سلك مكشوف… وجسمه بيترعش", -1.0, color=RED, px=78)
    elif i == 1: C("جريت ومسكته من دراعه", 0.0, px=92)
    elif i == 2: C("والكهربا مسكتك انت كمان", 0.0, color=RED, px=90)
    elif i == 3: C("التيار ماشي من السلك للأرض", 0.0, color=CYAN, px=84)
    elif i == 4: C("جسمك بيبقى طريق تاني للتيار", 0.0, color=RED, px=82)
    elif i == 5: C("العضلات بتتقلص… وإيدك بتقفل", 0.0, color=YEL, px=80)
    elif i == 6: step(c, u, 1); C("اقطع الكهربا الأول من العداد", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("ابعده بخشب ناشف… وانت على حاجة ناشفة", 0.3, color=GREEN, px=66)
    elif i == 8: step(c, u, 3); C("اطلب الإسعاف… واضغط على صدره", 0.3, color=GREEN, px=76)
    elif i == 9: C("عمرك ما تلمسه بإيدك", 0.0, color=RED, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.05), "crackle", 0.08), (when(2, 0.1), "boom", 0.08), (when(6, 0.3), "click", 0.08),
                                     (when(8, 0.1), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s78", cfg=cfg)
