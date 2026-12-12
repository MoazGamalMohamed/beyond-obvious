"""BO-M27 (6-7 s micro, February 2027): a giraffe's neck has seven bones, like yours.

Fact: almost all mammals, giraffes and humans included, have seven cervical (neck) vertebrae. A giraffe's
are each very long: up to about 25 cm (10 inches).
Source: Smithsonian's National Zoo & Conservation Biology Institute, "Giraffe"; Badlangana N. L.,
Adams J. W. & Manger P. R., "The giraffe (Giraffa camelopardalis) cervical vertebral column", J. Anat. 214 (2009).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M27", hook="HOW MANY BONES IN A\n*GIRAFFE'S* NECK?", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How many bones are in a giraffe's neck?", {"id": "q"}),
    ("pip", "Seven. Exactly the same as yours!", {"id": "a"}),
    ("pip", "Theirs are just much, much longer.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.4, 7)]
WT = {}
BONE = (1.0, 0.97, 0.88)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "seven"), K.seg(tl, "a")[0] + 0.2), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.94, 0.78), (0.98, 0.84, 0.62), 0, H)


def back(ctx, t, tl):
    pass


def column(ctx, x, y_bot, y_top, n, shown, w, alpha, numbers=False):
    """n vertebrae stacked from y_bot up to y_top; 'shown' (0..n) of them drawn"""
    h = (y_bot - y_top) / n
    for i in range(n):
        k = max(0.0, min(1.0, shown - i))
        if k <= 0: break
        k = ease_out_back(k)
        cy = y_bot - h * (i + 0.5)
        ctx.save(); ctx.translate(x, cy); ctx.scale(k, k)
        D.rrect(ctx, -w / 2, -h * 0.42, w, h * 0.84, min(w, h) * 0.3)
        ctx.set_source_rgba(*BONE, alpha); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(7); ctx.stroke()
        if numbers:
            D.text(ctx, str(i + 1), 0, 0, int(min(h * 0.5, 56)), INK)
        ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ts = WT.get(("a", "seven"), a0 + 0.2)
    shown = 7 * ease(prog(t, ts - 0.35, ts + 0.55))
    # giraffe neck (left, tall) and a person's neck (right, short), both with 7 bones, icon on top of each
    GX, GB, GT = 330, 1000, 540
    PX, PB, PT = 830, 1000, 900
    ki = ease(prog(t, ts - 0.45, ts - 0.05))               # big animals on frame 0, shrink to icons on "seven"
    B.emoji(ctx, "🦒", lerp(390, GX, ki), lerp(760, GT - 80, ki), int(lerp(460, 170, ki)), alpha=end)
    column(ctx, GX, GB, GT, 7, shown, 64, end, numbers=True)
    B.emoji(ctx, "🧍", lerp(770, PX, ki), lerp(850, PT - 80, ki), int(lerp(330, 170, ki)), alpha=end)
    column(ctx, PX, PB, PT, 7, shown, 46, end)
    kn = ease_out_back(prog(t, ts + 0.3, ts + 0.6)) * end
    if kn > 0.03:
        K.big_number(ctx, "7 = 7", 540, 1130, 130, kn, fg=WHITE)
    kw = ease_out_back(prog(t, w0 + 0.3, w0 + 0.65)) * end
    if kw > 0.03:
        h = (GB - GT) / 7                                   # one giraffe vertebra (the 5th), measured
        y0, y1 = GB - h * 4, GB - h * 5
        ctx.move_to(GX + 62, y0); ctx.line_to(GX + 62, y1)
        ctx.set_source_rgba(*INK, kw); ctx.set_line_width(7); ctx.stroke()
        for yy in (y0, y1):
            ctx.move_to(GX + 46, yy); ctx.line_to(GX + 78, yy); ctx.stroke()
        ctx.save(); ctx.translate(GX + 270, (y0 + y1) / 2); ctx.scale(kw, kw); ctx.rotate(-0.03)
        D.label(ctx, "UP TO 25 CM EACH", 0, 0, 46, INK, YELLOW)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
