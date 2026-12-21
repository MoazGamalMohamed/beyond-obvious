"""Props shared by more than one scene-driven Beyond Obvious short."""
import math
import bo_stage as S
from bo_stage import D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, lin


def brain(ctx, x, y, t, lit=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.glow(ctx, 0, 0, 560, (1, 0.85, 0.6), 0.45 + 0.4 * lit); ctx.new_path()
    for sd in (-1, 1):
        for a, b, r in ((90, -120, 120), (210, -60, 125), (235, 60, 115), (130, 120, 120), (60, 20, 130)):
            ctx.new_sub_path(); ctx.arc(sd * a, b, r + 6 * math.sin(t * 4 + a), 0, TAU)
    ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.stroke_preserve(); ctx.set_source(lin(0, -240, 0, 240, (0, (1, 0.76, 0.80)), (1, (0.92, 0.45, 0.58)))); ctx.fill()
    for sd in (-1, 1):
        for a, b, r, q in ((110, -100, 60, 0.3), (215, -30, 62, 2.0), (190, 90, 58, 4.0), (80, 60, 50, 5.2)):
            ctx.arc(sd * a, b, r, q, q + 3.4); ctx.set_source_rgba(0.66, 0.20, 0.36, 0.75); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(0, -215); ctx.line_to(0, 215); ctx.set_line_width(12); ctx.stroke(); ctx.restore()


# ==================================================================== drawing shorthand (Apr 11 2027 on)
def path(ctx, d):
    """SVG-like path: 'M x y L x y C x1 y1 x2 y2 x y Z' (absolute, space separated)."""
    n = {"M": 2, "L": 2, "C": 6, "Z": 0}; f = {"M": ctx.move_to, "L": ctx.line_to, "C": ctx.curve_to, "Z": ctx.close_path}; q = d.split(); i = 0; op = None; ctx.new_path()
    while i < len(q):
        if q[i] in n:
            op = q[i]; i += 1
            if op == "Z":
                ctx.close_path(); continue
        k = n[op]; f[op](*map(float, q[i:i + k])); i += k


def ink(ctx, fill, lw=9, line=INK):
    """Fill (colour or gradient) the current path and outline it."""
    if isinstance(fill, tuple):
        ctx.set_source_rgba(*fill) if len(fill) == 4 else ctx.set_source_rgb(*fill)
    else:
        ctx.set_source(fill)
    ctx.set_line_join(1); ctx.set_line_cap(1); ctx.fill_preserve(); ctx.set_source_rgb(*line); ctx.set_line_width(lw); ctx.stroke()


def oval(ctx, x, y, rx, ry, fill=None, lw=9, rot=0.0):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(max(rx, .1), max(ry, .1)); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
    if fill is not None:
        if lw:
            ink(ctx, fill, lw)
        else:
            (ctx.set_source_rgba if len(fill) == 4 else ctx.set_source_rgb)(*fill) if isinstance(fill, tuple) else ctx.set_source(fill); ctx.fill()


def line(ctx, pts, w=10, col=INK, edge=0, dash=None):
    """Round polyline, optional ink edge."""
    for lw, c in (((w + 2 * edge, INK),) if edge else ()) + ((w, col),):
        ctx.new_path(); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.set_dash(dash or [])
        for p in pts:
            ctx.line_to(*p)
        (ctx.set_source_rgba if len(c) == 4 else ctx.set_source_rgb)(*c); ctx.set_line_width(lw); ctx.stroke()
    ctx.set_dash([])


def say(ctx, s, x, y, k=1.0, size=66, bg=WHITE, rot=0.0, fg=INK):
    """Pill label that pops in with k."""
    if k > 0.05:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); D.label(ctx, s, 0, 0, size=size, bg=bg, fg=fg, max_w=940); ctx.restore()


def shout(ctx, s, x, y, k=1.0, size=120, col=WHITE, rot=0.0):
    """Big outlined word or number that pops in with k."""
    if k > 0.05:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); D.text(ctx, s, 0, 0, size, col, INK, sw=size * 0.24); ctx.restore()


