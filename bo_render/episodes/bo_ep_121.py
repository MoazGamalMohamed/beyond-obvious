"""BO-121 (Thu Mar 25 2027): why planes leave white trails, and sometimes none (contrails).

Claim: the white line behind a jet is a cloud the plane makes; on some days it vanishes in seconds, on others
it stretches across the sky for an hour.
Reason: jet exhaust is hot and full of water vapour (burning fuel makes water). At cruise height the air is
around -40 C or colder, so the vapour condenses and freezes into ice crystals almost instantly: a condensation
trail (contrail). In dry air the crystals sublimate away within seconds -> short or no trail; in humid air
(ice-supersaturated) they survive, linger and spread into cirrus-like sheets.
Sources: NASA Earth Observatory, "Contrails"; Schumann, Meteorol. Z. 5, 4 (1996), the Schmidt-Appleman criterion.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-121", hook="WHY SOME PLANES LEAVE\n*NO* WHITE TRAIL", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Trails or no trails over your house? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why do your fingers get pins and needles?")

SCRIPT = [
    ("noodle", "Two planes, same sky. One draws a long white line, the other draws nothing.", {"id": "claim"}),
    ("pip", "That white line is a cloud. The plane is making it.", {"id": "fact"}),
    ("noodle", "Planes make clouds? On purpose?", {"id": "shock"}),
    ("pip", "Not on purpose. Look at the trail behind each engine. It's not smoke, it's ice.", {"id": "test"}),
    ("pip", "Burning jet fuel makes hot, wet exhaust. Up there the air is forty below zero.", {"id": "build"}),
    ("noodle", "So the water freezes?", {"id": "ask"}),
    ("pip", "Instantly, into tiny ice crystals. In dry air they vanish in seconds. In humid air they stay and spread.", {"id": "slam"}),
    ("noodle", "So the trail is a weather report in the sky!", {"id": "wow"}),
    ("pip", "Exactly. They're called contrails, short for condensation trails.", {"id": "why", "caption": "Contrails: condensation trails."}),
    ("noodle", "Wait. So can a contrail turn into a real cloud?", {"id": "loop"}),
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
    return [_wt(("claim", "nothing"), s("claim") + 3.5), _wt(("test", "ice"), s("test") + 3.8),
            _wt(("build", "forty"), s("build") + 3.6), _wt(("slam", "dry"), s("slam") + 2.4),
            _wt(("why", "contrails"), s("why") + 1.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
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
    D.vgrad(ctx, (0.62, 0.80, 0.99), (0.88, 0.94, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.80, 0.90, 0.98); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.55, 0.70, 0.45); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


SKY0, SKY1 = (0.35, 0.60, 0.95), (0.62, 0.80, 0.99)


def _sky(ctx):
    D.vgrad(ctx, SKY0, SKY1, -360, 360, -440, 440)


def _plane(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-90, -16, 80, -18, 105, -4); ctx.curve_to(112, 0, 112, 6, 100, 10)
    ctx.line_to(-80, 12); ctx.close_path(); D.fill_stroke(ctx, (0.97, 0.97, 1.0), lw=5)
    ctx.move_to(10, 0); ctx.line_to(-30, 48); ctx.line_to(-55, 48); ctx.line_to(-20, 2); ctx.close_path(); D.fill_stroke(ctx, (0.85, 0.88, 0.95), lw=5)
    ctx.move_to(-70, -4); ctx.line_to(-95, -40); ctx.line_to(-108, -40); ctx.line_to(-92, 0); ctx.close_path(); D.fill_stroke(ctx, (0.85, 0.88, 0.95), lw=5)
    ctx.restore()


def _trail(ctx, x_tail, y, length, life, now_x, puff=1.0):
    """Trail from x_tail back to the left; segments older than `life` px fade (dry) or spread (humid)."""
    n = 40
    for j in range(n):
        u = j / n
        x = x_tail - u * length
        age = (now_x - x)
        if life is not None:
            al = clamp(1 - age / life, 0, 1)
            w = 14
        else:
            al = 0.9
            w = 14 + puff * 0.06 * age
        if al <= 0.01:
            continue
        ctx.arc(x, y, w, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75 * al); ctx.fill()


def sky_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _panel(ctx, a); _clip(ctx); _sky(ctx)
    px = -380 + ((t * 120) % 900)
    # top plane: humid layer (long trail)  /  bottom plane: dry layer (no trail)
    _trail(ctx, px - 95, -150, px + 440, None, px, puff=0.5)
    _plane(ctx, px, -150, 0.9)
    _trail(ctx, px - 95, 130, min(px + 440, 160), 150, px)
    _plane(ctx, px, 130, 0.9)
    ctx.restore()
    D.label(ctx, "HUMID AIR", -300, -300, size=34, fg=INK, bg=WHITE)
    D.label(ctx, "DRY AIR", -300, 40, size=34, fg=INK, bg=WHITE)
    if t > _wt(("test", "ice"), s("test") + 3.8) and t < s("build"):
        D.label(ctx, "IT'S ICE, NOT SMOKE", 0, 300, size=40, fg=WHITE, bg=TEAL)
    ctx.restore()


def ice_card(ctx, t, tl, a):
    """Engine close-up: hot wet exhaust -> -40 C air -> ice crystals; then dry vs humid fate."""
    if a < 0.03:
        return
    s = tl.s
    tf = _wt(("build", "forty"), s("build") + 3.6)
    td = _wt(("slam", "dry"), s("slam") + 2.4)
    _panel(ctx, a); _clip(ctx); _sky(ctx)
    # engine nacelle on the left
    D.rrect(ctx, -420, -230, 200, 110, 50); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=6)
    ctx.arc(-220, -175, 42, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.25, 0.30); ctx.fill()
    for j in range(14):                       # exhaust puffs moving right
        u = ((t * 0.9 + j / 14) % 1.0)
        x = -200 + u * 600; y = -175 + math.sin(j * 1.7) * 30 * u
        frozen = x > -60 and t > tf
        if frozen:
            r = 9
            ctx.save(); ctx.translate(x, y); ctx.rotate(j)
            for k in range(3):
                ctx.rotate(math.pi / 3); ctx.move_to(-r, 0); ctx.line_to(r, 0)
            ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(3.5); ctx.stroke(); ctx.restore()
        else:
            ctx.arc(x, y, 16 + 10 * u, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.85, 0.70, 0.55 * (1 - u)); ctx.fill()
    ctx.restore()
    D.label(ctx, "HOT + WET EXHAUST", -170, -300, size=32, fg=INK, bg=(1.0, 0.85, 0.70))
    if t > tf:
        D.label(ctx, "AIR: -40 °C", 240, -300, size=34, fg=WHITE, bg=(0.20, 0.45, 0.95))
        D.label(ctx, "ICE CRYSTALS", 220, -70, size=32, fg=INK, bg=WHITE)
    if t > td:
        k = ease(prog(t, td, td + 0.4))
        D.rrect(ctx, -400, 20, 370, 260, 24); D.fill_stroke(ctx, (0.98, 0.93, 0.85), lw=5, alpha=k)
        D.rrect(ctx, 30, 20, 370, 260, 24); D.fill_stroke(ctx, (0.88, 0.94, 1.0), lw=5, alpha=k)
        D.text(ctx, "DRY AIR", -215, 80, 34, color=INK, alpha=k)
        D.text(ctx, "GONE IN SECONDS", -215, 200, 30, color=CORAL, alpha=k)
        D.text(ctx, "HUMID AIR", 215, 80, 34, color=INK, alpha=k)
        D.text(ctx, "STAYS + SPREADS", 215, 200, 30, color=TEAL, alpha=k)
        ctx.arc(215, 140, 22, 0, 2 * math.pi); ctx.arc(250, 132, 18, 0, 2 * math.pi); ctx.arc(180, 134, 16, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, k); ctx.fill()
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    _panel(ctx, a); _clip(ctx); _sky(ctx)
    px = 150 + 40 * math.sin(t)
    _trail(ctx, px - 95, 20, px + 440, None, px, puff=0.5); _plane(ctx, px, 20, 1.0)
    ctx.restore()
    D.label(ctx, "CONTRAIL", 0, -250, size=56, fg=WHITE, bg=INK)
    D.label(ctx, "= CONDENSATION TRAIL", 0, -170, size=36, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    sky_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    ice_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
