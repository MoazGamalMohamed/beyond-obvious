"""BO-143 (Fri Apr 16 2027): honeycomb cells start as circles.

Claim: one study found that fresh honeybee cells are round, and become hexagons as worker bees heat the wax to about 45 C (113 F) until it
softens and is pulled flat where cells meet. How much credit goes to the bees is still argued. Hexagons fill a sheet with no gaps and
use the least wall for equal cells (the honeycomb conjecture, proved in 1999).
Sources: B. Karihaloo, K. Zhang & J. Wang, "Honeybee combs: how the circular cells transform into rounded hexagons", J. R. Soc.
Interface 10, 20130299 (2013) + Cardiff University news (read); T. Hales, "The honeycomb conjecture", Discrete Comput. Geom. 25, 1 (2001).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-143", hook="BEES DON'T DRAW\n*HEXAGONS*", hook_out=2.2, hook_y=250, bpm=118, peak="round", clean_audio=True,
            next_tease="The money is yours. If you can pick it up.")
SCRIPT = [
    ("noodle", "Perfect hexagons! Bees are math geniuses!", {"id": "claim"}),
    ("pip", "Are they? One study looked at brand new cells.", {"id": "fact"}),
    ("pip", "They're round.", {"id": "round"}),
    ("noodle", "Circles?!", {"id": "what"}),
    ("pip", "Then bees heat the wax with their own bodies, until it goes soft.", {"id": "heat"}),
    ("pip", "And where two cells touch, the soft wall pulls flat.", {"id": "flat"}),
    ("pip", "Do that on every side, and circles turn into hexagons.", {"id": "hex"}),
    ("noodle", "Like bubbles in a sink!", {"id": "bubble"}),
    ("pip", "Kind of. And hexagons leave no gaps, and need the least wax.", {"id": "gap"}),
    ("noodle", "So who gets the credit? Bees, or physics?", {"id": "who"}),
    ("pip", "Scientists still argue.", {"id": "argue"}),
    ("noodle", "The one with the stinger. It's always the bee.", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("fact", "whoosh", -0.1), ("round", "ding_hi", 0.1), ("what", "pop"), ("heat", "whoosh", -0.1), ("flat", "pop"), ("hex", "ding", 0.6), ("bubble", "whoosh", -0.1), ("gap", "whoosh", -0.1), ("who", "pop"), ("argue", "pop"), ("loop", "pop")]
R = 150                                                       # cell pitch: centre to flat side


def cell(ctx, x, y, r, k):
    """Path of one cell: k = 0 circle, k = 1 (slightly rounded) hexagon, pointy top; r = centre to flat side."""
    ctx.new_path()
    for i in range(72):
        a = i / 72 * TAU; q = ((a + TAU / 12) % (TAU / 6)) - TAU / 12; h = min(1 / math.cos(q), 1.115); rr = r * lerp(1, h, k); ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path()
def centers(r, x0=-300, x1=1400, y0=-300, y1=2300):
    # pointy tops, so flat sides face left and right: hexagon normals sit at 0, 60, 120 ... degrees
    out = []; j = 0; y = y0
    while y < y1:
        x = x0 + (j % 2) * r
        while x < x1:
            out.append((x, y)); x += 2 * r
        y += r * math.sqrt(3); j += 1
    return out
CC = centers(R)
def comb(c, k, hot=0.0, only=None, fill=0.0, dark=((0.62, 0.32, 0.05), (0.32, 0.13, 0.02))):
    """A sheet of wax full of cells; k = 0..1 circle to hexagon (number or function of index)."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (1.0, 0.80, 0.34)), (1, (0.93, 0.56, 0.12)))); ctx.fill()
    with c.plane() as ctx:
        ctx.rectangle(-500, -500, 2200, 3000); w = tuple(lerp(a, b, hot) for a, b in zip((1.0, 0.82, 0.38), (1.0, 0.62, 0.22))); ctx.set_source_rgb(*w); ctx.fill()
        for i, (x, y) in enumerate(CC):
            kk = k(x, y) if callable(k) else k; rr = R * lerp(0.93, 0.945, kk); cell(ctx, x, y + 5, rr, kk); ctx.set_source_rgb(1, 0.93, 0.62); ctx.fill(); cell(ctx, x, y, rr, kk); P.ink(ctx, lin(0, y - R, 0, y + R, (0, dark[1]), (1, dark[0])), 7, (0.50, 0.22, 0.02))
            if fill > 0:
                ctx.save(); cell(ctx, x, y, rr * 0.93, kk); ctx.clip(); hh = 2 * R * 1.2 * fill; ctx.rectangle(x - R * 1.2, y + R * 1.2 - hh, R * 2.4, hh); ctx.set_source(lin(0, y - R, 0, y + R, (0, (1.0, 0.72, 0.15)), (1, (0.92, 0.45, 0.02)))); ctx.fill(); ctx.restore()

