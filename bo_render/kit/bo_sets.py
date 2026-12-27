"""Painted sets for the scene-driven Beyond Obvious shorts (kit/bo_stage.py). Every set is `name(c, blur=.., floor=..)` and
draws blurred far planes (parallax) plus a sharp action plane whose standing surface starts at y = `floor`."""
import math
import cairo
import bo_stage as S
from bo_stage import D, W, H, TAU, INK, WHITE, lin

X0, Y0, LW, LH = -310, -190, 1700, 2300


def _wood(ctx, w, h, top, bot, line, seed=9):
    ctx.rectangle(0, 0, w, h); ctx.set_source(lin(0, 0, 0, h * 0.6, (0, top), (1, bot))); ctx.fill(); r = S.rng(seed)
    for y in (70, 190, 370, 620):
        ctx.rectangle(0, y, w, 7); ctx.set_source_rgba(*line, 0.5); ctx.fill()
    for i in range(80):
        x, y = r.uniform(0, w), r.uniform(6, h * 0.9); ctx.move_to(x, y); ctx.curve_to(x + 60, y + 5, x + 120, y - 5, x + r.uniform(140, 320), y)
        ctx.set_source_rgba(*line, 0.25); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 0, w, 10); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def _stone(ctx, w, h, top, bot, seed=3):
    ctx.rectangle(0, 0, w, h); ctx.set_source(lin(0, 0, 0, h * 0.6, (0, top), (1, bot))); ctx.fill(); r = S.rng(seed)
    for i in range(500):
        k = r.choice((0.0, 1.0)); ctx.arc(r.uniform(0, w), r.uniform(12, h), r.uniform(1.5, 5), 0, TAU); ctx.set_source_rgba(k, k, k, 0.14); ctx.fill()
    ctx.rectangle(0, 0, w, 12); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()


def _floor(c, name, painter, y):
    with c.plane(1.0) as ctx:
        S.layer(ctx, name, painter, -410, y, 1900, 1100)


# ---------------------------------------------------------------- kitchen
def kitchen(c, blur=9, floor=1440, wall=((0.98, 0.86, 0.66), (0.93, 0.70, 0.50)), tile=(0.99, 0.95, 0.88), top=((0.93, 0.95, 0.96), (0.60, 0.66, 0.72)), window=True, tag="k"):
    def far(ctx):
        ctx.rectangle(0, 0, LW, LH); ctx.set_source(lin(0, 0, 0, 1700, (0, wall[0]), (1, wall[1]))); ctx.fill()
        for j in range(8):
            for i in range(14):
                D.rrect(ctx, 6 + i * 124 + (j % 2) * 62 - 62, 960 + j * 92, 114, 82, 10); ctx.set_source_rgba(*[k * (0.94 + 0.06 * ((i * 7 + j * 3) % 5) / 4) for k in tile], 0.95); ctx.fill()
        if window:
            D.rrect(ctx, 880, 260, 560, 620, 26); ctx.set_source_rgb(0.99, 0.97, 0.92); ctx.fill()
            for a, b in ((910, 290), (1172, 290), (910, 584), (1172, 584)):
                ctx.rectangle(a, b, 238, 270); ctx.set_source(lin(0, 290, 0, 860, (0, (0.45, 0.80, 1.0)), (1, (0.90, 0.98, 0.86)))); ctx.fill()
            S.glow(ctx, 1160, 560, 760, (1, 0.96, 0.75), 0.55)
        for y, seed in ((430, 1), (760, 2)):                                    # shelves of jars
            ctx.rectangle(90, y, 680, 26); ctx.set_source_rgb(0.55, 0.33, 0.18); ctx.fill(); r = S.rng(seed); x = 120
            while x < 700:
                w = r.uniform(60, 110); h = r.uniform(90, 190); col = r.choice(((0.90, 0.32, 0.26), (0.20, 0.62, 0.60), (0.98, 0.75, 0.25), (0.45, 0.62, 0.30), (0.90, 0.90, 0.95)))
                D.rrect(ctx, x, y - h, w, h, 18); ctx.set_source(lin(x, 0, x + w, 0, (0, col), (0.3, [min(1, k + 0.25) for k in col]), (1, [k * 0.7 for k in col]))); ctx.fill(); x += w + 24
    with c.plane(0.45) as ctx:
        S.layer(ctx, f"{tag}far{blur}", far, X0, Y0, LW, LH, blur=blur)
    _floor(c, tag + "top", lambda ctx: _stone(ctx, 1900, 1100, *top), floor)


