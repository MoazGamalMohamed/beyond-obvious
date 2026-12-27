"""BO-156 (Thu Apr 29 2027), try it: see a hole in your own hand.

Roll a sheet of paper into a tube, hold it to the right eye, put the left hand beside it with the palm facing you, keep both eyes open and
look into the distance. One eye sends a bright round view, the other sends a palm, and the brain fuses the two into one picture.
Left hand, palm toward your own face, fingers up: the thumb points LEFT and the little-finger edge touches the tube (checked by hand).
Source: Exploratorium, "Hole in Your Hand" (Science Snack); binocular rivalry and fusion, any vision textbook.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-156", hook="SEE A HOLE IN\nYOUR *HAND*", hook_out=2.6, hook_y=210, bpm=122, peak="hole", clean_audio=True,
            next_tease="Can your feet taste garlic?")
SCRIPT = [
    ("pip", "Grab a sheet of paper. Roll it into a tube.", {"id": "claim"}),
    ("pip", "Tube on your right eye. Left hand right next to it, palm facing you.", {"id": "set"}),
    ("pip", "Both eyes open. Look far away.", {"id": "look"}),
    ("noodle", "There's a hole in my hand!", {"id": "hole", "gap": 0.5}),
    ("pip", "One eye sends the tunnel. One eye sends the hand. Your brain glues them together.", {"id": "why"}),
    ("noodle", "Hello in there!", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("claim", "whoosh", 1.4), ("set", "whoosh", -0.1), ("look", "pop"), ("hole", "ding_hi", -0.3), ("why", "whoosh", -0.1), ("loop", "pop")]
HX, HY, HS = 395, 1080, 0.86                                 # the palm in the first-person view
SK, SKD = (1.0, 0.80, 0.62), (0.93, 0.60, 0.44)


def park(c, blur=10, tag="pk"):
    Z.field(c, blur=blur, floor=1300, sky=((0.36, 0.40, 0.92), (0.98, 0.78, 0.90)), hills=((0.78, 0.62, 0.90), (0.50, 0.52, 0.84)), ground=((0.42, 0.80, 0.62), (0.16, 0.48, 0.46)), sun=(1220, 420), tag=tag)
def hand(ctx, x, y, s, hole=0.0, t=0.0, who=None, c=None):
    """Left hand, palm toward the viewer, fingers up, thumb to the left."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); g = lin(-200, 0, 200, 0, (0, SKD), (0.35, SK), (1, SK))
    D.rrect(ctx, -120, 250, 240, 900, 60); D.fill_stroke(ctx, (0.30, 0.44, 0.86), lw=13); D.rrect(ctx, -150, 270, 300, 90, 30); D.fill_stroke(ctx, (0.98, 0.98, 1.0), lw=13)
    for fx, top, w, rot in ((-128, -420, 92, -0.10), (-32, -480, 96, -0.02), (66, -440, 92, 0.05), (152, -330, 78, 0.14)):
        ctx.save(); ctx.translate(fx, -60); ctx.rotate(rot); D.rrect(ctx, -w / 2, top + 60, w, -top + 40, w / 2); ctx.set_source_rgb(*SK); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke()
        for q in (0.36, 0.66):
            yy = lerp(top + 60, -20, q); P.path(ctx, f"M {-w * .26} {yy} C {-w * .1} {yy + 8} {w * .1} {yy + 8} {w * .26} {yy}"); ctx.set_source_rgb(*SKD); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
    P.path(ctx, "M -170 -120 C -210 -60 -190 0 -205 40 C -250 10 -310 -80 -340 -110 C -380 -140 -430 -90 -400 -40 C -350 60 -270 200 -170 270 L 160 280 C 210 180 210 -20 190 -110 C 120 -150 -90 -160 -170 -120 Z"); P.ink(ctx, g, 13)
    ctx.rectangle(-150, -130, 330, 62); ctx.set_source(g); ctx.fill()
    for d in ("M -150 -30 C -60 -10 60 -50 160 -70", "M -165 20 C -60 40 60 30 150 0", "M -140 -10 C -40 60 -40 180 -70 260"):
        P.path(ctx, d); ctx.set_source_rgb(*SKD); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
