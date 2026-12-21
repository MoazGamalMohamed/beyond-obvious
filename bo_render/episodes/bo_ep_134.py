"""BO-134 (Wed Apr 7 2027), try it: the three bowls. One hand feels warm water, the other feels the same water as cold.

Method: one hand in cool water, the other in warm (not hot) water for a minute, then both into room-temperature water.
Why: thermoreceptors adapt, so skin reports the CHANGE from what it was used to, not the temperature.
Sources: J. Locke, An Essay Concerning Human Understanding (1690), II.viii.21; Purves et al., Neuroscience (thermoreceptors).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-134", hook="ONE BOWL FEELS\nHOT *AND* COLD", hook_out=2.2, hook_y=270, bpm=118, peak="slam", clean_audio=True,
            next_tease="Nails on a chalkboard: why does it hurt?")
SCRIPT = [
    ("noodle", "This bowl is hot! No, it's cold! It's both?!", {"id": "claim"}),
    ("pip", "Try it. One hand in cool water, one in warm.", {"id": "setup"}),
    ("pip", "Wait one minute.", {"id": "wait"}),
    ("pip", "Now both hands in the middle bowl.", {"id": "both"}),
    ("noodle", "My hands disagree!", {"id": "slam"}),
    ("pip", "Skin doesn't measure temperature. It notices change.", {"id": "why"}),
    ("noodle", "So which hand is lying?", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("setup", "whoosh", -0.1), ("wait", "pop"), ("both", "whoosh", 0.1), ("slam", "ding_hi", 0.1), ("why", "pop"), ("loop", "pop")]
COOL, MID, WARM = (0.20, 0.58, 1.0), (0.62, 0.86, 0.86), (1.0, 0.46, 0.22)


def bowl(ctx, x, y, w, col, t, front=False):
    """Ceramic bowl, rim centre at (x, y); draw once behind the hands and once in front."""
    if not front:
        S.shadow(ctx, x, y + w * 0.62, w * 0.95, w * 0.12, 0.45); ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.20); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); D.fill_stroke(ctx, (0.86, 0.88, 0.92), lw=9)
        ctx.save(); ctx.translate(x, y + w * 0.035); ctx.scale(w * 0.90, w * 0.155); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source(lin(x - w, 0, x + w, 0, (0, [k * 0.75 for k in col]), (0.4, [min(1, k + 0.22) for k in col]), (1, [k * 0.8 for k in col]))); ctx.fill()
        for j in range(2):
            q = (t * 0.5 + j / 2) % 1; ctx.save(); ctx.translate(x, y + w * 0.035); ctx.scale(w * 0.85 * q + 1, w * 0.14 * q + 0.2); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - q)); ctx.set_line_width(4); ctx.stroke()
        return
    ctx.new_path(); ctx.move_to(x - w, y)
    ctx.curve_to(x - w * 0.62, y + w * 0.27, x + w * 0.62, y + w * 0.27, x + w, y); ctx.curve_to(x + w * 0.95, y + w * 0.42, x + w * 0.55, y + w * 0.62, x + w * 0.34, y + w * 0.64); ctx.line_to(x - w * 0.34, y + w * 0.64); ctx.curve_to(x - w * 0.55, y + w * 0.62, x - w * 0.95, y + w * 0.42, x - w, y); ctx.close_path()
    ctx.set_source(lin(x - w, 0, x + w, 0, (0, (0.72, 0.75, 0.82)), (0.3, WHITE), (1, (0.62, 0.66, 0.75)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.rectangle(x - w, y + w * 0.36, 2 * w, w * 0.10); ctx.clip(); ctx.move_to(x - w * 0.93, y + w * 0.32); ctx.curve_to(x - w * 0.5, y + w * 0.47, x + w * 0.5, y + w * 0.47, x + w * 0.93, y + w * 0.32); ctx.set_source_rgb(*col); ctx.set_line_width(w * 0.06); ctx.stroke(); ctx.restore()


def bath(c, blur=9):
    Z.kitchen(c, blur=blur, floor=1400, wall=((0.62, 0.86, 0.80), (0.36, 0.66, 0.68)), tile=(0.90, 0.98, 0.95), top=((0.88, 0.70, 0.52), (0.52, 0.34, 0.24)), tag="mint")

def fx_cold(ctx, x, y, t, n=5):
    for i in range(n):
        u = (t * 0.4 + i / n) % 1; ctx.save(); ctx.translate(x + 110 * math.sin(i * 2.6 + u * 2), y - 230 * u); ctx.rotate(t + i); r = 26 * math.sin(math.pi * u) + 1
        for a in range(3):
            ctx.rotate(math.pi / 3); ctx.move_to(-r, 0); ctx.line_to(r, 0)
        ctx.set_line_cap(1); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
def fx_warm(ctx, x, y, t, n=3):
    for i in range(n):
        xx = x + (i - 1) * 74; ctx.move_to(xx, y)
        for j in range(1, 13):
            ctx.line_to(xx + 17 * math.sin(j * 0.75 - t * 6 + i), y - j * 15)
        ctx.set_line_cap(1); ctx.set_line_join(1); ctx.set_source(lin(0, y, 0, y - 190, (0, WHITE, 0.95), (1, WHITE, 0))); ctx.set_line_width(13); ctx.stroke()

def table(c, t, hands, mood, look=(0, 0.6), tint=0.0, rot=0.0, extra=None):
    """Noodle behind three bowls. hands = (x_left, x_right) or None."""
    bath(c)
    BX, BW, BY = (170, 540, 910), 168, 1380
    with c.plane() as ctx:
        cols = (COOL, MID, WARM)
        s = 1.45; x, y = 540, 1450; pose = ((0, 0), (0, 0))                        # he stands behind the counter; his long arms are drawn below
        D.noodle(ctx, x, y, s=s, t=t, mouth=c.tl.mouth("noodle", t), mood=mood, look=look, pose=pose, rot=rot)
        S.layer(ctx, "minttop", None, -410, 1400, 1900, 1100)
        for x, col in zip(BX, cols):
            bowl(ctx, x, BY + 40, BW, col, t)
        for x, col in zip(BX, cols):
            bowl(ctx, x, BY + 40, BW, col, t, True)
        if hands:                                                           # hands come over the rim, into the water
            for hx, col in zip(hands, (COOL, WARM)):
                sd = -1 if hx < 540 else 1; ax, ay = 540 + sd * 118 * s, 1450 - 120 * s; hy = BY + 46
                ctx.move_to(ax, ay); ctx.curve_to(ax + sd * 60, ay - 20, hx, hy - 150, hx, hy); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(44); ctx.stroke_preserve(); ctx.set_source_rgb(*GOLD); ctx.set_line_width(27); ctx.stroke()
                k = tint
                if k > 0:
                    ctx.move_to(ax, ay); ctx.curve_to(ax + sd * 60, ay - 20, hx, hy - 150, hx, hy); ctx.set_source(lin(0, hy - 130, 0, hy, (0, col, 0), (0.35, col, 0.9 * k), (1, col, 0.9 * k))); ctx.set_line_width(27); ctx.stroke()
                ctx.save(); ctx.translate(hx, hy + 4); ctx.scale(46, 13); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(6); ctx.stroke()
        if extra:
            extra(ctx)

def s_claim(c, t):
    swap = t > c.w("claim", "cold"); both = t > c.w("claim", "both")
    def ex(ctx):
        if not swap or both:
            fx_warm(ctx, 270, 1290, t)
        if swap:
            fx_cold(ctx, 830, 1290, t)
    table(c, t, (485, 595), "shocked", (0, 0.4), 0, 0.05 * math.sin(t * 9), ex)
def s_setup(c, t):
    kl, kr = ease_out(prog(t, c.w("setup", "one"), c.w("setup", "one") + 0.45)), ease_out(prog(t, c.w("setup", "warm") - 0.5, c.w("setup", "warm") - 0.05))
    def ex(ctx):
        S.tag(ctx, "cool", 170, 1110, 170, 1390, c.on("setup", "cool"), size=66, bg=(0.72, 0.90, 1)); S.tag(ctx, "warm, not hot", 830, 1010, 910, 1390, c.on("setup", "warm"), size=54, bg=(1, 0.80, 0.62))
    table(c, t, (lerp(480, 170, kl), lerp(600, 910, kr)), "neutral", (-0.6 if kr < 0.5 else 0.6, 0.4), 0.0, 0, ex)
def s_wait(c, t):
    q = prog(t, c.t0, c.t1)
    def ex(ctx):
        ctx.save(); ctx.translate(540, 560); ctx.arc(0, 0, 190, 0, TAU); D.fill_stroke(ctx, WHITE, lw=16); ctx.move_to(0, 0); ctx.arc(0, 0, 162, -math.pi / 2, -math.pi / 2 + TAU * max(0.01, q)); ctx.close_path(); ctx.set_source_rgba(*TEAL, 0.9); ctx.fill(); D.text(ctx, f"{int(q * 6.01) * 10:d} s", 0, 0, 120, INK, WHITE, sw=20); ctx.restore()
    table(c, t, (170, 910), "deadpan", (0, 0), q, 0, ex)
def s_both(c, t):
    k = c.w("both", "both"); q = ease(prog(t, k, k + 0.5)); table(c, t, (lerp(170, 485, q), lerp(910, 595, q)), "neutral" if q < 1 else "shocked", (0, 0.8), 1.0)
def s_slam(c, t):
    def ex(ctx):
        fx_warm(ctx, 250, 1250, t); fx_cold(ctx, 840, 1250, t)
        for x, s_, bg in ((230, "feels hot!", (1, 0.62, 0.38)), (850, "feels cold!", (0.55, 0.82, 1))):
            k = c.on("slam", 0.05 if x < 540 else 0.3); ctx.save(); ctx.translate(x, 780); ctx.rotate(-0.06 if x < 540 else 0.06); ctx.scale(max(0.04, k), max(0.04, k)); D.label(ctx, s_, 0, 0, size=66, bg=bg); ctx.restore()
    table(c, t, (485, 595), "shocked", (0.8 * math.sin(t * 9), 0.3), 1.0, 0.04 * math.sin(t * 16), ex)

def s_why(c, t):
    """Two thermometers against one middle line: each hand's jump, not the water, is what it reports."""
    bath(c, 20); q = ease(prog(t, c.w("why", "notices") - 0.1, c.w("why", "change")))
    with c.plane() as ctx:
        ctx.rectangle(-400, -200, 1900, 2400); ctx.set_source_rgba(0.04, 0.16, 0.24, 0.55); ctx.fill(); mid = 960
        for x, y0, col, nm, w2 in ((310, 1270, COOL, "cool hand", "up: hot!"), (770, 650, WARM, "warm hand", "down: cold!")):
            D.rrect(ctx, x - 48, 520, 96, 860, 48); D.fill_stroke(ctx, WHITE, lw=11); ctx.arc(x, 1400, 86, 0, TAU); now = tuple(lerp(a, b, q) for a, b in zip(col, MID)); D.fill_stroke(ctx, now, lw=11); y = lerp(y0, mid, q); D.rrect(ctx, x - 27, y, 54, 1400 - y, 26); ctx.set_source_rgb(*now); ctx.fill()
            S.arrow(ctx, x + 130 * (1 if x < 540 else -1), y0, x + 130 * (1 if x < 540 else -1), mid + (30 if y0 > mid else -30), q, 40, WARM if y0 > mid else COOL)
            D.label(ctx, nm, x, 420, size=54); k = c.on("why", "change")
            if k > 0.05:
                ctx.save(); ctx.translate(x, 1120 if y0 < mid else 760); ctx.scale(k, k); D.label(ctx, w2, 0, 0, size=56, bg=YELLOW); ctx.restore()
        ctx.move_to(120, mid); ctx.line_to(960, mid); ctx.set_dash([26, 18]); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(9); ctx.stroke(); ctx.set_dash([])
