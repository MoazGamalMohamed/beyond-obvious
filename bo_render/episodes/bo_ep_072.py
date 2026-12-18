"""BO-072 (Thu Feb 4 2027): a helium balloon leans FORWARD when the car accelerates (buoyancy vs acceleration).

Claim: hit the gas and everything heavy in the car lurches backward. A helium balloon on a string does the
opposite: it leans forward, toward the windshield. Reason: when the car accelerates forward, the denser air
inside is thrown toward the back (the same way everything feels pushed back), so the air piles up and the
pressure is higher at the back and lower at the front. Buoyancy pushes the light balloon from high pressure
toward low pressure, i.e. forward. It is the exact horizontal version of why a helium balloon rises against
gravity. A plumb bob leans backward from vertical by an angle theta with tan(theta) = a/g; the balloon leans
FORWARD by the same angle.
Sources: NASA Glenn Research Center (buoyancy); standard accelerated-frame / relative-density demonstrations.
Cover style: NOODLE in a speeding car, balloon leaning toward the windshield, red arrow at the lean (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-072", hook="WHY A BALLOON LEANS\n*FORWARD* IN A CAR", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Which way did you expect it to go? 👇", cap_y=1330, cta_y=1200,
            next_tease="Britain's coastline has no single length. How?")

SCRIPT = [
    ("noodle", "Floor it, and everything in the car flies backward.", {"id": "claim"}),
    ("pip", "Not the helium balloon. It leans forward, toward the windshield.", {"id": "fact"}),
    ("noodle", "Forward? That's the wrong way!", {"id": "shock"}),
    ("pip", "It's buoyancy. The balloon does the opposite of everything heavy.", {"id": "test"}),
    ("pip", "When you accelerate, the dense air gets thrown to the back of the car.", {"id": "build"}),
    ("noodle", "So the back gets heavier air?", {"id": "ask"}),
    ("pip", "Higher pressure at the back. The light balloon squeezes toward the low pressure up front.", {"id": "slam"}),
    ("noodle", "It floats forward, like it floats up!", {"id": "wow"}),
    ("pip", "Exactly. It leans forward by the same angle a pendulum leans back.", {"id": "why", "caption": "It leans forward: tan theta = a / g."}),
    ("noodle", "Wait. My balloon points where I'm going?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"ag": r"$\tan\theta = \dfrac{a}{g}$"}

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
    return [_wt(("fact", "forward"), s("fact") + 1.3), _wt(("build", "back"), s("build") + 2.2),
            _wt(("slam", "pressure"), s("slam") + 0.6), _wt(("slam", "front"), s("slam") + 2.8),
            _wt(("why", "angle"), s("why") + 2.0), _wt(("wow", "up"), s("wow") + 0.6)]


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
            (s("wow"), 2.0, NX + 40, 1075),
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
    D.vgrad(ctx, (0.10, 0.14, 0.24), (0.18, 0.22, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.14, 0.17, 0.27); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.10, 0.12, 0.20); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 720, 560, -2.4, t, L=95)


# ---- cards -----------------------------------------------------------------------------------------
def _car(ctx, speed_k):
    """A simple side-view car body with wheels; speed_k drives the motion streaks."""
    D.rrect(ctx, -330, -40, 660, 180, 40); D.fill_stroke(ctx, (0.85, 0.30, 0.32), lw=8)
    D.rrect(ctx, -210, -150, 360, 130, 30); D.fill_stroke(ctx, (0.70, 0.90, 0.98), lw=8)   # cabin / windows
    ctx.move_to(-30, -150); ctx.line_to(-30, -20); ctx.set_source_rgb(0.2, 0.3, 0.4); ctx.set_line_width(6); ctx.stroke()
    for wx in (-200, 200):
        ctx.arc(wx, 150, 56, 0, 2 * math.pi); D.fill_stroke(ctx, (0.15, 0.15, 0.2), lw=8)
        ctx.arc(wx, 150, 22, 0, 2 * math.pi); ctx.set_source_rgb(0.5, 0.5, 0.55); ctx.fill()
    for j in range(5):                                                          # speed streaks behind the car
        yy = -120 + 70 * j
        ctx.move_to(-360 - 120 * speed_k, yy); ctx.line_to(-360 - 20, yy)
        ctx.set_source_rgba(1, 1, 1, 0.25 * speed_k); ctx.set_line_width(5); ctx.stroke()


def car_card(ctx, t, tl, a):
    """The car accelerates: a plumb bob leans BACK, the helium balloon leans FORWARD, both by the same angle."""
    if a < 0.03:
        return
    s = tl.s
    kacc = ease(prog(t, s("fact") + 0.2, s("fact") + 1.4))                      # the forward lean grows in
    th = 0.42 * kacc                                                            # lean angle (rad)
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.09, 0.11, 0.18); ctx.fill()
    ctx.save(); ctx.translate(0, 40); _car(ctx, kacc); ctx.restore()
    # anchor points inside the cabin: plumb bob (left) and balloon (right)
    bx, by = 120, -95                                                           # balloon anchor (floor of cabin)
    bl = 150
    bx2, by2 = bx + bl * math.sin(th), by - bl * math.cos(th)                   # balloon floats up-forward
    ctx.move_to(bx, by); ctx.line_to(bx2, by2); ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.translate(bx2, by2); ctx.scale(1, 1.15)
    ctx.arc(0, 0, 46, 0, 2 * math.pi); D.fill_stroke(ctx, (0.95, 0.35, 0.45), lw=6); ctx.restore()
    px, py = -150, -150                                                         # plumb bob hangs from the roof
    pl = 150
    px2, py2 = px - pl * math.sin(th), py + pl * math.cos(th)                   # bob swings down-back
    ctx.move_to(px, py); ctx.line_to(px2, py2); ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(px2, py2, 26, 0, 2 * math.pi); D.fill_stroke(ctx, (0.55, 0.58, 0.68), lw=6)
    if kacc > 0.4:                                                             # the acceleration arrow
        ctx.move_to(-250, 250); ctx.line_to(250, 250); ctx.set_source_rgb(*GOLD); ctx.set_line_width(11); ctx.stroke()
        ctx.move_to(250, 250); ctx.line_to(214, 230); ctx.line_to(214, 270); ctx.close_path(); ctx.fill()
        D.text(ctx, "acceleration", 0, 300, 34, GOLD)
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if kacc > 0.5:
        D.label(ctx, "HEAVY: BACK", -230, -300, size=34, fg=WHITE, bg=(0.45, 0.48, 0.58), alpha=min(1, kacc))
        D.label(ctx, "BALLOON: FORWARD", 215, -300, size=34, fg=INK, bg=YELLOW, alpha=min(1, kacc))
    ctx.restore()


def pressure_card(ctx, t, tl, a):
    """Dense air pools at the back -> higher pressure behind, lower in front -> balloon pushed forward."""
    if a < 0.03:
        return
    s = tl.s
    kd = ease(prog(t, s("build") + 0.3, _wt(("build", "back"), s("build") + 2.0)))
    kp = ease_out_back(prog(t, _wt(("slam", "front"), s("slam") + 2.6), _wt(("slam", "front"), s("slam") + 2.6) + 0.3))
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -340, 880, 680, 40)
    ctx.save(); D.rrect(ctx, -440, -340, 880, 680, 40); ctx.clip()
    ctx.rectangle(-440, -340, 880, 680); ctx.set_source_rgb(0.09, 0.11, 0.18); ctx.fill()
    D.rrect(ctx, -370, -250, 740, 500, 26); D.fill_stroke(ctx, (0.12, 0.15, 0.24), lw=6)   # cabin
    rng = __import__("random").Random(72)
    for _ in range(150):                                                       # air molecules, denser toward the back
        x = rng.uniform(-360, 360); y = rng.uniform(-240, 240)
        pack = (0.5 - x / 720)                                                 # 1 at back (left), 0 at front
        if rng.random() < 0.25 + 0.65 * pack * kd:
            ctx.arc(x, y, 5, 0, 2 * math.pi); ctx.set_source_rgba(0.70, 0.84, 0.98, 0.8); ctx.fill()
    if kd > 0.3:                                                               # pressure labels + gradient
        D.label(ctx, "HIGH P", -250, 0, size=40, fg=WHITE, bg=CORAL, alpha=min(1, kd))
        D.label(ctx, "LOW P", 250, 0, size=40, fg=INK, bg=TEAL, alpha=min(1, kd))
    if kp > 0.05:                                                              # the balloon pushed to low pressure
        bx = lerp(-40, 250, kp)
        ctx.arc(bx, 0, 46, 0, 2 * math.pi); D.fill_stroke(ctx, (0.95, 0.35, 0.45), lw=6)
        ctx.move_to(-130, 150); ctx.line_to(170, 150); ctx.set_source_rgb(*GOLD); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(170, 150); ctx.line_to(138, 132); ctx.line_to(138, 168); ctx.close_path(); ctx.fill()
    ctx.restore()
    D.rrect(ctx, -440, -340, 880, 680, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, "DENSE AIR GOES BACK", 0, -300, size=42, fg=INK, bg=YELLOW, alpha=min(1, kd * 1.3))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    car_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    pressure_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") - 0.1, B.EQ["ag"], cy=560, maxw=430, sub="forward lean = pendulum's backward tilt")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
