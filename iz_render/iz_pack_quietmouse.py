"""IZ-154 'Quiet as a mouse' - gag: a surprise party; the lights go out and everybody hides behind the sofa. To be
quiet as a mouse Bruno puts on mouse ears... and squeaks, louder and louder, so everybody shushes him. Then the
door opens, the lights flick on: SURPRISE! Explain: not a peep (a volume knob turned all the way down, a finger to
the lips). Payoff: a quiet library, a tiny mouse reading on the bottom shelf."""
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
    "gag":     dict(top=(0.98, 0.78, 0.84), bot=(1.00, 0.90, 0.86), floor=(0.80, 0.56, 0.46), glow=0.9),
    "hook":    dict(top=(0.94, 0.44, 0.64), bot=(1.00, 0.76, 0.86), floor=(0.78, 0.28, 0.48), glow=1.0),
    "explain": dict(top=(0.97, 0.96, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.82, 0.80, 0.90), glow=0.4),
    "payoff":  dict(top=(0.42, 0.62, 0.50), bot=(0.78, 0.90, 0.80), floor=(0.30, 0.44, 0.36), glow=0.9),
}
NIGHT = (0.04, 0.06, 0.26)
SOFA = (0.88, 0.46, 0.32)
BRUNO_AT = 400
FRIENDS = ((790, "puppy"), (940, "kitten"))
KIKI_AT = 620
DARK0, EARS_U, SHUSH_U, LIGHT_U = 0.04, 0.50, 0.76, 0.92
SQUEAKS = ((0.54, 540, 900, 56), (0.61, 560, 830, 74), (0.68, 580, 760, 92), (0.79, 360, 830, 60))   # u, x, y, size
COVER_U = 0.80                                                        # cold open: everybody shushing the squeaker


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def dark(u):
    """0 = lights on, 1 = lights out."""
    return _ease((u - DARK0) / 0.04) * (1 - _ease((u - LIGHT_U) / 0.02))


