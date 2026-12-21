"""BO-129 (Fri Apr 2 2027): why pasta water boils over and plain water doesn't.

Claim: starch (and protein) washed out of the pasta coats the steam bubbles, so they stack into a foam that climbs the pot instead
of popping. A wooden spoon across the top bursts the bubbles that touch it, but only until the spoon itself heats up.
Sources: CQUniversity, "Can a wooden spoon really stop a pot from boiling over?"; H. McGee, On Food and Cooking (starch, foams).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-129", hook="ONE OF THESE POTS\nIS A *TRAP*", hook_out=2.4, hook_y=250, bpm=116, peak="pile", clean_audio=True,
            next_tease="How can you walk through a postcard?")
SCRIPT = [
    ("pip", "Two pots, same stove. Only one is about to ruin your evening.", {"id": "claim"}),
    ("noodle", "It's the noodles! No relation.", {"id": "hate"}),
    ("pip", "In plain water, a bubble reaches the top and pops.", {"id": "plain"}),
    ("pip", "But pasta sheds starch, and starch wraps every bubble in a stretchy skin.", {"id": "skin"}),
    ("noodle", "So they stop popping?", {"id": "ask"}),
    ("pip", "They pile up. And the steam keeps pushing more from below.", {"id": "pile"}),
    ("noodle", "Abort! Abort!", {"id": "panic"}),
    ("pip", "Lay a wooden spoon across the top.", {"id": "spoon"}),
    ("noodle", "Come on. That's a kitchen myth!", {"id": "myth"}),
    ("pip", "It works! It bursts the bubbles that touch it, until the spoon gets hot too.", {"id": "works"}),
    ("noodle", "And then what?", {"id": "then"}),
    ("pip", "Then you turn down the heat. Less steam, less foam.", {"id": "heat"}),
    ("noodle", "Easy. I'll just look away for one second.", {"id": "loop"}),
]
SFX = [("hate", "pop"), ("plain", "whoosh", -0.1), ("skin", "whoosh", -0.1), ("ask", "pop"), ("pile", "whoosh", -0.1), ("panic", "ding_hi", 0.1), ("spoon", "pop", 0.6),
       ("myth", "pop"), ("works", "ding", 0.2), ("heat", "pop", 0.4), ("loop", "pop")]
FIRE = (1.0, 0.50, 0.10)
_r = S.rng(3)
_FOAM = [(_r.uniform(-1, 1), _r.random(), _r.uniform(17, 44), _r.uniform(0, TAU)) for _ in range(230)]
_FOAM.sort(key=lambda b: b[1])
_BUB = [(_r.uniform(-0.88, 0.88), _r.random(), _r.uniform(8, 20)) for _ in range(34)]


def bubble(ctx, x, y, r, skin=0.0, a=1.0):
    """Steam bubble; `skin` = 0..1 starch coat (a thick cream rim)."""
    if r < 1:
        return
    ctx.arc(x, y, r, 0, TAU); ctx.set_source_rgba(*(1, 0.99, 0.93), (0.22 + 0.5 * skin) * a); ctx.fill_preserve()
    ctx.set_source_rgba(*((1, 1, 1) if skin < 0.5 else (0.86, 0.74, 0.50)), a); ctx.set_line_width(2.5 + 0.09 * r + 0.13 * r * skin); ctx.stroke()
    ctx.arc(x - r * 0.35, y - r * 0.38, r * 0.17, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()


def flame(ctx, x, y, w, t, k=1.0):
    for i in range(11):
        xx = x + (i - 5) * w / 11; h = (54 + 15 * math.sin(t * 17 + i * 1.9)) * k
        for q, col in ((1.0, (0.15, 0.45, 1.0)), (0.55, (0.70, 0.90, 1.0))):
            ctx.move_to(xx - 15 * q, y); ctx.curve_to(xx - 18 * q, y - h * 0.5 * q, xx - 3, y - h * 0.7 * q, xx, y - h * q); ctx.curve_to(xx + 3, y - h * 0.7 * q, xx + 18 * q, y - h * 0.5 * q, xx + 15 * q, y); ctx.close_path()
            ctx.set_source_rgba(*col, 0.92); ctx.fill()


def _strands(ctx, w, t, n=11):
    for i in range(n):
        x = -w * 0.82 + i * w * 1.64 / (n - 1); ctx.move_to(x, -24)
        ctx.curve_to(x + 40 * math.sin(t * 2 + i), -110, x - 60 * math.sin(t * 1.7 + i * 2), -190, x + 46 * math.sin(t * 2.2 + i * 1.3), -262 - 20 * (i % 3))
        ctx.set_source_rgb(0.80, 0.58, 0.18); ctx.set_line_width(21); ctx.set_line_cap(1); ctx.stroke_preserve(); ctx.set_source_rgb(1.0, 0.85, 0.42); ctx.set_line_width(13); ctx.stroke()


def pot(ctx, x, y, s, t, pasta=False, foam=0.0, fire=1.0):
    """Glass pot 480 wide, 420 tall, bottom centre at (x, y). foam: 0..1 fills to the rim, > 1 runs over."""
    w, h = 240, 420
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -270, 58, 540, 38, 14); D.fill_stroke(ctx, (0.20, 0.21, 0.26), lw=6)
    if fire > 0.02:
        S.glow(ctx, 0, 40, 330, (0.3, 0.55, 1.0), 0.35 * fire); flame(ctx, 0, 60, 400, t, fire)
    for sd in (-1, 1):                                                     # handles
        ctx.move_to(sd * w, -300); ctx.curve_to(sd * (w + 92), -310, sd * (w + 92), -210, sd * w, -222); ctx.set_source_rgb(*INK); ctx.set_line_width(42); ctx.stroke_preserve(); ctx.set_source_rgb(0.25, 0.27, 0.33); ctx.set_line_width(27); ctx.stroke()
    def glass():
        ctx.move_to(-w, -h); ctx.line_to(-w, -46); ctx.curve_to(-w, -10, -w + 20, 0, -w + 50, 0); ctx.line_to(w - 50, 0); ctx.curve_to(w - 20, 0, w, -10, w, -46); ctx.line_to(w, -h)
    glass(); ctx.close_path(); ctx.set_source_rgba(0.85, 0.95, 1, 0.28); ctx.fill()
    ctx.save(); glass(); ctx.line_to(w, -1200); ctx.line_to(-w, -1200); ctx.close_path(); ctx.clip()
    top = -262
    ctx.move_to(-w, 0); ctx.line_to(-w, top)
    for xx in range(-w, w + 20, 16):
        ctx.line_to(xx, top + 7 * math.sin(xx / 28 + t * 9) + 4 * math.sin(xx / 13 - t * 13))
    ctx.line_to(w, 0); ctx.close_path()
    ctx.set_source(lin(0, top, 0, 0, (0, (0.95, 0.90, 0.70) if pasta else (0.60, 0.87, 1.0), 0.94), (1, (0.86, 0.72, 0.42) if pasta else (0.22, 0.60, 0.92), 0.94))); ctx.fill()
    if pasta:
        _strands(ctx, w, t)
    for bx, ph, r in _BUB:
        u = (ph + t * (0.95 + 0.3 * bx)) % 1; yy = lerp(-18, top, u); rr = r * (0.5 + 0.8 * u) * min(1, fire + 0.2)
        bubble(ctx, bx * w * 0.93, yy, rr, 0.9 if pasta else 0.0, min(1, 8 * u))
        if not pasta and u > 0.93:                                          # it pops: droplets fly
            q = (u - 0.93) / 0.07
            for a in (-2.2, -1.57, -0.9):
                ctx.arc(bx * w * 0.93 + math.cos(a) * 60 * q, top + math.sin(a) * 60 * q, 5 * (1 - q) + 1, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.restore()
    if foam > 0.02:
        lvl = top - 30 - foam * 175                                           # foam surface, dome when it passes the rim
        for bx, k, r, ph in _FOAM:
            bulge = max(0.0, foam - 0.75); yy = lerp(top + 14, lvl - 95 * bulge * (1 - bx * bx) * 2, k ** 0.8); over = yy < -h
            xx = bx * (w - 14) * (1 + (0.16 * min(1, bulge * 2) if over else 0))
            bubble(ctx, xx + 4 * math.sin(t * 5 + ph), yy + 5 * math.sin(t * 4 + ph), r * (0.9 + 0.12 * math.sin(t * 6 + ph)), 1.0)
        for i, (xx, d) in enumerate(((-w - 12, 0.0), (w + 12, 0.3), (-w - 26, 0.6), (w + 28, 0.75))):       # runs down the outside
            L = 420 * clamp((foam - 1.05 - d * 0.5) * 2.2)
            for j in range(int(L // 26)):
                bubble(ctx, xx + 7 * math.sin(j * 2.1 + i), -h + 10 + j * 26, 25 - 0.4 * j + 4 * math.sin(j + t * 5), 1.0)
    glass(); ctx.set_source_rgba(*INK, 0.95); ctx.set_line_width(13); ctx.stroke(); glass(); ctx.set_source_rgba(0.88, 0.96, 1, 0.95); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-w + 24, -h + 26, 16, 290); ctx.set_source_rgba(1, 1, 1, 0.42); ctx.fill(); ctx.rectangle(-w + 50, -h + 26, 7, 220); ctx.fill()
    ctx.restore()


def steam(ctx, x, y, t, k=1.0, n=7):
    for i in range(n):
        u = (t * 0.33 + i / n) % 1; S.glow(ctx, x + 70 * math.sin(i * 2.4 + u * 4), y - 420 * u, 60 + 130 * u, WHITE, 0.34 * k * math.sin(math.pi * u))


def spoon(ctx, x, y, s=1.0, rot=0.0, hot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-420, -17); ctx.line_to(200, -20); ctx.curve_to(250, -66, 400, -66, 410, 0); ctx.curve_to(400, 66, 250, 66, 200, 20); ctx.line_to(-420, 17); ctx.curve_to(-440, 10, -440, -10, -420, -17); ctx.close_path()
    a = tuple(lerp(p, q, hot) for p, q in zip((0.88, 0.62, 0.34), (1.0, 0.42, 0.16)))
    ctx.set_source(lin(0, -50, 0, 50, (0, [min(1, k + 0.1) for k in a]), (1, [k * 0.72 for k in a]))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(312, 0); ctx.scale(66, 32); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(0.35, 0.17, 0.06, 0.4); ctx.fill()
    for yy in (-6, 5):
        ctx.move_to(-400, yy); ctx.line_to(190, yy + 2); ctx.set_source_rgba(0.4, 0.2, 0.08, 0.4); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ shots
P1 = Actor("pip", [(None, dict(x=540, y=1600, s=0.92, mood="deadpan", pose="shrug", look=(0, -0.3))), (("claim", "only"), dict(pose="point_r", mood="smug", look=(0.8, -0.5)))])
def s_claim(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 250, 1330, 0.92, t); pot(ctx, 830, 1330, 0.92, t, pasta=True, foam=lerp(0.15, 0.95, prog(t, 0, c.t1)))
        steam(ctx, 250, 930, t); P1.draw(c, t)

N2 = Actor("noodle", [(None, dict(x=330, y=1580, s=1.05, mood="shocked", pose="point_r", look=(0.9, -0.3))), (("hate", "no"), dict(mood="smug", pose="hips", look=(0, 0), rot=-0.05))])
def s_hate(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 800, 1400, 1.12, t, pasta=True, foam=lerp(0.8, 1.0, c.u)); N2.draw(c, t)

def surface(c, t, starch, names=()):
    """Extreme close-up of the water's top edge: bubbles arrive; plain ones pop, coated ones stay and stack."""
    Z.kitchen(c, blur=22)
    with c.plane() as ctx:
        top = 1040; a, b = (((0.97, 0.92, 0.74), (0.84, 0.68, 0.38)) if starch else ((0.62, 0.89, 1.0), (0.15, 0.52, 0.88)))
        ctx.move_to(-300, 2300); ctx.line_to(-300, top)
        for x in range(-300, 1420, 20):
            ctx.line_to(x, top + 13 * math.sin(x / 90 + t * 5) + 6 * math.sin(x / 37 - t * 8))
        ctx.line_to(1420, 2300); ctx.close_path(); ctx.set_source(lin(0, top, 0, 2000, (0, a, 0.96), (1, b, 1))); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(9); ctx.stroke()
        for i in range(9):
            u = (t * 0.62 + i * 0.381) % 1; x = 60 + (i * 379) % 980; r = 62 + (i * 37) % 48; y = lerp(1900, top - r * 0.5, min(1, u / 0.86)); q = clamp((u - 0.86) / 0.14)
            if q <= 0 or starch:
                bubble(ctx, x, y - (60 * q if starch else 0), r * (0.6 + 0.4 * min(1, u / 0.7)), 1.0 if starch else 0.0, 1 - (q if starch else 0))
            else:                                                           # burst: ring of droplets and a little splash
                for j in range(9):
                    an = -math.pi * (j + 0.5) / 9; ctx.arc(x + math.cos(an) * (r + 130 * q), y + math.sin(an) * (r + 130 * q) + 60 * q * q, 11 * (1 - q) + 1, 0, TAU); ctx.set_source_rgba(0.85, 0.97, 1, 1 - q); ctx.fill()
        if starch:                                                          # stretchy strands drift by, then the first bubbles pile
            k = prog(t, c.w("skin", "wraps"), c.t1 + 0.3)
            for i in range(14):
                q = ease_out_back(prog(k, i / 18, i / 18 + 0.2)); row = 0 if i < 8 else 1
                bubble(ctx, (60 + i * 140 if row == 0 else 130 + (i - 8) * 150), top - 40 - row * 118 + 5 * math.sin(t * 4 + i), 76 * q, 1.0)
            for i in range(26):
                x = (i * 173 + t * 60) % 1300 - 100; y = 1180 + (i * 97) % 640
                ctx.move_to(x, y); ctx.curve_to(x + 16, y - 22, x + 34, y + 22, x + 52, y); ctx.set_source_rgba(1, 1, 0.94, 0.9); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()

