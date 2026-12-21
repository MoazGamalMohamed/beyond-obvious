"""BO-135 (Thu Apr 8 2027): the worst sounds in the world, ranked; nails on a chalkboard are only number five.

Study: 13 volunteers rated 74 sounds while in an fMRI scanner. Worst: knife on a bottle, fork on a glass, chalk on a blackboard,
ruler on a bottle, nails on a blackboard. Nicest: applause, baby laughing, thunder, water flowing. Unpleasant sounds sit around
2,000-5,000 Hz, where ears are most sensitive; the amygdala modulates the auditory cortex's response.
Sources: S. Kumar et al., J. Neurosci. 32, 14184 (2012); Newcastle University press release, Oct 2012.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-135", hook="THIS IS ONLY\nTHE *5TH* WORST", hook_out=2.4, hook_y=240, hook_size=112, bpm=108, peak="one", clean_audio=True,
            next_tease="Why does your shower curtain attack you?")
SCRIPT = [
    ("noodle", "No, no, no! Not the chalkboard!", {"id": "claim"}),
    ("pip", "Relax. Nails on a chalkboard is only number five.", {"id": "five"}),
    ("noodle", "What could be worse than that?", {"id": "worse"}),
    ("pip", "Scientists played people seventy four sounds, inside a brain scanner.", {"id": "scan"}),
    ("pip", "Number four: a ruler on a bottle. Three: squeaky chalk. Two: a fork on a glass.", {"id": "count"}),
    ("pip", "And the worst sound of all? A knife on a bottle.", {"id": "one"}),
    ("noodle", "My teeth! My teeth!", {"id": "teeth"}),
    ("pip", "They all scream in the range your ears hear best: two to five thousand hertz.", {"id": "pitch"}),
    ("pip", "And your alarm center, the amygdala, turns the volume up.", {"id": "amyg"}),
    ("noodle", "So what's the nicest sound?", {"id": "nice"}),
    ("pip", "Applause. Then a baby laughing.", {"id": "clap"}),
    ("noodle", "Then clap for my drawing!", {"id": "loop"}),
]
SFX = [("claim", "ding_hi", 0.0), ("five", "pop"), ("worse", "pop"), ("scan", "whoosh", -0.1), ("count", "whoosh", -0.1), ("one", "whoosh", -0.1), ("one", "ding_hi", 2.0), ("teeth", "pop"),
       ("pitch", "whoosh", -0.1), ("amyg", "whoosh", -0.1), ("nice", "pop"), ("clap", "ding", 0.1), ("loop", "pop")]
CHALK = (0.94, 0.97, 0.93)


def _board(ctx):
    ctx.rectangle(0, 0, 1700, 2300); ctx.set_source(lin(0, 0, 0, 2000, (0, (0.93, 0.80, 0.58)), (1, (0.80, 0.60, 0.40)))); ctx.fill()
    D.rrect(ctx, 210, 300, 1280, 1130, 20); ctx.set_source(lin(210, 0, 1490, 0, (0, (0.45, 0.25, 0.13)), (0.5, (0.72, 0.45, 0.25)), (1, (0.42, 0.22, 0.12)))); ctx.fill()
    ctx.rectangle(250, 340, 1200, 1050); ctx.set_source(lin(250, 340, 1450, 1390, (0, (0.12, 0.36, 0.30)), (1, (0.06, 0.22, 0.20)))); ctx.fill(); r = S.rng(31)
    for i in range(70):
        x, y = r.uniform(260, 1300), r.uniform(360, 1350); ctx.move_to(x, y); ctx.line_to(min(1440, x + r.uniform(60, 260)), y + r.uniform(-30, 30)); ctx.set_source_rgba(1, 1, 1, 0.035); ctx.set_line_width(r.uniform(14, 44)); ctx.stroke()
    ctx.rectangle(230, 1390, 1240, 34); ctx.set_source_rgb(0.62, 0.38, 0.20); ctx.fill()
    for x, col in ((420, WHITE), (520, (1, 0.8, 0.4)), (1180, (0.7, 0.9, 1))):
        D.rrect(ctx, x, 1372, 70, 20, 8); ctx.set_source_rgb(*col); ctx.fill()
def _floor(ctx):
    ctx.rectangle(0, 0, 1900, 1100); ctx.set_source(lin(0, 0, 0, 800, (0, (0.62, 0.40, 0.26)), (1, (0.30, 0.17, 0.11)))); ctx.fill(); ctx.rectangle(0, 0, 1900, 34); ctx.set_source_rgb(0.90, 0.80, 0.66); ctx.fill()
def room(c, blur=0):
    with c.plane(0.92 if not blur else 0.6) as ctx:
        S.layer(ctx, f"board{blur}", _board, -310, -190, 1700, 2300, blur=blur)
    with c.plane() as ctx:
        S.layer(ctx, "cfloor", _floor, -410, 1470, 1900, 1100)

def scratch(ctx, x, y, L, t, k):
    """Three nail tracks growing down the board, with shaking screech lines."""
    for i in range(3):
        ctx.move_to(x + i * 34, y); ctx.line_to(x + i * 34 + 26, y + L * k); ctx.set_line_cap(1); ctx.set_source_rgba(*CHALK, 0.9); ctx.set_line_width(8); ctx.stroke()
    for i in range(9):
        a = -math.pi * 0.95 + i * 0.24 * math.pi / 2; r0 = 95 + 22 * math.sin(t * 40 + i * 2); cx, cy = x + 60, y + L * k
        ctx.move_to(cx + r0 * math.cos(a), cy + r0 * math.sin(a)); ctx.line_to(cx + (r0 + 85) * math.cos(a), cy + (r0 + 85) * math.sin(a)); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(11); ctx.stroke()

def bottle(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.move_to(-90, 0); ctx.line_to(-90, -330); ctx.curve_to(-90, -430, -36, -440, -36, -520); ctx.line_to(-36, -640); ctx.line_to(36, -640); ctx.line_to(36, -520); ctx.curve_to(36, -440, 90, -430, 90, -330); ctx.line_to(90, 0); ctx.close_path()
    ctx.set_source(lin(-90, 0, 90, 0, (0, (0.05, 0.35, 0.20), 0.95), (0.3, (0.45, 0.85, 0.55), 0.95), (1, (0.04, 0.30, 0.18), 0.95))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.rectangle(-66, -320, 16, 280); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill(); ctx.rectangle(-46, -676, 92, 40); D.fill_stroke(ctx, D.CORAL, lw=8); ctx.restore()
def glass(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.move_to(-130, -400); ctx.line_to(-95, 0); ctx.line_to(95, 0); ctx.line_to(130, -400); ctx.close_path(); ctx.set_source(lin(-130, 0, 130, 0, (0, (0.60, 0.82, 0.95), 0.75), (0.3, WHITE, 0.75), (1, (0.50, 0.75, 0.92), 0.75))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
def tool(ctx, kind, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s); steel = lin(0, -40, 0, 40, (0, (0.95, 0.97, 1)), (1, (0.55, 0.60, 0.70)))
    if kind == "ruler":
        D.rrect(ctx, 0, -40, 520, 80, 8); D.fill_stroke(ctx, (1, 0.80, 0.30), lw=9)
        for i in range(1, 17):
            ctx.move_to(i * 30, -40); ctx.line_to(i * 30, -40 + (36 if i % 4 == 0 else 20)); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    elif kind == "chalk":
        D.rrect(ctx, 0, -26, 230, 52, 20); D.fill_stroke(ctx, WHITE, lw=9)
    elif kind == "fork":
        for i in range(4):
            D.rrect(ctx, 0, -48 + i * 27, 150, 15, 7); ctx.set_source(steel); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        D.rrect(ctx, 130, -52, 60, 104, 26); ctx.set_source(steel); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke(); D.rrect(ctx, 185, -16, 340, 32, 14); ctx.set_source(steel); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        ctx.move_to(0, -6); ctx.curve_to(90, -60, 260, -52, 330, -44); ctx.line_to(330, 34); ctx.line_to(20, 34); ctx.close_path(); ctx.set_source(steel); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke(); D.rrect(ctx, 326, -46, 230, 84, 26); D.fill_stroke(ctx, (0.30, 0.22, 0.30), lw=9)
    ctx.restore()

def screech(ctx, x, y, t, col=YELLOW, s=1.0):
    for i in range(11):
        a = i / 11 * TAU + 0.2; r0 = (110 + 24 * math.sin(t * 45 + i * 2)) * s; ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); r1 = r0 + (70 + 30 * (i % 2)) * s
        ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a)); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(20 * s); ctx.stroke_preserve(); ctx.set_source_rgb(*col); ctx.set_line_width(10 * s); ctx.stroke()

def number(ctx, n, t, t0, col, x=250, y=560, size=420):
    k = ease_out_back(prog(t, t0, t0 + 0.28), 2.4)
    if k > 0.05:
        ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.08); D.text(ctx, str(n), 0, 0, size, col, INK, sw=54); ctx.restore()

N1 = Actor("noodle", [(None, dict(x=300, y=1640, s=1.2, mood="shocked", pose="up", look=(0.9, -0.6), rot=-0.06)), (("claim", "chalkboard"), dict(rot=0.05, mood="worried"))])
def s_claim(c, t):
    room(c); j = 7 * math.sin(t * 70)
    with c.plane() as ctx:
        scratch(ctx, 640, 640, 330, t, prog(t, -0.6, 1.6)); q = prog(t, -0.6, 1.6); y = 640 + 330 * q                    # a mischievous claw-glove on a stick does the scratching
        ctx.move_to(720 + j, y - 20); ctx.line_to(1250 + j, y - 260); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(46); ctx.stroke_preserve(); ctx.set_source_rgb(0.58, 0.30, 0.68); ctx.set_line_width(30); ctx.stroke()
        for i in range(3):
            fx = 640 + i * 34 + 26 * q + j; ctx.move_to(735 + j, y - 24); ctx.curve_to(720 + j, y - 70, fx + 10, y - 60, fx, y); ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.stroke_preserve(); ctx.set_source_rgb(0.58, 0.30, 0.68); ctx.set_line_width(20); ctx.stroke()
        N1.draw(c, t)
P2 = Actor("pip", [(None, dict(x=760, y=1620, s=1.2, mood="deadpan", pose="hips", flip=True, look=(0, 0))), (("five", "only"), dict(pose="point_r", mood="smug", look=(-0.6, -0.6)))])
def s_five(c, t):
    room(c)
    with c.plane() as ctx:
        scratch(ctx, 330, 560, 330, 0, 1.0) if False else None; number(ctx, 5, t, c.w("five", "number"), CHALK, 360, 800, 620); P2.draw(c, t)
N3 = Actor("noodle", [(None, dict(x=540, y=1640, s=1.5, mood="worried", pose="shrug", look=(0, 0)))])
def s_worse(c, t):
    room(c, 9)
    with c.plane():
        N3.draw(c, t)

def s_scan(c, t):
    """Noodle slides into the scanner; sounds rain in."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.80, 0.90, 0.97)), (1, (0.48, 0.62, 0.78)))); ctx.fill(); k = ease(prog(t, c.t0, c.t0 + 1.4)); kinds = ("ruler", "fork", "knife", "chalk")
    with c.plane() as ctx:
        S.glow(ctx, 540, 900, 760, WHITE, 0.7); S.shadow(ctx, 540, 1470, 520, 60, 0.4); D.rrect(ctx, 60, 420, 960, 1040, 200); ctx.set_source(lin(60, 0, 1020, 0, (0, (0.80, 0.84, 0.92)), (0.3, WHITE), (1, (0.66, 0.72, 0.84)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.arc(540, 930, 335, 0, TAU); D.fill_stroke(ctx, (0.16, 0.20, 0.36), lw=12); g = 0.5 + 0.5 * math.sin(t * 7); ctx.arc(540, 930, 372, 0, TAU); ctx.set_source_rgba(0.25, 0.85, 0.95, 0.5 + 0.5 * g); ctx.set_line_width(16); ctx.stroke()
        ctx.save(); ctx.arc(540, 930, 329, 0, TAU); ctx.clip(); D.noodle(ctx, 540, lerp(1500, 1180, k), s=1.15, t=t, mood="worried", look=(0.7 * math.sin(t * 6), -0.4), pose="rest"); ctx.restore()
        D.rrect(ctx, 230, 1240, 620, 60, 22); D.fill_stroke(ctx, (0.62, 0.70, 0.82), lw=9)
        for i in range(12):
            u = (t * 0.5 + i / 12) % 1; a = i * 2.4; r = lerp(900, 330, u); tool(ctx, kinds[i % 4], 540 + r * math.cos(a), 900 + r * math.sin(a), a + 0.6, 0.30 * math.sin(math.pi * u) + 0.02)
        q = c.on("scan", "seventy")
        if q > 0.05:
            ctx.save(); ctx.translate(540, 300); ctx.scale(q, q); D.text(ctx, "74 sounds", 0, 0, 130, YELLOW, INK, sw=30); ctx.restore()

def desk(c, col):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, col), (1, [k * 0.45 for k in col]))); ctx.fill()
    for i in range(14):
        a = i / 14 * TAU + c.t * 0.12; ctx.move_to(620, 900); ctx.line_to(620 + 2000 * math.cos(a), 900 + 2000 * math.sin(a)); ctx.line_to(620 + 2000 * math.cos(a + 0.22), 900 + 2000 * math.sin(a + 0.22)); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()