def bee(ctx, x, y, s, t, mood=0, flip=False, hot=0.0):
    """Side-on worker bee. mood 1 = smug."""
    ctx.save(); ctx.translate(x, y + 7 * math.sin(t * 9 + x)); ctx.scale(-s if flip else s, s)
    if hot > 0:
        S.glow(ctx, 0, 0, 260, (1.0, 0.45, 0.10), 0.8 * hot)
    f = 0.5 + 0.5 * math.sin(t * 70)
    for q in (-0.5, 0.15):
        ctx.save(); ctx.translate(-6, -62); ctx.rotate(q - 0.5 * f); P.oval(ctx, -20, -76, 42, 84, (0.86, 0.95, 1.0, 0.85), 7); ctx.restore()
    P.path(ctx, "M -150 6 L -196 14 L -150 26 Z"); P.ink(ctx, INK, 4); P.oval(ctx, -50, 6, 112, 70, (1.0, 0.76, 0.16), 9); ctx.save(); P.oval(ctx, -50, 6, 107, 65); ctx.clip()
    for xx in (-130, -76, -22):
        ctx.rectangle(xx, -80, 28, 170); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore(); P.oval(ctx, 70, -4, 64, 60, (1.0, 0.80, 0.26), 9); P.oval(ctx, 88, -14, 22, 27, WHITE, 6); P.oval(ctx, 95, -10, 10, 13, INK, 0)
    P.line(ctx, [(66, -36), (108, -46 + 12 * mood)], 8); P.line(ctx, [(80, 28), (110, 20 if mood else 30)], 7); P.line(ctx, [(60, -60), (80, -104)], 7); P.oval(ctx, 82, -106, 10, 10, INK, 0); P.line(ctx, [(34, -58), (40, -104)], 7); P.oval(ctx, 40, -106, 10, 10, INK, 0)
    for xx in (-90, -40, 10):
        P.line(ctx, [(xx, 66), (xx + 10, 98)], 9)
    ctx.restore()

def garden(c, blur=8):
    Z.field(c, blur=blur, floor=1470, sky=((0.38, 0.78, 0.98), (0.96, 0.98, 0.86)), hills=((0.62, 0.84, 0.44), (0.42, 0.74, 0.34)), ground=((0.52, 0.80, 0.30), (0.22, 0.50, 0.18)), sun=(1250, 300), tag="garden")
