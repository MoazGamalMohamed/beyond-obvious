"""BO-125 (Mon Mar 29 2027): hold a finger close, look past it at the wall, and it turns see-through.

Claim (try it): hold a finger ~10 cm in front of your nose, focus on the far wall: you see two ghostly,
transparent fingers, and the wall shows right through them.
Reason: your eyes are ~6 cm apart, so each sees the near finger in a different place against the wall. Aimed at
the wall, the two eyes' views don't line up for the finger (physiological diplopia: two images). Where the left
eye sees finger, the right eye sees wall, and the brain blends the two views into one picture, so each finger
image is half finger, half wall: see-through. Close one eye and the finger turns solid again.
Sources: Howard & Rogers, Binocular Vision and Stereopsis (OUP), physiological diplopia and binocular fusion/rivalry.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-125", hook="YOUR FINGER IS\n*SEE-THROUGH*. TRY IT", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="Can you see through your own finger? 👇", cap_y=1330, cta_y=1200,
            next_tease="A raindrop falls a kilometer. Why doesn't it hurt?")

SCRIPT = [
    ("noodle", "Hold a finger close to your nose, then look at the wall behind it.", {"id": "claim"}),
    ("pip", "Two fingers appear, and you can see the wall right through them.", {"id": "fact"}),
    ("noodle", "My finger went invisible? Is it a ghost now?", {"id": "shock"}),
    ("pip", "Now close one eye. The finger turns solid again.", {"id": "test"}),
    ("pip", "Your eyes sit a few centimeters apart, so each one sees your finger in a different spot.", {"id": "build"}),
    ("noodle", "So one eye sees finger, the other sees wall?", {"id": "ask"}),
    ("pip", "Yes. Your brain blends both pictures into one, so each finger is half finger, half wall.", {"id": "slam"}),
    ("noodle", "My brain is mixing two photos together!", {"id": "wow"}),
    ("pip", "It's called binocular fusion. Seeing double up close is normal, your brain usually ignores it.", {"id": "why", "caption": "Binocular fusion: two eyes, one blended picture."}),
    ("noodle", "Wait. So which eye is my brain trusting right now?", {"id": "loop"}),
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
    return [_wt(("fact", "two"), s("fact") + 0.3), _wt(("test", "solid"), s("test") + 2.2),
            _wt(("build", "spot"), s("build") + 4.6), _wt(("slam", "blends"), s("slam") + 1.4),
            _wt(("why", "fusion"), s("why") + 1.3)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.26, 540, 560),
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
    D.vgrad(ctx, (0.90, 0.85, 0.97), (0.97, 0.95, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.94, 0.91, 0.98); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.60, 0.52, 0.58); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


SKIN = (0.98, 0.78, 0.60)


def _wall(ctx):
    """Patterned wall: colourful brick rows, so 'see-through' reads clearly."""
    cols = [(0.85, 0.40, 0.35), (0.95, 0.70, 0.30), (0.40, 0.65, 0.90), (0.45, 0.78, 0.50)]
    for r in range(9):
        for c in range(7):
            x = -470 + c * 150 + (75 if r % 2 else 0); y = -370 + r * 90
            D.rrect(ctx, x, y, 140, 80, 8); ctx.set_source_rgb(*cols[(r + c) % 4]); ctx.fill()


def _finger(ctx, x, alpha):
    ctx.save(); ctx.translate(x, 0)
    D.rrect(ctx, -55, -230, 110, 560, 55)
    ctx.set_source_rgba(*SKIN, alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, -35, -210, 70, 80, 30); ctx.set_source_rgba(1.0, 0.90, 0.85, alpha); ctx.fill()   # nail
    ctx.restore()


def view_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tf = _wt(("fact", "two"), s("fact") + 0.3)
    ts = _wt(("test", "solid"), s("test") + 2.2)
    _panel(ctx, a); _clip(ctx); _wall(ctx)
    if t < tf:
        _finger(ctx, 0, 1.0); lab = "LOOK AT THE WALL"
    elif t < s("test") + 0.8:
        sp = 150 * ease(prog(t, tf, tf + 0.6))
        _finger(ctx, -sp, 0.5); _finger(ctx, sp, 0.5); lab = "TWO SEE-THROUGH FINGERS"
    else:
        k = ease(prog(t, ts - 0.4, ts))
        _finger(ctx, -150 * (1 - k), 0.5 + 0.5 * k); lab = "ONE EYE SHUT: SOLID"
    ctx.restore()
    D.label(ctx, lab, 0, -300, size=40, fg=WHITE, bg=INK)
    ctx.restore()


def top_card(ctx, t, tl, a):
    """Top-down: two eyes at the bottom, finger near, wall far; each eye's sightline past the finger."""
    if a < 0.03:
        return
    s = tl.s
    tsp = _wt(("build", "spot"), s("build") + 4.6)
    tb = _wt(("slam", "blends"), s("slam") + 1.4)
    _panel(ctx, a, (0.97, 0.97, 1.0))
    if t < s("slam"):
        ctx.rectangle(-400, -300, 800, 40); ctx.set_source_rgb(0.85, 0.40, 0.35); ctx.fill()
        D.label(ctx, "WALL", 0, -330, size=30, fg=INK, bg=WHITE)
        ex = [(-90, 250), (90, 250)]
        for (x, y), col in zip(ex, [(0.95, 0.30, 0.30), (0.20, 0.45, 0.95)]):
            ctx.arc(x, y, 34, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=5)
            ctx.arc(x, y - 10, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(0, 60, 30, 0, 2 * math.pi); D.fill_stroke(ctx, SKIN, lw=5)       # finger (top view)
        D.label(ctx, "FINGER", 110, 60, size=28, fg=INK, bg=WHITE)
        k = ease(prog(t, s("build") + 0.8, tsp))
        for (x, y), col in zip(ex, [(0.95, 0.30, 0.30), (0.20, 0.45, 0.95)]):
            ex_, ey_ = x + (0 - x) * 2.9, y + (60 - y) * 2.9      # through the finger to the wall (~y=-300)
            ctx.move_to(x, y - 30); ctx.line_to(lerp(x, ex_, k), lerp(y - 30, -260, k))
            ctx.set_source_rgb(*col); ctx.set_line_width(7); ctx.stroke()
            if k > 0.95:
                ctx.arc(ex_, -280, 26, 0, 2 * math.pi); ctx.set_source_rgba(*SKIN, 0.9); ctx.fill()
        if t > tsp:
            D.label(ctx, "EACH EYE: A DIFFERENT SPOT", 0, 170, size=32, fg=INK, bg=YELLOW)
    else:
        # blend: left-eye photo + right-eye photo = see-through
        for j, (x, fx) in enumerate([(-300, 40), (0, -40)]):
            ctx.save(); ctx.translate(x - 30 if j == 0 else 0, 0)
            ctx.restore()
        def mini(cx, fx, alpha, lab):
            ctx.save(); ctx.translate(cx, -20); ctx.scale(0.27, 0.27)
            ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip(); _wall(ctx)
            if alpha is None:
                _finger(ctx, -150, 0.5); _finger(ctx, 150, 0.5)
            else:
                _finger(ctx, fx, 1.0)
            ctx.restore(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
            ctx.restore()
            D.label(ctx, lab, cx, 110, size=26, fg=INK, bg=WHITE)
        mini(-300, 150, 1, "LEFT EYE"); D.text(ctx, "+", -150, 0, 70, color=INK)
        mini(0, -150, 1, "RIGHT EYE")
        if t > tb:
            D.text(ctx, "=", 150, 0, 70, color=INK); mini(300, 0, None, "YOUR BRAIN")
            D.label(ctx, "HALF FINGER, HALF WALL", 0, 250, size=36, fg=WHITE, bg=TEAL)
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    _panel(ctx, a); _clip(ctx); _wall(ctx); _finger(ctx, -150, 0.5); _finger(ctx, 150, 0.5); ctx.restore()
    D.label(ctx, "BINOCULAR FUSION", 0, -260, size=54, fg=WHITE, bg=INK)
    D.label(ctx, "2 EYES → 1 BLENDED PICTURE", 0, -180, size=34, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    view_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    top_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