# ---------------------------------------------------------------- bathroom
def bathroom(c, blur=8, floor=1560, tint=(0.62, 0.88, 0.92), tag="b"):
    def far(ctx):
        ctx.rectangle(0, 0, LW, LH); ctx.set_source_rgb(*[k * 0.80 for k in tint]); ctx.fill(); r = S.rng(6)
        for j in range(20):
            for i in range(14):
                k = r.uniform(0.92, 1.08); D.rrect(ctx, 6 + i * 124, 6 + j * 124, 114, 114, 8); ctx.set_source_rgb(*[min(1, q * k) for q in tint]); ctx.fill()
                ctx.move_to(16 + i * 124, 96 + j * 124); ctx.line_to(16 + i * 124, 16 + j * 124); ctx.line_to(96 + i * 124, 16 + j * 124); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.stroke()
        S.glow(ctx, 350, 250, 900, WHITE, 0.5)
    with c.plane(0.5) as ctx:
        S.layer(ctx, f"{tag}far{blur}", far, X0, Y0, LW, LH, blur=blur)
    _floor(c, tag + "top", lambda ctx: _stone(ctx, 1900, 1100, (0.97, 0.98, 1.0), (0.62, 0.74, 0.82)), floor)


# ---------------------------------------------------------------- living room / bedroom
def room(c, blur=9, floor=1480, wall=((0.36, 0.30, 0.55), (0.62, 0.42, 0.62)), night=False, tag="r"):
    def far(ctx):
        ctx.rectangle(0, 0, LW, LH); ctx.set_source(lin(0, 0, 0, 1700, (0, wall[0]), (1, wall[1]))); ctx.fill()
        for x in range(0, LW, 110):
            ctx.rectangle(x, 0, 40, LH); ctx.set_source_rgba(1, 1, 1, 0.045); ctx.fill()
        D.rrect(ctx, 900, 330, 480, 560, 24); ctx.set_source_rgb(0.96, 0.93, 0.90); ctx.fill()
        ctx.rectangle(930, 360, 420, 500); ctx.set_source(lin(0, 360, 0, 860, (0, (0.04, 0.06, 0.20) if night else (0.45, 0.78, 1)), (1, (0.16, 0.20, 0.45) if night else (0.95, 0.95, 0.85)))); ctx.fill()
        ctx.rectangle(1130, 360, 18, 500); ctx.set_source_rgb(0.96, 0.93, 0.90); ctx.fill()
        if night:
            ctx.arc(1050, 480, 52, 0, TAU); ctx.set_source_rgb(0.98, 0.96, 0.84); ctx.fill()
        for x, y, w, h, col in ((150, 380, 240, 300, (0.98, 0.72, 0.30)), (450, 470, 190, 190, (0.25, 0.72, 0.70)), (450, 700, 190, 130, (0.95, 0.42, 0.42))):
            ctx.rectangle(x - 14, y - 14, w + 28, h + 28); ctx.set_source_rgb(0.25, 0.16, 0.14); ctx.fill(); ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*col); ctx.fill()
        ctx.rectangle(180, 1130, 22, 420); ctx.set_source_rgb(0.3, 0.2, 0.18); ctx.fill()                                   # floor lamp
        ctx.move_to(110, 1130); ctx.line_to(272, 1130); ctx.line_to(236, 990); ctx.line_to(146, 990); ctx.close_path(); ctx.set_source_rgb(1, 0.88, 0.58); ctx.fill(); S.glow(ctx, 191, 1080, 560, (1, 0.78, 0.38), 0.6)
        ctx.rectangle(0, 1560, LW, 40); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    with c.plane(0.45) as ctx:
        S.layer(ctx, f"{tag}far{blur}", far, X0, Y0, LW, LH, blur=blur)
    _floor(c, tag + "top", lambda ctx: _wood(ctx, 1900, 1100, (0.72, 0.45, 0.28), (0.36, 0.19, 0.12), (0.18, 0.08, 0.05)), floor)


