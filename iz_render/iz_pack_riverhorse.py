"""IZ-100 'hippopotamus' (word origin) - gag: Bruno in a cowboy hat tries to saddle a hippo like a horse; the
hippo just floats in the river in sunglasses. Explain: Greek hippos = horse + potamos = river, so the hippo is
a river horse. Payoff: the hippo wearing the cowboy hat."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.58, 0.84, 0.98), bot=(0.86, 0.96, 1.00), floor=(0.84, 0.74, 0.50), glow=0.0),
    "hook":    dict(top=(0.20, 0.52, 0.80), bot=(0.46, 0.76, 0.96), floor=(0.20, 0.40, 0.62), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.74), bot=(1.00, 0.97, 0.88), floor=(0.72, 0.62, 0.44), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.54), bot=(1.00, 0.92, 0.78), floor=(0.82, 0.70, 0.46), glow=0.9),
}
RIVER = (0.30, 0.62, 0.86)


def river(ctx, t, x0, y0, col=RIVER):
    ctx.move_to(x0 - 120, H); ctx.curve_to(x0 - 60, y0 + 200, x0 - 20, y0 + 40, x0, y0)
    for k in range(12):
        x = x0 + (W - x0) * k / 11
        ctx.line_to(x, y0 + 10 * math.sin(t * 2.4 + k))
    ctx.line_to(W, H); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    for k in range(5):
        xx = x0 + 60 + k * 90 + 20 * math.sin(t + k)
        ctx.move_to(xx, y0 + 70 + 30 * (k % 2)); ctx.line_to(xx + 50, y0 + 70 + 30 * (k % 2))
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()


def word_card(ctx, x, y, word, gloss, icon, col):
    D.rrect(ctx, x - 170, y - 110, 340, 220, 30); D.fill_stroke(ctx, (1.0, 0.97, 0.88), lw=7)
    D.text(ctx, word, x, y - 40, 52, col)
    D.text(ctx, "= " + gloss, x - 30, y + 60, 46, INK)
    icon(x + 110, y + 40)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 900, 380, 80, rays=10)
        for x, s in ((90, 1.0), (1000, 0.8)):   # reeds
            for k in range(4):
                ctx.move_to(x + 20 * k, GROUND_Y); ctx.curve_to(x + 20 * k - 10, GROUND_Y - 120, x + 20 * k + 10, GROUND_Y - 200, x + 20 * k, GROUND_Y - 260 * s)
            ctx.set_source_rgb(0.30, 0.56, 0.30); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
        river(ctx, t, 560, GROUND_Y - 120)
    elif act == "hook":
        for i in range(8):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            C.drop(ctx, 90 + i * 130, 900 - 160 * b, 1.6)
    elif act == "explain":
        C.sign(ctx, t, "GREEK: RIVER HORSE", (0.24, 0.48, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 780); ctx.scale(a * 0.9, a * 0.9)
            word_card(ctx, -190, -40, "HIPPO", "horse", lambda x, y: None, (0.70, 0.40, 0.24))
            R.horse_head(ctx, -40, 70, 0.42)
            D.text(ctx, "+", 0, -10, 90, INK)
            word_card(ctx, 190, -40, "POTAMUS", "river", lambda x, y: None, RIVER)
            for k in range(3):
                ctx.move_to(270, 20 + 18 * k)
                for j in range(4):
                    ctx.curve_to(280 + 20 * j, 8 + 18 * k, 290 + 20 * j, 32 + 18 * k, 300 + 20 * j, 20 + 18 * k)
            ctx.set_source_rgb(*RIVER); ctx.set_line_width(6); ctx.stroke()
            if t > h0 + 1.2:
                k2 = min(1.0, (t - h0 - 1.2) / 0.5)
                ctx.save(); ctx.translate(0, 190); ctx.scale(k2, k2)
                D.label(ctx, "= RIVER HORSE", 0, 0, 56, WHITE, (0.24, 0.48, 0.80)); ctx.restore()
            ctx.restore()
    else:
        river(ctx, t, 0, 1150, col=(0.36, 0.66, 0.90))
        R.hippo(ctx, 930, 1190, 0.42, t, shades=False, hat=True)
        R.hippo(ctx, 150, 1200, 0.34, t + 1, shades=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        R.hippo(ctx, 800, GROUND_Y - 40, 0.95, t, shades=True)
        E.bruno(ctx, t, "excited", "present", (0.8, -0.2), dx=-150)
        hx, hy = C.bruno_at(t, 0, -318, dx=-150)
        R.cowboy_hat(ctx, hx, hy, 0.78, rot=-0.08)
        px, py = C.bruno_paw(t, "present", side=1, dx=-150)
        R.saddle(ctx, px + 70, py - 20, 0.85, rot=0.1)
        E.kiki(ctx, t, "shock", "both_up", (-0.8, -0.3), dx=110, dy=-268, scale=0.55)
        R.burst(ctx, 290, 700, "YEE-HAW!", 34)
    else:
        C.rest(ctx, t, act, beat)
