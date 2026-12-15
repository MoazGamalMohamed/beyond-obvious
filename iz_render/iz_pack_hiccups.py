"""IZ-103 'Hiccups' (body fact) - gag: Bruno is having lunch when the hiccups start; with every HIC he pops up off
his chair and lands on his toes, sure there is a frog hopping in his chest (thought bubble), while Kiki offers a
glass of water. Explain: a simple body diagram, the diaphragm (the muscle under the lungs) gives a sudden jerk,
then the voice box snaps shut: HIC (Mayo Clinic; MedlinePlus). Payoff: little HIC bubbles."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_teacup as T
import iz_pack_frogthroat as FT

PALETTE = {
    "gag":     dict(top=(0.99, 0.92, 0.76), bot=(1.00, 0.97, 0.90), floor=(0.66, 0.52, 0.40), glow=0.0),
    "hook":    dict(top=(0.40, 0.76, 0.44), bot=(0.70, 0.92, 0.62), floor=(0.26, 0.54, 0.30), glow=1.0),
    "explain": dict(top=(0.96, 0.92, 0.98), bot=(1.00, 0.98, 1.00), floor=(0.66, 0.60, 0.72), glow=0.4),
    "payoff":  dict(top=(0.72, 0.88, 0.98), bot=(0.92, 0.98, 1.00), floor=(0.52, 0.66, 0.80), glow=0.9),
}
BDX = -110          # Bruno at his chair, left of the table
KDX = 200           # Kiki on the far side of the table
PINK = (0.98, 0.66, 0.72)
RED = (0.86, 0.24, 0.30)
HIC_COL = (0.30, 0.66, 0.36)


def _hop(t, beat):
    """Phase of the hiccup cycle (one HIC every two beats) and Bruno's jump height."""
    ph = (t / (2 * beat)) % 1.0
    return ph, (-150 * math.sin(math.pi * ph / 0.38) if ph < 0.38 else 0.0)


def sandwich(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.25); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, WHITE, lw=5)
    for yy, col, h in ((-22, (0.92, 0.74, 0.46), 18), (-36, (0.46, 0.76, 0.34), 10), (-46, (0.92, 0.40, 0.36), 10),
                       (-66, (0.92, 0.74, 0.46), 20)):
        D.rrect(ctx, -70, yy, 140, h, 8); D.fill_stroke(ctx, col, lw=4)
    ctx.restore()


