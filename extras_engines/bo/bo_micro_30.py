"""BO-M30 (6-7 s micro, March 2027): birds can eat the hottest chilies because they can't feel the burn.

Fact: capsaicin, the molecule that makes chilies hot, triggers the pain/heat receptor TRPV1 in mammals but not
in birds (the bird version of TRPV1 is insensitive to it). Birds eat the fruit and pass the seeds intact,
spreading them far from the parent plant; mammals, which chew and destroy the seeds, are deterred.
Source: Tewksbury J. J. & Nabhan G. P., "Directed deterrence by capsaicin in chillies", Nature 412, 403 (2001);
Jordt S.-E. & Julius D., "Molecular basis for species-specific sensitivity to 'hot' chili peppers", Cell 108, 421 (2002).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M30", hook="WHY CAN BIRDS EAT\n*HOT CHILIES*?", hook_out=1.6, hook_y=250, bpm=110, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Why can birds eat the hottest chilies?", {"id": "q"}),
    ("pip", "They can't feel the burn!", {"id": "a"}),
    ("pip", "Then they carry the seeds far away.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.3, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "burn"), K.seg(tl, "a")[0] + 0.5), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.93, 0.80), (0.98, 0.84, 0.70), 0, H)


def back(ctx, t, tl):
    for i in range(10):
        x = (90 + i * 197) % 960 + 60; y = 300 + (i * 233) % 760
        ctx.arc(x, y, 10, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def meter(ctx, x, y, frac, who, k):
    if k < 0.03: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    K.thermo(ctx, 0, 0, 400, frac, RED, w=70)
    D.label(ctx, who, 0, 150, 62, INK, WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tb = WT.get(("a", "burn"), a0 + 0.5)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.35))
    peck = abs(math.sin(t * 7)) * 18 * (1 - kw)
    bx = lerp(610, 300, kw); cx = lerp(480, 300, kw)
    B.emoji(ctx, "🌶️", cx, 760 - 60 * kw, int(lerp(300, 170, kw)), rot=0.25, alpha=end * (1 - 0.6 * kw))
    B.emoji(ctx, "🐦", bx, 620 + peck - 60 * kw, 260, alpha=end)
    km = ease_out_back(prog(t, tb - 0.25, tb + 0.15)) * end * (1 - kw)
    meter(ctx, 190, 1060, 0.95, "YOU", km)
    meter(ctx, 890, 1060, 0.03, "BIRD", km)
    if km > 0.03:
        B.emoji(ctx, "🔥", 190, 560 + 6 * math.sin(t * 9), 150, k=km)
        K.big_number(ctx, "0", 890, 580, 130, km, fg=YELLOW, sub="BURN")
    if kw > 0.02:                                             # seeds fly far away and sprout
        for i, (x, y) in enumerate(((620, 560), (760, 760), (900, 600))):
            k = prog(t, w0 + 0.15 + i * 0.2, w0 + 0.75 + i * 0.2)
            if k <= 0: continue
            px = lerp(320, x, ease_out(k)); py = lerp(600, y, ease_out(k)) - 160 * math.sin(math.pi * k)
            ctx.arc(px, py, 12, 0, 6.2832); ctx.set_source_rgba(0.95, 0.85, 0.45, end); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, end); ctx.set_line_width(4); ctx.stroke()
            ks = ease_out_back(prog(t, w0 + 0.75 + i * 0.2, w0 + 1.05 + i * 0.2)) * end
            B.emoji(ctx, "🌱", x, y + 40, 120, k=ks)
        kl = ease_out_back(prog(t, w0 + 0.6, w0 + 0.95)) * end
        K.big_number(ctx, "FREE SEED DELIVERY", 540, 1060, 88, kl, fg=WHITE)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
