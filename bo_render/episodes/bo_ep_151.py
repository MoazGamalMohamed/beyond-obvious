"""BO-151 (Sat Apr 24 2027): the puddle on a hot road is the sky (inferior mirage).

Claim: sun-baked asphalt heats the thin layer of air on top of it. Light travels a little faster in hot, thin air, so light coming down from
the sky at a very low angle curves back up into your eye. The brain assumes straight lines and puts that patch of sky on the road.
It only works at grazing angles (under about one degree), so the "puddle" backs away as you walk. It is real light: cameras record it.
Sources: Encyclopaedia Britannica, "Mirage"; M. Vollmer, "Mirrors in the air: mirages in nature and in the laboratory", Phys. Educ. 44, 165
(2009); road temperature: J. J. Berens, JAMA 214, 2180 (1970): air 87 F, asphalt in the sun 143 F.
The ray is the exact path shape in a layer whose index grows with height squared, drawn steeper than life (marked on screen).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-151", hook="THERE'S A PUDDLE.\nOR *IS THERE?*", hook_out=2.4, hook_y=250, bpm=122, peak="paint", clean_audio=True,
            next_tease="Your brakes work. So why won't the car stop?")
SCRIPT = [
    ("noodle", "Water! Finally! I'm saved!", {"id": "claim"}),
    ("pip", "That's not water. That's the sky.", {"id": "fact"}),
    ("pip", "The sun bakes the road. The road bakes the air right on top of it.", {"id": "bake"}),
    ("pip", "Light bends away from hot air. So light coming down from the sky curves back up, into your eye.", {"id": "bend"}),
    ("noodle", "But it looks like it came from the road!", {"id": "road"}),
    ("pip", "Because your brain thinks light only goes straight. So it paints a piece of sky on the ground.", {"id": "paint"}),
    ("noodle", "I'll just run to it!", {"id": "run"}),
    ("pip", "It runs too. You only see it when you look almost flat along the road.", {"id": "flat"}),
    ("pip", "And it's not in your head. The light is real. A camera sees it too.", {"id": "real"}),
    ("noodle", "So, no drink?", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("fact", "pop"), ("bake", "whoosh", -0.1), ("bend", "whoosh", 0.3), ("road", "pop"), ("paint", "ding_hi", 0.1), ("run", "whoosh", -0.1), ("flat", "pop"), ("real", "ding", 0.2), ("loop", "pop")]
HZ = 880                                                     # horizon
SKYB = (0.62, 0.87, 0.99)


def road_x(y, side):                                         # road edge on screen
    return 540 + side * (10 + (y - HZ) * 0.78)
def desert(c, t, adv=0.0, water=1.0):
    """Two-lane desert road to the horizon. adv = distance driven; the mirage stays at the same angle below the horizon."""
    ctx = c.ctx
    with c.plane(0.5) as ctx:
        ctx.rectangle(-300, -300, W + 600, H + 600); ctx.set_source(lin(0, 0, 0, HZ, (0, (0.10, 0.52, 0.92)), (1, (0.86, 0.95, 0.98)))); ctx.fill(); S.glow(ctx, 850, 330, 420, (1, 0.95, 0.6), 0.9); P.oval(ctx, 850, 330, 88, 88, (1, 0.95, 0.62), 0)
        for x, w, h, col in ((-60, 420, 190, (0.86, 0.48, 0.36)), (330, 230, 110, (0.92, 0.60, 0.44)), (640, 300, 150, (0.88, 0.52, 0.38)), (900, 380, 235, (0.80, 0.42, 0.34))):
            P.path(ctx, f"M {x} {HZ + 6} L {x + w * .14} {HZ - h} L {x + w * .80} {HZ - h} L {x + w} {HZ + 6} Z"); ctx.set_source(lin(0, HZ - h, 0, HZ, (0, col), (1, (0.98, 0.78, 0.60)))); ctx.fill()
    with c.plane() as ctx:
        ctx.rectangle(-300, HZ, W + 600, H); ctx.set_source(lin(0, HZ, 0, H, (0, (0.99, 0.84, 0.60)), (1, (0.88, 0.56, 0.30)))); ctx.fill()
        P.path(ctx, f"M {road_x(HZ, -1)} {HZ} L {road_x(HZ, 1)} {HZ} L {road_x(H + 80, 1)} {H + 80} L {road_x(H + 80, -1)} {H + 80} Z"); ctx.set_source(lin(0, HZ, 0, H, (0, (0.52, 0.48, 0.52)), (0.3, (0.30, 0.29, 0.35)), (1, (0.18, 0.18, 0.24)))); ctx.fill()
        for sd in (-1, 1):
            a = 0.90; P.path(ctx, f"M {540 + sd * 9} {HZ} L {540 + sd * (10 + (H + 80 - HZ) * 0.70)} {H + 80} L {540 + sd * (10 + (H + 80 - HZ) * 0.67)} {H + 80} Z"); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
        for i in range(26):
            z0 = i * 1.0 - (adv % 1.0) + 0.55
            if z0 > 0.5:
                y0, y1 = HZ + 900 / z0, HZ + 900 / (z0 + 0.45); P.path(ctx, f"M {540 - (y0 - HZ) * .025} {y0} L {540 + (y0 - HZ) * .025} {y0} L {540 + (y1 - HZ) * .025} {y1} L {540 - (y1 - HZ) * .025} {y1} Z"); ctx.set_source_rgb(1, 0.82, 0.25); ctx.fill()
        r = S.rng(5)
        for i in range(16):                                   # cacti and rocks streaming by
            z = (r.uniform(0, 14) - adv) % 14 + 1.1; sd = r.choice((-1, 1)); x = 540 + sd * (r.uniform(1000, 2600)) / z; y = HZ + 900 / z; s = 1.7 / z
            if y < H + 60:
                if i % 2:
                    P.line(ctx, [(x, y), (x, y - 330 * s)], 74 * s, (0.30, 0.62, 0.38), 8 * s); P.line(ctx, [(x, y - 130 * s), (x + 100 * s, y - 130 * s), (x + 100 * s, y - 240 * s)], 46 * s, (0.30, 0.62, 0.38), 7 * s)
                else:
                    P.path(ctx, f"M {x - 90 * s} {y} L {x - 50 * s} {y - 70 * s} L {x + 40 * s} {y - 84 * s} L {x + 90 * s} {y} Z"); P.ink(ctx, (0.80, 0.52, 0.36), 8 * s)
        if water > 0:
            puddle(ctx, 540, HZ + 62, 1.0, t, water)
def puddle(ctx, x, y, s, t, a=1.0):
    """A shimmering patch of upside-down sky."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.push_group(); ctx.new_path(); n = 40
    for i in range(n + 1):
        q = i / n * TAU; w = 1 + 0.05 * math.sin(q * 7 + t * 6) + 0.04 * math.sin(q * 11 - t * 5); ctx.line_to(170 * w * math.cos(q), 26 * w * math.sin(q))
    ctx.set_source(lin(0, -26, 0, 26, (0, (0.95, 0.99, 1.0)), (1, (0.45, 0.76, 0.97)))); ctx.fill()
    for i in range(4):
        yy = -14 + i * 9; w = 60 + 40 * math.sin(t * 4 + i * 2); P.line(ctx, [(-w + 20 * i - 30, yy), (w + 20 * i - 30, yy)], 4, (1, 1, 1, 0.85))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
