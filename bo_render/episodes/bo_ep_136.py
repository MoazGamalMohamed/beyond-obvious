"""BO-136 (Fri Apr 9 2027): why the shower curtain billows in and touches you.

Claim (one computer model): the falling spray drags air into a vortex whose axis is perpendicular to the curtain, "a sideways dust
devil"; its low-pressure centre pulls the curtain in. Hot rising air can't be the whole story: it happens in cold showers too.
Numbers: ~50,000 cells, 30 s of shower simulated by D. Schmidt (UMass Amherst); 2001 Ig Nobel Prize in Physics "for his partial
solution to the question of why shower curtains billow inwards".
Sources: Scientific American, "Why does the shower curtain move toward the water?"; Ig Nobel 2001 winners list.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-136", hook="IT TOUCHED ME.\nIT'S *ALIVE*", hook_out=2.3, hook_y=280, bpm=102, peak="low", clean_audio=True,
            next_tease="Why won't the ketchup come out?")
SCRIPT = [
    ("noodle", "The curtain just touched me!", {"id": "claim"}),
    ("pip", "It's not a ghost. You built a tornado.", {"id": "fact"}),
    ("noodle", "In here?!", {"id": "here"}),
    ("pip", "People used to blame rising hot air. But cold showers do it too.", {"id": "hot"}),
    ("pip", "So an engineer rebuilt a shower inside a computer.", {"id": "sim"}),
    ("pip", "In his model, the falling water drags the air along, and the air curls into a sideways tornado.", {"id": "swirl"}),
    ("pip", "The middle of that swirl has low pressure.", {"id": "low"}),
    ("noodle", "So it sucks the curtain in!", {"id": "suck"}),
    ("pip", "It won him an Ig Nobel Prize, for a partial solution.", {"id": "prize"}),
    ("noodle", "Partial? So it could still be a ghost.", {"id": "ghost"}),
    ("pip", "Buy a heavier curtain.", {"id": "heavy"}),
    ("noodle", "Nice try, ghost.", {"id": "loop"}),
]
SFX = [("claim", "ding_hi", 0.3), ("fact", "pop"), ("here", "pop"), ("hot", "whoosh", -0.1), ("sim", "whoosh", -0.1), ("swirl", "whoosh", -0.1), ("low", "ding", 0.3), ("suck", "whoosh"),
       ("prize", "ding_hi", 0.5), ("ghost", "pop"), ("heavy", "pop", 0.4), ("loop", "pop")]
CUR, CUR_D = (0.98, 0.52, 0.60), (0.72, 0.20, 0.38)


def curtain(ctx, x0, x1, t, reach=0.0, ry=1050, top=330, bot=1480, dots=True):
    """Side curtain: hangs between x0 (free edge, room side = right) and x1; `reach` (px) bulges the free edge to the left."""
    def edge(y):
        u = (y - ry) / 360; return x0 + 12 * math.sin(y / 90 + t * 2.4) - reach * math.exp(-u * u)
    ys = list(range(top, bot + 1, 20)); ctx.move_to(x1, top)
    for y in ys:
        ctx.line_to(edge(y), y)
    ctx.line_to(x1, bot); ctx.close_path(); ctx.set_source(lin(x0 - reach, 0, x1, 0, (0, [min(1, k + 0.02) for k in CUR]), (1, CUR_D))); ctx.fill_preserve(); ctx.save(); ctx.clip()
    n = 6
    for i in range(1, n):
        for y in ys:
            q = i / n; ctx.line_to(lerp(edge(y), x1, q), y)
        ctx.set_source_rgba(*(CUR_D if i % 2 else WHITE), 0.35 if i % 2 else 0.25); ctx.set_line_width(20); ctx.stroke()
    if dots:
        for j in range(12):
            for i in range(5):
                y = top + 60 + j * 105 + (i % 2) * 50; ctx.arc(lerp(edge(y), x1, (i + 0.5) / 5), y, 20, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore(); ctx.move_to(edge(top), top)
    for y in ys:
        ctx.line_to(edge(y), y)
    ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.set_line_join(1); ctx.stroke()
    ctx.move_to(-300, top - 24); ctx.line_to(1500, top - 24); ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.stroke_preserve(); ctx.set_source_rgb(0.86, 0.90, 0.95); ctx.set_line_width(20); ctx.stroke()
    for i in range(5):
        x = lerp(edge(top) + 20, x1, i / 4); ctx.arc(x, top - 14, 24, 0, TAU); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()

_r = S.rng(6); _DROP = [(_r.uniform(-1, 1), _r.random(), _r.uniform(0.8, 1.2)) for _ in range(90)]
def shower(ctx, x, y, t, L=950, col=(0.62, 0.86, 1.0), spread=230, head=True, a=0.9):
    for u0, ph, v in _DROP:
        u = (ph + t * 1.5 * v) % 1; px = x + u0 * (60 + spread * u); py = y + 40 + L * u; ctx.move_to(px, py); ctx.line_to(px + u0 * 12, py + 48); ctx.set_line_cap(1); ctx.set_source_rgba(*col, a); ctx.set_line_width(7); ctx.stroke()
    if head:
        ctx.move_to(x - 330, y - 160); ctx.curve_to(x - 150, y - 190, x, y - 160, x, y - 40); ctx.set_source_rgb(*INK); ctx.set_line_width(46); ctx.stroke_preserve(); ctx.set_source_rgb(0.80, 0.84, 0.90); ctx.set_line_width(30); ctx.stroke()
        ctx.move_to(x - 40, y - 60); ctx.line_to(x + 40, y - 60); ctx.line_to(x + 100, y + 20); ctx.line_to(x - 100, y + 20); ctx.close_path(); ctx.set_source(lin(x - 100, 0, x + 100, 0, (0, (0.62, 0.66, 0.74)), (0.4, WHITE), (1, (0.55, 0.60, 0.70)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()

def tub(ctx, t):
    """Front wall of the bath, hiding feet; foam on top."""
    for i in range(16):
        ctx.arc(-120 + i * 90, 1455 + 8 * math.sin(t * 2 + i), 52 + (i * 13) % 22, 0, TAU); ctx.set_source_rgb(0.97, 0.99, 1); ctx.fill_preserve(); ctx.set_source_rgba(0.5, 0.7, 0.85, 0.8); ctx.set_line_width(5); ctx.stroke()
    D.rrect(ctx, -300, 1470, 1680, 700, 60); ctx.set_source(lin(0, 1470, 0, 1850, (0, WHITE), (1, (0.70, 0.78, 0.88)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke(); D.rrect(ctx, -320, 1462, 1720, 60, 30); D.fill_stroke(ctx, WHITE, lw=11)

def bath(c, t, actor=None, reach=0.0, blur=7, pip=None, ry=1050, col=(0.62, 0.86, 1.0), cx=860):
    Z.bathroom(c, blur=blur, floor=1900)
    with c.plane() as ctx:
        shower(ctx, 330, 430, t, col=col); curtain(ctx, cx, 1400, t, reach, ry)
        if actor:
            actor.draw(c, t)
        if pip:
            pip.draw(c, t)
        tub(ctx, t)

N1 = Actor("noodle", [(None, dict(x=440, y=1450, s=1.2, mood="shocked", pose="up", look=(0.9, -0.1), rot=-0.10)), (("claim", "touched"), dict(x=380, rot=-0.16))])
def s_claim(c, t):
    bath(c, t, N1, 190 + 26 * math.sin(t * 5), ry=1230)
P2 = Actor("pip", [(None, dict(x=640, y=1440, s=1.15, mood="deadpan", pose="shrug", look=(-0.3, 0))), (("fact", "tornado"), dict(mood="smug", pose="up"))]); N2 = Actor("noodle", [(None, dict(x=270, y=1450, s=1.05, mood="shocked", pose="rest", look=(0.8, 0)))])
def s_fact(c, t):
    bath(c, t, N2, 60 + 20 * math.sin(t * 3), pip=P2)
N3 = Actor("noodle", [(None, dict(x=520, y=1520, s=1.5, mood="shocked", pose="shrug", look=(0, -0.9)))])
def s_here(c, t):
    bath(c, t, N3, 40, 12)
def s_hot(c, t):
    cold = t > c.w("hot", "but"); bath(c, t, None, 170 + 22 * math.sin(t * 3), 10, col=(0.62, 0.86, 1.0) if cold else (1, 0.86, 0.74))
    with c.plane() as ctx:
        if cold:
            ctx.rectangle(-400, -200, 1900, 1660); ctx.set_source_rgba(0.25, 0.55, 1.0, 0.18); ctx.fill()
            for i in range(9):
                x, y, r = 130 + (i % 3) * 230 + 40 * (i // 3 % 2), 900 + (i // 3) * 190, 28 + 9 * (i % 3)
                for a in range(3):
                    q = a * math.pi / 3 + t * 0.6 + i; ctx.move_to(x - r * math.cos(q), y - r * math.sin(q)); ctx.line_to(x + r * math.cos(q), y + r * math.sin(q))
                ctx.set_line_cap(1); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(8); ctx.stroke()
        else:
            for i, x in enumerate((220, 430, 640)):
                S.arrow(ctx, x, 1330 - 30 * math.sin(t * 5 + i), x, 820 - 30 * math.sin(t * 5 + i), ease_out_back(prog(t, c.t0 + 0.5 + i * 0.1, c.t0 + 0.9 + i * 0.1)), 46, (1, 0.45, 0.15))
        if cold:
            tk = c.on("hot", "cold"); ctx.save(); ctx.translate(430, 700); ctx.scale(max(0.04, tk), max(0.04, tk)); ctx.rotate(-0.05); D.label(ctx, "cold shower", 0, 0, size=78, bg=(0.72, 0.90, 1)); ctx.restore()

def swirl(ctx, x, y, t, k, R=360, arms=5, col=(0.75, 0.98, 1.0)):
    """Air curling round (x, y): spiral streaks that turn faster near the middle."""
    for a in range(arms):
        for j in range(3):
            ph = (t * 0.55 + j / 3 + a * 0.13) % 1; r0 = R * (1 - ph * 0.82) * k + 1
            for m in range(16):
                q = m / 16; r = r0 * (1 - 0.10 * q); an = a * TAU / arms + 8.5 * (1 - r0 / (R + 1)) + t * 2.4 + q * 1.25; p = (x + r * math.cos(an), y + r * math.sin(an))
                ctx.line_to(*p) if m else ctx.move_to(*p)
            ctx.set_line_cap(1); ctx.set_source_rgba(*INK, 0.45 * k * math.sin(math.pi * ph)); ctx.set_line_width(21 * (1 - ph * 0.5)); ctx.stroke_preserve(); ctx.set_source_rgba(*col, k * math.sin(math.pi * ph)); ctx.set_line_width(13 * (1 - ph * 0.5)); ctx.stroke()

def facing(ctx, t, bulge):
    """The curtain seen from the tub, face on: pleats bend toward a dimple at the swirl's centre."""
    cx, cy = 540, 900
    for i in range(-2, 24):
        col = [lerp(a, b, 0.5 + 0.5 * math.cos(i * math.pi)) for a, b in zip(CUR, CUR_D)]; x = -40 + i * 58
        def px(xx, y):
            d = math.hypot(xx - cx, (y - cy) * 0.8) / 330; f = 1 + 0.55 * bulge * math.exp(-d * d); return cx + (xx - cx) * f + 7 * math.sin(y / 120 + t * 2 + i)
        ys = range(-100, 2100, 50); ctx.move_to(px(x, -100), -100)
        for y in ys:
            ctx.line_to(px(x, y), y)
        for y in reversed(ys):
            ctx.line_to(px(x + 76, y), y)
        ctx.close_path(); ctx.set_source(lin(px(x, cy), 0, px(x + 76, cy) + 1, 0, (0, [k * 0.82 for k in CUR]), (0.5, [min(1, k + 0.04) for k in CUR]), (1, [k * 0.70 for k in CUR]))); ctx.fill()
    S.glow(ctx, cx - 60, cy - 90, 360, WHITE, 0.45 * bulge)

