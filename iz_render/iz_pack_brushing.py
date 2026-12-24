"""IZ-149 'Brush two minutes, twice a day' (life skill) - gag: in a bright bathroom Kiki holds up a 2 and says brush
for two; Bruno takes it literally and polishes just two teeth. The big mirror shows his grin: two front teeth
sparkle like diamonds while the rest still have spinach and crumbs. Explain: a 2-minute timer ring, a sun for
MORNING and a moon for NIGHT, a fluoride toothpaste tube. Payoff: a full, shiny smile."""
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
    "gag":     dict(top=(0.80, 0.96, 0.92), bot=(0.94, 1.00, 0.98), floor=(0.56, 0.82, 0.80), glow=0.5),
    "hook":    dict(top=(0.30, 0.78, 0.70), bot=(0.70, 0.96, 0.90), floor=(0.14, 0.54, 0.50), glow=1.0),
    "explain": dict(top=(0.96, 1.00, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.76, 0.90, 0.88), glow=0.4),
    "payoff":  dict(top=(0.36, 0.70, 0.96), bot=(0.74, 0.90, 1.00), floor=(0.24, 0.50, 0.80), glow=0.9),
}
MINT = (0.40, 0.84, 0.76)
SPINACH = (0.24, 0.56, 0.24)
TWO_U, BRUSH_U, SHINE_U = 0.25, 0.50, 0.58
COVER_U = 0.84                                                        # cold open: two shiny teeth, the rest a mess
MX, MY = 540, 640                                                     # mirror centre


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def glint(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.new_path()
    for j in range(8):
        rr = r if j % 2 == 0 else r * 0.25
        ang = j * math.pi / 4
        ctx.line_to(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve(); ctx.set_source_rgba(0.40, 0.80, 1.0, a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def grin(ctx, x, y, s, shine, t, all_clean=False):
    """A big toothy grin (the mirror's view): 8 teeth; `shine` lights the two front ones."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-230, -40); ctx.curve_to(-150, 120, 150, 120, 230, -40); ctx.curve_to(120, -10, -120, -10, -230, -40)
    ctx.close_path(); D.fill_stroke(ctx, (0.56, 0.16, 0.22), lw=8)
    for k in range(8):                                                  # top row of teeth
        tx = -196 + 56 * k
        front = k in (3, 4)
        clean = all_clean or (front and shine > 0.5)
        col = WHITE if clean else (0.98, 0.94, 0.80)
        D.rrect(ctx, tx - 24, -38 + 4 * abs(k - 3.5), 48, 62 - 4 * abs(k - 3.5), 10); D.fill_stroke(ctx, col, lw=4)
        if not clean:
            if k % 2 == 0:                                              # spinach bits
                ctx.save(); ctx.translate(tx, 0); ctx.rotate(0.4)
                ctx.rectangle(-12, -6, 24, 14); ctx.set_source_rgb(*SPINACH); ctx.fill(); ctx.restore()
            else:                                                       # crumbs
                for j in range(3):
                    ctx.arc(tx - 10 + 10 * j, 10 - 6 * (j % 2), 4, 0, 2 * math.pi); ctx.set_source_rgb(0.80, 0.60, 0.30); ctx.fill()
    if shine > 0.05 and not all_clean:
        for k in (3, 4):
            glint(ctx, -196 + 56 * k + 14, -40, 52 * shine * (0.8 + 0.2 * math.sin(t * 6 + k)), a=shine)
    if all_clean:
        for k in range(0, 8, 2):
            glint(ctx, -196 + 56 * k + 14, -30, 22 * (0.8 + 0.2 * math.sin(t * 5 + k)))
    ctx.restore()


def hourglass(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-60, -150, 120, 16); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=4)
    ctx.rectangle(-60, 134, 120, 16); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=4)
    ctx.move_to(-44, -134); ctx.line_to(44, -134); ctx.line_to(6, 0); ctx.line_to(44, 134); ctx.line_to(-44, 134); ctx.line_to(-6, 0)
    ctx.close_path(); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.8); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    k = (t / 8.0) % 1.0
    ctx.move_to(-30 * (1 - k), -134 + 120 * k); ctx.line_to(30 * (1 - k), -134 + 120 * k); ctx.line_to(4, -6); ctx.line_to(-4, -6)
    ctx.close_path(); ctx.set_source_rgb(0.98, 0.80, 0.40); ctx.fill()
    ctx.move_to(-40 * k, 134); ctx.line_to(40 * k, 134); ctx.line_to(0, 134 - 110 * k); ctx.close_path(); ctx.fill()
    ctx.move_to(0, -6); ctx.line_to(0, 134); ctx.set_source_rgb(0.98, 0.80, 0.40); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        for r in range(9):                                              # tiled wall
            for c in range(9):
                ctx.rectangle(c * 124, 300 + r * 124, 124, 124)
        ctx.set_source_rgba(*INK, 0.06); ctx.set_line_width(3); ctx.stroke()
        D.rrect(ctx, MX - 300, MY - 200, 600, 400, 30); D.fill_stroke(ctx, (0.86, 0.94, 1.0), lw=9)    # the mirror
        ctx.move_to(MX - 260, MY - 120); ctx.line_to(MX - 180, MY - 180)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(12); ctx.stroke()
        shine = _ease((u - SHINE_U) / 0.06)
        zoom = 1.0 + 0.12 * _ease((u - 0.76) / 0.06)                    # the mirror pushes in on the teeth
        grin(ctx, MX, MY + 20, 1.12 * zoom, shine, t)
        P.sink(ctx, MX, GROUND_Y - 250)
        hourglass(ctx, 930, GROUND_Y - 400, t, 0.8)
        D.rrect(ctx, 870, GROUND_Y - 260, 120, 20, 6); D.fill_stroke(ctx, WHITE, lw=4)            # little shelf
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.toothbrush(ctx, x, y + 10, 1.0, rot=-0.6 + 0.3 * math.sin(t * 6 + i),
                                                                col=((0.30, 0.70, 0.92), (0.95, 0.36, 0.46), (0.40, 0.78, 0.46))[i % 3]), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "TWICE A DAY", (0.20, 0.66, 0.60))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            cx, cy = 540, 740                                            # the 2-minute timer
            ctx.arc(cx, cy, 130, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=8)
            k = min(1.0, (t - h0) / 3.0)
            ctx.arc(cx, cy, 112, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k)
            ctx.set_source_rgb(*MINT); ctx.set_line_width(26); ctx.stroke()
            D.text(ctx, "2 MIN", cx, cy, 58, color=INK, sw=0)
            C.sun(ctx, t, 268, 700, 64)                                  # Dec 22: labels inside every explain shot
            D.label(ctx, "MORNING", 268, 820, 36, INK, (1.0, 0.86, 0.40))
            ctx.arc(815, 700, 60, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.94, 0.70); ctx.fill()
            ctx.arc(791, 684, 56, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 1.0, 1.0); ctx.fill()
            ctx.arc(815, 700, 60, -1.2, 2.0); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            D.label(ctx, "NIGHT", 815, 820, 36, WHITE, (0.30, 0.34, 0.66))
            ctx.save(); ctx.translate(540, 960); ctx.rotate(-0.05)        # fluoride toothpaste
            D.rrect(ctx, -170, -44, 300, 88, 30); D.fill_stroke(ctx, WHITE, lw=6)
            ctx.rectangle(130, -26, 50, 52); D.fill_stroke(ctx, (0.30, 0.62, 0.96), lw=5)
            D.text(ctx, "FLUORIDE", -20, 2, 36, color=(0.20, 0.56, 0.86), sw=0)
            ctx.restore()
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=14, y1=700, seed=9)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        # Kiki holds up a 2
        kp = "up" if TWO_U < u < BRUSH_U + 0.1 else ("chin" if u > 0.76 else "rest")
        E.kiki(ctx, t, "wise" if u < 0.76 else "shock", kp, (-0.6, -0.2), dx=900 - E.KIKI_X, dy=0, scale=0.78)
        if TWO_U < u < BRUSH_U + 0.1:
            kx, ky = C.kiki_at(t, -60, -330, dx=900 - E.KIKI_X, s=0.78)
            kx, ky = C.keep_in(ctx, kx, ky - 80, 64, 74); ky += 80              # Dec 22: the 2-card stays inside close-ups
            D.rrect(ctx, kx - 60, ky - 150, 120, 140, 16); D.fill_stroke(ctx, WHITE, lw=6)
            D.text(ctx, "2", kx, ky - 80, 100, color=(0.20, 0.66, 0.60), sw=0)
        bx = 320
        brushing = BRUSH_U <= u < 0.76
        E.bruno(ctx, t, "happy" if u < BRUSH_U else ("excited" if u < 0.76 else "sly"), "point" if brushing else "rest",
                (0.6, -0.6), dx=bx - E.BRUNO_X, dy=0, scale=0.96)
        mx, my = C.bruno_at(t, 0, -190, dx=bx - E.BRUNO_X, s=0.96)
        if brushing:                                                    # brushing just the front two, foam flying
            V.toothbrush(ctx, mx + 30 + 16 * math.sin(t * 22), my, 0.9, rot=-0.3)
            for i in range(6):
                ph = (t * 1.4 + i / 6) % 1.0
                P.bubble(ctx, mx + 60 + 140 * ph * math.cos(i), my - 40 - 200 * ph, 14 + 10 * (i % 3), a=0.8 * (1 - ph))
            if int(t * 3) % 2 == 0:
                C.burst(ctx, mx + 210, my - 220, 70, "SCRUB!", size=26)
        elif u < BRUSH_U:
            V.toothbrush(ctx, mx + 150, my + 30, 0.9, rot=-1.2)
            if u > TWO_U:
                R.qmark(ctx, bx, my - 300, 120, col=(0.20, 0.66, 0.60))
        if u > 0.80:
            P.speech(ctx, bx + 10, my - 330, "ALL DONE!", 40)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        grin(ctx, 920, 1010, 0.5, 1.0, t, all_clean=True)                # the full, shiny smile
    else:
        C.rest(ctx, t, act, beat)
