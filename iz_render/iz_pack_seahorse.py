"""IZ-130 'Seahorse dads have the babies' (animal fact) - gag: an underwater baby party with a CONGRATS, MOM! banner;
Bruno in a bubble helmet waits by the sea-sponge couch, then a cloud of tiny seahorses bursts from the DAD's pouch
and Bruno flops onto the couch. Explain: Mom gives Dad the eggs, they grow in his pouch, up to 1,000 babies.
Payoff: babies swirling round under the recap card (the banner was dropped Dec 25: it hid behind the card)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props4 as F
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.10, 0.46, 0.60), bot=(0.36, 0.76, 0.80), floor=(0.88, 0.80, 0.58), glow=0.4),
    "hook":    dict(top=(0.14, 0.62, 0.72), bot=(0.50, 0.88, 0.88), floor=(0.10, 0.44, 0.52), glow=1.0),
    "explain": dict(top=(0.88, 0.97, 0.98), bot=(0.98, 1.00, 1.00), floor=(0.62, 0.78, 0.80), glow=0.4),
    "payoff":  dict(top=(0.20, 0.52, 0.76), bot=(0.56, 0.84, 0.94), floor=(0.88, 0.80, 0.58), glow=0.9),
}
DAD = (1.0, 0.72, 0.30)
MOM = (0.98, 0.56, 0.70)
BABY = ((1.0, 0.80, 0.40), (0.98, 0.64, 0.74), (0.70, 0.86, 0.50))


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def sea_floor(ctx, t):
    for i in range(5):                                                          # light rays
        x = 120 + 230 * i + 40 * math.sin(t * 0.5 + i)
        ctx.move_to(x - 30, 140); ctx.line_to(x + 30, 140); ctx.line_to(x + 160, GROUND_Y); ctx.line_to(x + 40, GROUND_Y); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    for kx in (60, 1010):                                                       # kelp
        ctx.move_to(kx, GROUND_Y)
        for k in range(1, 9):
            ctx.line_to(kx + 30 * math.sin(t * 1.5 + k * 0.8), GROUND_Y - 90 * k)
        ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_join(1); ctx.stroke_preserve()
        ctx.set_source_rgb(0.30, 0.66, 0.36); ctx.set_line_width(24); ctx.stroke()
    for i in range(10):
        ph = (t * 0.3 + i / 10) % 1.0
        P.bubble(ctx, (i * 113) % W, GROUND_Y - 1100 * ph, 10 + (i % 3) * 6, a=0.7)


def banner(ctx, t, word):
    Q.bunting(ctx, 405, t)
    D.rrect(ctx, 350, 470, 380, 150, 24); D.fill_stroke(ctx, (1.0, 0.96, 0.86), lw=7)   # Dec 22: fits every close-up
    D.text(ctx, "CONGRATS,", 540, 518, 56, (0.92, 0.36, 0.46), stroke=INK, sw=0)
    D.text(ctx, word + "!", 540, 583, 64, (0.92, 0.36, 0.46), stroke=INK, sw=0)


def babies(ctx, t, x, y, k, n=14):
    for i in range(n):
        ph = (k + i / n * 0.6) % 1.0 if k > 0 else 0
        if k <= 0:
            return
        r = 60 + 380 * ph
        a = i * 2.4 + t * 0.8
        V.seahorse(ctx, x + r * math.cos(a), y - 120 - r * 0.7 * abs(math.sin(a)), 0.22, t=t + i, col=BABY[i % 3], flip=1 if i % 2 else -1)


def sponge_couch(ctx, x, y):
    D.rrect(ctx, x - 200, y - 140, 400, 140, 30); D.fill_stroke(ctx, (0.98, 0.84, 0.36), lw=7)
    D.rrect(ctx, x - 230, y - 230, 460, 110, 30); D.fill_stroke(ctx, (0.98, 0.84, 0.36), lw=7)
    for i in range(10):
        ctx.arc(x - 180 + 40 * i, y - 170 + 18 * math.sin(i * 2.1), 10, 0, 2 * math.pi); ctx.set_source_rgba(0.80, 0.62, 0.18, 0.8); ctx.fill()


def bubble_helmet(ctx, x, y, r=150):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.96, 1.0, 0.22); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x - r * 0.4, y - r * 0.4, r * 0.3, math.pi, 1.5 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        sea_floor(ctx, t)
        banner(ctx, t, "MOM")
        sponge_couch(ctx, 300, GROUND_Y + 20)
    elif act == "hook":
        sea_floor(ctx, t)
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.seahorse(ctx, x, y + 150, 0.6, t=t + i, col=(DAD, MOM, BABY[2])[i % 3],
                                                              flip=1 if i % 2 else -1), amp=130)
    elif act == "explain":
        C.sign(ctx, t, "DAD CARRIES THE EGGS", (0.20, 0.56, 0.70))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(0.9 * a, 0.9 * a)     # Dec 22: x 236-895, inside every explain shot
            V.seahorse(ctx, -280, 40, 0.8, t=t, col=MOM, flip=1)
            D.label(ctx, "MOM", -280, 100, 34, WHITE, INK)
            P.arrow(ctx, -190, -120, -70, -120, col=(0.92, 0.36, 0.46))
            for k in range(4):
                ctx.arc(-166 + 24 * k, -160, 12, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.92, 0.60), lw=3)
            V.seahorse(ctx, 20, 40, 0.8, t=t, col=DAD, pouch=1.0, flip=1)
            D.label(ctx, "DAD'S POUCH", 20, 100, 34, WHITE, INK)
            P.arrow(ctx, 125, -120, 205, -120, col=(0.20, 0.56, 0.70))
            for i in range(9):
                V.seahorse(ctx, 245 + 40 * (i % 3), -60 - 70 * (i // 3), 0.16, t=t + i, col=BABY[i % 3])
            D.label(ctx, "UP TO 1,000", 285, 100, 34, (1.0, 0.86, 0.30), INK)
            ctx.restore()
    else:
        sea_floor(ctx, t)    # Dec 25: no banner in the payoff; it sat behind the recap card with only its bunting ends showing


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        k = max(0.0, (u - 0.35) / 0.65)                                         # babies from a third of the way in
        flop = min(1.0, max(0.0, (u - 0.62) / 0.12))
        V.seahorse(ctx, 830, GROUND_Y - 120, 1.7, t=t, col=DAD, pouch=1.0 - 0.5 * k, flip=-1)
        if k > 0:
            babies(ctx, t, 830, GROUND_Y - 260, (t * 0.5) % 1.0 + 0.001)
        dy = -60 * math.sin(flop * math.pi) + 10 * flop
        E.bruno(ctx, t, "shock" if k > 0 else "happy", "both_up" if k > 0 else "present", (0.8, -0.2), dx=-90, dy=dy - 40 * flop)
        hx, hy = C.bruno_at(t, 0, -232, dx=-90, dy=dy - 40 * flop)
        bubble_helmet(ctx, hx, hy, 140)
        if k > 0:
            R_ = "WAIT, DAD?!"
            Q.speed_lines(ctx, 700, 760, n=4, length=140, a=0.6, dirn=-1)
            P.speech(ctx, 300, 760, R_, 40)
        else:
            Q.box(ctx, 560, GROUND_Y + 10, 150, 110, col=(0.98, 0.62, 0.74))
        E.kiki(ctx, t, "excited", "both_up", (0.6, -0.4), dx=-560, dy=-560 + 20 * math.sin(t * 2), scale=0.6)
        kx, ky = C.kiki_at(t, 0, -200, dx=-560, dy=-560 + 20 * math.sin(t * 2), s=0.6)
        bubble_helmet(ctx, kx, ky, 80)
    else:
        C.rest(ctx, t, act, beat)
        if act == "payoff":
            babies(ctx, t, 540, 1000, (t * 0.35) % 1.0 + 0.001, n=10)
