"""BO-154 (Tue Apr 27 2027): why your nose runs in the cold (cold-induced rhinorrhea, "skier's nose").

Claim: cold air is dry. The nose warms and wets every breath before it reaches the lungs: even in freezing weather the air at the back of
the nose is about 26 C (79 F) and close to 100 percent humid. In the cold the nose makes extra fluid; what the air cannot take drips out.
It happens to 50 to 90 percent of people.
Source: D. King (University of Queensland), "Why does your nose run when it's cold?", The Conversation / ScienceAlert (read).
It makes up to 300 to 400 mL of fluid a day (1.3 to 1.7 cups). Computed: 26 C = 78.8 F; 14 F to 79 F is +65 F.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

assert round(26 * 9 / 5 + 32) == 79
META = dict(id="BO-154", hook="NOT SICK.\nSTILL *DRIPPING*", hook_out=2.4, hook_y=250, bpm=120, peak="num", clean_audio=True,
            next_tease="How tall is the tallest wave ever recorded?")
SCRIPT = [
    ("noodle", "I'm not even sick! Why is it running?", {"id": "claim"}),
    ("pip", "You don't have a cold. You have the cold.", {"id": "fact"}),
    ("pip", "Winter air is dry. Your lungs can't take it like that.", {"id": "dry"}),
    ("pip", "So your nose is a heater and a humidifier. It warms each breath, and soaks it with water.", {"id": "job"}),
    ("pip", "Even when it's freezing outside, the air at the back of your nose is around seventy-nine degrees, and almost fully damp.", {"id": "num"}),
    ("noodle", "So why the drip?", {"id": "ask"}),
    ("pip", "In the cold, your nose makes extra water, to keep up. The part the air can't take falls out the front.", {"id": "extra"}),
    ("pip", "It happens to at least half of us. It even has a name: skier's nose.", {"id": "name"}),
    ("noodle", "My nose isn't broken. It's working overtime.", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("fact", "pop"), ("dry", "whoosh", -0.1), ("job", "whoosh", -0.1), ("num", "ding_hi", 2.9), ("ask", "pop"), ("extra", "whoosh", -0.1), ("name", "pop"), ("loop", "pop")]
PINK = (1.0, 0.66, 0.56); BLUE, WARM = (0.62, 0.86, 1.0), (1.0, 0.70, 0.42)


def snow(ctx, t, n=60, seed=3, a=0.95):
    r = S.rng(seed)
    for _ in range(n):
        x, y, s = r.uniform(-60, W + 60), r.uniform(0, H), r.uniform(5, 15); yy = (y + t * (90 + s * 14)) % (H + 60) - 30; P.oval(ctx, x + 26 * math.sin(t * 1.4 + y), yy, s, s, (1, 1, 1, a), 0)
def slope(c, t, blur=8):
    """A ski hill in low winter sun."""
    Z.field(c, blur=blur, floor=1380, sky=((0.36, 0.62, 0.92), (0.98, 0.86, 0.84)), hills=((0.70, 0.80, 0.94), (0.86, 0.92, 0.99)), ground=((0.97, 0.99, 1.0), (0.74, 0.84, 0.97)), sun=(1200, 420), sun_col=(1, 0.90, 0.72), clouds=False, tag="ski")
    with c.plane(0.6) as ctx:
        for x, s in ((60, 1.0), (930, 1.25), (1120, 0.9), (-90, 1.3)):
            for j in range(3):
                y = 1390 - j * 105 * s; P.path(ctx, f"M {x - (120 - j * 26) * s} {y} L {x} {y - 170 * s} L {x + (120 - j * 26) * s} {y} Z"); ctx.set_source_rgb(0.16, 0.42, 0.42); ctx.fill(); P.path(ctx, f"M {x - 44 * s} {y - 108 * s} L {x} {y - 170 * s} L {x + 44 * s} {y - 108 * s} L {x + 14 * s} {y - 92 * s} L {x - 12 * s} {y - 112 * s} Z"); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    with c.plane() as ctx:
        snow(ctx, t)
def drip(ctx, x, y, t, per=1.5, s=1.0, fall=330):
    k = (t / per) % 1; g = min(1, k / 0.55); S.droplet(ctx, x, y + 10 * s * g + (0 if k < 0.55 else fall * ((k - 0.55) / 0.45) ** 2), (8 + 17 * g) * s, 1.15 + 0.3 * (k > 0.55), 1)
def nose(ctx, x, y, s, t, drips=True):
    """Noodle's borrowed nose: he gets one for this episode."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.path(ctx, "M -26 -70 C -34 -20 -74 6 -62 40 C -52 66 -22 60 0 52 C 22 60 52 66 62 40 C 74 6 34 -20 26 -70 C 14 -84 -14 -84 -26 -70 Z"); P.ink(ctx, lin(0, -80, 0, 60, (0, (1.0, 0.76, 0.22)), (1, (1.0, 0.36, 0.26))), 8)
    for sd in (-1, 1):
        P.oval(ctx, sd * 25, 42, 13, 9, (0.36, 0.08, 0.10), 0)
    P.oval(ctx, -14, -24, 9, 16, (1, 1, 1, 0.6), 0, 0.2); ctx.restore()
    if drips:
        drip(ctx, x - 25 * s, y + 52 * s, t, 1.5, 1.1 * s)
