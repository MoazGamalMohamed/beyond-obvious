"""BO-087 (Fri Feb 19 2027): chronostasis, the stopped-clock illusion.

When the eyes make a saccade to a ticking clock, vision is suppressed during the jump (saccadic suppression).
The brain backdates the first image seen after landing to the start of the saccade, filling the gap, so the
first interval of the second hand is perceived as longer than a second (the overestimate grows with the
size/duration of the saccade). Eyes make ~3 saccades per second.
Sources: Yarrow, Haggard, Heal, Brown & Rothwell, Nature 414, 302 (2001), "Illusory perceptions of space and time
preserve cross-saccadic perceptual continuity".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-087", hook="WHY DOES THE FIRST\nSECOND *FREEZE*?", hook_out=2.0, hook_y=250, bpm=112,
            peak="slam", cta_mark="why", comment="Did your clock's first second freeze too? 👇", cap_y=1330, cta_y=1200,
            next_tease="Glass is basically melted sand. So why is one clear and the other not?")

SCRIPT = [
    ("noodle", "Glance at a ticking clock, and the first second seems to freeze.", {"id": "claim"}),
    ("pip", "That's real. It's called chronostasis, and your own eyes cause it.", {"id": "fact"}),
    ("noodle", "My eyes are lying to me about time?", {"id": "shock"}),
    ("pip", "When your eyes jump to the clock, your vision blanks for a split second.", {"id": "test", "caption": "Your eyes jump. Vision blanks."}),
    ("pip", "Your brain hides that gap with the first thing you land on: the still second hand.", {"id": "build"}),
    ("noodle", "So it stretches that first picture back in time?", {"id": "ask"}),
    ("pip", "Exactly. The jump time gets added to the first tick, so it feels longer than a second.", {"id": "slam", "caption": "The first tick feels longer."}),
    ("noodle", "So my brain edits my vision every time my eyes move?", {"id": "wow"}),
    ("pip", "A few times every second. You never see the blanks, because it backfills them.", {"id": "why", "caption": "It backfills every blank."}),
    ("noodle", "So did that clock really just freeze for me?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
BLUEC = (0.45, 0.70, 1.0)
GREY = (0.45, 0.50, 0.58)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "mouse"), s("test") + 1.2), _wt(("test", "bear"), s("test") + 3.0), _wt(("build", "flies"), s("build") + 1.0),
            _wt(("slam", "squared"), s("slam") + 1.4), _wt(("why", "skin"), s("why") + 0.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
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
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _clock(ctx, cx, cy, r, sec, a):
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*WHITE, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(10); ctx.stroke()
    for i in range(12):
        an = i * math.pi / 6
        r0 = r * (0.80 if i % 3 == 0 else 0.86)
        ctx.move_to(cx + r0 * math.sin(an), cy - r0 * math.cos(an)); ctx.line_to(cx + r * 0.93 * math.sin(an), cy - r * 0.93 * math.cos(an))
        ctx.set_line_width(8 if i % 3 == 0 else 4); ctx.stroke()
    for an, ln, w in ((math.radians(300), 0.45, 12), (math.radians(150), 0.65, 9)):
        ctx.move_to(cx, cy); ctx.line_to(cx + r * ln * math.sin(an), cy - r * ln * math.cos(an)); ctx.set_line_width(w); ctx.stroke()
    an = sec * 2 * math.pi / 60
    ctx.move_to(cx - r * 0.15 * math.sin(an), cy + r * 0.15 * math.cos(an)); ctx.line_to(cx + r * 0.85 * math.sin(an), cy - r * 0.85 * math.cos(an))
    ctx.set_source_rgba(*RED, a); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(cx, cy, 9, 0, 2 * math.pi); ctx.fill()


def _eye(ctx, ex, ey, look, a, shut=0.0):
    ctx.save(); ctx.translate(ex, ey)
    ctx.save(); ctx.scale(1.0, 0.62 * (1 - 0.85 * shut) + 0.01); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*WHITE, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.stroke()
    if shut < 0.6:
        px = 30 * math.cos(look); py = 18 * math.sin(look)
        ctx.arc(px, py, 26, 0, 2 * math.pi); ctx.set_source_rgba(*BLUEC, a); ctx.fill()
        ctx.arc(px, py, 11, 0, 2 * math.pi); ctx.set_source_rgba(0.06, 0.08, 0.12, a); ctx.fill()
    ctx.restore()


def card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(0.10, 0.18, 0.28); ctx.fill()
    # second hand: ticks once a second, but the first tick after each 'landing' holds longer
    t0 = s("fact") + 0.3
    hold = 1.7
    if t < t0 + hold:
        sec = 10
    else:
        sec = 10 + 1 + int(t - t0 - hold)
    big = 1 - ease(clamp(prog(t, s("test") - 0.1, s("test") + 0.4), 0, 1))
    cx = lerp(250, 0, big); cy = lerp(-110, 0, big); r = lerp(150, 240, big)
    _clock(ctx, cx, cy, r, sec, 1.0)
    if big > 0.03:
        kf = min(1, prog(t, s("fact") + 0.3, s("fact") + 0.6)) * big
        D.label(ctx, "first tick… holds", 0, 300, size=34, fg=INK, bg=YELLOW, alpha=kf)
        kc2 = min(1, prog(t, _wt(("fact", "chronostasis"), s("fact") + 1.2), _wt(("fact", "chronostasis"), s("fact") + 1.2) + 0.3)) * big
        if t > s("fact") + 0.5 and kc2 > 0.03:
            D.label(ctx, "CHRONOSTASIS", 0, -300, size=38, fg=WHITE, bg=RED, alpha=kc2)
    # eye + saccade (test/build)
    side = 1 - big
    if side > 0.03:
        tj = s("test") + 0.5
        u = clamp(prog(t, tj, tj + 0.6), 0, 1)
        shut = math.sin(math.pi * u) if 0 < u < 1 else 0
        _eye(ctx, -260, -110, lerp(math.pi, 0, ease(u)), side, shut)
        if 0 < u < 1:
            ctx.move_to(-170, -150); ctx.curve_to(-60, -260, 60, -260, 120, -170)
            ctx.set_source_rgba(*YELLOW, side); ctx.set_line_width(7); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
        kb = min(1, prog(t, _wt(("test", "blanks"), s("test") + 2.2), _wt(("test", "blanks"), s("test") + 2.2) + 0.3))
        wf = ease(clamp(prog(t, s("why") - 0.2, s("why") + 0.2), 0, 1))
        D.label(ctx, "eye jump = vision blanks", -40, -300, size=32, fg=WHITE, bg=GREY, alpha=side * kb * (1 - wf))
        # timeline
        x0, y0, sw, gw = -400, 200, 180, 130
        ctx.rectangle(x0, y0 - 24, gw, 48); ctx.set_source_rgba(*GREY, side * kb); ctx.fill()
        D.text(ctx, "blank", x0 + gw / 2, y0 - 50, 30, WHITE, alpha=side * kb)
        for i in range(3):
            xx = x0 + gw + i * sw
            ctx.rectangle(xx + 4, y0 - 24, sw - 8, 48); ctx.set_source_rgba(*WHITE, side * 0.85 * kb); ctx.fill()
            D.text(ctx, "1 s", xx + sw / 2, y0 + 8, 28, INK, alpha=side * kb)
        fill = ease(clamp(prog(t, _wt(("build", "still"), s("build") + 3.0) - 0.4, _wt(("build", "still"), s("build") + 3.0) + 0.6), 0, 1))
        if fill > 0.03:
            ctx.rectangle(x0 + gw * (1 - fill), y0 - 24, gw * fill + sw - 4, 48); ctx.set_source_rgba(*YELLOW, side); ctx.fill()
            D.text(ctx, "1st tick", x0 + gw + sw / 2 - 40 * fill, y0 + 8, 28, INK, alpha=side)
        kl = min(1, prog(t, _wt(("slam", "longer"), s("slam") + 2.6) - 0.3, _wt(("slam", "longer"), s("slam") + 2.6)))
        if kl > 0.03:
            D.label(ctx, "felt as LONGER than 1 s", -100, 290, size=36, fg=INK, bg=YELLOW, alpha=side * kl)
        kc = min(1, prog(t, s("fact") + 0.2, s("fact") + 0.5))
        if t > s("why"):
            D.label(ctx, "CHRONOSTASIS", 0, -300, size=38, fg=WHITE, bg=RED, alpha=side * wf)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
