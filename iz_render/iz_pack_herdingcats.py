"""IZ-139 'Herding cats' - gag: in a farmyard Bruno, with a whistle and a shepherd's crook, tries to herd three cats
into a little pen like a sheepdog; they shake their heads, dash off and pop up in odd places: one on the barn roof,
one in a box, one in the laundry basket wearing his socks. Explain: everyone goes their own way (arrows shooting
off in all directions). Payoff: the class photo, every face looking a different way."""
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
    "gag":     dict(top=(0.98, 0.84, 0.52), bot=(1.00, 0.95, 0.80), floor=(0.84, 0.70, 0.36), glow=0.6),
    "hook":    dict(top=(0.86, 0.28, 0.26), bot=(0.98, 0.56, 0.44), floor=(0.62, 0.16, 0.16), glow=1.0),
    "explain": dict(top=(1.00, 0.98, 0.94), bot=(1.00, 1.00, 1.00), floor=(0.88, 0.80, 0.68), glow=0.4),
    "payoff":  dict(top=(0.56, 0.78, 0.98), bot=(0.86, 0.94, 1.00), floor=(0.46, 0.70, 0.40), glow=0.8),
}
BARN = (0.82, 0.22, 0.20)
CATS = ((0.98, 0.66, 0.34), (0.66, 0.66, 0.70), (0.30, 0.30, 0.34))
SCATTER_U = 0.44
# where each cat ends up: (x, y of head, appears at u)
SPOTS = ((235, 470, 0.50), (600, GROUND_Y - 200, 0.62), (935, GROUND_Y - 175, 0.78))
ROW = (610, 750, 890)
COVER_U = 0.86                                                        # cold open: all three cats somewhere odd, Bruno whistling


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def barn(ctx):
    ctx.move_to(10, 720); ctx.line_to(235, 520); ctx.line_to(460, 720); ctx.line_to(460, GROUND_Y); ctx.line_to(10, GROUND_Y)
    ctx.close_path(); D.fill_stroke(ctx, BARN, lw=7)
    ctx.move_to(-10, 734); ctx.line_to(235, 500); ctx.line_to(480, 734)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(WHITE[0], WHITE[1], WHITE[2]); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(130, 1050, 210, GROUND_Y - 1050); D.fill_stroke(ctx, (0.92, 0.88, 0.80), lw=6)
    for a, b in (((130, 1050), (340, GROUND_Y)), ((340, 1050), (130, GROUND_Y))):
        ctx.move_to(*a); ctx.line_to(*b)
    ctx.set_source_rgb(*BARN); ctx.set_line_width(12); ctx.stroke()
    ctx.rectangle(150, 780, 170, 170); D.fill_stroke(ctx, (0.36, 0.22, 0.16), lw=7)          # hayloft opening (Kiki's seat)
    ctx.rectangle(150, 930, 170, 20); D.fill_stroke(ctx, (0.98, 0.84, 0.40), lw=4)


def pen(ctx):
    x0, x1, y = 560, 1060, GROUND_Y - 40
    for x in range(x0, x1 + 1, 72):
        ctx.rectangle(x - 8, y - 150, 16, 150); D.fill_stroke(ctx, (0.90, 0.80, 0.64), lw=4)
    for yy in (y - 120, y - 60):
        ctx.rectangle(x0 - 10, yy, x1 - x0 + 20, 16); D.fill_stroke(ctx, (0.90, 0.80, 0.64), lw=4)


def sock(ctx, x, y, s=1.0, rot=0.0, col=(0.36, 0.62, 0.96)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-22, -70); ctx.line_to(22, -70); ctx.line_to(22, 0); ctx.curve_to(22, 30, 60, 26, 60, 44)
    ctx.curve_to(60, 62, 10, 62, -10, 50); ctx.curve_to(-26, 40, -22, 20, -22, 0); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    for k in range(3):
        ctx.rectangle(-22, -62 + 18 * k, 44, 8); ctx.set_source_rgb(*WHITE); ctx.fill()
    ctx.restore()


