"""BO-096 (Sun Feb 28 2027): why your ears pop on a plane (pressure equalisation through the Eustachian tube).

Claim: the pop is a tiny tube in your head opening to let trapped air even out.
Reason: an airliner cabin is pressurised to the equivalent of ~1,800-2,400 m altitude, roughly 75-80% of
sea-level pressure. The air sealed in the middle ear stays at the pressure you boarded with, so the eardrum bows
outward. Swallowing or yawning briefly opens the Eustachian tube to the throat, the pressures equalise and the
eardrum snaps back: the pop. On descent the tube opens less easily (air must be pushed in), so landing hurts more.
Sources: FAA 14 CFR 25.841 (cabin altitude <= 8,000 ft); Mirza & Richardson, J. Laryngol. Otol. 119, 9 (2005)
"Otic barotrauma from air travel".
Cover style: unfinished sentence + highlighted word, red arrow at the ear (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-096", hook="WHY YOUR EARS\n*POP* ON A PLANE", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Takeoff or landing: which hurts your ears more? 👇", cap_y=1330, cta_y=1200,
            next_tease="Stretch a rubber band on your lip. It gets warm. Why?")

SCRIPT = [
    ("noodle", "Why do my ears pop when the plane takes off?", {"id": "claim"}),
    ("pip", "Trapped air is pushing on your eardrum, and the pop is a tiny tube letting it out.", {"id": "fact"}),
    ("noodle", "There's a tube in my ear?", {"id": "shock"}),
    ("pip", "Pinch your nose, close your mouth, and swallow. Feel that click?", {"id": "test"}),
    ("pip", "Up there, cabin air is only about three quarters of normal pressure. The air behind your eardrum is still at ground level.", {"id": "build"}),
    ("noodle", "So my eardrum bulges out?", {"id": "ask"}),
    ("pip", "Until you swallow or yawn. The tube to your throat opens, the pressures even out, and pop!", {"id": "slam"}),
    ("noodle", "My ears have pressure valves!", {"id": "wow"}),
    ("pip", "It's the Eustachian tube. Landing is often worse, because air has to be pushed back in.", {"id": "why"}),
    ("noodle", "Wait. So yawning on a plane is actually fixing my ears?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
SKIN = (1.0, 0.80, 0.66); FLESH = (0.98, 0.66, 0.62); AIR = (0.25, 0.45, 0.80); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "eardrum"), s("fact") + 1.6), _wt(("build", "quarters"), s("build") + 3.0),
            _wt(("ask", "bulges"), s("ask") + 0.8), _wt(("slam", "opens"), s("slam") + 3.0),
            _wt(("why", "landing"), s("why") + 1.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.24, 540, 560),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 1.3, 540, 600),
            (s("why"), 1.24, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.62, 0.80, 0.98), (0.90, 0.95, 1.0), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.86, 0.90, 0.96); ctx.fill()
    for j in range(6):
        D.rrect(ctx, -260 + 330 * j, 330, 150, 200, 70); ctx.set_source_rgb(0.70, 0.85, 1.0); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.45, 0.50, 0.66); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
import random


def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def _dots(ctx, x0, y0, w, h, n, t, seed, col=AIR):
    r = random.Random(seed)
    for i in range(n):
        x = x0 + (r.random() * w + 14 * math.sin(t * 2 + i)) % w
        y = y0 + (r.random() * h + 10 * math.cos(t * 1.7 + i)) % h
        ctx.arc(x, y, 7, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.85); ctx.fill()


def ear(ctx, t, bulge, tube_open, n_in, n_out):
    """Cross-section: outer canal (left) | eardrum | middle ear (right) with the tube down to the throat."""
    D.rrect(ctx, -400, -250, 800, 500, 60); D.fill_stroke(ctx, SKIN, lw=7)
    ctx.rectangle(-400, -70, 250, 140); ctx.set_source_rgb(1, 1, 1); ctx.fill()                 # ear canal
    D.text(ctx, "outside air", -280, -100, 30, (0.30, 0.33, 0.48))
    D.text(ctx, "middle ear", 60, -175, 30, (0.30, 0.33, 0.48))
    D.text(ctx, "to throat", 250, 200, 30, (0.30, 0.33, 0.48))
    ctx.arc(60, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.97, 0.94); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()                               # middle ear
    tw = lerp(14, 46, tube_open)
    ctx.move_to(100, 130); ctx.curve_to(150, 220, 240, 260, 330, 330)
    ctx.set_source_rgb(*INK); ctx.set_line_width(tw + 12); ctx.stroke()
    ctx.move_to(100, 130); ctx.curve_to(150, 220, 240, 260, 330, 330)
    ctx.set_source_rgb(1, 0.97, 0.94) if tube_open > 0.2 else ctx.set_source_rgb(*FLESH)
    ctx.set_line_width(tw); ctx.stroke()
    _dots(ctx, -390, -60, 230, 120, n_out, t, 1)
    _dots(ctx, -40, -100, 200, 200, n_in, t, 2)
    # eardrum: a membrane at x = -110 that bows left (outward) by 'bulge'
    ctx.move_to(-110, -120); ctx.curve_to(-110 - 90 * bulge, -40, -110 - 90 * bulge, 40, -110, 120)
    ctx.set_source_rgb(*CORAL); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()


def ear_card(ctx, t, tl, a, bulge, tube_open, n_in, n_out, label=None, lbg=YELLOW):
    if a < 0.03:
        return
    _card(ctx, a)
    ctx.save(); ctx.translate(0, -30); ear(ctx, t, bulge, tube_open, n_in, n_out); ctx.restore()
    if label:
        D.label(ctx, label, 0, 290, size=38, fg=INK if lbg == YELLOW else WHITE, bg=lbg)
    ctx.restore()


def gauge_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    tq = _wt(("build", "quarters"), s("build") + 3.0)
    k = ease(prog(t, tq - 0.8, tq + 0.4))
    for j, (nm, frac, col) in enumerate((("ON THE GROUND", 1.0, TEAL), ("IN THE CABIN", lerp(1.0, 0.75, k), CORAL))):
        x = -200 + 400 * j
        D.rrect(ctx, x - 80, -230, 160, 420, 30); D.fill_stroke(ctx, WHITE, lw=7)
        h = 400 * frac
        D.rrect(ctx, x - 70, 180 - h, 140, h, 24); D.fill_stroke(ctx, col, lw=5)
        D.text(ctx, f"{int(round(frac * 100))}%", x, -270, 54, INK)
        D.text(ctx, nm, x, 250, 32, (0.30, 0.33, 0.48))
    D.label(ctx, "AIR PRESSURE", 0, -320, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    te = _wt(("fact", "eardrum"), s("fact") + 1.6)
    b1 = ease(prog(t, te - 0.6, te + 0.4)) * (1 - ease(prog(t, s("fact") + 3.2, s("fact") + 3.6)))
    o1 = ease(prog(t, s("fact") + 3.0, s("fact") + 3.4))
    ear_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))),
             0.6 * b1, o1 * (1 - ease(prog(t, s("test"), s("test") + 0.4))), 18, 8, label="EARDRUM" if t > te - 0.3 else None, lbg=CORAL)
    gauge_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("ask") - 0.1, s("ask") + 0.2))))
    tb = _wt(("ask", "bulges"), s("ask") + 0.8); to = _wt(("slam", "opens"), s("slam") + 3.0)
    bul = 0.7 * ease(prog(t, tb - 0.4, tb + 0.4)) * (1 - ease_out_back(prog(t, to + 0.3, to + 0.7)))
    op = ease(prog(t, to - 0.2, to + 0.2)) * (1 - ease(prog(t, to + 1.4, to + 1.8)))
    nin = int(lerp(18, 8, ease(prog(t, to, to + 0.6))))
    lab = "HIGHER PRESSURE INSIDE" if t < to else "TUBE OPENS: POP!"
    ear_card(ctx, t, tl, ease_out_back(prog(t, s("ask"), s("ask") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))),
             bul, op, nin, 8, label=lab, lbg=CORAL if t < to else TEAL)
    if to <= t < to + 1.2:
        B.burst(ctx, 540 - 110, 610, t, to + 0.3, YELLOW, R=150, n=16, dur=0.8)
    if s("why") <= t < s("loop"):
        a = ease_out_back(prog(t, s("why"), s("why") + 0.35))
        ear_card(ctx, t, tl, a, 0.0, 0.0, 8, 8, label="EUSTACHIAN TUBE", lbg=TEAL)
        if a > 0.5:
            B.red_arrow(ctx, 540 + 300, 640 + 230, -2.6, t, L=90)
    if t >= s("loop"):
        yy = ease(prog(t, s("loop"), s("loop") + 0.6))
        ear_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), 0.0, yy, 8, 8, label="YAWN = OPEN THE TUBE", lbg=YELLOW)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
