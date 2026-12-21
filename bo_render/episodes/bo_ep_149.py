"""BO-149 (Thu Apr 22 2027): old books smell a little like vanilla because the paper is slowly falling apart.

Claim: paper is made from wood; wood is stiffened by lignin, a close relative of vanillin. As paper ages it breaks down and gives off
hundreds of volatile compounds; experts describe "a hint of vanilla". Scientists can read those gases to judge a book's condition
without touching it.
Sources: M. Strlic et al., "Material degradomics: on the smell of old books", Analytical Chemistry 81, 8617 (2009); Smithsonian
Magazine, "That 'old book smell' is a mix of grass and vanilla" (read).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-149", hook="WHY DOES THIS BOOK\nSMELL LIKE *DESSERT?*", hook_out=2.3, hook_y=250, bpm=90, peak="dying", clean_audio=True,
            next_tease="Count the F's. You'll miss some.")
SCRIPT = [
    ("noodle", "Mmm. Who put vanilla in the library?", {"id": "claim"}),
    ("pip", "Nobody. That's the smell of a book slowly falling apart.", {"id": "dying"}),
    ("noodle", "It smells delicious!", {"id": "yum"}),
    ("pip", "Paper is made from trees. And trees are held stiff by something called lignin.", {"id": "tree"}),
    ("pip", "Lignin is a close cousin of vanillin. That's the vanilla smell.", {"id": "cousin"}),
    ("pip", "So as the paper ages, it breaks down, and lets out hundreds of tiny smells.", {"id": "age"}),
    ("pip", "Grass. Something sour. And a hint of vanilla.", {"id": "notes"}),
    ("pip", "Scientists can sniff that air, and tell how sick a book is. Without touching it.", {"id": "sniff"}),
    ("noodle", "Like a doctor! For books!", {"id": "doc"}),
    ("noodle", "Mmm. This one's very sick.", {"id": "loop", "gap": 0.3}),
]
SFX = [("claim", "pop"), ("dying", "ding_hi", 0.1), ("yum", "pop"), ("tree", "whoosh", -0.1), ("cousin", "whoosh", -0.1), ("age", "whoosh", -0.1), ("notes", "ding", 0.1), ("sniff", "whoosh", -0.1), ("doc", "pop"), ("loop", "pop")]
BR, CREAM = (0.44, 0.24, 0.14), (0.98, 0.92, 0.76)


def library(c, blur=8, floor=1480):
    def far(ctx):
        ctx.rectangle(0, 0, 1700, 2300); ctx.set_source(lin(0, 0, 0, 1700, (0, (0.26, 0.15, 0.10)), (1, (0.40, 0.23, 0.13)))); ctx.fill(); r = S.rng(19)
        for j in range(8):
            y = 180 + j * 230; x = 20
            while x < 1680:
                w, h = r.uniform(30, 66), r.uniform(130, 196); col = r.choice(((0.62, 0.18, 0.16), (0.16, 0.36, 0.34), (0.75, 0.52, 0.20), (0.22, 0.24, 0.44), (0.45, 0.28, 0.40), (0.80, 0.70, 0.50))); ctx.rectangle(x, y + 200 - h, w, h); ctx.set_source(lin(x, 0, x + w, 0, (0, tuple(k * 0.7 for k in col)), (0.4, col), (1, tuple(k * 0.6 for k in col)))); ctx.fill(); ctx.rectangle(x, y + 200 - h * 0.8, w, 9); ctx.set_source_rgba(1, 0.85, 0.5, 0.7); ctx.fill(); x += w + r.uniform(0, 5)
            ctx.rectangle(0, y + 200, 1700, 26); ctx.set_source_rgb(0.55, 0.34, 0.18); ctx.fill()
        S.glow(ctx, 1150, 700, 900, (1, 0.76, 0.40), 0.55)
    with c.plane(0.45) as ctx:
        S.layer(ctx, f"lib{blur}", far, -310, -190, 1700, 2300, blur=blur)
    with c.plane() as ctx:
        S.layer(ctx, "libtop", lambda q: Z._wood(q, 1900, 1100, (0.62, 0.36, 0.20), (0.28, 0.14, 0.08), (0.14, 0.06, 0.03)), -410, floor, 1900, 1100); S.glow(ctx, 760, 1400, 560, (1, 0.80, 0.45), 0.4)

def book(ctx, x, y, s, face=None, t=0.0, mouth=0.0, age=0.6):
    """Open old book standing up towards us, optionally with a face."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.shadow(ctx, 0, 10, 330, 34, 0.45); P.path(ctx, "M -310 -330 L 0 -290 L 310 -330 L 310 0 L 0 34 L -310 0 Z"); P.ink(ctx, (0.55, 0.16, 0.14), 12); pg = tuple(lerp(a, b, age) for a, b in zip((1, 0.99, 0.94), (0.93, 0.80, 0.55)))
    for sd in (-1, 1):
        P.path(ctx, f"M 0 -270 C {sd * 80} -330 {sd * 200} -340 {sd * 286} -314 L {sd * 286} -14 C {sd * 200} -40 {sd * 80} -30 0 16 Z"); P.ink(ctx, lin(0, 0, sd * 286, 0, (0, tuple(k * 0.78 for k in pg)), (0.25, pg), (1, tuple(k * 0.92 for k in pg))), 9)
        for i in range(8):
            y0 = -270 + i * 31
            if face is None or not 1 < i < 7:
                P.line(ctx, [(sd * 50, y0 + 4), (sd * (250 - (i % 3) * 34), y0 - 16)], 6, (0.40, 0.28, 0.20, 0.7))
    r = S.rng(5)
    for i in range(int(16 * age)):
        P.oval(ctx, r.uniform(-260, 260), r.uniform(-280, -30), r.uniform(8, 24), r.uniform(7, 18), (0.62, 0.42, 0.18, 0.35), 0)
    if face:
        for sd in (-1, 1):
            P.oval(ctx, sd * 92, -180, 34, 42, WHITE, 8); P.oval(ctx, sd * 92 + 6 * math.sin(t * 1.4), -176, 15, 18, INK, 0)
            if face == "sick":
                P.line(ctx, [(sd * 134, -236), (sd * 62, -254)], 9)
        ctx.new_path()
        if face == "sick":
            ctx.arc(0, -74, 34, math.pi * 1.15, math.pi * 1.85)
        else:
            ctx.arc(0, -120, 40, 0.2, math.pi - 0.2)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
