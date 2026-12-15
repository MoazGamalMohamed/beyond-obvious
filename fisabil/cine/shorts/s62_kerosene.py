# -*- coding: utf-8 -*-
"""Physics of Danger daily short J62: kerosene kept in a soft-drink bottle. Kerosene and petrol have very low viscosity
and surface tension, so even a small sip spreads and slips past the throat into the airway (aspiration); in the lungs
it spreads as a thin film (chemical pneumonitis), which is the main danger.
Rules: never put fuel in a drink bottle; keep it in its original can, up high, away from children; if swallowed, don't
make the child vomit, call the ambulance at once, and bring the bottle.
    python fisabil/cine/shorts/s62_kerosene.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS
from s69_afterrescue import lungs
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S62_kerosene_bottle.md")
PRE = "FS-P062"; SECTION = {3, 6, 10}
KER = (255, 215, 90)
KT = 1.5
_R = np.random.default_rng(62).random((40, 4))


def bottle(c, x, y, s=1.0, ang=0.0, level=0.8, a=1.0):
    """Clear soft-drink bottle (bottom at x, y), filled with yellowish kerosene; turns about its bottom."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, 0); p.lineTo(-40, -150); p.quadTo(-40, -190, -14, -210); p.lineTo(-14, -240)
    p.lineTo(14, -240); p.lineTo(14, -210); p.quadTo(40, -190, 40, -150); p.lineTo(40, 0); p.close()
    lq = skia.Path(); lq.addRect(skia.Rect.MakeLTRB(-36, -150 * level - 10, 36, -4)); fill(c, lq, KER, 0.55 * a)
    stroke(c, p, WHITE, 5, a, glow=0.4)
    band = skia.Path(); band.addRect(skia.Rect.MakeLTRB(-40, -110, 40, -60)); fill(c, band, RED, 0.8 * a)
    cap = skia.Path(); cap.addRect(skia.Rect.MakeLTRB(-16, -258, 16, -240)); fill(c, cap, RED, a)
    c.restore()


def toddler(c, t, x, hands=(None, None), a=1.0, **kw):
    return kid(c, (x, FL - 44 * KT), KT, t, a, hands=hands, **kw)


def drop_compare(c, t, k, a=1.0):
    """A water drop stays beaded; a kerosene drop of the same size spreads into a thin film (surface tension)."""
    y = 1300
    stroke(c, line((120, y), (960, y)), WHITE, 5, a)
    w = skia.Path(); w.addOval(skia.Rect.MakeLTRB(230, y - 90, 410, y + 2)); fill(c, w, CYAN, 0.6 * a); stroke(c, w, CYAN, 5, a, glow=0.6)
    hw = lerp(90, 270, k); hh = lerp(90, 14, k)
    kp = skia.Path(); kp.addOval(skia.Rect.MakeLTRB(700 - hw, y - hh, 700 + hw, y + 2)); fill(c, kp, KER, 0.6 * a); stroke(c, kp, KER, 5, a, glow=0.6)
    text(c, "جاز", 700, y + 90, 52, KER, a)


