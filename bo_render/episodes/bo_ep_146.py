"""BO-146 (Mon Apr 19 2027): the best eyelash length is about one third of the eye's width.

Claim: across 22 mammal species, from hedgehog to giraffe, lashes are about a third as long as the eye is wide. In a wind tunnel that length
cut dust landing on the eye and drying roughly in half; longer lashes scoop air back onto it.
Source: G. J. Amador, W. Mao, P. DeMercurio, C. Montero, J. Clewis, A. Alexeev & D. L. Hu, "Eyelashes divert airflow to protect the
eye", J. R. Soc. Interface 12, 20141294 (2015), PMC4387520 (read).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-146", hook="YOUR LASHES CAN\nBE *TOO LONG*", hook_out=2.2, hook_y=250, bpm=122, peak="third", clean_audio=True,
            next_tease="Why are your eyes red in photos?")
SCRIPT = [
    ("noodle", "Longer lashes, better lashes!", {"id": "claim"}),
    ("pip", "Not if you like your eyes.", {"id": "fact"}),
    ("pip", "Scientists measured twenty two animals, from hedgehog to giraffe.", {"id": "zoo"}),
    ("pip", "Same rule in nearly all of them. Lashes a third as long as the eye is wide.", {"id": "third"}),
    ("noodle", "Why a third?", {"id": "why"}),
    ("pip", "So they built an eye, and turned on the wind.", {"id": "wind"}),
    ("pip", "No lashes: air sweeps right across. Dust lands. The eye dries.", {"id": "none"}),
    ("pip", "At one third, the lashes hold a calm pocket. Half the dust, half the drying.", {"id": "calm"}),
    ("pip", "Too long, and they act like a scoop. The wind goes right back in.", {"id": "scoop"}),
    ("noodle", "Ow. Ow. So these are wind scoops.", {"id": "ow"}),
    ("noodle", "But they look amazing.", {"id": "loop", "gap": 0.35}),
]
SFX = [("claim", "pop"), ("fact", "pop"), ("zoo", "whoosh", -0.1), ("third", "ding_hi", 1.9), ("why", "pop"), ("wind", "whoosh", -0.1), ("none", "whoosh", -0.1), ("calm", "ding", 0.1), ("scoop", "whoosh", -0.1), ("ow", "pop"), ("loop", "pop")]
PINK = ((1.0, 0.72, 0.82), (0.86, 0.42, 0.66))


def salon(c, blur=8):
    Z.room(c, blur=blur, floor=1480, wall=((1.0, 0.78, 0.86), (0.98, 0.58, 0.72)), tag="salon")

def lashes(ctx, x, y, s, L, t):
    """Noodle's false lashes: seven curls over each eye."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        for i in range(7):
            a = -math.pi / 2 + (i - 3) * 0.30; x0, y0 = sd * 46 + 38 * math.cos(a), -190 + 44 * math.sin(a); fl = 0.12 * math.sin(t * 7 + i * 0.4); q = a * 1.0 + (i - 3) * 0.10 + fl
            ctx.new_path(); ctx.move_to(x0, y0); ctx.curve_to(x0 + L * 0.5 * math.cos(q), y0 + L * 0.5 * math.sin(q), x0 + L * 0.8 * math.cos(q + 0.1), y0 + L * 0.8 * math.sin(q + 0.1), x0 + L * math.cos(q + 0.22 * (1 if i > 3 else -1)), y0 + L * math.sin(q + 0.22 * (1 if i > 3 else -1))); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
def diva(c, t, x, y, s, L=92, **k):
    m = c.tl.mouth("noodle", t); D.noodle(c.ctx, x, y, s=s, t=t, mouth=m, **k); lashes(c.ctx, x, y - 6 * m * s, s, L, t)
def s_claim(c, t):
    salon(c)
    with c.plane() as ctx:
        D.rrect(ctx, 690, 700, 330, 520, 160); D.fill_stroke(ctx, (0.98, 0.80, 0.35), lw=12); D.rrect(ctx, 724, 734, 262, 452, 130); D.fill_stroke(ctx, (0.80, 0.94, 1.0), lw=8); P.line(ctx, [(780, 1060), (930, 860)], 14, (1, 1, 1, 0.8)); P.line(ctx, [(855, 1220), (855, 1476)], 36, (0.98, 0.80, 0.35), 9)
        S.shadow(ctx, 380, 1530, 260, 30); diva(c, t, 380, 1530, 1.75, mood="smug", look=(0.6, -0.1), pose="hips")