def s_plain(c, t):
    surface(c, t, False)
def s_skin(c, t):
    surface(c, t, True)
    with c.plane() as ctx:
        S.tag(ctx, "starch", 270, 560, 330, 860, c.on("skin", "starch"), size=62, bg=(1, 0.93, 0.70))

N5 = Actor("noodle", [(None, dict(x=400, y=1590, s=1.15, mood="worried", pose="chin", look=(0.8, -0.4)))])
def s_ask(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 860, 1360, 1.0, t, pasta=True, foam=0.95); N5.draw(c, t)

def s_pile(c, t):
    Z.kitchen(c, blur=12)
    k = lerp(0.25, 1.45, ease(c.u))
    with c.plane() as ctx:
        pot(ctx, 540, 1360, 1.6, t, pasta=True, foam=k)
        kk = c.on("pile", "steam")
        for i, x in enumerate((300, 540, 780)):
            S.arrow(ctx, x, 1300, x, 1010 - 14 * math.sin(t * 8 + i), kk, 44, FIRE)

N7 = Actor("noodle", [(None, dict(x=300, y=1590, s=1.1, mood="shocked", pose="up", look=(0.8, -0.3), rot=-0.08)), (("panic", 0.55), dict(rot=0.08))])
def s_panic(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 800, 1400, 1.15, t, pasta=True, foam=lerp(1.5, 2.0, c.u)); N7.draw(c, t)

