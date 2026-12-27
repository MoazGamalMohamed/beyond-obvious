"""BO-131 (Sun Apr 4 2027): why a stubbed toe hurts a second late.

Claim: one hit sends signals up nerve fibres of very different speed: touch (A-beta, ~35-75 m/s, around 100 mph), sharp pain
(A-delta, ~5-30 m/s) and the dull ache (C fibres, ~0.5-2 m/s, about 2 mph), so the ache from a toe lands about a second later.
Rubbing helps because touch signals damp pain signals in the spinal cord (gate control, Melzack & Wall 1965).
Sources: Purves et al., Neuroscience (first and second pain); E. Chudler, Univ. of Washington, "Conduction velocity".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-131", hook="WAIT FOR IT...", hook_out=1.9, hook_y=300, hook_size=124, bpm=118, peak="ache", clean_audio=True,
            next_tease="What is that crack a whip makes?")
SCRIPT = [
    ("noodle", "I kicked the table! And I feel... fine?", {"id": "claim"}),
    ("noodle", "Never mind! Ow!", {"id": "ow", "gap": 0.35}),
    ("pip", "Relax. Your pain was stuck in traffic.", {"id": "traffic"}),
    ("pip", "Your toe sent three messages at once.", {"id": "three"}),
    ("pip", "Touch takes the express, at around a hundred miles an hour.", {"id": "touch"}),
    ("pip", "Sharp pain drives behind it.", {"id": "sharp"}),
    ("pip", "But that deep, throbbing ache? It walks.", {"id": "ache"}),
    ("noodle", "It walks to my brain?", {"id": "walks"}),
    ("pip", "At two miles an hour. From a toe, that takes about a second.", {"id": "second"}),
    ("noodle", "So there's a whole second where I know it's coming.", {"id": "dread"}),
    ("pip", "Rub it. Touch signals help block the pain on its way up.", {"id": "rub"}),
    ("noodle", "Ahh, better. I'll just walk it off.", {"id": "loop"}),
]
SFX = [("claim", "pop", 0.35), ("ow", "ding_hi", 0.5), ("traffic", "pop"), ("three", "whoosh", -0.1), ("touch", "whoosh"), ("sharp", "whoosh"), ("ache", "pop", 0.2),
       ("walks", "pop"), ("second", "whoosh", -0.1), ("dread", "pop"), ("rub", "ding", 0.2), ("loop", "pop")]
BLUE, AMBER, HOT = (0.20, 0.62, 1.0), (1.0, 0.72, 0.15), (0.90, 0.20, 0.28)
wall = ((0.10, 0.42, 0.50), (0.55, 0.78, 0.70))


def set_room(c, blur=9):
    Z.room(c, blur=blur, wall=wall, tag="teal")


def table(ctx, x, y, s=1.0, rattle=0.0):
    ctx.save(); ctx.translate(x + rattle, y); ctx.scale(s, s); S.shadow(ctx, 0, 6, 110, 20, 0.4)
    ctx.move_to(-46, -900); ctx.line_to(46, -900); ctx.line_to(30, 0); ctx.line_to(-30, 0); ctx.close_path(); ctx.set_source(lin(-46, 0, 46, 0, (0, (0.48, 0.24, 0.12)), (0.4, (0.80, 0.48, 0.26)), (1, (0.40, 0.19, 0.10)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    D.rrect(ctx, -170, -980, 1000, 96, 20); ctx.set_source(lin(0, -980, 0, -884, (0, (0.88, 0.56, 0.32)), (1, (0.55, 0.29, 0.15)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()


def star(ctx, x, y, r, k, col=YELLOW):
    if not 0.02 < k:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.2); ctx.scale(k, k)
    for i in range(20):
        q = i / 20 * TAU; rr = r if i % 2 == 0 else r * 0.52; ctx.line_to(rr * math.cos(q), rr * math.sin(q))
    ctx.close_path(); D.fill_stroke(ctx, col, lw=9); ctx.restore()


KICK = 0.36
N1 = Actor("noodle", [(None, dict(x=430, y=1560, s=1.15, mood="happy", pose="hips", look=(0.6, 0), rot=-0.12)), (0.22, dict(x=560, rot=0.10, glide=0.14)),
                      (0.55, dict(x=480, mood="shocked", pose="up", rot=-0.08)), (("claim", "feel"), dict(mood="neutral", pose="chin", look=(0, -0.6), rot=0.0)), (("claim", "fine"), dict(mood="smug", pose="shrug", look=(0, 0)))])
def s_claim(c, t):
    set_room(c); r = 12 * math.sin(t * 60) * (1 - prog(t, KICK, KICK + 0.5)) if t > KICK else 0
    with c.plane() as ctx:
        table(ctx, 790, 1570, 1.0, r); N1.draw(c, t); k = prog(t, KICK - 0.04, KICK + 0.12) * (1 - prog(t, KICK + 0.4, KICK + 0.6)); star(ctx, 715, 1510, 105, k if t > 0.1 else 1.0 if t < 0 else k)

N2 = Actor("noodle", [(None, dict(x=520, y=1640, s=1.5, mood="smug", pose="shrug", look=(0, 0))), (("ow", "mind"), dict(mood="shocked", pose="rest", look=(0, 0.6))), (("ow", "ow"), dict(mood="shocked", pose="up", rot=-0.12, look=(0, 0)))])
def s_ow(c, t):
    set_room(c, 14); k = prog(t, c.w("ow", "ow") - 0.05, c.w("ow", "ow") + 0.2)
    with c.plane() as ctx:
        if k > 0:
            S.glow(ctx, 520, 1250, 1100, (1, 0.12, 0.10), 0.75 * k)
        N2.draw(c, t)
        S.glow(ctx, 600, 1630, 200 * (0.2 + k) * (1 + 0.15 * math.sin(t * 20)), (1, 0.1, 0.05), 0.95 * k)

P3 = Actor("pip", [(None, dict(x=740, y=1590, s=1.1, mood="deadpan", pose="hips", flip=True, look=(-0.7, 0))), (("traffic", "traffic"), dict(pose="shrug", mood="smug"))])
N3 = Actor("noodle", [(None, dict(x=300, y=1600, s=1.0, mood="sad", pose="rest", look=(0.4, 0.5), rot=0.10))])
def s_traffic(c, t):
    set_room(c)
    with c.plane() as ctx:
        S.glow(ctx, 350, 1590, 150 * (1 + 0.15 * math.sin(t * 9)), (1, 0.1, 0.05), 0.8); N3.draw(c, t); P3.draw(c, t)


# ------------------------------------------------------------------ inside the leg: three lanes from the toe (y = 0) to the brain (y = -5200)
LEN = 5200
LANE = {"touch": 250, "sharp": 540, "ache": 830}
def _tissue(ctx):
    ctx.rectangle(0, 0, 1500, 2300); ctx.set_source(lin(0, 0, 1500, 0, (0, (0.45, 0.10, 0.22)), (0.5, (0.86, 0.36, 0.40)), (1, (0.45, 0.10, 0.22)))); ctx.fill(); r = S.rng(17)
    for i in range(120):
        ctx.save(); ctx.translate(r.uniform(0, 1500), r.uniform(0, 2300)); ctx.scale(r.uniform(30, 90), r.uniform(60, 170)); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(1, 0.62, 0.58, r.uniform(0.05, 0.16)); ctx.fill()
def _lanes(ctx):
    for x, col in ((LANE["touch"], BLUE), (LANE["sharp"], AMBER), (LANE["ache"], HOT)):
        x += 100; ctx.rectangle(x - 112, 0, 224, 800); ctx.set_source(lin(x - 112, 0, x + 112, 0, (0, (0.08, 0.05, 0.13)), (0.5, (0.22, 0.17, 0.30)), (1, (0.08, 0.05, 0.13)))); ctx.fill()
        for sd in (-1, 1):
            ctx.rectangle(x + sd * 112 - 7, 0, 14, 800); ctx.set_source_rgb(*col); ctx.fill()
        for y in range(0, 800, 160):
            D.rrect(ctx, x - 6, y + 30, 12, 80, 6); ctx.set_source_rgba(1, 1, 1, 0.38); ctx.fill()

def inside(c, cy):
    """World scrolls so that lane coordinate `cy` sits mid-screen."""
    ctx = c.ctx; off = (-cy * 0.5) % 2300
    for k in (-1, 0, 1):
        S.layer(ctx, "tissue", _tissue, -210, off + k * 2299, 1500, 2300, res=0.6)
    ctx.save(); ctx.translate(W / 2, H * 0.44); ctx.scale(c.z, c.z); ctx.translate(-540, -H * 0.44)
    o2 = (-cy) % 800
    for k in range(-2, 5):
        S.layer(ctx, "lanes", _lanes, -100, o2 + k * 799.5 - 400, 1200, 800)
    return ctx

def sy(cy, y):
    return H * 0.44 + (y - cy)

def trail(ctx, x, y, L, col, w=60):
    ctx.move_to(x - w, y); ctx.line_to(x + w, y); ctx.line_to(x + w * 0.3, y + L); ctx.line_to(x - w * 0.3, y + L); ctx.close_path(); ctx.set_source(lin(0, y, 0, y + L, (0, col, 0.75), (1, col, 0))); ctx.fill()

def express(ctx, x, y, t):
    trail(ctx, x, y + 100, 900, BLUE); ctx.save(); ctx.translate(x, y); D.rrect(ctx, -70, -40, 140, 330, 40); ctx.move_to(-70, 0); ctx.curve_to(-70, -150, -30, -205, 0, -205); ctx.curve_to(30, -205, 70, -150, 70, 0); ctx.line_to(70, 250); ctx.curve_to(70, 300, -70, 300, -70, 250); ctx.close_path()
    ctx.set_source(lin(-70, 0, 70, 0, (0, (0.10, 0.38, 0.85)), (0.35, (0.75, 0.93, 1)), (1, (0.08, 0.32, 0.75)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    D.rrect(ctx, -44, -120, 88, 62, 24); D.fill_stroke(ctx, (0.12, 0.16, 0.30), lw=6)
    for i in range(3):
        D.rrect(ctx, -40, -10 + i * 82, 80, 52, 14); D.fill_stroke(ctx, (1, 0.93, 0.65), lw=6)
    ctx.restore()

def car(ctx, x, y, t):
    trail(ctx, x, y + 80, 320, AMBER, 46); ctx.save(); ctx.translate(x + 5 * math.sin(t * 11), y)
    for a, b in ((-74, -70), (74, -70), (-74, 74), (74, 74)):
        D.rrect(ctx, a - 15, b - 34, 30, 68, 10); ctx.set_source_rgb(*INK); ctx.fill()
    D.rrect(ctx, -70, -135, 140, 270, 48); ctx.set_source(lin(-70, 0, 70, 0, (0, (0.85, 0.48, 0.05)), (0.4, (1, 0.86, 0.40)), (1, (0.82, 0.45, 0.04)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    D.rrect(ctx, -50, -66, 100, 62, 18); D.fill_stroke(ctx, (0.60, 0.86, 1), lw=6); D.rrect(ctx, -46, 44, 92, 42, 14); D.fill_stroke(ctx, (0.60, 0.86, 1), lw=6)
    for a in (-42, 42):
        ctx.arc(a, -124, 12, 0, TAU); D.fill_stroke(ctx, (1, 1, 0.8), lw=4)
    ctx.restore()

def ache(ctx, x, y, t, s=1.0, look=(0, -1)):
    """The ache: a heavy red blob out for a stroll."""
    st = math.sin(t * 5); S.glow(ctx, x, y - 80 * s, 210 * s * (1 + 0.08 * math.sin(t * 5)), (1, 0.15, 0.1), 0.6); ctx.save(); ctx.translate(x, y - 8 * abs(st) * s); ctx.rotate(0.07 * st); ctx.scale(s, s)
    for sd in (-1, 1):
        D.rrect(ctx, sd * 36 - 20, -26 - (18 * st * sd if st * sd > 0 else 0), 40, 40, 14); D.fill_stroke(ctx, INK, lw=2)
    ctx.move_to(-96, -30); ctx.curve_to(-125, -150, -70, -205, -20, -190); ctx.curve_to(20, -215, 110, -190, 98, -40); ctx.curve_to(80, 6, -80, 6, -96, -30); ctx.close_path()
    ctx.set_source(lin(0, -200, 0, 0, (0, (1.0, 0.38, 0.35)), (1, (0.68, 0.06, 0.16)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    for sd in (-1, 1):
        ctx.arc(sd * 32, -122, 24, 0, TAU); D.fill_stroke(ctx, WHITE, lw=5); ctx.arc(sd * 32 + look[0] * 9, -118 + look[1] * 8, 9, 0, TAU); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.rectangle(sd * 32 - 26, -150, 52, 24); ctx.set_source_rgb(0.84, 0.18, 0.24); ctx.fill(); ctx.move_to(sd * 32 - 26, -126); ctx.line_to(sd * 32 + 26, -126); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-26, -66); ctx.curve_to(-8, -76, 8, -76, 26, -66); ctx.set_line_width(7); ctx.stroke(); ctx.restore()

def brain(ctx, x, y, t, lit=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.glow(ctx, 0, 0, 560, (1, 0.85, 0.6), 0.45 + 0.4 * lit); ctx.new_path()
    for sd in (-1, 1):
        for a, b, r in ((90, -120, 120), (210, -60, 125), (235, 60, 115), (130, 120, 120), (60, 20, 130)):
            ctx.new_sub_path(); ctx.arc(sd * a, b, r + 6 * math.sin(t * 4 + a), 0, TAU)
    ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.stroke_preserve(); ctx.set_source(lin(0, -240, 0, 240, (0, (1, 0.76, 0.80)), (1, (0.92, 0.45, 0.58)))); ctx.fill()
    for sd in (-1, 1):
        for a, b, r, q in ((110, -100, 60, 0.3), (215, -30, 62, 2.0), (190, 90, 58, 4.0), (80, 60, 50, 5.2)):
            ctx.arc(sd * a, b, r, q, q + 3.4); ctx.set_source_rgba(0.66, 0.20, 0.36, 0.75); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(0, -215); ctx.line_to(0, 215); ctx.set_line_width(12); ctx.stroke(); ctx.restore()

def s_three(c, t):
    k = prog(t, c.w("three", "three") - 0.25, c.t1); ctx = inside(c, -200 - 200 * c.u)
    cy = -200 - 200 * c.u; S.glow(ctx, 540, sy(cy, 350), 900, (1, 0.35, 0.15), 0.8)
    for i, (n, f) in enumerate((("touch", express), ("sharp", car), ("ache", ache))):
        q = ease_out_back(prog(t, c.w("three", "three") - 0.25 + i * 0.12, c.w("three", "three") + 0.15 + i * 0.12)); y = sy(cy, lerp(900, 60, q)); f(ctx, LANE[n], y, t)
    ctx.restore()

def s_touch(c, t):
    cy = -400 - 1500 * (t - c.t0); ctx = inside(c, cy)
    ex = sy(cy, cy - 60) + 420 * (1 - ease_out(prog(t, c.t0, c.t0 + 0.4))); express(ctx, LANE["touch"], ex, t)
    if t < c.t0 + 1.2:
        car(ctx, LANE["sharp"], sy(cy, -400 - 500 * (t - c.t0) - 100), t); ache(ctx, LANE["ache"], sy(cy, -360 - 60 * (t - c.t0)), t)
    S.tag(ctx, "touch", 700, ex - 160, 330, ex - 40, c.on("touch", 0.25), size=66, bg=(0.75, 0.93, 1)); k = c.on("touch", "hundred")
    if k > 0.05:
        ctx.save(); ctx.translate(690, ex + 70); ctx.scale(k, k); D.text(ctx, "100 mph", 0, 0, 118, WHITE, INK, sw=26); ctx.restore()
    ctx.restore()

def s_sharp(c, t):
    cy = -2000 - 620 * (t - c.t0); ctx = inside(c, cy); y = sy(cy, cy + 40); car(ctx, LANE["sharp"], y, t)
    if t < c.t0 + 0.55:
        express(ctx, LANE["touch"], y + 500 - 3400 * (t - c.t0), t)
    S.tag(ctx, "sharp pain", 780, y - 330, 575, y - 90, c.on("sharp", 0.1), size=62, bg=(1, 0.90, 0.55)); ctx.restore()

def s_ache(c, t):
    cy = -500 - 70 * (t - c.t0); ctx = inside(c, cy); y = sy(cy, cy + 130); ache(ctx, LANE["ache"], y, t, 1.05, (0, -0.4)); k = c.on("ache", "walks")
    S.tag(ctx, "the ache", 420, y - 420, 770, y - 190, c.on("ache", "ache"), size=66, bg=(1, 0.72, 0.70))
    if k > 0.05:
        ctx.save(); ctx.translate(430, y - 60); ctx.scale(k, k); D.text(ctx, "2 mph", 0, 0, 118, WHITE, INK, sw=26); ctx.restore()
    ctx.restore()

N8 = Actor("noodle", [(None, dict(x=540, y=1640, s=1.5, mood="shocked", pose="shrug", look=(0, 0.2)))])
def s_walks(c, t):
    set_room(c, 14)
    with c.plane() as ctx:
        S.glow(ctx, 620, 1630, 200, (1, 0.1, 0.05), 0.7); N8.draw(c, t)

def s_second(c, t):
    """The top of the road: two messages are already in, a stopwatch runs, the ache finally arrives."""
    ctx = inside(c, 0); brain(ctx, 540, 520, t, 0.6 + 0.4 * math.sin(t * 6), 1.15); u = prog(t, c.w("second", "from"), c.t1 - 0.25)
    express(ctx, LANE["touch"], 1080, t); car(ctx, LANE["sharp"], 1110, t); ache(ctx, LANE["ache"], lerp(1750, 1120, u), t, 0.95)
    k = c.on("second", "from"); x, y = 330, 1330
    if k > 0.05:
        ctx.save(); ctx.translate(x, y); ctx.scale(k, k); D.rrect(ctx, -24, -172, 48, 40, 8); D.fill_stroke(ctx, (0.8, 0.82, 0.88), lw=6); ctx.arc(0, 0, 132, 0, TAU); D.fill_stroke(ctx, WHITE, lw=14)
        ctx.move_to(0, 0); ctx.arc(0, 0, 108, -math.pi / 2, -math.pi / 2 + TAU * max(u, 0.001)); ctx.close_path(); ctx.set_source_rgba(*HOT, 0.85); ctx.fill(); D.text(ctx, f"{u:.1f} s", 0, 0, 72, INK, WHITE, sw=12); ctx.restore()
    ctx.restore()

N10 = Actor("noodle", [(None, dict(x=540, y=1650, s=1.6, mood="worried", pose="chin", look=(0, 0))), (("dread", "second"), dict(look=(-0.8, 0.2))), (("dread", "coming"), dict(mood="shocked", pose="rest", look=(0, 0)))])
def s_dread(c, t):
    set_room(c, 16); k = ease(prog(t, c.t0, c.w("dread", "know")))
    with c.plane() as ctx:
        N10.draw(c, t)
    g = B.cairo.RadialGradient(540, 860, 420, 540, 860, 1250); g.add_color_stop_rgba(0, 0.03, 0.02, 0.10, 0); g.add_color_stop_rgba(1, 0.03, 0.02, 0.10, 0.85 * k); c.ctx.set_source(g); c.ctx.rectangle(0, 0, W, H); c.ctx.fill()

def s_rub(c, t):
    """The gate: touch signals crowd the junction and the ache is held back."""
    ctx = inside(c, 0); k = prog(t, c.w("rub", "touch"), c.w("rub", "touch") + 0.4); brain(ctx, 540, 470, t, 0.3, 0.95)
    for i in range(5):
        u = (t * 1.3 + i / 5) % 1; express_y = lerp(1900, 640, u); ctx.save(); ctx.translate(LANE["touch"], express_y); ctx.scale(0.55, 0.55); ctx.translate(-LANE["touch"], -express_y); express(ctx, LANE["touch"], express_y, t); ctx.restore()
    g = c.on("rub", "block"); ache(ctx, LANE["ache"], 1330 + 26 * prog(t, c.w("rub", "block"), c.w("rub", "block") + 0.2), t, 1.0, (0, -1))
    if g > 0.05:
        ctx.save(); ctx.translate(LANE["ache"], 1000); D.rrect(ctx, -150 * g, -38, 300 * g, 76, 18); D.fill_stroke(ctx, WHITE, lw=10); D.rrect(ctx, -150 * g, -38, 300 * g, 76, 18); ctx.clip()
        for i in range(-4, 6):
            ctx.move_to(i * 70, -40); ctx.line_to(i * 70 + 36, -40); ctx.line_to(i * 70 - 6, 40); ctx.line_to(i * 70 - 42, 40); ctx.close_path()
        ctx.set_source_rgb(*HOT); ctx.fill(); ctx.restore()
    ctx.restore()

N12 = Actor("noodle", [(None, dict(x=300, y=1560, s=1.15, mood="happy", pose="hips", look=(0, 0))), (("loop", "just"), dict(x=430, look=(-0.7, 0), rot=-0.12, glide=0.8))])
def s_loop(c, t):
    set_room(c)
    with c.plane() as ctx:
        table(ctx, 790, 1570); N12.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.22, 600, 1220), (1.02, 540, 1080)), keys=[(0.8, (1.18, 590, 1200))]),
    Shot(("ow", -0.15), s_ow, ((1.0, 530, 1110), (1.25, 530, 1260)), keys=[(("ow", "ow"), (1.03, 530, 1120))]),
    Shot(("traffic", -0.08), s_traffic, ((1.0, 540, 1090), (1.08, 560, 1140)), "left"),
    Shot(("three", -0.08), s_three, ((0.95, 540, 960), (1.0, 540, 960)), "zoom"),
    Shot(("touch", -0.05), s_touch, ((1.0, 540, 960), (1.06, 540, 960))),
    Shot(("sharp", -0.05), s_sharp, ((1.0, 540, 960), (1.05, 540, 960)), "down"),
    Shot(("ache", -0.05), s_ache, ((0.95, 540, 960), (1.1, 540, 960)), "down"),
    Shot(("walks", -0.06), s_walks, ((1.0, 540, 1120), (1.1, 540, 1190))),
    Shot(("second", -0.06), s_second, ((0.98, 540, 960), (1.03, 540, 960)), "up"),
    Shot(("dread", -0.06), s_dread, ((0.95, 540, 1080), (1.32, 540, 1330))),
    Shot(("rub", -0.06), s_rub, ((1.0, 540, 960), (1.05, 540, 960)), "iris"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1090), (1.22, 600, 1220)), "right"),
], cap_y=1545, shakes=[(KICK, 0.35, 20), (("ow", "ow"), 0.5, 22)],
   beats=[KICK, ("claim", "feel"), ("three", "three"), ("touch", "hundred"), ("ache", "ache"), ("ache", "walks"), ("second", "from"), ("dread", "know"), ("rub", "touch"), ("rub", "block"), ("loop", "just")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
