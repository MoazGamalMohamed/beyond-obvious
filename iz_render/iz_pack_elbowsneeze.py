"""IZ-097 'sneeze into your elbow' (life skill) - gag: Bruno sneezes into his paws, then high-fives the zoo;
cartoon germs hop from paw to paw and a lion and a kangaroo start sneezing too. Explain: no tissue? elbow up
like a vampire, then wash your hands for 20 seconds (CDC). Payoff: elbows up, clean hands."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.62, 0.86, 0.74), bot=(0.88, 0.97, 0.90), floor=(0.62, 0.74, 0.46), glow=0.0),
    "hook":    dict(top=(0.52, 0.30, 0.70), bot=(0.78, 0.60, 0.92), floor=(0.40, 0.28, 0.56), glow=1.0),
    "explain": dict(top=(0.80, 0.92, 0.99), bot=(0.94, 0.98, 1.00), floor=(0.56, 0.66, 0.78), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.56), bot=(1.00, 0.93, 0.78), floor=(0.62, 0.70, 0.44), glow=0.9),
}


def vampire(ctx, x, y, s, u):
    """The vampire sneeze: a face in profile with the elbow up in front of the nose; the spray stops at the
    sleeve and gets a tick. u in 0..1 runs the little sneeze loop."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(-60, -20, 120, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.82, 0.66), lw=8)        # head
    ctx.new_path(); ctx.arc(-60, -20, 124, 0.92 * math.pi, 1.78 * math.pi)
    ctx.arc_negative(-70, -2, 92, 1.70 * math.pi, 0.98 * math.pi); ctx.close_path()
    D.fill_stroke(ctx, (0.40, 0.26, 0.18), lw=6)                                                 # hair
    ctx.move_to(-22, -64); ctx.curve_to(-10, -54, 6, -54, 18, -64)                              # eye squeezed shut
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(52, -36); ctx.curve_to(92, -26, 92, 4, 58, 10); D.fill_stroke(ctx, (0.98, 0.78, 0.62), lw=6)    # nose
    k = min(1.0, u * 2.2)
    for j in range(6):                                                                           # the spray, stopped
        ctx.arc(70 + 60 * k * (0.3 + 0.12 * j), -6 + 14 * math.sin(j * 2.3), 7, 0, 2 * math.pi)
        ctx.set_source_rgba(0.46, 0.80, 0.36, 0.9); ctx.fill()
    col = (0.36, 0.62, 0.94)
    for lw, c in ((84, INK), (68, col)):                                                         # the sleeve
        ctx.move_to(-90, 190); ctx.line_to(150, 40); ctx.line_to(-20, 20)
        ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    ctx.arc(-40, 20, 40, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.82, 0.66), lw=6)          # hand
    if u > 0.45:
        P.tick(ctx, 230, -90, 0.9)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        R.fence(ctx, GROUND_Y - 120, 0, W)
        R.lion_head(ctx, 940, 1010, 0.62, yawn=0.9)          # the lion, mid-sneeze
        R.burst(ctx, 950, 820, "CHOO!", 32, fill=(0.88, 0.98, 0.86), col=(0.20, 0.56, 0.30))
        R.kangaroo(ctx, 120, GROUND_Y, 0.78, t, gloves=False, flip=-1)
        R.burst(ctx, 140, 850, "CHOO!", 32, fill=(0.88, 0.98, 0.86), col=(0.20, 0.56, 0.30))
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            R.tissue_box(ctx, 150 + i * 195, 900 - 130 * b, 0.85)
    elif act == "explain":
        C.sign(ctx, t, "ELBOW, NOT HANDS", (0.36, 0.56, 0.90))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = (t - h0) % 2.4 / 2.4
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            vampire(ctx, -150, -40, 0.88, u)
            ctx.save(); ctx.translate(215, 40); ctx.scale(0.85, 0.85)
            P.sink(ctx, 0, 60)
            for k in range(5):
                P.bubble(ctx, -60 + 30 * k, -10 - 20 * math.sin(t * 3 + k), 18)
            P.clock20(ctx, 0, -150, 56, min(1.0, u * 1.2))
            ctx.restore()
            ctx.restore()
    else:
        for i in range(10):
            ph = (t * 0.4 + i / 10) % 1.0
            P.bubble(ctx, (i * 113) % W, 1060 - 300 * ph, 22, a=0.8 * (1 - ph))
        P.tick(ctx, 120, 980, 1.1); P.tick(ctx, 960, 980, 1.1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "present", (0.6, 0.2), dx=-80)
        px, py = C.bruno_paw(t, "present", side=1, dx=-80)
        for k in range(6):                       # germs hopping from Bruno's paw to Kiki and the lion
            ph = (t * 0.9 + k / 6) % 1.0
            tx = 690 + 110 if k % 2 else 940
            x = px + (tx - px) * ph; y = py - 220 * math.sin(math.pi * ph) - 60 * ph
            P.germ(ctx, x, y, 0.42, t + k)
        P.germ(ctx, px, py - 10, 0.5, t)
        nx, ny = C.bruno_at(t, 0, -214, dx=-80)
        R.sneeze_cloud(ctx, nx + 30, ny - 20, 0.55, flip=1)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=110, scale=0.86)
    else:
        C.rest(ctx, t, act, beat)
