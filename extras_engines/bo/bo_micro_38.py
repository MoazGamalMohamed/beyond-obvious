"""BO-M38 (6-8 s micro, April 2027, BO-E39): the axolotl regrows parts of its brain, heart and spinal cord.

Fact: the axolotl (Ambystoma mexicanum) can regrow a lost leg, a piece of its heart, parts of its spinal cord and
even sections of its brain, without scarring.
Source: Marine Biological Laboratory, "The axolotl can regrow a lost leg, a piece of its heart, parts of its
spinal cord, and even sections of its brain, with no scarring" (mbl.edu); Amamoto R. et al., eLife 5, e13998 (2016).
New this episode: a regrowth reveal (missing parts drawn as dashed ghosts that fill in on the word).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M38", hook="WHICH ANIMAL CAN\nREGROW PART OF\nITS *BRAIN?*", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: a very crowded spoon"})
SCRIPT = [
    ("noodle", "Can an animal regrow part of its brain?", {"id": "q"}),
    ("pip", "The axolotl can!", {"id": "a"}),
    ("pip", "Legs, heart and spinal cord too, with no scar.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding", -0.05), ("why", "pop", 0.0)]
SHAKES = [("a", 0.25, 6)]
WT = {}
PINK, DEEP = (1.0, 0.74, 0.82), (0.86, 0.33, 0.50)
AX, AY, S = 490, 720, 1.25


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "axolotl"), a0 + 0.3), WT.get(("why", "legs"), w0 + 0.1), WT.get(("why", "scar"), w0 + 2.0)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.70, 0.92, 0.90), (0.86, 0.97, 0.95), 0, H)
    for i in range(7):                                       # pond bubbles drifting up
        x = 120 + i * 140 + 30 * math.sin(i * 1.7); y = (1200 - (t * 90 + i * 170) % 1000)
        ctx.arc(x, y, 10 + (i % 3) * 5, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(4); ctx.stroke()


def back(ctx, t, tl):
    pass


def _ghost(ctx, a):
    ctx.set_source_rgba(*INK, 0.55 * a); ctx.set_line_width(6); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])


def axolotl(ctx, t, a, leg_k, brain_k):
    """Side-on cartoon axolotl: big head, six feathery gills, tail fin, four legs (front one regrows)."""
    ctx.save(); ctx.translate(AX, AY + 6 * math.sin(t * 2.2)); ctx.scale(S, S)
    sway = 0.12 * math.sin(t * 3)
    ctx.move_to(150, -10)                                     # tail with fin
    ctx.curve_to(260, -40 + 30 * sway, 330, -10, 380, 20 + 40 * sway)
    ctx.curve_to(320, 50, 250, 60, 150, 50); ctx.close_path(); D.fill_stroke(ctx, PINK, alpha=a)
    for lx, ly, k in ((-40, 60, leg_k), (110, 50, 1.0)):     # legs (front leg = the one that regrows)
        if k < 0.02:
            ctx.move_to(lx - 14, ly); ctx.line_to(lx - 28, ly + 70); ctx.line_to(lx + 18, ly + 70); ctx.line_to(lx + 14, ly)
            _ghost(ctx, a); continue
        ctx.save(); ctx.translate(lx, ly); ctx.scale(1, k)
        D.rrect(ctx, -16, -6, 32, 70, 14); D.fill_stroke(ctx, PINK, alpha=a)
        for fx in (-16, 0, 16):
            ctx.arc(fx, 68, 9, 0, 6.2832); D.fill_stroke(ctx, PINK, lw=5, alpha=a)
        ctx.restore()
    ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(40, 10, 160, 0, 6.2832); ctx.restore()   # body
    D.fill_stroke(ctx, PINK, alpha=a)
    for gx, gy, ang in ((-200, -80, -2.3), (-175, -110, -1.9), (-140, -120, -1.5)):   # gills (back side)
        _gill(ctx, gx, gy, ang, t, a)
    ctx.save(); ctx.scale(1.08, 0.86); ctx.arc(-170, -10, 120, 0, 6.2832); ctx.restore()  # head
    D.fill_stroke(ctx, PINK, alpha=a)
    ctx.arc(-230, -40, 15, 0, 6.2832); ctx.set_source_rgba(*INK, a); ctx.fill()           # eye + smile
    ctx.arc(-226, -45, 5, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.arc(-250, 20, 34, 0.3, 1.4); ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.stroke()
    for gx, gy, ang in ((-120, -95, -1.2), (-95, -70, -0.8), (-80, -35, -0.45)):           # gills (front side)
        _gill(ctx, gx, gy, ang, t, a)
    # brain: dashed ghost until the word, then it fills in and glows
    ctx.save(); ctx.translate(-160, -55); ctx.scale(1.0, 0.7)
    ctx.arc(0, 0, 46, 0, 6.2832); ctx.restore()
    if brain_k < 0.02:
        _ghost(ctx, a)
    else:
        ctx.set_source_rgba(1.0, 0.55, 0.70, a * brain_k); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, a * brain_k); ctx.set_line_width(5); ctx.stroke()
        for i in range(3):
            ctx.move_to(-190 + i * 22, -62); ctx.curve_to(-180 + i * 22, -40, -170 + i * 22, -70, -165 + i * 22, -48)
            ctx.set_source_rgba(*INK, a * brain_k); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def _gill(ctx, x, y, ang, t, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang + 0.08 * math.sin(t * 4 + x))
    ctx.move_to(0, 0); ctx.line_to(95, 0); ctx.set_source_rgba(*DEEP, a); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    for i in range(5):
        fx = 25 + i * 16
        for sd in (-1, 1):
            ctx.move_to(fx, 0); ctx.line_to(fx + 10, sd * 22)
            ctx.set_source_rgba(*DEEP, a); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


CHIPS = [("why", "legs", "LEGS", 200, 1010), ("why", "heart", "HEART", 450, 1010), ("why", "spinal", "SPINAL CORD", 790, 1010)]


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tb = WT.get(("a", "axolotl"), a0 + 0.3); tl_ = WT.get(("why", "legs"), w0 + 0.1)
    ts = WT.get(("why", "scar"), w1 - 0.3)
    brain_k = ease_out_back(prog(t, tb - 0.05, tb + 0.3)); leg_k = ease_out_back(prog(t, tl_ - 0.05, tl_ + 0.35))
    if brain_k > 0.05:
        K.glow(ctx, AX - 160 * S, AY - 55 * S, 170 * brain_k, col=(1.0, 0.9, 0.5), a=0.55 * end)
    axolotl(ctx, t, end, leg_k, brain_k)
    if brain_k > 0.05:
        D.label(ctx, "BRAIN", AX - 160 * S, AY - 250 * S, 56, INK, YELLOW, alpha=min(1, brain_k) * end)
    if 0.05 < leg_k < 1.2:
        D.sparks(ctx, AX - 40 * S, AY + 100 * S, t, tl_, dur=0.6, n=12, s=1.0)
    for lid, w, txt, x, y in CHIPS:
        tw = WT.get((lid, w), w0 + 0.5)
        k = ease_out_back(prog(t, tw - 0.05, tw + 0.3)) * end
        if k > 0.03:
            D.label(ctx, txt, x, y, 54, INK, WHITE, alpha=min(1, k))
            B.tick(ctx, x, y - 78, 0.85 * min(1, k), ok=True, a=min(1, k))
    ks = ease_out_back(prog(t, ts - 0.1, ts + 0.25)) * end
    if ks > 0.03:
        K.big_number(ctx, "NO SCAR", 540, 1150, 104, ks, fg=YELLOW, rot=-0.05)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
