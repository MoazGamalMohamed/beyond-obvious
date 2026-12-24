"""IZ-152 'Sly as a fox' - gag: at dusk Bruno puts on a fox suit (ears and a big bushy tail) and tiptoes toward a
pie cooling on a farmhouse windowsill; his tail knocks over a tin pail, CLANG, the lights come on and everybody
looks at him, and while he grins at them the real fox tiptoes up behind him and walks off with the pie.
Explain: clever and sneaky (a light bulb wearing a little mask). Payoff: a cat that opens the door by the handle."""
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
    "gag":     dict(top=(0.16, 0.20, 0.44), bot=(0.56, 0.48, 0.70), floor=(0.26, 0.34, 0.30), glow=0.8),
    "hook":    dict(top=(0.96, 0.52, 0.22), bot=(1.00, 0.78, 0.50), floor=(0.70, 0.34, 0.16), glow=1.0),
    "explain": dict(top=(0.97, 0.96, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.80, 0.80, 0.90), glow=0.4),
    "payoff":  dict(top=(0.30, 0.36, 0.66), bot=(0.62, 0.66, 0.90), floor=(0.24, 0.28, 0.50), glow=0.9),
}
FOX = V.ORANGE
WALL = (0.74, 0.28, 0.26)
LIGHT = (1.00, 0.86, 0.50)
WIN = (640, 800, 260, 190)                                            # kitchen window x, y, w, h (sill at y + h)
UPWIN = (760, 560, 170, 150)                                          # upstairs window
PAIL_X = 300
BIRDS = ((120, GROUND_Y - 130, 1), (1000, 430, 1))                     # on the hay bale and the roof slope
PIE_X = 770
WALK1, CLANG_U, GRAB_U, AWAY_U = 0.45, 0.48, 0.76, 0.78
COVER_U = 0.86                                                        # cold open: the real fox sneaks off behind him


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def bruno_x(u):
    return 220 + 340 * _ease(u / WALK1)


def fox_x(u):
    """The real fox: in from the right, to the sill, then off to the right with the pie."""
    if u < 0.64:
        return None
    if u < GRAB_U:
        return 1200 - 300 * _ease((u - 0.64) / (GRAB_U - 0.64))
    return 900 + 300 * _ease((u - AWAY_U) / (1.0 - AWAY_U))


