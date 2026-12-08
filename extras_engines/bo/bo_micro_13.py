"""BO-M13 (6-7 s micro, January 2027): why you can see your breath in winter.

Fact: exhaled air is close to body temperature (~35 C) and nearly saturated with water vapour.
When it mixes with cold air, the mixture is cooled below its dew point and the vapour condenses
into tiny droplets: a small cloud, made the same way real clouds are.
Source: e.g. Hoppe 1981; exhaled-breath temperature ~34-35 C, ~100% relative humidity
(standard respiratory physiology).
"""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M13", hook="WHY CAN I SEE\nMY *BREATH*?", hook_out=1.7, hook_y=250, bpm=104, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "Why can I see my breath in winter?", {"id": "q"}),
    ("pip", "Your breath is warm and full of water.", {"id": "a"}),
    ("pip", "Cold air turns it into a tiny cloud.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.2), ("why", "ding", -0.1)]
SHAKES = [("why", 0.5, 6)]
WT = {}
_RNG = random.Random(13)
DROPS = [(_RNG.uniform(-1, 1), _RNG.uniform(-1, 1), _RNG.uniform(0.5, 1.2)) for _ in range(70)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [K.seg(tl, "a")[0] + 0.3, WT.get(("why", "cloud"), K.seg(tl, "why")[1] - 0.4)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("shocked", "chin"), a_pose=("happy", "present"), w_pose=("shocked", "up"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.55, 0.70, 0.90), (0.86, 0.92, 1.0), 0, H)


def back(ctx, t, tl):
    for i in range(30):
        x = (i * 173.0 + 25 * math.sin(t + i)) % W
        y = (i * 97.0 + t * 70) % 1300
        ctx.arc(x, y, 4 + (i % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.65); ctx.fill()


def puff(ctx, x, y, R, t, k, cond):
    """Breath plume: clear warm vapour (cond=0) -> white droplet cloud (cond=1)."""
    ctx.new_path()
    for dx, dy, r in ((0, 0, 1.0), (0.55, -0.25, 0.8), (1.05, 0.05, 0.9), (0.5, 0.35, 0.7), (1.5, -0.2, 0.7)):
        ctx.new_sub_path(); ctx.arc(x + dx * R * k, y + dy * R * k, r * R * 0.55 * k, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.72, 0.50, 0.40 * (1 - cond)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.90 * cond); ctx.fill()
    for ux, uy, s in DROPS:                                       # droplets appear as it condenses
        if cond < 0.05:
            break
        ctx.arc(x + R * k * (0.75 + 0.85 * ux), y + R * k * 0.45 * uy, 5 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(0.55, 0.75, 1.0, 0.8 * cond); ctx.fill()
    if cond < 0.95:                                               # warm wavy lines while still invisible vapour
        for i in range(3):
            yy = y - 50 + i * 50
            ctx.move_to(x - 20, yy)
            for j in range(1, 9):
                ctx.line_to(x - 20 + j * 45 * k, yy + 10 * math.sin(j * 1.3 + t * 8 + i))
            ctx.set_source_rgba(1.0, 0.55, 0.30, 0.6 * (1 - cond)); ctx.set_line_width(6); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    fx, fy = 230, 660
    B.emoji(ctx, "🥶", fx, fy, 270, rot=0.05 * math.sin(t * 2), alpha=end)
    # breath plume grows out of the mouth
    grow = ease_out(prog(t, 0.1, a0 + 0.8))
    cond = ease(prog(t, w0 + 0.1, WT.get(("why", "cloud"), w1 - 0.4) + 0.1))
    puff(ctx, fx + 220, fy + 20, 230, t, (0.35 + 0.65 * grow) * end, cond)
    # two temperature tags: warm breath vs cold air
    kb = ease_out_back(prog(t, a0 + 0.1, a0 + 0.45)) * end
    if kb > 0.03:
        K.big_number(ctx, "35 °C", 330, 1060, 110, kb, fg=(1.0, 0.62, 0.35), sub="WARM, WET BREATH", rot=-0.04)
    kc = ease_out_back(prog(t, w0 - 0.05, w0 + 0.3)) * end
    if kc > 0.03:
        K.big_number(ctx, "0 °C", 790, 1060, 110, kc, fg=(0.55, 0.85, 1.0), sub="COLD AIR", rot=0.04)
    tc = WT.get(("why", "cloud"), w1 - 0.4)
    kk = ease_out_back(prog(t, tc - 0.05, tc + 0.3)) * end
    if kk > 0.03:
        ctx.save(); ctx.translate(560, 420); ctx.scale(kk, kk); ctx.rotate(-0.03)
        D.label(ctx, "A MINI CLOUD", 0, 0, 60, INK, WHITE)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