def scent(ctx, x0, y0, x1, y1, t, col=(1, 0.93, 0.66), n=3, a=0.8):
    for i in range(n):
        pts = []
        for j in range(26):
            u = j / 25; pts.append((lerp(x0, x1, u) + 34 * math.sin(u * 9 - t * 4 + i * 2.1) * u, lerp(y0, y1, u) + (i - (n - 1) / 2) * 44 + 24 * math.cos(u * 7 - t * 3 + i)))
        for j in range(25):
            P.line(ctx, pts[j:j + 2], 20 * (1 - 0.5 * j / 25), (*col, a * math.sin(math.pi * (j + 1) / 27)))
def flower(ctx, x, y, s, t=0):
    """Vanilla orchid with two pods."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.08 * math.sin(t * 2)); ctx.scale(s, s)
    for a in (0.5, 0.85):
        P.path(ctx, f"M 0 30 C {120 * a} 120 {170 * a} 260 {120 * a} 380 C {80 * a} 260 {40 * a} 140 -14 40 Z"); P.ink(ctx, (0.30, 0.18, 0.10), 8)
    for i in range(5):
        ctx.save(); ctx.rotate(i * TAU / 5 - math.pi / 2); P.oval(ctx, 105, 0, 105, 46, lin(0, 0, 210, 0, (0, (1, 0.92, 0.50)), (1, (1, 0.99, 0.88))), 9); ctx.restore()
    P.oval(ctx, 0, 0, 46, 46, (1.0, 0.78, 0.22), 9); ctx.restore()

N1 = Actor("noodle", [(None, dict(x=270, y=1530, s=1.35, mood="happy", pose="present", look=(0.7, 0.1)))])
def s_claim(c, t):
    library(c)
    with c.plane() as ctx:
        book(ctx, 740, 1520, 1.0); scent(ctx, 720, 1190, 330, 1230, t, n=3); flower(ctx, 800, 830, 0.62, t); N1.draw(c, t)
P2 = Actor("pip", [(None, dict(x=250, y=1530, s=1.35, mood="deadpan", pose="point_r", look=(0.7, -0.1)))])
def s_dying(c, t):
    library(c); k = c.on("dying", "falling")
    with c.plane() as ctx:
        book(ctx, 720, 1520, 1.08, "sick", t); P2.draw(c, t)
        for i in range(14):
            q = (t * 0.5 + i * 0.37) % 1; a = min(1, k) * (1 - q); x = 460 + (i * 137) % 540; ctx.save(); ctx.translate(x + 40 * math.sin(t * 2 + i), 1180 + 330 * q); ctx.rotate(t * 2 + i); D.rrect(ctx, -17, -12, 34, 24, 4); ctx.set_source_rgba(0.93, 0.80, 0.55, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
N3 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.95, mood="happy", pose="up", look=(0, 0)))])
def s_yum(c, t):
    library(c, 14)
    with c.plane():
        N3.draw(c, t)
def s_tree(c, t):
    """Tree, then its wood close up: pale fibres glued by amber lignin."""
    a = c.w("tree", "held"); k = ease(prog(t, a - 0.3, a + 0.25)); ctx = c.ctx
    Z.field(c, blur=7, floor=1500, sky=((0.62, 0.82, 0.66), (0.96, 0.94, 0.72)), hills=((0.34, 0.60, 0.40), (0.24, 0.50, 0.32)), ground=((0.40, 0.62, 0.28), (0.18, 0.34, 0.16)), sun=(1200, 380), tag="wood")
    with c.plane() as ctx:
        P.path(ctx, "M 400 1540 C 450 1300 440 1000 450 700 L 630 700 C 640 1000 630 1300 680 1540 Z"); P.ink(ctx, lin(420, 0, 660, 0, (0, (0.40, 0.24, 0.14)), (0.4, (0.66, 0.44, 0.27)), (1, (0.34, 0.19, 0.11))), 13); r = S.rng(3)
        for i in range(12):
            P.oval(ctx, 540 + r.uniform(-280, 280), 560 + r.uniform(-190, 170), 160, 150, r.choice(((0.30, 0.62, 0.30), (0.40, 0.72, 0.34), (0.24, 0.54, 0.28))), 0)
        P.say(ctx, "tree", 860, 1200, c.on("tree", "trees") * (1 - k), 80, YELLOW)
        if k > 0.01:
            ctx.save(); P.oval(ctx, 540, 900, 470 * k, 470 * k); ctx.clip(); ctx.rectangle(0, 300, 1080, 1200); ctx.set_source_rgb(0.86, 0.54, 0.16); ctx.fill()
            for i in range(9):
                x = 120 + i * 108; w = 32; P.line(ctx, [(x + 10 * math.sin(j * 0.5 + i), 380 + j * 60) for j in range(19)], w * 2, (0.98, 0.93, 0.80), 6); P.line(ctx, [(x - 10 + 10 * math.sin(j * 0.5 + i), 380 + j * 60) for j in range(19)], 10, (1, 1, 1, 0.8))
            ctx.restore(); P.oval(ctx, 540, 900, 470 * k, 470 * k); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.set_source_rgb(1, 0.95, 0.80); ctx.set_line_width(8); ctx.stroke()
            S.tag(ctx, "lignin: the glue", 560, 1330, 606, 1080, c.on("tree", "lignin"), size=78, bg=YELLOW); S.tag(ctx, "wood fiber", 330, 560, 444, 760, c.on("tree", "stiff"), size=60)
def mol(ctx, x, y, s, name, col, t, extra=True):
    """The shared building block, drawn properly: a benzene ring with OH, OCH3 and a side group."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); V = [(110 * math.cos(math.pi / 6 + i * TAU / 6), 110 * math.sin(math.pi / 6 + i * TAU / 6)) for i in range(6)]
    ends = {4: "side", 1: "OH", 0: "OCH3"}
    for i, nm in ends.items():
        a = (V[i][0] * 1.75, V[i][1] * 1.75); P.line(ctx, [V[i], a], 12, INK)
    P.path(ctx, "M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in V) + " Z"); P.ink(ctx, col, 13); P.oval(ctx, 0, 0, 58, 58); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for i, nm in ends.items():
        a = (V[i][0] * 2.0, V[i][1] * 2.0); lab = {"side": name, "OH": "OH", "OCH3": r"$\mathrm{OCH_3}$"}[nm]; D.label(ctx, lab, a[0], a[1], size=46, bg=(1, 1, 1) if nm != "side" else YELLOW)
    ctx.restore()
def s_cousin(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (1.0, 0.95, 0.80)), (1, (0.96, 0.78, 0.50)))); ctx.fill(); k = c.on("cousin", "cousin"); v = c.on("cousin", "vanilla")
    with c.plane() as ctx:
        P.say(ctx, "lignin piece", 290, 330, 1, 60, (0.92, 0.66, 0.36)); mol(ctx, 290, 800, 1.0, "rest of the wood", (0.92, 0.66, 0.36), t)
        if k > 0.05:
            ctx.save(); ctx.translate(790, 800); ctx.scale(k, k); mol(ctx, 0, 0, 1.0, "CHO", (1.0, 0.88, 0.45), t); ctx.restore(); P.say(ctx, "vanillin", 790, 330, k, 66, YELLOW)
        if v > 0.05:
            flower(ctx, 790, 1240, 0.62 * v, t)
        P.say(ctx, "same ring", 290, 1290, c.on("cousin", "close"), 76)