def sweat(ctx, x, y, t, s=1.0):
    for i in range(3):
        k = (t * 0.9 + i / 3) % 1; S.droplet(ctx, x + (-150 if i % 2 else 140) * s, y + (k * 190 - 230) * s, 15 * s, 1.2, 1 - k)

N1 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.25, mood="happy", pose="up", look=(0, -1)))])
def s_claim(c, t):
    desert(c, t, t * 0.5)
    with c.plane() as ctx:
        S.shadow(ctx, 540, 1560, 230, 26, 0.4); N1.draw(c, t); sweat(ctx, 540, 1560, t, 1.3)
P2 = Actor("pip", [(None, dict(x=270, y=1530, s=1.5, mood="deadpan", pose="point_r", look=(0.7, -0.8)))])
def s_fact(c, t):
    desert(c, t)
    with c.plane() as ctx:
        S.shadow(ctx, 270, 1530, 170, 24, 0.4); P2.draw(c, t); k = c.on("fact", "sky"); S.arrow(ctx, 640, 420, 560, 880, ease(prog(t, c.w("fact", "sky") - 0.15, c.w("fact", "sky") + 0.3)), 34, YELLOW); P.say(ctx, "sky", 640, 350, k, 110, SKYB); P.say(ctx, "also sky", 760, 1080, c.on("fact", "sky", 0.4), 80, SKYB)

