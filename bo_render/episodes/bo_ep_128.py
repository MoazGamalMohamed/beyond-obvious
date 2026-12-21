"""BO-128 (Thu Apr 1 2027): the "sweat" on a cold can is warming the drink.

Claim: the water beading on a cold can comes from the air, not the can, and as it condenses it gives its heat to the can.
Numbers: a film averaging about 0.1 mm on a 12 oz can can warm the drink by up to about 4.9 C (8.8 F) if all the latent heat
goes in; in hot, humid air (35 C, above ~60% humidity) condensation brings more heat than the dry air does.
Sources: Durran & Frierson, "Condensation, atmospheric motion, and cold beer", Physics Today 66(4), 74 (2013).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-128", hook="YOUR COLD CAN\nIS *CRYING*", hook_out=2.1, hook_y=235, bpm=112, peak="slam", clean_audio=True,
            next_tease="Why does pasta water boil over, but plain water doesn't?")

SCRIPT = [
    ("noodle", "My can is leaking! I haven't even opened it!", {"id": "claim"}),
    ("pip", "That water was never inside the can.", {"id": "fact"}),
    ("pip", "It came out of the air. Summer air is full of water you can't see.", {"id": "air"}),
    ("pip", "It hits something cold, and turns back into liquid.", {"id": "land"}),
    ("noodle", "So my can is sweating. To stay cool, like me!", {"id": "wrong"}),
    ("pip", "It's the exact opposite. Your sweat leaves, and carries heat away.", {"id": "leave"}),
    ("pip", "This water arrives, and dumps its heat into the can.", {"id": "slam"}),
    ("noodle", "My drink is getting cooked by its own sweat?!", {"id": "shock"}),
    ("pip", "A film a tenth of a millimeter thick can warm it by almost nine degrees Fahrenheit.", {"id": "num"}),
    ("pip", "On a sticky day, that's more heat than the hot air brings.", {"id": "beat"}),
    ("noodle", "So that's what the foam sleeve is for!", {"id": "sleeve"}),
    ("pip", "Yep. It keeps the wet air off.", {"id": "yep"}),
    ("noodle", "Do they make one in my size? I'm leaking!", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("air", "whoosh", -0.1), ("land", "pop"), ("wrong", "pop"), ("leave", "whoosh", -0.1), ("slam", "ding_hi", 0.3),
       ("shock", "pop"), ("num", "whoosh", -0.1), ("beat", "pop"), ("sleeve", "pop"), ("yep", "ding", 0.1), ("loop", "pop")]

RED, RED_D, STEEL = (0.90, 0.16, 0.20), (0.50, 0.04, 0.10), (0.86, 0.89, 0.93)
HEAT = (1.0, 0.45, 0.12)
TABLE = 1500


# ------------------------------------------------------------------ the porch
def _far(ctx):
    ctx.rectangle(0, 0, 1700, 2300); ctx.set_source(lin(0, 0, 0, 1500, (0, (0.20, 0.62, 0.95)), (0.7, (0.72, 0.92, 0.98)), (1, (1.0, 0.95, 0.78)))); ctx.fill()
    S.glow(ctx, 1330, 330, 620, (1, 0.93, 0.6), 0.95); ctx.arc(1330, 330, 105, 0, TAU); ctx.set_source_rgb(1, 0.98, 0.85); ctx.fill()
    r = S.rng(4)
    for y, col in ((1080, (0.42, 0.72, 0.50)), (1180, (0.30, 0.62, 0.36)), (1300, (0.22, 0.52, 0.28))):
        ctx.move_to(0, 2300); ctx.line_to(0, y)
        for x in range(0, 1800, 120):
            ctx.curve_to(x + 30, y - r.uniform(40, 130), x + 90, y - r.uniform(40, 130), x + 120, y - r.uniform(0, 50))
        ctx.line_to(1800, 2300); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    for i in range(26):                                             # sunlit leaves: they blur into bokeh
        S.glow(ctx, r.uniform(0, 1700), r.uniform(1000, 1500), r.uniform(30, 75), (1, 1, 0.72), 0.55)


def _rail(ctx):
    for x in range(40, 1700, 150):
        D.rrect(ctx, x, 60, 44, 500, 14); ctx.set_source(lin(x, 0, x + 44, 0, (0, (0.98, 0.95, 0.88)), (1, (0.74, 0.68, 0.62)))); ctx.fill()
    for y in (30, 470):
        ctx.rectangle(0, y, 1700, 52); ctx.set_source(lin(0, y, 0, y + 52, (0, (1, 0.98, 0.92)), (1, (0.76, 0.70, 0.64)))); ctx.fill()


def _table(ctx):
    ctx.rectangle(0, 0, 1900, 1100); ctx.set_source(lin(0, 0, 0, 700, (0, (0.87, 0.58, 0.32)), (1, (0.52, 0.28, 0.14)))); ctx.fill()
    r = S.rng(9)
    for y in (70, 190, 370, 620):
        ctx.rectangle(0, y, 1900, 7); ctx.set_source_rgba(0.28, 0.13, 0.06, 0.5); ctx.fill()
    for i in range(80):
        x, y = r.uniform(0, 1800), r.uniform(6, 900); ctx.move_to(x, y); ctx.curve_to(x + 60, y + 5, x + 120, y - 5, x + r.uniform(140, 320), y)
        ctx.set_source_rgba(0.35, 0.17, 0.07, 0.25); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 0, 1900, 10); ctx.set_source_rgba(1, 0.9, 0.7, 0.55); ctx.fill()


def porch(c, blur=9):
    with c.plane(0.35) as ctx:
        S.layer(ctx, f"far{blur}", _far, -310, -190, 1700, 2300, blur=blur * 1.6)
    with c.plane(0.62) as ctx:
        S.layer(ctx, f"rail{blur}", _rail, -310, 960, 1700, 600, blur=blur)
    with c.plane(1.0) as ctx:
        S.layer(ctx, "table", _table, -410, TABLE - 60, 1900, 1100)


# ------------------------------------------------------------------ the can (420 x 780, origin = bottom centre)
def _can(ctx):
    ctx.translate(230, 800)
    def body():
        ctx.move_to(-185, -700); ctx.curve_to(-205, -670, -210, -650, -210, -620); ctx.line_to(-210, -60)
        ctx.curve_to(-210, -30, -190, -8, -170, 0); ctx.curve_to(-90, 26, 90, 26, 170, 0); ctx.curve_to(190, -8, 210, -30, 210, -60)
        ctx.line_to(210, -620); ctx.curve_to(210, -650, 205, -670, 185, -700); ctx.close_path()
    body(); ctx.set_source(lin(-210, 0, 210, 0, (0, RED_D), (0.16, RED), (0.30, (1, 0.50, 0.48)), (0.40, RED), (0.78, (0.70, 0.08, 0.14)), (0.93, RED_D), (1, (0.66, 0.16, 0.2)))); ctx.fill()
    ctx.save(); body(); ctx.clip()
    ctx.move_to(-220, -250); ctx.curve_to(-60, -400, 60, -180, 220, -400); ctx.line_to(220, -300); ctx.curve_to(60, -90, -60, -300, -220, -150); ctx.close_path()
    ctx.set_source(lin(-210, 0, 210, 0, (0, (0.72, 0.74, 0.80)), (0.3, WHITE), (1, (0.62, 0.64, 0.72)))); ctx.fill()
    ctx.save(); ctx.translate(0, -500); ctx.rotate(-0.10); D.text(ctx, "FIZZ", 0, 0, 150, WHITE, RED_D, sw=16); ctx.restore()
    for y, h in ((-40, 60),):
        ctx.rectangle(-220, y, 440, h + 30); ctx.set_source(lin(-210, 0, 210, 0, (0, (0.45, 0.48, 0.55)), (0.3, WHITE), (0.7, (0.6, 0.63, 0.7)), (1, (0.4, 0.43, 0.5)))); ctx.fill()
    ctx.restore(); body(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(0, -705); ctx.scale(186, 38); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
    ctx.set_source(lin(-186, 0, 186, 0, (0, (0.55, 0.58, 0.65)), (0.35, WHITE), (1, (0.50, 0.53, 0.6)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(0, -703); ctx.scale(158, 27); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgb(0.68, 0.71, 0.77); ctx.fill()
    ctx.save(); ctx.translate(18, -706); ctx.scale(52, 13); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); D.fill_stroke(ctx, (0.88, 0.90, 0.94), lw=5)


_BEADS = []
_r = S.rng(21)
while len(_BEADS) < 150:
    x, y, q = _r.uniform(-188, 188), _r.uniform(-660, -30), _r.choice((5, 7, 9, 12, 16, 21))
    if all(math.hypot(x - a, y - b) > (q + d) * 0.95 for a, b, d in _BEADS):
        _BEADS.append((x, y, q))
_RUN = [(-120, -560, 0.0), (60, -470, 1.7), (142, -600, 3.1), (-40, -330, 4.3), (-165, -300, 2.4)]


def can(ctx, x, y, s, t, wet=1.0, run=True):
    S.shadow(ctx, x + 25 * s, y + 8 * s, 300 * s, 46 * s, 0.5)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    S.layer(ctx, "can", _can, -230, -800, 460, 840, res=2.4)
    for i, (bx, by, q) in enumerate(_BEADS):
        k = ease_out(prog(wet, i / 210, i / 210 + 0.3))
        S.droplet(ctx, bx, by, q * k, 1.1)
    if run and wet > 0.6:
        for bx, by, ph in _RUN:                                      # drops that get heavy and slide down
            k = ((t + ph) % 5.0) / 5.0; yy = lerp(by, -10, ease(k) ** 1.6)
            ctx.move_to(bx, by); ctx.line_to(bx, yy); ctx.set_source_rgba(1, 1, 1, 0.20 * (1 - k)); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
            S.droplet(ctx, bx, yy, 17, 1.35)
    ctx.restore()


def puddle(ctx, x, y, w, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(w * k + 1, w * 0.15 * k + 1); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
    ctx.set_source(lin(0, y - 40, 0, y + 40, (0, (0.80, 0.93, 1.0), 0.75), (1, (0.35, 0.60, 0.85), 0.55))); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke()


def sweat(ctx, x, y, s, t, n=5):
    for i in range(min(n, 4)):                                       # beads sliding down the temples, clear of the eyes
        k = (t * 0.45 + i * 0.37) % 1; dx = (-108, 106, -118, 116)[i]
        S.droplet(ctx, x + dx * s, y + (-250 + 150 * k) * s, 13 * s * min(1, 4 * k), 1.4, 1 - k ** 3)


# ------------------------------------------------------------------ shots
N1 = Actor("noodle", [(None, dict(x=300, y=1600, s=0.98, mood="shocked", pose="point_r", look=(0.9, -0.3), rot=0.05)),
                      (("claim", "leaking"), dict(pose="up", rot=-0.06)), (("claim", "opened"), dict(mood="worried", pose="shrug", rot=0.0))])


def s_claim(c, t):
    porch(c)
    with c.plane() as ctx:
        puddle(ctx, 720, 1585, 330); can(ctx, 730, 1570, 1.12, t); N1.draw(c, t); sweat(ctx, 300, 1600, 0.98, t, 2)


P2 = Actor("pip", [(None, dict(x=1240, y=1610, s=1.15, mood="smug", pose="hips", flip=True, look=(-0.6, 0))), ("fact", dict(x=800, glide=0.4)),
                   (("fact", "never"), dict(pose="point_r", rot=-0.05, mood="deadpan"))])
N2 = Actor("noodle", [(None, dict(x=170, y=1690, s=0.86, mood="shocked", pose="rest", look=(0.9, -0.1)))])


def s_fact(c, t):
    porch(c)
    with c.plane() as ctx:
        puddle(ctx, 480, 1560, 270); can(ctx, 480, 1550, 0.92, t); N2.draw(c, t); P2.draw(c, t)


_MOL = [(_r.uniform(-60, 1140), _r.uniform(250, 1500), _r.uniform(15, 34), _r.uniform(0, TAU)) for _ in range(46)]


def s_air(c, t):
    porch(c, blur=16)
    k0 = c.w("air", "water")
    P3.draw(c, t)
    with c.plane(1.15) as ctx:
        for i, (x, y, r, ph) in enumerate(_MOL):
            k = ease_out_back(prog(t, k0 - 0.25 + i * 0.012, k0 + 0.15 + i * 0.012))
            if k > 0.05:
                S.vapor(ctx, x + 46 * math.sin(t * 1.5 + ph), y + 38 * math.cos(t * 1.9 + ph * 2), r * k, 0.95)


P3 = Actor("pip", [(None, dict(x=540, y=1500, s=1.3, mood="deadpan", pose="hips", look=(0, -0.6))), (("air", "air"), dict(pose="up", look=(0.0, -1.0))),
                   (("air", "see"), dict(pose="present", mood="smug", look=(0.8, -0.3)))])


def _wall(ctx):
    ctx.rectangle(0, 0, 900, 2300); ctx.set_source(lin(0, 0, 900, 0, (0, RED_D), (0.45, RED), (0.8, (1, 0.45, 0.42)), (1, (0.78, 0.10, 0.16)))); ctx.fill()
    r = S.rng(2)
    for i in range(260):
        y = r.uniform(0, 2300); ctx.rectangle(r.uniform(0, 600), y, r.uniform(80, 300), 2.5); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    ctx.move_to(0, 1500); ctx.curve_to(300, 1300, 600, 1700, 900, 1350); ctx.line_to(900, 1650); ctx.curve_to(600, 1950, 300, 1600, 0, 1800); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()


_HITS = [(-60 + 128 * i + _r.uniform(-18, 18), (i * 0.618) % 1, _r.uniform(38, 62)) for i in range(16)]


def macro(c, t, t0, heat=0.0, wx=430):
    """Close-up of the can wall (left) and the humid air (right): molecules drift in, stick and grow into beads."""
    with c.plane(0.5) as ctx:
        S.layer(ctx, "far30", _far, -310, -190, 1700, 2300, blur=34)
    with c.plane() as ctx:
        S.layer(ctx, "wall", _wall, wx - 900, -190, 900, 2300)
        ctx.rectangle(wx - 14, -190, 16, 2300); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
        if heat:                                                     # the heat soaking into the metal
            ctx.rectangle(wx - 900, -190, 900, 2300); ctx.set_source(lin(wx - 560, 0, wx, 0, (0, HEAT, 0), (1, (1, 0.72, 0.2), 0.85 * heat))); ctx.fill()
        for i, (y, ph, r) in enumerate(_HITS):
            cyc = 1.5; tt = t - t0 - ph * cyc
            grown = clamp((tt + 0.5) / 2.4) if tt > 0 else 0.0
            if grown > 0:                                            # the bead sits on the metal, bulging into the air
                rr = r * (0.35 + 0.65 * grown); ctx.save(); ctx.rectangle(wx, -190, 900, 2300); ctx.clip(); S.droplet(ctx, wx + rr * 0.18, y, rr, 1.12); ctx.restore()
            for j in range(3):
                u = (t - t0 - ph * cyc) / cyc + 1 + j * 0.33; u = u % 1 if t > t0 - 5 else 0
                x = lerp(wx + 640, wx + r * 0.7, u ** 1.4); yy = y + (1 - u) * 150 * math.sin(ph * 40 + j * 2)
                S.vapor(ctx, x, yy, 21 * (1 - 0.35 * u ** 6), min(1, (1 - u) * 7))
                if heat and u < 0.35 and tt > 0:                      # each landing gives off a flash of heat
                    S.glow(ctx, wx + 5, y, 150, (1, 0.62, 0.15), 0.75 * heat * (1 - u / 0.35))
        S.glow(ctx, wx - 60, 900, 10, WHITE, 0)


def s_land(c, t):
    macro(c, t, c.t0 - 0.3)
    with c.plane() as ctx:
        S.tag(ctx, "cold metal", 230, 520, 330, 760, c.on("land", "cold"), bg=(0.75, 0.93, 1.0))


N5 = Actor("noodle", [(None, dict(x=540, y=1700, s=1.5, mood="happy", pose="hips", look=(0, 0))), (("wrong", "sweating"), dict(mood="smug", pose="chin", rot=0.05)),
                      (("wrong", "like"), dict(mood="happy", pose="up", rot=-0.04))])


def s_wrong(c, t):
    porch(c, blur=14)
    with c.plane() as ctx:
        can(ctx, 930, 1500, 0.72, t)
        N5.draw(c, t); sweat(ctx, 540, 1700, 1.5, t)


def _skin(ctx):
    ctx.rectangle(0, 0, 2300, 900); ctx.set_source(lin(0, 0, 0, 900, (0, (1, 0.80, 0.30)), (0.12, GOLD), (1, (0.80, 0.45, 0.08)))); ctx.fill()
    r = S.rng(5)
    for i in range(60):
        ctx.save(); ctx.translate(r.uniform(0, 2300), r.uniform(60, 860)); ctx.scale(r.uniform(12, 34), r.uniform(8, 16)); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
        ctx.set_source_rgba(0.72, 0.38, 0.05, 0.22); ctx.fill()


def s_leave(c, t):
    """Noodle's skin up close: beads evaporate and heat goes with them."""
    with c.plane(0.5) as ctx:
        S.layer(ctx, "far30", _far, -310, -190, 1700, 2300, blur=34)
    k = prog(t, c.w("leave", "leaves"), c.w("leave", "leaves") + 1.1)
    with c.plane() as ctx:
        S.layer(ctx, "skin", _skin, -600, 1130, 2300, 900)
        ctx.rectangle(-600, 1130, 2300, 12); ctx.set_source_rgba(1, 0.95, 0.7, 0.8); ctx.fill()
        for i, x in enumerate((60, 300, 540, 800, 1030)):
            q = 92 * (1 - 0.45 * ease(k)) * (0.8 + 0.2 * math.sin(i * 2.1)); ctx.save(); ctx.rectangle(-600, 0, 2300, 1134); ctx.clip()
            S.droplet(ctx, x, 1130, q, 0.85); ctx.restore()
            for j in range(4):
                u = (t * 0.75 + j / 4 + i * 0.13) % 1
                S.vapor(ctx, x + 50 * math.sin(u * 5 + i), 1070 - 760 * u, 22, k * min(1, 5 * (1 - u)) * min(1, 6 * u))
        for i, x in enumerate((180, 540, 900)):
            kk = ease_out_back(prog(t, c.w("leave", "heat") - 0.15 + i * 0.09, c.w("leave", "heat") + 0.25 + i * 0.09))
            S.arrow(ctx, x, 1230, x, 700 - 20 * math.sin(t * 6 + i), kk, 46, HEAT)
        S.tag(ctx, "your skin", 540, 1330, 540, 1180, c.on("leave", 0.15), size=54)