def grid(ctx, k):
    for i in range(34):
        for a in ((-60 + i * 60, -100, -60 + i * 60, 2100), (-100, -60 + i * 62, 1200, -60 + i * 62)):
            ctx.move_to(a[0], a[1]); ctx.line_to(a[2], a[3])
    ctx.set_source_rgba(0.15, 0.95, 0.95, 0.45 * k); ctx.set_line_width(4); ctx.stroke()
def s_sim(c, t):
    """The same shower turns into a wireframe on a monitor."""
    Z.room(c, blur=14, wall=((0.10, 0.12, 0.28), (0.24, 0.22, 0.44)), night=True, tag="lab"); k = ease(prog(t, c.w("sim", "inside") - 0.3, c.w("sim", "computer")))
    with c.plane() as ctx:
        S.glow(ctx, 540, 860, 800, (0.2, 0.8, 0.9), 0.4); D.rrect(ctx, 80, 330, 920, 1040, 46); D.fill_stroke(ctx, (0.16, 0.17, 0.24), lw=12); ctx.move_to(440, 1370); ctx.line_to(640, 1370); ctx.line_to(700, 1500); ctx.line_to(380, 1500); ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.32, 0.42), lw=10)
        ctx.save(); D.rrect(ctx, 122, 372, 836, 956, 20); ctx.clip(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.03, 0.10, 0.18); ctx.fill(); ctx.save(); ctx.translate(122, 340); ctx.scale(0.80, 0.72)
        shower(ctx, 330, 330, t, L=1000); curtain(ctx, 860, 1400, t, 90 * k, 950, 230, 1400); ctx.restore(); grid(ctx, 1.0); ctx.rectangle(122, 372 + (t * 300) % 956, 836, 16); ctx.set_source_rgba(0.5, 1, 1, 0.35); ctx.fill(); ctx.restore()
        q = c.on("sim", "computer", -0.15)
        if q > 0.05:
            ctx.save(); ctx.translate(540, 480); ctx.scale(q, q); D.label(ctx, "50,000 little cells", 0, 0, size=66, bg=(0.65, 1, 0.95)); ctx.restore()