def s_loop(c, t):
    def ex(ctx):
        fx_warm(ctx, 250, 1250, t); fx_cold(ctx, 840, 1250, t)
    table(c, t, (485, 595), "worried", (0.9 if (t - c.t0) % 1.1 > 0.5 else -0.9, 0.5), 0.6, 0, ex)

STAGE = Stage([
    Shot(None, s_claim, ((1.05, 540, 1100), (1.18, 540, 1150))),
    Shot(("setup", -0.08), s_setup, ((1.0, 540, 1070), (1.04, 540, 1080)), "left"),
    Shot(("wait", -0.06), s_wait, ((1.0, 540, 980), (1.0, 540, 980))),
    Shot(("both", -0.08), s_both, ((1.02, 540, 1080), (1.2, 540, 1180))),
    Shot(("slam", -0.06), s_slam, ((1.12, 540, 1100), (1.0, 540, 1070)), "cut"),
    Shot(("why", -0.08), s_why, ((0.96, 540, 960), (1.02, 540, 960)), "iris"),
    Shot(("loop", -0.06), s_loop, ((1.18, 540, 1150), (1.05, 540, 1100))),
], cap_y=1580, shakes=[("slam", 0.35, 14)], beats=[("claim", "cold"), ("claim", "both"), ("setup", "cool"), ("setup", "warm"), ("both", "both"), ("why", "notices"), ("why", "change")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
