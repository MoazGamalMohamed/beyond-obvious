"""BO-137 (Sat Apr 10 2027): why ketchup won't come out, then comes out all at once.

Claim: ketchup is a yield-stress, shear-thinning fluid. At rest its tiny tomato bits touch and hold on, so it acts like a soft solid;
past a certain push they let go, and the harder the push, the runnier it gets. Shake with the lid on, then tip.
Sources: Scientific American, "Ketchup is not just a condiment: it is also a non-Newtonian fluid"; Let's Talk Science, "Why is
ketchup so hard to pour?"; paint as a shear-thinning everyday example: H. Barnes, A Handbook of Elementary Rheology (2000).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-137", hook="STUCK. STUCK.\nSTUCK. *SPLAT.*", hook_out=2.2, hook_y=250, bpm=124, peak="splat", clean_audio=True,
            next_tease="How far away is it? Ask your thumb.")
SCRIPT = [
    ("noodle", "Come on. Come on! It's stuck!", {"id": "claim"}),
    ("pip", "Because right now, that's not a liquid.", {"id": "fact"}),
    ("noodle", "It's ketchup!", {"id": "what"}),
    ("pip", "It's full of tiny tomato bits, all holding on to each other. Leave it alone, and it acts like a solid.", {"id": "solid"}),
    ("pip", "Push hard enough, and they let go.", {"id": "push"}),
    ("noodle", "So I just smack it!", {"id": "smack"}),
    ("pip", "Careful! The harder you push, the runnier it gets.", {"id": "run"}),
    ("noodle", "I noticed.", {"id": "splat", "gap": 0.7}),
    ("pip", "It's called shear thinning. Paint does it too. Runny under the brush, then it stays on the wall.", {"id": "paint"}),
    ("pip", "The trick: lid on, shake it, then tip it.", {"id": "shake"}),
    ("noodle", "Ooh. Perfect!", {"id": "nice"}),
    ("noodle", "Now the mayo.", {"id": "loop", "gap": 0.25}),
]
SFX = [("claim", "pop"), ("fact", "pop"), ("what", "pop"), ("solid", "whoosh", -0.1), ("push", "whoosh", 0.1), ("smack", "pop"), ("run", "pop"), ("splat", "ding_hi", -0.6),
       ("paint", "whoosh", -0.1), ("shake", "whoosh", -0.1), ("nice", "ding", 0.1), ("loop", "pop")]
KR, KD = (0.90, 0.14, 0.12), (0.55, 0.04, 0.06)


def diner(c, blur=9):
    Z.kitchen(c, blur=blur, floor=1440, wall=((0.98, 0.78, 0.80), (0.96, 0.62, 0.60)), tile=(1.0, 0.97, 0.95), top=((0.96, 0.30, 0.32), (0.58, 0.10, 0.18)), tag="diner")

def _bottle(ctx, up=False):
    ctx.translate(140, 40)
    def b():
        ctx.move_to(-38, 0); ctx.line_to(-38, 120); ctx.curve_to(-44, 230, -118, 240, -118, 350); ctx.line_to(-118, 640); ctx.curve_to(-118, 670, -100, 680, -80, 680); ctx.line_to(80, 680); ctx.curve_to(100, 680, 118, 670, 118, 640); ctx.line_to(118, 350); ctx.curve_to(118, 240, 44, 230, 38, 120); ctx.line_to(38, 0); ctx.close_path()
    b(); ctx.set_source(lin(-118, 0, 118, 0, (0, KD), (0.22, KR), (0.34, (1, 0.55, 0.48)), (0.44, KR), (1, KD))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    D.rrect(ctx, -112, 390, 224, 190, 14); D.fill_stroke(ctx, (1, 0.97, 0.88), lw=8); ctx.save(); ctx.translate(0, 484); ctx.rotate(0 if up else math.pi); D.text(ctx, "KETCHUP", 0, 0, 48, KR); ctx.restore()

def bottle(ctx, x, y, s=1.0, rot=0.0, cap=False):
    """Glass bottle whose mouth is at (x, y); rot = 0 hangs it upside down (mouth at the bottom)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + math.pi); ctx.scale(s, s); up = math.cos(rot) < 0; S.layer(ctx, f"ket{up}", lambda q: _bottle(q, up), -140, -40, 280, 760, res=2.0)
    if cap:
        D.rrect(ctx, -50, -46, 100, 66, 12); D.fill_stroke(ctx, WHITE, lw=9)
    ctx.restore()