def s_swirl(c, t):
    k = ease(prog(t, c.w("swirl", "curls") - 0.3, c.w("swirl", "tornado")))
    with c.plane() as ctx:
        facing(ctx, t, 0.0); shower(ctx, 540, 250, t, L=1700, spread=330, a=0.95 - 0.35 * k)
        for i, x in enumerate((250, 540, 830)):
            q = ease_out_back(prog(t, c.w("swirl", "drags") - 0.2 + i * 0.08, c.w("swirl", "drags") + 0.2 + i * 0.08)) * (1 - k); S.arrow(ctx, x, 620 + 30 * math.sin(t * 6), x, 1120 + 30 * math.sin(t * 6), q, 48, WHITE)
        swirl(ctx, 540, 900, t, k)
def s_low(c, t):
    k = ease(prog(t, c.w("low", "low") - 0.2, c.t1))
    with c.plane() as ctx:
        facing(ctx, t, k); swirl(ctx, 540, 900, t, 1.0); q = c.on("low", "low")
        ctx.arc(540, 900, 128 * max(0.02, q), 0, TAU); ctx.set_source_rgba(0.06, 0.10, 0.35, 0.85); ctx.fill()
        if q > 0.05:
            ctx.save(); ctx.translate(540, 900); ctx.scale(q, q); D.text(ctx, "low", 0, -30, 76, WHITE, INK, sw=16); D.text(ctx, "pressure", 0, 36, 50, WHITE, INK, sw=12); ctx.restore()
