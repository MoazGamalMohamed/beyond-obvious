"""IZ-138 'Like a duck to water' - gag: at a sunny outdoor pool Bruno, in a duck float ring with a yellow beak,
waddles along the deck quacking, dives in with a splash and swims like a pro while a line of real ducklings follows
him. Explain: learn fast and easy (a progress bar that zooms to 100% and earns a star). Payoff: a pair of roller
skates gliding smoothly, first try."""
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
    "gag":     dict(top=(0.44, 0.84, 0.98), bot=(0.86, 0.97, 1.00), floor=(0.98, 0.86, 0.56), glow=0.7),
    "hook":    dict(top=(1.00, 0.84, 0.24), bot=(1.00, 0.95, 0.62), floor=(0.94, 0.62, 0.14), glow=1.0),
    "explain": dict(top=(0.95, 0.99, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.72, 0.88, 0.90), glow=0.4),
    "payoff":  dict(top=(0.20, 0.72, 0.76), bot=(0.62, 0.92, 0.90), floor=(0.18, 0.52, 0.56), glow=0.9),
}
YEL = (1.0, 0.86, 0.26)
WATER = (0.30, 0.78, 0.92)
DECK = (0.98, 0.86, 0.56)
SURF = GROUND_Y - 120                                                 # water line
EDGE = 470                                                            # end of the deck, start of the pool
DIVE_U, SWIM_U = 0.52, 0.62
COVER_U = 0.84                                                        # cold open: Bruno swims like a pro, ducklings in a row


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def duck(ctx, x, y, s=1.0, flip=1, col=YEL, t=0.0):
    """A little duck sitting on the water, (x, y) = waterline centre."""
    ctx.save(); ctx.translate(x, y + 3 * math.sin(t * 5)); ctx.scale(flip * s, s)
    ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, -30, 52, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(-46, -34); ctx.line_to(-70, -54); ctx.line_to(-44, -50); ctx.close_path(); D.fill_stroke(ctx, col, lw=4)
    ctx.arc(32, -66, 28, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(56, -70); ctx.line_to(84, -62); ctx.line_to(56, -56); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.56, 0.18), lw=4)
    ctx.arc(40, -74, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def roller_skate(ctx, x, y, s=1.0, col=(0.95, 0.36, 0.50)):
    """(x, y) = ground under the wheels."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -40); ctx.line_to(-40, -110); ctx.line_to(10, -110); ctx.line_to(14, -70); ctx.curve_to(40, -66, 60, -58, 60, -40)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    D.rrect(ctx, -50, -42, 116, 14, 6); D.fill_stroke(ctx, WHITE, lw=4)
    for wx in (-30, 0, 30, 54):
        ctx.arc(wx, -14, 13, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=4)
    ctx.restore()


def pool_scene(ctx, t):
    ctx.rectangle(0, SURF, EDGE, H - SURF); D.fill_stroke(ctx, DECK, lw=6)         # deck
    for k in range(1, 5):
        ctx.move_to(k * EDGE / 5, SURF); ctx.line_to(k * EDGE / 5 - 30, H)
    ctx.set_source_rgba(*INK, 0.15); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(EDGE, SURF, W - EDGE + 10, H - SURF); ctx.set_source_rgb(*WATER); ctx.fill()
    for k in range(5):                                                             # tiles under water
        ctx.move_to(EDGE, SURF + 90 + 90 * k); ctx.line_to(W, SURF + 90 + 90 * k)
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(3); ctx.stroke()
    for k in range(9):                                                             # lane rope floats
        x = EDGE + 40 + 70 * k
        ctx.arc(x, SURF - 4 + 3 * math.sin(t * 3 + k), 18, 0, 2 * math.pi)
        D.fill_stroke(ctx, (0.95, 0.30, 0.32) if k % 2 else WHITE, lw=4)
    # a curly slide on the far right
    ctx.move_to(1040, 560); ctx.curve_to(820, 640, 1080, 820, 900, 900); ctx.curve_to(760, 960, 900, 1080, 980, SURF - 10)
    ctx.set_source_rgb(*INK); ctx.set_line_width(60); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.98, 0.46, 0.30); ctx.set_line_width(46); ctx.stroke()
    ctx.rectangle(1030, 560, 18, SURF - 560); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=4)


def water_front(ctx, t, x0=EDGE):
    """Translucent water drawn over whatever is in the pool, so it looks submerged."""
    ctx.rectangle(x0, SURF + 6, W - x0 + 10, H - SURF); ctx.set_source_rgba(*WATER, 0.62); ctx.fill()
    ctx.move_to(x0, SURF + 6)
    for i in range(1, 41):
        x = x0 + (W - x0) * i / 40
        ctx.line_to(x, SURF + 6 + 5 * math.sin(i * 0.9 + t * 4))
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 160, 330, 90)
        C.cloud(ctx, 620, 300, 0.8, col=(1, 1, 1))
        pool_scene(ctx, t)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: duck(ctx, x, y + 60, 1.25, flip=1 if i % 2 else -1, t=t), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "LEARN FAST AND EASY", (0.20, 0.66, 0.76))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            dur = (sp[2] - sp[1]) if sp else 6.0
            k = _ease((t - h0) / (0.55 * dur))
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            D.rrect(ctx, -370, -50, 740, 100, 50); D.fill_stroke(ctx, WHITE, lw=7)
            if k > 0.02:
                D.rrect(ctx, -360, -40, 720 * k, 80, 40); ctx.set_source_rgb(0.30, 0.78, 0.46); ctx.fill()
            D.text(ctx, "%d%%" % int(round(100 * k)), 0, 0, 54, color=INK, sw=0)
            duck(ctx, -330 + 690 * k, -50, 0.8, t=t)
            if k > 0.98:
                for i in range(5):
                    Q.sparkle(ctx, 340 + 70 * math.cos(i * 1.26 + t * 2), -130 + 60 * math.sin(i * 1.26 + t * 2), 14, col=(1.0, 0.86, 0.30))
                ctx.save(); ctx.translate(340, -150); ctx.scale(1.2, 1.2)
                ctx.new_path()
                for j in range(10):
                    r = 50 if j % 2 == 0 else 22
                    ang = -math.pi / 2 + j * math.pi / 5
                    ctx.line_to(r * math.cos(ang), r * math.sin(ang))
                ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=5)
                ctx.restore()
            ctx.restore()
    else:
        F.confetti(ctx, t, x0=560, x1=1080, y0=820, y1=1300, n=12)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        # Kiki the lifeguard on a tall chair at the back of the deck
        ctx.rectangle(60, 860, 16, SURF - 860); ctx.rectangle(184, 860, 16, SURF - 860)
        ctx.set_source_rgb(*WHITE); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        D.rrect(ctx, 50, 850, 160, 24, 8); D.fill_stroke(ctx, (0.95, 0.30, 0.32), lw=5)
        E.kiki(ctx, t, "shock" if DIVE_U < u < SWIM_U + 0.05 else "excited", "both_up" if u > SWIM_U else "point",
               (0.8, 0.3), dx=130 - E.KIKI_X, dy=850 - GROUND_Y, scale=0.62)
        if u < DIVE_U:                                                  # waddle along the deck, quacking
            k = _ease(u / (DIVE_U - 0.04))
            bx, by = 250 + 170 * k, SURF
            wad = 0.10 * math.sin(t * 10)
            quack = abs(math.sin(t * 8))

            def dog():
                E.bruno(ctx, t, "excited", "up", (0.8, -0.1), dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.86)
                hx, hy = C.bruno_at(t, 0, -200, dx=bx - E.BRUNO_X, dy=by - GROUND_Y, s=0.86)
                F.beak(ctx, hx, hy, 1.1, open_k=quack)
                V.float_ring(ctx, bx, by - 0.86 * 120, 0.82, col=YEL)
                duck(ctx, bx + 120, by - 0.86 * 120 + 40, 0.5, t=0)
            C.tilted(ctx, wad, bx, by, dog)
            if int(t * 2.5) % 2 == 0:
                C.burst(ctx, bx + 210, by - 430, 80, "QUACK!", size=30)
        elif u < SWIM_U:                                                # the dive: up, over and in
            k = (u - DIVE_U) / (SWIM_U - DIVE_U)
            bx = 420 + 260 * k
            by = SURF - 520 * math.sin(math.pi * min(1.0, k * 1.1)) + 200 * k * k
            C.tilted(ctx, 0.3 + 2.2 * k, bx, by - 120, lambda: E.bruno(ctx, t, "excited", "both_up", (0.6, 0.6),
                                                                      dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.86))
            if k > 0.7:
                C.burst(ctx, 700, SURF - 360, 110, "SPLASH!", size=42, fill=(0.70, 0.92, 1.0))
            water_front(ctx, t)
        else:                                                           # swims like a pro, ducklings in a row behind
            k = (u - SWIM_U) / (1 - SWIM_U)
            bx = 700 + 110 * math.sin(k * 2.2)
            dirn = 1 if math.cos(k * 2.2) >= 0 else -1
            by = SURF + 100
            for i in range(3):
                duck(ctx, bx - dirn * (200 + 120 * i), SURF + 4, 0.82, flip=dirn, t=t + i)
            E.bruno(ctx, t, "happy", "point", (0.8 * dirn, 0.0), dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.95)
            hx, hy = C.bruno_at(t, 0, -200, dx=bx - E.BRUNO_X, dy=by - GROUND_Y, s=0.95)
            F.beak(ctx, hx, hy, 1.1, open_k=abs(math.sin(t * 8)))
            water_front(ctx, t)
            V.float_ring(ctx, bx, SURF + 8, 0.9, col=YEL)
            Q.speed_lines(ctx, bx - dirn * 170, SURF - 60, n=3, length=110, gap=30, a=0.7, dirn=-dirn)
            for i in range(4):
                ph = (t * 1.5 + i / 4) % 1.0
                C.drop(ctx, bx - dirn * (120 + 140 * ph), SURF - 40 - 120 * math.sin(math.pi * ph), 0.7, col=(0.80, 0.94, 1.0), a=1 - ph)
    elif act == "payoff":                                               # Bruno glides on roller skates, first try
        E.kiki(ctx, t, "excited", "both_up", (-0.6, 0.0))
        gx = 40 * math.sin(t * 1.6) - 30
        Q.speed_lines(ctx, E.BRUNO_X + gx - 140 * (1 if math.cos(t * 1.6) > 0 else -1), GROUND_Y - 120, n=3, length=90, gap=30, a=0.6,
                      dirn=-1 if math.cos(t * 1.6) > 0 else 1)
        E.bruno(ctx, t, "excited", "both_up", (0.6, -0.2), dx=gx, dy=-50)
        for fx in (-52, 52):
            roller_skate(ctx, E.BRUNO_X + gx + fx, GROUND_Y + 4, 0.8)
    else:
        C.rest(ctx, t, act, beat)
