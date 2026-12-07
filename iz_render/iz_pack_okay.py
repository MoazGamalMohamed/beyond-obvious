"""IZ-065 'OK' (word origin) - gag: everyone says O.K., so Bruno makes a LOST poster for 'Miss Kay'.
Explain: Boston Morning Post, 1839: a joke abbreviation of 'oll korrect' (all correct, misspelled on purpose);
in 1840 Martin Van Buren ('Old Kinderhook') supporters used O.K. and it stuck.
Source: Allen Walker Read, American Speech (1963-64); Metcalf, 'OK: The Improbable Story' (2011)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.88, 0.94, 0.98), bot=(0.97, 0.99, 1.00), floor=(0.56, 0.62, 0.70), glow=0.0),
    "hook":    dict(top=(0.30, 0.70, 0.62), bot=(0.70, 0.94, 0.86), floor=(0.24, 0.50, 0.44), glow=1.0),
    "explain": dict(top=(0.96, 0.92, 0.82), bot=(0.92, 0.86, 0.72), floor=(0.58, 0.48, 0.36), glow=0.4),
    "payoff":  dict(top=(0.56, 0.80, 0.98), bot=(0.88, 0.96, 1.00), floor=(0.36, 0.52, 0.66), glow=0.9),
}
BUBBLES = ((150, 560, -1), (900, 520, 1), (330, 430, -1), (720, 400, 1))


def ok_bubble(ctx, x, y, s, tail, a=1.0):
    x, y = C.keep_in(ctx, x, y, 95 * s, 70 * s)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    P.speech(ctx, 0, 0, "OK!", 56, bg=WHITE, tail=tail, a=a)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for k, (x, y, tl) in enumerate(BUBBLES):
            ok_bubble(ctx, x, y + 10 * math.sin(t * 2 + k), 0.9, tl)
        ctx.rectangle(860, 760, 20, GROUND_Y - 760); D.fill_stroke(ctx, P.WOOD, lw=5)          # poster pole
    elif act == "hook":
        b = (t / beat) % 1.0
        for k in range(8):
            x = 120 + (k % 4) * 280; y = 420 + (k // 4) * 300
            on = (int(t / beat) + k) % 3 == 0
            ok_bubble(ctx, x, y, 1.0 + (0.25 * (1 - b) if on else 0), 1 if k % 2 else -1)
    elif act == "explain":
        C.sign(ctx, t, "1839: A NEWSPAPER JOKE", (0.56, 0.40, 0.28), w=860)
        a = C.pop(t)
        if a > 0.05:
            P.newspaper(ctx, 540, 800, 640, 330, "BOSTON MORNING POST",
                        [("O.K.", 64, (0.86, 0.22, 0.24)), ("= OLL KORRECT", 44, INK), ("(ALL CORRECT)", 32, (0.40, 0.40, 0.46))], a)
            e0 = E._TL.act_start("explain") or 0.0
            kb = C.ease_out_back(prog(t, e0 + 6.0, e0 + 6.8)) if hasattr(C, "ease_out_back") else prog(t, e0 + 6.0, e0 + 6.8)
            if kb > 0.03:   # 1840 campaign badge: Van Buren, 'Old Kinderhook'
                ctx.save(); ctx.translate(800, 770); ctx.scale(kb * 0.9, kb * 0.9); ctx.rotate(0.12)   # pinned on the paper, clear of the sign
                C.disc(ctx, 0, 0, 120, (0.30, 0.46, 0.80), lw=7)
                ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5); ctx.stroke()
                D.text(ctx, "OLD", 0, -32, 30, WHITE, INK, sw=0)
                D.text(ctx, "KINDERHOOK", 0, 8, 24, WHITE, INK, sw=0)
                D.text(ctx, "1840", 0, 52, 34, (1.0, 0.86, 0.30), INK, sw=0)
                ctx.restore()
    else:
        a = C.pop(t, "payoff")
        for k, (x, y, tl) in enumerate(((120, 900, -1), (960, 880, 1), (190, 1100, -1), (890, 1120, 1))):
            ok_bubble(ctx, x, y + 10 * math.sin(t * 2 + k), 0.75 * a, tl)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sad", "present", (1.0, -0.3), dx=-170)
        P.poster(ctx, 870, 720, [("LOST", 64, (0.86, 0.22, 0.24)), ("MISS KAY", 40, INK), ("CALL BRUNO", 26, (0.40, 0.40, 0.46))],
                 w=300, h=330, rot=0.04)
        E.kiki(ctx, t, "sly", "chin", (-0.9, 0.0), dx=60, scale=0.74)
        C.burst(ctx, 250, 760, 140, "WHO IS KAY?!", 28)
    else:
        C.rest(ctx, t, act, beat)