def tail(ctx, x, y, s, ang, col=FOX):
    """A bushy fox tail; (x, y) = base, ang = sweep."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(-40, -90, -180, -150, -250, -80); ctx.curve_to(-200, -50, -150, 30, 0, 30); ctx.close_path()
    D.fill_stroke(ctx, col, lw=7)
    ctx.move_to(-250, -80); ctx.curve_to(-240, -110, -200, -120, -180, -110); ctx.curve_to(-200, -80, -215, -60, -222, -56); ctx.close_path()
    D.fill_stroke(ctx, WHITE, lw=5)
    ctx.restore()


def pail(ctx, x, y, tip=0.0):
    """Tin pail; (x, y) = ground; tip in [0, 1] knocks it over to the left."""
    ctx.save(); ctx.translate(x - 55 * tip, y); ctx.rotate(-math.pi / 2 * tip)
    ctx.move_to(-55, -110); ctx.line_to(55, -110); ctx.line_to(42, 0); ctx.line_to(-42, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.78, 0.82, 0.88), lw=6)
    for yy in (-80, -30):
        ctx.move_to(-50, yy); ctx.line_to(50, yy); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, -110, 52, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def farm(ctx, t, u):
    for i in range(14):                                                 # the first stars
        x, y = (i * 211) % 1040 + 20, 300 + (i * 97) % 260
        a = 0.5 + 0.5 * math.sin(t * 2 + i)
        ctx.arc(x, y, 4 + 2 * (i % 2), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, a); ctx.fill()
    ctx.save(); ctx.arc(250, 470, 60, 0, 2 * math.pi); ctx.clip()                                # crescent moon
    ctx.set_fill_rule(1); ctx.rectangle(0, 0, W, H); ctx.arc(276, 452, 54, 0, 2 * math.pi)
    ctx.set_source_rgb(1.0, 0.94, 0.78); ctx.fill(); ctx.restore()
    R.fence(ctx, GROUND_Y - 150, x0=0, x1=620, col=(0.62, 0.52, 0.48))
    ctx.rectangle(80, GROUND_Y - 130, 170, 130); D.fill_stroke(ctx, (0.92, 0.78, 0.36), lw=6)        # hay bale
    for k in range(3):
        ctx.move_to(90, GROUND_Y - 100 + 35 * k); ctx.line_to(240, GROUND_Y - 100 + 35 * k)
    ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(580, 520); ctx.line_to(860, 330); ctx.line_to(1140, 520); ctx.close_path(); D.fill_stroke(ctx, (0.34, 0.22, 0.26), lw=8)
    ctx.rectangle(610, 520, 480, GROUND_Y - 520); D.fill_stroke(ctx, WALL, lw=8)                     # farmhouse
    for yy in range(560, GROUND_Y, 60):
        ctx.move_to(614, yy); ctx.line_to(1080, yy)
    ctx.set_source_rgba(*INK, 0.12); ctx.set_line_width(4); ctx.stroke()
    lit = _ease((u - CLANG_U - 0.02) / 0.03) if u > 0 else 0.0
    for (x, y, w, h), on in ((WIN, 1.0), (UPWIN, lit)):
        glow = tuple(0.20 + (LIGHT[i] - 0.20) * on for i in range(3))
        ctx.rectangle(x, y, w, h); D.fill_stroke(ctx, glow, lw=8)
        ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2)
        ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(6); ctx.stroke()
    x, y, w, h = WIN
    ctx.rectangle(x - 24, y + h, w + 48, 22); D.fill_stroke(ctx, WHITE, lw=6)                     # the sill
    if fox_x(u) is None or u < GRAB_U:
        V.pie_dish(ctx, PIE_X, y + h, 0.62, steam_t=t)
    tip = _ease((u - WALK1 + 0.01) / 0.03)
    pail(ctx, PAIL_X, GROUND_Y, tip)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        farm(ctx, t, u)
        startle = u > CLANG_U + 0.02
        for x, y, fl in BIRDS:                                          # everybody turns to look
            V.small_bird(ctx, x, y - (24 if startle and u < 0.62 else 0), 0.9, col=(0.46, 0.72, 0.98), t=t, mouth=0.6 if startle else 0.0, flip=fl,
                         look=(0.8 * fl, 0.2) if startle else (-0.4 * fl, 0.0))
        lit = _ease((u - CLANG_U - 0.02) / 0.03)
        if lit > 0.05:                                                  # Kiki pops up in the upstairs window
            x, y, w, h = UPWIN
            ctx.save(); ctx.rectangle(x + 4, y + 4, w - 8, h - 8); ctx.clip()
            E.kiki(ctx, t, "shock", "both_up", (-0.8, 0.6), dx=x + w / 2 - E.KIKI_X, dy=y + h + 110 - 60 * lit - GROUND_Y, scale=0.5)
            ctx.restore()
        fx = fox_x(u)
        if fx is not None:                                              # the real fox, behind his back
            V.fox(ctx, fx, GROUND_Y - 10, 1.05, t, flip=1 if u < GRAB_U else -1, tiptoe=True, pie=u >= GRAB_U)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.fox(ctx, x, y + 120, 0.58, t + 0.3 * i, flip=(1, -1)[i % 2], tiptoe=True), amp=120)
    elif act == "explain":
        C.sign(ctx, t, "CLEVER AND SNEAKY", (0.96, 0.52, 0.22))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            for k in range(10):                                         # the idea glow
                ang = k * math.pi / 5 + 0.2 * t
                ctx.move_to(170 * math.cos(ang), -40 + 170 * math.sin(ang)); ctx.line_to(220 * math.cos(ang), -40 + 220 * math.sin(ang))
            ctx.set_source_rgb(1.0, 0.80, 0.24); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
            ctx.move_to(-70, 70); ctx.curve_to(-170, -20, -140, -170, 0, -175); ctx.curve_to(140, -170, 170, -20, 70, 70); ctx.close_path()
            D.fill_stroke(ctx, (1.0, 0.92, 0.46), lw=8)
            D.rrect(ctx, -66, 70, 132, 70, 14); D.fill_stroke(ctx, (0.70, 0.72, 0.78), lw=7)
            ctx.move_to(-150, -70); ctx.curve_to(-60, -110, 60, -110, 150, -70); ctx.line_to(150, -10)      # the bandit mask
            ctx.curve_to(60, -40, -60, -40, -150, -10); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
            look = 18 * math.sin(t * 3)
            for ex in (-55, 55):
                ctx.arc(ex, -55, 24, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
                ctx.arc(ex + look, -55, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.move_to(-40, 20); ctx.curve_to(-10, 40, 30, 36, 50, 10); ctx.set_line_width(7); ctx.stroke()   # sly grin
            ctx.restore()
    else:
        h0 = E._TL.act_start("payoff") or t
        k = _ease((t - h0 - 1.0) / 1.2)
        P.door(ctx, 900, GROUND_Y, 200, 420, open_k=0.6 * k)
        hx = 900 - 100 + 200 * (1 - 0.8 * 0.6 * k) - 24                 # the handle moves with the door
        R.kitten(ctx, hx - 4, GROUND_Y - 210 + 60 - 10 * math.sin(t * 6), 0.9, t=t)
        for sx in (-1, 1):                                              # paws on the handle
            ctx.arc(hx + 14 * sx, GROUND_Y - 210 + 6, 12, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.70, 0.40), lw=4)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        bx = bruno_x(u)
        walking = u < WALK1
        if u < CLANG_U:
            mood, pose = "sly", "rest"
        elif u < 0.62:
            mood, pose = "shock", "both_up"
        elif u < 0.90:
            mood, pose = "happy", "wave"
        else:
            mood, pose = "shock", "point"
        bob = -12 * abs(math.sin(t * 5)) if walking else 0.0
        sw = 0.25 * math.sin(t * 4) if walking else (0.9 * _ease((u - WALK1 + 0.03) / 0.03) * (1 - _ease((u - CLANG_U) / 0.05)))
        tail(ctx, bx - 70, GROUND_Y - 120 + bob, 1.0, -0.2 + sw)
        look = (-0.7, 0.3) if u < 0.90 else (0.9, -0.3)
        E.bruno(ctx, t, mood, pose, look, dx=bx - E.BRUNO_X, dy=bob, scale=1.0)
        hx, hy = bx, GROUND_Y - 318 + bob                                    # the fox hood
        for sx in (-1, 1):
            ctx.move_to(hx + sx * 40, hy + 30); ctx.line_to(hx + sx * 96, hy - 90); ctx.line_to(hx + sx * 110, hy + 50); ctx.close_path()
            D.fill_stroke(ctx, FOX, lw=6)
            ctx.move_to(hx + sx * 70, hy + 20); ctx.line_to(hx + sx * 96, hy - 50); ctx.line_to(hx + sx * 100, hy + 30); ctx.close_path()
            ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(hx, hy + 70, 104, 1.12 * math.pi, 1.88 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(36); ctx.stroke()
        ctx.arc(hx, hy + 70, 104, 1.12 * math.pi, 1.88 * math.pi); ctx.set_source_rgb(*FOX); ctx.set_line_width(24); ctx.stroke()
        if CLANG_U <= u < CLANG_U + 0.12:
            C.burst(ctx, PAIL_X - 20, GROUND_Y - 400, 104, "CLANG!", size=46)
        if CLANG_U + 0.04 < u < 0.70:
            for x, y in ((UPWIN[0] - 40, UPWIN[1] + 20), (BIRDS[0][0], BIRDS[0][1] - 190), (BIRDS[1][0], BIRDS[1][1] - 190)):
                x, y = C.keep_in(ctx, x, y, 24, 40)                      # Dec 22: inside every close-up
                D.text(ctx, "!", x, y, 70, color=(1.0, 0.90, 0.30), sw=6)
        if u > 0.90:
            P.speech(ctx, bx + 190, GROUND_Y - 560, "MY PIE!", 56)
    else:
        C.rest(ctx, t, act, beat)
