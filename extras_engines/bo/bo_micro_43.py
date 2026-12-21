"""BO-M43 (6-8 s micro, April 2027, BO-E44): a saltwater crocodile bites with the weight of a car.

Fact: the strongest bite force ever measured in a living animal is 16,460 N (3,700 lbf), from a 4.6 m saltwater
crocodile (Crocodylus porosus). The mass whose weight equals that force is m = F/g = 16,460 N / 9.81 m/s^2, about
1,680 kg: a family car.
Source: Erickson G. M. et al., "Insights into the ecology and evolutionary success of crocodilians revealed through
bite-force and tooth-pressure experimentation", PLoS ONE 7, e31781 (2012); National Geographic (Mar 2012).
New this episode: the jaw snaps shut, then a car drops onto it, and the equation turns the force into a mass.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M43", hook="HOW HARD CAN A\n*CROCODILE* BITE?", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: what thirsty plants do"})
SCRIPT = [
    ("noodle", "How hard can a crocodile bite?", {"id": "q"}),
    ("pip", "Like a car pressing down!", {"id": "a"}),
    ("pip", "Over sixteen thousand newtons. A whole car!", {"id": "why"}),
]
EQS = {"m": r"$m=\dfrac{F}{g}=\dfrac{16{,}460\ \mathrm{N}}{9.81\ \mathrm{m/s^2}}\approx 1{,}680\ \mathrm{kg}$"}
SFX = [("q", "pop", -0.22), ("a", "pop", 0.0), ("a", "ding", 0.55), ("why", "ding_hi", 0.2)]
SHAKES = []
WT = {}
GREEN, GREEN_D = (0.38, 0.58, 0.30), (0.26, 0.42, 0.20)
HX, HY = 300, 780                                        # jaw hinge


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "car"), a0 + 0.5), WT.get(("why", "sixteen"), w0 + 0.3)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.84, 0.88, 0.66), (0.66, 0.74, 0.50), 0, H)
    for i in range(5):
        y = 960 + i * 22
        ctx.move_to(0, y); ctx.curve_to(300, y - 12 + 6 * math.sin(t * 2 + i), 700, y + 12, W, y)
        ctx.set_source_rgba(0.35, 0.50, 0.40, 0.25); ctx.set_line_width(5); ctx.stroke()


def back(ctx, t, tl):
    pass


def jaw(ctx, ang, upper, a):
    ctx.save(); ctx.translate(HX, HY); ctx.rotate(ang)
    sgn = -1 if upper else 1
    ctx.move_to(-40, 0); ctx.line_to(560, 0)
    ctx.curve_to(600, 0, 610, sgn * 45, 570, sgn * 70); ctx.line_to(-40, sgn * 110); ctx.close_path()
    D.fill_stroke(ctx, GREEN if upper else GREEN_D, alpha=a)
    for i in range(11):                                   # teeth along the jaw edge
        x = 20 + i * 50
        ctx.move_to(x, 0); ctx.line_to(x + 14, -sgn * 30); ctx.line_to(x + 28, 0); ctx.close_path()
        D.fill_stroke(ctx, WHITE, lw=4, alpha=a)
    if upper:
        ctx.save(); ctx.scale(1.0, 0.75); ctx.arc(60, -120, 42, 0, 6.2832); ctx.restore()      # eye bump
        D.fill_stroke(ctx, GREEN, alpha=a)
        ctx.arc(66, -92, 16, 0, 6.2832); ctx.set_source_rgba(0.95, 0.80, 0.20, a); ctx.fill()
        ctx.rectangle(62, -106, 8, 28); ctx.set_source_rgba(*INK, a); ctx.fill()
        for i in range(6):                                # scutes
            ctx.arc(170 + i * 62, -52, 12, 0, 6.2832); ctx.set_source_rgba(*GREEN_D, a); ctx.fill()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tsnap = a0 + 0.02; tc = WT.get(("a", "car"), a0 + 0.5); ts = WT.get(("why", "sixteen"), w0 + 0.3)
    open_k = 1 - ease(prog(t, tsnap - 0.08, tsnap + 0.06))      # wide open, then SNAP shut
    breathe = 0.03 * math.sin(t * 2.5)
    up = -(0.42 + breathe) * open_k; lo = (0.16 + breathe * 0.5) * open_k
    car_y = lerp(-200, 570, ease_out(prog(t, tc - 0.25, tc + 0.05)))
    land = prog(t, tc + 0.05, tc + 0.35)
    sq = 1 - 0.06 * math.sin(math.pi * land) if 0 < land < 1 else 1.0
    ctx.save(); ctx.translate(0, HY); ctx.scale(1, sq); ctx.translate(0, -HY)
    jaw(ctx, lo, False, end)
    jaw(ctx, up, True, end)
    ctx.restore()
    if open_k < 0.5 and t < tsnap + 0.5:
        D.label(ctx, "SNAP!", 760, 600, 60, WHITE, RED, alpha=end * (1 - prog(t, tsnap + 0.3, tsnap + 0.5)))
    if t > tc - 0.25:
        B.emoji(ctx, "🚗", 600, car_y, 230, alpha=end)
        if land > 0:
            B.burst(ctx, 600, 690, t, tc + 0.05, (1.0, 0.9, 0.5), R=200, n=16, dur=0.6, seed=7)
        kk = ease_out_back(prog(t, tc + 0.1, tc + 0.4)) * end
        if kk > 0.03:
            D.label(ctx, "1,680 kg", 850, 470, 52, INK, YELLOW, alpha=min(1, kk))
    if t > ts - 0.1:
        B.eq_card(ctx, t, ts - 0.1, tl.duration + 5, B.EQ["m"], cy=1090, maxw=760)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