# ---------------------------------------------------------------- outdoors
def field(c, blur=8, floor=1420, sky=((0.20, 0.60, 0.95), (0.78, 0.94, 1.0)), hills=((0.52, 0.78, 0.55), (0.36, 0.68, 0.36)), ground=((0.46, 0.76, 0.32), (0.20, 0.48, 0.20)), sun=(1300, 330), sun_col=(1, 0.93, 0.6), clouds=True, tag="f"):
    def far(ctx):
        ctx.rectangle(0, 0, LW, LH); ctx.set_source(lin(0, 0, 0, 1500, (0, sky[0]), (1, sky[1]))); ctx.fill()
        if sun:
            S.glow(ctx, *sun, 640, sun_col, 0.95); ctx.arc(*sun, 100, 0, TAU); ctx.set_source_rgb(*[min(1, k + 0.06) for k in sun_col]); ctx.fill()
        r = S.rng(11)
        if clouds:
            for i in range(5):
                x, y = r.uniform(60, 1600), r.uniform(180, 900)
                for j in range(7):
                    ctx.arc(x + j * 42 - 120, y - 24 * math.sin(j / 6 * math.pi) + r.uniform(-8, 8), 40 + 26 * math.sin(j / 6 * math.pi), 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        for y, col in zip((1080, 1230), hills):
            ctx.move_to(0, LH); ctx.line_to(0, y)
            for x in range(0, LW, 340):
                ctx.curve_to(x + 110, y - r.uniform(60, 190), x + 230, y - r.uniform(60, 190), x + 340, y)
            ctx.line_to(LW, LH); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()

    def turf(ctx):
        ctx.rectangle(0, 0, 1900, 1100); ctx.set_source(lin(0, 0, 0, 700, (0, ground[0]), (1, ground[1]))); ctx.fill(); r = S.rng(12)
        for i in range(520):
            x, y = r.uniform(0, 1900), r.uniform(0, 1000) ** 1.0; q = 10 + y * 0.03
            f = r.choice((0.7, 1.25)); ctx.move_to(x, y); ctx.line_to(x + r.uniform(-6, 6), y - q); ctx.set_source_rgba(*[min(1, k * f) for k in ground[0]], 0.55); ctx.set_line_width(4 + y * 0.003); ctx.stroke()
    with c.plane(0.35) as ctx:
        S.layer(ctx, f"{tag}far{blur}", far, X0, Y0, LW, LH, blur=blur)
    _floor(c, tag + "top", turf, floor)


def street(c, blur=8, floor=1440, night=False, tag="s"):
    def far(ctx):
        a, b = ((0.05, 0.07, 0.22), (0.35, 0.22, 0.45)) if night else ((0.35, 0.70, 0.98), (0.98, 0.90, 0.78))
        ctx.rectangle(0, 0, LW, LH); ctx.set_source(lin(0, 0, 0, 1500, (0, a), (1, b))); ctx.fill(); r = S.rng(14); x = 0
        while x < LW:
            w, h = r.uniform(150, 280), r.uniform(500, 1050); y = 1660 - h; base = r.choice(((0.85, 0.50, 0.40), (0.95, 0.78, 0.52), (0.50, 0.62, 0.78), (0.70, 0.52, 0.66)))
            k = 0.35 if night else 1; ctx.rectangle(x, y, w, h + 700); ctx.set_source(lin(x, 0, x + w, 0, (0, [q * k for q in base]), (1, [q * k * 0.8 for q in base]))); ctx.fill()
            for yy in range(int(y) + 40, 1560, 90):
                for xx in range(int(x) + 24, int(x + w) - 40, 62):
                    lit = r.random() < (0.45 if night else 0.2); ctx.rectangle(xx, yy, 36, 52); ctx.set_source_rgb(*((1, 0.85, 0.45) if lit else (0.10, 0.12, 0.25) if night else (0.55, 0.78, 0.92))); ctx.fill()
            x += w + r.uniform(0, 18)

    def road(ctx):
        ctx.rectangle(0, 0, 1900, 1100); ctx.set_source(lin(0, 0, 0, 800, (0, (0.80, 0.79, 0.78)), (0.12, (0.72, 0.71, 0.72)), (0.121, (0.30, 0.31, 0.36)), (1, (0.17, 0.18, 0.23)))); ctx.fill(); r = S.rng(15)
        for x in range(0, 1900, 210):
            ctx.rectangle(x, 0, 5, 96); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        for i in range(500):
            ctx.arc(r.uniform(0, 1900), r.uniform(110, 1100), r.uniform(1.5, 4), 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    with c.plane(0.45) as ctx:
        S.layer(ctx, f"{tag}far{blur}", far, X0, Y0, LW, LH, blur=blur)
    _floor(c, tag + "top", road, floor)


def solid(c, a, b, ray=None, tag="solid"):
    """Plain gradient with slow turning rays: only for a short shout, never a whole episode."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, a), (1, b))); ctx.fill()
    if ray:
        for i in range(12):
            q = i / 12 * TAU + c.t * 0.15; ctx.move_to(W / 2, 860); ctx.line_to(W / 2 + 1900 * math.cos(q), 860 + 1900 * math.sin(q)); ctx.line_to(W / 2 + 1900 * math.cos(q + 0.26), 860 + 1900 * math.sin(q + 0.26)); ctx.close_path()
            ctx.set_source_rgba(*ray, 0.16); ctx.fill()
