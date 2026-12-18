"""BO-084 (Tue Feb 16 2027): why veins look blue when blood is always red.

Claim: your blood is never blue -- the blue is a trick of your skin and light. White light hits the skin;
long-wavelength (red) light penetrates deep and is absorbed by the blood in the vein, while short-wavelength
(blue) light scatters back out from the shallow skin. Over a vein, the light returning to your eye is missing
its red, so the vein looks blue even though the blood inside is dark red. It is a light-transport effect in
skin, not a property of the blood.
Sources: Kienle et al., Applied Optics 35, 1151 (1996); subsurface scattering / skin optics.
Cover style: skin cross-section with a vein; red light soaking in, blue scattering back to the eye (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-084", hook="YOUR BLOOD IS RED.\nSO WHY LOOK *BLUE*?", hook_out=2.0, hook_y=250, bpm=112,
            peak="slam", cta_mark="why", comment="Did you think blood turned blue inside? 👇", cap_y=1330, cta_y=1200,
            next_tease="A wet dog flings itself dry in under a second, and big animals shake slower. Why that speed?")

SCRIPT = [
    ("noodle", "Your veins look blue, but your blood is red. So what gives?", {"id": "claim"}),
    ("pip", "Your blood is never blue. The blue is a trick your skin plays with light.", {"id": "fact"}),
    ("noodle", "The blue isn't even real?", {"id": "shock"}),
    ("pip", "White light hits your skin. Red light soaks in deep; blue scatters back out.", {"id": "test", "caption": "Red soaks in, blue bounces back."}),
    ("pip", "The vein sits below the surface, soaking up the red that reaches it.", {"id": "build"}),
    ("noodle", "So the light coming back is missing its red?", {"id": "ask"}),
    ("pip", "Right. Over the vein your eye gets mostly blue, so the vein looks blue.", {"id": "slam", "caption": "Your eye gets mostly blue."}),
    ("noodle", "The color is made on the way out, not in the vein?", {"id": "wow"}),
    ("pip", "Exactly. The blood stays dark red. The blue is light and skin, not blood.", {"id": "why", "caption": "Blood stays dark red."}),
    ("noodle", "So the blue was never inside my veins at all?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
SKIN1 = (0.92, 0.74, 0.58)
SKIN2 = (0.80, 0.58, 0.44)
BLOOD = (0.52, 0.10, 0.12)                           # true (dark red) venous blood
REDC = (0.95, 0.32, 0.28)
BLUEC = (0.42, 0.62, 0.95)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "blue"), s("test") + 1.4), _wt(("build", "red"), s("build") + 1.2),
            _wt(("slam", "blue"), s("slam") + 1.4), _wt(("why", "red"), s("why") + 1.2)]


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
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _eye(ctx, ex, ey, col):
    ctx.save()
    ctx.scale(1.0, 0.62); ctx.arc(ex, ey / 0.62, 44, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*WHITE); ctx.fill()
    ctx.arc(ex, ey, 17, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
    ctx.arc(ex, ey, 7, 0, 2 * math.pi); ctx.set_source_rgb(0.08, 0.10, 0.14); ctx.fill()


def _ray(ctx, pts, col, w, a):
    ctx.save()
    first = True
    for (x, y) in pts:
        ctx.line_to(x, y) if not first else ctx.move_to(x, y); first = False
    ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def skin_card(ctx, t, tl, a):
    """Skin cross-section + vein: white light enters, red soaks in to the vein, blue scatters back to the eye."""
    if a < 0.03:
        return
    s = tl.s
    surf = -150.0
    vx, vy, vw, vh = 0.0, 110.0, 330.0, 66.0                                    # vein tube (below the surface)
    descend = ease(clamp(prog(t, s("test") + 0.1, s("build") + 0.4), 0, 1))     # red light reaching the vein
    scatter = ease(clamp(prog(t, s("test") + 0.5, s("slam") + 0.2), 0, 1))      # blue scattering back to eye
    seeblue = ease(clamp(prog(t, s("slam") + 0.3, s("slam") + 1.6), 0, 1))      # perceived-blue patch over the vein
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.08, 0.12, 0.20), (0.06, 0.09, 0.15), -360, surf)            # air above skin
    ctx.rectangle(-470, surf, 940, 360 - surf)
    g = __import__("cairo").LinearGradient(0, surf, 0, 360)
    g.add_color_stop_rgb(0, *SKIN1); g.add_color_stop_rgb(1, *SKIN2)
    ctx.set_source(g); ctx.fill()
    # vein (true dark red), with a soft absorbed-red glow where light reaches it
    if descend > 0.2:
        ctx.save(); D.rrect(ctx, vx - vw / 2 - 20, vy - vh / 2 - 16, vw + 40, vh + 32, 40)
        ctx.set_source_rgba(REDC[0], REDC[1], REDC[2], 0.22 * descend); ctx.fill(); ctx.restore()
    D.rrect(ctx, vx - vw / 2, vy - vh / 2, vw, vh, 32); ctx.set_source_rgb(*BLOOD); ctx.fill()
    # eye above the skin
    _eye(ctx, -250, -282, BLUEC if seeblue > 0.4 else (0.2, 0.3, 0.45))
    # incoming white beam from above to the surface
    _ray(ctx, [(10, -244), (vx + 6, surf)], WHITE, 10, 0.9)
    # red component: continues down into the skin to the vein, then is absorbed (stops)
    ry = lerp(surf, vy - vh / 2, descend)
    _ray(ctx, [(vx + 6, surf), (vx + 6, ry)], REDC, 10, 0.95)
    if descend > 0.9:
        ctx.arc(vx + 6, vy - vh / 2, 9, 0, 2 * math.pi); ctx.set_source_rgba(*REDC, 0.9); ctx.fill()
    # blue component: scatters back from the shallow skin up to the eye
    bx = lerp(vx + 6, -250, scatter); by = lerp(surf, -282, scatter)
    _ray(ctx, [(vx + 6, surf), (-120, surf - 40), (bx, by)], BLUEC, 9, 0.9 * scatter)
    # perceived-blue patch on the surface above the vein
    if seeblue > 0.03:
        ctx.save(); D.rrect(ctx, vx - vw / 2, surf - 6, vw, 54, 24)
        ctx.set_source_rgba(BLUEC[0], BLUEC[1], BLUEC[2], 0.5 * seeblue); ctx.fill(); ctx.restore()
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    # vein label
    kv = min(1, prog(t, s("build") + 0.2, s("build") + 0.5))
    if t > s("build") and kv > 0.03:
        D.label(ctx, "VEIN", vx + 210, vy, size=28, fg=WHITE, bg=BLOOD, alpha=kv)
    # ray legends (shown together during test/build)
    kr = min(1, prog(t, _wt(("test", "soaks"), s("test") + 0.9), _wt(("test", "soaks"), s("test") + 0.9) + 0.35))
    kr *= (1 - ease(clamp(prog(t, s("slam") - 0.2, s("slam") + 0.2), 0, 1)))
    if s("test") < t and kr > 0.03:
        D.label(ctx, "RED soaks in deep", 150, 220, size=26, fg=INK, bg=REDC, alpha=kr)
        D.label(ctx, "BLUE scatters back", -210, -200, size=26, fg=INK, bg=BLUEC, alpha=kr)
    # perceived vs true, at the payoff
    kb = min(1, prog(t, _wt(("slam", "blue"), s("slam") + 1.2), _wt(("slam", "blue"), s("slam") + 1.2) + 0.35))
    kb *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))
    if t > s("slam") and kb > 0.03:
        D.label(ctx, "looks blue", 0, -322, size=36, fg=INK, bg=BLUEC, alpha=kb)
    ktr = ease_out_back(prog(t, _wt(("why", "red"), s("why") + 0.8), _wt(("why", "red"), s("why") + 0.8) + 0.3))
    if ktr > 0.03 and t > s("why"):
        D.label(ctx, "really dark red", 0, -322, size=36, fg=WHITE, bg=BLOOD, alpha=min(1, ktr))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    skin_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