N8 = Actor("noodle", [(None, dict(x=370, y=1450, s=1.2, mood="shocked", pose="point_r", look=(0.9, 0)))])
def s_suck(c, t):
    bath(c, t, N8, 20 + 250 * ease(prog(t, c.w("suck", "sucks") - 0.1, c.w("suck", "curtain") + 0.2)), ry=880)
    with c.plane() as ctx:
        for i, y in enumerate((700, 880, 1060)):
            S.arrow(ctx, 1040, y, 830 - 20 * math.sin(t * 8 + i), y, ease_out_back(prog(t, c.w("suck", "sucks") + i * 0.07, c.w("suck", "sucks") + 0.35 + i * 0.07)), 42, WHITE)
P9 = Actor("pip", [(None, dict(x=540, y=1530, s=1.2, mood="smug", pose="up", look=(0, -0.6)))])
def s_prize(c, t):
    Z.solid(c, (0.98, 0.70, 0.25), (0.80, 0.30, 0.35), WHITE); k = c.on("prize", "ig", d=0.4)
    with c.plane() as ctx:
        P9.draw(c, t); ctx.save(); ctx.translate(540, 760); ctx.scale(max(0.04, k), max(0.04, k)); ctx.rotate(0.05 * math.sin(t * 3))
        for sd in (-1, 1):
            ctx.move_to(sd * 30, 120); ctx.line_to(sd * 170, 400); ctx.line_to(sd * 90, 380); ctx.line_to(sd * 60, 440); ctx.line_to(-sd * 40, 160); ctx.close_path(); D.fill_stroke(ctx, D.CORAL, lw=9)
        ctx.arc(0, 0, 235, 0, TAU); ctx.set_source(lin(-200, -200, 200, 200, (0, (1, 0.93, 0.55)), (1, (0.90, 0.58, 0.10)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke(); ctx.arc(0, 0, 192, 0, TAU); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(7); ctx.stroke()
        D.text(ctx, "IG NOBEL", 0, -50, 82, INK); D.text(ctx, "2001", 0, 50, 110, (0.80, 0.18, 0.25)); ctx.restore(); q = c.on("prize", "partial"); S.tag(ctx, "partial solution", 540, 330, 540, 530, q, size=64)
N10 = Actor("noodle", [(None, dict(x=430, y=1470, s=1.35, mood="shocked", pose="chin", look=(0.9, 0)))])
def s_ghost(c, t):
    k = ease(prog(t, c.w("ghost", "ghost") - 0.3, c.w("ghost", "ghost") + 0.1)); bath(c, t, N10, 70 + 15 * math.sin(t * 3))
    with c.plane() as ctx:                                                    # the folds look back
        for x in (905, 1000):
            ctx.save(); ctx.translate(x, 800); ctx.scale(30, 46 * k + 0.5); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.save(); ctx.translate(952, 935); ctx.scale(44, 60 * k + 0.5); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgb(*INK); ctx.fill(); ctx.rectangle(-400, -200, 1900, 2400); ctx.set_source_rgba(0.05, 0.04, 0.20, 0.38 * k); ctx.fill()
P11 = Actor("pip", [(None, dict(x=560, y=1440, s=1.4, mood="deadpan", pose="hips", look=(0, 0)))])
def s_heavy(c, t):
    bath(c, t, P11, 20)
N12 = Actor("noodle", [(None, dict(x=440, y=1450, s=1.2, mood="smug", pose="hips", look=(0.9, 0)))])
def s_loop(c, t):
    bath(c, t, N12, 20 + 175 * ease(prog(t, c.w("loop", "ghost"), B.end_t(c.tl) + 0.5)), ry=1230)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 560, 1000), (1.22, 560, 1100))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1010), (1.08, 520, 1060)), "left"),
    Shot(("here", -0.06), s_here, ((1.05, 540, 1080), (1.12, 540, 1120))),
    Shot(("hot", -0.08), s_hot, ((1.0, 540, 980), (1.08, 520, 1000)), "up"),
    Shot(("sim", -0.08), s_sim, ((0.98, 540, 930), (1.10, 540, 880)), "zoom"),
    Shot(("swirl", -0.08), s_swirl, ((1.0, 540, 960), (1.12, 540, 920)), "zoom"),
    Shot(("low", -0.05), s_low, ((1.12, 540, 920), (1.32, 540, 930))),
    Shot(("suck", -0.06), s_suck, ((1.0, 540, 1000), (1.08, 560, 1020)), "iris"),
    Shot(("prize", -0.06), s_prize, ((1.0, 540, 960), (1.05, 540, 960)), "up"),
    Shot(("ghost", -0.06), s_ghost, ((1.0, 540, 1010), (1.18, 640, 1010))),
    Shot(("heavy", -0.06), s_heavy, ((1.0, 540, 1010), (1.08, 540, 1050))),
    Shot(("loop", -0.06), s_loop, ((1.12, 560, 1050), (1.0, 560, 1000))),
], cap_y=1570, shakes=[(("claim", "touched"), 0.4, 16), (("suck", "sucks"), 0.35, 12)],
   beats=[("claim", "touched"), ("fact", "tornado"), ("hot", "rising"), ("hot", "but"), ("hot", "cold"), ("sim", "inside"), ("swirl", "drags"), ("swirl", "curls"), ("swirl", "sideways"), ("low", "low"), ("suck", "sucks"), ("prize", "partial"), ("ghost", "ghost"), ("loop", "ghost")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
