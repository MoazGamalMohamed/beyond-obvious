# -*- coding: utf-8 -*-
"""Physics of Danger daily short J86: fixing a wall socket with the power on. Household mains can stop the heart; the
current enters at the finger and leaves through the feet to earth, crossing the chest; wet skin lowers the body's
resistance so the current rises (IEC 60479 body-current data).
Rules: switch that circuit off at the panel or turn off the main; check with a tester screwdriver; dry hands and dry
rubber-soled shoes; call an electrician if unsure.
    python fisabil/cine/shorts/s86_livewire.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s19_bath import current, panel
from s63_cpr import heart_

SCRIPT = os.path.join(HERE, "films", "shorts", "S86_live_wire.md")
PRE = "FS-P086"; SECTION = {3, 6, 10}
ELEC = (120, 220, 255)
BROWN = (200, 120, 60); BLUE = (80, 140, 255); GY = (150, 220, 90)
SOX, SOY = 780, FL - 420                                    # the socket on the wall (full-body shots)
_R = np.random.default_rng(86).random((40, 4))


def wall(c, a=1.0):
    dark(c); floor(c)
    stroke(c, line((60, FL - 1000), (60, FL)), DIM, 3, 0.4 * a, glow=0)


def socket_open(c, x, y, s, t, live=1.0, cover=0.0, a=1.0):
    """Wall box with the faceplate removed: live (brown, glowing while live), neutral (blue), earth (green-yellow).
    cover 1 = faceplate still on (cracked)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(-110, -110, 110, 110), 14, 14); fill(c, bx, (18, 18, 22), a); stroke(c, bx, DIM, 5, a, glow=0)
    wires = [(-60, BROWN), (0, GY), (60, BLUE)]
    for wx, colr in wires:
        p = skia.Path(); p.moveTo(wx, 110); p.cubicTo(wx, 40, wx * 0.5, 10, wx * 0.6, -40)
        stroke(c, p, colr, 16, a, glow=0.2)
        fill(c, circle(wx * 0.6, -48, 12), (230, 170, 90), a)
    if live > 0.01:
        pl = live * (0.6 + 0.4 * math.sin(t * 30))
        glow_blob(c, -36, -48, 50, ELEC, 0.6 * pl * a)
    if cover > 0.01:
        cv = skia.Path(); cv.addRoundRect(skia.Rect.MakeLTRB(-130, -130, 130, 130), 18, 18); fill(c, cv, (30, 30, 38), cover * a); stroke(c, cv, WHITE, 6, cover * a)
        for sg in (-1, 1): fill(c, circle(sg * 34, 0, 12), DIM, cover * a)
        stroke(c, line((-80, -100), (-20, -20)), RED, 4, cover * a, glow=0.5); stroke(c, line((-20, -20), (-40, 40)), RED, 4, cover * a, glow=0.5)
    c.restore()


def finger(c, x0, y0, x1, y1, a=1.0):
    """A big finger coming in from (x0,y0) to the tip at (x1,y1)."""
    stroke(c, line((x0, y0), (x1, y1)), (240, 220, 200), 70, a, glow=0)
    stroke(c, line((x0, y0), (x1, y1)), WHITE, 4, a, glow=0)
    fill(c, circle(x1, y1, 35), (240, 220, 200), a)


def ecg(c, x0, x1, y, t, k, a=1.0):
    """Normal beats turning into chaotic fibrillation as k goes 0..1."""
    p = skia.Path(); p.moveTo(x0, y)
    n = 120
    for m in range(1, n + 1):
        f = m / n; x = lerp(x0, x1, f)
        ph = (f * 4 + t * 0.6) % 1.0
        beat = -160 if 0.48 < ph < 0.52 else (60 if 0.52 <= ph < 0.56 else 0)
        chaos = 60 * math.sin(f * 90 + t * 20) * math.sin(f * 23)
        yy = y + lerp(beat, chaos, smooth(seg(f, 1 - k, 1 - k + 0.2)) if k > 0 else 0)
        p.lineTo(x, yy)
    stroke(c, p, GREEN if k < 0.3 else RED, 5, a, glow=0.8)


def body_path(x=None):
    """Current path for the man at hip x touching the socket: finger -> arm -> chest -> legs -> feet."""
    hx = SOX - 230 if x is None else x
    hp = hip(hx)
    return [(SOX - 40, SOY - 20), point(hp, PS, 1, 0, 50, -150), point(hp, PS, 1, 0, 10, -150), point(hp, PS, 1, 0, 4, -90), hp,
            (hx + 6, FL - 50), (hx + 6, FL)]