def frame(ctx, x, y, s, k=1.0):
    """Wooden hive frame holding a patch of comb."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); D.rrect(ctx, -330, -300, 660, 600, 18); D.fill_stroke(ctx, (0.62, 0.38, 0.20), lw=12); ctx.rectangle(-280, -250, 560, 500); D.fill_stroke(ctx, (1.0, 0.82, 0.38), lw=9); ctx.save(); ctx.rectangle(-276, -246, 552, 492); ctx.clip()
    for (a, b) in centers(47, -290, 340, -260, 320):
        cell(ctx, a, b, 44, k); P.ink(ctx, lin(0, b - 44, 0, b + 44, (0, (0.40, 0.18, 0.02)), (1, (0.95, 0.56, 0.06))), 5, (0.50, 0.22, 0.02))
    ctx.restore(); ctx.restore()

N1 = Actor("noodle", [(None, dict(x=270, y=1530, s=1.2, mood="shocked", pose="up", look=(0.7, -0.6)))])
def s_claim(c, t):
    garden(c)
    with c.plane() as ctx:
        frame(ctx, 620, 830, 1.12); bee(ctx, 850, 1240, 1.25, t, 1, True); bee(ctx, 700, 640, 0.6, t + 1, 0); N1.draw(c, t)
P2 = Actor("pip", [(None, dict(x=280, y=1530, s=1.35, mood="smug", pose="point_r", look=(0.7, -0.4)))])
def s_fact(c, t):
    garden(c, 14); k = ease(prog(t, c.w("fact", "looked") - 0.1, c.w("fact", "new") + 0.2))
    with c.plane() as ctx:
        P2.draw(c, t); x, y = lerp(900, 660, k), lerp(1300, 800, k); P.line(ctx, [(x + 210, y + 210), (x + 370, y + 390)], 60, (0.55, 0.32, 0.18), 10); P.oval(ctx, x, y, 300, 300, (0.80, 0.90, 1.0), 26); ctx.save(); P.oval(ctx, x, y, 280, 280); ctx.clip(); ctx.rectangle(x - 320, y - 320, 640, 640); ctx.set_source_rgb(1.0, 0.82, 0.38); ctx.fill()
        P.shout(ctx, "?", x, y, 1, 300, WHITE); ctx.restore()
def s_round(c, t):
    comb(c, 0.0)
    with c.plane() as ctx:
        P.shout(ctx, "ROUND!", 540, 620, c.on("round", "round"), 210, YELLOW, -0.04)
N4 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.85, mood="shocked", pose="up", look=(0, 0)))])
def s_what(c, t):
    comb(c, 0.0)
    with c.plane():
        N4.draw(c, t)
def s_heat(c, t):
    q = ease(prog(t, c.w("heat", "heat"), c.w("heat", "soft"))); comb(c, 0.0, q)
    with c.plane() as ctx:
        for x, y, f in ((330, 520, False), (760, 860, True), (380, 1200, False)):
            bee(ctx, x, y, 1.35, t, 0, f, q)
        P.say(ctx, "about 113°F", 760, 480, c.on("heat", "bodies"), 78, YELLOW); P.say(ctx, "soft wax", 740, 1270, c.on("heat", "soft"), 78)
def s_flat(c, t):
    """Two neighbours: the wall between them goes from a pinch to a straight line."""
    k = ease(prog(t, c.w("flat", "touch"), c.w("flat", "flat") + 0.25)); ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (1.0, 0.72, 0.28)), (1, (0.95, 0.55, 0.14)))); ctx.fill(); r = 330
    with c.plane() as ctx:
        for sd in (-1, 1):
            for dx, dy in ((0, 0), (sd * 1, -math.sqrt(3)), (sd * 1, math.sqrt(3)), (-sd, -math.sqrt(3)), (-sd, math.sqrt(3))):
                x, y = 540 + sd * r + dx * r, 850 + dy * r; cell(ctx, x, y, r * 0.93, k); P.ink(ctx, lin(0, y - r, 0, y + r, (0, (0.32, 0.13, 0.02)), (1, (0.70, 0.36, 0.05))), 12, (0.50, 0.22, 0.02))
        for sd in (-1, 1):
            S.arrow(ctx, 540, 850 + sd * 40, 540, 850 + sd * 230, min(1, c.on("flat", "pulls")), 34, YELLOW)
        P.say(ctx, "flat wall", 540, 480, c.on("flat", "flat"), 88, YELLOW)
def s_hex(c, t):
    a, b = c.w("hex", "every") - 0.2, c.w("hex", "hexagons") + 0.1; comb(c, lambda x, y: ease(prog(t, a + (math.hypot(x - 540, y - 860) / 1300) * (b - a) * 0.8, a + (math.hypot(x - 540, y - 860) / 1300) * (b - a) * 0.8 + 0.5)), 0.6)
def s_bubble(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.36, 0.74, 0.92)), (1, (0.12, 0.42, 0.70)))); ctx.fill()
    with c.plane() as ctx:
        for x, y in CC:
            w = 5 * math.sin(t * 2 + x * 0.01 + y * 0.02); cell(ctx, x + w, y, R * 0.965, 0.85); ctx.set_source(lin(x - R, y - R, x + R, y + R, (0, (1, 0.80, 0.95), 0.65), (0.5, (0.70, 0.95, 1.0), 0.35), (1, (0.75, 0.85, 1.0), 0.65))); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(9); ctx.stroke(); P.oval(ctx, x + w - 52, y - 58, 26, 15, (1, 1, 1, 0.9), 0, -0.6)
    with c.plane():
        N8.draw(c, t)
N8 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.5, mood="happy", pose="up", look=(0, -0.5)))])
def s_gap(c, t):
    """Same cell area: circles leave gaps (9%), hexagons leave none."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.30, 0.14, 0.34)), (1, (0.12, 0.05, 0.18)))); ctx.fill(); b = c.on("gap", "gaps"); r = 92
    with c.plane() as ctx:
        for y0, k, nm in ((500, 0.0, "circles"), (1090, 1.0, "hexagons")):
            ctx.save(); D.rrect(ctx, 110, y0 - 230, 860, 460, 30); ctx.clip(); ctx.rectangle(0, y0 - 300, 1100, 700); ctx.set_source_rgb(*((0.95, 0.22, 0.25) if k == 0 else (1, 0.82, 0.38))); ctx.fill()
            for x, y in centers(r, 60, 1160, y0 - 320, y0 + 330):
                cell(ctx, x, y, r * (0.985 if k == 0 else 0.95), k); ctx.set_source_rgb(*((1.0, 0.74, 0.24) if k == 0 else (0.98, 0.62, 0.10))); ctx.fill()
            ctx.restore(); D.rrect(ctx, 110, y0 - 230, 860, 460, 30); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke(); P.say(ctx, nm, 270, y0 - 236, 1, 56)
        P.say(ctx, "gaps", 780, 500, c.on("gap", "leave"), 84, (1, 0.72, 0.70)); P.say(ctx, "no gaps, least wax", 640, 1090, c.on("gap", "least"), 78, YELLOW)
