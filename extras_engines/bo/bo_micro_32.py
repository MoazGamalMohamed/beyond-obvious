"""BO-M32 (6-7 s micro, March 2027): the warmth of the sand decides whether a baby sea turtle is a girl.

Fact: sea turtles have temperature-dependent sex determination. The incubation temperature in the middle third
of development sets the sex: warmer nests (above a pivotal temperature of about 29 degrees C) hatch mostly
females, cooler nests mostly males.
Source: NOAA Fisheries, "Sea turtles and climate change / temperature-dependent sex determination";
Jensen M. P. et al., "Environmental warming and feminization of one of the largest sea turtle populations in
the world", Current Biology 28, 154 (2018).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M32", hook="WHAT MAKES A BABY\nTURTLE A *GIRL*?", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "What makes a baby sea turtle a girl?", {"id": "q"}),
    ("pip", "The heat of the sand!", {"id": "a"}),
    ("pip", "Warm nests hatch mostly girls. Cool ones, boys.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.3, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "sand"), K.seg(tl, "a")[0] + 0.5), WT.get(("why", "cool"), K.seg(tl, "why")[0] + 1.2)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.78, 0.92, 1.0), (0.98, 0.90, 0.72), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(0, 900, W, 400); ctx.set_source_rgba(0.97, 0.86, 0.62, 1); ctx.fill()
    for i in range(30):
        x = (37 + i * 131) % 1040 + 20; y = 920 + (i * 53) % 260
        ctx.arc(x, y, 4, 0, 6.2832); ctx.set_source_rgba(0.85, 0.70, 0.45, 0.8); ctx.fill()


def nest(ctx, x, y, col, k, a):
    if k < 0.03: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.save(); ctx.scale(1.0, 0.45); ctx.arc(0, 0, 170, 0, 6.2832); ctx.restore()
    ctx.set_source_rgba(*col, 0.35 * a); ctx.fill()
    for i in range(5):
        ex = -100 + i * 50; ey = -10 + (i % 2) * 22
        ctx.save(); ctx.translate(ex, ey); ctx.scale(1.0, 1.2); ctx.arc(0, 0, 28, 0, 6.2832); ctx.restore()
        ctx.set_source_rgba(1, 0.99, 0.95, a); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ts = WT.get(("a", "sand"), a0 + 0.5); tc = WT.get(("why", "cool"), w0 + 1.2)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.3))
    B.emoji(ctx, "🐢", lerp(540, 540, kw), lerp(650, 520, kw), int(lerp(330, 190, kw)), alpha=end * (1 - kw))
    kt = ease_out_back(prog(t, ts - 0.2, ts + 0.2)) * end * (1 - kw)
    if kt > 0.03:
        ctx.save(); ctx.translate(820, 1010); ctx.scale(kt * 0.7, kt * 0.7); K.thermo(ctx, 0, 0, 300, 0.75, RED); ctx.restore()
        K.big_number(ctx, "SAND HEAT", 400, 1060, 96, kt, fg=WHITE)
    if kw > 0.02:
        kg = ease_out_back(prog(t, w0 + 0.1, w0 + 0.45)) * end
        kb = ease_out_back(prog(t, tc - 0.1, tc + 0.25)) * end
        nest(ctx, 300, 1000, RED, kg, 1.0)
        nest(ctx, 780, 1000, (0.3, 0.55, 1.0), kb, 1.0)
        if kg > 0.03:
            K.big_number(ctx, "WARM", 300, 770, 112, kg, fg=WHITE, sub="MOSTLY GIRLS", sub_bg=CORAL)
            B.emoji(ctx, "🐢", 300, 560, 190, k=kg)
        if kb > 0.03:
            K.big_number(ctx, "COOL", 780, 770, 112, kb, fg=WHITE, sub="MOSTLY BOYS", sub_bg=(0.55, 0.8, 1.0))
            B.emoji(ctx, "🐢", 780, 560, 190, k=kb)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
