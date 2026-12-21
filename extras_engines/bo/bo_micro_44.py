"""BO-M44 (6-8 s micro, April 2027, BO-E45): thirsty plants click, too high-pitched for us to hear.

Fact: tomato and tobacco plants under drought give off airborne ultrasonic clicks, mostly at 40-80 kHz. Dehydrated
tomato plants made about 35 clicks an hour (cut ones about 25), healthy plants fewer than one. Human hearing tops out
near 20 kHz, so we cannot hear them; microphones about 10 cm away recorded them.
Source: Khait I. et al., "Sounds emitted by plants under stress are airborne and informative", Cell 186, 1328 (2023);
Smithsonian Magazine, "Plants make noises when stressed, study finds" (Mar 2023).
New this episode: a frequency ladder (human band vs plant band) next to the plant.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M44", hook="DO THIRSTY PLANTS\nMAKE *NOISE?*", hook_out=1.6, hook_y=250, bpm=102, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: the best hunter"})
SCRIPT = [
    ("noodle", "Do thirsty plants make noise?", {"id": "q"}),
    ("pip", "Yes, they click!", {"id": "a"}),
    ("pip", "About thirty-five clicks an hour, too high for us to hear.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", 0.35), ("a", "pop", 0.6), ("why", "ding", 0.1)]
SHAKES = []
WT = {}
POT = (400, 990)
LX, LY0, LY1 = 860, 1060, 660                            # ladder x, 0 kHz y, 100 kHz y
LEAF = (0.45, 0.62, 0.28)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "click"), a0 + 0.4), WT.get(("why", "high"), w0 + 1.9)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("neutral", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.00, 0.95, 0.72), (1.00, 0.84, 0.60), 0, H)


def back(ctx, t, tl):
    pass


def kfy(k):
    return lerp(LY0, LY1, k / 100.0)


def plant(ctx, t, a):
    px, py = POT
    sway = 0.03 * math.sin(t * 1.6)
    ctx.save(); ctx.translate(px, py - 120); ctx.rotate(sway)
    ctx.move_to(0, 0); ctx.curve_to(10, -160, 60, -300, 150, -330)               # drooping main stem
    ctx.set_source_rgba(*LEAF, a); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
    for (x, y, ang) in ((8, -90, 2.6), (24, -170, 0.6), (60, -250, 2.4), (110, -305, 0.9), (150, -330, 1.7)):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
        ctx.move_to(0, 0); ctx.curve_to(40, -30, 95, -10, 110, 30); ctx.curve_to(70, 30, 30, 20, 0, 0)   # limp leaf
        D.fill_stroke(ctx, (0.62, 0.70, 0.34), lw=5, alpha=a); ctx.restore()
    for (x, y) in ((150, -290), (128, -270)):
        ctx.arc(x, y, 24, 0, 6.2832); D.fill_stroke(ctx, (0.92, 0.30, 0.22), lw=5, alpha=a)
    ctx.restore()
    ctx.move_to(px - 120, py - 140); ctx.line_to(px + 120, py - 140); ctx.line_to(px + 90, py + 40); ctx.line_to(px - 90, py + 40)
    ctx.close_path(); D.fill_stroke(ctx, (0.85, 0.47, 0.30), alpha=a)                 # terracotta pot
    D.rrect(ctx, px - 135, py - 170, 270, 44, 12); D.fill_stroke(ctx, (0.80, 0.42, 0.26), alpha=a)
    for i in range(4):                                                               # cracked dry soil
        x = px - 90 + i * 60
        ctx.move_to(x, py - 170); ctx.line_to(x + 12, py - 152); ctx.line_to(x + 4, py - 136)
        ctx.set_source_rgba(*INK, 0.5 * a); ctx.set_line_width(3); ctx.stroke()


def ladder(ctx, k, t, a):
    o = min(1, k) * a
    D.rrect(ctx, LX - 46, LY1 - 20, 92, LY0 - LY1 + 40, 46); D.fill_stroke(ctx, WHITE, alpha=o)
    for (lo, hi, col) in ((0, 20, (0.35, 0.75, 0.45)), (40, 80, (0.98, 0.55, 0.20))):
        D.rrect(ctx, LX - 30, kfy(hi), 60, kfy(lo) - kfy(hi), 22); ctx.set_source_rgba(*col, o); ctx.fill()
    for v in (0, 20, 40, 60, 80, 100):
        D.text(ctx, f"{v}", LX - 62, kfy(v), 30, INK, alpha=o, align="right")
    D.text(ctx, "kHz", LX, LY1 - 60, 34, INK, alpha=o)
    D.label(ctx, "YOU", LX + 112, kfy(10), 30, INK, WHITE, alpha=o)
    D.label(ctx, "PLANT", LX + 120, kfy(60), 30, INK, WHITE, alpha=o)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tc = WT.get(("a", "click"), a0 + 0.4); tn = WT.get(("why", "thirty"), w0 + 0.2)
    th = WT.get(("why", "high"), w0 + 1.9)
    B.emoji(ctx, "☀️", 170, 500, 170, rot=0.05 * math.sin(t), alpha=end)
    plant(ctx, t, end)
    if t > tc - 0.05:                                         # ultrasonic clicks ripple out of the stem
        for i in range(4):
            u = ((t - tc) * 1.3 + i * 0.25) % 1.0
            R = 40 + 180 * u
            ctx.arc(POT[0] + 80, POT[1] - 330, R, -1.2, 0.6)
            ctx.set_source_rgba(0.95, 0.45, 0.15, (1 - u) * end); ctx.set_line_width(8); ctx.stroke()
        kc = ease_out_back(prog(t, tc - 0.05, tc + 0.25)) * end
        if kc > 0.03:
            D.label(ctx, "CLICK!", 660, 470 + 8 * math.sin(t * 9), 50, WHITE, (0.95, 0.45, 0.15), alpha=min(1, kc))
    kl = ease_out_back(prog(t, th - 0.2, th + 0.2)) * end
    if kl > 0.03:
        ladder(ctx, kl, t, end)
        B.emoji(ctx, "👂", LX - 130, kfy(10) - 6, 80, k=min(1, kl), alpha=end)
    kn = ease_out_back(prog(t, tn - 0.1, tn + 0.25)) * end
    if kn > 0.03:
        K.big_number(ctx, "35 CLICKS AN HOUR", 520, 1150, 80, kn, fg=YELLOW, rot=-0.04)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
