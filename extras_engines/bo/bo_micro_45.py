"""BO-M45 (6-8 s micro, April 2027, BO-E46): dragonflies catch up to 95 % of the prey they chase.

Fact: in UC Davis experiments, dragonflies caught up to 95 % of the prey they pursued, "wildly high compared to where
most predators are". They intercept: they steer toward where the prey is going to be, not where it is.
Source: UC Davis, "How dragonflies catch prey in midair" (R. Crane and S. Combes, Society for Integrative and
Comparative Biology meeting, January 2023); Combes S. A. et al., J. Exp. Biol. 215, 903 (2012).
New this episode: an intercept reveal (dashed path to the meeting point ahead of the fly), then a 20-try tally.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M45", hook="WHICH HUNTER ALMOST\nNEVER *MISSES?*", hook_out=1.6, hook_y=250, bpm=108, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Which hunter almost never misses?", {"id": "q"}),
    ("pip", "The dragonfly!", {"id": "a"}),
    ("pip", "It catches up to ninety-five percent of the prey it chases.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.1), ("a", "ding", 0.3), ("why", "pop", 0.3)]
SHAKES = []
WT = {}
MEET = (760, 590)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "dragonfly"), a0 + 0.2), WT.get(("why", "ninety"), w0 + 1.0)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.78, 0.90, 1.00), (1.00, 0.88, 0.92), 0, H)


def back(ctx, t, tl):
    pass


def dragonfly(ctx, x, y, ang, t, a, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    flap = 0.25 * math.sin(t * 60)
    for sx, sy, rot in ((20, -8, -0.35 - flap), (20, 8, 0.35 + flap), (-10, -8, -0.55 - flap), (-10, 8, 0.55 + flap)):
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(rot - math.pi / 2 if sy < 0 else rot + math.pi / 2)
        ctx.save(); ctx.scale(1.0, 0.28); ctx.arc(0, -120, 120, 0, 6.2832); ctx.restore()
        ctx.set_source_rgba(0.85, 0.95, 1.0, 0.55 * a); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.8 * a); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
    D.rrect(ctx, -230, -9, 230, 18, 9); D.fill_stroke(ctx, (0.15, 0.55, 0.75), lw=5, alpha=a)     # abdomen
    for i in range(1, 8):
        ctx.move_to(-230 + i * 28, -9); ctx.line_to(-230 + i * 28, 9); ctx.set_source_rgba(*INK, 0.6 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.scale(1.3, 1.0); ctx.arc(10, 0, 26, 0, 6.2832); ctx.restore(); D.fill_stroke(ctx, (0.20, 0.62, 0.80), lw=5, alpha=a)
    for ey in (-16, 16):                                                   # big compound eyes
        ctx.arc(58, ey, 22, 0, 6.2832); D.fill_stroke(ctx, (0.25, 0.80, 0.55), lw=5, alpha=a)
    ctx.restore()


def fly_pos(t):
    x = lerp(150, 1000, (t * 0.12) % 1.0)
    return x, 600 + 50 * math.sin(t * 2.2)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    td = WT.get(("a", "dragonfly"), a0 + 0.2); tn = WT.get(("why", "ninety"), w0 + 1.0)
    t_hit = td + 0.35
    if t < t_hit:                                        # the fly zigzags toward the meeting point
        u = ease(prog(t, 0.0, t_hit))
        fx = lerp(330, MEET[0], u); fy = lerp(800, MEET[1], u) + 70 * math.sin(t * 5) * (1 - u)
        B.emoji(ctx, "🪰", fx, fy, 80, rot=0.2 * math.sin(t * 9), alpha=end)
        kp = ease(prog(t, td - 0.6, td - 0.1))           # dashed intercept line + the X ahead of the fly
        if kp > 0:
            sx, sy = 300, 560
            ctx.move_to(sx, sy); ctx.line_to(lerp(sx, MEET[0], kp), lerp(sy, MEET[1], kp))
            ctx.set_source_rgba(*RED, end); ctx.set_line_width(7); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
            for s in (1, -1):
                ctx.move_to(MEET[0] - 26, MEET[1] - 26 * s); ctx.line_to(MEET[0] + 26, MEET[1] + 26 * s)
            ctx.set_source_rgba(*RED, kp * end); ctx.set_line_width(9); ctx.stroke()
        dk = ease(prog(t, td - 0.1, t_hit))
        dx = lerp(300, MEET[0] - 60, dk); dy = lerp(560, MEET[1] - 10, dk)
        dragonfly(ctx, dx, dy, math.atan2(MEET[1] - 560, MEET[0] - 300) * dk, t, end, s=0.9)
    else:                                                # caught: it carries the fly away, slowly circling
        ang = (t - t_hit) * 0.9
        dx = 560 + 170 * math.cos(ang + 0.5); dy = 560 + 50 * math.sin(ang + 0.5)
        dragonfly(ctx, dx, dy, ang + 0.5 + math.pi / 2, t, end, s=0.9)
        kc = ease_out_back(prog(t, t_hit, t_hit + 0.3)) * end * (1 - prog(t, tn - 0.3, tn))
        if kc > 0.03:
            D.label(ctx, "CAUGHT!", 540, 390, 60, WHITE, RED, alpha=min(1, kc))
    kg = ease_out_back(prog(t, tn - 0.1, tn + 0.3)) * end
    if kg > 0.03:                                        # 20 tries: 19 catches, 1 miss
        for i in range(20):
            r, c = divmod(i, 10)
            ki = ease_out_back(prog(t, tn - 0.1 + i * 0.03, tn + 0.2 + i * 0.03)) * end
            B.tick(ctx, 150 + c * 87, 860 + r * 90, 0.95, ok=(i != 13), a=min(1, ki))
        K.big_number(ctx, "UP TO 95%", 540, 1120, 110, kg, fg=YELLOW, rot=-0.04, sub="OF THE PREY IT CHASES")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
