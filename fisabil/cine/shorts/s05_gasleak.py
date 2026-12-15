# -*- coding: utf-8 -*-
"""Physics of Danger daily short J05 (9:16 short of film J05): gas smell in the house.
Inside a light switch two metal contacts close and the current jumps the last gap as a small spark; that spark is
enough to ignite gas mixed with air. Natural gas has no smell: a smelly additive is put in on purpose as a warning.
Touch no switch, bell, lighter or phone indoors; close the gas valve if it is near, open windows and doors, get everyone
out, then call the gas emergency (129) from outside (gas-utility safety guidance).
    python fisabil/cine/shorts/s05_gasleak.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j05 as J
from neon_j05 import switch_close, valve, bell_icon, lighter_icon, phone_icon, GAS
from neon_j01 import phone
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S05_gas_leak.md")
PRE = "FS-P005"; SECTION = {3, 6, 10}
SWX, SWY = 470, FL - 330                                   # light switch on the wall by the door
WX0, WX1, WY0, WY1 = 700, 1000, 920, 1220                  # window


def haze(c, t, k, a=1.0):
    c.save(); c.translate(-300, FL - J.FL); J.haze(c, t, k, a); c.restore()


def room(c, t, gas=0.0, door=0.0, win=0.0, lit=0.0):
    dark(c)
    if lit > 0: c.drawPaint(skia.Paint(Color=skia.Color(60, 56, 40, int(90 * lit))))
    floor(c)
    stroke(c, line((-400, 640), (1500, 640)), DIM, 3, 0.4, glow=0, core=False)
    dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(80, 900, 330, FL)); stroke(c, dr, WHITE, 6)
    c.save(); c.translate(80, 0); c.scale(1 - 0.85 * door, 1)
    d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(0, 900, 250, FL)); fill(c, d, (24, 25, 32)); stroke(c, d, WHITE, 6); c.restore()
    if door > 0: c.drawRect(skia.Rect.MakeLTRB(80 + 250 * (1 - 0.85 * door), 900, 330, FL), skia.Paint(Color=col(GREEN, 0.12 * door)))
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(WX0, WY0, WX1, WY1)); fill(c, w, (14, 20, 34)); stroke(c, w, WHITE, 6)
    hw = (WX1 - WX0) / 2 * (1 - 0.9 * win)
    for sg in (-1, 1):
        xx = (WX0 + WX1) / 2 + sg * ((WX1 - WX0) / 2 - hw / 2) if win > 0 else (WX0 + WX1) / 2 + sg * hw / 2
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(xx - hw / 2, WY0, xx + hw / 2, WY1)); stroke(c, p, CYAN, 4, 0.8, glow=0.5)
    sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(SWX - 26, SWY - 40, SWX + 26, SWY + 40), 8, 8); stroke(c, sw, WHITE, 5)
    haze(c, t, gas)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you come home and the smell of gas fills the place
        k = smooth(seg(u, 0.0, 0.7 * d))
        cam(c, 1.1, 540, 1180, t=t); room(c, t, gas=0.4 + 0.6 * k, door=1.0 - k)
        man(c, lerp(200, 560, k), t, facing=1, walk=0.7 * (k < 0.98), gaze=0.3, fear=0.4 * k)
    elif i == 1:                                 # it's dark, and your hand goes to the light switch
        k = smooth(seg(u, 0.2 * d, 0.85 * d))
        cam(c, lerp(1.1, 1.35, k), lerp(540, SWX + 80, k), lerp(1180, 1150, k), t=t); room(c, t, gas=1.0)
        man(c, 600, t, facing=-1, gaze=-0.2, hands=(None, (lerp(560, SWX + 30, k), lerp(FL - 260, SWY, k))))
    elif i == 2:                                 # and that move can blow the house up
        k = seg(u, 0.55 * d, 0.9 * d)
        cam(c, 1.35, SWX + 80, 1150, t=t, shake=0.8 * k); room(c, t, gas=1.0)
        man(c, 600, t, facing=-1, fear=1.0, hands=(None, (SWX + 30, SWY)))
        glow_blob(c, SWX, SWY, 900 * eout(k) + 1, ORANGE, 0.8 * k)
        glow_blob(c, SWX, SWY, 400 * eout(k) + 1, YEL, 0.6 * k)
    elif i == 3:                                 # inside the switch two metal pieces; electricity jumps across before they touch
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        switch_close(c, CX, 1150, t, press=0.85 * k, spark=seg(u, 0.55 * d, 0.65 * d) * (1 - seg(u, 0.85 * d, d)))
    elif i == 4:                                 # a small spark, but enough to ignite the gas mixed with air
        k = seg(u, 0.35 * d, 0.95 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        haze(c, t, 1.0)
        switch_close(c, CX, 1150, t, press=0.85, spark=1.0 - k)
        for j in range(18):
            an = j * 2 * math.pi / 18; r = 900 * eout(k)
            stroke(c, line((CX + 0.2 * r * math.cos(an), 1150 + 0.2 * r * math.sin(an)), (CX + r * math.cos(an), 1150 + r * math.sin(an))), (ORANGE, YEL, RED)[j % 3], 8, k * (1 - seg(k, 0.7, 1.0)) + 0.01, glow=1.2)
        glow_blob(c, CX, 1150, 1000 * eout(k) + 1, ORANGE, 0.5 * k)
    elif i == 5:                                 # natural gas has no smell; the smell is added on purpose as a warning
        k = smooth(seg(u, 0.3 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        y0, y1 = 1100, 1260
        pp = skia.Path(); pp.addRect(skia.Rect.MakeLTRB(-50, y0, 1150, y1)); stroke(c, pp, YEL, 8, 1.0, glow=0.6)
        for j in range(16):
            x = ((j * 97 + t * 160) % 1200) - 50; y = y0 + 30 + (j * 37) % 100
            c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(GAS if k > 0.5 else WHITE, 0.8)))
        dx, dy = 540, 860
        dp = skia.Path(); dp.addRoundRect(skia.Rect.MakeLTRB(dx - 40, dy - 160, dx + 40, dy), 14, 14); stroke(c, dp, WHITE, 6)
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            c.drawCircle(dx, dy + 20 + (y0 - dy - 20) * ph, 9, skia.Paint(AntiAlias=True, Color=col(GAS, seg(u, 0.1 * d, 0.6 * d) * (1 - ph))))
        for j in range(6):
            ph = (t * 0.5 + j / 6) % 1.0; x = 120 + 160 * j; y = y0 - 40 - 300 * ph
            p = skia.Path(); p.moveTo(x, y)
            for m in range(1, 6): p.lineTo(x + m * 18, y - 10 * math.sin(m * 1.8 + t * 3))
            stroke(c, p, GAS, 5, k * math.sin(ph * math.pi), glow=0.8)
        tri = skia.Path(); tri.moveTo(540, 1380); tri.lineTo(640, 1560); tri.lineTo(440, 1560); tri.close()
        stroke(c, tri, YEL, 8, seg(u, 0.7 * d, 0.85 * d), glow=1.0)
        text(c, "!", 540, 1520, 90, YEL, seg(u, 0.7 * d, 0.85 * d))
    elif i == 6:                                 # one: don't touch any switch, nor bell, nor lighter, nor phone inside
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        items = [(300, 950, "sw"), (780, 950, "bell"), (300, 1420, "lighter"), (780, 1420, "phone")]
        for j, (x, y, kind) in enumerate(items):
            a = seg(u, 0.15 * j * d, 0.06 * d + 0.15 * j * d) if j else 1.0
            if kind == "sw":
                sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(x - 60, y - 90, x + 60, y + 90), 14, 14); stroke(c, sw, WHITE, 6, a)
                stroke(c, line((x, y - 40), (x, y + 40)), WHITE, 12, a)
            elif kind == "bell": bell_icon(c, x, y, a)
            elif kind == "lighter": lighter_icon(c, x, y, t, a)
            else: phone_icon(c, x, y, a)
            xmark(c, x + 90, y - 90, 40, seg(u, 0.12 * d + 0.15 * j * d, 0.22 * d + 0.15 * j * d))
    elif i == 7:                                 # two: close the gas valve if it is near, open windows and doors
        if u < 0.4 * d:
            cam(c, 1.0, CX, 1150, t=t); dark(c)
            valve(c, CX, 1150, smooth(seg(u, 0.1 * d, 0.35 * d)), t)
        else:
            k = smooth(seg(u, 0.4 * d, 0.75 * d))
            cam(c, 1.1, 540, 1180, t=t); room(c, t, gas=1.0 - 0.7 * seg(u, 0.6 * d, d), door=k, win=k)
            for j in range(4):
                ph = (t * 0.8 + j / 4) % 1.0
                arrow(c, 620 + 80 * ph, 900 + 60 * j, 760 + 200 * ph, 900 + 60 * j, CYAN, 5, k * math.sin(ph * math.pi), head=14)
    elif i == 8:                                 # three: get everyone in the house out
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.1, 540, 1180, t=t); room(c, t, gas=0.5, door=1.0, win=1.0)
        man(c, lerp(760, 210, k), t, facing=-1, walk=0.8 * (k < 0.98))
        kid(c, (lerp(600, 90, k), FL - 44 * KS), KS, t, f=-1)
    elif i == 9:                                 # only then, call gas emergency from outside, 129
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c)
        hs = skia.Path(); hs.moveTo(80, FL); hs.lineTo(80, 1000); hs.lineTo(330, 800); hs.lineTo(580, 1000); hs.lineTo(580, FL); stroke(c, hs, WHITE, 7)
        haze(c, t, 0.25)
        man(c, 820, t, facing=-1, hands=(None, (780, FL - 470)))
        phone(c, 800, 820, 0.5 * k + 0.01, t, ringing=k)
        text(c, "١٢٩", 800, 650, 90, YEL, seg(u, 0.4 * d, 0.55 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ريحة الغاز مالية البيت", 0.0, color=GAS, px=96)
    elif i == 1: C("وإيدك راحت على مفتاح النور", 0.0, px=86)
    elif i == 2: C("الحركة دي ممكن تفجر البيت", 0.0, color=RED, px=86)
    elif i == 3: C("الكهربا بتنط بين حتتين المعدن", 0.0, color=CYAN, px=82)
    elif i == 4: C("شرارة صغيرة… تولع الغاز", 0.0, color=ORANGE, px=92)
    elif i == 5: C("الغاز ملوش ريحة… الريحة إنذار", 0.0, color=GAS, px=84)
    elif i == 6: step(c, u, 1); C("ما تلمسش أي مفتاح", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("اقفل المحبس… وافتح الشبابيك", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("طلع كل اللي في البيت برّه", 0.3, color=GREEN, px=88)
    elif i == 9: C("اتصل بطوارئ الغاز من برّه", 0.0, color=CYAN, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.55), "boom", 0.07), (when(3, 0.55), "crackle", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s05", cfg=cfg)