def s_count(c, t):
    a, b, d = c.w("count", "ruler") - 0.5, c.w("count", "three"), c.w("count", "two"); j = 10 * math.sin(t * 60)
    i = 0 if t < b else 1 if t < d else 2; desk(c, ((0.95, 0.62, 0.20), (0.20, 0.62, 0.52), (0.35, 0.55, 0.92))[i])
    with c.plane() as ctx:
        if i == 0:
            S.shadow(ctx, 640, 1400, 200, 34, 0.5); bottle(ctx, 640, 1390, 1.35); tool(ctx, "ruler", 700 + j, 880 + j * 2, -0.35, 1.0); screech(ctx, 725, 880, t, s=0.8)
        elif i == 1:
            D.rrect(ctx, 330, 560, 900, 760, 20); D.fill_stroke(ctx, (0.10, 0.30, 0.26), lw=16); q = prog(t, b, d); ctx.move_to(420, 1120)
            for m in range(int(q * 60)):
                ctx.line_to(420 + m * 8, 1120 - m * 5 + 6 * math.sin(m * 2.2))
            ctx.set_source_rgba(*CHALK, 0.95); ctx.set_line_width(14); ctx.stroke(); tool(ctx, "chalk", 420 + q * 480 + j, 1120 - q * 300, -0.7, 1.3); screech(ctx, 420 + q * 480, 1120 - q * 300, t, s=0.7)
        else:
            S.shadow(ctx, 600, 1400, 220, 34, 0.5); glass(ctx, 600, 1390, 1.4); tool(ctx, "fork", 690 + j, 980 + 2 * j, -0.5, 1.05); screech(ctx, 725, 980, t, s=0.8)
        number(ctx, 4 - i, t, (a, b, d)[i] - 0.05, WHITE, 230, 480, 400)

