"""BO-M40 (6-8 s micro, April 2027, BO-E41): the iron in your blood was made inside stars that exploded.

Fact: iron forms by nuclear fusion in the cores of stars more than about eight times as massive as the Sun; when such
a star runs out of fuel its core collapses and a supernova blasts the iron into space. The cloud that made the Sun
and Earth was enriched by that material, and our red blood cells now use the iron to carry oxygen.
Source: ESA/XMM-Newton, "Supernovas blast iron into interstellar space" (ESA Multimedia, Feb 2025):
"Iron, a vital ingredient of our blood, was minted in massive stars."
New this episode: a dark-sky palette and a particle stream that carries Fe atoms from the supernova into a blood drop.
"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M40", hook="WHERE DID THE IRON\nIN YOUR *BLOOD*\nCOME FROM?", hook_out=1.6, hook_y=250, bpm=96, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: a shell that can kill"})
SCRIPT = [
    ("noodle", "Where did the iron in your blood come from?", {"id": "q"}),
    ("pip", "An exploding star!", {"id": "a"}),
    ("pip", "Giant stars forge iron, then blast it into space.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "riser", -0.9), ("a", "ding_hi", 0.25), ("why", "pop", 0.0)]
SHAKES = [("a", 0.35, 9)]
WT = {}
STAR = (300, 560)
DROP = (790, 790)
rnd = random.Random(41)
SKY = [(rnd.uniform(0, W), rnd.uniform(0, 1250), rnd.uniform(1.5, 4.0), rnd.uniform(0, 6.28)) for _ in range(90)]
PARTS = [(rnd.uniform(0, 1), rnd.uniform(-1, 1)) for _ in range(26)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "exploding"), a0 + 0.2), WT.get(("why", "blast"), w0 + 1.4)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.05, 0.06, 0.18), (0.20, 0.11, 0.33), 0, H)
    for (x, y, r, ph) in SKY:
        ctx.arc(x, y, r * (0.7 + 0.3 * math.sin(t * 3 + ph)), 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()


def back(ctx, t, tl):
    pass


def blood_drop(ctx, x, y, s, a, fill_k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -150); ctx.curve_to(40, -80, 110, -20, 110, 50); ctx.curve_to(110, 120, 60, 160, 0, 160)
    ctx.curve_to(-60, 160, -110, 120, -110, 50); ctx.curve_to(-110, -20, -40, -80, 0, -150); ctx.close_path()
    D.fill_stroke(ctx, (0.86, 0.12, 0.20), ink=WHITE, lw=8, alpha=a)
    ctx.arc(-45, 40, 22, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.45 * a); ctx.fill()
    if fill_k > 0.02:
        D.label(ctx, "Fe", 18, 70, int(64 * min(1, fill_k)) + 1, INK, YELLOW, alpha=a * min(1, fill_k))
    ctx.restore()


def star(ctx, x, y, t, a, boom):
    if boom < 0.02:                                            # a giant star, slowly pulsing
        K.glow(ctx, x, y, 230, col=(1.0, 0.75, 0.35), a=0.55 * a)
        ctx.arc(x, y, 105 * (1 + 0.04 * math.sin(t * 5)), 0, 6.2832)
        D.fill_stroke(ctx, (1.0, 0.70, 0.25), ink=(1.0, 0.95, 0.75), lw=8, alpha=a)
        D.label(ctx, "GIANT STAR", x, y + 170, 40, INK, WHITE, alpha=a)
        return
    for i, rr in enumerate((1.0, 0.7, 0.45)):                  # shock rings
        R = 60 + 420 * ease_out(min(1.0, boom * (1.1 - 0.25 * i)))
        ctx.arc(x, y, R * rr, 0, 6.2832); ctx.set_source_rgba(1.0, 0.85 - 0.2 * i, 0.5, (1 - min(1, boom)) * 0.9 * a)
        ctx.set_line_width(16 - 4 * i); ctx.stroke()
    K.glow(ctx, x, y, 320 * (1 - 0.5 * min(1, boom)), col=(1.0, 0.95, 0.8), a=(1 - 0.6 * min(1, boom)) * a)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    te = WT.get(("a", "exploding"), a0 + 0.2); tf = WT.get(("why", "forge"), w0 + 0.5)
    tb = WT.get(("why", "blast"), w0 + 1.3)
    boom = prog(t, te - 0.05, te + 1.2)
    star(ctx, *STAR, t, end, boom)
    if boom > 0.02:
        B.burst(ctx, *STAR, t, te - 0.05, (1.0, 0.8, 0.3), R=300, n=30, dur=1.2, seed=4)
    # Fe atoms ride a curved stream from the star into the drop
    sk = prog(t, te + 0.1, te + 3.2)
    if 0 < sk:
        (x0, y0), (x1, y1) = STAR, DROP
        for i, (ph, off) in enumerate(PARTS):
            u = (sk * 1.6 - ph * 0.6)
            if not (0 < u < 1):
                continue
            ue = ease(u)
            x = lerp(x0, x1, ue) + 160 * math.sin(math.pi * ue) * 0.6 + 30 * off
            y = lerp(y0, y1, ue) - 260 * math.sin(math.pi * ue) + 25 * off
            ctx.arc(x, y, 17, 0, 6.2832); D.fill_stroke(ctx, (1.0, 0.78, 0.30), lw=4, alpha=end)
    kf = ease_out_back(prog(t, tf - 0.1, tf + 0.3))
    fill_k = ease_out_back(prog(t, tb + 0.3, tb + 0.7))
    blood_drop(ctx, *DROP, 1.15 + 0.03 * math.sin(t * 4), end, fill_k)
    D.label(ctx, "YOUR BLOOD", DROP[0], DROP[1] + 230, 40, INK, WHITE, alpha=end)
    if kf > 0.03:
        D.label(ctx, "IRON = Fe", STAR[0], STAR[1] + 210, 44, INK, YELLOW, alpha=min(1, kf) * end)
    kb = ease_out_back(prog(t, tb + 0.5, tb + 0.85)) * end
    if kb > 0.03:
        K.big_number(ctx, "MADE IN A STAR", 540, 1170, 88, kb, fg=YELLOW, rot=-0.04)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
