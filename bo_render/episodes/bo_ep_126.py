"""BO-126 (Tue Mar 30 2027): a raindrop falls a kilometre, so why doesn't it hit like a bullet? (terminal velocity)

Claim: dropped from ~1 km with no air, a drop would reach v = sqrt(2 g h) = sqrt(2 x 9.8 x 1000) ~ 140 m/s
(~500 km/h). Real raindrops land at only about 2-9 m/s (largest ~5 mm drops ~9 m/s).
Reason: air drag grows with speed (roughly as v^2). As the drop speeds up, drag rises until it equals the
drop's weight; then the net force is zero and the speed stops growing: terminal velocity
v_t = sqrt(2 m g / (rho A C_d)). A light drop with a big surface for its weight has a low v_t.
Sources: Gunn & Kinzer, J. Meteorol. 6, 243 (1949), terminal velocity of water droplets; standard drag law.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-126", hook="A RAINDROP FALLS 1 km.\nWHY ISN'T IT A *BULLET*?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="How fast does a raindrop actually fall? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does one drop of water work like a magnifying glass?")

SCRIPT = [
    ("noodle", "Raindrops fall from a whole kilometer up. Why don't they hurt like bullets?", {"id": "claim"}),
    ("pip", "With no air, a drop from that high would hit at about five hundred kilometers an hour.", {"id": "fact"}),
    ("noodle", "Five hundred? Rain would be deadly!", {"id": "shock"}),
    ("pip", "But real raindrops land at about thirty. Slower than a bicycle downhill.", {"id": "test"}),
    ("pip", "As a drop falls faster, the air pushes back harder. That push is called drag.", {"id": "build"}),
    ("noodle", "So the air fights the fall?", {"id": "ask"}),
    ("pip", "Until drag pushes up exactly as hard as gravity pulls down. Then it stops speeding up.", {"id": "slam"}),
    ("noodle", "So every raindrop has a speed limit!", {"id": "wow"}),
    ("pip", "It's called terminal velocity. Light drops with lots of surface hit a low limit.", {"id": "why", "caption": "Terminal velocity: drag balances weight."}),
    ("noodle", "Wait. So what about hailstones?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"V": r"$v_t = \sqrt{\dfrac{2\,m\,g}{\rho\,A\,C_d}}$"}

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
    return [_wt(("fact", "hour"), s("fact") + 4.0), _wt(("test", "thirty"), s("test") + 2.0),
            _wt(("build", "drag"), s("build") + 4.2), _wt(("slam", "stops"), s("slam") + 4.0),
            _wt(("why", "terminal"), s("why") + 0.8)]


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
    D.vgrad(ctx, (0.62, 0.72, 0.86), (0.86, 0.90, 0.96), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.80, 0.85, 0.92); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.45, 0.55, 0.45); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


DROP = (0.30, 0.60, 0.95)


def _drop(ctx, x, y, r):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -1.5 * r); ctx.curve_to(0.9 * r, -0.4 * r, r, 0.2 * r, r, 0.35 * r)
    ctx.arc(0, 0.35 * r, r, 0, math.pi); ctx.curve_to(-r, 0.2 * r, -0.9 * r, -0.4 * r, 0, -1.5 * r)
    D.fill_stroke(ctx, DROP, lw=max(3, r * 0.12))
    ctx.arc(-0.35 * r, 0.1 * r, 0.22 * r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.restore()


def _cloud(ctx, x, y, s=1.0):
    for dx, dy, r in [(-70, 10, 55), (0, -20, 70), (75, 10, 55), (0, 25, 50)]:
        ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s + 5, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.fill()
    for dx, dy, r in [(-70, 10, 55), (0, -20, 70), (75, 10, 55), (0, 25, 50)]:
        ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgb(0.97, 0.98, 1.0); ctx.fill()


def fall_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    th = _wt(("fact", "hour"), s("fact") + 4.0)
    tt = _wt(("test", "thirty"), s("test") + 2.0)
    _panel(ctx, a, (0.88, 0.93, 1.0)); _clip(ctx)
    _cloud(ctx, -180, -270, 0.9); _cloud(ctx, 200, -260, 0.8)
    ctx.restore()
    for j, (x, lab, v, col, tshow) in enumerate([(-200, "NO AIR", "≈ 500 km/h", CORAL, th), (200, "REAL AIR", "≈ 30 km/h", TEAL, tt)]):
        if t < s("fact") and j == 0 or t < s("test") and j == 1:
            continue
        t0 = s("fact") if j == 0 else s("test")
        sp = 900 if j == 0 else 160
        y = -180 + ((t - t0) * sp) % 420
        if j == 0:
            for k in range(5):
                ctx.move_to(x, y - 40 - 26 * k); ctx.line_to(x, y - 70 - 26 * k)
                ctx.set_source_rgba(*DROP, 0.5 - 0.1 * k); ctx.set_line_width(10); ctx.stroke()
        _drop(ctx, x, y, 34)
        D.label(ctx, lab, x, 260, size=34, fg=WHITE, bg=col)
        if t > tshow:
            D.label(ctx, v, x, 320, size=36, fg=INK, bg=YELLOW)
    if t < s("fact"):
        D.label(ctx, "FALLS ~1 km", 0, 0, size=46, fg=WHITE, bg=INK)
    ctx.restore()


def force_card(ctx, t, tl, a):
    """Drop with weight arrow (fixed) and drag arrow (grows with speed) + speed-time graph that levels off."""
    if a < 0.03:
        return
    s = tl.s
    td = _wt(("build", "drag"), s("build") + 4.2)
    tsl = _wt(("slam", "stops"), s("slam") + 4.0)
    _panel(ctx, a, (0.95, 0.97, 1.0))
    T0 = s("build") + 0.5; T1 = tsl
    u = clamp((t - T0) / max(T1 - T0, 0.1), 0, 1)
    vfrac = 1 - math.exp(-3.2 * u) if t < tsl else 1.0
    if t >= tsl:
        vfrac = 1.0
    dx = -240
    _drop(ctx, dx, -20, 60)
    def arrow(x, y0, y1, col):
        ctx.move_to(x, y0); ctx.line_to(x, y1); ctx.set_source_rgb(*col); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
        sg = 1 if y1 > y0 else -1
        ctx.move_to(x - 26, y1 - 6 * sg); ctx.line_to(x + 26, y1 - 6 * sg); ctx.line_to(x, y1 + 30 * sg); ctx.close_path(); ctx.fill()
    arrow(dx, 70, 250, (0.92, 0.25, 0.25))
    D.label(ctx, "WEIGHT", dx + 110, 200, size=30, fg=WHITE, bg=(0.92, 0.25, 0.25))
    dl = 180 * vfrac * vfrac if t > s("build") + 0.5 else 0
    if dl > 8:
        arrow(dx, -110, -110 - dl, (0.20, 0.45, 0.95))
        if t > td:
            D.label(ctx, "DRAG", dx + 95, -160, size=30, fg=WHITE, bg=(0.20, 0.45, 0.95))
    # graph
    gx, gy, gw, gh = -20, 200, 400, 420
    ctx.move_to(gx, gy - gh); ctx.line_to(gx, gy); ctx.line_to(gx + gw, gy); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.text(ctx, "speed", gx + 60, gy - gh - 10, 30, color=INK)
    D.text(ctx, "time", gx + gw - 40, gy + 45, 30, color=INK)
    n = 60
    for i in range(n + 1):
        uu = i / n * u
        v = 1 - math.exp(-3.2 * uu)
        x = gx + gw * uu; y = gy - 0.85 * gh * v
        if i == 0:
            ctx.move_to(x, y)
        else:
            ctx.line_to(x, y)
    ctx.set_source_rgb(*TEAL); ctx.set_line_width(9); ctx.stroke()
    if t > tsl:
        ctx.move_to(gx, gy - 0.85 * gh); ctx.line_to(gx + gw, gy - 0.85 * gh); ctx.set_dash([14, 10])
        ctx.set_source_rgb(*CORAL); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
        D.label(ctx, "SPEED LIMIT", gx + gw / 2, gy - 0.85 * gh - 50, size=32, fg=WHITE, bg=CORAL)
        D.label(ctx, "DRAG = WEIGHT", 0, -310, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    fall_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    force_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") + 0.5, B.EQ["V"], cy=560, maxw=520, sub="light drop, big surface: low limit")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
