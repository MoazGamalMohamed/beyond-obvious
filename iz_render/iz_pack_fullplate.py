"""IZ-074 'have a lot on your plate' - gag: Bruno balances one plate piled to the sky (pancakes, pizza, apple pie,
spaghetti, cake, peas) and it wobbles. Explain: lots to do (a to-do list ticking: homework, chores, practice).
Payoff: plates spin, everything gets done."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.90, 0.74), bot=(1.00, 0.97, 0.88), floor=(0.62, 0.70, 0.78), glow=0.0),
    "hook":    dict(top=(0.36, 0.78, 0.60), bot=(0.70, 0.94, 0.78), floor=(0.30, 0.56, 0.44), glow=1.0),
    "explain": dict(top=(0.94, 0.62, 0.40), bot=(1.00, 0.84, 0.66), floor=(0.62, 0.44, 0.34), glow=0.4),
    "payoff":  dict(top=(0.60, 0.70, 0.98), bot=(0.86, 0.90, 1.00), floor=(0.50, 0.56, 0.74), glow=0.9),
}


def tower(ctx, x, y, t):
    """The food stack, bottom at (x, y); it sways about its base."""
    sw = 0.07 * math.sin(t * 3.2)
    ctx.save(); ctx.translate(x, y); ctx.rotate(sw)
    Q.plate(ctx, 0, 0, 340)
    yy = -14
    for k in range(3):   # pancakes
        ctx.save(); ctx.translate(0, yy); ctx.scale(1, 0.3); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=5); yy -= 30
    ctx.move_to(-110, yy + 10); ctx.line_to(110, yy + 10); ctx.line_to(0, yy - 120); ctx.close_path()   # pizza slice
    D.fill_stroke(ctx, (0.98, 0.82, 0.40), lw=6)
    for px, py in ((-30, yy - 10), (30, yy - 20), (0, yy - 60)):
        C.disc(ctx, px, py, 14, (0.90, 0.30, 0.26), lw=3)
    yy -= 120
    D.rrect(ctx, -100, yy - 70, 200, 70, 20); D.fill_stroke(ctx, (0.90, 0.64, 0.36), lw=6)   # apple pie
    for k in range(4):
        ctx.move_to(-80 + 50 * k, yy - 60); ctx.line_to(-60 + 50 * k, yy - 10)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    yy -= 70
    ctx.save(); ctx.translate(0, yy - 30); ctx.scale(1, 0.55); ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.restore()  # spaghetti
    D.fill_stroke(ctx, (0.98, 0.86, 0.50), lw=5)
    for k in range(6):
        ctx.arc(-50 + 20 * k, yy - 30, 14, math.pi, 2 * math.pi)
    ctx.set_source_rgb(0.80, 0.56, 0.20); ctx.set_line_width(4); ctx.stroke()
    C.disc(ctx, 10, yy - 70, 20, (0.70, 0.30, 0.24), lw=4)
    yy -= 70
    Q.cake_slice(ctx, 0, yy, 0.75)
    yy -= 110
    for k in range(5):   # the tower of peas
        Q.pea(ctx, 0, yy - 30 - 44 * k, 22)
    ctx.restore()


def todo(ctx, t, h0):
    D.rrect(ctx, -220, -230, 440, 460, 18); D.fill_stroke(ctx, (1.0, 0.98, 0.90), lw=7)
    D.text(ctx, "TO DO", 0, -180, 50, INK)
    for k, item in enumerate(("HOMEWORK", "CHORES", "PRACTICE")):
        y = -90 + k * 100
        D.rrect(ctx, -190, y - 30, 60, 60, 10); D.fill_stroke(ctx, WHITE, lw=5)
        D.text(ctx, item, 30, y, 44, INK)
        if t - h0 > 0.9 + 0.7 * k:
            P.tick(ctx, -160, y, 0.8)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        D.rrect(ctx, -20, 980, W + 40, 60, 6); D.fill_stroke(ctx, (0.86, 0.80, 0.70), lw=6)   # counter top
        ctx.rectangle(0, 1040, W, 260); ctx.set_source_rgb(0.74, 0.86, 0.80); ctx.fill()
        for x in (60, 330, 600, 870):
            D.rrect(ctx, x, 1070, 220, 200, 10); D.fill_stroke(ctx, (0.80, 0.92, 0.86), lw=5)
        C.wall_window(ctx, 760, 540, 240, 220)
    elif act == "hook":
        for i in range(5):
            x = 140 + i * 200; y = 820 + 40 * abs(math.sin((t / beat) * math.pi + i))
            ctx.move_to(x, y + 30); ctx.line_to(x, y + 260); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(t * 6 + i)); Q.plate(ctx, 0, 0, 170); ctx.restore()
    elif act == "explain":
        C.sign(ctx, t, "LOTS TO DO", (0.86, 0.40, 0.20))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a); todo(ctx, t, h0); ctx.restore()
    else:
        for i in range(4):
            x = 160 + i * 250
            ctx.save(); ctx.translate(x, 900 + 20 * math.sin(t * 4 + i)); ctx.rotate(t * 3 + i); Q.plate(ctx, 0, 0, 150); ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "panic", "both_up", (0.0, -1.0), dx=40, dy=-6 * abs(math.sin(t * 3.2)))
        hx, hy = C.bruno_at(t, 0, -425, dx=40)
        tower(ctx, hx, hy, t)
        E.kiki(ctx, t, "panic", "both_up", (-0.8, -0.6), dx=270, scale=0.66)
        C.burst(ctx, 880, 640, 110, "CAREFUL!", 36)
    else:
        C.rest(ctx, t, act, beat)
