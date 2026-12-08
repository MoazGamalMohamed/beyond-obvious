"""BO-M15 (6-7 s micro, January 2027): what colour the Sun really is.

Fact: sunlight is a mix of all visible colours that our eyes see as white; seen from space the Sun
is white. Through the air, molecules scatter short (blue) wavelengths out of the direct beam
(Rayleigh scattering), so the Sun seen from the ground looks yellowish, and orange-red at sunset.
Source: NASA (e.g. "What color is the Sun?", NASA Space Place / ISS crew photographs);
Rayleigh scattering ~ 1/wavelength^4.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M15", hook="WHAT COLOUR IS\nTHE *SUN*?", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "What colour is the Sun, really?", {"id": "q"}),
    ("pip", "From space, it's white.", {"id": "a"}),
    ("pip", "Air scatters the blue away, so it looks yellow.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.15), ("why", "whoosh", -0.25)]
SHAKES = [("a", 0.4, 7)]
WT = {}
SPEC = [(0.93, 0.20, 0.22), (1.0, 0.55, 0.12), (1.0, 0.88, 0.15), (0.25, 0.78, 0.35), (0.20, 0.55, 0.95), (0.45, 0.30, 0.85)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "white"), K.seg(tl, "a")[1] - 0.3), K.seg(tl, "why")[0] + 0.4]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "chin"), w_pose=("happy", "present"))


def _space_k(t, tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return ease(prog(t, a0 - 0.1, a0 + 0.35)) * (1 - ease(prog(t, w0 - 0.05, w0 + 0.35)))


def background(ctx, t, tl):
    s = _space_k(t, tl)
    top = tuple(lerp(c0, c1, s) for c0, c1 in zip((0.35, 0.62, 0.95), (0.03, 0.03, 0.10)))
    bot = tuple(lerp(c0, c1, s) for c0, c1 in zip((0.80, 0.90, 1.00), (0.10, 0.08, 0.22)))
    D.vgrad(ctx, top, bot, 0, H)


def back(ctx, t, tl):
    s = _space_k(t, tl)
    if s > 0.02:
        for i in range(90):
            x = (i * 137.5) % W; y = (i * 263.1) % 1300
            ctx.arc(x, y, 2 + (i % 3), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, s * (0.5 + 0.5 * math.sin(t * 2 + i))); ctx.fill()


def sun(ctx, x, y, R, col, alpha):
    K.glow(ctx, x, y, R * 2.3, col=col, a=0.55 * alpha)
    ctx.arc(x, y, R, 0, 2 * math.pi); ctx.set_source_rgba(*col, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.25 * alpha); ctx.set_line_width(6); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    s = _space_k(t, tl)
    col = tuple(lerp(c0, c1, s) for c0, c1 in zip((1.0, 0.86, 0.30), (1.0, 1.0, 1.0)))
    sun(ctx, 540, 640, 165, col, end)
    # every colour of the rainbow radiates together = white light
    if s > 0.02:
        for i in range(12):
            ang = i * math.pi / 6 + t * 0.4
            c = SPEC[i % 6]
            ctx.move_to(540 + 195 * math.cos(ang), 640 + 195 * math.sin(ang))
            ctx.line_to(540 + (195 + 120 * s) * math.cos(ang), 640 + (195 + 120 * s) * math.sin(ang))
            ctx.set_source_rgba(*c, 0.95 * s * end); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    tw = WT.get(("a", "white"), a1 - 0.3)
    k = ease_out_back(prog(t, tw - 0.15, tw + 0.25)) * (1 - ease(prog(t, w0 - 0.05, w0 + 0.2))) * end
    if k > 0.03:
        K.big_number(ctx, "WHITE", 540, 1040, 140, k, fg=WHITE, sub="SEEN FROM SPACE")
    # air layer: blue scattered sideways out of the beam
    if t >= w0 - 0.1:
        ka = ease(prog(t, w0 - 0.1, w0 + 0.3)) * end
        D.rrect(ctx, 60, 900, 960, 180, 40); ctx.set_source_rgba(0.62, 0.84, 1.0, 0.75 * ka); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.8 * ka); ctx.set_line_width(6); ctx.stroke()
        D.text(ctx, "AIR", 150, 990, 56, WHITE, INK, sw=8, alpha=ka)
        for i in range(5):
            ph = ((t - w0) * 1.4 + i / 5.0) % 1.0
            x0 = 300 + i * 140
            K.arrow(ctx, x0, 990, x0 + 90 * math.cos(i) * ph + 40, 990 - 70 * ph * (1 if i % 2 else -1),
                    col=(0.15, 0.40, 0.95), lw=11, head=26, alpha=ka * (1 - ph))
        kk = ease_out_back(prog(t, w0 + 0.4, w0 + 0.75)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 1170); ctx.scale(kk, kk); ctx.rotate(-0.03)
            D.label(ctx, "BLUE SCATTERED = YELLOW SUN", 0, 0, 46, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
