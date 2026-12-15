# -*- coding: utf-8 -*-
"""Physics of Danger daily short J63: someone collapses, does not respond and is not breathing (cardiac arrest). The
heart has stopped, so no blood reaches the brain, which starts to be damaged within minutes. Chest compressions squeeze
the heart between the breastbone and the spine and push the blood round by hand.
Rules (ERC/AHA): no response + not breathing -> call the ambulance now; push hard and fast in the middle of the chest,
about 5 cm, about two a second, don't stop until help arrives; switch on a defibrillator if there is one, it talks you
through it.
    python fisabil/cine/shorts/s63_cpr.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from neon_j01 import phone
from s29_heatstroke import brain
from s48_microwave import lerp_col

SCRIPT = os.path.join(HERE, "films", "shorts", "S63_cpr.md")
PRE = "FS-P063"; SECTION = {3, 6, 10}
VX = 560                                                    # victim's hip on the floor
VS = 1.9
BLOOD = (150, 20, 30)
GREY = (110, 110, 125)


def victim(c, t, a=1.0, fall=1.0, push=0.0, x=VX):
    """The collapsed person: fall 0 standing .. 1 flat on the back, head to the left; push squashes the chest."""
    k = smooth(fall)
    hp = (x, lerp(FL - LEG * VS, FL - 100, k))
    lean = -90 * k
    ft = ((x + lerp(10, 235, k), FL - lerp(0, 40, k)), (x + lerp(-10, 245, k), FL - lerp(0, 55, k)))
    hands = (point(hp, VS, 1, lean, 22, -30), point(hp, VS, 1, lean, 30, -24)) if k > 0.6 else (None, None)
    lp = skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 0, 7, 7, skia.Color(*BG)),
                    ColorFilter=skia.ColorFilters.Blend(skia.Color(205, 214, 235), skia.BlendMode.kModulate))
    c.saveLayer(None, lp)                                    # dark halo + cool tint: reads apart from the rescuer
    figure(c, hp, VS, t, a, facing=1, lean=lean, eyes=lerp(1.0, 0.0, k), leg_len=34, feet=ft, hands=hands)
    c.restore()
    if push > 0.01:                                          # chest dips under the hands
        cx, cy = chest(x)
        glow_blob(c, cx, cy + 10, 60, WHITE, 0.25 * push * a)


def chest(x=VX):
    """Middle of the chest of the lying victim (screen point on the top of the body)."""
    return (x - 72 * VS, FL - 196)


def rescuer(c, t, a=1.0, push=0.0, kneel=1.0, x=None, hands=None, **kw):
    """Kneeling on the far side of the victim's chest, arms locked straight down on the chest; push 0..1 drives the
    compression (shoulders over the hands)."""
    cx, cy = chest()
    x = cx + 40 if x is None else x
    hp = (x + 34, lerp(FL - LEG * PS, FL - 110, smooth(kneel)) + 10 * push)
    ft = ((hp[0] + 120, FL - 4), (hp[0] + 132, FL - 4)) if kneel > 0.5 else (None, None)
    h = hands if hands is not None else ((cx, cy - 6 + 12 * push), (cx + 6, cy - 12 + 12 * push))
    kk = dict(facing=-1, lean=lerp(0, 32, smooth(kneel)) + 4 * push, gaze=0.8, knee=(-1, -1), leg_len=34, feet=ft, hands=h,
              arm_len=52, **kw)
    return lambda parts: figure(c, hp, PS, t, a, parts=parts, **kk)


def scene(c, t, push=0.0, fall=1.0, **kw):
    """Rescuer on the far side of the victim: body behind, victim in front, then both arms over the victim."""
    r = rescuer(c, t, push=push, **kw)
    r("all"); victim(c, t, fall=fall, push=push); r("arm0"); r("arm1")


def heart_(c, x, y, s, a=1.0, beat=0.0, colr=RED, sq=0.0):
    """Heart outline; sq squeezes it flat (compression)."""
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.12 * beat + 0.15 * sq), s * (1 + 0.12 * beat - 0.35 * sq))
    p = skia.Path(); p.moveTo(0, 60)
    p.cubicTo(-120, -20, -70, -110, 0, -50); p.cubicTo(70, -110, 120, -20, 0, 60); p.close()
    fill(c, p, BLOOD if colr == RED else colr, 0.45 * a); stroke(c, p, colr, 7, a, glow=0.6 + beat)
    c.restore()


def vessel(c, pts, t, flow=1.0, a=1.0, n=10, sp=0.5):
    """Artery from the heart to the brain; red drops travel along it while flow > 0 (they freeze and fade when 0)."""
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    stroke(c, p, lerp_col(GREY, RED, 0.4 + 0.6 * flow), 14, a, glow=0.3)
    L = [0.0]
    for j in range(1, len(pts)): L.append(L[-1] + math.dist(pts[j - 1], pts[j]))
    for m in range(n):
        f = ((m / n) + t * sp * flow) % 1.0; s = f * L[-1]
        j = max(1, min(len(pts) - 1, next((jj for jj in range(1, len(pts)) if L[jj] >= s), len(pts) - 1)))
        w = (s - L[j - 1]) / max(1e-6, L[j] - L[j - 1])
        x, y = lerp(pts[j - 1][0], pts[j][0], w), lerp(pts[j - 1][1], pts[j][1], w)
        c.drawCircle(x, y, 11, skia.Paint(AntiAlias=True, Color=col(RED, (0.25 + 0.75 * flow) * a)))


def body_map(c, t, beat_a=0.0, flow=0.0, brain_k=0.0, sq=0.0, a=1.0):
    """Big upper-body outline: heart in the chest, artery up the neck to the brain. brain_k = 0 healthy pink .. 1 grey
    (starved); flow moves the blood; sq squeezes the heart."""
    sil = skia.Path(); sil.addCircle(CX, 760, 230)
    sil.addRoundRect(skia.Rect.MakeLTRB(CX - 70, 960, CX + 70, 1060), 20, 20)
    tor = skia.Path(); tor.moveTo(CX - 320, 1760); tor.lineTo(CX - 300, 1120); tor.quadTo(CX - 290, 1040, CX - 70, 1040)
    tor.lineTo(CX + 70, 1040); tor.quadTo(CX + 290, 1040, CX + 300, 1120); tor.lineTo(CX + 320, 1760)
    for pp in (sil, tor): fill(c, pp, (40, 40, 52), 0.6 * a); stroke(c, pp, DIM, 5, 0.7 * a, glow=0)
    hx, hy = CX + 40, 1330
    vessel(c, [(hx, hy - 60), (hx - 10, 1150), (CX, 1040), (CX, 860)], t, flow, a)
    beat = beat_a * max(0.0, math.sin(t * 2 * math.pi * 1.2)) ** 8
    heart_(c, hx, hy, 1.2, a, beat, colr=lerp_col(GREY, RED, max(beat_a, flow)), sq=sq)
    bc = brain_k
    c.save(); c.translate(CX, 740)
    brain(c, 0, 0, 0.95, heat=0.0, a=a * (1 - 0.65 * bc))
    c.restore()
    if bc > 0.02: glow_blob(c, CX, 720, 200, GREY, 0.35 * bc * a)


def bar(c, x, y, w, k, a=1.0, colr=GREEN):
    """Shrinking chance bar."""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x, y, x + w, y + 46), 23, 23); stroke(c, p, WHITE, 5, a)
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(x + 8, y + 8, x + 8 + (w - 16) * clamp(k), y + 38), 15, 15)
    fill(c, q, lerp_col(RED, colr, k), a)


def aed(c, x, y, a=1.0, on=0.0, t=0.0):
    """Defibrillator box: heart with a bolt; on lights it and blinks the button."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 110, y - 80, x + 110, y + 80), 22, 22)
    fill(c, b, (24, 40, 30), a); stroke(c, b, GREEN, 7, a, glow=0.6 + on)
    heart_(c, x, y - 10, 0.5, a, 0.0, colr=WHITE)
    bolt = skia.Path(); bolt.moveTo(x + 6, y - 40); bolt.lineTo(x - 14, y - 4); bolt.lineTo(x + 4, y - 4); bolt.lineTo(x - 8, y + 26)
    bolt.lineTo(x + 18, y - 12); bolt.lineTo(x, y - 12); bolt.close(); fill(c, bolt, YEL, a)
    bl = on * (0.5 + 0.5 * math.sin(t * 9))
    c.drawCircle(x + 80, y + 50, 14, skia.Paint(AntiAlias=True, Color=col(GREEN, (0.3 + 0.7 * bl) * a)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    cx, cy = chest()
    if i == 0:                                   # someone falls in front of you, and doesn't respond
        fall = seg(u, 0.05 * d, 0.35 * d); tap = smooth(seg(u, 0.5 * d, 0.75 * d))
        cam(c, lerp(1.0, 1.2, smooth(seg(u, 0, d))), 560, 1150, t=t, shake=0.6 * fall * (1 - fall)); dark(c); floor(c)
        scene(c, t, fall=fall, kneel=tap, x=cx + 120 - 80 * tap,
              hands=(None, mix((cx + 150, FL - 200), (cx + 10, cy - 10), tap)), fear=0.5 * (1 - tap))
        if tap > 0.6:
            for j in range(2): stroke(c, circle(cx - 10, cy - 20, 30 + 30 * ((t * 2 + j / 2) % 1)), WHITE, 4, 0.5 * (1 - tap * 0.4), glow=0)
    elif i == 1:                                 # and he isn't breathing
        k = smooth(seg(u, 0.0, 0.5 * d))
        cam(c, 1.4, VX - 100, FL - 260, t=t); dark(c); floor(c)
        scene(c, t, kneel=1.0, x=cx - 20, hands=((VX - 250, FL - 205), (cx + 10, cy - 4)))
        for j in range(6):                       # the chest line stays flat: no rise and fall
            stroke(c, line((cx - 60 + 24 * j, cy - 24), (cx - 44 + 24 * j, cy - 24)), CYAN, 5, 0.7 * k, glow=0.4)
        xmark(c, VX - 430, FL - 260, 40, seg(u, 0.45 * d, 0.65 * d))
    elif i == 2:                                 # every minute that passes, his chance drops
        k = seg(u, 0.0, 0.95 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        ring(c, 540, 980, 170, (k * 3) % 1.0, "دقيقة", YEL, px=64)
        bar(c, 240, 1320, 600, 1.0 - 0.75 * k)
        heart_(c, 540, 1560, 0.9, 1.0, 0.0, colr=lerp_col(RED, GREY, k))
    elif i == 3:                                 # the heart stopped, so blood doesn't reach the brain
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        body_map(c, t, beat_a=1.0 - k, flow=1.0 - k)
    elif i == 4:                                 # the brain without blood starts to be harmed within minutes
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        body_map(c, t, flow=0.0, brain_k=k)
        ring(c, 880, 1120, 110, k, "دقايق", RED, px=50)
    elif i == 5:                                 # pressing on the chest squeezes the heart and moves the blood by hand
        ph = (t * 2.0) % 1.0; push = max(0.0, math.sin(ph * math.pi)) * seg(u, 0.1 * d, 0.25 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        body_map(c, t, flow=seg(u, 0.25 * d, 0.5 * d), brain_k=1.0 - 0.7 * seg(u, 0.4 * d, d), sq=push)
        stroke(c, line((CX - 100, 1170), (CX + 180, 1170)), WHITE, 10, 0.8, glow=0)     # breastbone
        stroke(c, line((CX - 100, 1650), (CX + 180, 1650)), DIM, 18, 0.8, glow=0)       # spine
        for sx in (-1, 1):                        # the hands on the breastbone
            stroke(c, line((CX + 40 + sx * 40, 1150 + 50 * push), (CX + 40 + sx * 40, 1050 + 50 * push)), WHITE, 26, 0.95, glow=0.6)
        arrow(c, CX + 220, 1080, CX + 220, 1170, YEL, 8, push, head=22)
    elif i == 6:                                 # one: not responding and not breathing, call the ambulance now
        k = smooth(seg(u, 0.1 * d, 0.4 * d))
        cam(c, 1.15, 600, 1150, t=t); dark(c); floor(c)
        ear = (cx + 150, FL - 330)
        scene(c, t, kneel=1.0, x=cx + 80, hands=((cx + 20, cy - 8), mix((cx + 140, FL - 160), (ear[0] + 20, ear[1] + 30), k)))
        phone(c, ear[0] + 20, ear[1] + 20, 0.5 * k + 0.01, t, ringing=k)
    elif i == 7:                                 # two: hands in the middle of the chest, push hard and fast, about 5 cm
        ph = (t * 2.0) % 1.0; push = max(0.0, math.sin(ph * math.pi)) * seg(u, 0.15 * d, 0.3 * d)
        cam(c, 1.4, cx + 60, cy - 160, t=t); dark(c); floor(c)
        scene(c, t, push=push)
        bx = cx + 70
        stroke(c, line((bx, cy - 20), (bx, cy + 30)), YEL, 6, seg(u, 0.35 * d, 0.5 * d), glow=0.6)
        for yy in (cy - 20, cy + 30): stroke(c, line((bx - 16, yy), (bx + 16, yy)), YEL, 6, seg(u, 0.35 * d, 0.5 * d), glow=0.6)
        text(c, ar_num(5) + " سنتي", VX + 60, cy - 130, 56, YEL, seg(u, 0.4 * d, 0.55 * d))
    elif i == 8:                                 # three: about two a second, don't stop until the ambulance arrives
        ph = (t * 2.0) % 1.0; push = max(0.0, math.sin(ph * math.pi))
        cam(c, 1.15, 620, 1150, t=t); dark(c); floor(c)
        scene(c, t, push=push)
        for j in range(8):                       # beat dots: two per second
            on = 1.0 if j < int(u * 2) % 9 else 0.25
            c.drawCircle(300 + 70 * j, 1720, 14, skia.Paint(AntiAlias=True, Color=col(YEL, on)))
        lt = seg(u, 0.6 * d, d)
        glow_blob(c, 1000, 1300, 200, RED if int(t * 4) % 2 else CYAN, 0.4 * lt)
    elif i == 9:                                 # and if there's a defibrillator, switch it on, it tells you what to do
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.2, 600, 1150, t=t); dark(c); floor(c)
        scene(c, t, kneel=1.0, x=cx + 110, hands=((cx + 140, FL - 110), (lerp(cx + 220, cx + 200, k), FL - 120)))
        aed(c, cx + 250, FL - 80, on=k, t=t)
        for (px_, py_) in ((cx + 30, cy - 4), (cx - 70, cy + 4)):
            pad = skia.Path(); pad.addRoundRect(skia.Rect.MakeLTRB(px_ - 26, py_ - 12, px_ + 26, py_ + 6), 6, 6)
            fill(c, pad, WHITE, k); stroke(c, line((px_, py_), (cx + 200, FL - 80)), DIM, 3, k, glow=0)
        for j in range(3):
            stroke(c, circle(cx + 250, FL - 80, 120 + 60 * ((t * 1.5 + j / 3) % 1)), GREEN, 4, 0.5 * k, glow=0.4)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("حد وقع قدامك… ومش بيرد", -1.0, px=94)
    elif i == 1: C("ومش بيتنفس", 0.0, color=RED, px=110)
    elif i == 2: C("كل دقيقة بتعدّي… فرصته بتقل", 0.0, color=RED, px=84)
    elif i == 3: C("القلب وقف… الدم مش بيوصل للمخ", 0.0, color=YEL, px=80)
    elif i == 4: C("المخ من غير دم… بيتأذي في دقايق", 0.0, color=RED, px=78)
    elif i == 5: C("الضغط على الصدر بيعصر القلب", 0.0, color=YEL, px=84)
    elif i == 6: step(c, u, 1); C("اطلب الإسعاف فورا", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("نص الصدر… اضغط جامد وبسرعة", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("اتنين في الثانية… لحد ما الإسعاف يوصل", 0.3, color=GREEN, px=70)
    elif i == 9: C("فيه جهاز صدمات؟ شغله", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("dark", sfx=[(when(0, 0.2), "drop", 0.08), (when(3, 0.4), "drop", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s63", cfg=cfg)
