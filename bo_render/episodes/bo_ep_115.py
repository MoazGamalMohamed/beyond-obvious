"""BO-115 (Fri Mar 19 2027): why a singer can shatter a wine glass with her voice.

Claim: sing a thin wine glass's own ringing note loudly enough and it can crack.
Reason: the glass's rim has a natural (resonant) frequency - the note you hear when you tap it. A sound wave at that
exact pitch pushes the rim in step with its own wobble, so each push adds to the last and the flexing grows until
the glass fractures. Needs a thin crystal glass, an exact pitch and very loud singing (~100+ dB at the glass).
Sources: Rossing, The Science of Sound (3rd ed.); MythBusters ep. 31 (2005): Jaime Vendera broke a glass by voice at
~105 dB; driven-oscillator resonance curve.
Cover: unfinished sentence + highlighted word + red arrow at the glass.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-115", hook="SHE SINGS ONE NOTE,\nTHE GLASS *SHATTERS*", hook_out=2.0, hook_y=250, bpm=116, peak="slam",
            cta_mark="why", comment="Could your voice break a glass? 👇", cap_y=1330, cta_y=1200,
            next_tease="How can a steel paperclip float on water?")

SCRIPT = [
    ("noodle", "A singer can shatter a wine glass with just her voice? No way.", {"id": "claim"}),
    ("pip", "It's real. Hit the glass's exact note, loud enough, and it can crack.", {"id": "fact"}),
    ("noodle", "A voice? Breaking glass?", {"id": "shock"}),
    ("pip", "Tap a wine glass with a spoon. That ring is its own favorite note.", {"id": "test"}),
    ("pip", "Sing that same note, and every sound wave pushes the glass at just the right moment.", {"id": "build"}),
    ("noodle", "Like pushing a swing?", {"id": "ask"}),
    ("pip", "Exactly. Each push adds to the last. The rim flexes wider and wider, until it snaps.", {"id": "slam"}),
    ("noodle", "The glass breaks itself by wobbling!", {"id": "wow"}),
    ("pip", "That's resonance. It takes a thin glass, a perfect pitch, and over a hundred decibels.", {"id": "why", "caption": "Resonance."}),
    ("noodle", "So, what note does my glass sing?", {"id": "loop"}),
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
    return [_wt(("fact", "crack"), s("fact") + 3.2), _wt(("test", "note"), s("test") + 3.4),
            _wt(("build", "pushes"), s("build") + 2.4), _wt(("slam", "snaps"), s("slam") + 5.0),
            _wt(("why", "resonance"), s("why") + 0.6)]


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
        nm, npo = "neutral", "point_r"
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
    D.vgrad(ctx, (0.99, 0.93, 0.90), (1.00, 0.98, 0.96), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.78, 0.55, 0.50); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 560, -2.4, t, L=95)


GL = (0.80, 0.90, 0.98)


def _wglass(ctx, x, y, s=1.0, wob=0.0, crack=0.0, alpha=1.0):
    """Wine glass: bowl (rim ellipse flexes with wob), stem, foot. crack 0..1 draws a crack."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rx = 120 * (1 + 0.12 * wob); ry = 26 * (1 - 0.3 * wob)
    ctx.move_to(-rx, -160); ctx.curve_to(-rx, -40, -60, 20, 0, 30); ctx.curve_to(60, 20, rx, -40, rx, -160)
    ctx.set_source_rgba(*GL, 0.7 * alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.translate(0, -160); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.92, 0.97, 1.0, alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.stroke()
    ctx.move_to(0, 30); ctx.line_to(0, 190); ctx.stroke()
    ctx.save(); ctx.translate(0, 195); ctx.scale(90, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*GL, alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.stroke()
    if crack > 0.02:
        pts = [(-20, -150), (5, -110), (-15, -80), (10, -40), (-5, -10)]
        n = max(2, int(len(pts) * crack + 0.5))
        ctx.move_to(*pts[0])
        for p in pts[1:n]:
            ctx.line_to(*p)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def ring_card(ctx, t, tl, a, loud=0.3):
    """A glass ringing: sound waves in, rim flexing."""
    if a < 0.03:
        return
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    wob = loud * math.sin(t * 2 * math.pi * 6)
    _wglass(ctx, 120, 0, 1.25, wob=wob)
    for i in range(4):
        r = 60 + ((t * 160 + i * 70) % 280)
        ctx.arc(-330, -150, r, -0.45, 0.45); ctx.set_source_rgba(0.95, 0.35, 0.30, max(0, 1 - r / 340)); ctx.set_line_width(8); ctx.stroke()
    B.emoji(ctx, "\U0001F3A4", -340, -150, 110)
    ctx.restore()


def grow_card(ctx, t, tl, a):
    """Driven at its own note, the rim's wobble grows push after push (amplitude trace)."""
    if a < 0.03:
        return
    s = tl.s
    t0 = s("build")
    u = clamp((t - t0) / max(1.0, s("wow") - 0.4 - t0), 0, 1)
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.text(ctx, "rim wobble", -260, -300, 36, INK)
    ctx.move_to(-380, -60); ctx.line_to(380, -60); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(3); ctx.stroke()
    N = 400; xe = -380 + 760 * u
    ctx.move_to(-380, -60)
    for i in range(N + 1):
        x = -380 + 760 * i / N
        if x > xe:
            break
        env = 0.08 + 0.92 * ((x + 380) / 760) ** 1.3
        ctx.line_to(x, -60 - 200 * env * math.sin(i * 0.45))
    ctx.set_source_rgb(*CORAL); ctx.set_line_width(5); ctx.stroke()
    kp = ease(prog(t, s("ask"), s("ask") + 0.4))
    if kp > 0.05:
        D.label(ctx, "EACH PUSH ADDS UP", 90, 280, size=42, fg=WHITE, bg=TEAL, alpha=kp)
    kc = ease(prog(t, _wt(("slam", "snaps"), s("slam") + 5.0) - 0.2, _wt(("slam", "snaps"), s("slam") + 5.0) + 0.2))
    if kc > 0.05:
        _wglass(ctx, -300, 160, 0.45, wob=0.0, crack=kc)
        B.burst(ctx, -300, 110, t, _wt(("slam", "snaps"), s("slam") + 5.0), CORAL, R=120, n=14)
    ctx.restore()


def curve_card(ctx, t, tl, a):
    """Resonance curve: response vs pitch, a sharp peak at the glass's own note."""
    if a < 0.03:
        return
    s = tl.s
    kp = ease(prog(t, _wt(("why", "resonance"), s("why") + 0.6) - 0.2, _wt(("why", "resonance"), s("why") + 0.6) + 0.3))
    kd = ease(prog(t, s("why") + 2.5, s("why") + 3.5))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.move_to(-360, 200); ctx.line_to(380, 200); ctx.move_to(-360, 200); ctx.line_to(-360, -280)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    D.text(ctx, "pitch of your voice", 20, 260, 34, INK)
    D.text(ctx, "wobble", -290, -300, 34, INK)
    ctx.move_to(-360, 190)
    for i in range(301):
        f = i / 300.0
        y = 1.0 / math.sqrt((1 - (f / 0.55) ** 2) ** 2 + (0.06 * f / 0.55) ** 2)
        ctx.line_to(-360 + 740 * f, 190 - min(440, 26 * y))
    ctx.set_source_rgb(*CORAL); ctx.set_line_width(6); ctx.stroke()
    D.label(ctx, "THE GLASS'S OWN NOTE", 47, -340 + 0 * kp, size=34, fg=INK, bg=YELLOW, alpha=max(0.3, kp))
    D.label(ctx, "RESONANCE", 230, -150, size=44, fg=WHITE, bg=CORAL, alpha=kp)
    if kd > 0.05:
        D.label(ctx, "100+ dB, exact pitch", -120, 40, size=34, fg=WHITE, bg=TEAL, alpha=kd)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    ring_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    grow_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    curve_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    ring_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))), 0.15)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