def ski_noodle(c, t, x, y, s, mood, pose, drips=True):
    ctx = c.ctx; D.noodle(ctx, x, y, s=s, t=t, mouth=c.tl.mouth("noodle", t), mood=mood, look=(0, 0.5), pose=pose); y -= 6 * c.tl.mouth("noodle", t) * s
    P.path(ctx, f"M {x - 116 * s} {y - 236 * s} C {x - 116 * s} {y - 400 * s} {x + 116 * s} {y - 400 * s} {x + 116 * s} {y - 236 * s} Z"); P.ink(ctx, (0.92, 0.26, 0.38), 11); D.rrect(ctx, x - 132 * s, y - 258 * s, 264 * s, 46 * s, 23 * s); D.fill_stroke(ctx, WHITE, lw=10); P.oval(ctx, x, y - 366 * s, 36 * s, 36 * s, WHITE, 10)
    nose(ctx, x, y - 134 * s, 0.62 * s, t, drips)
def s_claim(c, t):
    slope(c, t)
    with c.plane() as ctx:
        S.shadow(ctx, 540, 1560, 270, 28, 0.3); ski_noodle(c, t, 540, 1560, 1.75, "worried", "up")
P2 = Actor("pip", [(None, dict(x=300, y=1540, s=1.7, mood="deadpan", pose="rest", look=(0.5, -0.1))), (("fact", "have", 0.8), dict(pose="point_r", mood="smug"))])
def s_fact(c, t):
    slope(c, t)
    with c.plane() as ctx:
        S.shadow(ctx, 300, 1540, 200, 24, 0.3); P2.draw(c, t); ctx.save(); D.rrect(ctx, 650, 660, 110, 620, 55); D.fill_stroke(ctx, WHITE, lw=13); P.oval(ctx, 705, 1300, 95, 95, (0.30, 0.60, 1.0), 13); D.rrect(ctx, 682, lerp(800, 1130, ease(prog(t, c.t0, c.t0 + 1.2))), 46, 1250 - lerp(800, 1130, ease(prog(t, c.t0, c.t0 + 1.2))), 20); ctx.set_source_rgb(0.30, 0.60, 1.0); ctx.fill(); ctx.restore(); P.say(ctx, "14°F", 890, 1130, c.on("fact", "you", 0.4), 90, BLUE); P.say(ctx, "not a cold: the cold", 540, 480, max(0, c.on("fact", "the")), 76, YELLOW)

def lungs(ctx, x, y, s, br, dry=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + 0.03 * br), s * (1 + 0.03 * br)); P.line(ctx, [(0, -260), (0, -90)], 44, (1, 0.80, 0.76), 9); P.line(ctx, [(0, -90), (-60, -30)], 34, (1, 0.80, 0.76), 9); P.line(ctx, [(0, -90), (60, -30)], 34, (1, 0.80, 0.76), 9)
    for sd in (-1, 1):
        P.path(ctx, f"M {sd * 40} -110 C {sd * 60} -220 {sd * 150} -190 {sd * 190} -20 C {sd * 220} 110 {sd * 210} 190 {sd * 150} 190 C {sd * 90} 190 {sd * 40} 150 {sd * 40} 60 Z"); P.ink(ctx, lin(0, -200, 0, 190, (0, (1, 0.66, 0.68)), (1, (0.92, 0.36, 0.46))), 11); P.eye(ctx, sd * 112, 0, 34, (0, -0.7), (0.4, 0.25, 0.2), 0.45)
    P.path(ctx, "M -34 104 C -14 84 14 84 34 104") ; ctx.restore()
