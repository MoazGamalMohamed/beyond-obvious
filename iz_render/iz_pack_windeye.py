"""IZ-137 'Window' (word origin: Old Norse vindauga, wind eye) - gag: inside a dim Viking longhouse with beams, a
fire pit and shields, a round smoke hole in the roof lets the wind whoosh in at Bruno (horned helmet on, ears
blowing); then the hole grows lashes and an iris, looks at him and winks. Explain: VIND (wind) + AUGA (eye) =
VINDAUGA, which became WINDOW. Payoff: a bright modern window with its curtains blowing in the breeze."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.20, 0.24, 0.34), bot=(0.44, 0.34, 0.30), floor=(0.34, 0.24, 0.18), glow=0.8),
    "hook":    dict(top=(0.36, 0.56, 0.78), bot=(0.72, 0.86, 0.96), floor=(0.24, 0.40, 0.58), glow=1.0),
    "explain": dict(top=(0.96, 0.97, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.74, 0.78, 0.86), glow=0.4),
    "payoff":  dict(top=(0.98, 0.90, 0.70), bot=(1.00, 0.97, 0.88), floor=(0.78, 0.62, 0.44), glow=0.8),
}
WOOD = (0.48, 0.30, 0.18)
SKY = (0.10, 0.14, 0.30)
HX, HY, HR = 560, 470, 120                                           # the smoke hole in the roof
MORPH_U, WINK_U = 0.74, 0.90
COVER_U = 0.86                                                        # cold open: the roof hole is an eye, staring at him


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def shield(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    for k in range(4):
        a = k * math.pi / 4
        ctx.move_to(x + r * math.cos(a), y + r * math.sin(a)); ctx.line_to(x - r * math.cos(a), y - r * math.sin(a))
    ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x, y, r * 0.24, 0, 2 * math.pi); D.fill_stroke(ctx, (0.80, 0.80, 0.84), lw=5)


def roof_eye(ctx, t, u):
    """The round hole; from MORPH_U it becomes an eye (lids, lashes, iris) and winks once."""
    m = _ease((u - MORPH_U) / 0.08)
    wink = math.exp(-((u - WINK_U - 0.03) / 0.015) ** 2)                # a quick close and open
    ctx.save(); ctx.translate(HX, HY)
    ry = HR * (1 - 0.40 * m) * (1 - 0.95 * wink)
    rx = HR * (1 + 0.55 * m)
    ctx.save(); ctx.scale(rx / HR, max(0.02, ry / HR)); ctx.arc(0, 0, HR, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*(SKY if m < 0.5 else (0.98, 0.97, 0.92)))
    ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    if m < 0.5:
        for k in range(5):                                             # stars through the hole
            a = k * 1.3
            ctx.arc(55 * math.cos(a), 45 * math.sin(a * 1.7), 4, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 0.8, 0.8); ctx.fill()
    if m > 0.2 and wink < 0.5:
        lx, ly = -0.35, 0.55                                            # looking down at Bruno
        ctx.save(); ctx.scale(rx / HR, max(0.02, ry / HR)); ctx.arc(0, 0, HR, 0, 2 * math.pi); ctx.restore(); ctx.clip()
        ctx.arc(lx * 50, ly * 40, 62 * m, 0, 2 * math.pi); ctx.set_source_rgb(0.30, 0.56, 0.86); ctx.fill()
        ctx.arc(lx * 50, ly * 40, 30 * m, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(lx * 50 + 12, ly * 40 - 12, 10 * m, 0, 2 * math.pi); ctx.set_source_rgb(*WHITE); ctx.fill()
        ctx.reset_clip()
    if m > 0.2:                                                        # lashes along the top lid
        for k in range(7):
            a = math.pi * (1.15 + 0.7 * k / 6)
            x0, y0 = rx * math.cos(a), ry * math.sin(a)
            ctx.move_to(x0, y0); ctx.line_to(x0 * 1.22, y0 * 1.22 - 26 * m)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def wind(ctx, t, x0, y0, x1, y1, n=5, a=0.7):
    for i in range(n):                                                 # gusts: long white swooshes that fade as they travel
        ph = (t * 1.1 + i / n) % 1.0
        sx = x0 + (x1 - x0) * ph + 55 * (i - n / 2)
        sy = y0 + (y1 - y0) * ph
        ctx.move_to(sx, sy)
        ctx.curve_to(sx + 70, sy + 40, sx - 50, sy + 110, sx + 40, sy + 170)
        ctx.set_source_rgba(1, 1, 1, a * math.sin(math.pi * ph)); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "payoff")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        ctx.move_to(-40, 760); ctx.line_to(HX, 300); ctx.line_to(W + 40, 760)      # the roof inside
        ctx.set_source_rgb(*WOOD); ctx.set_line_width(40); ctx.stroke()
        for x in (90, 990):                                                       # posts
            ctx.rectangle(x - 34, 700, 68, GROUND_Y - 700); D.fill_stroke(ctx, WOOD, lw=6)
        ctx.rectangle(0, 700, W, 40); D.fill_stroke(ctx, WOOD, lw=6)              # cross beam
        for i, (x, y, col) in enumerate(((250, 900, (0.86, 0.30, 0.26)), (830, 900, (0.30, 0.52, 0.86)), (540, 840, (0.96, 0.76, 0.26)))):
            shield(ctx, x, y, 78, col)
        glow = 0.25 + 0.08 * math.sin(t * 9)                                      # firelight
        ctx.arc(820, GROUND_Y - 40, 320, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.60, 0.20, glow * 0.5); ctx.fill()
        P.campfire(ctx, 840, GROUND_Y + 10, t, s=0.9)
        roof_eye(ctx, t, u)
        wind(ctx, t, HX, HY + 60, E.BRUNO_X, GROUND_Y - 480, n=8, a=0.9 if u < MORPH_U else 0.5)
    elif act == "hook":
        for i in range(5):                                                       # wind swirls on the beat
            x = 130 + 205 * i
            ctx.save(); ctx.translate(x, 860 - 110 * abs(math.sin(math.pi * (t / beat + i * 0.5)))); ctx.rotate(t * 3 + i)
            for k in range(3):
                ctx.arc(0, 0, 30 + 22 * k, 0.2 * k, 0.2 * k + 4.2)
                ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
                ctx.set_source_rgb(*WHITE); ctx.set_line_width(7); ctx.stroke()
            ctx.restore()
    elif act == "explain":
        C.sign(ctx, t, "WIND + EYE = WINDOW", (0.36, 0.56, 0.78))
        h0 = E._TL.act_start("explain") or 0.0
        sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "explain"), None)
        mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
        a1 = min(1.0, max(0.0, (t - h0 + 0.1) / 0.5))
        a2 = min(1.0, max(0.0, (t - mid + 0.1) / 0.5))
        for (cx, word, mean) in ((300, "VIND", "WIND"), (780, "AUGA", "EYE")):
            if a1 > 0.02:
                ctx.save(); ctx.translate(cx, 720); s = 0.6 + 0.4 * a1; ctx.scale(s, s)
                D.rrect(ctx, -140, -110, 280, 220, 22); D.fill_stroke(ctx, (0.96, 0.90, 0.76), lw=7)
                D.text(ctx, word, 0, -50, 64, color=INK, sw=0)
                D.label(ctx, mean, 0, 52, 42, WHITE, (0.36, 0.56, 0.78))
                ctx.restore()
        if a1 > 0.02:
            D.text(ctx, "+", 540, 720, 90, color=INK, sw=0)
            D.label(ctx, "VINDAUGA", 540, 880, 54, INK, (1.0, 0.86, 0.30))
        if a2 > 0.02:
            P.arrow(ctx, 540, 918, 540, 940 + 8 * a2, col=INK, lw=8, head=20)
            ctx.save(); ctx.translate(540, 990); s = 0.6 + 0.4 * a2; ctx.scale(s, s)
            D.label(ctx, "WINDOW", 0, 0, 60, WHITE, (0.30, 0.66, 0.40))
            ctx.restore()
    else:
        x, y, w, h = 735, 860, 210, 250                                  # a modern bright window, curtains blowing (Dec 30: was x 800 w 230, the right curtain ran off the frame)
        C.wall_window(ctx, x, y, w, h, sky=(0.62, 0.84, 1.0))
        C.sun(ctx, t, x + 170, y + 60, 36)
        for sg in (-1, 1):
            blow = 0.5 + 0.5 * math.sin(t * 3 + sg)
            cx0 = x - 20 if sg < 0 else x + w + 20
            ctx.move_to(cx0, y - 20)
            ctx.curve_to(cx0 + sg * (-30 - 60 * blow), y + 80, cx0 + sg * (20 - 90 * blow), y + 170, cx0 + sg * (-40 - 70 * blow), y + h + 20)
            ctx.line_to(cx0 + sg * 40, y + h + 20); ctx.line_to(cx0 + sg * 40, y - 20); ctx.close_path()
            D.fill_stroke(ctx, (0.96, 0.46, 0.52), lw=5)
        ctx.rectangle(x - 50, y - 34, w + 100, 18); D.fill_stroke(ctx, WOOD, lw=4)
        wind(ctx, t, x + w / 2, y + 60, x - 300, y + 160, n=4, a=0.8)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "shock" if u > MORPH_U else "wise", "both_up" if u > MORPH_U else "point", (-0.2, -1.0),
               dx=-20, dy=0, scale=0.82)
        jit = 6 * math.sin(t * 23) if u < MORPH_U else 0.0                 # the wind shoves him a little
        look = (0.3, -1.0)
        E.bruno(ctx, t, "shock" if u > MORPH_U else "excited", "both_up" if u > WINK_U else "up", look, dx=jit, dy=0, scale=1.0)
        hx, hy = C.bruno_at(t, 0, -318, dx=jit, s=1.0)
        V.viking_helmet(ctx, hx, hy + 18, 0.95)
        for sg in (-1, 1):                                                # wind streaks whipping past his ears
            ex, ey = C.bruno_at(t, sg * 100, -250, dx=jit, s=1.0)
            fl = math.sin(t * 16 + sg) * (1.0 if u < MORPH_U else 0.2)
            ctx.save(); ctx.translate(ex, ey); ctx.rotate(sg * (0.9 + 0.5 * fl))
            ctx.move_to(0, 0); ctx.curve_to(sg * 30, -20, sg * 70, -10, sg * 90, 20)
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()
            ctx.restore()
        if u > WINK_U and u < WINK_U + 0.08:
            C.burst(ctx, HX + 250, HY - 60, 80, "WINK!", size=32)
        elif u > MORPH_U + 0.04:
            P.speech(ctx, 300, 720, "IS IT AN EYE?", 38)
    else:
        C.rest(ctx, t, act, beat)
