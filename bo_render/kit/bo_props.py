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