def crook(ctx, x, y, s=1.0):
    """Shepherd's crook, (x, y) = where the paw holds it."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 200); ctx.line_to(0, -220); ctx.arc(-40, -220, 40, 0, math.pi * 1.1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.70, 0.48, 0.26); ctx.set_line_width(11); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 880, 330, 90, col=(1.0, 0.80, 0.30))
        C.cloud(ctx, 560, 400, 0.7, col=(1, 1, 1))
        barn(ctx)
        pen(ctx)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: R.kitten(ctx, x, y - 20, 1.25, col=CATS[i % 3], t=t), amp=170)
    elif act == "explain":
        C.sign(ctx, t, "ALL GO THEIR OWN WAY", (0.82, 0.22, 0.20))
        a = C.pop(t)
        if a > 0.05:
            cx, cy = 540, 780
            for i in range(7):
                ang = -math.pi / 2 + i * 2 * math.pi / 7 + 0.15
                L = (150 + 120 * a) * (1.0 + 0.06 * math.sin(t * 4 + i))
                P.arrow(ctx, cx + 50 * math.cos(ang), cy + 50 * math.sin(ang), cx + L * math.cos(ang), cy + 0.8 * L * math.sin(ang),
                        col=(BARN, (0.36, 0.62, 0.96), (0.30, 0.66, 0.40), (0.95, 0.62, 0.20))[i % 4], lw=12, head=30)
            R.kitten(ctx, cx, cy - 20, 0.9, col=CATS[0], t=t)
    else:
        x, y, w, h = 770, 850, 280, 230                                    # the class photo: every face looks a new way
        ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.rotate(0.05); ctx.translate(-x - w / 2, -y - h / 2)
        D.rrect(ctx, x - 14, y - 14, w + 28, h + 60, 10); D.fill_stroke(ctx, WHITE, lw=6)
        ctx.rectangle(x, y, w, h); ctx.set_source_rgb(0.70, 0.86, 1.0); ctx.fill()
        for i, (px, py, rot) in enumerate(((50, 80, -0.6), (140, 70, 3.14), (230, 85, 0.5), (90, 170, 0.0), (190, 170, -1.2))):
            ctx.save(); ctx.translate(x + px, y + py); ctx.rotate(rot)
            R.kitten(ctx, 0, 0, 0.5, col=CATS[i % 3], t=0.0)
            ctx.restore()
        ctx.restore()
        fl = max(0.0, math.sin(t * 2.0)) ** 8                             # camera flash
        if fl > 0.05:
            C.burst(ctx, 1000, 820, 60 + 20 * fl, "", size=10, fill=(1.0, 1.0, 0.85))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "sly" if u > SCATTER_U else "wise", "chin" if u > SCATTER_U else "point", (0.8, 0.2),
               dx=235 - E.KIKI_X, dy=938 - GROUND_Y, scale=0.52)                 # watching from the hayloft
        Q.box(ctx, 600, GROUND_Y, w=210, h=140, col=(0.84, 0.64, 0.40))
        R.basket(ctx, 935, GROUND_Y - 120, 1.0)
        for k, col in enumerate(((0.36, 0.62, 0.96), (0.95, 0.36, 0.46))):    # laundry spilling over the rim
            sock(ctx, 880 + 110 * k, GROUND_Y - 140, 0.75, rot=1.2 - 0.6 * k, col=col)
        for i, col in enumerate(CATS):
            sx, sy, ua = SPOTS[i]
            if u < SCATTER_U:                                            # sitting in a row, saying no
                shake = 0.25 * math.sin(t * 14) if u > 0.27 else 0.0
                ctx.save(); ctx.translate(ROW[i], GROUND_Y - 150); ctx.rotate(shake)
                R.kitten(ctx, 0, 0, 1.2, col=col, t=t)
                ctx.restore()
                if u > 0.29:
                    P.speech(ctx, ROW[i], GROUND_Y - 310 - 40 * (i % 2), "NO!", 36)
            elif u < ua:                                                 # dashing off: a puff and speed lines
                k = (u - SCATTER_U) / max(0.02, ua - SCATTER_U)
                if k < 0.35:
                    R.puff(ctx, ROW[i], GROUND_Y - 110, 80 * (1 - k), a=0.8)
            else:
                pop = min(1.0, (u - ua) / 0.04)
                if i == 1:                                               # in the box
                    ctx.save(); ctx.rectangle(0, 0, W, GROUND_Y - 140); ctx.clip()
                    R.kitten(ctx, sx, sy + 90 * (1 - pop), 1.15, col=col, t=t)
                    ctx.restore()
                elif i == 2:                                             # in the laundry, wearing his socks
                    ctx.save(); ctx.rectangle(0, 0, W, GROUND_Y - 120); ctx.clip()
                    R.kitten(ctx, sx, sy + 90 * (1 - pop), 1.15, col=col, t=t)
                    ctx.restore()
                    sock(ctx, sx + 4, sy - 30 + 90 * (1 - pop), 0.85, rot=-0.35, col=(0.30, 0.74, 0.46))   # his sock, worn as a hat
                else:
                    R.kitten(ctx, sx, sy + 40 * (1 - pop), 1.15, col=col, t=t)
                if pop < 1.0 or int(t * 3 + i) % 3 == 0:
                    Q.sparkle(ctx, sx + 70, sy - 60, 16, col=(1.0, 0.90, 0.40))
        whistle = int(t * 2.4) % 2 == 0
        E.bruno(ctx, t, "panic" if u > 0.55 else "excited", "point", (0.8, -0.2), dx=-60, dy=0, scale=0.96)
        hx, hy = C.bruno_at(t, 0, -196, dx=-60, s=0.96)
        ctx.move_to(hx - 60, hy + 70); ctx.curve_to(hx - 40, hy + 120, hx + 40, hy + 120, hx + 50, hy + 20)   # lanyard
        ctx.set_source_rgb(0.95, 0.36, 0.46); ctx.set_line_width(6); ctx.stroke()
        D.rrect(ctx, hx + 6, hy - 4, 40, 16, 6); D.fill_stroke(ctx, (1.0, 0.80, 0.24), lw=4)   # the whistle at his mouth
        ctx.arc(hx + 60, hy + 8, 20, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.80, 0.24), lw=4)
        px, py = C.bruno_paw(t, "point", side=-1, dx=-60, s=0.96)
        crook(ctx, px, py, 0.9)
        if whistle and u < SCATTER_U + 0.1:
            C.burst(ctx, hx + 150, hy - 150, 70, "TWEET!", size=26)
        elif u > 0.55 and whistle:
            C.burst(ctx, hx + 190, hy - 170, 64, "TWEET?", size=24)
    else:
        C.rest(ctx, t, act, beat)
