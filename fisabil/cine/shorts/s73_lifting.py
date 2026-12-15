# -*- coding: utf-8 -*-
"""Physics of Danger daily short J73: lifting a heavy box with a bent back. The back works as a lever: the back muscles
pull only a few centimetres from the spine while the box hangs far out in front, so they must pull with many times the
box's weight, and all that squeeze lands on the disc between the vertebrae (lumbar biomechanics, NIOSH).
Rules: bend the knees and keep the back straight; keep the load close to the body; don't twist while carrying, turn
with the feet; anything beyond your strength, carry it with someone.
    python fisabil/cine/shorts/s73_lifting.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S73_lifting.md")
PRE = "FS-P073"; SECTION = {3, 6, 10}
BOX = (170, 120, 70)


def box(c, cx, cy, w=170, h=140, a=1.0, ang=0.0):
    c.save(); c.translate(cx, cy); c.rotate(ang)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)); fill(c, p, BOX, 0.9 * a); stroke(c, p, WHITE, 5, a)
    stroke(c, line((-w / 2, -h / 2 + 20), (w / 2, -h / 2 + 20)), (120, 80, 40), 4, a, glow=0)
    c.restore()


def lifter(c, x, t, bend, squat=0.0, lift=0.0, near=1.0, fear=0.0, red=0.0, hand_back=False):
    """Person facing right lifting a box. bend = back angle (deg forward); squat 0..1 lowers the hips with bent knees;
    lift 0..1 raises the box; near 0..1 = how far out the box is held (1 far)."""
    hy = lerp(FL - LEG * PS, FL - 70, squat)
    hp = (x, hy)
    feet = ((x - 10 + 50 * squat, FL - 2), (x + 10 + 60 * squat, FL - 2))
    reach = lerp(60, 190, near)
    sh = point(hp, PS, 1, bend, 6, -92)
    by_floor = FL - 70; by_up = hy - 110
    bxc = (sh[0] + reach * (0.6 + 0.4 * (1 - squat)) if near > 0.5 else hp[0] + 110, lerp(by_floor, by_up, lift))
    if near <= 0.5: bxc = (hp[0] + lerp(110, 150, squat * (1 - lift)), lerp(by_floor, by_up, lift))
    hands = ((bxc[0] - 50, bxc[1] - 30), (bxc[0] + 30, bxc[1] - 40))
    if hand_back: hands = (None, point(hp, PS, 1, bend, -40, -40))
    figure(c, hp, PS, t, 1.0, facing=1, lean=bend, knee=(-1, -1), feet=feet, hands=hands, fear=fear, red=red, gaze=0.4, arm_len=52, leg_len=32)
    if not hand_back: box(c, *bxc)
    low = point(hp, PS, 1, bend, -10, -20)
    return hp, low, bxc


def spine(c, x, y, s, t, squeeze=0.0, a=1.0):
    """Stack of vertebrae with discs; squeeze flattens and reddens the middle disc."""
    for j in range(4):
        vy = y - j * 120 * s
        v = skia.Path(); v.addRoundRect(skia.Rect.MakeLTRB(x - 110 * s, vy - 80 * s, x + 110 * s, vy), 18 * s, 18 * s); fill(c, v, (230, 220, 200), 0.85 * a); stroke(c, v, WHITE, 4, a)
        if j < 3:
            sq = squeeze if j == 1 else 0.3 * squeeze
            dh = 40 * s * (1 - 0.5 * sq); dw = 110 * s * (1 + 0.25 * sq)
            dp = skia.Path(); dp.addOval(skia.Rect.MakeLTRB(x - dw, vy - 80 * s - dh, x + dw, vy - 80 * s))
            fill(c, dp, lerp_c((120, 200, 255), RED, sq), 0.8 * a); stroke(c, dp, WHITE, 3, a, glow=0.4 + sq)
    if squeeze > 0.3: glow_blob(c, x, y - 200 * s, 200 * s, RED, 0.3 * squeeze * a)


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def lever(c, t, near=1.0, k=1.0, a=1.0):
    """Beam with the pivot at the low back: muscle pull 6 cm from the pivot, the box out at the end."""
    px, py = 300, 1260
    L = lerp(220, 600, near)
    stroke(c, line((px - 60, py), (px + L + 40, py)), WHITE, 16, a, glow=0.4)
    tri = skia.Path(); tri.moveTo(px, py + 8); tri.lineTo(px - 40, py + 80); tri.lineTo(px + 40, py + 80); tri.close(); fill(c, tri, YEL, a)
    box(c, px + L, py + 120, 130, 110, a)
    stroke(c, line((px + L, py), (px + L, py + 65)), WHITE, 4, a, glow=0)
    arrow(c, px + L, py + 190, px + L, py + 290, WHITE, 8, a * k, head=24)
    mlen = lerp(150, 520, near) * k
    arrow(c, px - 40, py - 10, px - 40, py - 10 - mlen, RED, 18, a, head=40)
    stroke(c, line((px, py + 110), (px + L, py + 110)), CYAN, 5, 0.7 * a, glow=0.5)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you bent your back and lifted a heavy box
        k = smooth(seg(u, 0.15 * d, 0.9 * d))
        cam(c, 1.25, 520, 1300, t=t); dark(c); floor(c)
        lifter(c, 420, t, bend=lerp(75, 30, k), lift=k)
    elif i == 1:                                 # and suddenly felt a crack in your back
        k = seg(u, 0.1 * d, 0.3 * d)
        cam(c, 1.4, 500, 1300, t=t, shake=0.5 * k * (1 - seg(u, 0.3 * d, 0.6 * d))); dark(c); floor(c)
        hp, low, b = lifter(c, 420, t, bend=30 + 8 * k, lift=1.0 - 0.3 * k, fear=k)
        glow_blob(c, *low, 160, RED, 0.6 * k * (0.7 + 0.3 * math.sin(t * 12)))
        for j in range(6):
            an = j * math.pi / 3 + 0.3
            stroke(c, line((low[0] + 40 * math.cos(an), low[1] + 40 * math.sin(an)), (low[0] + (40 + 70 * k) * math.cos(an), low[1] + (40 + 70 * k) * math.sin(an))), RED, 6, k, glow=1.0)
    elif i == 2:                                 # and since then you can't straighten up
        cam(c, 1.3, 520, 1300, t=t); dark(c); floor(c)
        box(c, 700, FL - 70)
        hp, low, b = lifter(c, 420, t, bend=40 + 3 * math.sin(t * 3), hand_back=True, fear=0.6)
        glow_blob(c, *low, 120, RED, 0.4)
    elif i == 3:                                 # your back works like a lever, with the box far out at its end
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lever(c, t, near=1.0, k=k)
    elif i == 4:                                 # the back muscles sit close to the spine, so they pull many times the weight
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lever(c, t, near=1.0, k=1.0)
        for j in range(int(1 + 5 * k)):
            box(c, 820, 1100 - 70 * j, 70, 56, 0.9)
    elif i == 5:                                 # and all that squeeze lands on the disc between the vertebrae
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        spine(c, 540, 1500, 1.4, t, squeeze=k)
        for sg in (-1, 1): arrow(c, 540 + sg * 260, 760 if sg < 0 else 1700, 540 + sg * 260, 900 if sg < 0 else 1560, RED, 10, k, head=30)
    elif i == 6:                                 # one: go down with your knees and keep your back straight
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); up = smooth(seg(u, 0.5 * d, 0.9 * d))
        cam(c, 1.25, 520, 1300, t=t); dark(c); floor(c)
        lifter(c, 420, t, bend=lerp(5, 18, k) * (1 - up), squat=k * (1 - up), lift=up, near=0.0)
        check(c, 520, FL - 640, 44, seg(u, 0.85 * d, 0.97 * d))
    elif i == 7:                                 # two: bring the load as close to your body as you can
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lever(c, t, near=1.0 - k, k=1.0)
        check(c, 860, 900, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 8:                                 # three: don't twist your back while carrying, turn with your feet
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        c.save(); c.translate(540, 1150); c.rotate(-90 * k)
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(-160, -60, 160, 60)); fill(c, sh, (60, 60, 76)); stroke(c, sh, WHITE, 6)
        box(c, 0, -170, 200, 110)
        for sg in (-1, 1):
            ft = skia.Path(); ft.addRoundRect(skia.Rect.MakeLTRB(sg * 70 - 30, 30, sg * 70 + 30, 150), 26, 26); fill(c, ft, WHITE, 0.9); stroke(c, ft, GREEN, 5, 1.0, glow=0.8)
        c.restore()
        c.drawCircle(540, 1150, 52, skia.Paint(AntiAlias=True, Color=col(WHITE)))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(240, 850, 840, 1450), -90, -90 * k); stroke(c, arc, GREEN, 8, 1.0, glow=0.8)
        check(c, 860, 1560, 44, seg(u, 0.8 * d, 0.95 * d))
    elif i == 9:                                 # and anything beyond your strength, carry it with someone
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.05, 540, 1260, t=t); dark(c); floor(c)
        by = lerp(FL - 80, FL - 260, k)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(360, by - 80, 720, by + 80)); fill(c, p, BOX, 0.9); stroke(c, p, WHITE, 5)
        man(c, 250, t, facing=1, lean=lerp(10, 2, k), hands=((360, by - 20), (366, by + 10)))
        man(c, 830, t, facing=-1, lean=lerp(10, 2, k), hands=((720, by - 20), (714, by + 10)))
        check(c, 540, FL - 700, 44, seg(u, 0.7 * d, 0.88 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("وطيت ضهرك… وشلت كرتونة تقيلة", -1.0, px=82)
    elif i == 1: C("وفجأة… طرقعة في ضهرك", 0.0, color=RED, px=96)
    elif i == 2: C("ومش قادر تتعدل", 0.0, color=RED, px=108)
    elif i == 3: C("ضهرك زي العتلة… والكرتونة في آخرها", 0.0, color=YEL, px=74)
    elif i == 4: C("العضلات لازم تشد أضعاف وزن الكرتونة", 0.0, color=YEL, px=72)
    elif i == 5: C("والضغط على الغضروف بين الفقرات", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("انزل بركبك… وضهرك مفرود", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("قرّب الحمل من جسمك", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("ما تلفش ضهرك… لف برجلك", 0.3, color=GREEN, px=90)
    elif i == 9: C("أتقل من طاقتك؟ شيلها مع حد", 0.0, color=CYAN, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.15), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s73", cfg=cfg)
