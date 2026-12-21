"""BO-155 (Wed Apr 28 2027): the tallest wave ever recorded: Lituya Bay, Alaska, July 9, 1958.

Claim: a magnitude 7.8 earthquake shook about 40 million cubic yards (90 million tons) of rock into the bay. The water ran 1,720 ft (524 m) up
the slope across from it and stripped the trees. That is the splash height on land, not the height of the wave out in the bay. A father
and his seven-year-old son rode it out in a fishing boat. Five people died that night. Told plainly, no jokes.
Sources: D. J. Miller, "Giant Waves in Lituya Bay, Alaska", USGS Professional Paper 354-C (1960); Alaska Earthquake Center; NASA Earth
Observatory, "Lituya Bay". Empire State Building 1,454 ft to the tip. All heights in the comparison are drawn to one scale.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

WAVE, ESB = 1720, 1454; assert round(WAVE * 0.3048) == 524
META = dict(id="BO-155", hook="HIGHER THAN THIS\n*SKYSCRAPER*", hook_out=2.6, hook_y=210, bpm=92, peak="tall", clean_audio=True,
            next_tease="Want to see a hole in your hand?")
SCRIPT = [
    ("pip", "One wave climbed higher than the Empire State Building.", {"id": "claim"}),
    ("pip", "It was July ninth, nineteen fifty-eight. Lituya Bay, Alaska.", {"id": "where"}),
    ("pip", "A huge earthquake shook a mountainside loose. Ninety million tons of rock fell into the water.", {"id": "rock"}),
    ("pip", "The water had nowhere to go but up. It raced up the slope across the bay.", {"id": "up"}),
    ("pip", "It stopped one thousand seven hundred and twenty feet up. Every tree below that line was gone.", {"id": "tall"}),
    ("noodle", "Was anyone out there?", {"id": "ask"}),
    ("pip", "A father and his seven-year-old son, in a fishing boat. The wave snapped their anchor chain and lifted them up.", {"id": "boat"}),
    ("pip", "They rode it out, and lived. Five people that night did not.", {"id": "lived"}),
    ("pip", "So if you're by the sea and the ground shakes hard, don't wait. Climb.", {"id": "safe"}),
    ("noodle", "Don't wait. Climb.", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("where", "whoosh", -0.1), ("rock", "riser", 0.6), ("up", "whoosh", -0.1), ("tall", "ding", 0.1), ("boat", "whoosh", -0.1), ("safe", "pop")]
DUSK = ((0.10, 0.12, 0.30), (0.96, 0.56, 0.42)); SEA = ((0.18, 0.46, 0.62), (0.03, 0.12, 0.26)); ROCK = (0.34, 0.30, 0.42)


def sky(ctx, y=1300):
    ctx.rectangle(-300, -300, W + 600, H + 600); ctx.set_source(lin(0, 0, 0, y, (0, DUSK[0]), (0.55, (0.45, 0.26, 0.46)), (1, DUSK[1]))); ctx.fill()
def ridge(ctx, y, h, seed, col, x0=-300, x1=1380, step=120, snow=False):
    r = S.rng(seed); pts = [(x, y - h * r.uniform(0.45, 1)) for x in range(x0, x1 + step, step)]; ctx.new_path(); ctx.move_to(x0, y + 400); [ctx.line_to(*p) for p in pts]; ctx.line_to(x1 + step, y + 400); ctx.close_path(); ctx.set_source(lin(0, y - h, 0, y, (0, tuple(min(1, k * 1.5 + .12) for k in col) if snow else col), (0.45, col), (1, tuple(k * .7 for k in col)))); ctx.fill()
def tree(ctx, x, y, s, a=0.0, col=(0.10, 0.28, 0.26)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); P.path(ctx, f"M {-24 * s} 0 L 0 {-86 * s} L {24 * s} 0 Z"); ctx.set_source_rgb(*col); ctx.fill(); ctx.restore()
def water(ctx, y, t, amp=8, a=1.0, v=2.0):
    ctx.new_path(); ctx.move_to(-300, H + 300); [ctx.line_to(x, y + amp * math.sin(x * 0.013 + t * v) + amp * .5 * math.sin(x * 0.031 - t * v * 1.3)) for x in range(-300, W + 320, 20)]; ctx.line_to(W + 320, H + 300); ctx.close_path(); ctx.set_source(lin(0, y, 0, y + 620, (0, SEA[0], a), (1, SEA[1], a))); ctx.fill_preserve(); ctx.set_source_rgba(0.85, 0.95, 1, 0.65); ctx.set_line_width(6); ctx.stroke()
def boat(ctx, x, y, s, rot=0.0, lamp=True):
    """A small trolling boat."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if lamp:
        S.glow(ctx, 6, -150, 150, (1, 0.85, 0.5), 0.9)
    P.line(ctx, [(-60, -60), (-60, -330)], 11, (0.72, 0.56, 0.40), 5); P.line(ctx, [(-60, -300), (-190, -190)], 7, (0.72, 0.56, 0.40), 4); P.line(ctx, [(-60, -300), (150, -80)], 4, WHITE)
    P.path(ctx, "M -40 -66 L -40 -176 L 82 -176 L 96 -66 Z"); P.ink(ctx, (0.96, 0.95, 0.90), 9); D.rrect(ctx, -20, -152, 38, 46, 6); D.fill_stroke(ctx, (1, 0.86, 0.45), lw=6); D.rrect(ctx, 32, -152, 38, 46, 6); D.fill_stroke(ctx, (1, 0.86, 0.45), lw=6); P.line(ctx, [(-52, -180), (92, -180)], 14, (0.80, 0.26, 0.26), 6)
    P.path(ctx, "M -200 -76 C -190 -20 -160 26 -130 40 L 130 40 C 180 20 220 -40 236 -96 C 150 -66 -60 -58 -200 -76 Z"); P.ink(ctx, lin(0, -90, 0, 40, (0, (0.24, 0.52, 0.66)), (0.6, (0.14, 0.32, 0.46)), (0.61, (0.74, 0.22, 0.22)), (1, (0.50, 0.12, 0.14))), 11); ctx.restore()