GR = 1330; X0, M, H0 = 600, 1.12, 34                         # road level, bounce point, far slope, closest approach
def ray(x):
    return GR - math.sqrt((M * (x - X0)) ** 2 + H0 ** 2)
EX = 312; EY = ray(EX)
def side(c, t, heat=1.0, tag=True):
    ctx = c.ctx
    with c.plane() as ctx:
        ctx.rectangle(-200, -200, W + 400, H + 400); ctx.set_source(lin(0, 0, 0, GR, (0, (0.16, 0.56, 0.93)), (1, (0.84, 0.95, 0.99)))); ctx.fill()
        ctx.rectangle(-200, GR - 330, W + 400, 330); ctx.set_source(lin(0, GR - 330, 0, GR, (0, (1, 0.72, 0.30), 0.0), (0.6, (1, 0.55, 0.25), 0.45 * heat), (1, (1, 0.25, 0.12), 0.92 * heat))); ctx.fill()
        for i in range(12):                                   # rising heat
            k = (t * 0.6 + i * 0.37) % 1; x = 40 + i * 92; ctx.new_path(); [ctx.line_to(x + 12 * math.sin(j * 0.7 + t * 5 + i), GR - 20 - k * 210 - j * 9) for j in range(9)]; ctx.set_source_rgba(1, 0.95, 0.75, 0.7 * heat * math.sin(k * math.pi)); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
        ctx.rectangle(-200, GR, W + 400, 800); ctx.set_source(lin(0, GR, 0, GR + 520, (0, (0.32, 0.30, 0.36)), (1, (0.14, 0.14, 0.20)))); ctx.fill(); ctx.rectangle(-200, GR, W + 400, 13); ctx.set_source_rgb(*INK); ctx.fill()
        for i in range(-1, 6):
            D.rrect(ctx, i * 260, GR + 60, 150, 20, 10); ctx.set_source_rgb(1, 0.82, 0.25); ctx.fill()
def draw_ray(ctx, k, t, col=(0.10, 0.55, 1.0)):
    """Light from the sky, right to left; k = how far it has got."""
    xs = [1130 - (1130 - EX) * k * i / 60 for i in range(61)]; pts = [(x, ray(x)) for x in xs]; P.line(ctx, pts, 20, WHITE, 8); P.line(ctx, pts, 11, col)
    if k < 1:
        P.sparkle(ctx, *pts[-1], 60, 1, (1, 1, 0.7))
    else:
        for i in range(3):
            q = (t * 0.7 + i / 3) % 1; x = 1130 - (1130 - EX) * q; P.oval(ctx, x, ray(x), 17, 17, (1, 1, 0.75), 6)
