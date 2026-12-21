"""BO-M39 (6-8 s micro, April 2027, BO-E40): one teaspoon of soil holds more microbes than there are people on Earth.

Fact: "A teaspoonful of soil holds more microbes than there are people in the world" (about 8 billion people).
Source: Smithsonian National Museum of Natural History, "Dig It! The Secrets of Soil" (forces.si.edu/soils);
USDA NRCS Soil Health ("one teaspoon of productive soil contains more organisms than people on Earth").
New this episode: a magnifier lens zoom into the spoon (the scene itself pushes in, the lens fills with life).
"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M39", hook="WHAT LIVES IN\nONE SPOON OF *DIRT?*", hook_out=1.6, hook_y=250, bpm=106, peak="a",
            cap_y=1330, lead_in=0.25, **{**K.NUDGE, "nudge": "Next: what's in your blood?"})
SCRIPT = [
    ("noodle", "What lives in one spoon of dirt?", {"id": "q"}),
    ("pip", "More microbes than people on Earth!", {"id": "a"}),
    ("pip", "Billions of tiny lives, in one teaspoon.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.15), ("a", "ding", 0.35), ("why", "pop", 0.0)]
SHAKES = []
WT = {}
SX, SY = 600, 780
SOIL, SOIL_D = (0.47, 0.32, 0.20), (0.33, 0.22, 0.13)
rnd = random.Random(40)
BUGS = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.choice("rcsf"), rnd.uniform(0, 6.28),
         rnd.choice([(0.20, 0.75, 0.45), (0.95, 0.55, 0.25), (0.45, 0.55, 0.95), (0.90, 0.35, 0.55), (0.95, 0.80, 0.25)]))
        for _ in range(140)]
BUGS = [b for b in BUGS if b[0] ** 2 + b[1] ** 2 < 0.9]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    a0 = K.seg(tl, "a")[0]; w0 = K.seg(tl, "why")[0]
    return [WT.get(("a", "microbes"), a0 + 0.3), WT.get(("why", "billions"), w0 + 0.1)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.99, 0.90, 0.76), (0.93, 0.80, 0.64), 0, H)


def back(ctx, t, tl):
    pass


def spoon(ctx, a):
    ctx.save(); ctx.translate(SX, SY)
    ctx.move_to(170, 40); ctx.line_to(330, 190); ctx.set_source_rgba(*INK, a); ctx.set_line_width(46); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(170, 40); ctx.line_to(330, 190); ctx.set_source_rgba(0.80, 0.83, 0.88, a); ctx.set_line_width(32); ctx.stroke()
    ctx.save(); ctx.scale(1.0, 0.56); ctx.arc(0, 0, 250, 0, 6.2832); ctx.restore()
    D.fill_stroke(ctx, (0.82, 0.85, 0.90), alpha=a)
    ctx.save(); ctx.scale(1.0, 0.56); ctx.arc(0, 6, 222, 0, 6.2832); ctx.restore()
    ctx.set_source_rgba(0.68, 0.72, 0.78, a); ctx.fill()
    ctx.move_to(-215, 10); ctx.curve_to(-160, -120, 150, -130, 215, 10)          # soil mound
    ctx.curve_to(120, 80, -120, 80, -215, 10); ctx.close_path(); D.fill_stroke(ctx, SOIL, alpha=a)
    r = random.Random(3)
    for _ in range(45):
        x = r.uniform(-170, 170); y = r.uniform(-70, 40)
        if y < -80 + abs(x) * 0.35 - 40:
            continue
        ctx.arc(x, y, r.uniform(4, 9), 0, 6.2832); ctx.set_source_rgba(*SOIL_D, a); ctx.fill()
    ctx.restore()


def bug(ctx, x, y, kind, ph, col, t, s, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ph + 0.6 * math.sin(t * 3 + ph)); ctx.scale(s, s)
    if kind == "r":
        D.rrect(ctx, -22, -9, 44, 18, 9)
    elif kind == "c":
        ctx.arc(-9, 0, 11, 0, 6.2832); ctx.new_sub_path(); ctx.arc(11, 0, 11, 0, 6.2832)
    elif kind == "s":
        ctx.move_to(-26, 0)
        for i in range(1, 14):
            ctx.line_to(-26 + i * 4, 8 * math.sin(i * 1.1 + t * 6))
        ctx.set_source_rgba(*col, a); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke(); ctx.restore(); return
    else:
        ctx.move_to(-30, 0); ctx.curve_to(-10, -18, 10, 18, 30, 0)
        ctx.set_source_rgba(*col, a); ctx.set_line_width(6); ctx.stroke(); ctx.restore(); return
    D.fill_stroke(ctx, col, lw=4, alpha=a); ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tm = WT.get(("a", "microbes"), a0 + 0.3); tb = WT.get(("why", "billions"), w0 + 0.1)
    tp = WT.get(("a", "people"), a0 + 1.0)
    z = lerp(1.0, 1.12, ease(prog(t, tm - 0.2, tm + 0.4)))            # the scene pushes into the spoon
    ctx.save(); ctx.translate(SX, SY - 40); ctx.scale(z, z); ctx.translate(-SX, -(SY - 40))
    spoon(ctx, end)
    ctx.restore()
    lk = ease_out_back(prog(t, tm - 0.15, tm + 0.3)) * end                 # magnifier lens fills with microbes
    if lk > 0.03:
        R = 230 * lk; cx, cy = 600, 740
        ctx.save(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.clip()
        ctx.arc(cx, cy, R, 0, 6.2832); ctx.set_source_rgba(0.93, 0.98, 0.93, 0.97 * end); ctx.fill()
        n = int(lerp(12, len(BUGS), ease(prog(t, tm, tb + 0.8))))
        for (ux, uy, kind, ph, col) in BUGS[:n]:
            bug(ctx, cx + ux * 215 + 6 * math.sin(t * 2 + ph), cy + uy * 215 + 6 * math.cos(t * 2.3 + ph), kind, ph, col, t, 1.0, end)
        ctx.restore()
        ctx.arc(cx, cy, R, 0, 6.2832); ctx.set_source_rgba(*INK, end); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(cx + R * 0.72, cy + R * 0.72); ctx.line_to(cx + R * 1.05, cy + R * 1.05)
        ctx.set_line_width(40); ctx.set_line_cap(1); ctx.stroke()
    kp = ease_out_back(prog(t, tp - 0.1, tp + 0.3)) * end
    if kp > 0.03:                                                           # the people side of the comparison
        B.emoji(ctx, "🌍", 200, 450, 150, k=kp, rot=0.1 * math.sin(t))
        D.label(ctx, "8 BILLION PEOPLE", 235, 560, 40, INK, WHITE, alpha=min(1, kp))
    kb = ease_out_back(prog(t, tb - 0.1, tb + 0.3)) * end
    if kb > 0.03:
        K.big_number(ctx, "8,000,000,000+", 540, 1080, 96, kb, fg=YELLOW, sub="MICROBES IN 1 TEASPOON")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