def s_dry(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.20, 0.44, 0.74)), (1, (0.40, 0.14, 0.30)))); ctx.fill(); k = c.on("dry", "lungs")
    with c.plane() as ctx:
        snow(ctx, t, 40, 5, 0.6); lungs(ctx, 540, 1180, 1.6, math.sin(t * 5))
        for i in range(7):
            q = (t * 0.7 + i / 7) % 1; x = 540 + (i - 3) * 100 * (1 - q); y = lerp(140, 700, q); a = math.sin(q * math.pi); ctx.push_group(); P.sparkle(ctx, x, y, 34, 1, BLUE); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        P.say(ctx, "dry air", 540, 430, c.on("dry", "dry"), 90, BLUE); P.shout(ctx, "TOO DRY!", 540, 620, c.on("dry", "can't"), 130, (1, 0.62, 0.55), -0.03)

# side view of the head: air comes in at the lower left (nostril), runs along the nose, turns down the throat
AIR = [(40, 1175), (190, 1095), (300, 960), (420, 820), (600, 770), (770, 800), (850, 930), (865, 1120), (865, 1440), (865, 1960)]
def along(k):
    n = len(AIR) - 1; q = clamp(k, 0, 0.9999) * n; i = int(q); f = q - i; g = lambda j: AIR[max(0, min(n, j))]; p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
    return tuple(0.5 * (2 * p1[m] + (p2[m] - p0[m]) * f + (2 * p0[m] - 5 * p1[m] + 4 * p2[m] - p3[m]) * f * f + (3 * p1[m] - p0[m] - 3 * p2[m] + p3[m]) * f ** 3) for m in (0, 1))
def head(c, t, wet=1.0, extra=0.0, glow=1.0):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, W, 0, (0, (0.48, 0.76, 0.97)), (0.5, (0.80, 0.90, 0.98)), (1, (1.0, 0.86, 0.72)))); ctx.fill()
    with c.plane() as ctx:
        snow(ctx, t, 26, 8, 0.9)
        P.path(ctx, "M 330 -60 C 260 120 330 300 300 430 C 290 560 210 760 110 980 C 60 1090 110 1150 230 1150 C 300 1150 300 1190 280 1240 C 260 1290 330 1300 330 1340 C 330 1380 280 1400 300 1450 C 330 1520 280 1560 330 1640 C 400 1720 600 1700 640 1760 L 660 2100 L 1300 2100 L 1300 -60 Z"); P.ink(ctx, lin(100, 0, 1000, 0, (0, (1, 0.84, 0.66)), (1, (0.95, 0.64, 0.50))), 16)
        P.eye(ctx, 400, 480, 70, (-0.6, 0.6), (0.35, 0.55, 0.30))
        pts = [along(i / 60) for i in range(8, 61)]
        for w, col in ((250, INK), (226, (0.93, 0.40, 0.44)), (168, (0.60, 0.14, 0.24))):   # the airway with its wet lining
            ctx.new_path(); [ctx.line_to(*p) for p in pts]; ctx.set_line_width(w); ctx.set_line_cap(0); ctx.set_line_join(1); ctx.set_source_rgb(*col); ctx.stroke()
        if wet > 0:
            for i in range(26):                               # beads of water on the lining
                k = 0.18 + 0.60 * i / 26; x, y = along(k); x2, y2 = along(k + 0.01); an = math.atan2(y2 - y, x2 - x) + math.pi / 2; sd = 1 if i % 2 else -1; P.oval(ctx, x + sd * 84 * math.cos(an), y + sd * 84 * math.sin(an), 13 * wet, 13 * wet, (0.62, 0.88, 1), 4)
        for i in range(12):                                   # the breath: cold blue to warm orange, picking up drops
            k = (t * 0.33 + i / 12) % 1; x, y = along(k); w = clamp((k - 0.12) / 0.5, 0, 1) * glow; y += 22 * math.sin(i * 2.4 + t * 3); P.oval(ctx, x, y, 31, 31, tuple(lerp(BLUE[j], WARM[j], w) for j in range(3)), 7)
            if w > 0.4 and wet > 0:
                S.droplet(ctx, x + 4, y - 2, 13 * wet, 1, 1)
        if extra > 0:
            drip(ctx, 160, 1190, t, 0.9, 2.1 * extra, 500); drip(ctx, 225, 1170, t + 0.4, 1.1, 1.6 * extra, 500)
def s_job(c, t):
    w = ease(prog(t, c.w("job", "soaks") - 0.2, c.w("job", "soaks") + 0.3)); head(c, t, w, 0, ease(prog(t, c.w("job", "heater"), c.w("job", "heater") + 0.4)))
    with c.plane() as ctx:
        P.say(ctx, "1. warm it", 700, 320, c.on("job", "heater"), 84, WARM); P.say(ctx, "2. wet it", 760, 480, c.on("job", "humidifier"), 84, BLUE); S.tag(ctx, "+65°F", 580, 1130, 600, 770, c.on("job", "warms"), size=100, bg=YELLOW)
