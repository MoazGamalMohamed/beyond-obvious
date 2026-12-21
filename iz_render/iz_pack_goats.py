"""IZ-153 'Goats have accents' (animal fact) - gag: Bruno, a reporter with a fluffy boom microphone, interviews two
groups of goats on two hills. The red-bell goats all call MAA in a smooth sing-song wave, the blue-bell goats all
call MEH in a spiky wave, and Bruno swings the mic back and forth, puzzled. Explain: kids who grow up together end
up with matching calls (two wave shapes turn into one; study tag 2012). Payoff: both groups singing together.
Fact: Briefer & McElligott (2012, Animal Behaviour) - pygmy goat kids raised in the same group develop more
similar calls, so goat calls are shaped by the social group."""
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
    "gag":     dict(top=(0.34, 0.60, 0.96), bot=(0.78, 0.90, 1.00), floor=(0.40, 0.70, 0.36), glow=0.9),
    "hook":    dict(top=(0.98, 0.78, 0.26), bot=(1.00, 0.93, 0.64), floor=(0.80, 0.58, 0.16), glow=1.0),
    "explain": dict(top=(0.96, 0.98, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.78, 0.84, 0.90), glow=0.4),
    "payoff":  dict(top=(0.34, 0.70, 0.78), bot=(0.74, 0.92, 0.94), floor=(0.24, 0.52, 0.54), glow=0.9),
}
RED_BELL, BLUE_BELL = (0.92, 0.30, 0.32), (0.28, 0.54, 0.96)
MAA_COL, MEH_COL = (0.96, 0.42, 0.52), (0.30, 0.58, 0.98)
HILLS = ((230, 880, 340, (0.46, 0.76, 0.40)), (860, 870, 330, (0.38, 0.70, 0.40)))   # centre x, top y, half width
LEFT_X, RIGHT_X = (130, 245, 360), (750, 860, 975)
GS = 0.74
BRUNO_AT, KIKI_AT = 540, 995
ML, MR = (470, 790), (640, 780)                                       # where the boom mic hangs for each group
A0, A1, B0, B1 = 0.25, 0.50, 0.50, 0.75
COVER_U = 0.84                                                        # cold open: both groups at once, ribbons crossing


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def hill_y(x, k):
    cx, top, half, _ = HILLS[k]
    d = (x - cx) / half
    return GROUND_Y if abs(d) >= 1 else GROUND_Y - (GROUND_Y - top) * math.cos(math.pi / 2 * d) ** 2


def mouth(x, y, flip):
    return x - 112 * GS * flip, y - 148 * GS


