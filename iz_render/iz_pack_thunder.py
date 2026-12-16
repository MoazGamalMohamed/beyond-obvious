"""IZ promo sequel 'Steal someone's thunder' (IZ813, sequel of IZ-001 raining cats and dogs) - gag: Kiki stands on a
little stage with her BIG NEWS card under her own small thundercloud, and Bruno sneaks off down the street with the
cloud stuffed in a sack; it rumbles, rains and flashes on him. Explain: taking someone's spotlight (a spotlight
sliding off one stage onto another). Payoff: Kiki back in the spotlight, the cloud returned and raining confetti."""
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

PALETTE = {
    "gag":     dict(top=(0.62, 0.70, 0.86), bot=(0.86, 0.90, 0.98), floor=(0.52, 0.54, 0.60), glow=0.2),
    "hook":    dict(top=(0.30, 0.34, 0.56), bot=(0.52, 0.56, 0.80), floor=(0.24, 0.26, 0.40), glow=1.0),
    "explain": dict(top=(0.20, 0.18, 0.30), bot=(0.36, 0.32, 0.50), floor=(0.30, 0.24, 0.36), glow=0.5),
    "payoff":  dict(top=(0.98, 0.80, 0.50), bot=(1.00, 0.92, 0.76), floor=(0.66, 0.48, 0.34), glow=0.9),
}
STORM = (0.40, 0.42, 0.52)
BOLT = (1.0, 0.88, 0.26)
BDX = -170