P2 = Actor("pip", [(None, dict(x=540, y=1530, s=1.9, mood="deadpan", pose="hips", look=(-0.3, 0)))])
def s_fact(c, t):
    Z.solid(c, *PINK, WHITE)
    with c.plane():
        P2.draw(c, t)

# ---- five animals, each eye drawn with a lash exactly 1/3 of its width
ZOO = [("hedgehog", (0.55, 0.42, 0.34), 0.42), ("snow leopard", (0.62, 0.68, 0.78), 0.62), ("kangaroo", (0.80, 0.55, 0.36), 0.78), ("camel", (0.88, 0.72, 0.45), 0.92), ("giraffe", (0.98, 0.80, 0.42), 1.1)]
def aeye(ctx, x, y, w, col, k=1.0, iris=(0.45, 0.28, 0.14), meas=0.0):
    """Animal eye of width w with lashes of length w/3."""
    r = w / 2 / 1.35; P.eye(ctx, x, y, r, (0, 0.1), iris, 0.42, 0.12)
    for i in range(9):
        a = math.pi + (i + 1) / 10 * math.pi; x0, y0 = x + w / 2 * math.cos(a), y + r * 0.86 * math.sin(a); L = w / 3 * k; q = -math.pi / 2 + (a - 1.5 * math.pi) * 0.6; P.line(ctx, [(x0, y0), (x0 + L * math.cos(q), y0 + L * math.sin(q))], max(5, w * 0.022))
def s_zoo(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.16, 0.44, 0.40)), (1, (0.06, 0.20, 0.24)))); ctx.fill(); a, b = c.w("zoo", "from") - 0.35, c.t1
    with c.plane() as ctx:
        P.shout(ctx, "22 mammals", 540, 260, c.on("zoo", "twenty"), 130, YELLOW)
        for i, (nm, col, s) in enumerate(ZOO):
            k = ease_out_back(prog(t, c.t0 + 0.15 + i * 0.35, c.t0 + 0.5 + i * 0.35)); y = 470 + i * 215 + i * 6
            if k > 0.05:
                ctx.save(); ctx.translate(540, y); ctx.scale(k, k); D.rrect(ctx, -430, -95, 860, 190, 40); D.fill_stroke(ctx, col, lw=11); D.text(ctx, nm, -390, 0, 74, WHITE, INK, sw=18, align="left"); aeye(ctx, 260, 22, 190 * s + 20, col); ctx.restore()
