"""BO-106 (Wed Mar 10 2027): water climbs 100 m up a tree with no pump (cohesion-tension). Sequel to BO-011
(ice floats): the same hydrogen bonds behind floating ice hold the water column together.

Claim: the tallest trees (coast redwoods, record Hyperion ~116 m) lift water to their top leaves with no pump.
Reason (cohesion-tension theory, Dixon & Joly 1894): water evaporates from leaves (transpiration). Water
molecules cling to each other through hydrogen bonds (cohesion) and to the walls of the narrow xylem tubes
(adhesion), so the water forms continuous threads from roots to leaves. Each molecule that evaporates pulls the
column up under tension (negative pressure), so the tree is pulled from the top, powered by the Sun's heat.
The same hydrogen bonds lock ice into its open hexagonal crystal, which is why ice is less dense than water.
Sources: Tyree, Nature 423, 923 (2003) "The ascent of water"; Koch et al., Nature 428, 851 (2004) (limits to tree height).
Cover style: unfinished sentence + highlighted word + red arrow at the tall tree (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-106", hook="HOW TREES LIFT WATER\n*100 m* NO PUMP", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="What pulls water up a giant tree? 👇", cap_y=1330, cta_y=1200,
            next_tease="In space, a candle flame isn't a teardrop. What shape is it?")

SCRIPT = [
    ("noodle", "The tallest trees lift water a hundred meters up, with no heart and no pump.", {"id": "claim"}),
    ("pip", "They pull it up instead, thanks to the same weird water that makes ice float.", {"id": "fact"}),
    ("noodle", "Pull water? You can't pull water!", {"id": "shock"}),
    ("pip", "Water molecules grab each other tightly. In a thin tube, they hold together like a chain.", {"id": "test"}),
    ("pip", "Leaves let water evaporate, and every molecule that leaves tugs the next one up.", {"id": "build"}),
    ("noodle", "So the whole column gets dragged up?", {"id": "ask"}),
    ("pip", "From roots to leaves, one unbroken thread of water, pulled from the top.", {"id": "slam"}),
    ("noodle", "The tree drinks through a hundred meter straw!", {"id": "wow"}),
    ("pip", "It's called cohesion tension. The same sticky bonds give ice its open, floating crystal.", {"id": "why", "caption": "Cohesion-tension: water pulled up from the top."}),
    ("noodle", "Wait. So the sun is doing the sucking?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "ice"), s("fact") + 3.0), _wt(("test", "chain"), s("test") + 3.6),
            _wt(("build", "tugs"), s("build") + 3.0), _wt(("slam", "top"), s("slam") + 3.6),
            _wt(("why", "ice"), s("why") + 3.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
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
    D.vgrad(ctx, (0.66, 0.86, 0.98), (0.90, 0.97, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.50, 0.72, 0.42); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


BARK = (0.45, 0.30, 0.20)
LEAF = (0.25, 0.60, 0.32)
WATER = (0.25, 0.60, 0.95)


def _tree(ctx, x, ybase, h, thread_k=0.0, t=0.0):
    """A tall conifer (redwood-like): trunk + stacked layers of foliage; optional water thread up the trunk."""
    ctx.rectangle(x - 22, ybase - h, 44, h); ctx.set_source_rgb(*BARK); ctx.fill()
    n = 7
    for j in range(n):
        yy = ybase - h * 0.32 - j * h * 0.68 / n
        w = lerp(150, 40, j / (n - 1))
        ctx.move_to(x - w, yy + 20); ctx.line_to(x, yy - h * 0.16); ctx.line_to(x + w, yy + 20); ctx.close_path()
        ctx.set_source_rgb(*LEAF); ctx.fill_preserve(); ctx.set_source_rgb(0.15, 0.40, 0.22); ctx.set_line_width(4); ctx.stroke()
    for j in range(5):                                                         # roots
        ctx.move_to(x, ybase); ctx.curve_to(x - 60 + 30 * j, ybase + 30, x - 120 + 60 * j, ybase + 50, x - 140 + 70 * j, ybase + 70)
        ctx.set_source_rgb(*BARK); ctx.set_line_width(7); ctx.stroke()
    if thread_k > 0.01:
        top = ybase - h * 0.95
        ctx.move_to(x, ybase + 40); ctx.line_to(x, lerp(ybase + 40, top, thread_k))
        ctx.set_source_rgb(*WATER); ctx.set_line_width(10); ctx.stroke()
        for j in range(6):                                                     # droplets marching up
            ph = (t * 0.6 + j / 6) % 1.0
            yy = lerp(ybase + 40, top, ph * thread_k)
            ctx.arc(x, yy, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.90, 1.0); ctx.fill()
        for j in range(4):                                                     # vapour leaving the leaves
            ph = (t * 0.8 + j / 4) % 1.0
            ctx.arc(x + 60 - 120 * (j % 2), top - 20 - 80 * ph, 9 + 8 * ph, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph) * thread_k); ctx.fill()


def tall_card(ctx, t, tl, a, thread=False):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.62, 0.84, 0.98), (0.90, 0.97, 1.0), -360, 360, -440, 440)
    ctx.rectangle(-440, 250, 880, 120); ctx.set_source_rgb(0.45, 0.33, 0.24); ctx.fill()
    tk = ease(prog(t, s("slam") + 0.3, _wt(("slam", "top"), s("slam") + 3.6))) if thread else 0.0
    _tree(ctx, -40, 250, 560, tk, t)
    # a person for scale at the foot of the tree (tiny)
    ctx.arc(120, 222, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(116, 229, 8, 20); ctx.fill()
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(260, 250); ctx.line_to(260, -280); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()  # height bar
    for yy in (250, -280):
        ctx.move_to(240, yy); ctx.line_to(280, yy); ctx.stroke()
    D.label(ctx, "~100 m", 330, -20, size=40, fg=WHITE, bg=INK)
    D.text(ctx, "you", 120, 290, 28, INK)
    if not thread:
        D.label(ctx, "NO PUMP", -200, -300, size=42, fg=WHITE, bg=CORAL)
    else:
        D.label(ctx, "PULLED FROM THE TOP", -120, -300, size=40, fg=INK, bg=YELLOW, alpha=tk)
    ctx.restore()


def chain_card(ctx, t, tl, a):
    """Inside a thin xylem tube: water molecules hold hands; one evaporates at the top and the chain steps up."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.97, 0.99, 1.0), lw=8)
    D.rrect(ctx, -70, -300, 140, 600, 60); D.fill_stroke(ctx, (0.86, 0.95, 0.86), lw=7)   # the tube
    pull = s("build") + 0.5
    step = 0.0 if t < pull else ((t - pull) * 0.9)
    off = (step % 1.0) * 80
    for j in range(9):
        y = 260 - j * 80 - off
        if y < -270:
            continue
        ctx.arc(0, y, 26, 0, 2 * math.pi); D.fill_stroke(ctx, WATER, lw=5)
        if j < 8 and y - 80 > -270:
            ctx.move_to(0, y - 26); ctx.line_to(0, y - 54); ctx.set_source_rgb(*INK); ctx.set_dash([6, 6]); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
    if t >= pull:                                                             # the escaping molecule at the leaf
        ph = (step % 1.0)
        ctx.arc(120 * ph, -300 - 60 * ph, 24, 0, 2 * math.pi); ctx.set_source_rgba(*WATER, 1 - ph); ctx.fill()
        D.label(ctx, "EVAPORATES", 230, -260, size=34, fg=INK, bg=YELLOW)
        ctx.move_to(-160, 200); ctx.line_to(-160, -120); ctx.set_source_rgb(*CORAL); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(-182, -96); ctx.line_to(-160, -130); ctx.line_to(-138, -96); ctx.stroke()
    D.label(ctx, "MOLECULES HOLD ON", -170, 300, size=34, fg=WHITE, bg=TEAL)
    D.text(ctx, "leaf", 180, -320, 32, (0.15, 0.45, 0.22))
    ctx.restore()