def mouse(ctx, x, y, s=1.0, t=0.0, flip=1, col=(0.70, 0.70, 0.76)):
    """A little mouse on tiptoe facing right (flip=-1 faces left); (x, y) = feet."""
    ctx.save(); ctx.translate(x, y - 6 * abs(math.sin(t * 6))); ctx.scale(s * flip, s)
    ctx.move_to(-70, -30); ctx.curve_to(-130, -20, -150, -90, -110, -110)          # tail
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke_preserve(); ctx.set_source_rgb(0.96, 0.66, 0.72); ctx.set_line_width(5); ctx.stroke()
    for fx in (-30, 30):
        ctx.arc(fx, -6, 12, 0, 2 * math.pi); D.fill_stroke(ctx, (0.96, 0.66, 0.72), lw=4)
    V._ell(ctx, 0, -56, 72, 52); D.fill_stroke(ctx, col, lw=6)
    for ex, ey in ((40, -130), (84, -118)):                                       # ears
        ctx.arc(ex, ey, 30, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=5)
        ctx.arc(ex, ey, 17, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.70, 0.76); ctx.fill()
    V._ell(ctx, 70, -84, 46, 38); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(116, -80, 9, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.50, 0.60); ctx.fill()
    ctx.arc(78, -94, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def room(ctx, t, u):
    Q.bunting(ctx, 400, t)
    C.wall_window(ctx, 760, 520, 240, 210, sky=(0.12, 0.14, 0.34))
    ctx.arc(830, 590, 30, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.94, 0.76); ctx.fill()
    D.rrect(ctx, 400, 560, 200, 150, 10); D.fill_stroke(ctx, (0.98, 0.92, 0.70), lw=7)       # a picture of the birthday cake
    ctx.rectangle(450, 650, 100, 40); D.fill_stroke(ctx, (0.96, 0.60, 0.70), lw=4)
    for k in range(3):
        ctx.rectangle(468 + 30 * k, 620, 8, 30); ctx.set_source_rgb(0.40, 0.66, 0.96); ctx.fill()
        ctx.arc(472 + 30 * k, 612, 7, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.70, 0.20); ctx.fill()
    for k, (x, col) in enumerate(((520, (0.95, 0.36, 0.46)), (580, (1.0, 0.82, 0.30)), (1000, (0.40, 0.70, 0.98)), (1050, (0.60, 0.84, 0.46)))):
        bx, by = x + 14 * math.sin(t * 1.5 + k), 820 + 30 * (k % 2)        # balloons tied to the sofa
        ctx.move_to(x, 1060); ctx.line_to(bx, by + 60); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(3); ctx.stroke()
        V._ell(ctx, bx, by, 46, 58); D.fill_stroke(ctx, col, lw=5)
    lit = 1 - dark(u)
    P.door(ctx, 170, GROUND_Y, 220, 440, open_k=0.7 * _ease((u - LIGHT_U + 0.02) / 0.03))
    if u > LIGHT_U - 0.02:                                               # the birthday guest at the door
        k = _ease((u - LIGHT_U + 0.02) / 0.03)
        R.kitten(ctx, 120, GROUND_Y - 150 - 30 * k, 1.5, col=(0.96, 0.80, 0.56), t=t)
        ctx.move_to(90, GROUND_Y - 240 - 30 * k); ctx.line_to(118, GROUND_Y - 330 - 30 * k); ctx.line_to(150, GROUND_Y - 236 - 30 * k)
        ctx.close_path(); D.fill_stroke(ctx, (0.40, 0.70, 0.98), lw=5)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        room(ctx, t, _u(t))
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: mouse(ctx, x - 10, y + 120, 0.9, t + i, flip=(1, -1)[i % 2]), amp=120)
    elif act == "explain":
        C.sign(ctx, t, "NOT A PEEP", (0.94, 0.44, 0.64))
        a = C.pop(t)
        if a > 0.05:
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            k = _ease((t - sp[1] - 0.8) / 1.6) if sp else 1.0
            ctx.save(); ctx.translate(320, 770); ctx.scale(a, a)          # volume knob, all the way down
            for j in range(11):
                ang = math.radians(135 + 27 * j)
                ctx.move_to(150 * math.cos(ang), 150 * math.sin(ang)); ctx.line_to((170 + 3 * j) * math.cos(ang), (170 + 3 * j) * math.sin(ang))
                ctx.set_source_rgb(*((0.30, 0.70, 0.40) if j < 4 else ((1.0, 0.70, 0.20) if j < 8 else (0.92, 0.30, 0.30)))); ctx.set_line_width(10); ctx.stroke()
            ctx.arc(0, 0, 130, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.32, 0.40), lw=8)
            ang = math.radians(405 - 270 * k)
            ctx.move_to(30 * math.cos(ang), 30 * math.sin(ang)); ctx.line_to(110 * math.cos(ang), 110 * math.sin(ang))
            ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
            ctx.restore()
            ctx.save(); ctx.translate(760, 770); ctx.scale(a, a)          # a finger to the lips
            ctx.move_to(-120, 0); ctx.curve_to(-60, -50, 60, -50, 120, 0); ctx.curve_to(60, 60, -60, 60, -120, 0); ctx.close_path()
            D.fill_stroke(ctx, (0.92, 0.36, 0.44), lw=8)
            ctx.move_to(-110, 2); ctx.line_to(110, 2); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            D.rrect(ctx, -30, -190, 60, 260, 30); D.fill_stroke(ctx, (0.98, 0.80, 0.66), lw=7)
            D.rrect(ctx, -18, -180, 36, 40, 14); D.fill_stroke(ctx, (1.0, 0.92, 0.88), lw=4)
            ctx.restore()
    else:
        ctx.rectangle(800, 840, 270, 460); D.fill_stroke(ctx, (0.56, 0.38, 0.24), lw=7)          # the library shelf
        cols = ((0.92, 0.32, 0.34), (0.30, 0.56, 0.96), (0.98, 0.78, 0.26), (0.40, 0.76, 0.46), (0.70, 0.46, 0.90))
        for r in range(3):
            y = 990 + 150 * r
            ctx.rectangle(806, y, 258, 14); ctx.set_source_rgb(0.40, 0.26, 0.16); ctx.fill()
            if r < 2:
                for j in range(8):
                    hgt = 100 + 24 * ((j * 7 + r) % 3)
                    ctx.rectangle(816 + 30 * j, y - hgt, 26, hgt); D.fill_stroke(ctx, cols[(j + r) % 5], lw=3)
        mouse(ctx, 900, 1290, 0.6, t * 0.3)                                                    # a tiny mouse reading quietly
        ctx.save(); ctx.translate(985, 1240); ctx.rotate(-0.2)
        D.rrect(ctx, -44, -34, 88, 60, 6); D.fill_stroke(ctx, (0.30, 0.56, 0.96), lw=4); ctx.restore()


