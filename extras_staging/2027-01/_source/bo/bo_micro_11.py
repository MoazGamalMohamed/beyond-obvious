"""BO-M11 (6-7 s micro, January 2027): how far away the horizon is.

Fact: standing on a beach with your eyes ~1.7 m above the sea, the horizon is only about 4.7 km
away (d ~ 3.57 * sqrt(h) km, h in metres), because Earth's surface curves away below your line of sight.
Source: standard geometric horizon d = sqrt(2 R h), R = 6,371 km (e.g. NOAA / Britannica "horizon").
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M11", hook="HOW FAR IS\nTHE *HORIZON*?", hook_out=1.7, hook_y=250, bpm=104, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "How far away is the horizon?", {"id": "q"}),
    ("pip", "On a beach? Only about five kilometres.", {"id": "a"}),
    ("pip", "Then Earth curves away below it.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding", 0.6), ("why", "whoosh", -0.3)]
SHAKES = [("a", 0.8, 6)]
WT = {}
R = 1500.0   # drawing radius of the Earth arc (exaggerated curvature)
EC = (540, 2470)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "five"), K.seg(tl, "a")[0] + 0.8), K.seg(tl, "why")[0] + 0.4]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("neutral", "chin"), a_pose=("shocked", "point_r"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.55, 0.78, 1.0), (1.0, 0.90, 0.74), 0, H)


def back(ctx, t, tl):
    pass


CARD = (50, 420, 980, 830)                                         # x, y, w, h of the scene card


def screen(ctx, t, tl):
    import cairo
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    cx, cy = EC
    x0, y0, cw, chh = CARD
    D.rrect(ctx, x0 + 8, y0 + 10, cw, chh, 44); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.save(); D.rrect(ctx, x0, y0, cw, chh, 44); ctx.clip()
    D.vgrad(ctx, (0.42, 0.70, 1.0), (1.0, 0.86, 0.66), y0, y0 + chh)
    K.glow(ctx, 860, y0 + 160, 220, col=(1.0, 0.92, 0.55), a=0.7)
    g = cairo.RadialGradient(cx, cy, R * 0.6, cx, cy, R)          # the sea: a big curved Earth
    g.add_color_stop_rgb(0, 0.04, 0.20, 0.50); g.add_color_stop_rgb(1, 0.22, 0.60, 0.92)
    ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.arc(cx, cy, R, math.pi * 1.2, math.pi * 1.8); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(8); ctx.stroke()
    for i in range(9):                                               # wave glints
        ang = -math.pi / 2 + (i - 4) * 0.07 + 0.01 * math.sin(t * 2 + i)
        x = cx + (R - 34) * math.cos(ang); y = cy + (R - 34) * math.sin(ang)
        ctx.move_to(x - 24, y); ctx.curve_to(x - 8, y - 11, x + 8, y - 11, x + 24, y)
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.stroke()
    # viewer standing on the left of the arc
    va = -math.pi / 2 - 0.25
    vx = cx + R * math.cos(va); vy = cy + R * math.sin(va)
    ex, ey = vx + 10, vy - 190                                     # eye height (exaggerated)
    B.emoji(ctx, "🧍", vx, vy - 105, 220)
    # tangent point: where the line of sight just grazes the sea
    d = math.hypot(ex - cx, ey - cy)
    base = math.atan2(ey - cy, ex - cx)
    ta = base + math.acos(R / d)
    tx = cx + R * math.cos(ta); ty = cy + R * math.sin(ta)
    k = ease(prog(t, a0, a0 + 0.9))
    if k > 0.01:
        sx, sy = lerp(ex, tx, k), lerp(ey, ty, k)
        ctx.move_to(ex, ey); ctx.line_to(sx, sy)
        ctx.set_source_rgba(*YELLOW, end); ctx.set_line_width(9); ctx.set_dash([26, 16]); ctx.stroke(); ctx.set_dash([])
        if k > 0.98:
            ctx.arc(tx, ty, 16, 0, 2 * math.pi); ctx.set_source_rgba(*RED, end); ctx.fill()
    # why: things beyond drop out of sight (a ship sinking below the curve)
    if t >= w0 - 0.1:
        kw = ease(prog(t, w0, w1)) * end
        sa = ta + 0.005 + 0.05 * kw
        shx = cx + (R + 2) * math.cos(sa); shy = cy + (R + 2) * math.sin(sa)
        ctx.save(); ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.rectangle(W, 0, -W, H); ctx.clip()   # hide below the sea
        B.emoji(ctx, "🚢", shx, shy - 70 + 110 * kw, 200, rot=sa + math.pi / 2)
        ctx.restore()
    ctx.restore()
    D.rrect(ctx, x0, y0, cw, chh, 44); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(8); ctx.stroke()
    tf = WT.get(("a", "five"), a0 + 0.8)
    kn = ease_out_back(prog(t, tf - 0.15, tf + 0.25)) * end
    K.big_number(ctx, "~5 KM", 560, 560, 150, kn, fg=YELLOW, sub="TO THE HORIZON")
    if t >= w0 - 0.1:
        kl = ease_out_back(prog(t, w0 + 0.2, w0 + 0.55)) * end
        if kl > 0.03:
            ctx.save(); ctx.translate(560, 1150); ctx.scale(kl, kl); ctx.rotate(0.03)
            D.label(ctx, "EARTH CURVES AWAY", 0, 0, 52, INK, WHITE); ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