def view(ctx, x, y, r, c, t, who=True):
    """What the tube shows: a bright far-away spot, with a visitor."""
    ctx.save(); P.oval(ctx, x, y, r, r); ctx.clip(); ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.set_source(lin(0, y - r, 0, y + r, (0, (0.36, 0.72, 1.0)), (0.72, (0.88, 0.97, 1.0)), (0.73, (0.56, 0.86, 0.42)), (1, (0.30, 0.64, 0.30)))); ctx.fill(); P.oval(ctx, x + r * .5, y - r * .55, r * .22, r * .22, (1, 0.94, 0.5), 0)
    if who:
        D.pip(ctx, x - r * .05, y + r * .78, s=r / 165, t=t, mouth=0, mood="smug", look=(0, 0), pose=((-20, -90), (60 + 30 * math.sin(t * 9), -110)))
    ctx.restore(); P.oval(ctx, x, y, r, r); ctx.set_source_rgb(*INK); ctx.set_line_width(max(8, r * .09)); ctx.stroke()
def tube_end(ctx, x, y, r, c, t):
    """The tube seen from the eye end: paper wall, then the far view."""
    P.oval(ctx, x, y, r * 1.32, r * 1.32, (0.97, 0.96, 0.92), 13)
    for i in range(3):
        P.oval(ctx, x, y, r * (1.26 - i * .10), r * (1.26 - i * .10), (0.86 - i * .16,) * 3, 0)
    view(ctx, x, y, r * .92, c, t)