def water_glass(ctx, x, y, s=1.0, slosh=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-44, -150); ctx.line_to(44, -150); ctx.line_to(34, 0); ctx.line_to(-34, 0); ctx.close_path()
    ctx.set_source_rgba(0.88, 0.96, 1.0, 0.85); ctx.fill()
    ctx.move_to(-40, -100 + 8 * slosh); ctx.line_to(40, -100 - 8 * slosh); ctx.line_to(34, -4); ctx.line_to(-34, -4)
    ctx.close_path(); ctx.set_source_rgba(0.40, 0.70, 0.98, 0.75); ctx.fill()
    ctx.move_to(-44, -150); ctx.line_to(44, -150); ctx.line_to(34, 0); ctx.line_to(-34, 0); ctx.close_path()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-24, -130); ctx.line_to(-18, -30); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def hic_bubble(ctx, x, y, r, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(0.90, 0.98, 0.90, 0.9 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(max(2.0, r / 14)); ctx.stroke()
    D.text(ctx, "HIC!", x, y + r * 0.22, r * 0.62, HIC_COL, INK, sw=max(2, int(r / 22)), alpha=a)


def lungs_diagram(ctx, t, tt, beat):
    """Torso with two lungs, the diaphragm dome under them and the voice box in the throat. One hiccup every two
    beats: the diaphragm jerks down (it tightens), air rushes in, and a moment later the voice box snaps shut."""
    ph = (tt / (2 * beat)) % 1.0
    jerk = math.exp(-ph / 0.08) if tt > 0.3 else 0.0         # sudden pull, then it relaxes back
    shut = 1.0 if 0.06 < ph < 0.40 and tt > 0.3 else 0.0      # the voice box closes right after the jerk
    # body outline
    ctx.move_to(-80, -250); ctx.line_to(-80, -200); ctx.curve_to(-250, -190, -260, -120, -250, 0)
    ctx.line_to(-240, 170); ctx.line_to(240, 170); ctx.line_to(250, 0); ctx.curve_to(260, -120, 250, -190, 80, -200)
    ctx.line_to(80, -250); D.fill_stroke(ctx, (1.0, 0.90, 0.80), lw=7)
    # windpipe and voice box
    ctx.rectangle(-18, -250, 36, 150); D.fill_stroke(ctx, (0.96, 0.78, 0.78), lw=5)
    D.rrect(ctx, -46, -232, 92, 56, 16); D.fill_stroke(ctx, (0.96, 0.64, 0.66), lw=6)
    gap = 26 * (1 - shut)                                     # the two flaps meet when it snaps shut
    for sg in (-1, 1):
        ctx.move_to(sg * 40, -204); ctx.line_to(sg * (gap / 2 + 2), -204)
        ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    # lungs (puff up a little when the diaphragm pulls)
    k = 1.0 + 0.06 * jerk
    for sg in (-1, 1):
        ctx.save(); ctx.translate(sg * 110, -30); ctx.scale(k, k)
        ctx.move_to(sg * -30, -140); ctx.curve_to(sg * 90, -150, sg * 110, 0, sg * 90, 90)
        ctx.curve_to(sg * 40, 110, sg * -30, 90, sg * -40, 50); ctx.close_path()
        D.fill_stroke(ctx, PINK, lw=6); ctx.restore()
    ctx.move_to(0, -100); ctx.line_to(-70, -70); ctx.move_to(0, -100); ctx.line_to(70, -70)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # diaphragm: a dome that flattens and drops when it tightens
    dy = 40 * jerk
    lift = 70 * (1 - 0.8 * jerk)
    ctx.move_to(-235, 110 + dy * 0.3); ctx.curve_to(-120, 110 - lift + dy, 120, 110 - lift + dy, 235, 110 + dy * 0.3)
    ctx.set_source_rgb(*RED); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
    if jerk > 0.25:                                           # motion lines
        for sx in (-120, 0, 120):
            ctx.move_to(sx, 150 + dy); ctx.line_to(sx, 175 + dy); ctx.set_source_rgba(*INK, jerk); ctx.set_line_width(5)
            ctx.stroke()
    D.text(ctx, "VOICE BOX", -215, -222, 36, INK)
    D.text(ctx, "LUNGS", 0, 12, 30, (0.70, 0.30, 0.40))
    D.text(ctx, "DIAPHRAGM", 360, 120 + dy * 0.3, 36, RED)
    if shut:
        R.burst(ctx, 175, -250, "HIC!", 30, fill=(0.88, 0.98, 0.86), col=HIC_COL, rmin=60)
    return jerk


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 720, 400, 260, 240)
        ctx.arc(880, 480, 46, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.84, 0.30); ctx.fill()   # midday sun
        T.table(ctx, 590, 1080, 260)
        sandwich(ctx, 580, 1076, 0.8)
    elif act == "hook":
        def h(x, y, i):
            hic_bubble(ctx, x, y, 78)
        F.bounce_row(ctx, t, beat, h, amp=140)
    elif act == "explain":
        C.sign(ctx, t, "A MUSCLE JUMPS", (0.80, 0.28, 0.40))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 835); ctx.scale(0.84 * a, 0.84 * a)   # world y 625..985
            lungs_diagram(ctx, t, t - h0, beat)
            ctx.restore()
    else:
        for i in range(12):
            ph = (t * 0.35 + i / 12) % 1.0
            x = (i * 151 + 60) % W
            if 260 < x < 820:
                continue                                       # keep the bubbles beside the recap card and the duo
            hic_bubble(ctx, x, 1180 - 380 * ph, 40 + 8 * (i % 3), a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        ph, dy = _hop(t, beat)
        T.chair(ctx, 300, GROUND_Y, flip=1, s=1.3)
        up = dy < -20
        E.bruno(ctx, t, "shock" if up else "happy", "both_up" if up else "rest", (0.6, -0.4), dx=BDX, dy=dy)
        hx, hy = C.bruno_at(t, 0, -232, dx=BDX, dy=dy)
        if ph < 0.42:
            s = 0.75 + 0.5 * min(1.0, ph / 0.1)
            R.burst(ctx, hx + 230, hy - 90, "HIC!", int(40 * s), fill=(0.88, 0.98, 0.86), col=HIC_COL, rmin=70)
        # thought bubble: Bruno thinks a frog is hopping in his chest
        P.thought(ctx, 200, 600, 300, 190, col=(0.92, 1.0, 0.90))
        for k, (bx, by, r) in enumerate(((236, 748, 18), (256, 786, 11))):
            ctx.arc(bx, by, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.92, 1.0, 0.90), lw=5)
        FT.frog(ctx, 200, 630 - 45 * abs(math.sin(t * math.pi / (2 * beat))), 1.0, look=0.4)
        E.kiki(ctx, t, "wise", "present", (-0.8, -0.2), dx=KDX, scale=0.8)
        gx, gy = C.kiki_at(t, 185, -80, dx=KDX, s=0.8)   # in her outstretched wing
        water_glass(ctx, gx, gy, 0.8, slosh=math.sin(t * 5))
    else:
        C.rest(ctx, t, act, beat)