def friend(ctx, x, kind, t, up):
    y = 1005 - 150 * up                                                # heads peek over the sofa back
    if kind == "puppy":
        R.puppy(ctx, x, y, 1.15)
    else:
        R.kitten(ctx, x, y, 1.3, t=t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        dk = dark(u)
        up = _ease((u - LIGHT_U) / 0.03)
        E.kiki(ctx, t, "excited" if up > 0.5 else ("sly" if u < SHUSH_U else "shock"), "both_up" if up > 0.5 else "rest",
               (-0.9, 0.0), dx=KIKI_AT - E.KIKI_X, dy=-165 - 90 * up, scale=0.62)
        for x, kind in FRIENDS:
            friend(ctx, x, kind, t, up)
        D.rrect(ctx, 480, 1010, 560, 170, 40); D.fill_stroke(ctx, SOFA, lw=8)                  # the sofa they hide behind
        D.rrect(ctx, 460, 1130, 600, 120, 30); D.fill_stroke(ctx, (0.80, 0.38, 0.26), lw=8)
        for x in (440, 1040):
            D.rrect(ctx, x, 1080, 60, 180, 26); D.fill_stroke(ctx, (0.74, 0.34, 0.24), lw=8)
        for x in (560, 1000):
            ctx.rectangle(x, 1250, 22, 48); D.fill_stroke(ctx, (0.40, 0.26, 0.16), lw=5)
        ears = u > EARS_U
        mood = "excited" if up > 0.5 else ("shock" if u > SHUSH_U else ("happy" if ears else "sly"))
        E.bruno(ctx, t, mood, "both_up" if up > 0.5 else "rest", (0.8, -0.2) if u < SHUSH_U else (0.9, 0.0),
                dx=BRUNO_AT - E.BRUNO_X, dy=0, scale=0.95)
        if ears:
            k = _ease((u - EARS_U) / 0.03)
            V.mouse_ears(ctx, BRUNO_AT, GROUND_Y - 318 * 0.95 + 26 - 200 * (1 - k), 1.05)
        if dk > 0.01:                                                    # lights out
            ctx.rectangle(-600, -600, W + 1200, H + 1200); ctx.set_source_rgba(*NIGHT, 0.50 * dk); ctx.fill()
            ctx.rectangle(60, GROUND_Y - 10, 220, 10); ctx.set_source_rgba(1.0, 0.86, 0.40, dk); ctx.fill()   # light under the door
        for su, x, y, size in SQUEAKS:
            if su <= u < su + 0.07:
                k = (u - su) / 0.07
                D.text(ctx, "SQUEAK!", x, y - 40 * k, size, color=(1.0, 0.92, 0.40), sw=8, alpha=1 - 0.5 * k)
        if SHUSH_U <= u < LIGHT_U:
            for x, y in ((KIKI_AT, 800), (795, 860), (950, 800)):
                P.speech(ctx, x, y, "SHHH!", 40)
        if up > 0.05:
            F.confetti(ctx, t, x0=0, x1=1080, y0=380, y1=1300, n=30, speed=0.6)
            C.burst(ctx, 640, 720, 150 * up, "SURPRISE!", size=int(20 + 36 * up), fill=(1.0, 0.86, 0.36))
    else:
        C.rest(ctx, t, act, beat)