def s_third(c, t):
    """The rule, measured on one big eye: the eye is three lashes wide."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.99, 0.80, 0.46)), (1, (0.90, 0.56, 0.24)))); ctx.fill()
    with c.plane() as ctx:
        r = S.rng(8)
        for i in range(24):
            P.oval(ctx, r.uniform(-60, 1140), r.choice((r.uniform(100, 420), r.uniform(1240, 1900))), r.uniform(60, 120), r.uniform(50, 90), (0.62, 0.32, 0.12, 0.85), 0, r.uniform(0, 3))
        w = 780; aeye(ctx, 540, 860, w, None, ease_out(prog(t, c.t0, c.t0 + 0.5))); a, b = c.w("third", "third"), c.w("third", "wide"); y = 1240; k = prog(t, a - 0.1, a + 0.35)
        P.line(ctx, [(540 - w / 2, y), (540 - w / 2 + w * prog(t, a - 0.1, b + 0.2), y)], 16, WHITE, 6)
        for i in range(3):
            q = ease_out_back(prog(t, a + 0.1 + i * 0.3, a + 0.4 + i * 0.3))
            if q > 0.05:
                ctx.save(); ctx.translate(540 - w / 2 + (i + 0.5) * w / 3, y + 80); ctx.scale(q, q); D.label(ctx, "1/3", 0, 0, size=70, bg=YELLOW if i == 0 else WHITE); ctx.restore()
        for i in range(4):
            P.line(ctx, [(540 - w / 2 + i * w / 3, y - 26), (540 - w / 2 + i * w / 3, y + 26)], 12, WHITE, 5) if t > a + 0.1 * i else None
        S.tag(ctx, "lash: 1/3", 760, 360, 540, 860 - 0.98 * 289 * 0.86 - w / 6, c.on("third", "lashes"), size=72, bg=YELLOW)
N5 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.0, mood="neutral"))])
def s_why(c, t):
    salon(c, 14)
    with c.plane() as ctx:
        diva(c, t, 540, 1530, 1.9, mood="worried", look=(0, -0.3), pose="shrug")

# ---- wind tunnel, seen from the side: a bowl-shaped eye, lashes as a fence on its rim, air from the left
EX, EY, EW = 560, 1180, 460                                   # eye opening centre, height of the rim, opening width
def tunnel(c, t, L, calm, dust_in, lab):
    """L = lash length in eye widths. calm = 0..1 speed drop over the eye. Streamlines are drawn, not solved."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.20, 0.36)), (1, (0.04, 0.08, 0.18)))); ctx.fill()
    with c.plane() as ctx:
        ctx.rectangle(-300, 420, 1700, 760); ctx.set_source(lin(0, 420, 0, 1180, (0, (0.55, 0.82, 0.95)), (1, (0.84, 0.96, 1.0)))); ctx.fill(); P.line(ctx, [(-300, 420), (1400, 420)], 18, (0.75, 0.80, 0.90), 8)
        P.path(ctx, f"M -300 {EY} L {EX - EW / 2} {EY} C {EX - EW / 2 + 40} {EY + 210} {EX + EW / 2 - 40} {EY + 210} {EX + EW / 2} {EY} L 1400 {EY} L 1400 1500 L -300 1500 Z"); P.ink(ctx, (0.96, 0.74, 0.56), 12)
        ctx.save(); P.path(ctx, f"M {EX - EW / 2} {EY} C {EX - EW / 2 + 40} {EY + 210} {EX + EW / 2 - 40} {EY + 210} {EX + EW / 2} {EY} Z"); ctx.clip(); ctx.rectangle(EX - EW, EY + 62, EW * 2, 300); ctx.set_source_rgb(1, 1, 1); ctx.fill(); P.oval(ctx, EX, EY + 175, 120, 90, (0.30, 0.60, 0.40), 9); P.oval(ctx, EX, EY + 185, 56, 60, INK, 0); ctx.rectangle(EX - EW, EY + 62, EW * 2, 14); ctx.set_source_rgba(0.45, 0.80, 1.0, 0.9); ctx.fill(); ctx.restore()
        l = L * EW
        for sd in (-1, 1):
            for i in range(3):
                if l:
                    x0 = EX + sd * (EW / 2 + 8 + i * 14); P.line(ctx, [(x0, EY), (x0 + sd * 0.16 * l + 8 * math.sin(t * 11 + i) * L, EY - l)], 10)
        for j in range(9):                                      # air
            y0 = 480 + j * 78; near = max(0.0, (y0 - 760) / 340)
            def yy(x):
                u = math.exp(-((x - EX) / (EW * 0.62)) ** 2); base = y0
                if calm == 1:
                    return base - 0.55 * l * near * u - 10 * u
                if calm < 0:                                      # scoop: the low streams are led down into the eye
                    d = max(0.0, 1 - abs(y0 - (EY - l * 0.55)) / 240); return base + d * 380 * math.exp(-((x - EX + 10) / (EW * 0.30)) ** 2)
                return base + 90 * near * math.exp(-((x - EX) / (EW * 0.36)) ** 2)
            sp = 1.0
            for k in range(5):
                u = (t * 0.55 * sp + k / 5 + j * 0.13) % 1; xa = -200 + 1500 * u; pts = [(xa + q * 22, min(yy(xa + q * 22), EY + 50 if abs(xa + q * 22 - EX) < EW / 2 - 20 else EY - 14)) for q in range(9)]; P.line(ctx, pts, 9, (0.12, 0.50, 0.85, 0.85)); 
        r = S.rng(41)
        for i in range(26):                                       # dust
            u = (t * (0.40 + 0.12 * r.random()) + r.random()) % 1; x = -200 + 1500 * u; y1 = r.uniform(800, 1120); dep = i % 13 < dust_in; f = prog(x, EX - EW * 0.35, EX + r.uniform(-60, 90))
            y = lerp(y1, EY + 60, ease(f)) if dep else (y1 - 0.5 * l * math.exp(-((x - EX) / (EW * 0.6)) ** 2) if calm == 1 else y1)
            if dep and f >= 1:
                x = EX + r.uniform(-60, 90)
            P.oval(ctx, x, y, 12, 12, (0.55, 0.36, 0.20), 4)
        if calm == 1:
            ctx.save(); P.oval(ctx, EX, EY - 10, EW * 0.47, l * 0.8); ctx.set_source_rgba(0.55, 1.0, 0.70, 0.45); ctx.fill(); ctx.restore()
        P.say(ctx, lab, 540, 330, 1, 80, YELLOW)