N10 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.3, mood="worried", pose="shrug", look=(-0.8, -0.2))), (("who", "physics"), dict(look=(0.8, -0.2)))])
def s_who(c, t):
    garden(c)
    with c.plane() as ctx:
        N10.draw(c, t); a, b = c.on("who", "bees"), c.on("who", "physics")
        for x, k, nm in ((270, a, "bees"), (810, b, "physics")):
            if k > 0.05:
                ctx.save(); ctx.translate(x, 780); ctx.scale(k, k); D.rrect(ctx, -200, -250, 400, 500, 30); D.fill_stroke(ctx, WHITE, lw=11)
                if nm == "bees":
                    bee(ctx, 20, -20, 0.95, t, 1)
                else:
                    P.path(ctx, "M 0 -170 C 90 -60 100 0 100 40 C 100 110 40 140 0 140 C -40 140 -100 110 -100 40 C -100 0 -90 -60 0 -170 Z"); P.ink(ctx, lin(0, -170, 0, 140, (0, (1.0, 0.85, 0.40)), (1, (0.98, 0.50, 0.05))), 10); P.oval(ctx, -34, 50, 20, 36, (1, 1, 1, 0.7), 0, 0.3)
                D.label(ctx, nm, 0, 200, size=62, bg=YELLOW); ctx.restore()
P11 = Actor("pip", [(None, dict(x=540, y=1530, s=1.9, mood="deadpan", pose="shrug", look=(0, 0)))])
def s_argue(c, t):
    garden(c, 14)
    with c.plane():
        P11.draw(c, t)
N12 = Actor("noodle", [(None, dict(x=300, y=1530, s=1.3, mood="worried", pose="hips", look=(0.8, -0.5))), (("loop", "always"), dict(mood="happy", pose="up"))])
def s_loop(c, t):
    garden(c)
    with c.plane() as ctx:
        frame(ctx, 620, 830, 1.12) ; bee(ctx, lerp(1100, 700, ease_out(prog(t, c.t0, c.t0 + 0.7))), 1130, 1.6, t, 1, True); N12.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1040), (1.1, 560, 1060))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1020), (1.08, 580, 960)), "left"),
    Shot(("round", -0.06), s_round, ((1.25, 540, 900), (1.0, 540, 900)), "zoom"),
    Shot(("what", -0.06), s_what, ((1.0, 540, 1000), (1.08, 540, 1060))),
    Shot(("heat", -0.08), s_heat, ((1.0, 540, 900), (1.06, 540, 900)), "up"),
    Shot(("flat", -0.08), s_flat, ((1.0, 540, 900), (1.1, 540, 880)), "zoom"),
    Shot(("hex", -0.06), s_hex, ((1.3, 540, 880), (0.95, 540, 900))),
    Shot(("bubble", -0.08), s_bubble, ((1.0, 540, 1000), (1.06, 540, 1030)), "iris"),
    Shot(("gap", -0.08), s_gap, ((1.0, 540, 880), (1.0, 540, 880)), "down"),
    Shot(("who", -0.08), s_who, ((1.0, 540, 1020), (1.05, 540, 1020)), "left"),
    Shot(("argue", -0.06), s_argue, ((1.0, 540, 1080), (1.08, 540, 1120))),
    Shot(("loop", -0.08), s_loop, ((1.1, 560, 1060), (1.0, 540, 1040)), "right"),
], cap_y=1670, shakes=[(("round", "round"), 0.35, 14)], beats=[("claim", "bees"), ("fact", "looked"), ("fact", "new"), ("round", "round"), ("heat", "bodies"), ("heat", "soft"), ("flat", "touch"), ("flat", "pulls"), ("hex", "every"), ("hex", "circles"), ("gap", "leave"), ("gap", "least"), ("who", "bees"), ("who", "physics"), ("loop", "always")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
