"""BO-M29 (6-7 s micro, March 2027): an owl can't move its eyes, so it turns its head up to 270 degrees.

Fact: owl eyes are long tubes held in place by bony sclerotic rings, so they cannot roll in their sockets.
To look around, an owl turns its head, up to about 270 degrees either way.
Source: de Kok-Mercado F. et al., "Adaptations that allow owls to rotate their heads up to 270 degrees
without harm", Science 339, 514 (2013, Johns Hopkins Medicine); Cornell Lab of Ornithology, "All About Birds".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M29", hook="CAN AN OWL\n*MOVE* ITS EYES?", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Can an owl move its eyes?", {"id": "q"}),
    ("pip", "Nope! They're stuck in place.", {"id": "a"}),
    ("pip", "So it turns its head, up to 270 degrees!", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.3, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "stuck"), K.seg(tl, "a")[0] + 0.3), WT.get(("why", "head"), K.seg(tl, "why")[0] + 0.4)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.20, 0.22, 0.42), (0.42, 0.40, 0.62), 0, H)


def back(ctx, t, tl):
    for i in range(14):                                       # night sky
        x = (70 + i * 173) % 980 + 50; y = 260 + (i * 211) % 800
        a = 0.45 + 0.4 * math.sin(t * 2 + i)
        ctx.arc(x, y, 4 + (i % 3) * 2, 0, 6.2832); ctx.set_source_rgba(1, 1, 0.85, a); ctx.fill()
    ctx.arc(880, 330, 70, 0, 6.2832); ctx.set_source_rgba(1, 0.97, 0.8, 0.9); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ts = WT.get(("a", "stuck"), a0 + 0.3); th = WT.get(("why", "head"), w0 + 0.4)
    sweep = ease(prog(t, th, th + 1.3))                       # head turn, 0 -> 270 degrees
    turn = math.sin(sweep * math.pi * 1.5) * 0.55 if sweep > 0 else 0.12 * math.sin(t * 2.4)
    B.emoji(ctx, "🦉", 540, 700, 420, rot=turn, alpha=end)
    kl = ease_out_back(prog(t, ts - 0.1, ts + 0.3)) * end * (1 - ease(prog(t, w0 - 0.2, w0 + 0.1)))
    if kl > 0.03:                                             # the eyes are locked
        for x in (478, 602):
            ctx.save(); ctx.translate(x, 642); ctx.scale(kl, kl)
            ctx.arc(0, 0, 58, 0, 6.2832); ctx.set_source_rgba(*RED, 1); ctx.set_line_width(10); ctx.stroke()
            ctx.restore()
        K.big_number(ctx, "EYES CAN'T MOVE", 540, 1060, 96, kl, fg=WHITE)
    if sweep > 0.001:                                         # the 270-degree dial
        kd = ease_out_back(prog(t, th - 0.2, th + 0.2)) * end
        r = 270
        ctx.save(); ctx.translate(540, 700)
        ctx.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 1.5 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.18 * kd); ctx.set_line_width(26); ctx.stroke()
        a_end = -math.pi / 2 + 1.5 * math.pi * sweep
        ctx.arc(0, 0, r, -math.pi / 2, a_end)
        ctx.set_source_rgba(*GOLD, kd); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
        hx, hy = r * math.cos(a_end), r * math.sin(a_end)
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(a_end + math.pi / 2)
        ctx.move_to(0, -34); ctx.line_to(34, 10); ctx.line_to(-34, 10); ctx.close_path()
        ctx.set_source_rgba(*GOLD, kd); ctx.fill(); ctx.restore()
        ctx.restore()
        deg = int(round(270 * sweep))
        K.big_number(ctx, f"{deg}°", 540, 1090, 150, kd, fg=YELLOW)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