def topview(c, t, y, foam, hot=0.0, pops=False):
    Z.kitchen(c, blur=12)
    with c.plane() as ctx:
        pot(ctx, 540, 1390, 1.45, t, pasta=True, foam=foam)
        rim = 1390 - 420 * 1.45
        spoon(ctx, 560, rim - 14 + y, 1.12, -0.03, hot)
        if pops:
            for i in range(10):                                              # bubbles touching the wood burst
                u = (t * 1.5 + i * 0.1) % 1; x = 230 + (i * 211) % 640; k = 1 - hot
                for j in range(6):
                    a = -math.pi * (j + 0.5) / 6; ctx.arc(x + math.cos(a) * 110 * u, rim - 30 + math.sin(a) * 110 * u, 9 * (1 - u) + 1, 0, TAU); ctx.set_source_rgba(1, 1, 1, k * (1 - u)); ctx.fill()

def s_spoon(c, t):
    k = prog(t, c.w("spoon", "spoon") - 0.25, c.w("spoon", "spoon") + 0.1); topview(c, t, -900 * (1 - k * k), lerp(1.35, 0.98, prog(t, c.w("spoon", "across"), c.t1)), 0, k >= 1)

N9 = Actor("noodle", [(None, dict(x=500, y=1650, s=1.55, mood="smug", pose="hips", look=(0.3, 0))), (("myth", "myth"), dict(pose="shrug", rot=-0.05))])
def s_myth(c, t):
    Z.kitchen(c, blur=14)
    with c.plane():
        N9.draw(c, t)