def bolt(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(10, 0); ctx.line_to(-24, 64); ctx.line_to(2, 64); ctx.line_to(-16, 126); ctx.line_to(34, 46)
    ctx.line_to(8, 46); ctx.line_to(28, 0); ctx.close_path()
    ctx.set_source_rgba(*BOLT, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def storm_cloud(ctx, x, y, s, t, rain=True, flash=True):
    """Dark puffy cloud with a face-less rumble wobble, rain and a flash of lightning."""
    wob = 1 + 0.03 * math.sin(t * 9)
    if rain:
        R.rain(ctx, t, x0=x - 120 * s, x1=x + 120 * s, y0=y + 40 * s, y1=y + 330 * s, n=12, speed=2.2, a=0.8, lw=5)
    if flash and (t * 1.7) % 1.0 < 0.22:
        bolt(ctx, x - 10 * s, y + 40 * s, 0.9 * s)
    puffs = ((-90, 12, 62), (-20, -30, 80), (70, -6, 70), (110, 26, 50), (0, 30, 66))
    for dx, dy, r in puffs:                                                    # one outlined silhouette
        ctx.new_sub_path(); ctx.arc(x + dx * s * wob, y + dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12 * s); ctx.stroke()
    for dx, dy, r in puffs:
        ctx.new_sub_path(); ctx.arc(x + dx * s * wob, y + dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgb(*STORM); ctx.fill()


def sack(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.08 * math.sin(t * 8))
    ctx.move_to(-70, -40); ctx.curve_to(-110, 40, -80, 110, 0, 110); ctx.curve_to(80, 110, 110, 40, 70, -40)
    ctx.close_path(); D.fill_stroke(ctx, (0.80, 0.64, 0.42), lw=6)
    ctx.move_to(-60, -36); ctx.line_to(60, -36); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def stage(ctx, x, y, w=300, h=90, col=(0.86, 0.30, 0.36)):
    D.rrect(ctx, x - w / 2, y - h, w, h, 10); D.fill_stroke(ctx, col, lw=6)
    for k in range(5):
        ctx.move_to(x - w / 2 + 20 + k * (w - 40) / 4, y - h + 20); ctx.line_to(x - w / 2 + 20 + k * (w - 40) / 4, y - 14)
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(6); ctx.stroke()


def news_card(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.06); ctx.scale(s, s)
    D.rrect(ctx, -110, -60, 220, 120, 14); D.fill_stroke(ctx, WHITE, lw=6)
    D.text(ctx, "BIG", 0, -12, 40, (0.86, 0.30, 0.36)); D.text(ctx, "NEWS!", 0, 34, 40, (0.86, 0.30, 0.36))
    ctx.restore()


def cloud_outline(ctx, x, y, s, t):
    """Where Kiki's cloud used to be: a dotted ghost outline and a question mark."""
    ctx.save(); ctx.set_dash([14, 12])
    for dx, dy, r in ((-60, 10, 44), (0, -14, 58), (60, 8, 46)):
        ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    R.qmark(ctx, x, y + 26, 64, a=0.9)


def spotlight(ctx, x, y_top, y_floor, w=210, a=0.55):
    ctx.move_to(x - 30, y_top); ctx.line_to(x + 30, y_top); ctx.line_to(x + w, y_floor); ctx.line_to(x - w, y_floor)
    ctx.close_path(); ctx.set_source_rgba(1.0, 0.96, 0.70, a); ctx.fill()
    ctx.save(); ctx.translate(x, y_floor); ctx.scale(1.0, 0.18); ctx.arc(0, 0, w, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1.0, 0.96, 0.70, a + 0.15); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for (x, w, h, col) in ((-30, 300, 480, (0.80, 0.70, 0.86)), (280, 250, 560, (0.70, 0.82, 0.92)),
                               (540, 280, 440, (0.96, 0.84, 0.70)), (830, 280, 520, (0.82, 0.88, 0.74))):
            D.rrect(ctx, x, GROUND_Y - h, w, h + 20, 10); D.fill_stroke(ctx, col, lw=6)
            for r in range(2):
                for c in range(2):
                    D.rrect(ctx, x + 40 + c * (w / 2 - 10), GROUND_Y - h + 60 + r * 150, w / 2 - 90, 100, 10)
                    D.fill_stroke(ctx, (0.94, 0.96, 1.0), lw=5)
        stage(ctx, 800, GROUND_Y + 10, 330, 100)
        cloud_outline(ctx, 790, 700, 1.35, t)
    elif act == "hook":
        def one(x, y, i):
            storm_cloud(ctx, x, y - 20, 0.6, t + i * 0.37, rain=False, flash=(i % 2 == 0))
        F.bounce_row(ctx, t, beat, one, amp=150)
    elif act == "explain":
        C.sign(ctx, t, "TAKES THE SPOTLIGHT", (0.94, 0.66, 0.20), w=760)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.6) / 1.6))
            k = u * u * (3 - 2 * u)
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a)
            stage(ctx, -190, 960, 260, 70, col=(0.36, 0.62, 0.92))
            stage(ctx, 190, 960, 260, 70, col=(0.86, 0.30, 0.36))
            D.text(ctx, "HER", -190, 935, 40, WHITE); D.text(ctx, "HIM", 190, 935, 40, WHITE)
            spotlight(ctx, -190 + 380 * k, 560, 890, w=150)
            news_card(ctx, -190 + 380 * k, 800, 0.8)
            P.arrow(ctx, -120, 640, 120, 640, col=(0.94, 0.66, 0.20), lw=12, head=34, a=min(1.0, 2 * u))
            ctx.restore()
    else:
        Q.bunting(ctx, 330, t)
        stage(ctx, 540, GROUND_Y + 10, 620, 90, col=(0.86, 0.30, 0.36))
        storm_cloud(ctx, 900, 560, 0.55, t, rain=False, flash=True)
        F.confetti(ctx, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        run = 14 * math.sin(t * 16)
        dx = BDX + run
        dy = -abs(14 * math.sin(t * 8))
        cx, cy = C.bruno_at(t, 0, -450, dx=dx, dy=dy)
        storm_cloud(ctx, cx + 30, cy, 1.0, t)                               # the stolen cloud rains on Bruno
        Q.speed_lines(ctx, cx + 230, cy + 260, n=5, length=150, gap=40, a=0.7, dirn=1)
        E.bruno(ctx, t, "sly", "present", (-0.7, 0.0), dx=dx, dy=dy)
        px, py = C.bruno_paw(t, "present", side=1, dx=dx, dy=dy)
        sack(ctx, px + 40, py - 10, 0.9, t)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.3), dx=110, dy=-90, scale=0.85)
        news_card(ctx, 800, 1262, 0.62)
        R.burst(ctx, 470, 520, "RUMBLE!", 38)
    else:
        C.rest(ctx, t, act, beat)
