"""IZ-145 'Dandelion' (word origin: French dent de lion, lion's tooth) - gag: in a yellow meadow Bruno, in a safari hat
with a butterfly net, hunts for the lion in the dandelion; he peeks under every flower, roars at them, finds no
lion... until the big jagged leaf beside him opens its eyes and grins with its pointy edges like teeth. Explain: the
pointy leaf next to a lion's teeth, DENT DE LION = LION'S TOOTH. Payoff: Kiki blows a puffball and the seeds fly."""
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
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.46, 0.78, 0.98), bot=(0.84, 0.95, 1.00), floor=(0.52, 0.78, 0.30), glow=0.7),
    "hook":    dict(top=(1.00, 0.84, 0.22), bot=(1.00, 0.95, 0.60), floor=(0.86, 0.62, 0.10), glow=1.0),
    "explain": dict(top=(0.96, 0.99, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.80, 0.90, 0.72), glow=0.4),
    "payoff":  dict(top=(0.56, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.56, 0.80, 0.32), glow=0.8),
}
YEL = (1.0, 0.82, 0.16)
LEAF = (0.30, 0.64, 0.26)
PEEK_U, ROAR_U, GRIN_U = 0.50, 0.76, 0.86
FLOWERS = ((90, 1120, 1.0), (230, 1210, 0.8), (520, 1150, 0.9), (640, 1230, 0.75), (720, 1120, 0.95), (1000, 1180, 0.85))
PUFFS = ((160, 1060, 0.9), (600, 1080, 0.8), (960, 1060, 1.0))
COVER_U = 0.92                                                        # cold open: the leaf grins at him


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def dandelion(ctx, x, y, s=1.0, sway=0.0, lift=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -170 - lift); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -170 - lift); ctx.set_source_rgb(0.40, 0.70, 0.30); ctx.set_line_width(6); ctx.stroke()
    ctx.translate(0, -190 - lift)
    ctx.new_path()
    for i in range(32):
        r = 48 if i % 2 == 0 else 34
        a = i * math.pi / 16
        ctx.line_to(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); D.fill_stroke(ctx, YEL, lw=5)
    ctx.arc(0, 0, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.66, 0.10); ctx.fill()
    ctx.restore()


def puffball(ctx, x, y, s=1.0, gone=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -170); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -170); ctx.set_source_rgb(0.40, 0.70, 0.30); ctx.set_line_width(6); ctx.stroke()
    ctx.translate(0, -200)
    n = int(24 * (1 - gone))
    for i in range(n):
        a = i * 2 * math.pi / 24
        ctx.move_to(0, 0); ctx.line_to(40 * math.cos(a), 40 * math.sin(a))
    ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(2); ctx.stroke()
    if n:
        ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.70, 0.60, 0.36); ctx.fill()
    ctx.restore()


