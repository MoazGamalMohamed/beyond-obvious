"""IZ-144 'Have a whale of a time' - gag: Bruno rolls a smiling whale in a glass tank on wheels into a garden party
(bunting, a cake, Kiki on the drum); the whale sprays a fountain from its blowhole, soaks the cake and the band,
and a wave spills out of the tank that Bruno rides on a surfboard. Explain: tons of fun (a FUN meter that fills to
the top, confetti). Payoff: a beach day, a sandcastle and a beach ball."""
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
    "gag":     dict(top=(0.98, 0.70, 0.62), bot=(1.00, 0.90, 0.82), floor=(0.44, 0.74, 0.40), glow=0.7),
    "hook":    dict(top=(0.16, 0.48, 0.86), bot=(0.50, 0.78, 0.98), floor=(0.08, 0.30, 0.62), glow=1.0),
    "explain": dict(top=(1.00, 0.96, 0.95), bot=(1.00, 1.00, 1.00), floor=(0.90, 0.78, 0.76), glow=0.4),
    "payoff":  dict(top=(0.40, 0.76, 0.98), bot=(0.80, 0.94, 1.00), floor=(0.98, 0.86, 0.60), glow=0.9),
}
CORAL = (0.98, 0.46, 0.42)
WATER = (0.40, 0.72, 0.96)
ROLL_U, SPRAY_U, SOAK_U, WAVE_U = 0.20, 0.26, 0.50, 0.76
TANK_Y = GROUND_Y - 70                                                # tank floor (it rides on a cart)
COVER_U = 0.86                                                        # cold open: Bruno surfing out of the tank


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def tank_x(u):
    return 170 + 430 * _ease(u / ROLL_U)


def tank(ctx, t, x, u, front):
    """front=False: cart + water + whale; front=True: the glass on top."""
    w, h = 420, 300
    if not front:
        D.rrect(ctx, x - w / 2 - 20, TANK_Y, w + 40, 34, 10); D.fill_stroke(ctx, (0.60, 0.62, 0.70), lw=6)
        spin = t * 6 if u < ROLL_U else 0.0
        for wx in (x - 150, x + 150):
            ctx.arc(wx, TANK_Y + 50, 30, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)
            ctx.move_to(wx, TANK_Y + 50); ctx.line_to(wx + 24 * math.cos(spin), TANK_Y + 50 + 24 * math.sin(spin))
            ctx.set_source_rgb(*WHITE); ctx.set_line_width(5); ctx.stroke()
        lvl = h * (0.78 - 0.30 * _ease((u - WAVE_U) / 0.08))
        ctx.rectangle(x - w / 2, TANK_Y - lvl, w, lvl); ctx.set_source_rgba(*WATER, 0.85); ctx.fill()
        spout = 0.0
        if u > SPRAY_U:
            spout = 0.9 + 0.15 * math.sin(t * 5)
        V.whale(ctx, x - 10, TANK_Y - 10, 0.62, t=t, spout=spout if u < WAVE_U + 0.02 else 0.3, col=(0.36, 0.56, 0.90))
    else:
        ctx.rectangle(x - w / 2, TANK_Y - h, w, h); ctx.set_source_rgba(1, 1, 1, 0.16); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(x - w / 2 + 30, TANK_Y - h + 30); ctx.line_to(x - w / 2 + 80, TANK_Y - h + 30)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.stroke()


def rain(ctx, t, x0, x1, y0, y1, n=10):
    for i in range(n):
        ph = (t * 1.6 + i / n) % 1.0
        C.drop(ctx, x0 + (x1 - x0) * ((i * 0.37) % 1.0), y0 + (y1 - y0) * ph, 0.7, col=(0.70, 0.88, 1.0), a=1 - 0.5 * ph)