def resist(c, x, y, w, n, k, a=1.0, colr=YEL):
    """Resistor zig-zag; more teeth = more resistance."""
    p = skia.Path(); p.moveTo(x - w / 2, y)
    for m in range(n):
        f0 = (m + 0.5) / n
        p.lineTo(x - w / 2 + w * f0, y + (40 if m % 2 else -40))
    p.lineTo(x + w / 2, y)
    stroke(c, p, colr, 6, a, glow=0.5)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the wall socket is broken, and you decided to fix it yourself
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.0, 1.15, k), 620, FL - 440, t=t); wall(c)
        socket_open(c, SOX, SOY, 0.9, t, live=0.0, cover=1.0)
        if (t * 3) % 1.0 < 0.15: glow_blob(c, SOX, SOY, 60, ELEC, 0.8)
        x = lerp(260, 520, k)
        man(c, x, t, facing=1, gaze=0.4, walk=0.6 * (k < 0.98), hands=(None, (x + 110, FL - 330)))
        stroke(c, line((x + 110, FL - 330), (x + 200, FL - 360)), YEL, 10, 1.0, glow=0.4)
    elif i == 1:                                 # you took the cover off, and the power is still on
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        socket_open(c, 540, 1150, 2.4, t, live=1.0)
        cv = skia.Path(); cx, cy = 540 + 500 * k, 1150 + 300 * k
        cv.addRoundRect(skia.Rect.MakeLTRB(cx - 300, cy - 300, cx + 300, cy + 300), 40, 40)
        fill(c, cv, (30, 30, 38), 1 - k * 0.6); stroke(c, cv, WHITE, 8, 1 - k * 0.6)
    elif i == 2:                                 # and your finger touched the wire
        k = smooth(seg(u, 0.05 * d, 0.35 * d)); z = seg(u, 0.35 * d, 0.45 * d)
        cam(c, 1.0, CX, 1150, t=t, shake=1.0 * (u > 0.35 * d)); dark(c)
        socket_open(c, 540, 1150, 2.4, t, live=1.0)
        tip = (540 - 36 * 2.4, 1150 - 48 * 2.4)
        finger(c, 1100, 1500, lerp(900, tip[0] + 20, k), lerp(1400, tip[1] + 20, k))
        if z > 0:
            for j in range(8):
                ang = 6.28 * j / 8 + t * 7
                stroke(c, line(tip, (tip[0] + 120 * math.cos(ang), tip[1] + 120 * math.sin(ang))), ELEC, 5, z, glow=1.4)
            glow_blob(c, 540, 960, 900, RED, 0.15 * z)
    elif i == 3:                                 # house current is enough to stop the heart
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        beat = max(0.0, math.sin(t * 7)) * (1 - k)
        heart_(c, 540, 980, 2.2, beat=beat, colr=RED if k > 0.3 else (255, 90, 110))
        ecg(c, 100, 980, 1400, t, k)
    elif i == 4:                                 # current enters the finger, leaves by the feet to earth, crossing the heart
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.1, 600, FL - 420, t=t); wall(c)
        socket_open(c, SOX, SOY, 0.9, t, live=1.0)
        hx = SOX - 230
        man(c, hx, t, facing=1, gaze=0.5, tremble=0.6, fear=0.6, hands=(None, (SOX - 40, SOY - 20)))
        pts = body_path(); n = max(2, int(2 + k * (len(pts) - 2) + 0.999))
        current(c, pts[:n], t, 1.0)
        hp = hip(hx); hc = point(hp, PS, 1, 0, 14, -140)
        heart_(c, hc[0], hc[1], 0.35, beat=0.5, colr=RED, a=seg(k, 0.35, 0.5))
        if k > 0.9: glow_blob(c, hx + 6, FL + 6, 90, ELEC, 0.5)
        text(c, "الأرض", hx + 6, FL + 90, 44, ELEC, seg(k, 0.85, 1.0))
    elif i == 5:                                 # wet hand: the skin resists less and the current goes up
        k = smooth(seg(u, 0.3 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        resist(c, 540, 1000, lerp(520, 200, k), int(lerp(14, 4, k)), 1.0)
        for j in range(3):
            q = _R[j]; dy = ((t * 0.8 + q[0]) % 1.0)
            fill(c, circle(340 + 200 * j, lerp(760, 980, dy), 12), CYAN, k * (1 - dy))
        n = int(lerp(4, 16, k))
        for j in range(n):
            f = ((j / n) + t * lerp(0.3, 0.9, k)) % 1.0
            glow_blob(c, lerp(140, 940, f), 1300, lerp(12, 22, k), ELEC, 0.9)
        stroke(c, line((140, 1300), (940, 1300)), ELEC, lerp(4, 14, k), 0.6, glow=0.6)
        arrow(c, 700, 1300, 900, 1300, ELEC, lerp(4, 12, k), 1.0, head=24)
    elif i == 6:                                 # one: switch that line off at the panel, or the whole power off
        k = smooth(seg(u, 0.25 * d, 0.55 * d))
        cam(c, 1.0, 540, FL - 480, t=t); wall(c)
        hm = panel(c, 420, FL - 700, 1.0, k, t)
        socket_open(c, SOX, SOY, 0.9, t, live=1 - k)
        man(c, 640, t, facing=-1, gaze=0.5, hands=(None, hm))
        check(c, 420, FL - 1000, 40, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: check with the tester screwdriver there's no power before you touch
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        socket_open(c, 540, 1150, 2.4, t, live=0.0)
        tip = (540 - 36 * 2.4, 1150 - 48 * 2.4)
        hx, hy = lerp(900, tip[0] + 160, k), lerp(1500, tip[1] + 140, k)
        stroke(c, line((tip[0] + 10 * k + (1 - k) * (hx - 160), tip[1] + 10 * k + (1 - k) * (hy - 140)), (hx, hy)), (180, 180, 190), 12, 1.0)
        hd = skia.Path(); hd.addRoundRect(skia.Rect.MakeLTRB(hx - 30, hy - 30, hx + 200, hy + 30), 20, 20)
        c.save(); c.translate(hx, hy); c.rotate(41); c.translate(-hx, -hy)
        fill(c, hd, (60, 50, 90), 1.0); stroke(c, hd, WHITE, 5, 1.0)
        lamp = skia.Path(); lamp.addRoundRect(skia.Rect.MakeLTRB(hx + 20, hy - 14, hx + 90, hy + 14), 10, 10); stroke(c, lamp, DIM, 4, 1.0, glow=0)
        c.restore()
        check(c, 860, 820, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: dry hands, and shoes with dry rubber soles
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.05, 540, FL - 420, t=t); wall(c)
        x = 520
        man(c, x, t, facing=1, gaze=0.3)
        for sx in (-14, 22):
            sh = skia.Path(); sh.addRoundRect(skia.Rect.MakeLTRB(x + sx - 50, FL - 34, x + sx + 60, FL + 6), 12, 12)
            fill(c, sh, (40, 40, 46), 1.0); stroke(c, sh, GREEN, 5, k, glow=0.5)
            stroke(c, line((x + sx - 48, FL + 2), (x + sx + 58, FL + 2)), GREEN, 10, k, glow=0.6)
        current(c, [(x - 300, FL - 600), (x - 120, FL - 600)], t, 0.0)
        check(c, 760, FL - 640, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and if you're not sure, get an electrician
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, 560, FL - 440, t=t); wall(c)
        socket_open(c, SOX, SOY, 0.9, t, live=0.0, cover=1.0)
        man(c, 300, t, facing=1, gaze=0.2)
        ex = lerp(1200, 640, k)
        man(c, ex, t, facing=-1, gaze=0.4, walk=0.7 * (k < 0.98), hands=(None, (ex - 60, FL - 200)))
        tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(ex - 130, FL - 220, ex - 10, FL - 140), 8, 8); fill(c, tb, (200, 60, 50), 0.7); stroke(c, tb, RED, 5, 1.0, glow=0.4)
        check(c, 460, FL - 800, 40, seg(u, 0.7 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("فيشة الحيطة بايظة… وقلت تصلحها", -1.0, px=80)
    elif i == 1: C("فكيت الغطا… والكهربا لسه شغالة", 0.0, color=RED, px=76)
    elif i == 2: C("وصباعك لمس السلك", 0.0, color=RED, px=98)
    elif i == 3: C("كهربا البيت كفاية توقف القلب", 0.0, color=RED, px=80)
    elif i == 4: C("من صباعك… للقلب… لرجلك للأرض", 0.0, color=CYAN, px=76)
    elif i == 5: C("إيدك مبلولة… التيار بيزيد", 0.0, color=CYAN, px=86)
    elif i == 6: step(c, u, 1); C("اقفل الخط ده من اللوحة", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("اتأكد بمفك الاختبار", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("إيد ناشفة… وجزمة نعلها مطاط", 0.3, color=GREEN, px=80)
    elif i == 9: C("مش متأكد؟ هات كهربائي", 0.0, color=CYAN, px=90)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.38), "crackle", 0.09), (when(3, 0.5), "alarm", 0.04), (when(6, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s86", cfg=cfg)
