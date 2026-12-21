"""BO-M41 (6-8 s micro, April 2027, BO-E42): the geography cone snail's pretty shell hides a venom harpoon.

Fact: cone snails fire a harpoon-like, venom-tipped modified tooth from an extendable proboscis. Of 139 reliably
documented human stings, 36 were fatal, almost all from Conus geographus. There is no antivenom; treatment is keeping
the victim alive until the venom wears off.
Sources: Kohn A. J., "Human injuries and fatalities due to venomous marine snails of the family Conidae",
Int. J. Clin. Pharmacol. Ther. 54, 524 (2016) (PubMed 27285461); Wikipedia "Conus geographus" (no antivenom).
New this episode: a harpoon shot (the dart flies out of the shell's narrow end at the reaching hand).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M41", hook="CAN THIS PRETTY\nSHELL *HURT* YOU?", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: the strangest belly"})
SCRIPT = [
    ("noodle", "Can this pretty shell hurt you?", {"id": "q"}),
    ("pip", "It can kill you!", {"id": "a"}),
    ("pip", "It fires a venom harpoon, and there's no antivenom.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", 0.1), ("a", "ding", 0.45), ("why", "pop", 0.0)]
SHAKES = [("a", 0.3, 10)]
WT = {}
CX, CY = 430, 830
CREAM, BROWN = (0.98, 0.92, 0.80), (0.55, 0.32, 0.18)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "kill"), a0 + 0.4), WT.get(("why", "harpoon"), w0 + 0.9), WT.get(("why", "antivenom"), w0 + 2.2)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("worried", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.55, 0.86, 0.98), (0.80, 0.94, 0.98), 0, 900)
    D.vgrad(ctx, (0.97, 0.90, 0.72), (0.93, 0.83, 0.62), 900, H)
    for i in range(6):                                          # light ripples on the water
        y = 120 + i * 130 + 10 * math.sin(t * 2 + i)
        ctx.move_to(60 + (i * 170) % 700, y); ctx.curve_to(120 + (i * 170) % 700, y - 14, 180 + (i * 170) % 700, y + 14, 240 + (i * 170) % 700, y)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()


def back(ctx, t, tl):
    pass


def cone(ctx, x, y, a, wob):
    """A geography cone lying on the sand: low spire on the left, wide shoulder, tapering to the right."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.08 + wob)
    ctx.move_to(-170, -120); ctx.curve_to(-60, -130, 150, -70, 250, -8)          # body outline
    ctx.curve_to(262, 0, 262, 6, 250, 12); ctx.curve_to(150, 60, -60, 120, -170, 112)
    ctx.curve_to(-200, 60, -200, -70, -170, -120); ctx.close_path()
    D.fill_stroke(ctx, CREAM, alpha=a)
    ctx.save()
    ctx.move_to(-170, -120); ctx.curve_to(-60, -130, 150, -70, 250, -8); ctx.curve_to(262, 0, 262, 6, 250, 12)
    ctx.curve_to(150, 60, -60, 120, -170, 112); ctx.curve_to(-200, 60, -200, -70, -170, -120); ctx.close_path(); ctx.clip()
    for row in range(-3, 4):                                    # tent markings: rows of brown triangles
        for col in range(-4, 9):
            px = col * 58 + (row % 2) * 29; py = row * 40
            ctx.move_to(px, py - 16); ctx.line_to(px + 22, py + 15); ctx.line_to(px - 22, py + 15); ctx.close_path()
            ctx.set_source_rgba(*BROWN, 0.9 * a); ctx.fill()
    for by in (-62, 30):                                        # two darker bands
        ctx.rectangle(-220, by, 500, 26); ctx.set_source_rgba(0.62, 0.30, 0.12, 0.45 * a); ctx.fill()
    ctx.save(); ctx.scale(1.0, 0.25); ctx.arc(10, -330, 170, 0, 6.2832); ctx.restore()     # glossy highlight
    ctx.set_source_rgba(1, 1, 1, 0.38 * a); ctx.fill()
    ctx.restore()
    ctx.move_to(-170, -120); ctx.curve_to(-200, -70, -200, 60, -170, 112)          # spire (left end)
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-172, -60); ctx.line_to(-235, -4); ctx.line_to(-172, 52)
    D.fill_stroke(ctx, CREAM, alpha=a)
    for i, r in enumerate((44, 30, 16)):                          # whorls of the spire
        ctx.arc(-196, -4, r, -1.2, 1.2); ctx.set_source_rgba(*BROWN, a); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tk = WT.get(("a", "kill"), a0 + 0.4); th = WT.get(("why", "harpoon"), w0 + 0.9)
    tav = WT.get(("why", "antivenom"), w0 + 2.2)
    hx = lerp(1010, 880, ease(prog(t, 0.0, tk - 0.1)))           # the hand reaches in, then jerks back
    hx += 120 * ease_out(prog(t, tk + 0.12, tk + 0.4))
    shot = prog(t, tk - 0.08, tk + 0.12)
    wob = 0.05 * math.sin(t * 2.5) + (0.08 * math.sin(t * 40) * (1 - prog(t, tk, tk + 0.4)) if t > tk else 0)
    cone(ctx, CX, CY, end, wob)
    tipx, tipy = CX + 258, CY - 20
    if shot > 0:                                                 # proboscis + venom dart
        hx_hit = 870
        ex = lerp(tipx, hx_hit - 40, ease_out(min(1, shot)))
        ey = lerp(tipy, 760, ease_out(min(1, shot)))
        ctx.move_to(tipx, tipy); ctx.line_to(ex, ey)
        ctx.set_source_rgba(0.95, 0.45, 0.55, end); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
        K.arrow(ctx, tipx, tipy, ex + 20, ey - 3, col=(0.35, 0.10, 0.45), lw=6, head=30, alpha=end)
        if shot >= 1:
            B.burst(ctx, hx_hit - 30, 760, t, tk + 0.12, RED, R=150, n=16, dur=0.6, seed=2)
    B.emoji(ctx, "✋", hx, 740 + 6 * math.sin(t * 3), 190, rot=-0.25, alpha=end)
    kk = ease_out_back(prog(t, tk + 0.05, tk + 0.35)) * end
    if kk > 0.03:
        D.label(ctx, "VENOM HARPOON", 640, 560, 50, WHITE, RED, alpha=min(1, kk))
    kd = ease_out_back(prog(t, th + 0.1, th + 0.4)) * end
    if kd > 0.03:
        D.label(ctx, "36 DEATHS ON RECORD", 540, 1010, 44, INK, WHITE, alpha=min(1, kd))
    ka = ease_out_back(prog(t, tav - 0.1, tav + 0.25)) * end
    if ka > 0.03:
        K.big_number(ctx, "NO ANTIVENOM", 560, 1150, 92, ka, fg=YELLOW, rot=-0.04)
        B.tick(ctx, 140, 1150, 1.2, ok=False, a=min(1, ka))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
