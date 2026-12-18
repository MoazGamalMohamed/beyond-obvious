"""BO-077 (Tue Feb 9 2027): why a siren drops in pitch the instant it passes (the Doppler effect).

Claim: a siren screams toward you at a high pitch, then drops to a lower pitch the moment it passes -- yet the
driver hears one steady note the whole time. Sound travels as pressure waves; because the source moves, the
waves ahead of it get bunched together (shorter wavelength -> higher pitch) and the waves behind get stretched
out (longer wavelength -> lower pitch). A listener the vehicle approaches hears the higher pitch; once it has
passed and is receding, they hear the lower pitch. The shift obeys f' = f*v/(v +/- v_s), where v is the speed
of sound, v_s the source speed, minus for approach (higher) and plus for recession (lower). Christian Doppler
described it in 1842.
Sources: C. Doppler (1842), "Ueber das farbige Licht ..."; the Doppler effect, standard acoustics result.
Cover style: NOODLE by a road; an ambulance races past, sound rings bunched ahead and stretched behind (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-077", hook="SAME SIREN —\nTWO *PITCHES*?", hook_out=2.0, hook_y=250, bpm=114, peak="slam",
            cta_mark="why", comment="Hum the sound a siren makes passing you 👇", cap_y=1330, cta_y=1200,
            next_tease="Soap bubbles show rainbow colors, then go black a moment before they pop. Why?")

SCRIPT = [
    ("noodle", "A siren screams toward you, then drops in pitch the second it passes.", {"id": "claim"}),
    ("pip", "But the driver hears one steady note the whole time.", {"id": "fact"}),
    ("noodle", "Same siren, two different pitches?", {"id": "shock"}),
    ("pip", "Sound travels in waves. The moving siren chases its own waves forward.", {"id": "test", "caption": "It chases its own waves."}),
    ("pip", "Ahead, the waves bunch up, so the pitch is higher. Behind, they stretch, so it is lower.", {"id": "build"}),
    ("noodle", "So the pitch flips the moment it reaches me?", {"id": "ask"}),
    ("pip", "Exactly. The shift is f-prime equals f times v over v plus or minus the source speed.", {"id": "slam", "caption": "One tidy formula."}),
    ("noodle", "The motion rewrites the frequency?", {"id": "wow"}),
    ("pip", "Yes. It is the Doppler effect, named for Christian Doppler in 1842.", {"id": "why"}),
    ("noodle", "So the siren never actually changed its note?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

EQS = {"dop": r"$f' = f\,\dfrac{v}{v \pm v_s}$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
CSND = 230.0                                    # drawn wave speed (px/s)
VSRC = 150.0                                    # drawn source speed (px/s), exaggerated so bunching reads


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "waves"), s("test") + 1.4), _wt(("build", "bunch"), s("build") + 1.0),
            _wt(("build", "stretch"), s("build") + 3.0), _wt(("slam", "shift"), s("slam") + 0.8),
            _wt(("why", "doppler"), s("why") + 1.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.20, 540, 620),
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
        B.red_arrow(ctx, 710, 560, -2.3, t, L=95)


# ---- the Doppler card ------------------------------------------------------------------------------
def _srcx(t, tl):
    s = tl.s
    return lerp(-320.0, 450.0, ease(clamp(prog(t, s("test") - 0.2, s("wow")), 0, 1)))        # drives past the listener


def siren_card(ctx, t, tl, a):
    """An ambulance drives across; its sound rings bunch ahead (higher) and stretch behind (lower)."""
    if a < 0.03:
        return
    s = tl.s
    t0 = s("test") - 0.2
    sx = _srcx(t, tl)
    obsx = 360.0                                                               # the listener's spot
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.13, 0.20, 0.30), (0.09, 0.15, 0.24), -360, 360)
    ctx.rectangle(-470, 120, 940, 90); ctx.set_source_rgb(0.22, 0.24, 0.28); ctx.fill()        # road
    ctx.save(); ctx.set_dash([26, 20]); ctx.move_to(-470, 165); ctx.line_to(470, 165)
    ctx.set_source_rgba(1, 1, 0.7, 0.5); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    # wavefronts: each emitted T ago from where the siren then was
    Tm = 0.34
    for k in range(1, 9):
        te = t - k * Tm
        if te < t0:
            continue
        cx = _srcx(te, tl)
        r = CSND * (t - te)
        ahead = cx < sx                                                        # ring centre behind the siren -> this ring is ahead... (centre left of source)
        col = (0.40, 0.72, 0.95)
        ctx.arc(cx, 40, r, 0, 2 * math.pi)
        ctx.set_source_rgba(*col, max(0.12, 0.7 - 0.07 * k)); ctx.set_line_width(4); ctx.stroke()
    # the ambulance (box with a flashing light), sitting on the road
    ctx.save(); ctx.translate(sx, 40)
    D.rrect(ctx, -52, -34, 104, 56, 12); ctx.set_source_rgb(0.95, 0.96, 0.98); ctx.fill()
    ctx.rectangle(-52, -6, 104, 28); ctx.set_source_rgb(0.86, 0.90, 0.95); ctx.fill()
    ctx.move_to(-8, -18); ctx.line_to(8, -18); ctx.move_to(0, -26); ctx.line_to(0, -10)
    ctx.set_source_rgb(0.85, 0.20, 0.22); ctx.set_line_width(7); ctx.stroke()                  # red cross
    blink = 0.5 + 0.5 * math.sin(t * 16)
    ctx.arc(34, -42, 9, 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.25, 0.25, 0.4 + 0.6 * blink); ctx.fill()
    for wx in (-30, 30):
        ctx.arc(wx, 26, 13, 0, 2 * math.pi); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
    ctx.restore()
    # the listener
    ctx.save(); ctx.translate(obsx, 70)
    ctx.arc(0, 0, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.33, 0.78, 0.74); ctx.fill()
    ctx.restore()
    # pitch meter at the listener: high while approaching, drops after it passes
    passed = ease(clamp((sx - obsx + 60) / 120.0, 0, 1))
    pm = lerp(1.0, 0.25, passed)
    D.rrect(ctx, obsx - 16, -210, 32, 190, 10); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    D.rrect(ctx, obsx - 16, -20 - 185 * pm, 32, 185 * pm, 10); ctx.set_source_rgb(*(TEAL if pm > 0.6 else CORAL)); ctx.fill()
    D.label(ctx, "PITCH", obsx, -238, size=26, fg=INK, bg=WHITE, alpha=min(1, a))
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    kb = min(1, prog(t, s("build") + 0.8, s("build") + 1.2))
    if s("build") < t < s("ask") and kb > 0.03:
        D.label(ctx, "STRETCHED → LOWER", -210, -300, size=30, fg=INK, bg=CORAL, alpha=kb)   # behind (left)
        D.label(ctx, "BUNCHED → HIGHER", 210, -300, size=30, fg=INK, bg=TEAL, alpha=kb)       # ahead (right)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    siren_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("why") + 0.15, s("why") + 0.5))))
    B.eq_card(ctx, t, s("why") + 0.3, s("loop") - 0.1, B.EQ["dop"], cy=600, maxw=460, sub="Doppler shift: − toward, + away")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