def ribbon(ctx, p, q, t, kind, col, a=1.0, amp=18, lw=9):
    """A sound-wave ribbon from p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ctx.save(); ctx.translate(*p); ctx.rotate(math.atan2(dy, dx))
    V.waves_ribbon(ctx, 0, math.hypot(dx, dy), 0, amp, t, kind=kind, col=col, a=a, lw=lw)
    ctx.restore()


def blend_ribbon(ctx, x0, x1, y, amp, t, m, col):
    """Ribbon whose shape blends from spiky (m=0) to smooth (m=1)."""
    ctx.move_to(x0, y)
    for i in range(1, 61):
        u = i / 60; ph = u * 6 * math.pi - t * 6
        v = (1 - m) * (2 * abs((ph / math.pi) % 2 - 1) - 1) + m * math.sin(ph)
        ctx.line_to(x0 + (x1 - x0) * u, y + amp * v * math.sin(u * math.pi))
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(12); ctx.stroke()


def mic_spot(u):
    """Where the boom mic is: in with Bruno, at the MAA hill, at the MEH hill, then flipping between them."""
    if u < A0 - 0.04:
        k = 0.5
    elif u < A1 - 0.03:
        k = 0.0
    elif u < B1:
        k = _ease((u - A1 + 0.03) / 0.06)
    else:
        k = 0.5 + 0.5 * math.sin((u - B1) * 60)
    return ML[0] + (MR[0] - ML[0]) * k, ML[1] + (MR[1] - ML[1]) * k - 60 * (1 if u < A0 - 0.04 else 0)


def singing(u):
    """(maa, meh) loudness."""
    a = 1.0 if (A0 <= u < A1 or u >= B1) else 0.0
    b = 1.0 if (B0 <= u < B1 or u >= B1) else 0.0
    return a, b


def alps(ctx, t):
    C.sun(ctx, t, 900, 380, r=80, col=(1.0, 0.88, 0.40))
    C.cloud(ctx, 260, 420, 0.9, col=(1.0, 1.0, 1.0))
    C.cloud(ctx, 680, 520, 0.7, col=(1.0, 1.0, 1.0))
    pk = ((0, 980), (190, 640), (380, 900), (560, 600), (760, 880), (930, 670), (1080, 860))
    ctx.move_to(0, GROUND_Y)
    for x, y in pk:
        ctx.line_to(x, y)
    ctx.line_to(W, GROUND_Y); ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.70, 0.88), lw=6)
    for x, y in ((190, 640), (560, 600), (930, 670)):                  # snow caps
        ctx.move_to(x - 62, y + 70); ctx.line_to(x, y); ctx.line_to(x + 62, y + 70)
        ctx.line_to(x + 30, y + 54); ctx.line_to(x, y + 78); ctx.line_to(x - 30, y + 54); ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=5)
    for k, (cx, top, half, col) in enumerate(HILLS):
        ctx.move_to(cx - half, GROUND_Y)
        for i in range(41):
            x = cx - half + 2 * half * i / 40
            ctx.line_to(x, hill_y(x, k))
        ctx.close_path(); D.fill_stroke(ctx, col, lw=7)
    for i in range(10):                                                 # alpine flowers
        k = i % 2
        x = HILLS[k][0] - 250 + 56 * (i // 2) + 20 * k
        C.flower(ctx, x, hill_y(x, k) + 40, 0.42, col=((1.0, 0.90, 0.36), (0.98, 0.52, 0.66))[k], sway=math.sin(t * 2 + i))


def goats(ctx, t, u):
    a, b = singing(u)
    for xs, k, bell, flip, loud in ((LEFT_X, 0, RED_BELL, -1, a), (RIGHT_X, 1, BLUE_BELL, 1, b)):
        for i, x in enumerate(xs):
            m = loud * (0.5 + 0.5 * math.sin(t * 9 + i))
            V.goat(ctx, x, hill_y(x, k) + 6, GS, t + i, bell=bell, flip=flip, mouth=m)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        alps(ctx, t)
        goats(ctx, t, _u(t))
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: Q.bell(ctx, x, y + 40, 1.0, swing=0.5 * math.sin(t * 2 * math.pi / beat + i),
                                                          col=(RED_BELL, BLUE_BELL)[i % 2]), amp=120)
    elif act == "explain":
        C.sign(ctx, t, "FRIENDS SOUND ALIKE", (0.30, 0.58, 0.98))
        a = C.pop(t)
        if a > 0.05:
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            m = _ease((t - sp[1] - 1.0) / max(0.5, 0.5 * (sp[2] - sp[1]))) if sp else 0.0
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            V.goat(ctx, 330, 1010, 0.66, t, bell=RED_BELL, flip=-1, mouth=0.5 + 0.5 * math.sin(t * 7))
            V.goat(ctx, 750, 1010, 0.66, t + 1, bell=BLUE_BELL, flip=1, mouth=0.5 + 0.5 * math.sin(t * 7 + 1))
            V.waves_ribbon(ctx, 150, 500, 640, 34, t, kind="sine", col=MAA_COL, lw=12)
            col = tuple(MEH_COL[i] + (MAA_COL[i] - MEH_COL[i]) * m for i in range(3))
            blend_ribbon(ctx, 580, 930, 640, 34, t, m, col)
            if m > 0.9:
                D.text(ctx, "=", 540, 640, 90, color=INK, sw=0)
            D.label(ctx, "STUDY 2012", 540, 1100, 34, INK, (1.0, 0.92, 0.50))
            ctx.restore()
    else:
        V.waves_ribbon(ctx, 800, 1060, 900, 26, t, kind="sine", col=(0.70, 0.50, 0.96), lw=10)
        for k, (x, bell) in enumerate(((870, RED_BELL), (990, BLUE_BELL))):
            V.goat(ctx, x, GROUND_Y, 0.5, t + k, bell=bell, flip=1 if k else -1, mouth=0.5 + 0.5 * math.sin(t * 8 + k))
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1.0
            P.note(ctx, 840 + 80 * k, 1050 - 220 * ph, 0.8, col=INK, a=1 - ph)


def camera(ctx, x, y, t):
    """Kiki's handheld camera, lens to the left; (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7, 0.7); ctx.translate(-x, -y)
    D.rrect(ctx, x - 60, y - 40, 120, 80, 12); D.fill_stroke(ctx, (0.26, 0.28, 0.34), lw=5)
    ctx.arc(x - 70, y, 30, 0, 2 * math.pi); D.fill_stroke(ctx, (0.40, 0.44, 0.52), lw=5)
    ctx.arc(x - 70, y, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.60, 0.80, 1.0); ctx.fill()
    if int(t * 2) % 2 == 0:
        ctx.arc(x + 36, y - 20, 9, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.24, 0.24); ctx.fill()
    ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "happy" if u > B1 else "wise", "rest", (-0.8, -0.2), dx=KIKI_AT - E.KIKI_X, dy=0, scale=0.6)
        camera(ctx, KIKI_AT - 62, GROUND_Y - 120, t)
        bx = BRUNO_AT + 600 * (1 - _ease(u / (A0 - 0.06)))                  # walks in from the right
        mx, my = mic_spot(u)
        look = (-0.9, -0.5) if mx < 540 else (0.9, -0.5)
        mood = "shock" if u > B1 else ("excited" if u > A0 else "happy")
        E.bruno(ctx, t, mood, "up", look, dx=bx - E.BRUNO_X, dy=0, scale=0.95)
        px, py = C.bruno_paw(t, "up", 1, bx - E.BRUNO_X, 0, 0.95)
        if u > A0 - 0.1:
            mx, my = px + (mx - px) * _ease((u - A0 + 0.1) / 0.06), py - 120 + (my - py + 120) * _ease((u - A0 + 0.1) / 0.06)
        else:
            mx, my = px + 40, py - 120
        ctx.move_to(px, py); ctx.line_to(mx, my); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()      # the boom
        ctx.move_to(px, py); ctx.line_to(mx, my); ctx.set_source_rgb(0.74, 0.76, 0.82); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(px, py, 20, 0, 2 * math.pi); D.fill_stroke(ctx, E.IZ.TAN, lw=5)                                     # his paw
        a, b = singing(u)
        for xs, k, flip, kind, col, loud, word, wx in ((LEFT_X, 0, -1, "sine", MAA_COL, a, "MAA!", 230), (RIGHT_X, 1, 1, "zig", MEH_COL, b, "MEH!", 860)):
            if loud > 0:
                x = xs[0] if k == 0 else xs[2]                              # one clear ribbon per group, from the far lead singer
                ribbon(ctx, mouth(x, hill_y(x, k) + 6, flip), (mx, my), t, kind, col, a=1.0, amp=24, lw=13)
                D.text(ctx, word, wx, HILLS[k][1] - 220 + 10 * math.sin(t * 6), 66, color=col, sw=8)
        for k in range(14):                                                 # the fluffy windscreen
            ang = k * math.pi / 7
            ctx.arc(mx + 44 * math.cos(ang), my + 30 * math.sin(ang), 18, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK); ctx.fill()
        V._ell(ctx, mx, my, 50, 36); ctx.set_source_rgb(0.62, 0.60, 0.58); ctx.fill()
        for k in range(14):
            ang = k * math.pi / 7 + 0.3
            ctx.move_to(mx + 30 * math.cos(ang), my + 20 * math.sin(ang)); ctx.line_to(mx + 52 * math.cos(ang), my + 38 * math.sin(ang))
        ctx.set_source_rgb(0.46, 0.44, 0.42); ctx.set_line_width(5); ctx.stroke()
        if u > B1 + 0.04:
            P.speech(ctx, bx, GROUND_Y - 440, "WHY?!", 54)
    else:
        C.rest(ctx, t, act, beat)
