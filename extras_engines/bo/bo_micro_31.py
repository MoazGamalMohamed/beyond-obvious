"""BO-M31 (6-7 s micro, March 2027): rats laugh when they're tickled, but too high for us to hear.

Fact: tickled rats make ultrasonic "laughter" chirps at about 50 kHz, seek out the hand that tickles them,
and play-bite. Human hearing tops out at about 20 kHz, so the chirps are inaudible to us without a bat detector.
Source: Panksepp J. & Burgdorf J., "'Laughing' rats and the evolutionary antecedents of human joy?",
Physiology & Behavior 79, 533 (2003); Ishiyama S. & Brecht M., "Neural correlates of ticklishness in the rat
somatosensory cortex", Science 354, 757 (2016).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M31", hook="DO RATS\n*LAUGH*?", hook_out=1.6, hook_y=250, bpm=112, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Do rats laugh when you tickle them?", {"id": "q"}),
    ("pip", "Yes! They chirp with joy.", {"id": "a"}),
    ("pip", "But it's too high-pitched for us to hear.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.2, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "chirp"), K.seg(tl, "a")[0] + 0.4), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("happy", "up"), w_pose=("shocked", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.88, 0.95, 0.90), (0.76, 0.88, 0.82), 0, H)


def back(ctx, t, tl):
    pass


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tc = WT.get(("a", "chirp"), a0 + 0.4)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.35))
    rx = lerp(540, 330, kw); wig = math.sin(t * 16) * 0.08 * (1 if t > K.seg(tl, "q")[0] + 0.6 else 0)
    B.emoji(ctx, "🐀", rx, 720, int(lerp(330, 250, kw)), rot=wig, alpha=end)
    tick = math.sin(t * 14) * 22 * (1 - kw)
    B.emoji(ctx, "🤚", rx + 170 + tick, 600, int(lerp(170, 120, kw)), rot=-0.5, alpha=end * (1 - kw))
    kc = ease_out_back(prog(t, tc - 0.15, tc + 0.2)) * end
    if kc > 0.03:                                             # joyful chirps (hidden on the pitch scale)
        for i in range(3):
            ph = (t * 1.6 + i / 3) % 1.0
            ctx.arc(rx - 60, 620, 60 + 140 * ph, math.radians(200), math.radians(260))
            ctx.set_source_rgba(*TEAL, kc * (1 - ph)); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
        if kw < 0.5:
            K.big_number(ctx, "CHIRP CHIRP!", 540, 1060, 104, kc * (1 - kw * 2), fg=YELLOW)
    if kw > 0.02:                                             # the pitch scale: 0 to 60 kHz
        x0, yb, yt = 720, 1150, 480
        ka = kw * end
        ctx.save()
        D.rrect(ctx, x0 - 40, yt, 80, yb - yt, 40); ctx.set_source_rgba(1, 1, 1, 0.9 * ka); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, ka); ctx.set_line_width(7); ctx.stroke()
        y20 = yb - (yb - yt) * 20 / 60; y50 = yb - (yb - yt) * 50 / 60
        D.rrect(ctx, x0 - 32, y20, 64, yb - y20 - 8, 32); ctx.set_source_rgba(*TEAL, ka); ctx.fill()
        D.label(ctx, "YOU HEAR: 20 kHz", x0 + 10, y20 + 4, 40, INK, WHITE, alpha=ka)
        km = ease_out_back(prog(t, w0 + 0.5, w0 + 0.85)) * end
        ctx.restore()
        if km > 0.03:
            ctx.save(); ctx.translate(x0, y50); ctx.scale(km, km)
            ctx.arc(0, 0, 30, 0, 6.2832); ctx.set_source_rgba(*RED, 1); ctx.fill()
            ctx.restore()
            K.big_number(ctx, "50 kHz", x0 - 20, y50 - 70, 100, km, fg=YELLOW, sub="RAT LAUGH")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
