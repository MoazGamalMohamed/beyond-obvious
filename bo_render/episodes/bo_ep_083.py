"""BO-083 (Mon Feb 15 2027): press your arm against a doorframe, step out, and it floats up on its own.

Claim: push the back of your hand hard against a doorframe for a full minute, then step out and relax --
your arm drifts upward by itself, with no effort. This is the Kohnstamm phenomenon (1915). A long, sustained
voluntary contraction leaves the motor system with a lingering drive: when you stop pushing, that residual
output keeps the muscle firing, so the limb rises involuntarily. It feels alien because you never willed it.
Sources: Kohnstamm (1915); motor after-contraction / after-effect, standard motor-control literature.
Cover style: a figure in a doorway pressing a hand against the frame, then the arm floating up on its own (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-083", hook="PRESS HERE AND YOUR\nARM FLOATS UP *ON ITS OWN*", hook_out=2.0, hook_y=250, bpm=110,
            peak="slam", cta_mark="why", comment="Did your arm actually lift? 👇", cap_y=1330, cta_y=1200,
            next_tease="Your blood is always red, so why do your veins look blue? There's a trick of light at play.")

SCRIPT = [
    ("noodle", "Push your arm against a doorframe, step away, and it floats up on its own.", {"id": "claim"}),
    ("pip", "Your muscles keep firing after you stop. It's the Kohnstamm phenomenon.", {"id": "fact"}),
    ("noodle", "My arm moves without me telling it to?", {"id": "shock"}),
    ("pip", "Press the back of your hand hard against the frame for a full minute.", {"id": "test", "caption": "Press 30-60 seconds."}),
    ("pip", "Then step out and let go. The arm drifts upward all by itself.", {"id": "build"}),
    ("noodle", "Why does it keep going after I relax?", {"id": "ask"}),
    ("pip", "The long push resets your muscle's idle, so the drive lingers and lifts it.", {"id": "slam", "caption": "The drive lingers."}),
    ("noodle", "So my brain forgot to switch it off?", {"id": "wow"}),
    ("pip", "It's an after-contraction. It feels alien because you never willed it.", {"id": "why"}),
    ("noodle", "So the arm rises on its own, with no effort at all?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
SHIRT = (0.28, 0.52, 0.68)
SKIN = (0.95, 0.82, 0.62)
PANTS = (0.20, 0.28, 0.40)
POST = (0.52, 0.40, 0.28)                            # doorframe wood
ARM_UP = -1.0                                        # lifted arm angle (radians, up-and-right)
SHX, SHY = -36.0, -72.0                               # pressing-shoulder pivot (card-local)
ARM_L = 232.0


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "frame"), s("test") + 1.2), _wt(("build", "upward"), s("build") + 1.2),
            _wt(("slam", "lingers"), s("slam") + 1.4), _wt(("why", "contraction"), s("why") + 1.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.24, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _arrow(ctx, x, y, ang, L, col, w=9):
    dx, dy = math.cos(ang), math.sin(ang)
    ctx.move_to(x, y); ctx.line_to(x + dx * L, y + dy * L)
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
    hx, hy = x + dx * L, y + dy * L
    for s2 in (2.5, -2.5):
        ctx.move_to(hx, hy); ctx.line_to(hx - (dx * math.cos(s2) - dy * math.sin(s2)) * 16,
                                         hy - (dx * math.sin(s2) + dy * math.cos(s2)) * 16)
    ctx.set_line_width(w); ctx.stroke()


def _figure(ctx, arm_ang):
    """A person standing in the doorway; the pressing arm pivots about the shoulder at (SHX, SHY)."""
    bx, floor = -82.0, 250.0
    # legs
    for lx in (bx - 20, bx + 20):
        D.rrect(ctx, lx - 13, 104, 26, floor - 104, 12); ctx.set_source_rgb(*PANTS); ctx.fill()
    # resting (left) arm, hanging down
    ctx.move_to(bx - 40, -70); ctx.line_to(bx - 58, 40)
    ctx.set_source_rgb(*SKIN); ctx.set_line_width(24); ctx.set_line_cap(1); ctx.stroke()
    # torso
    D.rrect(ctx, bx - 44, -104, 88, 212, 28); ctx.set_source_rgb(*SHIRT); ctx.fill()
    # pressing arm (shoulder -> hand), rotates about shoulder
    hx = SHX + ARM_L * math.cos(arm_ang); hy = SHY + ARM_L * math.sin(arm_ang)
    ctx.move_to(SHX, SHY); ctx.line_to(hx, hy)
    ctx.set_source_rgb(*SKIN); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(hx, hy, 21, 0, 2 * math.pi); ctx.set_source_rgb(*SKIN); ctx.fill()        # hand
    # head
    ctx.arc(bx, -156, 46, 0, 2 * math.pi); ctx.set_source_rgb(*SKIN); ctx.fill()
    return hx, hy


def armframe_card(ctx, t, tl, a):
    """Doorway + figure: press the hand on the frame, then the arm floats up on its own (after-contraction)."""
    if a < 0.03:
        return
    s = tl.s
    lift = ease(clamp(prog(t, s("build") + 0.3, s("ask")), 0, 1))                         # 0 held horizontal -> 1 floated up (rises through the "drifts upward" line)
    pressing = clamp(prog(t, s("test") - 0.1, s("test") + 0.5), 0, 1) * (1 - clamp(prog(t, s("build") + 0.2, s("build") + 0.7), 0, 1))
    effort = clamp(prog(t, s("test") + 0.2, s("build")), 0, 1) * (1 - clamp(prog(t, s("build") + 0.2, s("build") + 0.8), 0, 1))
    arm_ang = lerp(0.0, ARM_UP, lift)
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.17, 0.21, 0.29), (0.11, 0.15, 0.22), -360, 360)                       # room wall
    ctx.rectangle(-470, 250, 940, 110); ctx.set_source_rgb(0.09, 0.13, 0.19); ctx.fill()  # floor
    # doorway posts (two uprights framing the figure)
    for pxr in (-350, 196):
        D.rrect(ctx, pxr, -320, 34, 572, 6); ctx.set_source_rgb(*POST); ctx.fill()
    # dashed lift arc about the shoulder (shows the involuntary rise)
    if lift > 0.02 and lift < 0.99:
        ctx.save(); ctx.set_dash([10, 10]); ctx.new_path()
        ctx.arc_negative(SHX, SHY, ARM_L, 0.0, arm_ang)
        ctx.set_source_rgba(*TEAL, 0.85); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    hx, hy = _figure(ctx, arm_ang)
    # push arrows at the hand, pressing outward into the frame
    if pressing > 0.03:
        ctx.save(); ctx.push_group()
        _arrow(ctx, hx - 6, hy - 18, 0.0, 44, CORAL)
        _arrow(ctx, hx - 6, hy + 18, 0.0, 44, CORAL)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(pressing); ctx.restore()
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    # effort gauge (bottom-left) while pressing
    if effort > 0.02:
        gx, gy, gw = -300, 206, 190
        ctx.save(); ctx.push_group()
        D.rrect(ctx, gx, gy, gw, 26, 13); ctx.set_source_rgb(0.20, 0.24, 0.30); ctx.fill()
        D.rrect(ctx, gx, gy, gw * effort, 26, 13); ctx.set_source_rgb(*GOLD); ctx.fill()
        D.label(ctx, "EFFORT", gx + gw / 2, gy - 34, size=26, fg=INK, bg=GOLD, alpha=1)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, effort * 1.4)); ctx.restore()
    # top-centre status label, swapping in sequence (no overlap)
    kname = min(1, prog(t, s("fact") + 0.3, s("fact") + 0.7)) * (1 - clamp(prog(t, s("test") - 0.2, s("test") + 0.1), 0, 1))
    if kname > 0.03:
        D.label(ctx, "KOHNSTAMM PHENOMENON", 0, -322, size=32, fg=INK, bg=WHITE, alpha=kname)
    kpress = pressing
    if kpress > 0.03:
        D.label(ctx, "PRESS 30-60 s", 0, -322, size=34, fg=INK, bg=GOLD, alpha=kpress)
    kaft = min(1, prog(t, _wt(("slam", "lingers"), s("slam") + 1.2), _wt(("slam", "lingers"), s("slam") + 1.2) + 0.35))
    if t > s("slam") and kaft > 0.03:
        D.label(ctx, "AFTER-CONTRACTION", 0, -322, size=34, fg=INK, bg=TEAL, alpha=kaft)
    # "no effort" tag by the lifting arm
    keff = ease_out_back(prog(t, s("why") + 0.1, s("why") + 0.4)) * lift
    if keff > 0.03 and t > s("why"):
        D.label(ctx, "no effort", 210, -150, size=28, fg=INK, bg=WHITE, alpha=min(1, keff))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    armframe_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
