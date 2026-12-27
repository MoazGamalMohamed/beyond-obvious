"""BO-139 (Mon Apr 12 2027): why wet cloth, sand and pavement look darker, although water is clear.

Claim: light that would have bounced straight out of dry cloth is partly turned back at the top of the water film (total internal
reflection), so it hits the cloth again, and every hit absorbs a little more. Less light gets out, so it looks darker.
Sources: J. Lekner & M. Dorf, "Why some things are darker when wet", Applied Optics 27, 1278 (1988) (after A. Angstrom, 1925);
NC State University news, "Why do things look darker when they are wet?".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-139", hook="WATER IS CLEAR.\nSO WHY IS THIS *DARK?*", hook_out=2.3, hook_y=250, bpm=112, peak="eat", clean_audio=True,
            next_tease="Why do wheels spin backwards on video?")
SCRIPT = [
    ("noodle", "Oops. Relax, it's only water!", {"id": "claim"}),
    ("pip", "Sure. But water is clear. So why is the spot dark?", {"id": "ask"}),
    ("noodle", "Because wet is a color?", {"id": "guess"}),
    ("pip", "Nope. Follow the light. On dry cloth, it hits once, and bounces out to your eye.", {"id": "dry"}),
    ("pip", "Now add water. Some of that light can't get out. It bounces off the water's skin, right back down.", {"id": "wet"}),
    ("pip", "Down again. And again. And every time it lands, the cloth eats a bit more.", {"id": "eat"}),
    ("pip", "Less light comes out. So it looks darker.", {"id": "less"}),
    ("noodle", "Same thing on the sidewalk!", {"id": "walk"}),
    ("pip", "And on sand. Let it dry, and the color comes back.", {"id": "sand"}),
    ("noodle", "See? Told you. Only water.", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("ask", "pop"), ("guess", "pop"), ("dry", "whoosh", -0.1), ("wet", "whoosh", -0.1), ("eat", "ding_hi", 0.1), ("less", "ding", 0.1), ("walk", "whoosh", -0.1), ("sand", "whoosh", -0.1), ("loop", "pop")]
CLOTH, WETC = (0.45, 0.66, 0.86), (0.22, 0.36, 0.55)


def yard(c, blur=7):
    Z.street(c, blur=blur, floor=1440, tag="city")

def spilled(c, t, x, y, s, **st):
    """Noodle in a T-shirt with a wet patch: the body first, then the shirt over its lower half."""
    ctx = c.ctx; S.shadow(ctx, x, y, 170 * s, 26 * s, 0.35); m = c.tl.mouth("noodle", t); D.noodle(ctx, x, y - 26 * s, s=s, t=t, mouth=m, **st)
    ctx.save(); ctx.translate(x, y - 26 * s - 6 * m * s); ctx.scale(s, s)
    d = "M -147 -84 C -120 -74 -70 -72 -44 -76 C -24 -48 24 -48 44 -76 C 70 -72 120 -74 147 -84 L 152 6 C 100 20 -100 20 -152 6 Z"; g = lin(-152, 0, 152, 0, (0, (0.36, 0.55, 0.76)), (0.35, (0.58, 0.78, 0.95)), (1, (0.36, 0.55, 0.76))); P.path(ctx, d); P.ink(ctx, g, 8)
    ctx.save(); P.path(ctx, d); ctx.clip(); r = S.rng(4); ctx.new_path()
    for i in range(9):
        q = i / 9 * TAU; ctx.new_sub_path(); ctx.arc(66 + 30 * math.cos(q), -30 + 20 * math.sin(q), r.uniform(17, 27), 0, TAU)
    ctx.new_sub_path(); ctx.arc(66, -30, 30, 0, TAU); ctx.set_source_rgb(*WETC); ctx.fill(); ctx.restore(); P.path(ctx, d); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def s_claim(c, t):
    yard(c)
    with c.plane():
        spilled(c, t, 540, 1470, 2.3, mood="worried", look=(0.7 * math.sin(t * 3), 0.1), pose=((-70, -40), (70, -40)))
P2 = Actor("pip", [(None, dict(x=230, y=1490, s=1.3, mood="smug", pose="chin", look=(0.8, -0.1))), (("ask", "why"), dict(pose="point_r", mood="deadpan"))])
def s_ask(c, t):
    yard(c)
    with c.plane() as ctx:
        P2.draw(c, t); spilled(c, t, 730, 1490, 1.7, mood="worried", look=(-0.8, 0.1), pose="rest")
        P.say(ctx, "clear water", 270, 1040, c.on("ask", "clear"), 64, (0.75, 0.92, 1)); S.tag(ctx, "dark spot?", 900, 900, 850, 1435, c.on("ask", "dark"), size=70, bg=YELLOW)
def s_guess(c, t):
    Z.solid(c, (0.35, 0.72, 0.95), (0.12, 0.38, 0.72), WHITE)
    with c.plane():
        spilled(c, t, 540, 1470, 2.2, mood="happy", look=(0, -0.3), pose="shrug")

# ---- inside the cloth: a light ball with a health bar
FY = 1290
def macro(c, water=0.0):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (1.0, 0.95, 0.80)), (1, (0.98, 0.78, 0.55)))); ctx.fill()
    def weave(q):
        q.rectangle(0, 0, 1700, 900); q.set_source_rgb(0.30, 0.47, 0.66); q.fill()
        for j in range(8):
            for i in range(15):
                x, y = i * 120 + (j % 2) * 60 - 60, j * 78 + 34; P.oval(q, x, y, 66, 42, lin(0, y - 42, 0, y + 42, (0, (0.62, 0.80, 0.96)), (1, (0.34, 0.53, 0.74))), 7)
                P.line(q, [(x - 40, y - 8), (x + 40, y - 12)], 5, (1, 1, 1, 0.45))
    with c.plane() as ctx:
        S.layer(ctx, "weave", weave, -310, FY - 10, 1700, 900)
        if water > 0:
            y = FY - 330 * water; ctx.rectangle(-310, y, 1700, FY + 26 - y); ctx.set_source(lin(0, y, 0, FY + 20, (0, (0.35, 0.75, 1.0), 0.55), (1, (0.15, 0.50, 0.90), 0.45))); ctx.fill()
            P.line(ctx, [(x, y + 5 * math.sin(x * 0.02 + c.t * 3)) for x in range(-310, 1400, 30)], 12, (1, 1, 1, 0.9))

def photon(ctx, x, y, e, t, sad=False):
    """The light ball; e = share of its light left."""
    r = 60; S.glow(ctx, x, y, 90 + 200 * e, (1, 0.88, 0.25), 0.9 * e); col = tuple(lerp(a, b, e) for a, b in zip((0.50, 0.42, 0.30), (1.0, 0.86, 0.20)))
    for i in range(10):
        a = i / 10 * TAU + t * 1.5; P.line(ctx, [(x + 72 * math.cos(a), y + 72 * math.sin(a)), (x + (76 + 26 * e) * math.cos(a), y + (76 + 26 * e) * math.sin(a))], 11, col, 4)
    P.oval(ctx, x, y, r, r, col, 9)
    for sd in (-1, 1):
        P.oval(ctx, x + sd * 20, y - 10, 13, 17, WHITE, 4); P.oval(ctx, x + sd * 20, y - 6, 6, 8, INK, 0)
    ctx.new_path(); (ctx.arc_negative if sad else ctx.arc)(x, y + (34 if sad else 14), 16, math.pi if sad else 0.2, 0 if sad else math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, x - 66, y - 136, 132, 26, 13); D.fill_stroke(ctx, WHITE, lw=6); D.rrect(ctx, x - 61, y - 131, max(10, 122 * e), 16, 8); ctx.set_source_rgb(*((0.30, 0.80, 0.35) if e > 0.55 else (0.98, 0.65, 0.15) if e > 0.3 else (0.92, 0.25, 0.25))); ctx.fill()

def along(P_, t):
    """P_ = [(time, x, y, energy after this point)]: straight flight, with energy lost on arrival."""
    if t <= P_[0][0]:
        return P_[0][1], P_[0][2], P_[0][3]
    for a, b in zip(P_, P_[1:]):
        if t < b[0]:
            k = (t - a[0]) / (b[0] - a[0]); return lerp(a[1], b[1], k), lerp(a[2], b[2], k), a[3]
    return P_[-1][1], P_[-1][2], P_[-1][3]

def trail(ctx, P_, t):
    pts = [(p[1], p[2]) for p in P_ if p[0] <= t]; x, y, _ = along(P_, t); P.line(ctx, pts + [(x, y)], 12, (1.0, 0.72, 0.10, 0.75), 0, [2, 26])

def s_dry(c, t):
    macro(c); h, o, e = c.w("dry", "hits"), c.w("dry", "bounces"), c.w("dry", "eye"); Q = [(c.w("dry", "follow") - 0.1, 40, 420, 1.0), (h + 0.1, 470, FY - 66, 0.72), (e + 0.1, 860, 470, 0.72)]
    with c.plane() as ctx:
        P.eye(ctx, 880, 400, 110, (-0.6, 0.7), (0.45, 0.30, 0.18), 0.4); trail(ctx, Q, t); photon(ctx, *along(Q, t), t); P.say(ctx, "1 hit", 470, FY + 70, c.on("dry", "hits", 0.1), 84, YELLOW)
        P.say(ctx, "dry cloth", 850, FY + 70, c.on("dry", "dry"), 62)
WY = FY - 330
def s_wet(c, t):
    a = c.w("wet", "add"); w = ease_out(prog(t, a - 0.1, a + 0.5)); macro(c, w); h1, up, dn = c.w("wet", "some") - 0.1, c.w("wet", "bounces"), c.w("wet", "down") + 0.15
    Q = [(a + 0.55 if a + 0.55 < h1 - 0.3 else h1 - 0.4, 60, 440, 1.0), (h1 + 0.1, 260, FY - 66, 0.72), (up + 0.05, 520, WY + 72, 0.72), (dn, 760, FY - 66, 0.52)]
    with c.plane() as ctx:
        trail(ctx, Q, t); photon(ctx, *along(Q, t), t, t > up); S.tag(ctx, "the water's skin", 640, 720, 520, WY, c.on("wet", "bounces"), size=66)
def s_eat(c, t):
    macro(c, 1.0); a, b, e, z = c.w("eat", "again"), c.w("eat", "and"), c.w("eat", "lands"), c.w("eat", "eats"); dt = (c.t1 - c.t0 - 0.5) / 7; x0 = 110; L = [0.52, 0.52, 0.37, 0.37, 0.26, 0.26, 0.18, 0.18]
    Q = [(c.t0 + i * dt, x0 + i * 122, WY + 72 if i % 2 else FY - 66, L[i]) for i in range(8)]
    with c.plane() as ctx:
        trail(ctx, Q, t); photon(ctx, *along(Q, t), t, True)
        for i in range(2, 7, 2):
            P.shout(ctx, f"hit {i // 2 + 1}" if i else "", x0 + i * 122, FY + 90, ease_out_back(prog(t, Q[i][0], Q[i][0] + 0.25)), 86, YELLOW)
        P.say(ctx, "the cloth eats a bit more each time", 540, 640, c.on("eat", "cloth"), 62, WHITE)
def s_less(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgb(0.98, 0.86, 0.62); ctx.fill(); ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgb(0.16, 0.30, 0.48); ctx.fill(); k = ease(prog(t, c.t0, c.w("less", "out")))
    with c.plane() as ctx:
        for x, nm, n, col, e in ((270, "dry", 7, CLOTH, 1.0), (810, "wet", 3, WETC, 0.45)):
            ctx.rectangle(x - 270, 1080, 540, 1000); ctx.set_source(lin(0, 1080, 0, 1400, (0, tuple(min(1, q + 0.06) for q in col)), (1, tuple(q * 0.8 for q in col)))); ctx.fill(); P.line(ctx, [(x - 270, 1080), (x + 270, 1080)], 11)
            for i in range(n):
                xx = x + (i - (n - 1) / 2) * 66; S.arrow(ctx, xx, 1040, xx + (i - (n - 1) / 2) * 18, 1040 - 420, max(0.06, k), 26, (1.0, 0.80, 0.15))
            P.say(ctx, nm, x, 1230, 1, 92, YELLOW if nm == "wet" else WHITE); D.text(ctx, "light out", x, 480, 66, WHITE, INK, sw=16)
        P.line(ctx, [(540, -100), (540, 2100)], 12)
N8 = Actor("noodle", [(None, dict(x=300, y=1480, s=1.25, mood="shocked", pose="point_r", look=(0.8, 0.5)))])
def s_walk(c, t):
    yard(c, 4)
    with c.plane() as ctx:
        ctx.save(); ctx.rectangle(-300, 1444, 1700, 90); ctx.clip(); P.oval(ctx, 760, 1492, 300 * c.on("walk", 0.0), 44, (0.25, 0.25, 0.28, 0.75), 0); ctx.restore(); r = S.rng(2)
        for i in range(22):
            q = (t * 1.6 + r.random()) % 1; x = r.uniform(520, 1000); P.line(ctx, [(x, lerp(300, 1480, q)), (x, lerp(300, 1480, q) + 46)], 7, (0.45, 0.78, 1, 0.9))
        N8.draw(c, t); S.tag(ctx, "wet: darker", 770, 1180, 770, 1485, c.on("walk", "sidewalk"), size=64, bg=YELLOW)
P9 = Actor("pip", [(None, dict(x=250, y=1450, s=1.2, mood="happy", pose="present", look=(0.7, 0.4)))])
def s_sand(c, t):
    Z.field(c, blur=7, floor=1330, sky=((0.10, 0.55, 0.90), (0.75, 0.95, 1.0)), hills=((0.15, 0.60, 0.80), (0.10, 0.50, 0.75)), ground=((0.98, 0.86, 0.60), (0.86, 0.68, 0.40)), tag="beach"); d = c.w("sand", "dry"); k = 1 - ease(prog(t, d, c.t1))
    with c.plane() as ctx:
        ctx.save(); ctx.rectangle(-300, 1334, 1700, 800); ctx.clip(); P.oval(ctx, 640, 1400, 520, 120, (0.52, 0.38, 0.22, 0.75 * k + 0.02), 0); ctx.restore(); P9.draw(c, t); P.say(ctx, "drying...", 720, 1130, c.on("sand", "dry"), 66, YELLOW)
        for i in range(4):
            q = (t * 0.6 + i / 4) % 1; a = (1 - q) * prog(t, d, d + 0.3); P.line(ctx, [(560 + i * 100 + 16 * math.sin(j * 0.8 + t * 4), 1360 - 160 * q - j * 14) for j in range(8)], 11, (1, 1, 1, 0.7 * a))
def s_loop(c, t):
    yard(c)
    with c.plane():
        spilled(c, t, 540, 1470, 2.3, mood="smug", look=(0.5, 0.0), pose="hips")

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1090), (1.1, 540, 1140))),
    Shot(("ask", -0.08), s_ask, ((1.0, 540, 1080), (1.12, 600, 1150)), "left"),
    Shot(("guess", -0.06), s_guess, ((1.0, 540, 1080), (1.08, 540, 1110))),
    Shot(("dry", -0.08), s_dry, ((1.0, 540, 960), (1.0, 540, 960)), "zoom"),
    Shot(("wet", -0.08), s_wet, ((1.0, 540, 1000), (1.08, 540, 1040)), "up"),
    Shot(("eat", -0.05), s_eat, ((1.08, 540, 1040), (1.0, 540, 1000))),
    Shot(("less", -0.08), s_less, ((1.0, 540, 960), (1.0, 540, 960)), "iris"),
    Shot(("walk", -0.08), s_walk, ((1.0, 540, 1070), (1.06, 560, 1090)), "right"),
    Shot(("sand", -0.08), s_sand, ((1.0, 540, 1050), (1.06, 560, 1080)), "left"),
    Shot(("loop", -0.06), s_loop, ((1.1, 540, 1140), (1.0, 540, 1090))),
], cap_y=1600, shakes=[], beats=[("ask", "clear"), ("ask", "dark"), ("dry", "dry"), ("dry", "hits"), ("dry", "bounces"), ("wet", "add"), ("wet", "some"), ("wet", "light"), ("wet", "can't"), ("wet", "bounces"), ("wet", "right"), ("eat", "every"), ("eat", "again"), ("eat", "cloth"), ("less", "out"), ("walk", "sidewalk"), ("sand", "dry")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
