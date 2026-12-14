"""IZ-085 world proverb 'even monkeys fall from trees' (Japan) - gag: Bruno watches a champion climbing monkey
covered in gold medals; it slips on a leaf, BONK. Explain: in Japan they say even experts make mistakes (a
Japan tag, an OOPS and a thumbs up). Payoff: the champ climbs back up."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.56, 0.82, 0.62), bot=(0.82, 0.94, 0.80), floor=(0.40, 0.58, 0.30), glow=0.0),
    "hook":    dict(top=(0.98, 0.70, 0.36), bot=(1.00, 0.88, 0.60), floor=(0.60, 0.46, 0.26), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.92), bot=(1.00, 0.97, 0.96), floor=(0.70, 0.60, 0.60), glow=0.4),
    "payoff":  dict(top=(0.62, 0.86, 0.70), bot=(0.86, 0.96, 0.84), floor=(0.42, 0.62, 0.34), glow=0.9),
}
RED = (0.86, 0.14, 0.22)


def jungle_tree(ctx, x, y, h):
    D.rrect(ctx, x - 40, y - h, 80, h, 20); D.fill_stroke(ctx, (0.56, 0.38, 0.24), lw=7)
    for dx, dy, r in ((-120, -h - 20, 110), (100, -h - 40, 120), (0, -h - 120, 130)):
        C.disc(ctx, x + dx, y + dy, r, (0.26, 0.58, 0.30), lw=7)


def medals(ctx, x, y):
    for k in range(3):
        mx = x - 30 + 30 * k
        ctx.move_to(mx - 10, y - 40); ctx.line_to(mx, y); ctx.line_to(mx + 10, y - 40)
        ctx.set_source_rgb(*RED); ctx.set_line_width(6); ctx.stroke()
        C.disc(ctx, mx, y + 10, 16, (1.0, 0.82, 0.24), lw=4)


def japan_flag(ctx, x, y, w=200):
    ctx.rectangle(x - w / 2, y - w / 3, w, 2 * w / 3); D.fill_stroke(ctx, WHITE, lw=6)
    C.disc(ctx, x, y, w * 0.2, RED, lw=0)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        jungle_tree(ctx, 760, GROUND_Y, 520)
        ctx.move_to(560, 620); ctx.curve_to(600, 760, 620, 880, 640, 920)   # the vine
        ctx.set_source_rgb(0.30, 0.56, 0.26); ctx.set_line_width(12); ctx.stroke()
        for x in (100, 260):
            for k in range(3):
                ctx.save(); ctx.translate(x, 1150 - 40 * k); ctx.rotate(-0.6 + 0.6 * k); ctx.scale(1, 0.35)
                ctx.arc(0, -80, 80, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.30, 0.66, 0.34), lw=5)
    elif act == "hook":
        for i in range(4):
            sw = 0.5 * math.sin((t / beat) * math.pi + i)
            x0 = 160 + i * 250
            ctx.move_to(x0, 380); ctx.line_to(x0 + 260 * math.sin(sw), 380 + 260 * math.cos(sw))
            ctx.set_source_rgb(0.30, 0.56, 0.26); ctx.set_line_width(10); ctx.stroke()
            P.monkey(ctx, x0 + 260 * math.sin(sw), 380 + 330 * math.cos(sw), 0.8, t, arms_up=1.0)
    elif act == "explain":
        C.sign(ctx, t, "EVEN EXPERTS MAKE MISTAKES", (0.80, 0.16, 0.24), w=780)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            japan_flag(ctx, -230, -100, 220)
            D.label(ctx, "JAPAN", -230, 20, 40, WHITE, RED)
            P.speech(ctx, 160, -170, "OOPS!", size=56)
            if t - h0 > 1.2:
                C.burst(ctx, 180, 40, 90, "OK!", 50, fill=(0.80, 0.96, 0.80), col=(0.20, 0.56, 0.30))
            ctx.restore()
    else:
        jungle_tree(ctx, 540, 1100, 260)
        P.monkey(ctx, 540, 820 - 30 * abs(math.sin(t * 3)), 0.7, t, arms_up=1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        u = ((t - g0) % 3.0) / 3.0
        if u < 0.5:   # swinging proudly on the vine
            mx, my = 640 + 30 * math.sin(t * 4), 960
            P.monkey(ctx, mx, my, 1.4, t, arms_up=1.0); medals(ctx, mx, my + 30)
        else:         # slip and fall
            k = min(1.0, (u - 0.5) / 0.25)
            mx, my = 660, 960 + 300 * k * k
            C.tilted(ctx, 2.6 * k, mx, my, lambda: P.monkey(ctx, mx, my, 1.4, t, arms_up=1.0))
            if k >= 1.0:
                C.burst(ctx, 660, 1080, 110, "BONK!", 44)
        E.bruno(ctx, t, "shock", "both_up", (0.8, -0.6), dx=-140)
        C.burst(ctx, 200, 620, 100, "WHOA!", 46)
        E.kiki(ctx, t, "wise", "chin", (-0.6, -0.2), dx=320, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