def viewer(c, t, mood="neutral", who="noodle"):
    ctx = c.ctx; s = 1.72; S.shadow(ctx, EX - 80, GR, 210, 20, 0.35); D.noodle(ctx, EX - 80, GR + 6, s=s, t=0, mouth=c.tl.mouth("noodle", t), mood=mood, look=(1, 0.35), pose="rest")
def s_bake(c, t):
    k = ease(prog(t, c.w("bake", "bakes") - 0.1, c.w("bake", "bakes") + 0.8)); h = ease(prog(t, c.w("bake", "air") - 0.5, c.w("bake", "air") + 0.4)); side(c, t, h)
    with c.plane() as ctx:
        S.glow(ctx, 540, 380, 480, (1, 0.95, 0.6), 0.9)
        for i in range(12):
            q = i * TAU / 12 + t * 0.4; P.line(ctx, [(540 + 190 * math.cos(q), 380 + 190 * math.sin(q)), (540 + 245 * math.cos(q), 380 + 245 * math.sin(q))], 22, YELLOW, 7)
        P.oval(ctx, 540, 380, 160, 160, (1, 0.88, 0.35), 12)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 55, 360, 34, (0, 0.8), (0.4, 0.25, 0.1), 0.5)
        P.path(ctx, "M 490 430 C 515 465 565 465 590 430"); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        for i, x in enumerate((230, 540, 850)):
            S.arrow(ctx, 540 + (x - 540) * 0.55, 660, x, GR - 60, k, 34, YELLOW)
        ctx.rectangle(-200, GR + 13, W + 400, 60); ctx.set_source_rgba(1, 0.25, 0.10, 0.75 * k); ctx.fill()
        P.say(ctx, "road: 143°F", 540, GR + 170, c.on("bake", "road"), 84, (1, 0.62, 0.45)); P.say(ctx, "hot air", 250, GR - 130, c.on("bake", "air"), 76, (1, 0.80, 0.45)); P.say(ctx, "air up here: 87°F", 700, 850, c.on("bake", "air", 0.3), 60, WHITE)
def base_ray(c, t, mood="neutral"):
    side(c, t)
    with c.plane():
        viewer(c, t, mood)
def s_bend(c, t):
    base_ray(c, t)
    with c.plane() as ctx:
        a = c.w("bend", "coming"); k = ease(prog(t, a, c.w("bend", "eye") + 0.1)); draw_ray(ctx, k, t) if t > a else None
        P.say(ctx, "sky light", 820, 640, c.on("bend", "sky"), 80, SKYB); P.say(ctx, "hot air", 860, GR - 60, 1, 60, (1, 0.80, 0.45)); P.say(ctx, "curves up", 600, GR + 130, c.on("bend", "curves"), 84, YELLOW)
        P.say(ctx, "bend drawn extra big", 540, 270, c.on("bend", "bends"), 50, WHITE)
def dashed(ctx, k):
    x1 = X0 + 62; P.line(ctx, [(EX + 30, EY + 30 * M), (lerp(EX + 30, x1, k), lerp(EY + 30 * M, GR + 60, k))], 12, (1, 0.35, 0.25), 5, [6, 30])
def s_road(c, t):
    base_ray(c, t, "shocked")
    with c.plane() as ctx:
        draw_ray(ctx, 1, t); k = ease(prog(t, c.w("road", "came") - 0.3, c.w("road", "road"))); dashed(ctx, k) if k > 0.02 else None; P.shout(ctx, "?", X0 + 130, GR + 140, c.on("road", "road"), 200, YELLOW)
