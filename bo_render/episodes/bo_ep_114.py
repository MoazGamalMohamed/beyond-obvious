"""BO-114 (Thu Mar 18 2027): self-experiment. Say "spoon" fifteen times and it stops sounding like a word.

Claim: repeating a word quickly for ~10-30 s makes it feel like a meaningless sound (semantic satiation).
Reason: each repetition re-activates the word's meaning; rapid repetition fatigues that neural response (reactive
inhibition), so the meaning fades while the sound remains. It recovers after a short rest.
Sources: Severance & Washburn, Am. J. Psychol. 18, 182 (1907); Lambert & Jakobovits, J. Exp. Psychol. 60, 376 (1960)
(coined "semantic satiation"); Smith & Klein, J. Exp. Psychol. LMC 16, 852 (1990).
Cover: unfinished sentence + highlighted word + red arrow at the spoon.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-114", hook="SAY IT 15 TIMES,\nIT STOPS BEING A *WORD*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Which word broke first for you? 👇", cap_y=1330, cta_y=1200,
            next_tease="How can a singer shatter a wine glass with just her voice?")

SCRIPT = [
    ("noodle", "Say spoon fifteen times, fast. Spoon, spoon, spoon, spoon, spoon!", {"id": "claim"}),
    ("pip", "Somewhere around the tenth time, it stops sounding like a word at all.", {"id": "fact"}),
    ("noodle", "Spoon? It's just a weird noise now!", {"id": "shock"}),
    ("pip", "Try it with your own name. Say it over and over, and watch it go strange.", {"id": "test"}),
    ("pip", "Every time you hear a word, your brain switches on its meaning, like a little light.", {"id": "build"}),
    ("noodle", "So why does the light go out?", {"id": "ask"}),
    ("pip", "Flip that switch too fast, and those brain cells get tired. The meaning fades, and only the sound is left.", {"id": "slam"}),
    ("noodle", "I wore out a word!", {"id": "wow"}),
    ("pip", "It's called semantic satiation. Rest a few seconds, and the meaning comes right back.", {"id": "why", "caption": "Semantic satiation."}),
    ("noodle", "Okay. Spoon. Spoon. Wait, what's a spoon?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "word"), s("fact") + 2.6), _wt(("test", "strange"), s("test") + 3.4),
            _wt(("build", "meaning"), s("build") + 2.8), _wt(("slam", "sound"), s("slam") + 5.0),
            _wt(("why", "semantic"), s("why") + 0.8)]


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
        nm, npo = "happy", "up"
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
    D.vgrad(ctx, (0.96, 0.92, 0.99), (0.99, 0.97, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.80, 0.72, 0.90); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 380, 520, -2.4, t, L=95)


SP = (0.62, 0.66, 0.72)


def _spoon(ctx, x, y, s=1.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6); ctx.scale(s, s)
    D.rrect(ctx, -14, 10, 28, 230, 14); ctx.set_source_rgba(*SP, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.scale(1.0, 1.4); ctx.arc(0, -40, 48, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.80, 0.84, 0.90, alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.stroke()
    ctx.restore()


def say_card(ctx, t, tl, a, t0, dur):
    """The word SPOON repeated with a counter; its letters drift apart as the meaning wears off."""
    if a < 0.03:
        return
    u = clamp((t - t0) / dur, 0, 1)
    n = 1 + int(14 * u)
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _spoon(ctx, -290, -40, 0.9, alpha=1 - 0.75 * u)
    for i, ch in enumerate("SPOON"):
        dx = (i - 2) * (85 + 40 * u) + 110
        dy = math.sin(i * 2.1 + t * 3) * 40 * u
        D.text(ctx, ch, dx, -40 + dy, 104, (0.98, 0.78, 0.30) if u < 0.5 else (0.75, 0.75, 0.78), stroke=INK, sw=7)
    D.label(ctx, "x%d" % n, 0, 210, size=64, fg=WHITE, bg=CORAL)
    if u > 0.55:
        D.text(ctx, "...just a sound?", 110, 100, 40, INK, alpha=clamp((u - 0.55) * 4, 0, 1))
    ctx.restore()


def _glow(ctx, x, y, r, k):
    import cairo
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.45, 0.85 * k); g.add_color_stop_rgba(1, 1.0, 0.92, 0.45, 0.0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def bulb_card(ctx, t, tl, a):
    """Word -> meaning link as a light bulb that dims with each fast repetition."""
    if a < 0.03:
        return
    s = tl.s
    tl0 = _wt(("build", "meaning"), s("build") + 2.8)
    kon = ease(prog(t, tl0 - 0.3, tl0 + 0.2))
    dim = ease(prog(t, s("slam") + 1.0, _wt(("slam", "sound"), s("slam") + 5.0)))
    glow = kon * (1 - 0.85 * dim)
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.label(ctx, "\"SPOON\"", -250, -140, size=56, fg=INK, bg=YELLOW)
    ctx.move_to(-110, -140); ctx.line_to(90, -140); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    if glow > 0.05:
        _glow(ctx, 230, -160, 210, glow)
    ctx.save(); ctx.translate(230, -160)
    ctx.arc(0, -20, 95, 0.75 * math.pi, 0.25 * math.pi); ctx.line_to(45, 90); ctx.line_to(-45, 90); ctx.close_path()
    ctx.set_source_rgb(lerp(0.85, 1.0, glow), lerp(0.86, 0.90, glow), lerp(0.88, 0.35, glow)); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    D.rrect(ctx, -45, 90, 90, 50, 12); D.fill_stroke(ctx, SP, lw=6)
    ctx.restore()
    B.emoji(ctx, "\U0001F944", 230, 110, 110, alpha=max(0.15, glow))
    D.text(ctx, "meaning", 230, 215, 38, INK)
    if dim > 0.1:
        D.label(ctx, "TIRED BRAIN CELLS", -170, 250, size=40, fg=WHITE, bg=CORAL, alpha=dim)
    ctx.restore()


def name_card(ctx, t, tl, a):
    """The name, plus the recovery: rest a few seconds and the meaning comes back."""
    if a < 0.03:
        return
    s = tl.s
    kp = ease(prog(t, _wt(("why", "semantic"), s("why") + 0.8) - 0.2, _wt(("why", "semantic"), s("why") + 0.8) + 0.3))
    kr = ease(prog(t, s("why") + 3.0, s("why") + 4.5))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.label(ctx, "SEMANTIC SATIATION", 0, -270, size=50, fg=WHITE, bg=CORAL, alpha=max(kp, 0.2))
    D.text(ctx, "meaning", -300, -80, 36, INK)
    D.rrect(ctx, -200, -130, 520, 70, 20); D.fill_stroke(ctx, (0.95, 0.95, 0.97), lw=5)
    D.rrect(ctx, -190, -120, lerp(60, 500, kr), 50, 16); ctx.set_source_rgb(*TEAL); ctx.fill()
    _spoon(ctx, 0, 110, 0.8, alpha=lerp(0.3, 1.0, kr))
    if kr > 0.1:
        D.label(ctx, "REST: IT COMES BACK", 0, 300, size=40, fg=INK, bg=YELLOW, alpha=kr)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    say_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), 0.3, s("test") - 0.3)
    bulb_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    say_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))), s("loop"), 2.5)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