def fries(ctx, x, y, s=1.0, sauce=0.0, splat=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.shadow(ctx, 0, 14, 330, 40, 0.4); ctx.save(); ctx.scale(300, 48); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); D.fill_stroke(ctx, WHITE, lw=9); r = S.rng(41)
    for i in range(24):
        a = r.uniform(-0.5, 0.5); xx = r.uniform(-190, 190); yy = r.uniform(-30, 8); ctx.save(); ctx.translate(xx, yy); ctx.rotate(a + math.pi / 2 * r.choice((0.85, 1, 1.15))); D.rrect(ctx, -90, -14, 180, 28, 7); ctx.set_source_rgb(*r.choice(((1, 0.82, 0.32), (0.98, 0.74, 0.22), (1, 0.88, 0.45)))); ctx.fill_preserve(); ctx.set_source_rgb(0.55, 0.32, 0.05); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    if sauce > 0:
        blob(ctx, 0, -60, 105 * sauce, 46 * sauce, 3)
    if splat > 0:
        blob(ctx, 0, -70, 360 * splat, 150 * splat, 5)
    ctx.restore()

def blob(ctx, x, y, rx, ry, seed=1):
    r = S.rng(seed); P = [(x + rx * (1 + 0.16 * r.uniform(-1, 1)) * math.cos(i / 14 * TAU), y + ry * (1 + 0.22 * r.uniform(-1, 1)) * math.sin(i / 14 * TAU)) for i in range(14)]; m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    ctx.move_to(*m(P[-1], P[0]))
    for i in range(14):
        a, b, q = ctx.get_current_point(), P[i], m(P[i], P[(i + 1) % 14]); ctx.curve_to(a[0] + 2 / 3 * (b[0] - a[0]), a[1] + 2 / 3 * (b[1] - a[1]), q[0] + 2 / 3 * (b[0] - q[0]), q[1] + 2 / 3 * (b[1] - q[1]), *q)
    ctx.close_path(); ctx.set_source(lin(0, y - ry, 0, y + ry, (0, (1, 0.32, 0.26)), (1, KD))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke(); ctx.save(); ctx.translate(x - rx * 0.35, y - ry * 0.45); ctx.scale(rx * 0.22 + 0.5, ry * 0.14 + 0.5); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()

N1 = Actor("noodle", [(None, dict(x=240, y=1600, s=1.05, mood="angry", pose=((-40, 60), (120, -110)), look=(0.8, -0.6)))])
def s_claim(c, t):
    diner(c); j = 16 * math.sin(t * 24)
    with c.plane() as ctx:
        fries(ctx, 680, 1500, 1.0); bottle(ctx, 640, 1190 + j, 1.0, 0.10 + 0.03 * math.sin(t * 24)); blob(ctx, 640, 1196 + j, 34, 20 + 10 * prog(t, 0, 2), 2); N1.draw(c, t)
P2 = Actor("pip", [(None, dict(x=800, y=1600, s=1.2, mood="deadpan", pose="hips", flip=True, look=(-0.6, -0.4))), (("fact", "not"), dict(pose="up", mood="smug"))])
def s_fact(c, t):
    diner(c)
    with c.plane() as ctx:
        fries(ctx, 380, 1500, 0.95); bottle(ctx, 380, 1190, 0.95, 0.0); blob(ctx, 380, 1196, 33, 30, 2); P2.draw(c, t)
N3 = Actor("noodle", [(None, dict(x=540, y=1640, s=1.55, mood="shocked", pose="shrug", look=(0, 0)))])
def s_what(c, t):
    diner(c, 14)
    with c.plane():
        N3.draw(c, t)

_r = S.rng(8); _BITS = []
while len(_BITS) < 46:
    x, y = _r.uniform(-40, 1120), _r.uniform(120, 1800)
    if all(math.hypot(x - a, y - b) > 165 for a, b, *_ in _BITS):
        _BITS.append((x, y, _r.uniform(52, 72), _r.uniform(0, TAU), _r.choice(((0.98, 0.40, 0.28), (0.92, 0.26, 0.22), (1, 0.55, 0.35)))))
def bits(c, t, flow):
    """Inside the ketchup: tomato bits that hold hands, or, once pushed, let go and stream down."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.70, 0.08, 0.10)), (1, (0.36, 0.02, 0.07)))); ctx.fill(); T = flow
    with c.plane() as ctx:
        P = []
        for i, (x, y, r, ph, col) in enumerate(_BITS):
            v = 0.6 + 0.8 * math.sin(max(0, min(1, (x + 40) / 1160)) * math.pi); yy = (y + 1500 * T * v * T - 60) % 1900 if T > 0 else y; P.append((x + 5 * math.sin(t * 2 + ph) + 26 * T * math.sin(ph * 3), yy + 5 * math.cos(t * 2.3 + ph)))
        hold = 1 - prog(T, 0.02, 0.18)
        if hold > 0:
            for i in range(len(P)):
                near = sorted(range(len(P)), key=lambda j: (_BITS[i][0] - _BITS[j][0]) ** 2 + (_BITS[i][1] - _BITS[j][1]) ** 2)[1:4]
                for j in near:
                    (a, b), (d, e) = P[i], P[j]; q = 0.5 * hold; ctx.move_to(a, b); ctx.line_to(lerp(a, d, q), lerp(b, e, q)); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(27); ctx.stroke_preserve(); ctx.set_source_rgb(*_BITS[i][4]); ctx.set_line_width(14); ctx.stroke()
        for (x, y), (_, _, r, ph, col) in zip(P, _BITS):
            ctx.arc(x, y, r, 0, TAU); ctx.set_source(lin(0, y - r, 0, y + r, (0, [min(1, k + 0.15) for k in col]), (1, [k * 0.75 for k in col]))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            for sd in (-1, 1):
                ctx.arc(x + sd * r * 0.34, y - r * 0.1, r * 0.24, 0, TAU); D.fill_stroke(ctx, WHITE, lw=4); ctx.arc(x + sd * r * 0.34, y - r * 0.06, r * 0.10, 0, TAU); ctx.set_source_rgb(*INK); ctx.fill()
            if T > 0.05:
                ctx.arc(x, y + r * 0.42, r * 0.17, 0, TAU); ctx.fill()
            else:
                ctx.move_to(x - r * 0.24, y + r * 0.42); ctx.line_to(x + r * 0.24, y + r * 0.42); ctx.set_line_width(6); ctx.stroke()
def s_solid(c, t):
    bits(c, t, 0.0); k = c.on("solid", "solid")
    if k > 0.05:
        with c.plane() as ctx:
            ctx.save(); ctx.translate(540, 640); ctx.scale(k, k); ctx.rotate(-0.05); D.label(ctx, "acts like a solid", 0, 0, size=88, bg=YELLOW); ctx.restore()
def s_push(c, t):
    k = prog(t, c.w("push", "let") - 0.1, c.t1 + 0.25); bits(c, t, k)
    with c.plane() as ctx:
        S.arrow(ctx, 540, 250, 540, 620 + 20 * math.sin(t * 9), c.on("push", "push"), 90, YELLOW)

N6 = Actor("noodle", [(None, dict(x=270, y=1600, s=1.1, mood="smug", pose="hips", look=(0.8, -0.8))), (("smack", "smack"), dict(pose=((-40, 60), (60, -140)), mood="happy", rot=-0.10))])
def rig(c, t, actor, smack=None, sauce=0.0, splat=0.0):
    diner(c); hit = 0 if smack is None else prog(t, smack, smack + 0.06) * (1 - prog(t, smack + 0.06, smack + 0.4))
    with c.plane() as ctx:
        fries(ctx, 700, 1500, 1.0, sauce, splat); bottle(ctx, 670, 1190 + 70 * hit, 1.0, 0.06); blob(ctx, 670, 1196 + 70 * hit, 34, 30, 2); actor.draw(c, t)
def s_smack(c, t):
    rig(c, t, N6)
P7 = Actor("pip", [(None, dict(x=300, y=1600, s=1.25, mood="shocked", pose="up", look=(0.6, -0.5))), (("run", "harder"), dict(mood="deadpan", pose="point_r", look=(0.7, -0.2)))])
def s_run(c, t):
    """Push against runniness: two gauges climbing together."""
    diner(c, 14); k = ease(prog(t, c.w("run", "harder"), c.w("run", "gets")))
    with c.plane() as ctx:
        P7.draw(c, t)
        for x, nm, col, kk in ((600, "push", YELLOW, k), (860, "runny", KR, k)):
            D.rrect(ctx, x - 62, 640, 124, 720, 62); D.fill_stroke(ctx, WHITE, lw=11); h = 60 + 620 * kk; D.rrect(ctx, x - 42, 1340 - h, 84, h, 42); ctx.set_source_rgb(*col); ctx.fill(); D.label(ctx, nm, x, 570, size=58)
N8 = Actor("noodle", [(None, dict(x=270, y=1600, s=1.1, mood="happy", pose=((-40, 60), (60, -140)), look=(0.8, -0.8), rot=-0.10)), (("splat", -0.62), dict(pose=((-40, 60), (130, -60)), rot=0.10, glide=0.08)), ("splat", dict(mood="deadpan", pose="rest", look=(0, 0), rot=0.0))])
_SPL = [(_r.uniform(40, 1040), _r.uniform(330, 1500), _r.uniform(18, 74), i) for i in range(24)]
def s_splat(c, t):
    h = c.w("splat", -0.62); rig(c, t, N8, h, splat=ease_out_back(prog(t, h + 0.08, h + 0.25)) if t > h + 0.08 else 0)
    for i, (x, y, r, sd) in enumerate(_SPL):
        k = ease_out(prog(t, h + 0.08 + 0.004 * i, h + 0.26 + 0.004 * i))
        if k > 0 and not (150 < x < 420 and 1230 < y < 1420):
            blob(c.ctx, lerp(700, x, k), lerp(1300, y, k), r * k + 1, r * (1 + 0.25 * prog(t, h + 0.3, h + 2)) * k + 1, sd)

def s_paint(c, t):
    """The brush makes a wet, runny stripe; the stripe behind it stays put."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, W, H, (0, (0.95, 0.93, 0.88)), (1, (0.80, 0.78, 0.76)))); ctx.fill(); k = prog(t, c.w("paint", "paint") - 0.2, c.w("paint", "stays") + 0.2); y = lerp(320, 1330, ease(k))
    with c.plane() as ctx:
        r = S.rng(77); ctx.move_to(250, 300)
        for i in range(16):
            ctx.line_to(250 + i * 38, 300 + r.uniform(-24, 18))
        ctx.line_to(830, y); ctx.line_to(250, y); ctx.close_path(); ctx.set_source(lin(250, 0, 830, 0, (0, (0.10, 0.62, 0.62)), (0.3, (0.35, 0.88, 0.82)), (1, (0.08, 0.55, 0.58)))); ctx.fill()
        for i in range(11):
            ctx.rectangle(280 + i * 52, 330, 9, max(0, y - 330)); ctx.set_source_rgba(1, 1, 1, 0.16); ctx.fill()
        ctx.save(); ctx.translate(540, y + 5 * math.sin(t * 20) * (k < 1)); ctx.rotate(0.05); ctx.move_to(-290, -30); ctx.line_to(290, -30); ctx.line_to(270, 130); ctx.line_to(-270, 130); ctx.close_path(); ctx.set_source(lin(0, -30, 0, 130, (0, (0.20, 0.74, 0.70)), (1, (0.90, 0.80, 0.55)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke()
        D.rrect(ctx, -290, 120, 580, 120, 16); D.fill_stroke(ctx, (0.78, 0.80, 0.86), lw=11); D.rrect(ctx, -70, 230, 140, 520, 60); D.fill_stroke(ctx, (0.88, 0.45, 0.25), lw=11); ctx.restore()
        S.tag(ctx, "runny here", 800, y - 230, 640, y - 24, c.on("paint", "runny") * (1 - prog(t, c.w("paint", "stays") - 0.3, c.w("paint", "stays"))), size=62); S.tag(ctx, "stays here", 540, 520, 540, 720, c.on("paint", "stays"), size=66, bg=YELLOW)
        q = c.on("paint", "shear") * (1 - prog(t, c.w("paint", "runny") - 0.3, c.w("paint", "runny")))
        if q > 0.05:
            ctx.save(); ctx.translate(540, 190); ctx.scale(q, q); D.text(ctx, "shear thinning", 0, 0, 108, WHITE, INK, sw=28); ctx.restore()

N10 = Actor("noodle", [(None, dict(x=300, y=1600, s=1.1, mood="happy", pose=((-40, 60), (110, -70)), look=(0.8, -0.5)))])
def s_shake(c, t):
    diner(c); a, b = c.w("shake", "shake"), c.w("shake", "tip"); sh = 60 * math.sin(t * 26) * (a - 0.1 < t < b - 0.15); k = ease(prog(t, b - 0.15, b + 0.3))
    with c.plane() as ctx:
        fries(ctx, 720, 1500, 1.0, sauce=ease(prog(t, b + 0.35, c.t1 + 0.1))); x, y = lerp(660, 700, k), lerp(840, 1180, k) + sh; rot = lerp(math.pi, 0.35, k)
        if t > b + 0.3:
            ctx.move_to(x - 14, y); ctx.curve_to(x - 14, y + 90, 712, 1330, 712, 1440); ctx.line_to(734, 1440); ctx.curve_to(734, 1330, x + 16, y + 90, x + 16, y); ctx.close_path(); D.fill_stroke(ctx, KR, lw=7)
        bottle(ctx, x, y + (0 if k > 0 else 0), 0.95, rot, cap=t < b - 0.1); N10.draw(c, t)
        for i, (w, s_) in enumerate((("lid", "1. lid on"), ("shake", "2. shake"), ("tip", "3. tip"))):
            q = c.on("shake", w)
            if q > 0.05:
                ctx.save(); ctx.translate(250, 520 + i * 120); ctx.scale(q, q); D.label(ctx, s_, 0, 0, size=66, bg=YELLOW if i == 2 else WHITE); ctx.restore()
N11 = Actor("noodle", [(None, dict(x=300, y=1600, s=1.15, mood="happy", pose="up", look=(0.8, 0.2)))])
def s_nice(c, t):
    diner(c)
    with c.plane() as ctx:
        S.glow(ctx, 740, 1420, 420, (1, 0.95, 0.6), 0.7); fries(ctx, 740, 1500, 1.1, sauce=1.0); N11.draw(c, t)
        for i in range(5):
            q = max(0, math.sin(t * 5 + i * 1.7)); x, y = 560 + i * 90, 1230 + 60 * math.sin(i * 2.3); ctx.move_to(x, y - 34 * q); ctx.line_to(x + 9 * q, y - 9 * q); ctx.line_to(x + 34 * q, y); ctx.line_to(x + 9 * q, y + 9 * q); ctx.line_to(x, y + 34 * q); ctx.line_to(x - 9 * q, y + 9 * q); ctx.line_to(x - 34 * q, y); ctx.line_to(x - 9 * q, y - 9 * q); ctx.close_path(); ctx.set_source_rgb(1, 1, 0.85); ctx.fill()
N12 = Actor("noodle", [(None, dict(x=240, y=1600, s=1.05, mood="smug", pose=((-40, 60), (120, -110)), look=(0.8, -0.6)))])
def s_loop(c, t):
    diner(c); j = 16 * math.sin(t * 24) * (t > c.w("loop", "mayo"))
    with c.plane() as ctx:
        fries(ctx, 680, 1500, 1.0, sauce=0.8); ctx.save(); ctx.translate(640, 1190 + j); ctx.rotate(0.1)
        ctx.move_to(-60, 0); ctx.line_to(-60, -60); ctx.curve_to(-150, -90, -160, -120, -160, -180); ctx.line_to(-160, -480); ctx.curve_to(-160, -520, 160, -520, 160, -480); ctx.line_to(160, -180); ctx.curve_to(160, -120, 150, -90, 60, -60); ctx.line_to(60, 0); ctx.close_path(); ctx.set_source(lin(-160, 0, 160, 0, (0, (0.82, 0.78, 0.62)), (0.3, WHITE), (1, (0.80, 0.76, 0.60)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        D.rrect(ctx, -130, -390, 260, 150, 14); D.fill_stroke(ctx, (0.25, 0.55, 0.88), lw=8); D.text(ctx, "MAYO", 0, -315, 76, WHITE); ctx.restore(); N12.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1050), (1.12, 560, 1120))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1070), (1.06, 560, 1100)), "left"),
    Shot(("what", -0.06), s_what, ((1.0, 540, 1110), (1.08, 540, 1150))),
    Shot(("solid", -0.08), s_solid, ((1.35, 540, 960), (1.0, 540, 960)), "zoom"),
    Shot(("push", -0.05), s_push, ((1.0, 540, 960), (1.08, 540, 1000))),
    Shot(("smack", -0.06), s_smack, ((1.0, 540, 1070), (1.06, 520, 1100)), "iris"),
    Shot(("run", -0.06), s_run, ((1.0, 540, 1060), (1.05, 560, 1070)), "right"),
    Shot(("splat", -0.72), s_splat, ((1.0, 540, 1080), (1.08, 520, 1120))),
    Shot(("paint", -0.08), s_paint, ((1.0, 540, 900), (1.05, 540, 860)), "up"),
    Shot(("shake", -0.08), s_shake, ((1.0, 540, 1050), (1.05, 560, 1090)), "left"),
    Shot(("nice", -0.06), s_nice, ((1.05, 560, 1100), (1.16, 600, 1160))),
    Shot(("loop", -0.08), s_loop, ((1.12, 560, 1120), (1.0, 540, 1050))),
], cap_y=1580, shakes=[(("splat", -0.6), 0.5, 26)],
   beats=[("claim", "stuck"), ("fact", "not"), ("solid", "holding"), ("solid", "leave"), ("solid", "solid"), ("push", "let"), ("smack", "smack"), ("run", "harder"), ("splat", -0.6), ("paint", "shear"), ("paint", "paint"), ("paint", "runny"), ("paint", "stays"), ("shake", "shake"), ("shake", "tip")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
