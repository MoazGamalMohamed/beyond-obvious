"""BO-109 (Sat Mar 13 2027): a pressure cooker cooks faster because trapped steam raises water's boiling
point to ~120 C (Clausius-Clapeyron).

Claim: the same stew cooks in roughly half the time (or less) in a pressure cooker.
Reason: in an open pot water can't get hotter than its boiling point (100 C at 1 atm): extra heat only makes
steam. A sealed cooker traps the steam, so pressure rises to about 2 atm absolute (~1 bar / 15 psi above
atmosphere). Higher pressure pushes down on the liquid, so molecules need more energy to escape: the boiling
point rises. Clausius-Clapeyron, ln(P2/P1) = -(L/R)(1/T2 - 1/T1), with L = 40.7 kJ/mol: doubling P gives
T2 = 394 K = 121 C. Cooking reactions speed up steeply with temperature, so food cooks much faster. Same law:
on a high mountain water boils below 100 C and pasta takes longer. Papin's steam digester (1679) was the first.
Sources: CRC Handbook (vapour pressure of water: 2.0 bar at 120.2 C); Atkins' Physical Chemistry (Clausius-Clapeyron).
Cover style: unfinished sentence + highlighted word + red arrow at the cooker (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-109", hook="WHY PRESSURE\nCOOKERS ARE *FAST*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Pressure cooker: magic or science? 👇", cap_y=1330, cta_y=1200,
            next_tease="Your compass doesn't point to the North Pole. So where?")

SCRIPT = [
    ("noodle", "A pressure cooker makes stew in half the time. But it's the same water!", {"id": "claim"}),
    ("pip", "Same water, but hotter. Inside, it boils at about a hundred and twenty degrees, not a hundred.", {"id": "fact"}),
    ("noodle", "Water can get hotter than boiling?", {"id": "shock"}),
    ("pip", "In an open pot, it can't. Once it hits a hundred, the extra heat just makes steam.", {"id": "test"}),
    ("pip", "Lock the lid, and the steam can't escape. The pressure inside climbs to about double.", {"id": "build"}),
    ("noodle", "And that changes the boiling point?", {"id": "ask"}),
    ("pip", "Yes. Press harder on the water, and its molecules need more heat to break free.", {"id": "slam"}),
    ("noodle", "Hotter water, faster food!", {"id": "wow"}),
    ("pip", "The Clausius Clapeyron equation says double the pressure lifts boiling to about a hundred and twenty one degrees.", {"id": "why", "caption": "Clausius-Clapeyron: 2x pressure, boils near 121 C."}),
    ("noodle", "Wait. So on a mountain, my pasta takes longer?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"cc": r"$\ln\dfrac{P_2}{P_1} = -\dfrac{L}{R}\left(\dfrac{1}{T_2}-\dfrac{1}{T_1}\right)$"}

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
    return [_wt(("fact", "hotter"), s("fact") + 1.0), _wt(("test", "steam"), s("test") + 3.6),
            _wt(("build", "double"), s("build") + 4.0), _wt(("slam", "free"), s("slam") + 3.6),
            _wt(("why", "pressure"), s("why") + 3.0)]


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
    D.vgrad(ctx, (0.98, 0.90, 0.84), (1.00, 0.96, 0.92), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.72, 0.62, 0.56); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


STEEL = (0.74, 0.77, 0.82)
WATER = (0.40, 0.66, 0.95)


def _thermo(ctx, x, y, temp, hl=False):
    """Thermometer from 90 to 130 C, reading `temp`."""
    h = 300
    D.rrect(ctx, x - 22, y - h, 44, h, 22); D.fill_stroke(ctx, WHITE, lw=5)
    ctx.arc(x, y + 20, 36, 0, 2 * math.pi); ctx.set_source_rgb(0.90, 0.20, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    f = clamp((temp - 90) / 40, 0, 1)
    ctx.rectangle(x - 10, y - h * f, 20, h * f + 10); ctx.set_source_rgb(0.90, 0.20, 0.25); ctx.fill()
    for v in (100, 120):
        yy = y - h * (v - 90) / 40
        ctx.move_to(x + 22, yy); ctx.line_to(x + 40, yy); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        D.text(ctx, f"{v}", x + 75, yy + 12, 30, INK)
    D.label(ctx, f"{temp:.0f} °C", x, y + 95, size=38, fg=WHITE if hl else INK, bg=CORAL if hl else WHITE)


def _pot(ctx, x, y, lid, t, steam_k, bubble_k):
    D.rrect(ctx, x - 170, y - 160, 340, 200, 30); D.fill_stroke(ctx, STEEL, lw=7)
    ctx.rectangle(x - 158, y - 120, 316, 150); ctx.set_source_rgb(*WATER); ctx.fill()
    rng = __import__("random").Random(9)
    for j in range(10):
        ph = (t * 1.3 + rng.random()) % 1.0
        ctx.arc(x - 140 + 280 * rng.random(), lerp(y + 20, y - 115, ph), 6 + 6 * ph, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.8 * bubble_k); ctx.fill()
    ctx.move_to(x - 210, y - 120); ctx.line_to(x - 170, y - 120); ctx.move_to(x + 170, y - 120); ctx.line_to(x + 210, y - 120)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    if lid:
        D.rrect(ctx, x - 185, y - 190, 370, 40, 16); D.fill_stroke(ctx, (0.55, 0.58, 0.64), lw=7)
        D.rrect(ctx, x - 20, y - 230, 40, 44, 10); D.fill_stroke(ctx, INK, lw=4)
        ctx.rectangle(x - 205, y - 190, 20, 60); ctx.rectangle(x + 185, y - 190, 20, 60); ctx.set_source_rgb(*INK); ctx.fill()
    else:
        for j in range(4):
            ph = (t * 0.8 + j / 4) % 1.0
            xx = x - 90 + 60 * j + 20 * math.sin(t * 2 + j)
            ctx.arc(xx, y - 170 - 160 * ph, 18 + 22 * ph, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75 * (1 - ph) * steam_k); ctx.fill()


def open_card(ctx, t, tl, a):
    """Open pot: thermometer pinned at 100 C, heat leaves as steam."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _pot(ctx, -110, 160, False, t, 1.0, 1.0)
    _thermo(ctx, 300, 140, 100)
    D.label(ctx, "OPEN POT: STUCK AT 100 °C", 0, -300, size=38, fg=INK, bg=YELLOW)
    if t >= s("test"):
        D.label(ctx, "extra heat just makes steam", -110, -120, size=34, fg=WHITE, bg=TEAL, alpha=ease(prog(t, s("test") + 2.5, s("test") + 3.0)))
    ctx.restore()