def s_works(c, t):
    hot = ease(prog(t, c.w("works", "until"), c.w("works", "hot") + 0.3)); topview(c, t, 0, lerp(0.92, 1.5, prog(t, c.w("works", "until"), c.t1 + 0.4)), hot, True)
    with c.plane() as ctx:
        S.tag(ctx, "hot spoon", 250, 430, 330, 760, c.on("works", "hot"), size=58, bg=(1, 0.72, 0.45))

N11 = Actor("noodle", [(None, dict(x=270, y=1590, s=1.0, mood="worried", pose="up", look=(0.8, -0.2)))])
P12 = Actor("pip", [(None, dict(x=290, y=1600, s=1.1, mood="deadpan", pose="hips", look=(0.6, 0))), (("heat", "turn"), dict(pose="point_r", look=(0.8, 0.2))), (("heat", "less"), dict(pose="shrug", mood="smug", look=(0, 0)))])
def s_then(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 800, 1390, 1.1, t, pasta=True, foam=1.7); N11.draw(c, t)
def s_heat(c, t):
    Z.kitchen(c)
    k = ease(prog(t, c.w("heat", "turn"), c.w("heat", "heat") + 0.3))
    with c.plane() as ctx:
        pot(ctx, 790, 1390, 1.12, t, pasta=True, foam=lerp(1.6, 0.12, k), fire=lerp(1, 0.35, k)); P12.draw(c, t)