def s_one(c, t):
    k = c.w("one", "knife") - 0.25
    if t < k:
        ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.07, 0.05, 0.16); ctx.fill(); S.glow(ctx, 540, 860, 640, (0.95, 0.25, 0.35), 0.35 + 0.2 * math.sin(t * 9))
        with c.plane() as ctx:
            number(ctx, 1, t, c.t0 + 0.05, YELLOW, 540, 860, 760)
        return
    j = 13 * math.sin(t * 60); desk(c, (0.86, 0.14, 0.26))
    with c.plane() as ctx:
        S.shadow(ctx, 600, 1420, 240, 36, 0.5); bottle(ctx, 600, 1410, 1.6); tool(ctx, "knife", 690 + j, 850 + 2 * j, -0.28, 1.15); screech(ctx, 745, 850, t, YELLOW, 1.15); number(ctx, 1, t, k - 0.3, YELLOW, 215, 470, 420)

N7 = Actor("noodle", [(None, dict(x=540, y=1690, s=1.75, mood="shocked", pose=((58, -70), (-58, -70)), look=(0, 0)))])
def s_teeth(c, t):
    room(c, 9)
    with c.plane() as ctx:
        ctx.save(); ctx.translate(6 * math.sin(t * 60), 0); N7.draw(c, t); ctx.restore()