def ice_card(ctx, t, tl, a):
    """The same hydrogen bonds: a chain in a tube, an open hexagon in ice."""
    if a < 0.03:
        return
    ctx.save(); ctx.translate(540, 620); ctx.scale(a, a)
    D.rrect(ctx, -440, -300, 880, 600, 40); D.fill_stroke(ctx, (0.97, 0.99, 1.0), lw=8)
    for j in range(5):
        ctx.arc(-250, 170 - 80 * j, 22, 0, 2 * math.pi); D.fill_stroke(ctx, WATER, lw=4)
    D.text(ctx, "pulls up", -250, 250, 34, INK)
    for j in range(6):
        aa = j * math.pi / 3
        ctx.arc(200 + 130 * math.cos(aa), -10 + 130 * math.sin(aa), 22, 0, 2 * math.pi); D.fill_stroke(ctx, (0.80, 0.92, 1.0), lw=4)
        bb = (j + 1) * math.pi / 3
        ctx.move_to(200 + 105 * math.cos(aa), -10 + 105 * math.sin(aa)); ctx.line_to(200 + 105 * math.cos(bb), -10 + 105 * math.sin(bb))
        ctx.set_source_rgb(*INK); ctx.set_dash([6, 6]); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
    D.text(ctx, "ice floats", 200, 250, 34, INK)
    D.label(ctx, "SAME HYDROGEN BONDS", 0, -240, size=40, fg=INK, bg=YELLOW)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    tall_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))))
    chain_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    tall_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))), thread=True)
    ice_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