def s_age(c, t):
    library(c, 14); k = prog(t, c.t0, c.w("age", "breaks") + 0.3)
    with c.plane() as ctx:
        book(ctx, 540, 1510, 1.45, None, t, 0, k); yr = int(lerp(0, 150, k)); P.shout(ctx, f"{yr} years", 540, 460, 1, 130, YELLOW); r = S.rng(9); q0 = c.w("age", "lets")
        if t > q0:
            for i in range(46):
                q = ((t - q0) * (0.35 + 0.2 * r.random()) + r.random()) % 1; col = r.choice(((1, 0.90, 0.45), (0.62, 0.90, 0.50), (1, 0.62, 0.50), (0.75, 0.80, 1.0), (0.92, 0.72, 0.98))); a = prog(t, q0, q0 + 0.4) * (1 - q); x = r.uniform(180, 900) + 50 * math.sin(t * 2 + i); y = 1080 - 640 * q; P.oval(ctx, x, y, 17, 17, (*col, a), 0); P.oval(ctx, x, y, 17, 17); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
def s_notes(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.30, 0.18, 0.12)), (1, (0.14, 0.07, 0.05)))); ctx.fill()
    with c.plane() as ctx:
        for y, w, nm, col in ((430, "grass", "grass", (0.45, 0.78, 0.36)), (850, "sour", "something sour", (0.95, 0.90, 0.35)), (1270, "hint", "a hint of vanilla", (1.0, 0.90, 0.62))):
            k = c.on("notes", w)
            if k > 0.05:
                ctx.save(); ctx.translate(540, y); ctx.scale(k, k); D.rrect(ctx, -430, -175, 860, 350, 60); D.fill_stroke(ctx, col, lw=12); D.text(ctx, nm, -110, 0, 72, INK, align="left") if len(nm) > 6 else D.text(ctx, nm, -60, 0, 110, INK, align="left"); ctx.translate(-270, 0)
                if w == "grass":
                    for i in range(9):
                        P.path(ctx, f"M {-90 + i * 21} 120 C {-86 + i * 21 + 16 * math.sin(t * 3 + i)} 20 {-80 + i * 23} -40 {-100 + i * 26 + 18 * math.sin(t * 3 + i)} {-110 + (i % 3) * 26} C {-60 + i * 22} -30 {-66 + i * 21} 30 {-68 + i * 21} 120 Z"); P.ink(ctx, ((0.20, 0.55, 0.22), (0.30, 0.68, 0.26))[i % 2], 6)
                elif w == "sour":
                    P.oval(ctx, 0, 0, 110, 110, (1, 0.98, 0.80), 12); P.oval(ctx, 0, 0, 90, 90, (1, 0.86, 0.15), 0)
                    for i in range(8):
                        a = i * TAU / 8; P.line(ctx, [(0, 0), (90 * math.cos(a), 90 * math.sin(a))], 8, (1, 0.98, 0.80))
                else:
                    flower(ctx, 0, -30, 0.55, t)
                ctx.restore()