def s_num(c, t):
    head(c, t)
    with c.plane() as ctx:
        S.tag(ctx, "freezing", 220, 1330, 60, 1190, c.on("num", "freezing"), size=76, bg=BLUE); k = c.on("num", "seventynine"); S.tag(ctx, "back of the nose", 730, 560, 850, 900, c.on("num", "back"), size=64, bg=WHITE); P.shout(ctx, "79°F", 770, 330, k, 210, YELLOW); P.say(ctx, "almost 100% damp", 660, 1290, c.on("num", "damp"), 70, BLUE)
def s_ask(c, t):
    slope(c, t)
    with c.plane():
        ski_noodle(c, t, 540, 1620, 2.1, "worried", "shrug")
def s_extra(c, t):
    e = ease(prog(t, c.w("extra", "extra"), c.w("extra", "water") + 0.3)); head(c, t, 1 + 0.35 * e, e)
    with c.plane() as ctx:
        P.say(ctx, "extra water", 690, 300, c.on("extra", "extra"), 90, BLUE); P.say(ctx, "over a cup a day", 720, 1330, c.on("extra", "up"), 60, WHITE); S.tag(ctx, "leftover", 330, 1420, 185, 1300, c.on("extra", "falls"), size=80, bg=YELLOW)
def s_name(c, t):
    slope(c, t); hf = c.w("name", "half")
    with c.plane() as ctx:
        cols = [(0.96, 0.74, 0.20), (0.24, 0.76, 0.72), (0.96, 0.50, 0.40), (0.56, 0.52, 0.92), (0.45, 0.76, 0.36)]
        for i in range(10):
            x, y = 180 + (i % 5) * 180, (1010, 1330)[i // 5]; P.oval(ctx, x, y, 74, 84, cols[i % 5], 10)
            for sd in (-1, 1):
                P.oval(ctx, x + sd * 25, y - 22, 14, 17, WHITE, 5); P.oval(ctx, x + sd * 25, y - 18, 6, 8, INK, 0)
            P.oval(ctx, x, y + 12, 17, 15, (1, 0.42, 0.34) if i < 5 else (1, 0.80, 0.66), 5)
            if t > hf - 0.1 + i * 0.06 and i < 5:
                drip(ctx, x, y + 24, t + i * 0.37, 1.3, 1.0, 120)
        P.say(ctx, "5 to 9 out of 10 people", 540, 760, c.on("name", "half"), 72, YELLOW); P.shout(ctx, "SKIER'S NOSE", 540, 470, c.on("name", "skier's"), 138, WHITE, -0.03)
def s_loop(c, t):
    slope(c, t)
    with c.plane() as ctx:
        S.shadow(ctx, 540, 1560, 270, 28, 0.3); ski_noodle(c, t, 540, 1560, 1.75, "smug" if t < c.w("loop", "overtime") + 0.5 else "worried", "hips" if t < c.w("loop", "overtime") + 0.5 else "up")

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1000), (1.12, 540, 1120))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 980), (1.05, 540, 990)), "right"),
    Shot(("dry", -0.08), s_dry, ((1.0, 540, 960), (1.06, 540, 1000)), "up"),
    Shot(("job", -0.08), s_job, ((1.0, 540, 940), (1.05, 520, 920)), "zoom"),
    Shot(("num", -0.05), s_num, ((1.0, 540, 940), (1.0, 540, 940))),
    Shot(("ask", -0.08), s_ask, ((1.0, 540, 1050), (1.08, 540, 1130)), "left"),
    Shot(("extra", -0.08), s_extra, ((1.0, 540, 960), (1.06, 480, 1050)), "zoom"),
    Shot(("name", -0.08), s_name, ((1.0, 540, 960), (1.04, 540, 940)), "down"),
    Shot(("loop", -0.08), s_loop, ((1.12, 540, 1120), (1.0, 540, 1000)), "iris"),
], cap_y=1710, shakes=[], beats=[("claim", "running"), ("fact", "you"), ("fact", "the"), ("dry", "dry"), ("dry", "lungs"), ("dry", "can't"), ("job", "heater"), ("job", "humidifier"), ("job", "warms"), ("job", "soaks"), ("num", "freezing"), ("num", "back"), ("num", "seventynine"), ("num", "damp"), ("extra", "extra"), ("extra", "up"), ("extra", "falls"), ("name", "half"), ("name", "skier's"), ("loop", "overtime")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