def s_pitch(c, t):
    """Hearing sensitivity along the pitch axis: the worst sounds sit where the ear is most sensitive."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.08, 0.28)), (1, (0.24, 0.10, 0.38)))); ctx.fill(); q = ease(prog(t, c.t0, c.t0 + 1.2)); z = c.w("pitch", "two")
    x0, x1, yb = 110, 970, 1240; lf = lambda f: x0 + (x1 - x0) * math.log(f / 60) / math.log(16000 / 60); sens = lambda f: 90 + 560 * math.exp(-((math.log(f / 3200)) / 1.15) ** 2)
    with c.plane() as ctx:
        a, b = lf(2000), lf(5000); k = ease_out(prog(t, z - 0.1, z + 0.3))
        if k > 0:
            ctx.rectangle(a, yb - 760 * k, b - a, 760 * k); ctx.set_source(lin(0, yb - 760, 0, yb, (0, (1, 0.25, 0.3), 0.15), (1, (1, 0.25, 0.3), 0.75))); ctx.fill()
        pts = [(x0 + (x1 - x0) * i / 120, 0) for i in range(int(120 * q) + 1)]; ctx.move_to(x0, yb)
        fr = lambda x: 60 * math.exp((x - x0) / (x1 - x0) * math.log(16000 / 60))
        for x, _ in pts:
            ctx.line_to(x, yb - sens(fr(x)) + 5 * math.sin(x / 14 + t * 9))
        ctx.line_to(pts[-1][0], yb); ctx.close_path(); ctx.set_source(lin(0, yb - 650, 0, yb, (0, TEAL, 0.95), (1, TEAL, 0.15))); ctx.fill_preserve(); ctx.set_source_rgb(0.75, 1, 0.95); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(x0, yb); ctx.line_to(x1 + 20, yb); ctx.set_source_rgb(*WHITE); ctx.set_line_width(9); ctx.stroke(); D.text(ctx, "low", x0 + 40, yb + 56, 52, WHITE, INK, sw=12); D.text(ctx, "high", x1 - 40, yb + 56, 52, WHITE, INK, sw=12)
        D.text(ctx, "how well you hear it", 540, 400, 64, (0.70, 1, 0.94), INK, sw=16)
        if k > 0.05:
            D.label(ctx, "2,000 to 5,000 Hz", 700, 520, size=56 * min(1, k), bg=(1, 0.80, 0.78))

def s_amyg(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.16, 0.06, 0.22)), (1, (0.42, 0.08, 0.20)))); ctx.fill(); k = prog(t, c.w("amyg", "amygdala") - 0.1, c.w("amyg", "amygdala") + 0.3); v = prog(t, c.w("amyg", "turns"), c.w("amyg", "up"))
    with c.plane() as ctx:
        P.brain(ctx, 540, 860, t, 0.1, 1.45); a = 1 + 0.25 * math.sin(t * 16)
        for x in (440, 640):
            S.glow(ctx, x, 960, 260 * a * (0.3 + 0.7 * k) + 1, (1, 0.25, 0.15), 0.95 * k); ctx.save(); ctx.translate(x, 960); ctx.rotate(0.4 if x < 540 else -0.4); ctx.scale(50, 32); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); D.fill_stroke(ctx, (1, 0.45, 0.2), lw=8, alpha=max(0.01, k))
        S.tag(ctx, "amygdala", 540, 400, 640, 930, c.on("amyg", "amygdala"), size=70, bg=(1, 0.80, 0.70))
        for i in range(10):
            h = 34 + i * 17; on = i / 10 < 0.3 + 0.7 * v; D.rrect(ctx, 250 + i * 60, 1400 - h, 42, h, 10); D.fill_stroke(ctx, (lerp(0.3, 1, i / 9), lerp(0.9, 0.2, i / 9), 0.25) if on else (0.35, 0.28, 0.42), lw=6)

N10 = Actor("noodle", [(None, dict(x=460, y=1640, s=1.35, mood="neutral", pose="chin", look=(0.6, -0.5)))])
def s_nice(c, t):
    room(c, 9)
    with c.plane():
        N10.draw(c, t)
P11 = Actor("pip", [(None, dict(x=540, y=1620, s=1.35, mood="happy", pose="up", look=(0, 0)))])
def s_clap(c, t):
    room(c, 9); d = 40 * abs(math.sin((t - c.t0) * 11))
    with c.plane() as ctx:
        for i in range(26):
            u = ((t - c.t0) * 0.7 + i * 0.0385) % 1; x = 40 + (i * 157) % 1000; ctx.save(); ctx.translate(x + 40 * math.sin(u * 6 + i), 250 + 1250 * u); ctx.rotate(u * 9 + i); D.rrect(ctx, -14, -24, 28, 48, 5); ctx.set_source_rgb(*((GOLD, TEAL, D.CORAL, WHITE)[i % 4])); ctx.fill(); ctx.restore()
        D.pip(ctx, 540, 1620, s=1.4, t=t, mouth=c.tl.mouth("pip", t), mood="happy", look=(0, 0), pose=((lerp(60, 20, d / 40), -30), (lerp(-60, -20, d / 40), -30)))
N12 = Actor("noodle", [(None, dict(x=300, y=1640, s=1.2, mood="happy", pose="point_r", look=(0.9, -0.6)))])
def s_loop(c, t):
    room(c); q = prog(t, c.t0, c.t0 + 1.2)
    with c.plane() as ctx:
        ctx.set_line_cap(1); ctx.set_source_rgba(*CHALK, 0.95); ctx.set_line_width(12); ctx.arc(720, 760, 150, -1.2, -1.2 + TAU * min(1, q * 1.3)); ctx.stroke()
        if q > 0.5:
            for x in (670, 770):
                ctx.arc(x, 720, 18, 0, TAU); ctx.fill()
            ctx.arc(720, 780, 74, 0.2, math.pi - 0.2); ctx.stroke()
        N12.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 560, 1080), (1.14, 560, 1080))),
    Shot(("five", -0.08), s_five, ((1.0, 540, 1080), (1.08, 520, 1100)), "left"),
    Shot(("worse", -0.06), s_worse, ((1.0, 540, 1110), (1.1, 540, 1180))),
    Shot(("scan", -0.08), s_scan, ((0.98, 540, 930), (1.1, 540, 920)), "zoom"),
    Shot(("count", -0.08), s_count, ((1.0, 540, 960), (1.08, 560, 960)), "up"),
    Shot(("one", -0.08), s_one, ((0.95, 540, 940), (1.12, 560, 940))),
    Shot(("teeth", -0.05), s_teeth, ((1.0, 540, 1140), (1.12, 540, 1220))),
    Shot(("pitch", -0.08), s_pitch, ((0.98, 540, 920), (1.04, 560, 920)), "right"),
    Shot(("amyg", -0.08), s_amyg, ((1.0, 540, 940), (1.1, 540, 950)), "zoom"),
    Shot(("nice", -0.06), s_nice, ((1.0, 540, 1100), (1.06, 520, 1120))),
    Shot(("clap", -0.06), s_clap, ((1.0, 540, 1080), (1.08, 540, 1110)), "iris"),
    Shot(("loop", -0.08), s_loop, ((1.12, 560, 1080), (1.0, 560, 1080)), "left"),
], cap_y=1580, shakes=[(0.0, 0.9, 10), (("count", "ruler"), 0.3, 12), (("count", "three"), 0.3, 12), (("count", "two"), 0.3, 12), (("one", "knife"), 0.6, 20)],
   beats=[("claim", "chalkboard"), ("five", "number"), ("scan", "seventy"), ("scan", "brain"), ("count", "ruler"), ("count", "three"), ("count", "two"), ("one", "worst"), ("one", "knife"), ("pitch", "ears"), ("pitch", "two"), ("amyg", "amygdala"), ("amyg", "turns")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
