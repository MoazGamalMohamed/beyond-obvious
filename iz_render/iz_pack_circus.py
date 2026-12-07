"""IZ-061 'not my circus, not my monkeys' (Polish proverb 'Nie moj cyrk, nie moje malpy') - gag: Bruno runs
into the circus ring and the monkeys juggle his hat and tie him up. Explain: a Polish saying - not every
drama is yours to fix. Payoff: popcorn, watching from outside the ring."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.98, 0.92, 0.84), bot=(1.00, 0.97, 0.92), floor=(0.86, 0.62, 0.36), glow=0.0),
    "hook":    dict(top=(0.90, 0.30, 0.36), bot=(0.98, 0.62, 0.50), floor=(0.62, 0.24, 0.28), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.36, 0.30, 0.56), bot=(0.62, 0.50, 0.78), floor=(0.40, 0.30, 0.50), glow=0.9),
}


def popcorn(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(7):
        C.disc(ctx, -40 + 13 * k, -110 - 12 * math.sin(k * 1.3), 20, (1.0, 0.97, 0.86), lw=4)
    ctx.move_to(-56, -110); ctx.line_to(56, -110); ctx.line_to(40, 0); ctx.line_to(-40, 0); ctx.close_path()
    D.fill_stroke(ctx, WHITE, lw=5)
    for k in range(3):
        ctx.move_to(-38 + 32 * k, -106); ctx.line_to(-28 + 28 * k, -4)
    ctx.set_source_rgb(0.90, 0.30, 0.34); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def flag_pl(ctx, x, y, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.rectangle(-120, -70, 240, 70); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.rectangle(-120, 0, 240, 70); ctx.set_source_rgb(0.86, 0.10, 0.24); ctx.fill()
    ctx.rectangle(-120, -70, 240, 140); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        P.tent_stripes(ctx, 120, 760, t)
        ctx.save(); ctx.translate(540, GROUND_Y + 40); ctx.scale(520, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()                       # the ring
    elif act == "hook":
        P.tent_stripes(ctx, 0, 620, t, c1=(0.98, 0.80, 0.30), c2=(0.98, 0.96, 0.90))
        for i, x in enumerate((230, 850)):   # monkeys swinging on trapezes
            sw = 0.5 * math.sin(t * 2 * math.pi / (2 * beat) + i * math.pi)
            px, py = x, 640
            bx, by = px + 260 * math.sin(sw), py + 260 * math.cos(sw)
            ctx.move_to(px - 40, py); ctx.line_to(bx - 40, by); ctx.move_to(px + 40, py); ctx.line_to(bx + 40, by)
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.rectangle(bx - 50, by - 6, 100, 12); D.fill_stroke(ctx, P.WOOD, lw=4)
            P.monkey(ctx, bx, by + 150, 0.9, t, arms_up=1.0)
    elif act == "explain":
        C.sign(ctx, t, "A SAYING FROM POLAND", (0.86, 0.10, 0.24), w=760)
        a = C.pop(t)
        if a > 0.05:
            flag_pl(ctx, 540, 700, a)
            ctx.save(); ctx.translate(540, 920); ctx.scale(a, a)
            D.label(ctx, "NOT MY PROBLEM", 0, 0, 46, fg=WHITE, bg=(0.56, 0.36, 0.86), pad=18)
            ctx.restore()
    else:
        P.tent_stripes(ctx, 60, 520, t, c1=(0.56, 0.36, 0.86), c2=(0.98, 0.96, 0.90))
        for k, x in enumerate((90, 990)):
            P.monkey(ctx, x, 1180, 0.55, t + k, arms_up=0.6)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "panic", "rest", (0.6, -0.8), dx=-60)
        hx, hy = C.bruno_at(t, 0, -170, dx=-60)
        for k in range(3):   # rope around Bruno
            ctx.save(); ctx.translate(hx, hy + 30 * k); ctx.scale(150, 30); ctx.arc(0, 0, 1, 0.1, math.pi - 0.1); ctx.restore()
            ctx.set_source_rgb(0.86, 0.66, 0.36); ctx.set_line_width(10); ctx.stroke()
        for i, x in enumerate((140, 640)):   # juggling monkeys
            P.monkey(ctx, x, 1230, 0.75, t + i, arms_up=1.0)
        ang = t * 4.0
        for k in range(3):   # Bruno's hat and two balls in the air between them
            u = ((ang / (2 * math.pi)) + k / 3) % 1.0
            x = 140 + 500 * u; y = 900 - 320 * math.sin(u * math.pi)
            if k == 0:
                P.hat(ctx, x, y, 0.8, rot=u * 6)
            else:
                P.ball(ctx, x, y, 24, (0.36, 0.62, 0.92) if k == 1 else (0.98, 0.80, 0.30))
        E.kiki(ctx, t, "wise", "chin", (-0.8, 0.0), dx=290, scale=0.74)
        C.burst(ctx, 870, 620, 160, "WHOSE?!", 40)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        popcorn(ctx, 540, GROUND_Y + 60, 0.9)
    else:
        C.rest(ctx, t, act, beat)
