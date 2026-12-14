"""BO-M37 (6-7 s micro, March 2027): crows remember a face for years, and teach other crows to scold it.

Fact: in University of Washington experiments, people wearing a "dangerous" mask trapped a few wild American
crows. For years afterwards crows scolded and mobbed anyone wearing that mask (but not a neutral mask), and the
number of scolding crows grew, including crows that had never been caught: they learned it from others.
Source: Marzluff J. M. et al., "Lasting recognition of threatening people by wild American crows",
Animal Behaviour 79, 699 (2010); Cornell N. et al., Proc. R. Soc. B 279, 499 (2012).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M37", hook="CAN A CROW\n*REMEMBER* YOUR FACE?", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Can a crow remember your face?", {"id": "q"}),
    ("pip", "Yes, for years!", {"id": "a"}),
    ("pip", "And it teaches other crows who to scold.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.25, 6)]
WT = {}
CROWS = [(250, 520, -0.2), (820, 500, 0.2), (180, 880, -0.1), (900, 860, 0.15), (540, 420, 0.0)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "years"), K.seg(tl, "a")[0] + 0.4), WT.get(("why", "teaches"), K.seg(tl, "why")[0] + 0.3)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("worried", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.85, 0.90, 0.97), (0.70, 0.78, 0.90), 0, H)


def back(ctx, t, tl):
    pass


def face(ctx, x, y, s, a):
    """a plain cartoon face (the 'remembered' person)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 1.15); ctx.arc(0, 0, 120, 0, 6.2832); ctx.restore()
    ctx.set_source_rgba(1.0, 0.86, 0.72, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(9); ctx.stroke()
    for ex in (-42, 42):
        ctx.arc(ex, -18, 14, 0, 6.2832); ctx.set_source_rgba(*INK, a); ctx.fill()
    ctx.arc(0, 40, 40, 0.2, math.pi - 0.2); ctx.set_source_rgba(*INK, a); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ty = WT.get(("a", "years"), a0 + 0.4); tt = WT.get(("why", "teaches"), w0 + 0.3)
    face(ctx, 540, 760, 1.0, end)
    B.emoji(ctx, "🐦‍⬛", 760, 560 + 8 * math.sin(t * 3), 190, rot=-0.15, alpha=end)
    kr = ease_out_back(prog(t, a0 - 0.1, a0 + 0.25)) * end
    if kr > 0.03:                                             # the crow locks on: target ring + a year counter
        B.red_circle(ctx, 540, 760, 175, 200, t, a=kr, draw_k=ease(prog(t, a0 - 0.1, a0 + 0.4)))
        yrs = 1 + int(min(4, max(0, (t - ty) / 0.1))) if t > ty else 1
        if t < tt + 0.3:
            K.big_number(ctx, f"{yrs} YEAR{'S' if yrs > 1 else ''}+", 540, 1090, 120, kr, fg=YELLOW)
    if t > tt - 0.2:                                          # more crows arrive and scold
        for i, (x, y, r) in enumerate(CROWS[:4]):
            k = ease_out_back(prog(t, tt - 0.2 + i * 0.15, tt + 0.15 + i * 0.15)) * end
            if k <= 0.03: continue
            B.emoji(ctx, "🐦‍⬛", x, y + 6 * math.sin(t * 5 + i), 150, k=k, rot=r)
            D.label(ctx, "CAW!", x + (60 if x < 540 else -60), y - 90, 38, WHITE, RED, alpha=k)
        kt = ease_out_back(prog(t, tt + 0.3, tt + 0.6)) * end
        K.big_number(ctx, "THEY SPREAD THE WORD", 540, 1090, 80, kt, fg=WHITE)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