P8 = Actor("pip", [(None, dict(x=250, y=1530, s=1.3, mood="smug", pose="present", look=(0.7, -0.2)))])
def s_sniff(c, t):
    library(c); k = c.on("sniff", "how"); u = prog(t, c.w("sniff", "sniff"), c.w("sniff", "how"))
    with c.plane() as ctx:
        book(ctx, 700, 1520, 0.95, "sick", t); P.line(ctx, [(700, 1160 + 10 * math.sin(t * 2)), (700, 1000), (860, 860), (860, 800)], 26, (0.80, 0.84, 0.92), 8); P.path(ctx, f"M 640 {1180 + 10 * math.sin(t * 2)} L 760 {1180 + 10 * math.sin(t * 2)} L 716 1096 L 684 1096 Z"); P.ink(ctx, (0.80, 0.84, 0.92), 9)
        D.rrect(ctx, 480, 430, 500, 380, 34); D.fill_stroke(ctx, (0.88, 0.90, 0.95), lw=12); D.rrect(ctx, 520, 470, 420, 240, 18); D.fill_stroke(ctx, (0.06, 0.20, 0.18), lw=8); n = int(100 * u) + 2; P.line(ctx, [(535 + i * 3.9, 690 - 190 * sum(h * math.exp(-((i / 100 - p) / 0.022) ** 2) for p, h in ((0.2, 0.5), (0.42, 0.95), (0.6, 0.35), (0.8, 0.7)))) for i in range(n)], 8, (0.35, 0.98, 0.62)); P.say(ctx, "very old, fragile", 730, 340, k, 60, YELLOW)
        for i in range(5):
            q = (t * 0.9 + i / 5) % 1; P.oval(ctx, 640 + i * 30, 1240 - 70 * q, 9, 9, (1, 0.9, 0.5, 1 - q), 0)
        P8.draw(c, t)
