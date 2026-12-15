# -*- coding: utf-8 -*-
"""Physics of Danger daily short J54: standing up fast and the room spins (orthostatic hypotension). Standing lets gravity
pull blood down into the legs; the heart needs a few seconds to raise the pressure, and in those seconds the brain gets
less blood than it needs -> dizziness, blackout, a fall. Rules: sit on the bed first and wait, rise slowly holding
something firm, if it spins sit or lie on the floor at once, drink enough water, see a doctor if it keeps happening.
    python fisabil/cine/shorts/s54_dizzy.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s47_sleeve import lying
from s29_heatstroke import brain

SCRIPT = os.path.join(HERE, "films", "shorts", "S54_stand_dizzy.md")
PRE = "FS-P054"; SECTION = {3, 6, 10}
BEDY = FL - 170                                             # mattress top
BX0, BX1 = 60, 520
BLOOD = (230, 60, 70)
_R = np.random.default_rng(54).random((60, 4))


def bedroom(c, t, a=1.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 100), (W + 200, 560 + k * 100)), DIM, 2, 0.08 * a, glow=0, core=False)
    m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(BX0, BEDY, BX1, BEDY + 70), 16, 16); fill(c, m, (40, 44, 70), a); stroke(c, m, CYAN, 5, a, glow=0.6)
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(BX0 - 10, BEDY + 70, BX1 + 10, BEDY + 110)); fill(c, fr, (26, 27, 36), a); stroke(c, fr, WHITE, 5, a)
    for x in (BX0, BX1): stroke(c, line((x, BEDY + 110), (x, FL)), WHITE, 8, a, glow=0.2)
    stroke(c, line((BX0 - 10, BEDY + 70), (BX0 - 10, BEDY - 160)), WHITE, 10, a, glow=0.3)
    pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(BX0 + 10, BEDY - 40, BX0 + 140, BEDY + 6), 20, 20); fill(c, pl, (220, 220, 235), 0.8 * a)
    wd = skia.Path(); wd.addRect(skia.Rect.MakeLTRB(860, FL - 700, 1080, FL)); fill(c, wd, (24, 24, 32), a); stroke(c, wd, WHITE, 6, a, glow=0.2)
    c.drawCircle(880, FL - 360, 10, skia.Paint(AntiAlias=True, Color=col(DIM, a)))


def tunnel(c, k, t):
    """Vision closing in: a dark ring that tightens toward the centre of the screen (screen space)."""
    if k <= 0.01: return
    r = lerp(1400, 260, k)
    for j in range(10):
        rr = r + j * 70
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=140, Color=col((0, 0, 0), min(1.0, 0.25 + 0.08 * j) * k))
        c.drawCircle(CX, 1000, rr, p)


def sit_bed(c, x, t, a=1.0, hands=(None, None), **kw):
    hp = (x, BEDY - 6)
    figure(c, hp, PS, t, a, facing=1, feet=((x + 110, FL), (x + 140, FL)), knee=(1, 1), hands=hands, **kw)
    return hp


def heart(c, x, y, s, a=1.0, beat=0.0):
    sc = s * (1 + 0.12 * beat)
    p = skia.Path(); p.moveTo(x, y + 60 * sc)
    p.cubicTo(x - 120 * sc, y - 20 * sc, x - 70 * sc, y - 110 * sc, x, y - 50 * sc)
    p.cubicTo(x + 70 * sc, y - 110 * sc, x + 120 * sc, y - 20 * sc, x, y + 60 * sc); p.close()
    fill(c, p, BLOOD, 0.45 * a); stroke(c, p, RED, 7, a, glow=1.0 + beat)


def body_flow(c, t, down=1.0, brain_a=1.0):
    """Big standing silhouette; red drops slide down toward the legs (down) or rise to the head (1 - down)."""
    hp = (CX, 1500)
    figure(c, hp, 3.2, t, 0.35, facing=0, eyes=0.0)
    for j in range(22):
        q = _R[j]; ph = (t * (0.35 + 0.3 * q[0]) + q[1]) % 1.0
        y = lerp(760, 1820, ph) if down > 0.5 else lerp(1820, 760, ph)
        x = CX + (q[2] - 0.5) * (120 if y < 1500 else 200)
        c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(BLOOD, 0.9 * math.sin(ph * math.pi))))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    tun = 0.0
    c.save()
    if i == 0:                                   # you were lying down, and got up all at once
        k = smooth(seg(u, 0.45 * d, 0.7 * d))
        cam(c, 1.15, 420, 1250, t=t); bedroom(c, t)
        if k < 0.5:
            c.save(); c.translate(0, BEDY - (FL - 40) + 20); lying(c, 340, t, cover=0.0); c.restore()
        else:
            x = 640; man(c, x, t, facing=1, lean=lerp(25, 0, (k - 0.5) * 2), gaze=0.2)
    elif i == 1:                                 # the room spun and everything went black
        k = smooth(seg(u, 0.0, 0.9 * d))
        cam(c, lerp(1.15, 1.5, k), 600, 1180, t=t)
        c.translate(CX, 1000); c.rotate(6 * k * math.sin(t * 2.2)); c.translate(-CX, -1000)
        bedroom(c, t)
        man(c, 640, t, facing=1, lean=6 * math.sin(t * 2.5) * k, eyes=1 - 0.6 * k, tremble=0.2 * k,
            hands=(None, point(hip(640), PS, 1, 0, 30, -230)))
        tun = 0.85 * k
    elif i == 2:                                 # and you fell to the floor
        k = seg(u, 0.05 * d, 0.45 * d)
        cam(c, 1.15, 560, 1250, t=t, shake=0.8 * seg(u, 0.45 * d, 0.5 * d) * (1 - seg(u, 0.5 * d, 0.7 * d))); bedroom(c, t)
        if k < 1.0:
            fall = ein(k)
            figure(c, (640, lerp(FL - LEG * PS, FL - 50, fall)), PS, t, 1.0, facing=1, lean=lerp(0, 88, fall), eyes=0.0,
                   feet=((640, FL), (660, FL)), knee=(1, 1))
        else:
            lying(c, 820, t, cover=0.0)
        tun = 0.9 * (1 - seg(u, 0.6 * d, d))
    elif i == 3:                                 # standing, gravity pulls the blood down toward your legs
        cam(c, 1.0, CX, 1180, t=t); dark(c)
        body_flow(c, t, down=1.0)
        for j in range(3): arrow(c, 820 + 50 * j, 900, 820 + 50 * j, 1180, YEL, 9, seg(u, 0.1 * d, 0.3 * d), head=26)
        glow_blob(c, CX, 1700, 260, BLOOD, 0.4 * seg(u, 0.3 * d, 0.8 * d))
    elif i == 4:                                 # and the heart needs seconds to raise the pressure
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        bt = max(0.0, math.sin(t * 7.5)) ** 4
        heart(c, 360, 1100, 2.2, beat=bt)
        bar = 0.75 - 0.35 * math.exp(-((k - 0.15) / 0.12) ** 2) if k < 0.15 else lerp(0.4, 0.75, smooth((k - 0.15) / 0.75))
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(760, 760, 860, 1460), 24, 24); stroke(c, b, WHITE, 6)
        c.drawRect(skia.Rect.MakeLTRB(772, 1448 - 676 * bar, 848, 1448), skia.Paint(Color=col(RED, 0.75)))
        ring(c, 810, 1640, 90, k, None, YEL)
    elif i == 5:                                 # in those seconds the brain gets less blood than it needs
        k = seg(u, 0.1 * d, 0.8 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        brain(c, CX, 1060, 2.0, a=1.0 - 0.6 * k, t=t)
        for j in range(6):
            ph = (t * 0.5 + j / 6) % 1.0
            c.drawCircle(CX + (j - 2.5) * 50, lerp(1700, 1300, ph), 13, skia.Paint(AntiAlias=True, Color=col(BLOOD, (1 - k) * math.sin(ph * math.pi))))
        glow_blob(c, CX, 1060, 380, (20, 20, 40), 0.6 * k)
    elif i == 6:                                 # one: sit on the edge of the bed first and wait a little
        k = seg(u, 0.15 * d, 0.95 * d)
        cam(c, 1.2, 440, 1220, t=t); bedroom(c, t)
        sit_bed(c, 380, t, hands=((420, BEDY - 4), (440, BEDY - 4)), gaze=0.3)
        ring(c, 200, 900, 90, k, None, GREEN)
    elif i == 7:                                 # two: get up slowly, holding something firm
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.2, 440, 1220, t=t); bedroom(c, t)
        x = lerp(380, 400, k); hy = lerp(BEDY - 6, FL - LEG * PS, k)
        figure(c, (x, hy), PS, t, 1.0, facing=1, lean=lerp(20, 0, k), feet=((x + lerp(110, 10, k), FL), (x + lerp(140, 40, k), FL)),
               knee=(1, 1), hands=((BX1 + 10, BEDY + 70), None), gaze=0.2)
        check(c, 200, 900, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: if the room spins, sit or lie on the floor straight away
        k = smooth(seg(u, 0.1 * d, 0.55 * d))
        cam(c, 1.15, 560, 1250, t=t); bedroom(c, t)
        x = 660
        figure(c, (x, lerp(FL - LEG * PS, FL - 30, k)), PS, t, 1.0, facing=1, feet=((x + lerp(0, 95, k), FL), (x + lerp(30, 115, k), FL)),
               knee=(1, 1), hands=((x - 40, FL - 4) if k > 0.6 else None, None), eyes=1.0 - 0.4 * (1 - k))
        check(c, 660, 880, 45, seg(u, 0.75 * d, 0.92 * d))
        tun = 0.5 * (1 - k)
    elif i == 9:                                 # drink enough water; if it keeps happening, see a doctor
        k = seg(u, 0.1 * d, 0.7 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        gl = skia.Path(); gl.moveTo(340, 900); gl.lineTo(380, 1400); gl.lineTo(600, 1400); gl.lineTo(640, 900)
        wl = skia.Path(); wl.moveTo(lerp(380, 340, 0.85 * k), lerp(1400, 900, 0.85 * k)); wl.lineTo(380, 1400); wl.lineTo(600, 1400); wl.lineTo(lerp(600, 640, 0.85 * k), lerp(1400, 900, 0.85 * k)); wl.close()
        fill(c, wl, CYAN, 0.35); stroke(c, gl, WHITE, 8, 1.0, glow=0.5)
        heart(c, 830, 1120, 1.2, beat=max(0.0, math.sin(t * 6)) ** 4)
        st = skia.Path(); st.moveTo(760, 1260); st.quadTo(760, 1480, 830, 1500); st.quadTo(900, 1480, 900, 1260)
        stroke(c, st, GREEN, 6, seg(u, 0.5 * d, 0.7 * d), glow=0.8)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()
    tunnel(c, tun, t)

    if i == 0: C("قمت مرة واحدة", -1.0, px=110)
    elif i == 1: C("الدنيا لفت… وعينك اسودت", 0.0, color=RED, px=92)
    elif i == 2: C("ووقعت على الأرض", 0.0, color=RED, px=104)
    elif i == 3: C("الجاذبية بتشد الدم لتحت", 0.0, color=YEL, px=92)
    elif i == 4: C("القلب محتاج ثواني يزوّد الضغط", 0.0, color=YEL, px=82)
    elif i == 5: C("والمخ بياخد دم أقل", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("اقعد الأول… واستنى", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("قوم بالراحة… وامسك حاجة ثابتة", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("لفت؟ اقعد على الأرض فورا", 0.3, color=GREEN, px=90)
    elif i == 9: C("اشرب مية… ولو بتتكرر، الدكتور", 0.0, color=CYAN, px=82)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.45), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s54", cfg=cfg)
