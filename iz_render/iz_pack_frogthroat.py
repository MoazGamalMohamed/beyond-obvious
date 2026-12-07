"""IZ-025 'a frog in your throat' - gag: croaky Bruno is sure a little frog is hiding in his throat."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.84, 0.94, 0.90), bot=(0.72, 0.88, 0.82), floor=(0.78, 0.84, 0.86), glow=0.0),
    "hook":    dict(top=(0.82, 0.96, 0.80), bot=(0.66, 0.90, 0.66), floor=(0.74, 0.84, 0.78), glow=1.0),
    "explain": dict(top=(0.94, 0.94, 0.98), bot=(0.84, 0.86, 0.96), floor=(0.72, 0.74, 0.82), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.96, 0.88, 0.66), floor=(0.74, 0.80, 0.80), glow=0.9),
}
FROG = (0.44, 0.78, 0.34)


def frog(ctx, x, y, s=1.0, look=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.4, 1.0); ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, FROG, lw=5)
    for sgn in (-1, 1):
        C.disc(ctx, sgn * 26, -36, 20, FROG, lw=5)
        ctx.arc(sgn * 26 + 6 * look, -36, 11, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(sgn * 26 + 6 * look, -36, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-22, 6); ctx.curve_to(-8, 18, 8, 18, 22, 6); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _mirror(ctx, x, y):
    ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 1.3); ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.98, 0.84, 0.50), lw=8)
    ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 1.3); ctx.arc(0, 0, 140, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.80, 0.92, 0.98); ctx.fill()
    ctx.move_to(x - 60, y - 90); ctx.line_to(x + 10, y - 150); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(12); ctx.stroke()


def _ribbit(ctx, t, x, y, k, beat=None):
    ph = ((t / beat) % 1.0) if beat else ((t * 0.7 + k * 0.5) % 1.0)
    D.text(ctx, "RIBBIT", x, y - 40 * ph, 44 * (1 + 0.2 * (1 - ph)), FROG, INK, sw=5, alpha=1 - 0.6 * ph)


def _glass(ctx, x, y):
    ctx.move_to(x - 60, y - 200); ctx.line_to(x + 60, y - 200); ctx.line_to(x + 46, y); ctx.line_to(x - 46, y); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.95, 1.0, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x - 54, y - 140, 108, 136); ctx.set_source_rgba(0.40, 0.70, 0.98, 0.6); ctx.fill()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        _mirror(ctx, 300, 700)
        D.rrect(ctx, 120, 920, 360, 40, 10); D.fill_stroke(ctx, WHITE, lw=6)
    elif act == "hook":
        for k, (x, y) in enumerate(((200, 600), (W / 2, 470), (880, 640))):
            frog(ctx, x, y - 50 * abs(math.sin((t / beat + k / 3) * math.pi)), 1.3)
    elif act == "explain":
        C.sign(ctx, t, "A CROAKY VOICE", (0.30, 0.60, 0.30))
        if C.pop(t) > 0.05:
            _glass(ctx, W / 2, 880)
    else:
        hop = (t * 0.6) % 1.0
        frog(ctx, 980 + 120 * hop, 1240 - 160 * math.sin(hop * math.pi), 1.1, look=1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "chin", (-0.5, 0.6), dx=-20)
        nx, ny = C.bruno_at(t, 0, -150, dx=-20)
        peek = 0.5 + 0.5 * math.sin(t * 3)
        frog(ctx, nx, ny + 6 - 18 * peek, 0.75, look=-1)
        _ribbit(ctx, t, nx + 220, ny - 250, 0)
        E.kiki(ctx, t, "wise", "point", (-0.5, 0.4), dx=60)
    else:
        C.rest(ctx, t, act, beat)
