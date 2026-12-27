"""BO-138 (Sun Apr 11 2027), try it: measure how far away something is with your thumb.

Method: arm straight out, one eye shut, cover the far thing with the thumb. Switch eyes: the thumb jumps sideways across the scene.
Guess how far it jumped OUT THERE (use things you know, like cars), then multiply by ten.
Why: the arm is about ten times as long as the gap between the eyes, and the two triangles through the thumb are similar.
Source: Maths Is Fun, "Estimate distance using your thumb"; geometry (similar triangles, arm ~ 60-65 cm, eye gap ~ 6-6.5 cm).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-138", hook="MEASURE IT WITH\nYOUR *THUMB*", hook_out=2.3, hook_y=250, bpm=116, peak="jump", clean_audio=True,
            next_tease="Water is clear. So why does it darken your shirt?")
SCRIPT = [
    ("noodle", "How far is that barn? My thumb knows!", {"id": "claim"}),
    ("pip", "Arm out. One eye shut. Cover the barn.", {"id": "cover"}),
    ("pip", "Now switch eyes.", {"id": "switch"}),
    ("noodle", "It jumped!", {"id": "jump"}),
    ("pip", "How far? Four cars. That's twenty yards.", {"id": "cars"}),
    ("pip", "Times ten. The barn is two hundred yards away.", {"id": "ten"}),
    ("pip", "Because your arm is ten times your eye gap.", {"id": "why"}),
    ("noodle", "Mine isn't.", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("cover", "whoosh", -0.1), ("switch", "pop"), ("jump", "ding_hi", -0.05), ("cars", "whoosh", -0.1), ("ten", "ding", 0.1), ("why", "whoosh", -0.1), ("loop", "pop")]
BARN_X, HOP, GY = 300, 560, 1120                                  # the thumb's jump spans exactly four cars


def scene(c, blur=0):
    Z.field(c, blur=6, floor=GY - 20, sky=((0.99, 0.62, 0.36), (1.0, 0.90, 0.66)), hills=((0.72, 0.62, 0.36), (0.56, 0.60, 0.28)), ground=((0.80, 0.72, 0.30), (0.44, 0.48, 0.16)), sun=(1250, 480), sun_col=(1, 0.95, 0.75), tag="harvest")

def barn(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    P.path(ctx, "M -130 0 L -130 -140 L -84 -214 L 0 -256 L 84 -214 L 130 -140 L 130 0 Z"); P.ink(ctx, lin(0, -250, 0, 0, (0, (0.86, 0.22, 0.18)), (1, (0.60, 0.10, 0.12))), 9)
    P.line(ctx, [(-146, -136), (-90, -222), (0, -268), (90, -222), (146, -136)], 16, (0.98, 0.96, 0.92), 6)
    D.rrect(ctx, -54, -112, 108, 112, 6); D.fill_stroke(ctx, (0.98, 0.96, 0.92), lw=7); P.line(ctx, [(-46, -104), (46, -6)], 10, (0.75, 0.16, 0.15)); P.line(ctx, [(46, -104), (-46, -6)], 10, (0.75, 0.16, 0.15)); D.rrect(ctx, -26, -190, 52, 44, 6); D.fill_stroke(ctx, (0.25, 0.14, 0.12), lw=6)
    ctx.restore()

COLS = ((0.25, 0.55, 0.92), (0.98, 0.98, 0.96), (0.20, 0.70, 0.55), (0.98, 0.70, 0.18))
def far(c, cars=1.0, k=None):
    with c.plane() as ctx:
        S.shadow(ctx, BARN_X, GY + 6, 170, 22, 0.35); barn(ctx, BARN_X, GY, 0.82)
        for i in range(4):
            q = cars if k is None else k(i); xx = BARN_X + (i + 0.5) * HOP / 4 + 0
            if q > 0.03:
                S.shadow(ctx, xx, GY + 30, 80 * q, 10, 0.4); P.car(ctx, xx, GY + 32 - 60 * (1 - q), 0.405 * q, COLS[i])

def eyes(ctx, left, y=330):
    """Which eye is open (the viewer's own). `left` = the thumb is on the left, which is what the RIGHT eye sees."""
    for x, lid in ((400, 1 if left else 0), (680, 0 if left else 1)):
        P.eye(ctx, x, y, 84, (0, 0.1), (0.30, 0.62, 0.40), 0.4, lid)
        if lid:
            for i in range(-2, 3):
                P.line(ctx, [(x + i * 40, y + 4), (x + i * 52, y + 34)], 8)

N1 = Actor("noodle", [(None, dict(x=790, y=1470, s=1.15, mood="happy", pose=((-150, -70), (40, 60)), look=(-0.9, -0.5))), (("claim", "thumb"), dict(mood="smug", look=(-0.6, -0.9)))])
def s_claim(c, t):
    scene(c); far(c)
    with c.plane() as ctx:
        k = c.on("claim", 0.05); P.say(ctx, "? yards", BARN_X, 800, k, 74, YELLOW, 0.05 * math.sin(t * 5)); N1.draw(c, t); ctx.rectangle(400, 1100, 150, 214); ctx.clip(); P.thumb(ctx, 476, 1190, 0.16, GOLD)
def pov(c, t, x, left, extra=None):
    scene(c); far(c)
    with c.plane() as ctx:
        P.thumb(ctx, x + 6 * math.sin(t * 1.7), 850 + 5 * math.sin(t * 2.1), 1.0)
        if extra:
            extra(ctx)
    ctx = c.ctx; ctx.save(); ctx.translate(0, 0); eyes(ctx, left); ctx.restore()
def s_cover(c, t):
    k = ease_out(prog(t, c.w("cover", "cover") - 0.15, c.w("cover", "cover") + 0.35)); shut = t > c.w("cover", "shut") - 0.1
    scene(c); far(c)
    with c.plane() as ctx:
        P.thumb(ctx, lerp(760, BARN_X, k) + 6 * math.sin(t * 1.7), 850 + 700 * (1 - ease_out(prog(t, c.t0, c.t0 + 0.6))), 1.0)
    for x, lid in ((400, 1 if shut else 0), (680, 0)):
        P.eye(c.ctx, x, 330, 84, (0, 0.1), (0.30, 0.62, 0.40), 0.4, lid)
        if lid:
            for i in range(-2, 3):
                P.line(c.ctx, [(x + i * 40, 334), (x + i * 52, 364)], 8)
def s_switch(c, t):
    h = c.w("switch", "switch"); pov(c, t, BARN_X if t < h + 0.12 else BARN_X + HOP, t < h + 0.12)
def s_jump(c, t):
    fl = int((t - c.t0) / 0.42) % 2 == 0; x = BARN_X + (HOP if fl else 0)
    def ex(ctx):
        S.arrow(ctx, BARN_X, 700, BARN_X + HOP, 700, ease_out(prog(t, c.t0, c.t0 + 0.3)), 44, YELLOW)
    pov(c, t, x, not fl, ex)
def s_cars(c, t):
    a = c.w("cars", "four"); scene(c); far(c, k=lambda i: ease_out_back(prog(t, a + i * 0.11, a + i * 0.11 + 0.28)) if t < a + 0.8 else 1)
    with c.plane() as ctx:
        S.arrow(ctx, BARN_X, 780, BARN_X + HOP, 780, 1, 40, YELLOW); P.say(ctx, "the jump", BARN_X + HOP / 2, 660, 1, 60)
        for i in range(4):
            k = c.on("cars", "four", 0.11 * i); P.shout(ctx, str(i + 1), BARN_X + (i + 0.5) * HOP / 4, GY + 100, k, 84)
        P.say(ctx, "about 20 yards", 580, 1360, c.on("cars", "twenty"), 80, YELLOW)

P6 = Actor("pip", [(None, dict(x=250, y=1470, s=1.25, mood="smug", pose="up", look=(0.4, -0.7)))])
def s_ten(c, t):
    scene(c); k = c.on("ten", "ten")
    with c.plane() as ctx:
        S.shadow(ctx, 780, 1150, 200, 26, 0.35); barn(ctx, 780, 1140, 1.1); P6.draw(c, t); D.rrect(ctx, 90, 330, 900, 230, 44); D.fill_stroke(ctx, WHITE, lw=11)
        D.eq(ctx, r"\mathrm{distance} \approx 10 \times \mathrm{jump}", 540, 445, 88, INK); q = c.on("ten", "two")
        if q > 0.05:
            ctx.save(); ctx.translate(780, 740); ctx.scale(q, q); D.label(ctx, "200 yards", 0, 0, size=100, bg=YELLOW); ctx.restore()
def s_why(c, t):
    """Top view: eye gap and arm against jump and distance, two similar triangles that cross at the thumb."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.26, 0.36)), (1, (0.05, 0.12, 0.24)))); ctx.fill()
    with c.plane() as ctx:
        for i in range(-6, 24):
            P.line(ctx, [(-200, i * 90), (1300, i * 90)], 2, (1, 1, 1, 0.08)); P.line(ctx, [(i * 90, -200), (i * 90, 2200)], 2, (1, 1, 1, 0.08))
        ey, ty, by = 1390, 1010, 330; g = 62; r = (ty - by) / (ey - ty); k = ease_out(prog(t, c.t0, c.t0 + 0.6))
        for sd, col in ((-1, YELLOW), (1, (0.45, 0.97, 0.90))):
            x0 = 540 + sd * g; x1 = 540 - sd * g * r; P.line(ctx, [(x0, ey), (lerp(x0, x1, k), lerp(ey, by, k))], 10, col)
            P.eye(ctx, x0 + sd * 8, ey + 20, 42, (0, -0.8), (0.30, 0.62, 0.40), 0.42)
        P.oval(ctx, 540, ty, 34, 34, P.SKIN, 9); P.say(ctx, "thumb", 720, ty, 1, 54); barn(ctx, 540 - g * r, by + 40, 0.62)
        a = c.on("why", "arm"); S.arrow(ctx, 330, ey, 330, ty, min(1, a), 26, YELLOW); P.say(ctx, "arm: 10", 200, 1200, a, 60, YELLOW); P.say(ctx, "eye gap: 1", 760, 1290, c.on("why", "eye"), 60, (0.60, 0.98, 0.92))
N8 = Actor("noodle", [(None, dict(x=540, y=1490, s=1.6, mood="deadpan", pose=((-60, -10), (60, -10)), look=(0, 0))), (("loop", "isn't"), dict(look=(0.8, 0.3), mood="worried"))])
def s_loop(c, t):
    scene(c); far(c)
    with c.plane() as ctx:
        N8.draw(c, t)
        for sd in (-1, 1):
            P.say(ctx, "arm", 540 + sd * 360, 1090, c.on("loop", 0.1 + 0.1 * (sd > 0)), 54, YELLOW)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1040), (1.08, 520, 1060))),
    Shot(("cover", -0.08), s_cover, ((1.0, 540, 1000), (1.0, 540, 1000)), "iris"),
    Shot(("switch", -0.06), s_switch, ((1.0, 540, 1000), (1.0, 540, 1000))),
    Shot(("jump", -0.06), s_jump, ((1.0, 540, 1000), (1.0, 540, 1000))),
    Shot(("cars", -0.08), s_cars, ((1.1, 560, 1000), (1.2, 570, 1010)), "zoom"),
    Shot(("ten", -0.08), s_ten, ((1.0, 540, 960), (1.03, 540, 960)), "left"),
    Shot(("why", -0.08), s_why, ((1.05, 540, 930), (1.0, 540, 930)), "down"),
    Shot(("loop", -0.06), s_loop, ((1.0, 540, 1080), (1.1, 540, 1130))),
], cap_y=1590, shakes=[(("switch", "switch", 0.12), 0.3, 12)], beats=[("claim", "thumb"), ("cover", "shut"), ("cover", "cover"), ("cars", "four"), ("cars", "twenty"), ("ten", "ten"), ("ten", "two"), ("why", "arm"), ("why", "eye")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