N9 = Actor("noodle", [(None, dict(x=300, y=1530, s=1.4, mood="happy", pose=((-40, 60), (110, -30)), look=(0.8, 0)))])
def s_doc(c, t):
    library(c)
    with c.plane() as ctx:
        book(ctx, 760, 1520, 0.95, "sick", t); N9.draw(c, t); ctx.save(); ctx.translate(300, 1530); ctx.scale(1.4, 1.4); P.oval(ctx, 0, -300, 34, 34, (0.85, 0.90, 0.96), 7); P.line(ctx, [(-128, -240), (-34, -290)], 9); P.line(ctx, [(34, -290), (128, -240)], 9); ctx.restore(); P.oval(ctx, 625, 1330, 34, 34, (0.85, 0.90, 0.96), 9); P.path(ctx, "M 380 1440 C 440 1480 560 1460 625 1364"); ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke(); P.oval(ctx, 625, 1330, 16, 16, (0.55, 0.62, 0.74), 0)
def s_loop(c, t):
    library(c)
    with c.plane() as ctx:
        book(ctx, 740, 1520, 1.0, "sick", t); scent(ctx, 720, 1190, 330, 1230, t, n=3); N1.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.1, 540, 1120))),
    Shot(("dying", -0.08), s_dying, ((1.0, 540, 1080), (1.08, 580, 1130)), "left"),
    Shot(("yum", -0.06), s_yum, ((1.0, 540, 1080), (1.08, 540, 1110))),
    Shot(("tree", -0.08), s_tree, ((1.0, 540, 960), (1.0, 540, 940)), "up"),
    Shot(("cousin", -0.08), s_cousin, ((1.0, 540, 860), (1.0, 540, 860)), "left"),
    Shot(("age", -0.08), s_age, ((1.0, 540, 980), (1.05, 540, 960)), "iris"),
    Shot(("notes", -0.08), s_notes, ((1.0, 540, 900), (1.0, 540, 900)), "up"),
    Shot(("sniff", -0.08), s_sniff, ((1.0, 540, 1000), (1.04, 560, 990)), "right"),
    Shot(("doc", -0.06), s_doc, ((1.0, 540, 1080), (1.08, 560, 1120))),
    Shot(("loop", -0.08), s_loop, ((1.1, 540, 1120), (1.0, 540, 1080)), "left"),
], cap_y=1690, shakes=[], beats=[("claim", "vanilla"), ("dying", "falling"), ("tree", "trees"), ("tree", "held"), ("tree", "stiff"), ("tree", "lignin"), ("cousin", "close"), ("cousin", "cousin"), ("cousin", "vanilla"), ("age", "breaks"), ("age", "lets"), ("notes", "sour"), ("notes", "hint"), ("sniff", "sniff"), ("sniff", "how"), ("sniff", "without")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