P1 = Actor("pip", [(None, dict(x=250, y=1580, s=1.25, mood="smug", pose="point_r", look=(0.7, -0.4)))])
def s_claim(c, t):
    park(c); k = ease(prog(t, c.w("claim", "roll") - 0.1, c.w("claim", "tube") + 0.1))
    with c.plane() as ctx:
        x, y, h = 600, 950, 640; w = lerp(560, 190, k); S.shadow(ctx, x, 1300, w * .6, 24, 0.25)
        D.rrect(ctx, x - w / 2, y - h / 2, w, h, lerp(6, 24, k)); ctx.set_source(lin(x - w / 2, 0, x + w / 2, 0, (0, WHITE if k < .1 else (0.80, 0.80, 0.86)), (0.4, WHITE), (1, (0.96, 0.96, 0.98) if k < .1 else (0.70, 0.70, 0.78)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke()
        if k < 0.95:
            for i in range(7):
                yy = y - 230 + i * 74; P.line(ctx, [(x - w * .36, yy), (x + w * .36 * (1 if i < 6 else .3), yy)], 8, (0.62, 0.74, 0.92))
        if k > 0.02:
            P.oval(ctx, x, y - h / 2, w / 2, 46 * k, (0.90, 0.90, 0.94), 13); P.oval(ctx, x, y - h / 2, w * .34, 28 * k, (0.28, 0.28, 0.40), 7); P.line(ctx, [(x + w * .22, y - h / 2 + 40), (x + w * .22, y + h / 2 - 8)], 7, (0.55, 0.55, 0.65))
        P1.draw(c, t)
def pov(c, t, hx=HX, tx=800, tube=1.0):
    park(c, 14, "pkb")
    with c.plane() as ctx:
        if tube > 0.02:
            tube_end(ctx, tx, 1010, 170 * tube, c, t)
        hand(ctx, hx, HY, HS)
def s_set(c, t):
    k = ease_out(prog(t, c.w("set", "left") - 0.15, c.w("set", "left") + 0.3)); pov(c, t, lerp(-500, HX, k), 800, max(0.03, ease_out_back(prog(t, c.t0, c.t0 + 0.35))))
    with c.plane() as ctx:
        P.say(ctx, "right eye", 800, 640, c.on("set", "right"), 78, YELLOW); P.say(ctx, "left hand", 330, 470, c.on("set", "left"), 78, WHITE); P.say(ctx, "palm to you", 330, 1490, c.on("set", "palm"), 74, WHITE)
def s_look(c, t):
    pov(c, t); f = c.w("look", "far")
    with c.plane() as ctx:
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 130, 330, 96, (0, -0.1), (0.25, 0.55, 0.85), lerp(0.42, 0.58, prog(t, f, f + 0.3)), 1 - ease(prog(t, c.t0, c.w("look", "open"))))
        P.say(ctx, "look past it, far away", 540, 520, c.on("look", "far"), 70, YELLOW)
def fused(c, t, k, r=150):
    """Both pictures on top of each other: the palm with a round window in it."""
    park(c, 14, "pkb")
    with c.plane() as ctx:
        hand(ctx, 540, HY, 1.12); view(ctx, 548, HY + 60, max(2, r * k), c, t)
def s_hole(c, t):
    a = c.tl.s("hole") - 0.3; k = ease_out_back(prog(t, a, a + 0.4)); fused(c, t, k, 170)
    with c.plane() as ctx:
        P.shout(ctx, "WHAT?!", 540, 330, c.on("hole", "hole"), 190, YELLOW, -0.05)
def s_why(c, t):
    g = ease(prog(t, c.w("why", "glues") - 0.15, c.w("why", "glues") + 0.45)); ctx = c.ctx; dx = 270 * (1 - g)
    if g < 1:
        with c.plane() as ctx:
            for i, col in enumerate((((0.30, 0.34, 0.72), (0.12, 0.12, 0.36)), ((0.62, 0.30, 0.52), (0.28, 0.08, 0.28)))):
                ctx.rectangle(540 * i, -200, 540, H + 400); ctx.set_source(lin(0, 0, 0, H, (0, col[0]), (1, col[1]))); ctx.fill()
            ctx.rectangle(534, -200, 12, H + 400); ctx.set_source_rgb(*INK); ctx.fill(); ctx.save(); ctx.rectangle(0, -200, 540 + 540 * g, H + 400); ctx.clip(); hand(ctx, 540 - dx, HY, 0.80); ctx.restore(); s = c.on("why", "tunnel"); view(ctx, 540 + dx, HY + 50, 150 * max(.05, min(1, s)), c, t)
            P.say(ctx, "right eye", 810, 420, c.on("why", "tunnel"), 74, YELLOW); P.say(ctx, "left eye", 270, 420, c.on("why", "hand"), 74, WHITE)
    else:
        ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.30, 0.10, 0.36)), (1, (0.12, 0.03, 0.18)))); ctx.fill()
        with c.plane() as ctx:
            P.brain(ctx, 540, 780, t, 0.5, 1.45); hand(ctx, 540, 860, 0.50); view(ctx, 544, 890, 92, c, t)
        with c.plane() as ctx:
            P.say(ctx, "one picture", 540, 1420, c.on("why", "together"), 90, YELLOW)
def s_loop(c, t):
    fused(c, t, 1 + 0.10 * ease(prog(t, c.w("loop", "hello"), c.tl.duration)), 170)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 960), (1.05, 560, 980))),
    Shot(("set", -0.08), s_set, ((1.0, 540, 960), (1.0, 540, 960)), "zoom"),
    Shot(("look", -0.08), s_look, ((1.0, 540, 960), (1.05, 540, 960))),
    Shot(("hole", -0.38), s_hole, ((1.0, 540, 960), (1.10, 540, 1040)), "iris"),
    Shot(("why", -0.08), s_why, ((1.0, 540, 940), (1.0, 540, 940)), "up"),
    Shot(("loop", -0.08), s_loop, ((1.10, 540, 1040), (1.2, 540, 1080)), "zoom"),
], cap_y=1690, shakes=[(("hole", -0.3), 0.35, 14)], beats=[("claim", "roll"), ("set", "right"), ("set", "left"), ("set", "palm"), ("look", "open"), ("look", "far"), ("hole", -0.3), ("why", "tunnel"), ("why", "hand"), ("why", "glues"), ("why", "together"), ("loop", "hello")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