BASE, FT = 1500, 1000 / 1720                                  # one scale for everything: 1,000 px = 1,720 ft
def esb(ctx, x, col=(0.86, 0.80, 0.74)):
    f = lambda a, b, w: (x - w / 2, BASE - b * FT, w, (b - a) * FT)
    for a, b, w in ((0, 120, 250), (120, 330, 206), (330, 950, 158), (950, 1050, 122), (1050, 1250, 60)):
        X, Y, ww, hh = f(a, b, w); ctx.rectangle(X, Y, ww, hh); ctx.set_source(lin(X, 0, X + ww, 0, (0, tuple(k * .72 for k in col)), (0.35, col), (1, tuple(k * .56 for k in col)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        for i in range(int(ww // 20) - 1):
            for j in range(int(hh // 26)):
                if (i * 7 + j * 5 + int(w)) % 4 < 2:
                    ctx.rectangle(X + 14 + i * 20, Y + 10 + j * 26, 9, 14); ctx.set_source_rgba(1, 0.86, 0.50, 0.95); ctx.fill()
    P.line(ctx, [(x, BASE - 1250 * FT), (x, BASE - ESB * FT)], 9, (0.8, 0.8, 0.85), 5)
def compare(c, t, k, labels=0.0):
    """Building and slope on one scale; k = how far the water has run up (1 = 1,720 ft)."""
    with c.plane(0.6) as ctx:
        sky(ctx); ridge(ctx, 1350, 420, 3, (0.42, 0.30, 0.48))
    with c.plane() as ctx:
        top = BASE - 2150 * FT; P.path(ctx, f"M 560 {BASE + 20} C 660 {BASE - 200} 760 {BASE - 620} 900 {BASE - 1000} L 1000 {top} L 1500 {top - 80} L 1500 {BASE + 20} Z"); P.ink(ctx, lin(560, 0, 1100, 0, (0, (0.52, 0.42, 0.50)), (1, (0.30, 0.24, 0.36))), 11)
        ex = lambda ft: 560 + 420 * (clamp(ft, 0, 2200) / 2150) ** 0.62
        for i in range(60):                                   # forest, gone below the water line
            r = S.rng(100 + i); ft = 60 + i * 35; x = ex(ft) + r.uniform(20, 200); y = BASE - ft * FT + r.uniform(0, 30)
            if ft > k * WAVE:
                tree(ctx, x, y, 0.8, 0.0, (0.09, 0.27, 0.25))
        if k > 0:                                             # water climbing the slope
            y = BASE - WAVE * k * FT; n = 24; ctx.new_path(); ctx.move_to(430, BASE + 14); [ctx.line_to(ex(WAVE * k * i / n) - 70 * (1 - i / n) - 16 + 9 * math.sin(i * 1.9 + t * 9), BASE - WAVE * k * i / n * FT) for i in range(n + 1)]; [ctx.line_to(ex(WAVE * k * i / n) + 26, BASE - WAVE * k * i / n * FT) for i in range(n, -1, -1)]; ctx.close_path(); ctx.set_source(lin(0, y, 0, BASE, (0, (0.80, 0.95, 1)), (0.3, (0.40, 0.74, 0.92)), (1, (0.12, 0.38, 0.58)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke(); tx = ex(WAVE * k)
            if k < 1:
                for i in range(12):
                    q = (t * 2 + i / 12) % 1; S.droplet(ctx, tx - 20 - 150 * q * math.sin(i * 1.7), y - 170 * q * (0.4 + (i % 3) * .3) + 150 * q * q, 17, 1, 1 - q)
        esb(ctx, 270); water(ctx, BASE, t, 6)
        if labels > 0:
            y = BASE - WAVE * FT; P.line(ctx, [(60, y), (lerp(60, 1040, min(1, labels)), y)], 7, YELLOW, 4, [22, 20]); P.say(ctx, "1,454 ft", 260, BASE - ESB * FT - 60 + 200, labels, 60, WHITE)
def s_claim(c, t):
    compare(c, t, ease(prog(t, 0.0, 2.4)) * 0.97 + 0.03, c.on("claim", "empire") * 0.0)
def bay_wide(c, t, fall=0.0, wave=0.0, shake=0.0):
    """Head of the bay seen from the water."""
    dx = shake * 9 * math.sin(t * 53)
    with c.plane(0.5) as ctx:
        sky(ctx, 1200); ridge(ctx, 1080, 620, 11, (0.40, 0.34, 0.56), snow=True)
    with c.plane() as ctx:
        P.path(ctx, f"M {560 + dx} 1260 L {700 + dx} 640 L {830 + dx} 420 L {960 + dx} 330 L 1500 180 L 1500 1300 Z"); ctx.set_source(lin(560, 0, 1200, 0, (0, (0.36, 0.28, 0.40)), (1, (0.20, 0.17, 0.30)))); ctx.fill()
        P.path(ctx, f"M {700 + dx} 640 L {830 + dx} 420 L {960 + dx} 330 L {1010 + dx} 620 L {860 + dx} 1000 L {690 + dx} 900 Z"); ctx.set_source(lin(700, 400, 1000, 900, (0, (0.62, 0.40, 0.40)), (1, (0.40, 0.24, 0.32)))); ctx.fill()
        P.path(ctx, "M -300 1300 L -300 520 L 40 640 L 220 900 L 380 1130 L 470 1280 Z"); ctx.set_source(lin(-100, 0, 470, 0, (0, (0.10, 0.17, 0.24)), (1, (0.20, 0.28, 0.32)))); ctx.fill()
        for i in range(26):
            r = S.rng(40 + i); x = -40 + i * 18; y = 690 + (x + 40) * 1.12 + r.uniform(-10, 120); tree(ctx, x, y, 0.85)
        for i in range(20):                                   # falling rock
            r = S.rng(60 + i); k = clamp(fall * 1.5 - r.uniform(0, 0.5), 0, 1)
            x = lerp(r.uniform(740, 980), r.uniform(560, 860), k) + dx; y = lerp(r.uniform(430, 860), 1290, k * k); s = r.uniform(30, 78)
            if 0 < k < 1:
                ctx.save(); ctx.translate(x, y); ctx.rotate(k * 5 + i); P.path(ctx, f"M {-s} {s * .3} L {-s * .5} {-s * .8} L {s * .4} {-s * .9} L {s} 0 L {s * .4} {s * .8} L {-s * .5} {s * .7} Z"); P.ink(ctx, (0.50, 0.36, 0.40), 8); ctx.restore()
        if fall > 0.35:                                       # splash where it lands
            q = min(1, (fall - 0.35) * 1.8); P.path(ctx, f"M 500 1310 C {540 - 60 * q} {1290 - 260 * q} {600 - 40 * q} {1290 - 420 * q} {650} {1290 - 330 * q} C 700 {1290 - 560 * q} 760 {1290 - 520 * q} {780 + 30 * q} {1290 - 300 * q} C {840 + 50 * q} {1290 - 380 * q} {900 + 40 * q} {1290 - 160 * q} 930 1310 Z"); P.ink(ctx, lin(0, 1290 - 500 * q, 0, 1310, (0, (0.93, 0.98, 1)), (1, (0.36, 0.66, 0.82))), 9)
        water(ctx, 1280, t, 9 + 22 * shake)
def s_where(c, t):
    bay_wide(c, t)
    with c.plane() as ctx:
        boat(ctx, 300, 1440 + 8 * math.sin(t * 2), 0.55, 0.02 * math.sin(t * 1.7)); P.say(ctx, "July 9, 1958", 540, 260, c.on("where", "july"), 84, YELLOW); P.say(ctx, "Lituya Bay, Alaska", 540, 400, c.on("where", "lituya"), 84, WHITE)
def s_rock(c, t):
    a = c.w("rock", "loose"); fall = prog(t, a, a + 2.6); bay_wide(c, t, fall, 0, prog(t, c.w("rock", "huge") - 0.1, c.w("rock", "huge") + 0.2) * (1 - 0.6 * fall))
    with c.plane() as ctx:
        P.say(ctx, "magnitude 7.8", 540, 250, c.on("rock", "earthquake"), 84, YELLOW); P.say(ctx, "90 million tons of rock", 540, 390, c.on("rock", "million"), 74, WHITE)
def s_up(c, t):
    compare(c, t, 0.03 + 0.75 * ease(prog(t, c.w("up", "up") - 0.2, c.t1 + 0.2)))
    with c.plane() as ctx:
        S.arrow(ctx, 520, 1330, 640, 860, ease(prog(t, c.w("up", "up") - 0.1, c.w("up", "up") + 0.4)), 44, YELLOW)
def s_tall(c, t):
    k = 0.78 + 0.22 * ease_out(prog(t, c.t0, c.w("tall", "seven"))); compare(c, t, k, prog(t, c.w("tall", "seven") - 0.1, c.w("tall", "seven") + 0.4))
    with c.plane() as ctx:
        P.shout(ctx, "1,720 ft", 540, 330, c.on("tall", "seven"), 190, YELLOW); P.say(ctx, "trees gone", 800, 1180, c.on("tall", "tree"), 66, WHITE)
N6 = Actor("noodle", [(None, dict(x=300, y=1560, s=1.2, mood="worried", pose="rest", look=(0.8, -0.3)))]); P6 = Actor("pip", [(None, dict(x=800, y=1560, s=1.2, mood="deadpan", pose="rest", look=(-0.7, -0.2)))])
def s_ask(c, t):
    bay_wide(c, t)
    with c.plane() as ctx:
        P.path(ctx, "M -300 1500 C 200 1460 800 1470 1400 1510 L 1400 2300 L -300 2300 Z"); ctx.set_source(lin(0, 1480, 0, 1900, (0, (0.42, 0.36, 0.42)), (1, (0.16, 0.14, 0.22)))); ctx.fill(); N6.draw(c, t); P6.draw(c, t)
def s_boat(c, t):
    a = c.w("boat", "snapped"); k = ease(prog(t, a, c.w("boat", "lifted") + 0.5)); calm = 1420; yb = lerp(calm, 880, k) + 10 * math.sin(t * 2.2); rot = -0.38 * math.sin(k * math.pi) - 0.10 * k + 0.03 * math.sin(t * 2)
    with c.plane(0.5) as ctx:
        sky(ctx, 1200); ridge(ctx, 1100, 420, 21, (0.36, 0.32, 0.54), snow=True)
    with c.plane() as ctx:
        ctx.new_path(); ctx.move_to(-300, H + 300)
        for x in range(-300, W + 320, 20):
            ctx.line_to(x, lerp(calm + 30, 900 + 330 * ((x - 540) / 600) ** 2 * (0.6 if x < 540 else 1.3), k) + 9 * math.sin(x * 0.014 + t * 2.4))
        ctx.line_to(W + 320, H + 300); ctx.close_path(); ctx.set_source(lin(0, 880, 0, 1800, (0, SEA[0]), (1, SEA[1]))); ctx.fill_preserve(); ctx.set_source_rgba(0.9, 0.97, 1, 0.9); ctx.set_line_width(12); ctx.stroke()
        s = prog(t, a, a + 0.25); bx, by = 540 + 170, yb - 10    # anchor chain: taut, then broken
        for i in range(12):
            u = i / 11; x, y = lerp(bx, 900, u), lerp(by, 1860, u)
            if s > 0:
                y += (260 * (t - a) if i > 4 else 40 * (t - a) * i) * 1.0; x += 30 * (t - a) * (1 if i > 4 else -1)
            P.oval(ctx, x, y, 13, 21, None, rot=0.35 if i % 2 else -0.5); ctx.set_source_rgb(0.80, 0.84, 0.90); ctx.set_line_width(8); ctx.stroke()
        boat(ctx, 540, yb, 1.15, rot); P.say(ctx, "father + son, age 7", 540, 330, c.on("boat", "father"), 80, WHITE); P.say(ctx, "chain snapped", 700, 1500, c.on("boat", "snapped"), 70, YELLOW)
def s_lived(c, t):
    """Quiet night water: one lit boat, then five lights."""
    f = c.w("lived", "five")
    with c.plane(0.5) as ctx:
        ctx.rectangle(-300, -300, W + 600, H + 600); ctx.set_source(lin(0, 0, 0, 1300, (0, (0.03, 0.05, 0.16)), (1, (0.20, 0.20, 0.40)))); ctx.fill(); r = S.rng(8)
        for i in range(90):
            P.oval(ctx, r.uniform(0, W), r.uniform(60, 1000), 3, 3, (1, 1, 1, 0.35 + 0.35 * math.sin(t * 2 + i)), 0)
        ridge(ctx, 1200, 330, 21, (0.10, 0.11, 0.24))
    with c.plane() as ctx:
        water(ctx, 1240, t, 7, 1, 1.2); boat(ctx, 540, 1370 + 7 * math.sin(t * 1.6), 0.95, 0.02 * math.sin(t * 1.3))
        for i in range(5):
            k = ease(prog(t, f + i * 0.12, f + i * 0.12 + 0.6)); x = 260 + i * 140; y = 640 - 26 * k - 14 * math.sin(i * 1.3)
            if k > 0:
                S.glow(ctx, x, y, 90 * k, (1, 0.86, 0.55), 0.9 * k); P.oval(ctx, x, y, 11 * k, 11 * k, (1, 0.95, 0.80), 0)
def s_safe(c, t):
    """Coast, uphill arrow."""
    k = ease(prog(t, c.w("safe", "climb") - 0.3, c.w("safe", "climb") + 0.5)); sh = prog(t, c.w("safe", "shakes") - 0.1, c.w("safe", "shakes") + 0.1) * (1 - prog(t, c.w("safe", "don't") - 0.1, c.w("safe", "don't") + 0.2)); dx = 10 * sh * math.sin(t * 55)
    with c.plane(0.5) as ctx:
        ctx.rectangle(-300, -300, W + 600, H + 600); ctx.set_source(lin(0, 0, 0, 1400, (0, (0.30, 0.62, 0.88)), (1, (0.99, 0.88, 0.72)))); ctx.fill()
    with c.plane() as ctx:
        water(ctx, 1460, t, 10); P.path(ctx, f"M {-300 + dx} 1560 L {330 + dx} 1500 C {560 + dx} 1380 {700 + dx} 1000 {860 + dx} 760 C {930 + dx} 660 1100 620 1500 600 L 1500 2300 L -300 2300 Z"); P.ink(ctx, lin(0, 700, 0, 1700, (0, (0.44, 0.74, 0.44)), (1, (0.86, 0.72, 0.46))), 12)
        for i in range(9):
            tree(ctx, 760 + i * 44 + dx, 1000 - i * 34 + 60 * (i % 2), 1.3, 0.05 * sh * math.sin(t * 40 + i), (0.14, 0.46, 0.36))
        x, y = lerp(300, 930, k), lerp(1510, 665, k ** 0.75) - 30 * abs(math.sin(k * 14)); D.noodle(ctx, x + dx, y, s=0.95, t=t, mouth=0, mood="worried" if k < 1 else "neutral", look=(0.7, -0.6 if k < 1 else 0.4), pose="rest")
        S.arrow(ctx, 380, 1290, 690, 780, prog(t, c.w("safe", "climb") - 0.4, c.w("safe", "climb")), 46, YELLOW); P.say(ctx, "strong shaking?", 400, 330, c.on("safe", "ground"), 78, WHITE); P.say(ctx, "go high, right away", 440, 470, c.on("safe", "don't"), 78, YELLOW)
N10 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.7, mood="neutral", pose="rest", look=(0, 0)))])
def s_loop(c, t):
    with c.plane(0.5) as ctx:
        ctx.rectangle(-300, -300, W + 600, H + 600); ctx.set_source(lin(0, 0, 0, 1400, (0, (0.30, 0.62, 0.88)), (1, (0.99, 0.88, 0.72)))); ctx.fill(); water(ctx, 1010, t, 6)
    with c.plane() as ctx:
        P.path(ctx, "M -300 1480 C 200 1420 800 1420 1400 1480 L 1400 2300 L -300 2300 Z"); P.ink(ctx, lin(0, 1430, 0, 1900, (0, (0.44, 0.74, 0.44)), (1, (0.20, 0.44, 0.30))), 12); [tree(ctx, x, 1470, 2.6, 0, (0.14, 0.46, 0.36)) for x in (70, 190, 900, 1020)]; N10.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 960), (1.05, 560, 930))),
    Shot(("where", -0.08), s_where, ((1.0, 540, 960), (1.05, 540, 980)), "left"),
    Shot(("rock", -0.05), s_rock, ((1.05, 540, 980), (1.14, 640, 960))),
    Shot(("up", -0.08), s_up, ((1.0, 540, 960), (1.05, 580, 960)), "right"),
    Shot(("tall", -0.05), s_tall, ((1.0, 540, 960), (1.0, 540, 960))),
    Shot(("ask", -0.08), s_ask, ((1.0, 540, 1050), (1.05, 540, 1090)), "left"),
    Shot(("boat", -0.08), s_boat, ((1.0, 540, 960), (1.05, 540, 940)), "zoom"),
    Shot(("lived", -0.08), s_lived, ((1.0, 540, 960), (1.05, 540, 980)), "iris"),
    Shot(("safe", -0.08), s_safe, ((1.0, 540, 960), (1.03, 540, 950)), "up"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1050), (1.05, 540, 1090)), "left"),
], cap_y=1710, shakes=[(("rock", "earthquake"), 1.2, 16), (("boat", "snapped"), 0.4, 14)], beats=[("claim", "empire"), ("where", "july"), ("where", "lituya"), ("rock", "earthquake"), ("rock", "loose"), ("rock", "million"), ("up", "up"), ("up", "raced"), ("tall", "seven"), ("tall", "feet"), ("tall", "tree"), ("boat", "father"), ("boat", "fishing"), ("boat", "snapped"), ("boat", "lifted"), ("lived", "lived"), ("lived", "five"), ("safe", "ground"), ("safe", "shakes"), ("safe", "don't"), ("safe", "climb")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
