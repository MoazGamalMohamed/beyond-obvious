"""BO-M28 (6-7 s micro, February 2027): a polar bear's skin is black.

Fact: under its fur a polar bear's skin is black, which absorbs sunlight. Its hairs are not white either:
each guard hair is transparent and hollow, and looks white because it scatters light (like snow).
Source: Polar Bears International, "Polar bear FAQ: Are polar bears white?"; Stirling I., "Polar Bears:
The Natural History of a Threatened Species" (2011).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M28", hook="WHAT COLOUR IS A\n*POLAR BEAR'S* SKIN?", hook_out=1.6, hook_y=250, bpm=98, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "What colour is a polar bear's skin?", {"id": "q"}),
    ("pip", "Black! It hides under the fur.", {"id": "a"}),
    ("pip", "And its hairs aren't white. They're see-through.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.3, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "black"), K.seg(tl, "a")[0] + 0.1), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.86, 0.94, 1.0), (0.72, 0.85, 0.97), 0, H)


def back(ctx, t, tl):
    for i in range(16):                                      # slow snowfall
        x = (60 + i * 167) % 980 + 50; y = (280 + i * 239 + t * 120) % 1000 + 250
        ctx.arc(x, y, 7 + (i % 3) * 3, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tb = WT.get(("a", "black"), a0 + 0.1)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.3))
    kb0 = ease(prog(t, tb - 0.2, tb + 0.2)); cx = lerp(540, 330, kb0); cs = lerp(360, 280, kb0)
    B.emoji(ctx, "🐻‍❄️", cx, 700 + 6 * math.sin(t * 2.2), int(cs), alpha=end)
    # a magnifier next to the bear: white hairs growing out of black skin
    kb = ease_out_back(prog(t, tb - 0.1, tb + 0.3)) * end
    km = kb * (1 - kw)
    if km > 0.03:
        mx, my, r = 760, 700, 165
        ctx.save(); ctx.translate(mx, my); ctx.scale(km, km)
        ctx.move_to(-r * 0.68, r * 0.68); ctx.line_to(-r * 1.25, r * 1.25)      # handle
        ctx.set_source_rgba(*INK, 1); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
        ctx.arc(0, 0, r, 0, 6.2832); ctx.save(); ctx.clip()
        ctx.rectangle(-r, -r, 2 * r, 2 * r); ctx.set_source_rgba(0.93, 0.97, 1.0, 1); ctx.fill()
        ctx.rectangle(-r, r * 0.15, 2 * r, r); ctx.set_source_rgba(0.07, 0.07, 0.09, 1); ctx.fill()
        for i in range(9):
            x = -r * 0.8 + i * r * 0.2
            ctx.move_to(x, r * 0.15); ctx.curve_to(x + 10, -r * 0.2, x - 8, -r * 0.5, x + 14, -r * 0.8)
            ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(9); ctx.stroke()
            ctx.move_to(x, r * 0.15); ctx.curve_to(x + 10, -r * 0.2, x - 8, -r * 0.5, x + 14, -r * 0.8)
            ctx.set_source_rgba(0.6, 0.7, 0.8, 0.7); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
        ctx.arc(0, 0, r, 0, 6.2832); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(14); ctx.stroke()
        ctx.restore()
        K.big_number(ctx, "BLACK SKIN", 540, 1040, 120, km, fg=WHITE)
    if kw > 0.02:                                            # one hair, magnified: a clear hollow tube
        kh = ease_out_back(prog(t, w0, w0 + 0.4)) * end
        ctx.save(); ctx.translate(760, 700); ctx.scale(kh, kh); ctx.rotate(-0.35)
        D.rrect(ctx, -46, -230, 92, 460, 46)
        ctx.set_source_rgba(0.92, 0.97, 1.0, 0.55); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 1); ctx.set_line_width(8); ctx.stroke()
        D.rrect(ctx, -18, -200, 36, 400, 18)                 # the hollow core
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve()
        ctx.set_source_rgba(0.45, 0.6, 0.8, 1); ctx.set_line_width(4); ctx.stroke()
        for i in range(4):                                   # light bouncing inside
            y = -170 + ((t * 260 + i * 95) % 340)
            ctx.move_to(-30, y); ctx.line_to(30, y + 40)
            ctx.set_source_rgba(1.0, 0.85, 0.3, 0.9); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
        ctx.restore()
        kl = ease_out_back(prog(t, w0 + 0.5, w0 + 0.85)) * end
        if kl > 0.03:
            ctx.save(); ctx.translate(540, 1070); ctx.scale(kl, kl); ctx.rotate(-0.03)
            D.label(ctx, "EACH HAIR IS CLEAR", 0, 0, 62, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
