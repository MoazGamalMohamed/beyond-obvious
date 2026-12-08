"""BO-M10 (6-7 s micro, January 2027): babies have more bones than adults.

Fact: a newborn has roughly 270-300 bones (many still partly cartilage); during growth many fuse
(skull plates, the sacrum, the hip bones), leaving 206 in a typical adult.
Source: Encyclopaedia Britannica, "Human skeleton" / "bone"; Cleveland Clinic, "Bones" (about 270 at birth,
206 in adults).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M10", hook="BABIES HAVE\n*MORE BONES*?", hook_out=1.7, hook_y=250, bpm=110, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "Babies have more bones than me?", {"id": "q"}),
    ("pip", "About 300. You have 206.", {"id": "a"}),
    ("pip", "Lots of them fuse as you grow.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding", -0.12), ("why", "whoosh", -0.3), ("why", "ding_hi", 0.9)]
SHAKES = [("a", 0.3, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [K.seg(tl, "a")[0] + 0.3, K.seg(tl, "why")[0] + 0.6]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("shocked", "point_r"), a_pose=("shocked", "up"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.88, 0.95, 1.0), (0.98, 0.90, 0.95), 0, H)


def back(ctx, t, tl):
    pass


def bone(ctx, x, y, L, ang, col=(0.99, 0.97, 0.90), alpha=1.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    r = 16
    for sx in (-L / 2, L / 2):
        for sy in (-r * 0.8, r * 0.8):
            ctx.arc(sx, sy, r, 0, 2 * math.pi); ctx.set_source_rgba(*col, alpha); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke()
    D.rrect(ctx, -L / 2, -r * 0.8, L, r * 1.6, r * 0.6); ctx.set_source_rgba(*col, alpha); ctx.fill()
    ctx.move_to(-L / 2, -r * 0.8); ctx.line_to(L / 2, -r * 0.8)
    ctx.move_to(-L / 2, r * 0.8); ctx.line_to(L / 2, r * 0.8)
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    t300 = WT.get(("a", "300"), a0 + 0.4); t206 = WT.get(("a", "206"), a0 + 1.4)
    # two columns: baby vs grown-up, with counters
    for x, em, lab, v, tv in ((300, "👶", "BABY", 300, t300), (780, "🧑", "GROWN-UP", 206, t206)):
        B.emoji(ctx, em, x, 560 + 10 * math.sin(t * 2.4 + x), 250, k=1.0, alpha=end)
        D.label(ctx, lab, x, 730, 46, INK, WHITE, alpha=end)
        k = ease_out_back(prog(t, tv - 0.2, tv + 0.2)) * end
        if k > 0.03:
            K.big_number(ctx, K.fmt(K.count_up(t, tv - 0.2, tv + 0.5, 0, v)), x, 870, 160, k,
                         fg=YELLOW if v == 300 else WHITE, sub="BONES")
    # why: two small bones slide together and fuse into one
    if t >= w0 - 0.1:
        kin = ease_out_back(prog(t, w0 - 0.1, w0 + 0.25)) * end
        if kin > 0.03:
            ctx.save(); ctx.translate(540, 1135); ctx.scale(kin, kin)
            K.panel(ctx, 0, 0, 760, 180, alpha=1.0)
            g = ease(prog(t, w0 + 0.3, w0 + 1.0))
            bone(ctx, lerp(-230, -82, g), -10, 150, 0)
            bone(ctx, lerp(230, 82, g), -10, 150, 0)
            if g > 0.98:
                B.burst(ctx, 0, -10, t, w0 + 1.0, YELLOW, R=150, n=14, dur=0.7)
            D.text(ctx, "BONES FUSE AS YOU GROW", 0, 58, 36, INK)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
