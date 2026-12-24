"""IZ-140 'Cut corners' - gag: in a bright craft room Bruno takes giant scissors and snips the corners off
everything: the rug, the curtains, his sandwich and his homework; little triangles rain down like confetti and now
nothing fits. Explain: rush and skip steps (a checklist with two steps skipped and a wobbly result). Payoff: the
homework done properly, every answer checked."""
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
    "gag":     dict(top=(0.97, 0.97, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.36, 0.56, 0.90), glow=0.5),
    "hook":    dict(top=(0.92, 0.22, 0.26), bot=(1.00, 0.52, 0.50), floor=(0.66, 0.12, 0.16), glow=1.0),
    "explain": dict(top=(1.00, 0.97, 0.84), bot=(1.00, 1.00, 0.96), floor=(0.88, 0.80, 0.52), glow=0.4),
    "payoff":  dict(top=(0.24, 0.46, 0.90), bot=(0.56, 0.74, 1.00), floor=(0.20, 0.36, 0.70), glow=0.9),
}
RED, BLUE, YEL = (0.92, 0.24, 0.26), (0.26, 0.48, 0.92), (1.0, 0.82, 0.22)
# target: (snip starts at u, Bruno x, scissors point)
TARGETS = {"rug": (0.06, 470, (640, GROUND_Y + 40)), "curtain": (0.30, 400, (420, 900)),
           "sandwich": (0.52, 600, (790, 1010)), "homework": (0.64, 740, (950, 930))}
COVER_U = 0.62                                                        # cold open: mid-snip, triangles flying


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def cut_k(name, u):
    return _ease((u - TARGETS[name][0]) / 0.10)


def octo(ctx, x0, y0, w, h, c):
    """A rectangle with its four corners snipped off by c px."""
    ctx.move_to(x0 + c, y0); ctx.line_to(x0 + w - c, y0); ctx.line_to(x0 + w, y0 + c); ctx.line_to(x0 + w, y0 + h - c)
    ctx.line_to(x0 + w - c, y0 + h); ctx.line_to(x0 + c, y0 + h); ctx.line_to(x0, y0 + h - c); ctx.line_to(x0, y0 + c)
    ctx.close_path()