def s_wind(c, t):
    tunnel(c, t, 0.0, 0, 0, "wind tunnel")
    with c.plane() as ctx:
        k = c.on("wind", "eye"); S.tag(ctx, "model eye", 800, 1370, EX + 60, EY + 120, k, size=60); a = c.w("wind", "turned"); f = t * 9 + max(0, t - a) * 26; P.oval(ctx, 120, 800, 170, 170, (0.86, 0.90, 0.96), 13)
        for i in range(4):
            q = f + i * TAU / 4; ctx.save(); ctx.translate(120, 800); ctx.rotate(q); P.oval(ctx, 82, 0, 66, 32, (0.35, 0.60, 0.92), 8, 0.35); ctx.restore()
        P.oval(ctx, 120, 800, 28, 28, (0.95, 0.35, 0.30), 9)
def s_none(c, t):
    tunnel(c, t, 0.0, 0, 9, "no lashes")
    with c.plane() as ctx:
        P.say(ctx, "dust lands", 300, 1370, c.on("none", "dust"), 68, (1, 0.74, 0.62)); P.say(ctx, "dries out", 800, 1370, c.on("none", "dries"), 68, (1, 0.74, 0.62))
def s_calm(c, t):
    tunnel(c, t, 1 / 3 * ease_out_back(prog(t, c.t0 + 0.1, c.t0 + 0.6)), 1, 2, "lashes: 1/3")
    with c.plane() as ctx:
        P.say(ctx, "calm pocket", EX, 1130, c.on("calm", "calm"), 60, (0.75, 1.0, 0.80)); P.say(ctx, "half the dust", 290, 1370, c.on("calm", "dust"), 66); P.say(ctx, "half the drying", 800, 1370, c.on("calm", "drying"), 66)
def s_scoop(c, t):
    tunnel(c, t, lerp(1 / 3, 0.95, ease(prog(t, c.t0, c.t0 + 0.6))), -1, 8, "too long")
    with c.plane() as ctx:
        S.arrow(ctx, 290, 700, 560, 1200, min(1, c.on("scoop", "scoop")), 52, (1.0, 0.35, 0.25)); P.say(ctx, "scoop!", 250, 620, c.on("scoop", "scoop"), 84, (1, 0.74, 0.62), -0.05)
def s_ow(c, t):
    salon(c)
    with c.plane() as ctx:
        diva(c, t, 560, 1530, 1.7, 92, mood="worried", look=(-0.9, 0.1), pose=((-90, -80), (40, 60)), rot=0.06 + 0.02 * math.sin(t * 20))
        for i in range(12):
            q = (t * 1.4 + i * 0.37) % 1; y = 1000 + (i * 97) % 460; P.line(ctx, [(-160 + 1300 * q, y), (-20 + 1300 * q, y)], 10, (1, 1, 1, 0.9 * (1 - q)))
def s_loop(c, t):
    salon(c)
    with c.plane() as ctx:
        diva(c, t, 540, 1530, 1.9, 92, mood="smug", look=(0.5, -0.2), pose="up")
        for i in range(6):
            q = max(0, math.sin(t * 5 + i * 1.7)); P.sparkle(ctx, 150 + i * 156, 900 + 110 * math.sin(i * 2.3), 46 * q + 1)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.12, 480, 1130))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1080), (1.08, 540, 1120)), "left"),
    Shot(("zoo", -0.08), s_zoo, ((1.0, 540, 940), (1.0, 540, 940)), "up"),
    Shot(("third", -0.08), s_third, ((1.0, 540, 900), (1.05, 540, 900)), "zoom"),
    Shot(("why", -0.06), s_why, ((1.0, 540, 1080), (1.06, 540, 1110))),
    Shot(("wind", -0.08), s_wind, ((1.0, 540, 930), (1.04, 540, 930)), "left"),
    Shot(("none", -0.06), s_none, ((1.04, 540, 930), (1.12, 560, 980))),
    Shot(("calm", -0.06), s_calm, ((1.0, 540, 930), (1.08, 560, 970))),
    Shot(("scoop", -0.06), s_scoop, ((1.0, 540, 930), (1.05, 560, 940))),
    Shot(("ow", -0.08), s_ow, ((1.0, 540, 1080), (1.06, 540, 1110)), "right"),
    Shot(("loop", -0.08), s_loop, ((1.1, 540, 1120), (1.0, 540, 1080))),
], cap_y=1680, shakes=[], beats=[("claim", "better"), ("zoo", "twenty"), ("zoo", "from"), ("zoo", "giraffe"), ("third", "lashes"), ("third", "third"), ("third", "long"), ("third", "wide"), ("wind", "eye"), ("wind", "turned"), ("none", "sweeps"), ("none", "dust"), ("none", "dries"), ("calm", "calm"), ("calm", "dust"), ("calm", "drying"), ("scoop", "scoop"), ("scoop", "right"), ("ow", "wind")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