def s_paint(c, t):
    """The brain with a brush, painting a patch of sky."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.42, 0.14, 0.44)), (1, (0.14, 0.05, 0.24)))); ctx.fill(); a = c.w("paint", "paints"); q = ease(prog(t, a - 0.1, a + 1.1))
    with c.plane() as ctx:
        ctx.rectangle(-200, 1240, W + 400, 900); ctx.set_source(lin(0, 1240, 0, 1700, (0, (0.36, 0.34, 0.42)), (1, (0.16, 0.16, 0.22)))); ctx.fill(); ctx.rectangle(-200, 1240, W + 400, 12); ctx.set_source_rgb(*INK); ctx.fill()
        P.brain(ctx, 540, 640, t, 0.5, 1.1)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 108, 610, 58, (lerp(-.5, .6, q) if q else 0, 0.7 * (q > 0)), (0.45, 0.30, 0.18), 0.45)
        P.path(ctx, "M 480 760 C 510 800 570 800 600 760"); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke(); s = c.on("paint", "straight"); 
        if t < a - 0.1:
            S.arrow(ctx, 200, 1080, 880, 1080, min(1, s), 40, YELLOW); P.say(ctx, "light goes straight", 540, 960, s, 72, WHITE)
        if q > 0:
            ctx.save(); ctx.rectangle(180, 1200, 720 * q, 400); ctx.clip(); puddle(ctx, 540, 1400, 2.05, t); ctx.restore(); bx, by = 190 + 700 * q, 1390 + 40 * math.sin(q * 26) * (q < 1)
            if q < 1:
                P.line(ctx, [(bx, by), (bx + 120, by - 300)], 26, (0.80, 0.52, 0.26), 8); P.path(ctx, f"M {bx - 34} {by - 60} L {bx + 60} {by - 40} L {bx - 6} {by + 40} Z"); P.ink(ctx, SKYB, 9)
        P.say(ctx, "a piece of sky", 540, 1080, c.on("paint", "sky"), 84, SKYB)
def s_run(c, t):
    q = max(0, t - c.w("run", "run") + 0.3); desert(c, t, q * 3.2)
    with c.plane() as ctx:
        b = abs(math.sin(q * 13)) * 50 if q else 0; S.shadow(ctx, 540, 1540, 210, 26, 0.4); D.noodle(ctx, 540, 1540 - b, s=1.25, t=t, mouth=c.tl.mouth("noodle", t), mood="happy", look=(0, -1), pose=((-90, 60 * math.sin(q * 13)), (90, -60 * math.sin(q * 13))), rot=0.08 * math.sin(q * 13)); sweat(ctx, 540, 1540, t, 1.3)
P8 = Actor("pip", [(None, dict(x=250, y=1560, s=1.3, mood="smug", pose="point_r", look=(0.7, -0.8)))])
def s_flat(c, t):
    a = c.w("flat", "you")
    if t < a - 0.08:
        desert(c, t, 1.5 + (t - c.t0) * 3.2)
        with c.plane() as ctx:
            P8.draw(c, t); P.say(ctx, "same distance away", 580, 1060, c.on("flat", "runs"), 70, YELLOW)
        return
    side(c, t); f = c.w("flat", "flat")
    with c.plane() as ctx:
        P.eye(ctx, EX - 48, EY - 16, 74, (0.8, 0.6 if t < f else 0.1), (0.55, 0.35, 0.18)); draw_ray(ctx, 1, t); P.say(ctx, "flat look: sky", 720, 600, c.on("flat", "flat"), 72, SKYB)
        k = ease(prog(t, a, a + 0.4)); x1, y1 = EX + 40, GR - 6; P.line(ctx, [(EX - 40, EY + 62), (lerp(EX - 40, x1, k), lerp(EY + 62, y1, k))], 16, (0.75, 0.75, 0.82), 6)
        P.say(ctx, "steep look: just road", 390, GR + 130, c.on("flat", "look"), 66, WHITE); P.say(ctx, "not to scale", 850, 300, 1, 46, WHITE)
def s_real(c, t):
    desert(c, t)
    with c.plane() as ctx:
        k = ease_out(prog(t, c.t0, c.t0 + 0.35)); y0 = lerp(1900, 1010, k); D.rrect(ctx, 200, y0 - 400, 680, 1040, 70); D.fill_stroke(ctx, (0.10, 0.11, 0.18), lw=14); ctx.save(); D.rrect(ctx, 232, y0 - 360, 616, 960, 40); ctx.clip(); ctx.translate(540, y0); ctx.scale(1.5, 1.5); ctx.translate(-540, -(HZ + 60))
        ctx.rectangle(0, 0, W, HZ); ctx.set_source(lin(0, 500, 0, HZ, (0, (0.20, 0.60, 0.95)), (1, (0.88, 0.96, 0.98)))); ctx.fill(); P.path(ctx, f"M 330 {HZ + 2} L 380 {HZ - 90} L 520 {HZ - 90} L 580 {HZ + 2} Z"); ctx.set_source_rgb(0.88, 0.54, 0.40); ctx.fill(); ctx.rectangle(0, HZ, W, 900); ctx.set_source_rgb(0.96, 0.74, 0.48); ctx.fill()
        P.path(ctx, f"M 530 {HZ} L 550 {HZ} L {road_x(1500, 1)} 1500 L {road_x(1500, -1)} 1500 Z"); ctx.set_source_rgb(0.34, 0.33, 0.39); ctx.fill(); puddle(ctx, 540, HZ + 62, 0.95, t); ctx.restore()
        cl = c.w("real", "camera"); fl = max(0, 1 - abs(t - cl) / 0.14)
        if fl > 0:
            ctx.rectangle(-200, -200, W + 400, H + 400); ctx.set_source_rgba(1, 1, 1, 0.75 * fl); ctx.fill()
        P.oval(ctx, 540, y0 + 520, 52, 52, WHITE, 10); P.say(ctx, "real light", 540, y0 - 500, c.on("real", "real"), 90, YELLOW); P.say(ctx, "got it!", 700, y0 + 330, c.on("real", "camera", 0.15), 76, SKYB)
N10 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.25, mood="worried", pose="shrug", look=(0, 0))), (("loop", "drink", 0.5), dict(look=(0, -1), mood="happy", pose="up"))])
def s_loop(c, t):
    desert(c, t)
    with c.plane() as ctx:
        S.shadow(ctx, 540, 1560, 230, 26, 0.4); N10.draw(c, t); sweat(ctx, 540, 1560, t, 1.3)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 960), (1.12, 540, 980))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 960), (1.06, 560, 940)), "left"),
    Shot(("bake", -0.08), s_bake, ((1.0, 540, 940), (1.05, 540, 1000)), "up"),
    Shot(("bend", -0.08), s_bend, ((1.0, 540, 940), (1.04, 540, 960)), "zoom"),
    Shot(("road", -0.05), s_road, ((1.04, 540, 960), (1.10, 520, 1020))),
    Shot(("paint", -0.08), s_paint, ((1.0, 540, 960), (1.05, 540, 980)), "iris"),
    Shot(("run", -0.08), s_run, ((1.0, 540, 960), (1.06, 540, 960)), "right"),
    Shot(("flat", -0.05), s_flat, ((1.0, 540, 960), (1.0, 540, 960))),
    Shot(("real", -0.08), s_real, ((1.0, 540, 960), (1.05, 540, 980)), "left"),
    Shot(("loop", -0.08), s_loop, ((1.12, 540, 980), (1.0, 540, 960)), "down"),
], cap_y=1690, shakes=[], beats=[("claim", "finally"), ("claim", "saved"), ("fact", "sky"), ("bake", "road"), ("bake", "bakes"), ("bake", "air"), ("bend", "bends"), ("bend", "coming"), ("bend", "sky"), ("bend", "curves"), ("bend", "eye"), ("road", "came"), ("road", "road"), ("paint", "straight"), ("paint", "paints"), ("paint", "sky"), ("run", "run"), ("flat", "runs"), ("flat", "you"), ("flat", "look"), ("flat", "flat"), ("real", "real"), ("real", "camera"), ("loop", "drink")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
