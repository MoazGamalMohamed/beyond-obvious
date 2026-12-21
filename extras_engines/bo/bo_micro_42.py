"""BO-M42 (6-8 s micro, April 2027, BO-E43): the platypus has no stomach.

Fact: the platypus has no true stomach: its gullet (oesophagus) connects directly to its intestine, with no acid- and
enzyme-secreting sac in between. The genes for the stomach's acid pump and pepsin digestion were lost in its ancestors.
Sources: Ordonez G. R. et al., Genome Research 18, 1335 (2008); Castro L. F. C. et al., Proc. R. Soc. B 281,
20132669 (2014), "Recurrent gene loss correlates with the evolution of stomach phenotypes"; National Geographic,
"How the platypus and a quarter of fishes lost their stomachs" ("its gullet connects directly to its intestines").
New this episode: an x-ray window cut into the animal, with a food pellet travelling the real path.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M42", hook="WHERE IS THE\nPLATYPUS'S *STOMACH?*", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: the strongest bite"})
SCRIPT = [
    ("noodle", "Where does a platypus keep its stomach?", {"id": "q"}),
    ("pip", "It doesn't have one!", {"id": "a"}),
    ("pip", "Food goes straight from its throat to its gut.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding", 0.2), ("why", "whoosh", 0.3)]
SHAKES = [("a", 0.25, 6)]
WT = {}
PX, PY = 560, 770
FUR, FUR_D, BILL = (0.55, 0.38, 0.24), (0.40, 0.27, 0.16), (0.24, 0.26, 0.30)
XR = (600, 760, 175)                                       # x-ray window centre + radius (screen coords)
# food path inside the window: in from the throat (left), straight along, into the coiled gut (right)
PATH = [(-175, -20), (-110, -20), (-40, -18), (20, -10), (60, 10), (95, 40), (70, 70), (30, 60), (40, 30), (80, 30), (105, 60)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "have"), a0 + 0.4), WT.get(("why", "straight"), w0 + 0.4)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.87, 0.83, 0.98), (0.96, 0.93, 1.00), 0, H)
    ctx.move_to(0, 1000); ctx.curve_to(300, 960, 700, 1040, W, 990); ctx.line_to(W, 1060); ctx.line_to(0, 1060); ctx.close_path()
    ctx.set_source_rgba(0.62, 0.55, 0.85, 0.35); ctx.fill()


def back(ctx, t, tl):
    pass


def platypus(ctx, t, a):
    ctx.save(); ctx.translate(PX, PY + 5 * math.sin(t * 2.4))
    ctx.save(); ctx.translate(250, 20); ctx.rotate(0.06 * math.sin(t * 3))          # beaver tail
    ctx.save(); ctx.scale(1.0, 0.55); ctx.arc(70, 0, 110, 0, 6.2832); ctx.restore()
    D.fill_stroke(ctx, FUR_D, alpha=a)
    for i in range(-2, 3):
        ctx.move_to(10, i * 18); ctx.line_to(150, i * 14); ctx.set_source_rgba(*INK, 0.35 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    for fx in (-120, 150):                                    # webbed feet
        ctx.move_to(fx - 40, 95); ctx.line_to(fx + 40, 95); ctx.line_to(fx + 55, 140); ctx.line_to(fx - 55, 140); ctx.close_path()
        D.fill_stroke(ctx, FUR_D, alpha=a)
    ctx.save(); ctx.scale(1.0, 0.5); ctx.arc(0, 0, 270, 0, 6.2832); ctx.restore()  # body
    D.fill_stroke(ctx, FUR, alpha=a)
    D.rrect(ctx, -420, -40, 170, 74, 37); D.fill_stroke(ctx, BILL, alpha=a)          # duck bill
    ctx.arc(-395, -14, 6, 0, 6.2832); ctx.arc(-370, -14, 6, 0, 6.2832); ctx.set_source_rgba(0.6, 0.62, 0.66, a); ctx.fill()
    ctx.arc(-215, -45, 13, 0, 6.2832); ctx.set_source_rgba(*INK, a); ctx.fill()     # eye
    ctx.arc(-211, -49, 4, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.restore()


def xray(ctx, t, tl, k, a, ta, tf):
    cx, cy, R = XR; R *= k
    ctx.save(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.clip()
    ctx.arc(cx, cy, R, 0, 6.2832); ctx.set_source_rgba(0.10, 0.18, 0.35, 0.96 * a); ctx.fill()
    for i in range(0, 12):                                    # x-ray scan lines
        y = cy - R + ((t * 160 + i * 34) % (2 * R))
        ctx.rectangle(cx - R, y, 2 * R, 3); ctx.set_source_rgba(0.6, 0.9, 1.0, 0.10 * a); ctx.fill()
    ctx.move_to(cx + PATH[0][0], cy + PATH[0][1])             # the food tube + coiled gut
    for (x, y) in PATH[1:]:
        ctx.line_to(cx + x, cy + y)
    ctx.set_source_rgba(0.75, 0.95, 1.0, a); ctx.set_line_width(22); ctx.set_line_join(1); ctx.set_line_cap(1); ctx.stroke()
    ctx.save(); ctx.translate(cx - 30, cy - 70); ctx.scale(1.0, 0.7); ctx.arc(0, 0, 58, 0, 6.2832); ctx.restore()  # missing stomach
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(5); ctx.set_dash([12, 9]); ctx.stroke(); ctx.set_dash([])
    if t < ta:
        D.text(ctx, "?", cx - 30, cy - 70, 64, WHITE, alpha=a)
    else:
        kx = ease_out_back(prog(t, ta, ta + 0.3))
        ctx.save(); ctx.translate(cx - 30, cy - 70); ctx.scale(kx, kx)
        for s in (1, -1):
            ctx.move_to(-38, -30 * s); ctx.line_to(38, 30 * s)
        ctx.set_source_rgba(*RED, a); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke(); ctx.restore()
    u = prog(t, tf, tf + 1.3)                                  # food pellet travels the path
    if 0 < u < 1:
        segs = len(PATH) - 1; f = u * segs; i = min(segs - 1, int(f)); r = f - i
        x = lerp(PATH[i][0], PATH[i + 1][0], r); y = lerp(PATH[i][1], PATH[i + 1][1], r)
        ctx.arc(cx + x, cy + y, 16, 0, 6.2832); D.fill_stroke(ctx, YELLOW, lw=4, alpha=a)
    ctx.restore()
    ctx.arc(cx, cy, R, 0, 6.2832); ctx.set_source_rgba(*WHITE, a); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(cx, cy, R + 8, 0, 6.2832); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ta = WT.get(("a", "have"), a0 + 0.4); tf = WT.get(("why", "straight"), w0 + 0.4)
    platypus(ctx, t, end)
    kx = ease_out_back(prog(t, 0.0, 0.01)) if t > 0 else 1.0
    xray(ctx, t, tl, max(0.0, min(1.0, kx)), end, ta, tf)
    kl = ease_out_back(prog(t, ta + 0.1, ta + 0.4)) * end
    if kl > 0.03:
        D.label(ctx, "NO STOMACH", 600, 545, 54, WHITE, RED, alpha=min(1, kl))
    kg = ease_out_back(prog(t, tf + 0.9, tf + 1.2)) * end
    if kg > 0.03:
        K.big_number(ctx, "THROAT \u2192 GUT", 540, 1100, 96, kg, fg=YELLOW, rot=-0.04, sub="NO ACID BAG IN BETWEEN")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
