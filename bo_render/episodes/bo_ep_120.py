"""BO-120 (Wed Mar 24 2027): a spinning top refuses to fall over (gyroscopic precession).

Claim: a top that topples instantly when it stands still stays up while it spins, its axis slowly circling.
Reason: a spinning top carries angular momentum L = I*omega along its axis. Gravity's pull on the tilted top
is a torque that would tip it; for a spinning body that torque changes the DIRECTION of L sideways instead of
tipping it, so the axis swings round in a slow circle (precession) at Omega = m g r / (I omega).
Faster spin -> slower precession; as friction slows the spin, the circling speeds up, wobbles and it falls.
Sources: Feynman Lectures on Physics Vol. I, ch. 20 (the gyroscope); Halliday-Resnick, Fundamentals of Physics.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-120", hook="WHY A SPINNING TOP\n*WON'T* FALL OVER", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Why does spinning keep it upright? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why do some planes leave white trails, and some none?")

SCRIPT = [
    ("noodle", "Stand a top on its point and it falls over instantly.", {"id": "claim"}),
    ("pip", "Spin it, and it stands up on that tiny point for a whole minute.", {"id": "fact"}),
    ("noodle", "Gravity is still pulling it! Why doesn't it fall?", {"id": "shock"}),
    ("pip", "Watch it closely. It leans, but the lean slowly goes around in a circle.", {"id": "test"}),
    ("pip", "A spinning top carries spin along its axis. Gravity tries to tip that axis over.", {"id": "build"}),
    ("noodle", "And it just refuses?", {"id": "ask"}),
    ("pip", "For a spinning thing, that tug turns the axis sideways instead of down. So it circles.", {"id": "slam"}),
    ("noodle", "It dodges the fall, over and over!", {"id": "wow"}),
    ("pip", "It's called precession. The faster it spins, the slower it circles, and the longer it stays up.", {"id": "why", "caption": "Precession: faster spin, slower circling."}),
    ("noodle", "Wait. So why does it wobble right before it falls?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"P": r"$\Omega = \dfrac{m\,g\,r}{I\,\omega}$"}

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
    return [_wt(("fact", "spin"), s("fact") + 0.2), _wt(("test", "circle"), s("test") + 3.0),
            _wt(("build", "tip"), s("build") + 3.6), _wt(("slam", "sideways"), s("slam") + 2.8),
            _wt(("why", "precession"), s("why") + 0.9)]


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
    D.vgrad(ctx, (0.98, 0.90, 0.78), (1.00, 0.97, 0.92), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.99, 0.93, 0.84); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.70, 0.62, 0.55); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


TOPC = [(0.92, 0.25, 0.30), (0.98, 0.80, 0.20), (0.25, 0.55, 0.95), (0.30, 0.78, 0.45)]
FLOOR_Y = 230


def _top(ctx, tilt, az, spin, scale=1.25):
    """Top on its tip at (0, FLOOR_Y): axis tilted by `tilt`, leaning toward azimuth `az` (seen in perspective)."""
    lx = math.sin(tilt) * math.cos(az)          # sideways lean on screen
    ly = math.sin(tilt) * math.sin(az) * 0.35   # depth -> small vertical squash
    ang = math.atan2(lx, math.cos(tilt) - ly)
    ctx.save(); ctx.translate(0, FLOOR_Y); ctx.rotate(ang); ctx.scale(scale, scale)
    # body: cone up to a wide disc, then a dome, then the handle
    ctx.move_to(0, 0); ctx.line_to(-130, -150); ctx.curve_to(-130, -230, 130, -230, 130, -150); ctx.close_path()
    ctx.set_source_rgb(*TOPC[0]); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for j in range(6):                           # spinning stripes
        x = ((spin * 90 + j * 60) % 360) - 180
        ctx.rectangle(x * 0.8, -240, 26, 240); ctx.set_source_rgb(*TOPC[1 + j % 3]); ctx.fill()
    ctx.restore()
    ctx.move_to(0, 0); ctx.line_to(-130, -150); ctx.curve_to(-130, -230, 130, -230, 130, -150); ctx.close_path()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_join(1); ctx.stroke()
    D.rrect(ctx, -16, -300, 32, 100, 12); D.fill_stroke(ctx, (0.35, 0.30, 0.28), lw=6)
    ctx.restore()
    return ang


def _floor(ctx):
    ctx.rectangle(-440, FLOOR_Y, 880, 200); ctx.set_source_rgb(0.86, 0.74, 0.60); ctx.fill()
    ctx.move_to(-440, FLOOR_Y); ctx.line_to(440, FLOOR_Y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def top_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tf = _wt(("fact", "spin"), s("fact") + 0.2)
    _panel(ctx, a, (0.97, 0.98, 1.0))
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    _floor(ctx)
    if t < tf:                                   # standing still: tips straight over
        fall = ease(prog(t, 0.9, 1.6)) * 1.35
        _top(ctx, 0.08 + fall, 0.0, 0.0)
        lab, col = "NOT SPINNING: FALLS", CORAL
    else:
        tt = t - tf
        az = 1.1 * tt                            # slow precession
        _top(ctx, 0.28, az, 14 * tt)
        # tip-path ellipse of the handle (precession circle)
        if t > s("test"):
            k = ease(prog(t, s("test") + 0.4, s("test") + 1.2))
            ctx.save(); ctx.translate(0, FLOOR_Y - 375 * math.cos(0.28)); ctx.scale(1, 0.35)
            ctx.arc(0, 0, 375 * math.sin(0.28), 0, 2 * math.pi * k); ctx.restore()
            ctx.set_source_rgba(*TEAL, 0.9); ctx.set_line_width(6); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
        lab, col = ("SPINNING: STAYS UP", TEAL)
    ctx.restore()
    D.label(ctx, lab, 0, -300, size=40, fg=WHITE, bg=col)
    if t > s("test") + 1.2 and t < s("build"):
        D.label(ctx, "THE LEAN GOES AROUND", 0, 310, size=36, fg=INK, bg=YELLOW)
    ctx.restore()


def force_card(ctx, t, tl, a):
    """Arrows: spin axis (L), gravity's tug (down), and the sideways turn it causes."""
    if a < 0.03:
        return
    s = tl.s
    tb = _wt(("build", "tip"), s("build") + 3.6)
    ts = _wt(("slam", "sideways"), s("slam") + 2.8)
    _panel(ctx, a, (0.97, 0.98, 1.0))
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    _floor(ctx)
    tt = t - s("build")
    az = 1.1 * tt if t > ts else 0.0
    ang = _top(ctx, 0.28, az, 14 * tt, scale=1.1)
    ctx.restore()
    # spin axis arrow
    hx, hy = 365 * math.sin(ang), FLOOR_Y - 365 * math.cos(ang)
    def arrow(x0, y0, x1, y1, col, w=12):
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
        an = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(x1 + 30 * math.cos(an), y1 + 30 * math.sin(an))
        ctx.line_to(x1 + 26 * math.cos(an + 2.3), y1 + 26 * math.sin(an + 2.3))
        ctx.line_to(x1 + 26 * math.cos(an - 2.3), y1 + 26 * math.sin(an - 2.3)); ctx.close_path(); ctx.fill()
    arrow(0.55 * hx, FLOOR_Y + 0.55 * (hy - FLOOR_Y), hx * 1.15, FLOOR_Y + 1.15 * (hy - FLOOR_Y), (0.20, 0.45, 0.95))
    D.label(ctx, "SPIN AXIS", hx * 1.15 + 20, FLOOR_Y + 1.15 * (hy - FLOOR_Y) - 50, size=32, fg=WHITE, bg=(0.20, 0.45, 0.95))
    if t > tb:
        cx, cy = 0.5 * hx, FLOOR_Y - 150
        arrow(cx, cy, cx, cy + 170, (0.92, 0.20, 0.20))
        D.label(ctx, "GRAVITY TRIES TO TIP IT", -150, -300, size=34, fg=WHITE, bg=CORAL)
    if t > ts:
        ctx.save(); ctx.translate(0, FLOOR_Y - 365 * math.cos(0.28)); ctx.scale(1, 0.35)
        ctx.arc(0, 0, 365 * math.sin(0.28) + 40, 0.3, 2.6); ctx.restore()
        ctx.set_source_rgb(*TEAL); ctx.set_line_width(10); ctx.stroke()
        D.label(ctx, "SO IT TURNS SIDEWAYS", 0, 310, size=38, fg=WHITE, bg=TEAL)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    top_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    force_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") + 0.5, B.EQ["P"], cy=560, maxw=520, sub="faster spin, slower circling")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
