"""BO-074 (Sat Feb 6 2027): a hard-boiled egg spins like a top; a raw one won't (the spinning-egg test).

Claim: spin a hard-boiled egg on a table and it whirls fast and steady. Spin a raw egg the same way and it
barely turns, wobbles, and quits. Same shell, same shape -- the difference is entirely inside. A boiled egg
is solid, so the whole thing turns together as one rigid body. A raw egg is liquid inside: when you spin the
shell, viscosity only slowly drags the fluid along, so much of your effort goes into the fluid and the egg
spins sluggishly. The clean test: spin each egg, briefly pinch it to a stop with a finger, and let go at once.
The boiled egg stays dead still. The raw egg starts turning again -- the liquid inside kept its angular
momentum through the pinch and re-drives the shell. So you can tell a boiled egg from a raw one without
cracking either shell.
Sources: H. K. Moffatt & Y. Shimomura, "Spinning eggs -- a paradox resolved," Nature 416, 385 (2002);
classic kitchen demonstration of fluid vs rigid-body rotation.
Cover style: NOODLE spinning two eggs on a table, one a blur (boiled), one wobbling (raw), red arrow (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-074", hook="ONE EGG SPINS.\nTHE OTHER *WON'T*.", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Which egg is cooked -- spin to find out 👇", cap_y=1330, cta_y=1200,
            next_tease="Every boat leaves the same V-shaped wake. Why always that angle?")

SCRIPT = [
    ("noodle", "Spin a hard-boiled egg and it whirls like a top.", {"id": "claim"}),
    ("pip", "Spin a raw one the same way and it barely turns. It wobbles and quits.", {"id": "fact"}),
    ("noodle", "Same shell, same shape. Why would cooking change how it spins?", {"id": "shock"}),
    ("pip", "A boiled egg is solid. The whole thing turns together as one rigid body.", {"id": "test", "caption": "Boiled = solid, turns as one."}),
    ("pip", "A raw egg is liquid inside. The shell spins, but the fluid lags and drags it back.", {"id": "build"}),
    ("noodle", "Okay. But here is the real trick.", {"id": "ask"}),
    ("pip", "Spin both, stop them with a finger, and let go. The boiled egg stays still.", {"id": "slam", "caption": "Pinch, then let go."}),
    ("noodle", "And the raw one starts turning again?", {"id": "wow"}),
    ("pip", "The liquid kept spinning. Its angular momentum re-drives the shell. That is the test.", {"id": "why"}),
    ("noodle", "So I can tell them apart without cracking a shell?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}

SHELL = (0.95, 0.92, 0.85)                       # egg-shell white
EWHITE = (0.99, 0.97, 0.89)                      # cooked albumen (solid)
LIQ = (0.99, 0.93, 0.70)                         # raw liquid interior
YOLK = (0.98, 0.78, 0.22)                        # yolk


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "solid"), s("test") + 1.0), _wt(("build", "fluid"), s("build") + 1.4),
            _wt(("slam", "stop"), s("slam") + 0.6), _wt(("slam", "stays"), s("slam") + 2.4),
            _wt(("why", "momentum"), s("why") + 1.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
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
        B.red_arrow(ctx, 720, 560, -2.3, t, L=95)


# ---- egg geometry & spin ---------------------------------------------------------------------------
def _egg_path(ctx, cx, cy, rx, ry, taper=0.16, n=60):
    """Trace an egg outline (narrower at the top) centred on (cx, cy)."""
    for i in range(n + 1):
        ang = 2 * math.pi * i / n
        ey = -math.cos(ang)                                                    # -1 top .. +1 bottom
        wx = rx * (1.0 + taper * ey)                                           # top narrower, base wider
        x, y = cx + wx * math.sin(ang), cy + ry * ey
        ctx.line_to(x, y) if i else ctx.move_to(x, y)
    ctx.close_path()


def _spin_marks(ctx, cx, cy, rx, ry, theta, col, n=3, lw=13):
    """Three meridians painted on a spinning body; each is visible only on the front-facing half."""
    for k in range(n):
        ph = theta + k * 2.0 * math.pi / n
        c = math.cos(ph)
        if c <= 0.06:
            continue
        x = cx + rx * 0.74 * math.sin(ph)
        h = ry * 0.80 * (0.45 + 0.55 * c)
        ctx.move_to(x, cy - h); ctx.line_to(x, cy + h)
        r, g, b = col
        ctx.set_source_rgba(r, g, b, 0.30 + 0.60 * c); ctx.set_line_width(lw * (0.5 + 0.5 * c)); ctx.stroke()


def _spokes(ctx, cx, cy, rr, theta, col, n=6, lw=7):
    """Radial spokes rotating rigidly at angle theta -- shows the interior turning as one body."""
    for k in range(n):
        ph = theta + 2.0 * math.pi * k / n
        ctx.move_to(cx, cy); ctx.line_to(cx + rr * math.cos(ph), cy + rr * math.sin(ph))
    ctx.set_source_rgba(*col, 0.55); ctx.set_line_width(lw); ctx.stroke()


# ---- the lab-bench card ----------------------------------------------------------------------------
def egg_card(ctx, t, tl, a):
    """Two eggs spun side by side: boiled (rigid) and raw (fluid). A cutaway reveals why, then the pinch test."""
    if a < 0.03:
        return
    s = tl.s
    tap, rel = s("slam") + 0.6, s("slam") + 1.5                                 # pinch window
    RB, RR = 3.1, 1.45                                                          # boiled / raw spin rates (rad/s)
    cut = ease(clamp(prog(t, s("test"), s("test") + 0.5), 0, 1))                # cutaway reveal

    def th_boiled(tt):                                                          # rigid: stops at the pinch, stays stopped
        return RB * min(tt, tap)

    def th_raw_shell(tt):                                                       # shell: stops at the pinch, then resumes
        if tt < tap:
            return RR * tt
        if tt < rel:
            return RR * tap
        return RR * tap + RR * (tt - rel)

    def th_raw_fluid(tt):                                                       # liquid: never stops (keeps its momentum)
        return RR * tt

    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgb(0.16, 0.26, 0.34); ctx.fill()
    ctx.rectangle(-470, 250, 940, 120); ctx.set_source_rgb(0.11, 0.19, 0.26); ctx.fill()        # table ledge
    for sgn, lab, raw in ((-1, "BOILED", False), (1, "RAW", True)):
        cx, cy, rx, ry = sgn * 225, -5, 118, 168
        wob = (6.0 * math.sin(th_raw_fluid(t) * 2.3) if (raw and t < tap) else 0.0)              # raw egg wobble
        cx += wob
        ctx.save()
        _egg_path(ctx, cx, cy, rx, ry); ctx.set_source_rgb(*SHELL); ctx.fill()                   # shell
        if cut > 0.03:                                                                           # cutaway interior
            ctx.save(); _egg_path(ctx, cx, cy, rx, ry); ctx.clip()
            rr = ry * 0.74 * cut
            if raw:
                ctx.arc(cx, cy, rr, 0, 2 * math.pi); ctx.set_source_rgb(*LIQ); ctx.fill()        # liquid white
                yx = cx + 26 * math.sin(th_raw_fluid(t) * 1.7)                                   # yolk sloshes & lags
                yy = cy + 14 * math.cos(th_raw_fluid(t) * 1.3)
                _spokes(ctx, cx, cy, rr * 0.9, th_raw_fluid(t), (0.80, 0.55, 0.10))              # fluid turns slowly
                ctx.arc(yx, yy, 40 * cut, 0, 2 * math.pi); ctx.set_source_rgb(*YOLK); ctx.fill()
            else:
                ctx.arc(cx, cy, rr, 0, 2 * math.pi); ctx.set_source_rgb(*EWHITE); ctx.fill()     # solid white
                _spokes(ctx, cx, cy, rr * 0.9, th_boiled(t), (0.70, 0.52, 0.12))                 # rigid spokes
                ctx.arc(cx, cy, 40 * cut, 0, 2 * math.pi); ctx.set_source_rgb(*YOLK); ctx.fill() # centred yolk
            ctx.restore()
        _spin_marks(ctx, cx, cy, rx, ry, th_raw_shell(t) if raw else th_boiled(t),
                    (0.86, 0.42, 0.30) if raw else (0.20, 0.55, 0.78))                            # shell meridians
        _egg_path(ctx, cx, cy, rx, ry); ctx.set_source_rgb(*WHITE); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
        D.label(ctx, lab, cx, -300, size=38, fg=INK, bg=(YELLOW if not raw else CORAL), alpha=min(1, a))
        if t > rel + 0.1:                                                                         # verdict after the pinch
            tag = "SPINS AGAIN" if raw else "STAYS STILL"
            kk = min(1, prog(t, rel + 0.1, rel + 0.5))
            D.label(ctx, tag, cx, 232, size=34, fg=INK, bg=(CORAL if raw else TEAL), alpha=kk)
    # the pinching finger
    if tap - 0.25 < t < rel + 0.35:
        dip = ease(clamp(prog(t, tap - 0.25, tap), 0, 1)) * (1 - ease(clamp(prog(t, rel, rel + 0.35), 0, 1)))
        for sgn in (-1, 1):
            fx, fy = sgn * 225, -250 + 90 * dip
            D.rrect(ctx, fx - 24, fy - 150, 48, 150, 24); ctx.set_source_rgb(0.98, 0.84, 0.70); ctx.fill()
            D.rrect(ctx, fx - 24, fy - 150, 48, 150, 24); ctx.set_source_rgb(0.85, 0.66, 0.52); ctx.set_line_width(4); ctx.stroke()
    # mechanism labels
    kb = min(1, prog(t, s("build") + 1.6, s("build") + 2.0))
    if s("build") + 1.4 < t < s("ask") and kb > 0.03:
        D.label(ctx, "FLUID LAGS", 225, 300, size=34, fg=INK, bg=CORAL, alpha=kb)
        D.label(ctx, "RIGID BODY", -225, 300, size=34, fg=INK, bg=TEAL, alpha=kb)
    kp = ease_out_back(prog(t, s("why") + 1.4, s("why") + 1.75))
    if kp > 0.03 and t > s("why"):
        D.label(ctx, "ANGULAR MOMENTUM", 0, 318, size=42, fg=INK, bg=GOLD, alpha=min(1, kp))
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore(); ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    egg_card(ctx, t, tl, ease_out_back(prog(t, s("claim") + 0.3, s("claim") + 0.7)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