def s_slam(c, t):
    k = prog(t, c.w("slam", "dumps") - 0.1, c.w("slam", "dumps") + 0.6)
    macro(c, t, c.t0 - 1.6, heat=k)
    with c.plane() as ctx:
        for i, y in enumerate((560, 860, 1160)):
            kk = ease_out_back(prog(t, c.w("slam", "dumps") - 0.1 + i * 0.09, c.w("slam", "dumps") + 0.3 + i * 0.09))
            S.arrow(ctx, 480, y, 40 + 18 * math.sin(t * 7 + i), y, kk, 52, HEAT)
        S.tag(ctx, "the can", 200, 380, 300, 480, c.on("slam", 0.15), size=54)


N8 = Actor("noodle", [(None, dict(x=560, y=1780, s=1.75, mood="shocked", pose="up", look=(0.5, -0.1), rot=0.05)), (("shock", "own"), dict(mood="worried", pose="shrug", rot=-0.05))])


def s_shock(c, t):
    porch(c, blur=16)
    with c.plane() as ctx:
        S.glow(ctx, 560, 1300, 900, (1, 0.5, 0.15), 0.4); N8.draw(c, t); sweat(ctx, 560, 1780, 1.75, t)


def s_num(c, t):
    """The can cut open: a thin film outside, the drink warming inside, one thermometer."""
    porch(c, blur=14)
    ks = ease(prog(t, c.w("num", "warm"), c.w("num", "nine") + 0.2))
    with c.plane() as ctx:
        x0, x1, y0, y1 = 250, 730, 520, 1480
        S.shadow(ctx, 500, 1500, 360, 50, 0.5)
        D.rrect(ctx, x0 - 26, y0 - 10, x1 - x0 + 52, y1 - y0 + 34, 60); ctx.set_source_rgba(0.62, 0.86, 1.0, 0.85); ctx.fill()        # the film
        D.rrect(ctx, x0, y0, x1 - x0, y1 - y0, 46); ctx.set_source(lin(x0, 0, x1, 0, (0, RED_D), (0.3, RED), (1, RED_D))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        D.rrect(ctx, x0 + 34, y0 + 34, x1 - x0 - 68, y1 - y0 - 68, 26); ctx.set_source_rgb(0.16, 0.10, 0.12); ctx.fill()
        ctx.save(); D.rrect(ctx, x0 + 34, y0 + 34, x1 - x0 - 68, y1 - y0 - 68, 26); ctx.clip()
        cold, warm = (0.20, 0.52, 0.92), (0.98, 0.52, 0.20); mixc = tuple(lerp(a, b, ks * 0.8) for a, b in zip(cold, warm))
        ctx.move_to(x0, y1); ctx.line_to(x0, y0 + 150)
        for x in range(x0, x1 + 20, 20):
            ctx.line_to(x, y0 + 150 + 7 * math.sin(x / 40 + t * 3))
        ctx.line_to(x1, y1); ctx.close_path(); ctx.set_source(lin(x0, 0, x1, 0, (0, tuple(lerp(a, b, ks) for a, b in zip(cold, warm))), (0.5, mixc), (1, tuple(lerp(a, b, ks) for a, b in zip(cold, warm))))); ctx.fill()
        for i in range(18):
            u = (t * 0.4 + i * 0.137) % 1; ctx.arc(x0 + 60 + (i * 97) % 360, y1 - 40 - 760 * u, 5 + i % 4 * 3, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
        ctx.restore()
        for i in range(10):                                            # heat crossing the wall
            u = (t * 1.1 + i * 0.1) % 1; y = 620 + i * 85; k = ks and min(1, ks * 4)
            for sd in (-1, 1):
                ex = (x0 if sd < 0 else x1); S.arrow(ctx, ex + sd * (120 - 90 * u), y, ex + sd * (40 - 90 * u), y, 1, 16, HEAT, k * math.sin(math.pi * u))
        tx, ty = 890, 1380                                             # thermometer
        D.rrect(ctx, tx - 34, 640, 68, 740, 34); D.fill_stroke(ctx, WHITE, lw=9); ctx.arc(tx, ty, 66, 0, TAU); D.fill_stroke(ctx, (0.95, 0.2, 0.2), lw=9)
        top = lerp(1200, 860, ks); D.rrect(ctx, tx - 17, top, 34, ty - top, 16); ctx.set_source_rgb(0.95, 0.2, 0.2); ctx.fill()
        for y in range(700, 1300, 60):
            ctx.move_to(tx - 34, y); ctx.line_to(tx - 12, y); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        S.tag(ctx, "0.1 mm of water", 360, 400, x0 - 14, 640, c.on("num", "tenth"), size=54)
        k = c.on("num", "nine")
        if k > 0.05:
            ctx.save(); ctx.translate(850, 440); ctx.scale(k, k); ctx.rotate(-0.04); D.text(ctx, "+9°F", 0, 0, 150, YELLOW, INK, sw=30); D.text(ctx, "at most", 0, 92, 46, WHITE, INK, sw=14); ctx.restore()


def s_beat(c, t):
    """Two streams of heat into the same can, the wet one wider."""
    porch(c, blur=12)
    k1 = ease_out(prog(t, c.w("beat", "more") - 0.3, c.w("beat", "more") + 0.4)); k2 = ease_out(prog(t, c.w("beat", "hot") - 0.1, c.w("beat", "hot") + 0.4))
    with c.plane() as ctx:
        can(ctx, 540, 1560, 1.05, t)
        S.arrow(ctx, -60, 1050, 300 + 10 * math.sin(t * 7), 1050, k1, 116, (0.20, 0.62, 1.0)); S.arrow(ctx, 1140, 1050, 780 - 8 * math.sin(t * 7), 1050, k2, 58, HEAT)
        if k1 > 0.05:
            D.label(ctx, "wet air", 170, 1270, size=62, fg=WHITE, bg=(0.10, 0.42, 0.85))
        if k2 > 0.05:
            D.label(ctx, "hot air", 920, 1190, size=50, fg=WHITE, bg=(0.90, 0.36, 0.08))


def _sleeve(ctx):
    ctx.move_to(10, 20); ctx.curve_to(120, 62, 380, 62, 490, 20); ctx.line_to(482, 560); ctx.curve_to(380, 604, 120, 604, 18, 560); ctx.close_path()
    ctx.set_source(lin(0, 0, 500, 0, (0, (0.03, 0.30, 0.34)), (0.3, (0.18, 0.72, 0.70)), (1, (0.03, 0.26, 0.32)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    r = S.rng(8)
    for i in range(420):
        ctx.arc(r.uniform(30, 470), r.uniform(80, 560), r.uniform(1.5, 3.5), 0, TAU); ctx.set_source_rgba(0, 0.12, 0.16, 0.30); ctx.fill()


N11 = Actor("noodle", [(None, dict(x=190, y=1660, s=0.95, mood="shocked", pose="point_r", look=(0.9, -0.3))), (("sleeve", "sleeve"), dict(mood="happy", pose="up"))])
P11 = Actor("pip", [(None, dict(x=900, y=1660, s=0.95, mood="deadpan", pose="up", flip=True, look=(-0.7, -0.4))), ("yep", dict(pose="point_r", mood="smug", look=(-0.7, 0)))])


def s_sleeve(c, t):
    porch(c)
    k = prog(t, c.w("sleeve", "foam") - 0.1, c.w("sleeve", "foam") + 0.4); y = lerp(-700, 0, 1 - (1 - k) ** 3) if k < 1 else 0
    with c.plane() as ctx:
        can(ctx, 540, 1560, 1.0, t, wet=1 - 0.75 * prog(t, c.w("sleeve", "foam"), c.w("yep")), run=False)
        S.layer(ctx, "sleeve", _sleeve, 290, 985 + y, 500, 620)
        ky = prog(t, c.w("yep"), c.w("yep") + 0.4)
        for i in range(12):                                            # wet air bounces off the foam
            u = (t * 0.7 + i / 12) % 1; sd = 1 if i % 2 else -1; yy = 1060 + (i * 83) % 460
            x = 540 + sd * (270 + 330 * abs(2 * u - 1)); S.vapor(ctx, x, yy - 120 * (u if u > 0.5 else 0.5), 22, ky * min(1, 6 * (1 - u), 6 * u))
        N11.draw(c, t); P11.draw(c, t)


N13 = Actor("noodle", [(None, dict(x=300, y=1600, s=0.98, mood="worried", pose="shrug", look=(0.3, 0))), (("loop", "size"), dict(pose="hips", squash=0)),
                       (("loop", "leaking"), dict(mood="shocked", pose="point_r", look=(0.9, -0.3), rot=0.05))])


def s_loop(c, t):
    porch(c)
    k = ease_out(prog(t, c.w("loop"), c.w("loop", "leaking") + 0.6))
    with c.plane() as ctx:
        puddle(ctx, 300, 1606, 300, k); can(ctx, 730, 1570, 1.12, t, run=False, wet=0.2)
        S.layer(ctx, "sleeve2", _sleeve, 450, 926, 500, 620)
        N13.draw(c, t); sweat(ctx, 300, 1600, 0.98, t)


STAGE = Stage([
    Shot(None, s_claim, ((1.32, 560, 1320), (1.12, 540, 1250)), keys=[(("claim", "opened"), (1.55, 400, 1520))]),
    Shot(("fact", -0.12), s_fact, ((1.02, 540, 1210), (1.14, 600, 1330)), "left"),
    Shot(("air", -0.1), s_air, ((1.10, 540, 1520), (0.98, 540, 1170)), "down", keys=[(("air", "air"), (1.0, 540, 1090))]),
    Shot(("land", -0.08), s_land, ((0.95, 640, 960), (1.35, 470, 900)), "zoom"),
    Shot(("wrong", -0.1), s_wrong, ((1.0, 560, 1310), (1.10, 540, 1410)), "cut"),
    Shot(("leave", "your", -0.08), s_leave, ((0.96, 540, 900), (1.10, 540, 960)), "up"),
    Shot(("slam", -0.08), s_slam, ((1.0, 600, 960), (1.22, 440, 880)), "right"),
    Shot(("shock", -0.06), s_shock, ((0.98, 540, 1350), (1.24, 550, 1580)), "cut"),
    Shot(("num", -0.1), s_num, ((1.45, 330, 760), (1.02, 545, 1010)), "iris", keys=[(("num", "can"), (1.3, 380, 780))]),
    Shot(("beat", -0.08), s_beat, ((1.12, 540, 1280), (1.0, 540, 1190)), "left"),
    Shot(("sleeve", -0.08), s_sleeve, ((1.02, 540, 1240), (1.14, 540, 1370)), "down"),
    Shot(("loop", -0.08), s_loop, ((1.02, 480, 1250), (1.32, 560, 1320)), "cut"),
], shakes=[(("claim", "leaking"), 0.35, 14), (("slam", "dumps"), 0.4, 16), ("shock", 0.35, 14)],
   cap_y=1520, beats=[("air", "water"), ("land", "cold"), ("leave", "leaves"), ("leave", "heat"), ("slam", "dumps"), ("num", "tenth"), ("num", "warm"), ("num", "nine"),
          ("beat", "more"), ("beat", "hot"), ("sleeve", "foam"), ("loop", "leaking")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