def tri(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(-s, -s * 0.6); ctx.line_to(s, -s * 0.6); ctx.line_to(-s, s); ctx.close_path(); D.fill_stroke(ctx, col, lw=4)
    ctx.restore()


def homework(ctx, x, y, w, h, c, ticks=0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    octo(ctx, -w / 2, -h / 2, w, h, c); D.fill_stroke(ctx, WHITE, lw=6)
    D.text(ctx, "HOMEWORK", 0, -h / 2 + 34, 26, color=BLUE, sw=0)
    for k in range(4):
        yy = -h / 2 + 80 + k * (h - 110) / 4
        ctx.move_to(-w / 2 + 26, yy); ctx.line_to(w / 2 - (70 if ticks else 26), yy)
        ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(5); ctx.stroke()
        if k < ticks:
            P.tick(ctx, w / 2 - 38, yy - 6, 0.36)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        for k in range(12):                                            # polka-dot wallpaper
            ctx.arc(60 + 180 * (k % 6) + 90 * (k // 6), 360 + 220 * (k // 6), 16, 0, 2 * math.pi)
            ctx.set_source_rgba(*(RED, BLUE, YEL)[k % 3], 0.25); ctx.fill()
        # window with curtains; their bottom corners get snipped
        C.wall_window(ctx, 150, 600, 220, 260, sky=(0.70, 0.86, 1.0))
        ck = 46 * cut_k("curtain", u)
        for x0 in (90, 330):
            octo(ctx, x0, 560, 100, 360, ck); D.fill_stroke(ctx, RED, lw=5)
        ctx.rectangle(70, 548, 380, 16); D.fill_stroke(ctx, (0.56, 0.36, 0.22), lw=4)
        # shelf with paint pots (Kiki's perch)
        ctx.rectangle(720, 820, 330, 22); D.fill_stroke(ctx, (0.74, 0.52, 0.30), lw=5)
        for k, col in enumerate((RED, BLUE)):
            D.rrect(ctx, 960 + 50 * k - 20, 760, 40, 60, 6); D.fill_stroke(ctx, col, lw=4)
        # table with the sandwich and the homework
        ctx.rectangle(700, 1060, 360, 24); D.fill_stroke(ctx, (0.92, 0.72, 0.36), lw=5)
        for x in (730, 1020):
            ctx.rectangle(x - 10, 1084, 20, GROUND_Y - 1084); D.fill_stroke(ctx, (0.80, 0.60, 0.30), lw=4)
        Q.plate(ctx, 790, 1060, w=200)
        sk = 20 * cut_k("sandwich", u)
        octo(ctx, 730, 960, 120, 90, sk); D.fill_stroke(ctx, (0.98, 0.86, 0.60), lw=5)
        octo(ctx, 738, 990, 104, 22, min(sk, 10)); ctx.set_source_rgb(0.48, 0.80, 0.36); ctx.fill()
        homework(ctx, 850, 940, 160, 210, 30 * cut_k("homework", u), rot=0.06)   # Dec 22: x 770-930, inside every gag shot
        # rug on the floor
        rk = 50 * cut_k("rug", u)
        ctx.save(); ctx.translate(540, GROUND_Y + 60); ctx.scale(1.0, 0.36)
        octo(ctx, -380, -150, 760, 300, 2.2 * rk); D.fill_stroke(ctx, YEL, lw=8)
        octo(ctx, -330, -110, 660, 220, max(0.0, rk * 2.2 - 30)); ctx.set_source_rgba(*RED, 0.8); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
        # snipped triangles drifting down like confetti
        for name, (u0, _, (sx, sy)) in TARGETS.items():
            if u > u0 + 0.02:
                for i in range(6):
                    ph = ((u - u0) * 3.2 + i / 6) % 1.0
                    if (u - u0) * 3.2 + i / 6 < 2.0:
                        tri(ctx, sx - 60 + 24 * i + 30 * math.sin(t * 2 + i), sy + 260 * ph, 14, t * 3 + i, (RED, BLUE, YEL)[i % 3])
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.scissors(ctx, x, y, 1.0, rot=-0.5, open_k=0.5 + 0.5 * math.sin(t * 9 + i),
                                                              col=(RED, BLUE, YEL)[i % 3]), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "RUSH AND SKIP STEPS", (0.92, 0.24, 0.26))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(430, 790); ctx.scale(a, a)
            D.rrect(ctx, -230, -230, 460, 460, 22); D.fill_stroke(ctx, WHITE, lw=7)
            for k in range(4):
                yy = -160 + 105 * k
                skipped = k in (1, 2)
                D.rrect(ctx, -190, yy - 30, 60, 60, 10); D.fill_stroke(ctx, WHITE, lw=5)
                D.text(ctx, "STEP %d" % (k + 1), 40, yy, 46, color=(0.70, 0.70, 0.74) if skipped else INK, sw=0)
                if skipped:
                    P.cross(ctx, -160, yy, 0.55)
                    ctx.move_to(-110, yy); ctx.line_to(190, yy); ctx.set_source_rgba(*RED, 0.9); ctx.set_line_width(7); ctx.stroke()
                else:
                    P.tick(ctx, -160, yy - 6, 0.55)
            ctx.restore()
            ang = 0.22 * math.sin(t * 3.0)                               # the wobbly result
            ctx.save(); ctx.translate(800, 1000); ctx.rotate(ang)
            for k, col in enumerate((RED, YEL, BLUE)):
                ctx.save(); ctx.translate(14 * (k % 2) - 7, -70 - 100 * k); ctx.rotate(0.12 * (k - 1))
                D.rrect(ctx, -60, -46, 120, 92, 8); D.fill_stroke(ctx, col, lw=5)
                ctx.restore()
            ctx.restore()
    else:
        homework(ctx, 910, 1010, 220, 290, 0, ticks=4, rot=-0.05)
        F.confetti(ctx, t, x0=600, x1=1080, y0=820, y1=1300, n=12)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "shock" if u > 0.5 else "happy", "both_up" if u > 0.74 else "point", (-0.8, 0.2),
               dx=860 - E.KIKI_X, dy=820 - GROUND_Y, scale=0.56)
        names = list(TARGETS)
        cur = names[0]
        for nm in names:
            if u >= TARGETS[nm][0] - 0.06:
                cur = nm
        u0, bx, (sx, sy) = TARGETS[cur]
        prev = names[max(0, names.index(cur) - 1)]
        k = _ease((u - (u0 - 0.06)) / 0.06)
        bx = TARGETS[prev][1] + (bx - TARGETS[prev][1]) * k
        lost = u > 0.80
        if lost:                                                        # steps back to look: nothing fits now
            bx = bx + (520 - bx) * _ease((u - 0.80) / 0.05)
        E.bruno(ctx, t, "panic" if lost else "excited", "both_up" if lost else "point", (0.8, -0.3 if sy < 1000 else 0.3),
                dx=bx - E.BRUNO_X, dy=0, scale=0.96)
        if not lost:
            snip = abs(math.sin(t * 12))
            px, py = C.bruno_paw(t, "point", side=1, dx=bx - E.BRUNO_X, s=0.96)
            V.scissors(ctx, px + 30, py, 1.15, rot=math.atan2(sy - py, sx - px), open_k=snip, col=RED)
            if int(t * 4) % 2 == 0 and u > u0:
                C.burst(ctx, sx + (90 if sx > 540 else -40), sy - 150, 66, "SNIP!", size=28)
        else:
            for i in range(3):
                R.qmark(ctx, bx - 150 + 150 * i, 800 - 24 * math.sin(t * 4 + i), 110, col=(RED, BLUE, YEL)[i])
    else:
        C.rest(ctx, t, act, beat)
