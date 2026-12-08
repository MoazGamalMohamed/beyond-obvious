"""BO-M08 (6-7 s micro, January 2027): why bees buzz.

Fact: a honeybee's wings beat about 230 times per second; that fast flapping pushes the air in
pressure waves we hear as the buzz (a ~230 Hz hum).
Source: D. L. Altshuler et al., "Short-amplitude high-frequency wing strokes determine the
aerodynamics of honeybee flight", PNAS 102, 18213 (2005): ~230 wingbeats per second.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M08", hook="WHY DO BEES\n*BUZZ*?", hook_out=1.6, hook_y=250, bpm=112, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "Why do bees buzz?", {"id": "q"}),
    ("pip", "Their wings flap 230 times a second.", {"id": "a"}),
    ("pip", "That flapping is the sound.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding_hi", -0.12), ("why", "whoosh", -0.3)]
SHAKES = [("a", 0.35, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [K.seg(tl, "a")[0] + 0.4, K.seg(tl, "why")[0] + 0.2]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "chin"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.95, 0.72), (0.99, 0.86, 0.50), 0, H)


def back(ctx, t, tl):
    # soft honeycomb pattern
    r = 70
    for row in range(-1, 16):
        for col in range(-1, 9):
            cx = col * r * 1.73 + (row % 2) * r * 0.866
            cy = row * r * 1.5
            ctx.new_path()
            for k in range(6):
                a = math.pi / 6 + k * math.pi / 3
                ctx.line_to(cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a))
            ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(4); ctx.stroke()


def bee(ctx, x, y, s, t, beat_hz):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    flap = math.sin(t * 2 * math.pi * min(beat_hz, 23.0))       # visible flapping (aliased for the eye)
    for side in (-1, 1):                                          # motion-blurred wing fans
        for k in range(5):
            ang = side * (0.35 + 0.55 * (k / 4.0)) - math.pi / 2
            ctx.save(); ctx.rotate(ang * (0.8 + 0.2 * flap))
            ctx.scale(1.0, 0.45); ctx.arc(0, -120, 95, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.80, 0.93, 1.0, 0.26); ctx.fill()
    B.emoji(ctx, "🐝", 0, 0, 260)
    ctx.restore()


def sound_waves(ctx, x, y, t, t0, a=1.0):
    for i in range(4):
        ph = ((t - t0) * 1.6 + i / 4.0) % 1.0
        r = 170 + 260 * ph
        ctx.arc(x, y, r, -0.9, 0.9); ctx.set_source_rgba(*INK, a * (1 - ph) * 0.8)
        ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
        ctx.arc(x, y, r, math.pi - 0.9, math.pi + 0.9); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ctx.save(); ctx.translate(0, 0)
    bob = 14 * math.sin(t * 3.1)
    bx = 540 + 60 * math.sin(t * 1.3)
    if t >= w0 - 0.1:
        sound_waves(ctx, bx, K.CY + bob, t, w0, a=ease(prog(t, w0 - 0.1, w0 + 0.3)) * end)
    bee(ctx, bx, K.CY + bob, 1.3, t, 230)
    # the number: counts up to 230 wingbeats on "230"
    tn = WT.get(("a", "230"), a0 + 0.9)
    k = ease_out_back(prog(t, tn - 0.25, tn + 0.15)) * end
    if k > 0.03:
        v = K.count_up(t, tn - 0.25, tn + 0.45, 0, 230)
        K.big_number(ctx, K.fmt(v), 540, 1060, 150, k, fg=YELLOW, sub="WING FLAPS EVERY SECOND")
    if t >= w0:
        kk = ease_out_back(prog(t, w0 + 0.25, w0 + 0.6)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 420); ctx.scale(kk, kk); ctx.rotate(0.03)
            D.label(ctx, "FLAPPING = BUZZ", 0, 0, 56, INK, WHITE)
            ctx.restore()
    ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