def seed(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(2.5); ctx.stroke()
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.32
        ctx.move_to(0, -40); ctx.line_to(22 * math.cos(a), -40 + 22 * math.sin(a))
    ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def jagged_leaf(ctx, x, y, s=1.0, grin=0.0, t=0.0):
    """A long dandelion leaf, (x, y) = base; its back-pointing teeth become a grin, and it opens eyes."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pts = [(0, 0)]
    for k in range(6):                                                  # left edge, teeth pointing down/back
        yy = -60 - 80 * k
        pts += [(-30 - 14 * k * 0, yy + 10), (-92 + 6 * k, yy - 10), (-44 + 4 * k, yy - 40)]
    pts += [(0, -560)]
    for k in range(5, -1, -1):
        yy = -60 - 80 * k
        pts += [(44 - 4 * k, yy - 40), (92 - 6 * k, yy - 10), (30, yy + 10)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); D.fill_stroke(ctx, LEAF, lw=7)
    ctx.move_to(0, 0); ctx.line_to(0, -520); ctx.set_source_rgba(0.80, 0.94, 0.60, 0.8); ctx.set_line_width(6); ctx.stroke()
    if grin > 0.02:                                                     # the teeth turn white: a grin
        for k in range(1, 4):
            yy = -60 - 80 * k
            for sx in (-1, 1):
                ctx.move_to(sx * (30), yy + 10); ctx.line_to(sx * (92 - 6 * k), yy - 10); ctx.line_to(sx * (44 - 4 * k), yy - 40)
                ctx.close_path(); ctx.set_source_rgba(1, 1, 1, grin); ctx.fill_preserve()
                ctx.set_source_rgba(*INK, grin); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(-70, -330); ctx.curve_to(-40, -250, 40, -250, 70, -330); ctx.close_path()   # a big toothy smile
        ctx.set_source_rgba(0.40, 0.10, 0.14, grin); ctx.fill_preserve(); ctx.set_source_rgba(*INK, grin); ctx.set_line_width(7); ctx.stroke()
        for k in range(4):
            ctx.move_to(-56 + 32 * k, -326); ctx.line_to(-40 + 32 * k, -300); ctx.line_to(-24 + 32 * k, -326); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, grin); ctx.fill()
        for sx in (-1, 1):                                              # eyes open, looking at Bruno
            ctx.save(); ctx.translate(sx * 36, -430); ctx.scale(1.0, max(0.05, grin))
            ctx.arc(0, 0, 38, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*WHITE); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.arc(sx * 36 - 14, -424, 16 * grin, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        C.sun(ctx, t, 150, 320, 90)
        C.cloud(ctx, 700, 330, 0.8, col=(1, 1, 1))
        for k in range(10):                                             # the yellow meadow far back
            ctx.arc(60 + 110 * k, GROUND_Y - 30 + 10 * (k % 2), 20, 0, 2 * math.pi); ctx.set_source_rgb(*YEL); ctx.fill()
        for i, (x, y, s) in enumerate(PUFFS):
            puffball(ctx, x, y, s)
        peek_i = int((u - PEEK_U) / 0.045) if PEEK_U <= u < ROAR_U else -1
        for i, (x, y, s) in enumerate(FLOWERS):
            lift = 60 * math.sin(math.pi * ((u - PEEK_U) / 0.045 % 1.0)) if peek_i == i else 0.0
            dandelion(ctx, x, y, s, sway=0.08 * math.sin(t * 2 + i), lift=lift)
    elif act == "hook":
        def drift(x, y, i):
            puffball(ctx, x, y + 120, 0.9)
            for j in range(3):
                ph = (t * 0.5 + j / 3 + i * 0.2) % 1.0
                seed(ctx, x + 60 + 80 * ph, y - 80 - 160 * ph, 0.9, rot=0.3 * math.sin(t * 2 + j))
        F.bounce_row(ctx, t, beat, drift, amp=120)
    elif act == "explain":
        C.sign(ctx, t, "LION'S TOOTH", (0.30, 0.64, 0.26))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            jagged_leaf(ctx, 290, 1010, 0.70, grin=0.0)
            D.text(ctx, "=", 540, 760, 100, color=INK, sw=0)
            R.lion_head(ctx, 790, 760, 1.0, yawn=0.9)
            ctx.restore()
            D.label(ctx, "DENT DE LION", 540, 1020, 50, INK, YEL)
            if t > mid:
                D.label(ctx, "LION'S TOOTH", 540, 1100, 50, WHITE, (0.30, 0.64, 0.26))
    else:
        for i, (x, y, s) in enumerate(((880, 1240, 0.8), (1010, 1260, 0.7))):
            dandelion(ctx, x, y, s, sway=0.08 * math.sin(t * 2 + i))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "sly" if u < GRIN_U else "shock", "chin" if u < GRIN_U else "both_up", (-0.8, 0.0),
               dx=900 - E.KIKI_X, dy=0, scale=0.70)
        grin = _ease((u - GRIN_U) / 0.04)
        jagged_leaf(ctx, 640, GROUND_Y + 10, 1.05, grin=grin, t=t)
        if u < PEEK_U:                                                  # strolling with the net, looking around
            bx = 270 + 120 * _ease(u / 0.4)
            look = (math.sin(t * 2.5), -0.2)
            pose, mood = "point", "excited"
        elif u < ROAR_U:                                                # peeking under each flower
            bx = 370
            look = (0.6 * math.sin(t * 4), 0.6)
            pose, mood = "chin", "sly"
        else:
            bx = 370
            look = (0.9, -0.1)
            pose, mood = ("both_up", "excited") if u < GRIN_U else ("both_up", "shock")
        E.bruno(ctx, t, mood, pose, look, dx=bx - E.BRUNO_X, dy=0, scale=0.96)
        hx, hy = C.bruno_at(t, 0, -318, dx=bx - E.BRUNO_X, s=0.96)
        V.safari_hat(ctx, hx, hy + 22, 0.80)
        px, py = C.bruno_paw(t, pose, side=-1, dx=bx - E.BRUNO_X, s=0.96)
        R.butterfly_net(ctx, px, py, -2.2 + 0.2 * math.sin(t * 3), L=200, r=60)
        if 0.25 < u < PEEK_U:
            P.speech(ctx, bx + 40, 780, "LION?", 44)
        elif ROAR_U <= u < GRIN_U:
            C.burst(ctx, bx + 230, hy - 60, 96, "ROAR!", size=40)
        elif u >= GRIN_U:
            C.burst(ctx, bx - 60, hy - 180, 90, "EEK!", size=38)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        kx, ky = C.kiki_at(t, -120, -150, s=1.02)
        p0 = E._TL.act_start("payoff") or 0.0
        blow = min(1.0, max(0.0, (t - p0 - 0.8) / 1.6))
        puffball(ctx, kx, ky + 200, 0.7, gone=blow)
        for j in range(14):                                             # seeds float off to the right
            k = max(0.0, min(1.0, (t - p0 - 0.8 - 0.08 * j) / 3.0))
            if k > 0:
                seed(ctx, kx + 30 + 420 * k + 20 * (j % 3), ky + 60 - 260 * k - 40 * (j % 4) + 14 * math.sin(t * 3 + j), 1.0,
                     rot=0.3 * math.sin(t * 2 + j))
    else:
        C.rest(ctx, t, act, beat)