def sandcastle(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sand = (0.96, 0.80, 0.50)
    ctx.rectangle(-120, -110, 240, 110); D.fill_stroke(ctx, sand, lw=6)
    for tx in (-90, 90):
        ctx.rectangle(tx - 40, -200, 80, 90); D.fill_stroke(ctx, sand, lw=6)
        for k in range(3):
            ctx.rectangle(tx - 40 + 30 * k, -224, 20, 24); D.fill_stroke(ctx, sand, lw=4)
    ctx.rectangle(-30, -60, 60, 60); ctx.set_source_rgb(0.70, 0.52, 0.30); ctx.fill()
    ctx.move_to(90, -224); ctx.line_to(90, -300); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(90, -300); ctx.line_to(150, -280); ctx.line_to(90, -262); ctx.close_path(); D.fill_stroke(ctx, CORAL, lw=4)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        Q.bunting(ctx, 380, t)
        Q.bunting(ctx, 560, t + 1.0)
        R.bush(ctx, 980, GROUND_Y - 100, 1.1)
        # cake on its table at the right
        ctx.rectangle(800, 1060, 240, 20); D.fill_stroke(ctx, WHITE, lw=5)
        for x in (820, 1020):
            ctx.rectangle(x - 8, 1080, 16, GROUND_Y - 1080); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=4)
        R.whole_cake(ctx, 920, 1060, 0.72, candles=3, t=t)
        soaked = _ease((u - SOAK_U) / 0.05)
        if soaked > 0.02:                                              # icing drips, a puddle
            for k in range(5):
                ctx.move_to(840 + 40 * k, 980); ctx.line_to(840 + 40 * k, 980 + (30 + 14 * (k % 2)) * soaked)
            ctx.set_source_rgb(0.98, 0.88, 0.62); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
            rain(ctx, t, 780, 1060, 700, 1060, n=8)
            rain(ctx, t + 0.3, 40, 300, 760, 1200, n=8)
        x = tank_x(u)
        tank(ctx, t, x, u, front=False)
        tank(ctx, t, x, u, front=True)
        if SPRAY_U < u < WAVE_U + 0.04:                                 # the blowhole fountain, high over the party
            fx, fy = x - 10 + 25, TANK_Y - 10 - 0.62 * 226
            top = 430 + 30 * math.sin(t * 5)
            ctx.move_to(fx - 14, fy); ctx.curve_to(fx - 30, top + 120, fx + 30, top + 120, fx + 14, fy)
            ctx.set_source_rgba(0.80, 0.94, 1.0, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            for i in range(14):                                         # droplets arcing out to both sides
                ph = (t * 0.9 + i / 14) % 1.0
                sd = -1 if i % 2 else 1
                reach = (430 if sd < 0 else 330) if u > SOAK_U else 160
                dx = sd * reach * ph
                dy = top + 40 - 300 * math.sin(math.pi * 0.5 * ph) + 700 * ph * ph
                C.drop(ctx, fx + dx, dy, 0.8, col=(0.70, 0.88, 1.0), a=1 - 0.5 * ph)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.whale(ctx, x, y + 90, 0.36, t=t + i, spout=0.5 + 0.5 * abs(math.sin(t * 4 + i))), amp=140)
    elif act == "explain":
        C.sign(ctx, t, "TONS OF FUN", CORAL)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            k = _ease((t - h0) / 2.4)
            ctx.save(); ctx.translate(540, 1000); ctx.scale(a, a)
            D.rrect(ctx, -70, -400, 140, 400, 60); D.fill_stroke(ctx, WHITE, lw=7)   # Dec 22: top at y 600, clear of the sign
            if k > 0.02:
                ctx.save(); D.rrect(ctx, -56, -386, 112, 372, 50); ctx.clip()
                ctx.rectangle(-60, -14 - 372 * k, 120, 372 * k); ctx.set_source_rgb(*CORAL); ctx.fill()
                ctx.restore()
            for j in range(1, 5):
                ctx.move_to(70, -14 - 372 * j / 5); ctx.line_to(100, -14 - 372 * j / 5)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            D.label(ctx, "FUN", 0, 50, 48, WHITE, CORAL)
            if k > 0.97:
                C.burst(ctx, -200, -300, 80, "", size=10, fill=(1.0, 0.90, 0.40))
                V.whale(ctx, -200, -250, 0.32, t=t, spout=0.8)
            ctx.restore()
            if k > 0.97:
                F.confetti(ctx, t, x0=120, x1=960, y0=420, y1=1100, n=26)
    else:
        ctx.rectangle(0, GROUND_Y - 160, W, 80); ctx.set_source_rgb(0.30, 0.62, 0.92); ctx.fill()     # the sea
        for k in range(8):
            ph = (t * 0.4 + k / 8) % 1.0
            ctx.arc(1080 * ph, GROUND_Y - 160, 40, math.pi, 2 * math.pi); ctx.set_source_rgb(*WHITE); ctx.fill()
        C.sun(ctx, t, 900, 360, 80)
        sandcastle(ctx, 920, GROUND_Y + 10, 0.8)
        Q.striped_ball(ctx, 1000, GROUND_Y - 40 - 50 * abs(math.sin(t * 3)), 40, spin=t * 3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        soaked = u > SOAK_U
        # Kiki is the band: a drum and a tuba
        P.tuba(ctx, 60, GROUND_Y - 20, 0.6)
        E.kiki(ctx, t, "shock" if soaked else "excited", "both_up" if SPRAY_U < u < SOAK_U + 0.1 else "point", (0.6, -0.4),
               dx=140 - E.KIKI_X, dy=0, scale=0.62)
        P.drum(ctx, 170, GROUND_Y, 0.6, t=t, hit=abs(math.sin(t * 6)) if not soaked else 0.0)
        if SPRAY_U < u < SOAK_U + 0.04:
            C.burst(ctx, 170, GROUND_Y - 440, 76, "SQUEAL!", size=26)
        x = tank_x(u)
        if u < WAVE_U:                                                    # pushing the cart in, then cheering
            E.bruno(ctx, t, "excited" if u < SOAK_U else "panic", "present" if u < ROLL_U else "both_up", (0.6, -0.4),
                    dx=x - 270 - E.BRUNO_X, dy=0, scale=0.92)
        else:                                                             # the wave spills out; Bruno surfs it
            k = _ease((u - WAVE_U) / 0.10)
            x0 = x + 120                                                # the wave spills over the right wall of the tank
            cx = x0 + 160 * k
            crest = TANK_Y - 300 - 260 * k
            ctx.move_to(x0 - 120, TANK_Y - 290); ctx.curve_to(x0 - 40, crest + 40, cx - 60, crest, cx + 20, crest)
            ctx.curve_to(cx + 120, crest + 10, cx + 160, crest + 90, cx + 100, crest + 120)     # the curl
            ctx.curve_to(cx + 200, crest + 160, cx + 280, GROUND_Y - 80, cx + 330, GROUND_Y + 30)
            ctx.line_to(x0 + 90, GROUND_Y + 30); ctx.line_to(x0 + 90, TANK_Y - 290); ctx.close_path()
            D.fill_stroke(ctx, WATER, lw=7)
            for j in range(5):
                ctx.arc(cx + 60 + 30 * j, crest + 20 + 26 * j, 14, 0, 2 * math.pi); ctx.set_source_rgb(*WHITE); ctx.fill()
            ang = -0.18
            board_x, board_y = cx - 20, crest - 4
            ctx.save(); ctx.translate(board_x, board_y); ctx.rotate(ang)
            ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, CORAL, lw=6)
            ctx.move_to(-150, 0); ctx.line_to(150, 0); ctx.set_source_rgb(*WHITE); ctx.set_line_width(6); ctx.stroke()
            ctx.restore()
            C.tilted(ctx, ang, board_x, board_y - 30, lambda: E.bruno(ctx, t, "excited", "both_up", (0.6, -0.2),
                                                                     dx=board_x - E.BRUNO_X, dy=board_y - 30 - GROUND_Y, scale=0.80))
            Q.speed_lines(ctx, board_x - 220, board_y, n=3, length=120, gap=30, a=0.7)
    else:
        C.rest(ctx, t, act, beat)
