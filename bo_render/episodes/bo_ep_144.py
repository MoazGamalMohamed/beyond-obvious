"""BO-144 (Sat Apr 17 2027), try it: heels against a wall, pick up the money without bending your knees. You can't.

Why: to stay up, your centre of mass must stay above your feet. When you bend forward your hips normally slide back to balance your
head and arms; the wall will not let them, so the centre of mass passes your toes and you tip.
Everything is computed: the figure is 7 segments with textbook masses; the red dot is its real centre of mass.
Sources: Science Buddies, "Center of gravity: the money pick-up"; D. Winter, Biomechanics and Motor Control of Human Movement
(segment masses). Safety: clear the floor in front of you.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-144", hook="PICK IT UP AND\nIT'S *YOURS*", hook_out=2.2, hook_y=250, bpm=120, peak="tip", clean_audio=True,
            next_tease="Can you hear if water is hot?")
SCRIPT = [
    ("pip", "Pick up this money, and it's yours.", {"id": "claim"}),
    ("noodle", "Easy!", {"id": "easy"}),
    ("pip", "Two rules. Heels on the wall. Knees straight.", {"id": "rules"}),
    ("noodle", "Almost! Almost! Whoa!", {"id": "tip", "gap": 0.2}),
    ("pip", "Your balance point has to stay over your feet.", {"id": "why"}),
    ("pip", "Bend normally, and your hips slide back. The wall says no.", {"id": "hips"}),
    ("noodle", "One more try!", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("easy", "pop"), ("rules", "whoosh", -0.1), ("tip", "whoosh", 0.2), ("why", "ding", 0.1), ("hips", "whoosh", -0.1), ("loop", "pop")]
FY, WX = 1450, 150                                            # floor line, wall face


def gym(c, blur=9, wall=True):
    Z.room(c, blur=blur, floor=FY, wall=((0.98, 0.70, 0.45), (0.95, 0.52, 0.42)), tag="peach")
    if wall:
        with c.plane() as ctx:
            ctx.rectangle(WX - 700, -300, 700, FY + 300); ctx.set_source(lin(WX - 300, 0, WX, 0, (0, (0.30, 0.40, 0.55)), (1, (0.52, 0.64, 0.78)))); ctx.fill()
            for j in range(16):
                y = -260 + j * 108
                for i in range(4):
                    D.rrect(ctx, WX - 170 - i * 200 + (j % 2) * 90, y, 186, 96, 8); ctx.set_source_rgba(1, 1, 1, 0.13); ctx.fill()
            P.line(ctx, [(WX, -300), (WX, FY)], 13)

SHIRT, PANT = (0.18, 0.72, 0.68), (0.24, 0.28, 0.56)
def person(ctx, x, bend, lean=0.0, reach=1.0, s=1.0, com=False, tip=0.0, face="happy", knee=0.0):
    """Side view facing right, heel at x. bend = hip angle (0 = upright), lean = leg tilt back (hips move left), tip = whole body turning
    about the toes. Returns (com_x, toe_x) in world units, computed from the segments."""
    foot, leg, tor, arm = 150 * s, 440 * s, 330 * s, 300 * s; ank = (x + 62 * s, FY - 40 * s); hip = (ank[0] - leg * math.sin(lean), ank[1] - leg * math.cos(lean)); sh = (hip[0] + tor * math.sin(bend), hip[1] - tor * math.cos(bend)); hb = bend * 0.92; hd = (sh[0] + 112 * s * math.sin(hb), sh[1] - 112 * s * math.cos(hb)); aa = lerp(0.12, 0.05, reach); hand = (sh[0] + arm * math.sin(aa), sh[1] + arm * math.cos(aa))
    toe = x + foot
    mid = lambda a, b, k=0.5: (lerp(a[0], b[0], k), lerp(a[1], b[1], k))
    parts = [(0.03, (x + foot / 2, FY - 16 * s)), (0.29, mid(hip, ank, 0.44)), (0.50, mid(hip, sh, 0.5)), (0.08, hd), (0.10, mid(sh, hand, 0.47))]; M = sum(m for m, _ in parts); cx = sum(m * p[0] for m, p in parts) / M; cy = sum(m * p[1] for m, p in parts) / M
    ctx.save(); ctx.translate(toe, FY); ctx.rotate(tip); ctx.translate(-toe, -FY)
    P.line(ctx, [ank, hip], 82 * s, tuple(k * 0.8 for k in PANT), 9); P.line(ctx, [ank, hip], 76 * s, PANT)
    P.path(ctx, f"M {x} {FY} L {x} {FY - 50 * s} L {x + 100 * s} {FY - 54 * s} C {x + 112 * s} {FY - 34 * s} {toe} {FY - 34 * s} {toe} {FY} Z"); P.ink(ctx, (0.95, 0.30, 0.28), 9)
    P.line(ctx, [hip, mid(hip, sh, 0.3)], 108 * s, PANT, 9); P.line(ctx, [mid(hip, sh, 0.24), sh], 112 * s, SHIRT, 9)
    P.oval(ctx, *hd, 74 * s, 80 * s, P.SKIN, 9, bend); ctx.save(); ctx.translate(*hd); ctx.rotate(hb); ctx.scale(s, s); P.path(ctx, "M -76 10 C -96 -70 -30 -104 30 -84 C 60 -74 70 -50 64 -40 C 20 -50 -20 -40 -34 4 C -44 30 -70 30 -76 10 Z"); P.ink(ctx, (0.32, 0.18, 0.12), 7); P.oval(ctx, 38, -10, 13, 17, WHITE, 5); P.oval(ctx, 42, -7, 6, 9, INK, 0)
    ctx.new_path()
    if face == "happy":
        ctx.arc(38, 24, 17, 0.1, 2.2)
    else:
        ctx.arc(42, 38, 11, 0, TAU)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    P.line(ctx, [sh, hand], 46 * s, tuple(k * 0.86 for k in SHIRT), 8); P.oval(ctx, *hand, 32 * s, 32 * s, P.SKIN, 8)
    if com:
        P.oval(ctx, cx, cy, 34, 34, (0.95, 0.15, 0.20), 9); P.oval(ctx, cx - 9, cy - 9, 9, 9, WHITE, 0)
    ctx.restore(); return cx, cy, toe

def cash(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.05); S.shadow(ctx, 0, 34, 170, 18, 0.4); D.rrect(ctx, -150, -52, 300, 84, 12); D.fill_stroke(ctx, (0.55, 0.82, 0.52), lw=9); D.rrect(ctx, -130, -38, 260, 56, 8); ctx.set_source_rgb(0.20, 0.48, 0.26); ctx.set_line_width(5); ctx.stroke(); P.oval(ctx, 0, -10, 30, 24, (0.86, 0.95, 0.80), 5); D.text(ctx, "20", 0, -10, 32, (0.15, 0.42, 0.22)); D.text(ctx, "20", -100, -10, 34, (0.15, 0.42, 0.22)); D.text(ctx, "20", 100, -10, 34, (0.15, 0.42, 0.22)); ctx.restore()

P1 = Actor("pip", [(None, dict(x=270, y=1470, s=1.4, mood="smug", pose="point_r", look=(0.6, 0.3)))])
def s_claim(c, t):
    gym(c, wall=False)
    with c.plane() as ctx:
        S.glow(ctx, 740, 1420, 380, (1, 0.95, 0.6), 0.8); cash(ctx, 740, 1430, 1.45); P1.draw(c, t)
        for i in range(5):
            q = max(0, math.sin(t * 4 + i * 1.9)); P.sparkle(ctx, 560 + i * 92, 1300 + 60 * math.sin(i * 2.1), 40 * q + 1)
N2 = Actor("noodle", [(None, dict(x=540, y=1500, s=1.9, mood="smug", pose="up", look=(0.1, 0)))])
def s_easy(c, t):
    gym(c, 14, False)
    with c.plane():
        N2.draw(c, t)
BX = WX + 8
def s_rules(c, t):
    gym(c)
    with c.plane() as ctx:
        cash(ctx, 800, FY - 14, 1.0); person(ctx, BX, 0.0, 0.0, 0.0, 1.0)
        S.tag(ctx, "1. heels on the wall", 620, 720, BX + 10, FY - 30, c.on("rules", "heels"), size=62, bg=YELLOW); S.tag(ctx, "2. knees straight", 680, 1000, BX + 60, FY - 250, c.on("rules", "knees"), size=62, bg=YELLOW)
def s_tip(c, t):
    """Bends as far as the body can, then passes the balance limit and tips about the toes."""
    gym(c); w = c.w("tip", "whoa"); b = 0.95 * ease(prog(t, c.t0, c.t0 + 0.7)) + 0.35 * ease(prog(t, c.t0 + 0.8, w)) + 0.05 * math.sin(t * 15); tp = 0.62 * ease(prog(t, w, w + 0.45))
    with c.plane() as ctx:
        cash(ctx, 800, FY - 14, 1.0); person(ctx, BX, b, 0, 1.0, 1.0, False, tp, "o" if t > w - 0.3 else "happy")
        P.shout(ctx, "WHOA!", 700, 620, c.on("tip", "whoa"), 170, YELLOW, 0.06)
def zone(ctx, x, toe, k=1.0):
    ctx.rectangle(x, FY - 1050, toe - x, 1050); ctx.set_source_rgba(0.35, 0.95, 0.55, 0.32 * k); ctx.fill(); P.line(ctx, [(x, FY + 26), (toe, FY + 26)], 20, (0.30, 0.90, 0.50), 6)
def s_why(c, t):
    ctx = c.ctx; gym(c); a, b = c.w("why", "stay"), c.w("why", "feet"); q = ease(prog(t, a, b + 0.1))
    with c.plane() as ctx:
        ctx.rectangle(-500, -400, 2200, 2800); ctx.set_source_rgba(0.06, 0.08, 0.24, 0.55); ctx.fill(); zone(ctx, BX, BX + 150, c.on("why", "over") if t > c.w("why", "over") else 0.4); cx, cy, toe = person(ctx, BX, lerp(0.0, 1.3, q), 0, 1.0, 1.0, True); col = (0.40, 0.95, 0.55) if cx <= toe else (1.0, 0.25, 0.25); P.line(ctx, [(cx, cy + 50), (cx, FY + 10)], 11, col, 5, [2, 26])
        S.tag(ctx, "balance point", 760, 1130, cx + 30, cy, c.on("why", "balance"), size=66)
        if cx > toe:
            P.say(ctx, "past the toes: tips over", 620, 1540, 1, 62, (1, 0.70, 0.66))
def s_hips(c, t):
    gym(c, 14, False); q = ease(prog(t, c.w("hips", "bend"), c.w("hips", "slide"))); k = c.on("hips", "wall")
    with c.plane() as ctx:
        ctx.rectangle(-500, -400, 2200, 2800); ctx.set_source_rgba(0.06, 0.08, 0.24, 0.55); ctx.fill()
        for x, ln, nm, bg in ((330, 0.36, "no wall", (0.70, 0.96, 0.75)), (770, 0.0, "wall", (1, 0.72, 0.68))):
            if x == 770:
                if k < 0.05:
                    continue
                ctx.rectangle(x - 74, FY - 1050 * min(1, k), 60, 1050 * min(1, k)); D.fill_stroke(ctx, (0.52, 0.64, 0.78), lw=10)
            s = 0.80; zone(ctx, x, x + 150 * s); bb = 1.45 * q; tp = 0.0 if ln else 0.35 * ease(prog(t, c.w("hips", "no"), c.w("hips", "no") + 0.4)); cx, cy, toe = person(ctx, x, bb, ln * q, 1.0, s, not tp, tp)
            if not tp:
                P.line(ctx, [(cx, cy + 46), (cx, FY + 6)], 10, (0.40, 0.95, 0.55) if cx <= toe else (1, 0.25, 0.25), 5, [2, 24])
            P.say(ctx, nm, x + 60, 560, 1, 66, bg)
        S.arrow(ctx, 300, 900, 130, 900, min(1, c.on("hips", "slide")), 32, YELLOW)
N7 = Actor("noodle", [(None, dict(x=250, y=1480, s=1.35, mood="angry", pose="point_r", look=(0.8, 0.4)))])
def s_loop(c, t):
    gym(c, wall=False)
    with c.plane() as ctx:
        S.glow(ctx, 740, 1420, 380, (1, 0.95, 0.6), 0.8); cash(ctx, 740, 1430, 1.45); N7.draw(c, t)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.12, 580, 1130))),
    Shot(("easy", -0.06), s_easy, ((1.0, 540, 1080), (1.08, 540, 1100))),
    Shot(("rules", -0.08), s_rules, ((1.0, 540, 1010), (1.04, 500, 1030)), "left"),
    Shot(("tip", -0.06), s_tip, ((1.0, 540, 1020), (1.06, 560, 1050))),
    Shot(("why", -0.08), s_why, ((1.0, 540, 1020), (1.0, 540, 1020)), "iris"),
    Shot(("hips", -0.08), s_hips, ((1.0, 540, 980), (1.0, 540, 980)), "left"),
    Shot(("loop", -0.06), s_loop, ((1.12, 580, 1130), (1.0, 540, 1080))),
], cap_y=1650, shakes=[(("tip", "whoa", 0.4), 0.35, 16)], beats=[("claim", "money"), ("rules", "heels"), ("rules", "knees"), ("tip", "whoa"), ("why", "balance"), ("why", "feet"), ("hips", "slide"), ("hips", "wall")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