def throat(c, t, k, a=1.0):
    """Side cut-away of head and neck: food pipe at the back, windpipe at the front to the lungs; the kerosene film
    creeps down the windpipe wall."""
    hx, hy = 560, 860
    hd = skia.Path(); hd.addOval(skia.Rect.MakeLTRB(hx - 200, hy - 220, hx + 200, hy + 180)); stroke(c, hd, WHITE, 6, a)
    # mouth opening on the right (facing right)
    stroke(c, line((hx + 130, hy + 80), (hx + 200, hy + 80)), WHITE, 6, a)
    fp = skia.Path(); fp.moveTo(hx + 130, hy + 80); fp.quadTo(hx - 40, hy + 120, hx - 40, hy + 300); fp.lineTo(hx - 40, 1600)
    wp = skia.Path(); wp.moveTo(hx + 130, hy + 80); wp.quadTo(hx + 40, hy + 140, hx + 50, hy + 300); wp.lineTo(hx + 50, 1300)
    stroke(c, fp, (200, 150, 150), 26, a, glow=0); stroke(c, wp, CYAN, 26, a, glow=0.3)
    lungs(c, hx + 50, 1480, 1.0, t, a=a)
    yb = lerp(hy + 80, 1400, k)
    stroke(c, line((hx + 130, hy + 80), (hx + 60, hy + 160)), KER, 10, a * (k > 0.01), glow=0.9)
    stroke(c, line((hx + 50, hy + 300), (hx + 50, max(hy + 300, yb))), KER, 10, a * seg(k, 0.15, 0.2), glow=0.9)
    if k > 0.01: fill(c, circle(hx + 50, max(hy + 160, yb), 14), KER, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # kerosene in a soft-drink bottle, left by the door
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.25, 1.4, k), 600, FL - 260, t=t); dark(c); floor(c)
        fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(640, FL - 640, 900, FL)); stroke(c, fr, WHITE, 6)
        bottle(c, 560, FL, 1.0)
        glow_blob(c, 560, FL - 120, 120, KER, 0.15 * (0.6 + 0.4 * math.sin(t * 4)))
    elif i == 1:                                 # your thirsty child saw the bottle and drank from it
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); dr = smooth(seg(u, 0.5 * d, 0.75 * d))
        cam(c, 1.5, 460, FL - 220, t=t); dark(c); floor(c)
        x = 360
        mouth = (x + 40, FL - 44 * KT - 104 * KT + 30)
        L = 250 * 0.55
        ang = lerp(0, -130, dr); ra = math.radians(ang)
        at_mouth = (mouth[0] - L * math.sin(ra), mouth[1] + L * math.cos(ra))
        held = mix((560, FL - 10), mix((mouth[0] + 40, mouth[1] + 160), at_mouth, dr), k)
        grip = (held[0] + 0.5 * L * math.sin(ra), held[1] - 0.5 * L * math.cos(ra))
        toddler(c, t, x, f=1, gaze=0.6, hands=(grip, grip))
        bottle(c, held[0], held[1], 0.55, ang=ang, level=0.75)
    elif i == 2:                                 # a little later he started coughing and gasping
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.5, 480, FL - 240, t=t, shake=0.3 * k); dark(c); floor(c)
        x = 420
        g = toddler(c, t, x, f=1, gaze=0.2, fear=k, lean=8 * math.sin(t * 8) * k)
        hx, hy = g["head"]
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            glow_blob(c, hx + 70 + 80 * ph, hy + 30 - 20 * ph, 20 + 30 * ph, WHITE, 0.5 * k * (1 - ph))
        glow_blob(c, x, FL - 130, 120, RED, 0.3 * k * (0.6 + 0.4 * math.sin(t * 6)))
    elif i == 3:                                 # kerosene is light and runny, it spreads over any surface easily
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        drop_compare(c, t, smooth(seg(u, 0.15 * d, 0.8 * d)))
    elif i == 4:                                 # so the smallest sip creeps from the throat into the lungs
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        throat(c, t, smooth(seg(u, 0.1 * d, 0.9 * d)))
    elif i == 5:                                 # in the lungs it spreads a thin film, and the lungs can't take a breath
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lungs(c, 540, 1300, 1.6, t, sore=k)
        for sg in (-1, 1):
            p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(540 + sg * 150 - 90, 1190, 540 + sg * 150 + 90, 1480))
            stroke(c, p, KER, 10, k, glow=0.8)
        for j in range(3):
            arrow(c, 540, 820 + 30 * j, 540, 980, CYAN, 6, (1 - k) * 0.8, head=18)
        xmark(c, 540, 900, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 6:                                 # one: never put kerosene or petrol in a drinking bottle
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.2, 540, FL - 300, t=t); dark(c); floor(c)
        cx, cy = 360, FL - 260
        c.save(); c.translate(cx, cy); c.rotate(-60 * k); c.translate(-cx, -cy)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(cx - 90, cy - 110, cx + 90, cy + 110), 16, 16); fill(c, b, (60, 30, 20), 1.0); stroke(c, b, RED, 6, 1.0, glow=0.6)
        c.restore()
        bottle(c, 620, FL, 1.0, level=0.6 * k)
        if 0.2 < k < 0.99:
            stroke(c, line((430, FL - 380), (620, FL - 250)), KER, 8, 1.0, glow=0.8)
        xmark(c, 620, FL - 420, 60, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: keep it in its original can, up high and away from the children
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, 520, FL - 480, t=t); dark(c); floor(c)
        stroke(c, line((300, FL - 820), (700, FL - 820)), (190, 130, 70), 12, 1.0, glow=0.3)
        y = lerp(FL - 120, FL - 940, k)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(430, y - 110, 570, y + 110), 16, 16); fill(c, b, (60, 30, 20), 1.0); stroke(c, b, RED, 6, 1.0, glow=0.6)
        man(c, 720, t, facing=-1, gaze=0.6, hands=(None, (570, max(y, FL - 560))))
        toddler(c, t, 200, f=1, gaze=0.8)
        check(c, 250, FL - 1000, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: if he drank it, don't make him vomit, call the ambulance at once
        k = smooth(seg(u, 0.05 * d, 0.35 * d)); k2 = smooth(seg(u, 0.5 * d, 0.7 * d))
        cam(c, 1.1, 520, FL - 360, t=t); dark(c); floor(c)
        g = toddler(c, t, 330, f=1, gaze=0.3)
        mouth = (g["head"][0] + 40, g["head"][1] + 30)
        hand = mix(mix((560, FL - 300), mouth, k), (580, FL - 470), k2)
        man(c, 640, t, facing=-1, gaze=0.5, lean=10 * (1 - k2), hands=(None, hand))
        xmark(c, 340, FL - 560, 50, seg(u, 0.2 * d, 0.4 * d))
        phone(c, hand[0], hand[1] - 20, 0.35 * k2 + 0.01, t, ringing=k2)
    elif i == 9:                                 # and take the bottle with you so the doctor knows what he drank
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.1, 540, FL - 380, t=t); dark(c); floor(c)
        x = lerp(300, 760, k)
        man(c, x, t, facing=1, gaze=0.3, walk=0.7 * (k < 0.98), hands=(None, (x + 90, FL - 300)))
        bottle(c, x + 90, FL - 260, 0.55, level=0.5)
        cr = skia.Path(); cr.addRect(skia.Rect.MakeLTRB(860, FL - 760, 1000, FL - 620)); stroke(c, cr, GREEN, 6, k, glow=0.6)
        stroke(c, line((930, FL - 740), (930, FL - 640)), GREEN, 14, k, glow=0.6); stroke(c, line((880, FL - 690), (980, FL - 690)), GREEN, 14, k, glow=0.6)
        check(c, 560, FL - 760, 40, seg(u, 0.7 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("جاز في إزازة حاجة ساقعة… جنب الباب", -1.0, color=YEL, px=72)
    elif i == 1: C("ابنك عطشان… شرب منها", 0.0, px=94)
    elif i == 2: C("بدأ يكح… ونفسه بيتقطع", 0.0, color=RED, px=92)
    elif i == 3: C("الجاز خفيف وسايب… بيفرش بسهولة", 0.0, color=YEL, px=74)
    elif i == 4: C("أقل بلعة… بتزحف لجوه الرئة", 0.0, color=RED, px=84)
    elif i == 5: C("طبقة رقيقة… والرئة ما تعرفش تتنفس", 0.0, color=RED, px=72)
    elif i == 6: step(c, u, 1); C("عمرك ما تحط جاز في إزازة شرب", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("في علبته الأصلية… فوق وبعيد", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("ما ترجّعهوش… والإسعاف فورا", 0.3, color=GREEN, px=82)
    elif i == 9: C("خد الإزازة معاك للدكتور", 0.0, color=CYAN, px=90)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.15), "alarm", 0.04), (when(6, 0.6), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s62", cfg=cfg)
