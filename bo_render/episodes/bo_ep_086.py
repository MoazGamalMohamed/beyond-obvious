"""BO-086 (Thu Feb 18 2027): why a spinning ball curves in mid-air (Magnus effect).

A spinning ball drags a thin boundary layer of air with it. On the side where the surface moves with the
oncoming air, the flow stays attached longer; on the other side it separates early. The wake is thrown to
one side, and by Newton's third law the ball is pushed the opposite way: the Magnus force, perpendicular to
both the spin axis and the velocity, F ∝ ω × v. More spin or speed -> bigger sideways force.
Sources: G. Magnus (1852); Bush, "The aerodynamics of the beautiful game" (2013); NASA Glenn, Lift of a ball.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-086", hook="NOTHING TOUCHED IT.\nSO WHY DID IT *CURVE*?", hook_out=2.0, hook_y=250, bpm=118,
            peak="slam", cta_mark="why", comment="Ever bent a free kick or a curveball? 👇", cap_y=1330, cta_y=1200,
            next_tease="Glance at a ticking clock and the first second seems to freeze. Why?")

SCRIPT = [
    ("noodle", "Kick a ball with spin and it curves sideways in mid-air. Nothing touched it!", {"id": "claim"}),
    ("pip", "The air touched it. A spinning ball drags a thin layer of air around with it.", {"id": "fact"}),
    ("noodle", "Air can push a whole ball sideways?", {"id": "shock"}),
    ("pip", "On one side the spin moves with the passing air. On the other, against it.", {"id": "test", "caption": "With the air on one side, against it on the other."}),
    ("pip", "So the air leaves the ball bent to one side, and the ball gets shoved the other way.", {"id": "build"}),
    ("noodle", "The ball throws air one way, and the air pushes back?", {"id": "ask"}),
    ("pip", "Exactly. That's the Magnus force, sideways to both the spin and the flight.", {"id": "slam", "caption": "The Magnus force."}),
    ("noodle", "So every curveball and banana kick is just pushing air?", {"id": "wow"}),
    ("pip", "Yes. More spin and more speed mean a bigger push, so the ball bends harder.", {"id": "why", "caption": "More spin, more bend."}),
    ("noodle", "So what really bends a spinning ball in mid-air?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"F": r"$\vec{F}\propto\vec{\omega}\times\vec{v}$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
AIR = (0.55, 0.80, 1.0)
GRASS = (0.20, 0.55, 0.30)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "mouse"), s("test") + 1.2), _wt(("test", "bear"), s("test") + 3.0), _wt(("build", "flies"), s("build") + 1.0),
            _wt(("slam", "squared"), s("slam") + 1.4), _wt(("why", "skin"), s("why") + 0.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _arrow(ctx, x0, y0, x1, y1, col, w=10, a=1.0, head=26):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1 + math.cos(ang) * 6, y1 + math.sin(ang) * 6)
    ctx.line_to(x1 - head * math.cos(ang - 0.5), y1 - head * math.sin(ang - 0.5))
    ctx.line_to(x1 - head * math.cos(ang + 0.5), y1 - head * math.sin(ang + 0.5))
    ctx.close_path(); ctx.fill()


def pitch_card(ctx, t, a):
    """Top view of a free kick: the ball bends round a wall into the goal."""
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgba(*GRASS, a); ctx.fill()
    for i in range(-4, 5):
        ctx.rectangle(-470, i * 90 - 22, 940, 45); ctx.set_source_rgba(0.24, 0.62, 0.34, 0.6 * a); ctx.fill()
    ctx.rectangle(-140, -330, 280, 40); ctx.set_source_rgba(*WHITE, a); ctx.set_line_width(7); ctx.stroke()
    for i in range(4):
        ctx.arc(-150 + i * 38, -90, 17, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.25, 0.25, a); ctx.fill()
    ctx.restore()
    pts = []
    for i in range(41):
        u = i / 40
        x = lerp(-300, 60, u) + 380 * u * (1 - u) * -1.0 + 200 * u * u * 0
        y = lerp(300, -310, u)
        pts.append((x - 260 * u * (1 - u) * 0 + 0, y))
    # bent path: starts heading right of the wall, curves left into the goal
    pts = [(lerp(-300, 40, u) + 520 * u * (1 - u), lerp(300, -310, u)) for u in [i / 40 for i in range(41)]]
    k = (t * 0.45) % 1.3
    k = min(1, k)
    n = int(k * 40)
    ctx.move_to(*pts[0])
    for p in pts[1:n + 1]:
        ctx.line_to(*p)
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(6); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
    bx, by = pts[n]
    B.emoji(ctx, "⚽", bx, by, 70, rot=-t * 9, alpha=a)


def flow_card(ctx, t, tl, a, spin, bend, push):
    """Side view in the ball's frame: air streams leftward past a ball spinning counter-clockwise.
    Top: surface moves with the air (flow hugs the ball); wake thrown down; ball pushed up."""
    R = 105
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgba(0.08, 0.14, 0.22, a); ctx.fill()
    for j in range(-4, 5):
        y0 = j * 58.0
        if abs(y0) < 1:
            y0 = 4.0
        pts = []
        for i in range(0, 121):
            x = 430 - i * 7.2
            r2 = x * x + y0 * y0
            dy = (R * R) * y0 / max(r2, R * R) * 0.9                              # flow around the ball
            if x < 0:
                dy += bend * 95 * min(1, -x / 260) * math.exp(-abs(y0) / 260)     # wake thrown downward
            pts.append((x, y0 + dy))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        fast = 1.0 + spin * (0.8 if y0 < 0 else -0.45)
        ctx.set_source_rgba(*AIR, 0.75 * a); ctx.set_line_width(5 if y0 < 0 else 4)
        ctx.set_dash([26, 22], (t * 260 * fast) % 48); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    ctx.save(); ctx.translate(0, -push * 60)
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgba(*WHITE, a); ctx.fill()
    B.emoji(ctx, "⚽", 0, 0, 2 * R, rot=-t * 5.0 * spin, alpha=a)
    if spin > 0.03:
        ctx.arc_negative(0, 0, R + 30, -0.3, -2.6)
        ctx.set_source_rgba(*YELLOW, spin * a); ctx.set_line_width(9); ctx.stroke()
        ang = -2.6
        hx, hy = (R + 30) * math.cos(ang), (R + 30) * math.sin(ang)
        ctx.move_to(hx - 6, hy - 18); ctx.line_to(hx - 22, hy + 12); ctx.line_to(hx + 14, hy + 10); ctx.close_path(); ctx.fill()
    if push > 0.03:
        _arrow(ctx, 0, -R - 50, 0, -R - 50 - 150 * push, RED, w=14, a=a, head=34)
    ctx.restore()
    if bend > 0.03:
        _arrow(ctx, -230, 200, -380, 290, AIR, w=10, a=bend * a)


def card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    p1 = 1 - ease(clamp(prog(t, s("test") - 0.2, s("test") + 0.2), 0, 1))
    if p1 > 0.03:
        pitch_card(ctx, t - s("fact"), p1)
        kl = min(1, prog(t, s("fact") + 0.5, s("fact") + 0.9)) * p1
        D.label(ctx, "free kick, seen from above", 0, 300, size=32, fg=INK, bg=WHITE, alpha=kl)
    p2 = ease(clamp(prog(t, s("test") - 0.2, s("test") + 0.2), 0, 1))
    if p2 > 0.03:
        spin = ease(clamp(prog(t, s("test") + 0.1, s("test") + 0.8), 0, 1))
        bend = ease(clamp(prog(t, s("build") + 0.2, s("build") + 1.2), 0, 1))
        push = ease(clamp(prog(t, _wt(("build", "shoved"), s("build") + 1.6), _wt(("build", "shoved"), s("build") + 1.6) + 0.5), 0, 1))
        flow_card(ctx, t, tl, p2, spin, bend, push)
        kw = min(1, prog(t, s("test") + 0.6, s("test") + 1.0)) * (1 - ease(clamp(prog(t, s("build"), s("build") + 0.3), 0, 1)))
        if kw > 0.03:
            D.label(ctx, "WITH the air: flow hugs the ball", 0, -300, size=30, fg=INK, bg=AIR, alpha=kw)
            D.label(ctx, "AGAINST the air: flow breaks off", 0, 300, size=30, fg=INK, bg=(0.85, 0.85, 0.9), alpha=kw)
        if bend > 0.03:
            D.label(ctx, "air thrown down", -300, 300, size=30, fg=INK, bg=AIR, alpha=bend * (1 - push))
        if push > 0.03:
            km = min(1, prog(t, _wt(("slam", "magnus"), s("slam") + 1.0), _wt(("slam", "magnus"), s("slam") + 1.0) + 0.3))
            D.label(ctx, "ball pushed up", 250, -250, size=32, fg=WHITE, bg=RED, alpha=push * (1 - km))
            if km > 0.03:
                D.label(ctx, "MAGNUS FORCE", 250, -250, size=36, fg=WHITE, bg=RED, alpha=km)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))
    B.eq_card(ctx, t, s("wow"), s("why") + 0.4, B.EQ["F"], cy=560, maxw=420, sub="Magnus force")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
