"""BO-119 (Tue Mar 23 2027): stare at a red dot, look at a white wall, a cyan ghost dot appears.

Claim: fix your eyes on a coloured image for ~20-30 s, then look at a blank wall and its ghost floats there,
in the OPPOSITE colour (red -> cyan/green, yellow -> blue).
Reason: the colour-sensing cells (cones) that fired the whole time adapt and fire less; on the white wall the
others win, and the brain codes colour as opponent pairs (red vs green, blue vs yellow), so you see the
opposite. This is a negative afterimage; the pairs are Hering's opponent-process theory.
Sources: Hering (1878), opponent-process theory; Purves et al., Neuroscience (cone adaptation, afterimages).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-119", hook="STARE AT THE DOT.\nA *GHOST* APPEARS", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="What color was your afterimage? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why won't a spinning top fall over?")

SCRIPT = [
    ("noodle", "Stare at this red dot. Don't blink. Now look at the white wall.", {"id": "claim"}),
    ("pip", "A ghost dot floats on the wall. And it isn't red, it's blue green.", {"id": "fact"}),
    ("noodle", "Wait, I never showed it a blue dot!", {"id": "shock"}),
    ("pip", "Your eye did. Try it with a yellow dot and the ghost comes out blue.", {"id": "test"}),
    ("pip", "Your eye senses color with three kinds of cells. Staring at red tires out the red ones.", {"id": "build"}),
    ("noodle", "So my eyes got bored?", {"id": "ask"}),
    ("pip", "Kind of. On the white wall the tired red cells fire weakly, so the rest win.", {"id": "slam"}),
    ("noodle", "And the leftover color is the exact opposite!", {"id": "wow"}),
    ("pip", "It's called a negative afterimage. Your brain reads color in opposite pairs, red against green.", {"id": "why", "caption": "Negative afterimage: opponent colors."}),
    ("noodle", "Wait. So what color is my ghost right now?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
CYAN = (0.20, 0.85, 0.85)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("claim", "wall"), s("claim") + 3.2), _wt(("test", "yellow"), s("test") + 1.8),
            _wt(("build", "tires"), s("build") + 3.4), _wt(("slam", "weakly"), s("slam") + 3.0),
            _wt(("why", "pairs"), s("why") + 4.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.26, 540, 560),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 1.3, 540, 600),
            (s("why"), 1.24, 540, 560),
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
    D.vgrad(ctx, (0.80, 0.86, 0.97), (0.94, 0.96, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.90, 0.91, 0.96); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.70, 0.62, 0.55); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _dot(ctx, col, r=150, alpha=1.0, x=0, y=0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*col, alpha); ctx.fill()


def dot_card(ctx, t, tl, a):
    """Red dot with a black fixation point; on the wall-cut it becomes a white wall with a cyan ghost."""
    if a < 0.03:
        return
    s = tl.s
    tw = _wt(("claim", "wall"), s("claim") + 3.2)
    ty = _wt(("test", "yellow"), s("test") + 1.8)
    wall = t >= tw
    yel = s("test") <= t < s("build")
    _panel(ctx, a)
    if not wall or yel and t < ty + 1.2:
        col = YELLOW if yel else (0.92, 0.12, 0.15)
        _dot(ctx, col)
        ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        D.label(ctx, "STARE AT THE CENTER", 0, -300, size=38, fg=INK, bg=YELLOW)
    else:
        ghost = (0.25, 0.35, 0.95) if yel else CYAN
        k = ease(prog(t, (ty + 1.2) if yel else tw, ((ty + 1.2) if yel else tw) + 0.8))
        _dot(ctx, ghost, alpha=0.55 * k)
        ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.4); ctx.fill()
        D.label(ctx, "WHITE WALL", 0, -300, size=38, fg=INK, bg=WHITE)
        if k > 0.5:
            D.label(ctx, "GHOST: " + ("BLUE" if yel else "BLUE-GREEN"), 0, 290, size=40, fg=WHITE, bg=TEAL)
    ctx.restore()


def _cone(ctx, x, y, col, level, name):
    """A cone cell: tapered body, filled to its firing level."""
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-55, 150); ctx.line_to(-55, -20); ctx.curve_to(-55, -150, 55, -150, 55, -20); ctx.line_to(55, 150)
    ctx.close_path(); ctx.set_source_rgb(0.95, 0.95, 0.97); ctx.fill_preserve()
    ctx.save(); ctx.clip(); ctx.rectangle(-60, 150 - 300 * level, 120, 300 * level); ctx.set_source_rgb(*col); ctx.fill(); ctx.restore()
    ctx.move_to(-55, 150); ctx.line_to(-55, -20); ctx.curve_to(-55, -150, 55, -150, 55, -20); ctx.line_to(55, 150)
    ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    D.label(ctx, name, 0, 200, size=34, fg=INK, bg=WHITE)
    ctx.restore()


def cone_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tt = _wt(("build", "tires"), s("build") + 3.4)
    tsl = _wt(("slam", "weakly"), s("slam") + 3.0)
    red_lvl = 1.0 - 0.7 * ease(prog(t, tt, tt + 1.2))
    others = 0.35 if t < tsl else 0.35 + 0.5 * ease(prog(t, tsl, tsl + 0.6))
    if t < s("slam"):
        others = 0.35
    _panel(ctx, a, (0.96, 0.97, 1.0))
    _cone(ctx, -260, -20, (0.92, 0.15, 0.15), red_lvl if t >= s("build") else 1.0, "RED")
    _cone(ctx, 0, -20, (0.20, 0.75, 0.30), others, "GREEN")
    _cone(ctx, 260, -20, (0.25, 0.40, 0.95), others, "BLUE")
    if t > tt + 0.4:
        D.label(ctx, "RED CELLS TIRED", -150, -300, size=36, fg=WHITE, bg=CORAL)
    if t > tsl + 0.3:
        D.label(ctx, "GREEN + BLUE WIN = CYAN", 0, 300, size=36, fg=INK, bg=(0.55, 0.92, 0.92))
    ctx.restore()


def pair_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _panel(ctx, a, (0.97, 0.97, 1.0))
    D.label(ctx, "OPPONENT PAIRS", 0, -290, size=44, fg=WHITE, bg=INK)
    rows = [((0.92, 0.15, 0.15), (0.20, 0.75, 0.30), "RED", "GREEN"),
            ((0.25, 0.40, 0.95), (0.98, 0.85, 0.15), "BLUE", "YELLOW")]
    for j, (c0, c1, n0, n1) in enumerate(rows):
        y = -110 + 210 * j
        k = ease(prog(t, s("why") + 0.3 + 0.6 * j, s("why") + 0.8 + 0.6 * j))
        _dot(ctx, c0, r=75 * k, x=-230, y=y); _dot(ctx, c1, r=75 * k, x=230, y=y)
        if k > 0.6:
            D.text(ctx, "VS", 0, y + 18, 56, color=INK)
            D.label(ctx, n0, -230, y + 110, size=30, fg=INK, bg=WHITE)
            D.label(ctx, n1, 230, y + 110, size=30, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    dot_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    cone_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    pair_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