def cooker_card(ctx, t, tl, a, first=False):
    """Lid locked: pressure gauge climbs to ~2 atm, thermometer climbs to ~120 C."""
    if a < 0.03:
        return
    s = tl.s
    if first:                                                                 # the claim/fact preview
        kp = ease(prog(t, _wt(("fact", "hotter"), s("fact") + 1.0), _wt(("fact", "hotter"), s("fact") + 1.0) + 1.5))
    else:
        kp = ease(prog(t, s("build") + 1.2, _wt(("build", "double"), s("build") + 4.0)))
    kt = kp if first else ease(prog(t, s("slam") + 0.6, _wt(("slam", "free"), s("slam") + 3.6)))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _pot(ctx, -110, 180, True, t, 0.0, 0.6)
    gx, gy = -110, -120                                                       # pressure gauge on the lid
    ctx.arc(gx, gy, 80, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=6)
    for j, lab in enumerate(("1", "2")):
        aa = math.pi * (1.15 + 0.7 * j)
        D.text(ctx, lab, gx + 55 * math.cos(aa), gy + 55 * math.sin(aa) + 10, 28, INK)
    na = math.pi * (1.15 + 0.7 * kp)
    ctx.move_to(gx, gy); ctx.line_to(gx + 62 * math.cos(na), gy + 62 * math.sin(na)); ctx.set_source_rgb(0.90, 0.20, 0.25); ctx.set_line_width(7); ctx.stroke()
    D.text(ctx, "atm", gx, gy + 50, 26, INK)
    _thermo(ctx, 300, 140, lerp(100, 120, kt), hl=kt > 0.5)
    D.label(ctx, "LID LOCKED: STEAM TRAPPED", 0, -310, size=38, fg=WHITE, bg=CORAL)
    ctx.restore()


def escape_card(ctx, t, tl, a):
    """Surface of the water: higher pressure pushes down, so molecules need more energy to leave."""
    if a < 0.03:
        return
    s = tl.s
    kp = ease(prog(t, s("slam") + 0.5, s("slam") + 1.5))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.rectangle(-400, 40, 800, 280); ctx.set_source_rgb(*WATER); ctx.fill()
    rng = __import__("random").Random(19)
    for j in range(26):
        x = rng.uniform(-370, 370); y = rng.uniform(70, 300)
        ctx.arc(x + 6 * math.sin(t * 6 + j), y, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.93, 1.0); ctx.fill()
    for j in range(7):                                                        # pressure pushing down
        x = -330 + 110 * j
        ctx.move_to(x, -200); ctx.line_to(x, -30 + 10 * math.sin(t * 4 + j))
        ctx.set_source_rgba(0.90, 0.25, 0.30, kp); ctx.set_line_width(9); ctx.stroke()
        ctx.move_to(x - 16, -50); ctx.line_to(x, -22); ctx.line_to(x + 16, -50); ctx.stroke()
    ph = (t * 0.9) % 1.0                                                      # one molecule tries to leave, bounces back
    yy = 60 - 120 * math.sin(math.pi * ph) * (1 - 0.6 * kp)
    ctx.arc(40, yy, 16, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.95, 0.6); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    D.label(ctx, "MORE PRESSURE", 0, -290, size=40, fg=WHITE, bg=CORAL, alpha=kp)
    D.label(ctx, "needs more heat to escape", 0, 290, size=34, fg=INK, bg=YELLOW, alpha=kp)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    cooker_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))), first=True)
    open_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    cooker_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    escape_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") - 0.1, B.EQ["cc"], cy=560, maxw=640, sub="2x pressure: water boils near 121 °C")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