def eye(ctx, x, y, r, look=(0, 0), iris=(0.25, 0.55, 0.85), pupil=0.42, lid=0.0, white=(1, 1, 1)):
    """Big cartoon eyeball seen from the front; lid 0 = open, 1 = shut."""
    ctx.save(); oval(ctx, x, y, r * 1.35, r * max(0.03, 1 - lid) * 0.98); ctx.clip_preserve(); ctx.set_source_rgb(*white); ctx.fill()
    ix, iy = x + look[0] * r * 0.5, y + look[1] * r * 0.4; oval(ctx, ix, iy, r * 0.66, r * 0.66, lin(0, iy - r * 0.66, 0, iy + r * 0.66, (0, tuple(k * 0.55 for k in iris)), (1, tuple(min(1, k + 0.18) for k in iris))), r * 0.07)
    oval(ctx, ix, iy, r * 0.66 * pupil / 0.6, r * 0.66 * pupil / 0.6, INK, 0); oval(ctx, ix - r * 0.2, iy - r * 0.24, r * 0.12, r * 0.12, WHITE, 0); ctx.restore()
    oval(ctx, x, y, r * 1.35, r * max(0.03, 1 - lid) * 0.98); ctx.set_source_rgb(*INK); ctx.set_line_width(max(6, r * 0.11)); ctx.stroke()


SKIN = (0.93, 0.70, 0.52)


def thumb(ctx, x, y, s=1.0, col=SKIN):
    """Outstretched fist with the thumb up, nail side to the viewer; the thumb tip is at (x, y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); dk = tuple(k * 0.72 for k in col); lt = tuple(min(1, k + 0.08) for k in col)
    path(ctx, "M -150 420 C -190 520 -170 700 -140 1500 L 220 1500 C 230 900 250 640 220 470 C 190 380 -110 350 -150 420 Z"); ink(ctx, lin(-170, 0, 230, 0, (0, dk), (0.4, lt), (1, dk)), 12)
    path(ctx, "M -76 90 C -76 -30 76 -30 76 90 L 84 240 C 96 330 130 380 120 480 L -120 480 C -118 400 -92 330 -84 240 Z"); ink(ctx, lin(-90, 0, 100, 0, (0, dk), (0.45, lt), (1, dk)), 12)
    path(ctx, "M -46 86 C -46 6 46 6 46 86 L 44 150 C 30 176 -30 176 -44 150 Z"); ink(ctx, (1.0, 0.88, 0.80), 6)
    for i in range(4):
        path(ctx, f"M {-60 + i * 74} {520 + i * 6} C {-100 + i * 74} {430 + i * 6} {30 + i * 74} {430 + i * 6} {10 + i * 74} {530 + i * 6} L {4 + i * 74} 690 C {-10 + i * 74} 740 {-50 + i * 74} 740 {-62 + i * 74} 690 Z"); ink(ctx, lin(0, 440, 0, 740, (0, lt), (1, dk)), 9)
    ctx.restore()


def car(ctx, x, y, s=1.0, col=(0.92, 0.28, 0.28), spin=0.0):
    """Side-on car, 330 units long at s = 1, wheels on y."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); lt = tuple(min(1, k + 0.12) for k in col); dk = tuple(k * 0.7 for k in col)
    path(ctx, "M -160 -36 L -160 -84 C -150 -104 -110 -104 -92 -108 L -50 -160 C -40 -170 60 -170 72 -160 L 112 -108 C 150 -104 166 -92 166 -70 L 166 -36 Z"); ink(ctx, lin(0, -170, 0, -30, (0, lt), (1, dk)), 9)
    path(ctx, "M -72 -110 L -38 -148 L 4 -148 L 4 -110 Z"); ink(ctx, (0.72, 0.90, 1.0), 6); path(ctx, "M 20 -110 L 20 -148 L 58 -148 L 88 -110 Z"); ink(ctx, (0.72, 0.90, 1.0), 6)
    for q in (-94, 98):
        oval(ctx, q, -34, 34, 34, INK, 0); oval(ctx, q, -34, 19, 19, (0.82, 0.85, 0.90), 0)
        for j in range(3):
            a = spin + j * math.pi / 3; line(ctx, [(q - 17 * math.cos(a), -34 - 17 * math.sin(a)), (q + 17 * math.cos(a), -34 + 17 * math.sin(a))], 4)
    ctx.restore()


def sparkle(ctx, x, y, r, a=1.0, col=(1, 1, 0.85)):
    path(ctx, " ".join(["M"] + [f"{x + (r if i % 2 == 0 else r * 0.26) * math.sin(i * TAU / 8):.1f} {y - (r if i % 2 == 0 else r * 0.26) * math.cos(i * TAU / 8):.1f}" + (" L" if i < 7 else "") for i in range(8)] + ["Z"])); ctx.set_source_rgba(*col, a); ctx.fill()
