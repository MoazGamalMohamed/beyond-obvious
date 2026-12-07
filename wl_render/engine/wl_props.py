"""What If Lab — bright cartoon props for the POP style (cairo)."""
import math
import cairo
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp
import wl_pop as P

INK = P.INK


def moon(ctx, x, y, r, t=0.0, glow=1.0):
    if glow > 0:
        rg = cairo.RadialGradient(x, y, r * 0.8, x, y, r * 1.8)
        rg.add_color_stop_rgba(0, 1, 1, 0.85, 0.55 * glow); rg.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        ctx.arc(x, y, r * 1.8, 0, 2 * math.pi); ctx.set_source(rg); ctx.fill()
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, 1.0, 0.99, 0.90); g.add_color_stop_rgb(1, 0.86, 0.84, 0.70)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(max(4, r * 0.035)); ctx.stroke()
    for (dx, dy, rr) in ((-0.35, -0.2, 0.18), (0.3, 0.25, 0.14), (0.05, -0.45, 0.09), (-0.1, 0.45, 0.11), (0.45, -0.25, 0.08)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi)
        ctx.set_source_rgba(0.70, 0.68, 0.55, 0.85); ctx.fill()


def sheet(ctx, x, y, w, h, rot=0.0, fold=0.0):
    """A paper sheet; fold in [0,1] squashes it about its centre line (folding)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1 - 0.5 * fold, 1)
    P.rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 10); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    P.rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for k in range(1, 6):
        ctx.move_to(-w / 2 + 24, -h / 2 + k * h / 6.5); ctx.line_to(w / 2 - 24, -h / 2 + k * h / 6.5)
    ctx.set_source_rgba(0.55, 0.75, 1.0, 0.7); ctx.set_line_width(4); ctx.stroke()
    if fold > 0.02:
        ctx.move_to(0, -h / 2); ctx.line_to(0, h / 2)
        ctx.set_source_rgba(*INK, 0.6 * fold); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def slab_stack(ctx, x, ybase, n, w=520, hh=44):
    """n paper layers stacked upward from ybase."""
    for i in range(n):
        y = ybase - (i + 1) * hh
        P.rrect(ctx, x - w / 2, y, w, hh - 6, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def tower(ctx, x, ybase, ytop, w=110):
    """A tall paper tower (stack seen from far away) with layer lines."""
    if ybase - ytop < 4:
        return
    P.rrect(ctx, x - w / 2 + 10, ytop + 12, w, ybase - ytop, 8); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
    g.add_color_stop_rgb(0, 0.86, 0.90, 1.0); g.add_color_stop_rgb(0.5, 1, 1, 1); g.add_color_stop_rgb(1, 0.80, 0.85, 0.95)
    P.rrect(ctx, x - w / 2, ytop, w, ybase - ytop, 8); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    y = ybase - 22
    while y > ytop + 10:
        ctx.move_to(x - w / 2 + 6, y); ctx.line_to(x + w / 2 - 6, y); y -= 22
    ctx.set_source_rgba(0.5, 0.6, 0.8, 0.5); ctx.set_line_width(2); ctx.stroke()


def skyline(ctx, ybase, t=0.0):
    specs = [(60, 140, 380), (210, 120, 520), (340, 150, 300), (720, 170, 640), (880, 130, 420), (1010, 120, 300)]
    cols = [(0.18, 0.22, 0.45), (0.25, 0.30, 0.58), (0.20, 0.26, 0.50)]
    for i, (x, w, h) in enumerate(specs):
        ctx.rectangle(x - w / 2, ybase - h, w, h); ctx.set_source_rgb(*cols[i % 3]); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        for wy in range(int(ybase - h + 24), int(ybase - 20), 46):
            for wx in range(int(x - w / 2 + 18), int(x + w / 2 - 18), 36):
                on = (wx * 7 + wy * 3 + i) % 5 != 0
                ctx.rectangle(wx, wy, 18, 24); ctx.set_source_rgba(1, 0.9, 0.45, 0.9 if on else 0.25); ctx.fill()
    ctx.rectangle(0, ybase, W, H - ybase); ctx.set_source_rgb(0.20, 0.55, 0.30); ctx.fill()


def earth_edge(ctx, cy=2350, r=1250):
    rg = cairo.RadialGradient(W / 2, cy, r * 0.96, W / 2, cy, r * 1.12)
    rg.add_color_stop_rgba(0, 0.4, 0.8, 1.0, 0.9); rg.add_color_stop_rgba(1, 0.4, 0.8, 1.0, 0.0)
    ctx.arc(W / 2, cy, r * 1.12, 0, 2 * math.pi); ctx.set_source(rg); ctx.fill()
    g = cairo.LinearGradient(0, cy - r, 0, cy)
    g.add_color_stop_rgb(0, 0.15, 0.55, 0.95); g.add_color_stop_rgb(1, 0.05, 0.25, 0.6)
    ctx.arc(W / 2, cy, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    for (dx, dy, rr) in ((-300, -1180, 160), (180, -1210, 120), (420, -1120, 140)):
        ctx.save(); ctx.translate(W / 2 + dx, cy + dy); ctx.scale(rr, rr * 0.35)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(0.35, 0.78, 0.35); ctx.fill()


def calendar(ctx, x, y, day, time_s, col, t=0.0, t0=0.0, rot=0.0):
    a = ease_out_back(prog(t, t0, t0 + 0.35), 2.0)
    if a < 0.03:                                  # scale(0) guard
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    w, h = 360, 400
    P.rrect(ctx, -w / 2 + 12, -h / 2 + 16, w, h, 34); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    P.rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); P.rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.clip()
    ctx.rectangle(-w / 2, -h / 2, w, 130); ctx.set_source_rgb(*col); ctx.fill(); ctx.restore()
    P.txt(ctx, day, 0, -h / 2 + 66, 92, WHITE, shadow=False)
    P.txt(ctx, time_s, 0, 70, 96, INK_DARK, stroke=(1, 1, 1), sw=2, shadow=False)
    ctx.restore()


WHITE = (1, 1, 1)
INK_DARK = (0.10, 0.10, 0.18)


def growth_curve(ctx, t, k, x0=140, y0=1250, w=800, h=760):
    """Exponential curve drawing itself (k in [0,1] = how much is drawn)."""
    ctx.move_to(x0, y0 - h - 20); ctx.line_to(x0, y0); ctx.line_to(x0 + w + 20, y0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    n = 120
    pts = []
    for i in range(int(n * k) + 1):
        u = i / n
        v = (2 ** (42 * u) - 1) / (2 ** 42 - 1)
        pts.append((x0 + w * u, y0 - h * (v ** 0.16)))   # visually compressed so the take-off reads
    if len(pts) > 1:
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(26); ctx.stroke_preserve()
        ctx.set_source_rgb(0.95, 0.15, 0.35); ctx.set_line_width(14); ctx.stroke()
        ctx.arc(*pts[-1], 22, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