N13 = Actor("noodle", [(None, dict(x=540, y=1600, s=0.95, mood="happy", pose="hips", look=(-0.2, 0))), (("loop", "away"), dict(mood="smug", pose="shrug", look=(-1, 0), rot=-0.05)), (("loop", "one"), dict(pose="chin"))])
def s_loop(c, t):
    Z.kitchen(c)
    with c.plane() as ctx:
        pot(ctx, 250, 1330, 0.92, t); pot(ctx, 830, 1330, 0.92, t, pasta=True, foam=lerp(0.1, 1.9, prog(t, c.w("loop", "look"), B.end_t(c.tl) + 1.4))); steam(ctx, 250, 930, t); N13.draw(c, t)


STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1090), (1.10, 580, 1130))),
    Shot(("hate", -0.1), s_hate, ((1.0, 540, 1090), (1.16, 480, 1180)), "left"),
    Shot(("plain", -0.1), s_plain, ((0.92, 540, 1020), (1.08, 540, 1040)), "zoom"),
    Shot(("skin", -0.05), s_skin, ((1.08, 540, 1040), (0.94, 540, 960)), "cut"),
    Shot(("ask", -0.08), s_ask, ((1.05, 560, 1130), (1.14, 520, 1160)), "right"),
    Shot(("pile", -0.08), s_pile, ((1.18, 540, 1160), (0.88, 540, 930)), "iris"),
    Shot(("panic", -0.06), s_panic, ((1.12, 520, 1130), (1.0, 540, 1090)), "cut"),
    Shot(("spoon", -0.08), s_spoon, ((0.92, 540, 980), (1.12, 540, 960)), "down"),
    Shot(("myth", -0.08), s_myth, ((0.98, 520, 1130), (1.10, 510, 1200)), "cut"),
    Shot(("works", -0.08), s_works, ((1.10, 540, 960), (0.98, 540, 1000)), "up"),
    Shot(("then", -0.06), s_then, ((1.0, 540, 1100), (1.08, 480, 1150)), "cut"),
    Shot(("heat", -0.08), s_heat, ((1.06, 540, 1120), (1.0, 560, 1110)), "left"),
    Shot(("loop", -0.08), s_loop, ((1.10, 540, 1130), (1.0, 540, 1090)), "right"),
], cap_y=1540, shakes=[("panic", 0.6, 15), (("spoon", "spoon", 0.1), 0.3, 12)],
   beats=[("claim", "only"), ("plain", "pops"), ("skin", "starch"), ("skin", "wraps"), ("pile", "steam"), ("spoon", "spoon"), ("works", "bubbles"), ("works", "until"), ("works", "hot"), ("heat", "turn"), ("loop", "look")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
