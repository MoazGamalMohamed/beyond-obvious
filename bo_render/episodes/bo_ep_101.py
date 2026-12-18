"""BO-101 (Fri Mar 5 2027): a riderless bicycle stays up and steers itself (bicycle self-stability).

Claim: give an empty bike a push and it rolls on without falling, even correcting its own wobbles.
Unusual part: it is NOT mainly the gyroscopic effect of the spinning wheels. Kooijman et al. (Science 2011)
built a "two-mass-skate" bicycle with counter-spinning wheels (gyro effect cancelled) and no trail, and it was
still self-stable above a certain speed.
Reason: when a moving bike starts to lean, its geometry and mass distribution make the front wheel steer into
the lean. Steering into the lean swings the wheels back under the centre of mass, so the bike catches itself
and rights up (the same move a rider makes without thinking). That is bicycle self-stability.
Sources: J. D. G. Kooijman, J. P. Meijaard, J. M. Papadopoulos, A. Ruina, A. L. Schwab, Science 332, 339 (2011).
Cover style: unfinished sentence with the highlighted word + red arrow at the riderless bike (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-101", hook="WHY A BIKE WITH\n*NO RIDER* STAYS UP", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Why doesn't a moving bike tip over? 👇", cap_y=1330, cta_y=1200,
            next_tease="A bruise goes purple, green, then yellow. Why?")

SCRIPT = [
    ("noodle", "Push a bike with nobody on it, and it rolls along without falling over.", {"id": "claim"}),
    ("pip", "It even steers itself to stay up. And it's not the spinning wheels.", {"id": "fact"}),
    ("noodle", "Not the wheels? Everyone says it's the wheels!", {"id": "shock"}),
    ("pip", "Scientists built a bike that cancels the wheels' spin effect. It still balanced.", {"id": "test"}),
    ("pip", "Watch. When a moving bike starts to lean, its front wheel turns into the lean.", {"id": "build"}),
    ("noodle", "It steers toward the fall?", {"id": "ask"}),
    ("pip", "Yes. Steering into the lean swings the wheels back under the bike, and it catches itself.", {"id": "slam"}),
    ("noodle", "The bike balances itself, like a tiny invisible rider!", {"id": "wow"}),
    ("pip", "It's called self stability. It comes from the steering geometry and where the weight sits.", {"id": "why", "caption": "Self-stability: steering geometry + weight placement."}),
    ("noodle", "Wait. So why does the bike even need me?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "steers"), s("fact") + 0.6), _wt(("test", "balanced"), s("test") + 3.4),
            _wt(("build", "lean"), s("build") + 2.6), _wt(("slam", "catches"), s("slam") + 3.6),
            _wt(("why", "geometry"), s("why") + 2.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.26, 540, 560),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 1.3, 540, 600),
            (s("why"), 1.24, 540, 560),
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
    D.vgrad(ctx, (0.66, 0.84, 0.97), (0.90, 0.96, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.78, 0.90, 0.80); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.55, 0.58, 0.64); ctx.fill()   # road


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 700, 600, -2.4, t, L=95)


# ---- the bike ---------------------------------------------------------------------------------------
FRAME = (0.20, 0.55, 0.92)


def _wheel(ctx, x, y, r, rot, ghost=False):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    for j in range(6):
        a = rot + j * math.pi / 3
        ctx.move_to(x, y); ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
        ctx.set_source_rgba(0.35, 0.38, 0.48, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(x, y, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()


def _bike_side(ctx, rot, wob, cancel=False):
    """Side view of a riderless bike: two wheels, diamond frame, fork, bars, seat."""
    r = 105; rx, fx, wy = -175, 175, 0
    ctx.save(); ctx.rotate(wob)
    _wheel(ctx, rx, wy, r, rot); _wheel(ctx, fx, wy, r, rot)
    if cancel:                                                                 # counter-spinning wheels
        for xx in (rx, fx):
            ctx.arc(xx, wy - 0, 52, 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.40, 0.45, 0.85); ctx.fill()
            for j in range(3):
                a = -2 * rot + j * 2 * math.pi / 3
                ctx.move_to(xx, wy); ctx.line_to(xx + 52 * math.cos(a), wy + 52 * math.sin(a))
                ctx.set_source_rgb(*WHITE); ctx.set_line_width(4); ctx.stroke()
    bb = (-20, 10); st = (-60, -125); ht = (135, -120)
    ctx.set_line_cap(1); ctx.set_line_join(1)
    ctx.move_to(rx, wy); ctx.line_to(*bb); ctx.line_to(*st); ctx.close_path()
    ctx.move_to(*st); ctx.line_to(*ht); ctx.line_to(*bb)
    ctx.move_to(*ht); ctx.line_to(fx, wy)
    ctx.set_source_rgb(*FRAME); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(ht[0], ht[1]); ctx.line_to(ht[0] - 15, ht[1] - 45); ctx.line_to(ht[0] + 40, ht[1] - 55)
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    D.rrect(ctx, st[0] - 50, st[1] - 30, 90, 22, 10); D.fill_stroke(ctx, (0.25, 0.25, 0.3), lw=4)
    ctx.restore()


def roll_card(ctx, t, tl, a):
    """The empty bike rolls along on its own; on 'test' the gyro-cancelled bike rolls just the same."""
    if a < 0.03:
        return
    s = tl.s
    cancel = s("test") + 0.2 <= t < s("build")
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.93, 0.97, 1.00), lw=8)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, 140, 880, 300); ctx.set_source_rgb(0.62, 0.65, 0.70); ctx.fill()
    off = (t * 260) % 160
    for j in range(8):                                                         # road dashes scroll past
        x = -520 + 160 * j - off
        ctx.rectangle(x, 230, 80, 12); ctx.set_source_rgb(*WHITE); ctx.fill()
    ctx.save(); ctx.translate(0, 35)
    _bike_side(ctx, t * 2.5, 0.0, cancel)
    ctx.restore()
    ctx.restore()
    D.label(ctx, "NOBODY ON IT", 0, -300, size=40, fg=INK, bg=YELLOW)
    if cancel:
        D.label(ctx, "WHEEL SPIN CANCELLED: STILL UP", 0, 300, size=36, fg=WHITE, bg=CORAL,
                alpha=ease(prog(t, s("test") + 0.2, s("test") + 0.6)))
    ctx.restore()


def _nudge(u, amp):
    if u <= 0:
        return 0.0
    return amp * ease(u / 0.8) if u < 0.8 else amp * math.exp(-(u - 0.8) / 1.6) * math.cos(1.7 * (u - 0.8))


def _lean(t, tl):
    """Lean angle (rad): a nudge tips it, the front wheel steers into the lean, the lean dies away.
    A second nudge (opposite side) on the slam line shows the catch again."""
    s = tl.s
    lean = _nudge(t - (s("build") + 0.6), -0.42) + _nudge(t - (s("slam") + 0.2), 0.42)
    steer = 0.9 * lean
    return lean, steer


def rear_card(ctx, t, tl, a):
    """Seen from behind: the bike leans, its front wheel turns into the lean, the wheels swing back under it."""
    if a < 0.03:
        return
    s = tl.s
    lean, steer = _lean(t, tl)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.93, 0.97, 1.00), lw=8)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, 180, 880, 300); ctx.set_source_rgb(0.62, 0.65, 0.70); ctx.fill()
    ctx.move_to(0, 180); ctx.line_to(0, 360); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6)
    ctx.set_dash([22, 18]); ctx.stroke(); ctx.set_dash([])
    # contact point at the road; the bike tilts about it
    ctx.save(); ctx.translate(0, 200); ctx.rotate(lean)
    ctx.move_to(0, 0); ctx.line_to(0, -330); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()  # rear tyre (edge-on)
    ctx.move_to(0, -200); ctx.line_to(0, -330); ctx.set_source_rgb(*FRAME); ctx.set_line_width(18); ctx.stroke()
    D.rrect(ctx, -45, -360, 90, 26, 10); D.fill_stroke(ctx, (0.25, 0.25, 0.3), lw=4)    # seat
    # handlebar + front wheel seen past the seat: wheel shows as an ellipse that opens when it steers
    ctx.save(); ctx.translate(0, -150)
    ew = 14 + 120 * abs(math.sin(steer))
    ctx.save(); ctx.scale(1, 1); ctx.translate(-math.copysign(1, steer or 1) * 0 , 0)
    ctx.save(); ctx.scale(max(ew, 1) / 150, 1)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.20, 0.20, 0.26, 0.55); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
    ctx.restore()
    bw = 130 * math.cos(steer)
    ctx.move_to(-bw, -300 + 30 * math.sin(steer)); ctx.line_to(bw, -300 - 30 * math.sin(steer))
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    ctx.restore()
    tl_ = _wt(("build", "lean"), s("build") + 2.6)
    if abs(lean) > 0.08:
        side = "LEFT" if lean < 0 else "RIGHT"
        D.label(ctx, f"LEANS {side}", -220, -300, size=38, fg=WHITE, bg=CORAL)
        if t > tl_:
            D.label(ctx, f"STEERS {side}", 220, -300, size=38, fg=INK, bg=YELLOW)
    if t > _wt(("slam", "catches"), s("slam") + 3.6):
        D.label(ctx, "CATCHES ITSELF", 0, 300, size=42, fg=WHITE, bg=TEAL,
                alpha=ease(prog(t, _wt(("slam", "catches"), s("slam") + 3.6), _wt(("slam", "catches"), s("slam") + 3.6) + 0.3)))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    roll_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    rear_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    roll_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
