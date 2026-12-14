"""IZ-104 'butter someone up' - gag: Bruno wants a cookie, so he butters Kiki up with a giant butter knife
until she is shiny, yellow and slipping. Explain: say nice things to get what you want (compliment bubbles
lead to a cookie). Payoff: cookies and hearts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.98, 0.90, 0.70), bot=(1.00, 0.97, 0.88), floor=(0.82, 0.66, 0.48), glow=0.0),
    "hook":    dict(top=(0.98, 0.70, 0.18), bot=(1.00, 0.88, 0.48), floor=(0.70, 0.46, 0.18), glow=1.0),
    "explain": dict(top=(0.98, 0.86, 0.92), bot=(1.00, 0.95, 0.97), floor=(0.74, 0.58, 0.66), glow=0.4),
    "payoff":  dict(top=(0.86, 0.80, 0.98), bot=(0.95, 0.93, 1.00), floor=(0.62, 0.56, 0.72), glow=0.9),
}


def counter(ctx, y):
    ctx.rectangle(0, y, W, 40); D.fill_stroke(ctx, (0.94, 0.90, 0.84), lw=6)
    ctx.rectangle(0, y + 40, W, GROUND_Y - y - 40); D.fill_stroke(ctx, (0.70, 0.50, 0.34), lw=6)
    for x in range(120, W, 280):
        D.rrect(ctx, x, y + 80, 200, GROUND_Y - y - 120, 14); ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(5); ctx.stroke()


def buttered(ctx, fn):
    """Draw fn() and glaze its own pixels with butter yellow (shiny and slippery)."""
    ctx.push_group(); fn(); pat = ctx.pop_group()
    ctx.set_source(pat); ctx.paint()
    ctx.set_source_rgba(1.0, 0.88, 0.32, 0.62); ctx.mask(pat)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in range(0, W, 120):   # wall tiles
            ctx.move_to(x, 300); ctx.line_to(x, 820)
        for y in range(300, 830, 120):
            ctx.move_to(0, y); ctx.line_to(W, y)
        ctx.set_source_rgba(*INK, 0.08); ctx.set_line_width(4); ctx.stroke()
        counter(ctx, 830)
        R.cookie_jar(ctx, 140, 830, 0.9)
        R.butter_pat(ctx, 950, 820, 1.0)
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            R.butter_pat(ctx, 140 + i * 200, 880 - 130 * b, 1.1, 0.2 * math.sin(t * 2 + i))
    elif act == "explain":
        C.sign(ctx, t, "SAY NICE THINGS", (0.86, 0.36, 0.56))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            for k, (txt, x, y) in enumerate((("YOU'RE GREAT!", -170, -140), ("SO SMART!", -210, 10), ("BEST EVER!", -150, 150))):
                kk = min(1.0, max(0.0, (t - h0 - 0.3 * k) / 0.3))
                if kk > 0.03:
                    ctx.save(); ctx.translate(x, y); ctx.scale(kk, kk)
                    P.speech(ctx, 0, 0, txt, size=40); ctx.restore()
            P.arrow(ctx, 40, 0, 170, 0, col=(0.86, 0.36, 0.56))
            R.cookie(ctx, 270, 0, 80)
            C.heart(ctx, 330, -90, 0.8)
            ctx.restore()
    else:
        for i in range(8):
            ph = (t * 0.3 + i / 8) % 1.0
            R.cookie(ctx, (i * 151 + 60) % W, 1160 - 260 * ph, 30)
        for i in range(6):
            ph = (t * 0.4 + i / 6) % 1.0
            C.heart(ctx, (i * 211 + 120) % W, 1100 - 240 * ph, 0.6, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "present", (0.8, -0.2), dx=-120)
        px, py = C.bruno_paw(t, "present", side=1, dx=-120)
        R.butter_knife(ctx, px - 10, py, 0.9, rot=-0.35 + 0.18 * math.sin(t * 5))

        def k():
            E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=90)
        kx, ky = C.kiki_at(t, 0, 0, dx=90)
        C.tilted(ctx, 0.12 * math.sin(t * 4), kx, ky, lambda: buttered(ctx, k))
        for j in range(5):
            Q.sparkle(ctx, kx - 90 + 45 * j, ky - 300 + 60 * math.sin(j * 2.1 + t * 3), 16, a=0.6 + 0.4 * math.sin(t * 6 + j))
        for j in range(3):   # butter drips
            ctx.save(); ctx.translate(kx - 60 + 60 * j, ky - 120 + 20 * j); C.drop(ctx, 0, 0, 1.0, col=(1.0, 0.86, 0.30)); ctx.restore()
        R.burst(ctx, 880, 700, "SLIPPY!", 36)
    else:
        C.rest(ctx, t, act, beat)
