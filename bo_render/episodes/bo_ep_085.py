"""BO-085 (Wed Feb 17 2027): why a wet dog shakes at exactly the speed it does.

Claim: a wet dog shakes off about 70% of the water in its fur in ~4 s, twisting ~4.5 times per second.
Small animals must shake faster: a drop leaves the fur only when the centripetal acceleration of the
twisting body, a = omega^2 R, beats the drop's adhesion. A smaller radius R needs a larger omega, so a mouse
shakes ~27 Hz, a Labrador ~4.5 Hz, a grizzly ~4 Hz. Loose skin whips through a larger arc than the body,
boosting the fling.
Sources: Dickerson, Mills, Hu, J. R. Soc. Interface 9, 3208 (2012), "Wet mammals shake at tuned frequencies".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-085", hook="A WET DOG IS DRY\nIN *SECONDS*. HOW?", hook_out=2.0, hook_y=250, bpm=116,
            peak="slam", cta_mark="why", comment="Why can't we shake dry like a dog? 👇", cap_y=1330, cta_y=1200,
            next_tease="Put spin on a ball and it bends sideways in mid-air. What pushes it?")

SCRIPT = [
    ("noodle", "A wet dog shakes off most of the water in its fur in just seconds.", {"id": "claim"}),
    ("pip", "About seventy percent in four seconds, twisting four times a second.", {"id": "fact"}),
    ("noodle", "Four times a second? That's so fast!", {"id": "shock"}),
    ("pip", "A mouse shakes twenty seven times a second. A bear, only about four.", {"id": "test", "caption": "Mouse 27, dog 4, bear 4 per second."}),
    ("pip", "A drop only flies off when the twist flings it harder than it clings to the fur.", {"id": "build"}),
    ("noodle", "So a small body has to whip around faster to fling it?", {"id": "ask"}),
    ("pip", "Exactly. The fling grows with spin squared times size. Small body, faster shake.", {"id": "slam", "caption": "Small body, faster shake."}),
    ("noodle", "So every animal shakes at just the speed its size needs?", {"id": "wow"}),
    ("pip", "Yes, and loose skin swings farther than the body, flinging drops harder.", {"id": "why", "caption": "Loose skin flings harder."}),
    ("noodle", "So that's how a soaking dog gets dry in seconds?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"a": r"$a=\omega^{2}R$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
WATER = (0.45, 0.75, 1.0)
FUR = (0.80, 0.60, 0.36)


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


def _drops(ctx, cx, cy, R, ang, t, k, n=10, seed=0):
    """Drops leaving a twisting body tangentially (fling), k = how far the fling has gone."""
    for i in range(n):
        a0 = ang + i * 2 * math.pi / n
        ph = ((t * 1.6 + i * 0.37 + seed) % 1.0) * k
        px, py = cx + R * math.cos(a0), cy + R * math.sin(a0)
        tx, ty = -math.sin(a0), math.cos(a0)
        sgn = 1 if i % 2 else -1
        dx, dy = px + sgn * tx * 160 * ph + math.cos(a0) * 60 * ph, py + sgn * ty * 160 * ph + math.sin(a0) * 60 * ph
        ctx.arc(dx, dy, 14 * (1 - 0.3 * ph), 0, 2 * math.pi); ctx.set_source_rgba(*WATER, min(1, 1.3 * (1 - ph)) * min(1, k * 1.5)); ctx.fill()


def shake_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(0.10, 0.20, 0.30); ctx.fill()
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    tm = _wt(("test", "mouse"), s("test") + 1.2); tb = _wt(("test", "bear"), s("test") + 3.0)
    row = ease(clamp(prog(t, s("test"), s("test") + 0.5), 0, 1)) * (1 - ease(clamp(prog(t, s("build") + 0.1, s("build") + 0.5), 0, 1)))
    # phase 1 (fact/shock): one big dog shaking, drops flying
    solo = 1 - ease(clamp(prog(t, s("test") - 0.1, s("test") + 0.3), 0, 1))
    if solo > 0.03 and t < s("test") + 0.4:
        rot = 0.32 * math.sin(2 * math.pi * 4.5 * t / 2.2)
        B.emoji(ctx, "🐕", 0, 20, 330, rot=rot, alpha=solo)
        _drops(ctx, 0, 20, 190, t * 1.3, t, solo, n=14)
        kl = min(1, prog(t, s("fact") + 0.6, s("fact") + 1.0)) * solo
        if kl > 0.03:
            D.label(ctx, "~70% of the water off in ~4 s", 0, -290, size=34, fg=INK, bg=WATER, alpha=kl)
            D.label(ctx, "~4.5 twists per second", 0, 290, size=34, fg=INK, bg=YELLOW, alpha=kl)
    # phase 2 (test): mouse / dog / bear with true shake rates (wiggle speed exaggerated by size)
    if row > 0.03:
        items = [("🐭", -300, 120, 9.0, "27 / s", tm), ("🐕", 0, 210, 4.5, "4.5 / s", s("test")), ("🐻", 300, 290, 3.2, "4 / s", tb)]
        for ch, x, sz, fv, lab, t0 in items:
            k = ease_out_back(prog(t, t0, t0 + 0.35))
            if k < 0.03:
                continue
            B.emoji(ctx, ch, x, 30, sz, k=k, rot=0.28 * math.sin(2 * math.pi * fv * t / 1.6), alpha=row)
            D.label(ctx, lab, x, 250, size=38, fg=INK, bg=YELLOW, alpha=row * min(1, k))
        D.label(ctx, "shakes per second", 0, -290, size=34, fg=WHITE, bg=(0.18, 0.30, 0.42), alpha=row)
    # phase 3 (build -> why): cross-section of a twisting body, drops flung off tangentially
    cs = ease(clamp(prog(t, s("build") + 0.2, s("build") + 0.6), 0, 1)) * (1 - ease(clamp(prog(t, s("loop") - 0.2, s("loop") + 0.1), 0, 1)))
    if cs > 0.03:
        small = ease(clamp(prog(t, _wt(("slam", "squared"), s("slam") + 1.4), _wt(("slam", "squared"), s("slam") + 1.4) + 0.6), 0, 1))
        R = lerp(190, 110, small)
        om = lerp(2.0, 4.6, small)
        ang = 0.9 * math.sin(2 * math.pi * om * t / 2.0)
        skin = ease(clamp(prog(t, _wt(("why", "skin"), s("why") + 0.8), _wt(("why", "skin"), s("why") + 0.8) + 0.4), 0, 1))
        ctx.save(); ctx.translate(0, 30); ctx.rotate(ang)
        if skin > 0.03:
            ctx.arc(0, 0, R + 34, 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.80, 0.55, 0.45 * skin * cs); ctx.fill()
        ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgba(*FUR, cs); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, cs); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(R * 0.55, 0); ctx.line_to(R, 0); ctx.set_source_rgba(*INK, 0.6 * cs); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
        B.emoji(ctx, "🐕", 0, 30, R * 1.1, rot=ang, alpha=cs)
        D.text(ctx, "R", R * 0.8 * math.cos(ang), 30 + R * 0.8 * math.sin(ang) - 26, 44, WHITE, alpha=cs)
        _drops(ctx, 0, 30, R + (34 * skin), ang, t, cs, n=12, seed=0.5)
        lab = "big body: slow twist is enough" if small < 0.5 else "small body: must twist faster"
        D.label(ctx, "fling beats cling → drop flies", 0, -290, size=34, fg=INK, bg=WATER, alpha=cs * (1 - small))
        if small > 0.03:
            D.label(ctx, "small body: must twist faster", 0, -290, size=34, fg=INK, bg=YELLOW, alpha=cs * small * (1 - skin))
        if skin > 0.03:
            D.label(ctx, "loose skin swings farther", 0, -290, size=34, fg=INK, bg=(0.95, 0.80, 0.55), alpha=cs * skin)
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    shake_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))
    B.eq_card(ctx, t, s("wow"), s("why") + 0.3, B.EQ["a"], cy=560, maxw=380, sub="centripetal fling")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
