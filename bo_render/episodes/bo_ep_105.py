"""BO-105 (Tue Mar 9 2027): goosebumps from cold and from music are the same leftover fur reflex (piloerection).

Claim: a cold wind and a spine-tingling song both raise goosebumps.
Reason: each hair follicle has a tiny smooth muscle, the arrector pili. The sympathetic ("fight or flight")
nervous system contracts it when you're cold, scared or emotionally thrilled; the hair stands up and the skin
around it bunches into a bump. In furry mammals this fluffs the coat to trap insulating air or to look bigger
to a threat (a cat's bristling tail). Humans kept the reflex but lost the thick fur, so it does almost nothing
for us: a vestigial reflex. Music "chills" (frisson) come from emotional arousal driving the same sympathetic
response (Salimpoor et al., Nat. Neurosci. 14, 257 (2011): dopamine release at peak emotion during music).
Sources: Shwartz et al., Cell 182, 578 (2020) (arrector pili + sympathetic nerves); Salimpoor et al. (2011).
Cover style: unfinished sentence + highlighted word + red arrow at the goosebumps (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-105", hook="WHY SONGS GIVE YOU\n*GOOSEBUMPS*", hook_out=2.0, hook_y=250, bpm=104, peak="slam",
            cta_mark="why", comment="What song gives you goosebumps? 👇", cap_y=1330, cta_y=1200,
            next_tease="How does water climb a 100-meter tree with no pump?")

SCRIPT = [
    ("noodle", "Cold wind, or a really great song, and my arms get goosebumps. The same bumps!", {"id": "claim"}),
    ("pip", "Same reflex. Tiny muscles yank each hair straight up.", {"id": "fact"}),
    ("noodle", "There are muscles on my hairs?", {"id": "shock"}),
    ("pip", "One for every hair. Your nerves fire them when you're cold, scared or thrilled.", {"id": "test"}),
    ("pip", "On a furry animal, that fluffs up the coat to trap warm air, or to look bigger.", {"id": "build"}),
    ("noodle", "But I don't have fur!", {"id": "ask"}),
    ("pip", "Exactly. You kept the reflex, but lost the fur. So all you get is bumps.", {"id": "slam"}),
    ("noodle", "My goosebumps are fur that isn't there!", {"id": "wow"}),
    ("pip", "It's called piloerection. A thrilling song sets off the same alarm, so the bumps rise too.", {"id": "why", "caption": "Piloerection: the fur-fluffing reflex."}),
    ("noodle", "Wait. So my favorite song makes me fluff up like a cat?", {"id": "loop"}),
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
    return [_wt(("fact", "yank"), s("fact") + 1.8), _wt(("test", "fire"), s("test") + 1.6),
            _wt(("build", "coat"), s("build") + 2.4), _wt(("slam", "bumps"), s("slam") + 3.4),
            _wt(("why", "alarm"), s("why") + 3.6)]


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
    D.vgrad(ctx, (0.86, 0.86, 0.98), (0.95, 0.95, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.70, 0.68, 0.86); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


SKIN = (0.99, 0.82, 0.68)
SKIN_D = (0.86, 0.62, 0.50)


def _bumps(ctx, x0, x1, y, k, hair=True, rng_seed=5):
    """A strip of skin seen side-on: bumps rise with k, each with a hair that stands up with k."""
    rng = __import__("random").Random(rng_seed)
    ctx.move_to(x0, y + 60); ctx.line_to(x0, y)
    xs = [x0 + (x1 - x0) * (j + 0.5) / 9 for j in range(9)]
    for x in xs:
        ctx.line_to(x - 30, y); ctx.curve_to(x - 18, y - 26 * k, x + 18, y - 26 * k, x + 30, y)
    ctx.line_to(x1, y); ctx.line_to(x1, y + 60); ctx.close_path(); D.fill_stroke(ctx, SKIN, lw=6)
    if hair:
        for x in xs:
            ang = lerp(1.25, 0.08, k) * (1 if rng.random() > 0.3 else 0.85)
            ctx.move_to(x, y - 20 * k); ctx.line_to(x + 70 * math.sin(ang), y - 20 * k - 70 * math.cos(ang))
            ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(4); ctx.set_line_cap(1); ctx.stroke()


def _note(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(0, 40); ctx.rotate(-0.4); ctx.scale(1.3, 1); ctx.arc(0, 0, 16, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*col); ctx.fill()
    ctx.move_to(18, 34); ctx.line_to(18, -40); ctx.line_to(48, -24); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def two_card(ctx, t, tl, a):
    """Cold wind on the left, a song on the right; the skin strip under both raises the same bumps."""
    if a < 0.03:
        return
    k = 0.5 + 0.5 * math.sin(t * 2.2)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.98, 0.98, 1.0), lw=8)
    for j in range(4):
        yy = -230 + 50 * j; off = (t * 200 + 60 * j) % 260
        ctx.move_to(-400 + off, yy); ctx.curve_to(-360 + off, yy - 20, -320 + off, yy + 20, -260 + off, yy)
        ctx.set_source_rgba(0.40, 0.65, 0.95, 0.8); ctx.set_line_width(7); ctx.stroke()
    D.text(ctx, "COLD", -220, -40, 48, (0.30, 0.55, 0.90))
    for j in range(3):
        _note(ctx, 120 + 90 * j, -200 + 25 * math.sin(t * 3 + j), 1.0, (0.60, 0.30, 0.80))
    D.text(ctx, "MUSIC", 220, -40, 48, (0.55, 0.30, 0.78))
    _bumps(ctx, -400, 400, 160, k)
    D.label(ctx, "SAME BUMPS", 0, 290, size=42, fg=INK, bg=YELLOW)
    ctx.restore()


def muscle_card(ctx, t, tl, a):
    """Zoom into one hair: the arrector pili muscle contracts, pulls the hair upright, the skin bunches into a bump."""
    if a < 0.03:
        return
    s = tl.s
    yk = _wt(("fact", "yank"), s("fact") + 1.8)
    k = ease(prog(t, yk - 0.2, yk + 0.4)) if t < s("test") else 0.5 + 0.5 * math.sin((t - s("test")) * 2.4)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.98, 0.98, 1.0), lw=8)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    top = -80
    ctx.move_to(-440, 360); ctx.line_to(-440, top); ctx.line_to(-140, top)
    ctx.curve_to(-60, top - 90 * k, 60, top - 90 * k, 140, top); ctx.line_to(440, top); ctx.line_to(440, 360); ctx.close_path()
    ctx.set_source_rgb(*SKIN); ctx.fill()
    ctx.restore()
    # follicle (a tube slanting down-left from the skin surface)
    ang = lerp(0.95, 0.10, k)                                                  # hair angle from vertical
    root = (-120, 220)
    ctx.save(); ctx.translate(*root); ctx.rotate(ang)
    D.rrect(ctx, -26, -330, 52, 340, 26); D.fill_stroke(ctx, SKIN_D, lw=5)
    ctx.move_to(0, 0); ctx.line_to(0, -560); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()
    # the muscle: from the follicle's middle to a point under the surface on the right; it shortens with k
    fx = root[0] + 170 * math.sin(ang); fy = root[1] - 170 * math.cos(ang)
    ax, ay = 230, top + 60
    ctx.move_to(fx, fy); ctx.line_to(ax, ay)
    ctx.set_source_rgb(0.85, 0.25, 0.30); ctx.set_line_width(lerp(22, 38, k)); ctx.set_line_cap(1); ctx.stroke()
    D.label(ctx, "ARRECTOR PILI MUSCLE", 160, 250, size=34, fg=WHITE, bg=(0.85, 0.25, 0.30))
    D.label(ctx, "HAIR STANDS UP", 0, -300, size=40, fg=INK, bg=YELLOW, alpha=k)
    ctx.restore()


def _cat(ctx, x, y, s, fluff, t):
    """Side-view cat silhouette; fluff>0 bristles the fur (spikes) and puffs the tail."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = (0.25, 0.25, 0.32)
    def body_path():
        ctx.new_path(); ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, 0, 150 + 25 * fluff, 0, 2 * math.pi); ctx.restore()
    if fluff > 0.02:                                                           # bristles around the back
        for j in range(26):
            a = math.pi + math.pi * j / 25
            r0 = 150; r1 = 150 + 55 * fluff * (0.8 + 0.4 * ((j * 7) % 5) / 5)
            ctx.move_to(r0 * math.cos(a), 0.62 * r0 * math.sin(a)); ctx.line_to(r1 * math.cos(a), 0.62 * r1 * math.sin(a) - 8)
            ctx.set_source_rgb(*col); ctx.set_line_width(9); ctx.stroke()
    body_path(); ctx.set_source_rgb(*col); ctx.fill()
    for lx in (-90, -40, 50, 100):                                             # legs
        ctx.rectangle(lx - 14, 50, 28, 120); ctx.fill()
    ctx.arc(170, -90, 70, 0, 2 * math.pi); ctx.fill()                           # head
    for ex in (130, 205):                                                      # ears
        ctx.move_to(ex - 30, -135); ctx.line_to(ex, -205); ctx.line_to(ex + 28, -130); ctx.close_path(); ctx.fill()
    ctx.arc(150, -100, 10, 0, 2 * math.pi); ctx.arc(200, -100, 10, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.85, 0.30); ctx.fill()
    tw = 22 + 40 * fluff                                                       # tail puffs up
    ctx.move_to(-150, -20); ctx.curve_to(-260, -60, -250, -220, -200, -260)
    ctx.set_source_rgb(*col); ctx.set_line_width(tw); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def cat_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    kf = ease(prog(t, s("build") + 1.0, _wt(("build", "coat"), s("build") + 2.4) + 0.3))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.98, 0.98, 1.0), lw=8)
    _cat(ctx, 0, 60, 1.25, kf, t)
    D.label(ctx, "FUR FLUFFS UP", 0, -300, size=42, fg=INK, bg=YELLOW, alpha=kf)
    D.label(ctx, "traps warm air, looks bigger", 0, 300, size=34, fg=WHITE, bg=TEAL, alpha=kf)
    ctx.restore()


def human_card(ctx, t, tl, a):
    """Same reflex on a human arm: almost no fur, so just bumps."""
    if a < 0.03:
        return
    s = tl.s
    k = 0.5 + 0.5 * math.sin(t * 2.0)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.98, 0.98, 1.0), lw=8)
    _cat(ctx, -190, -90, 0.6, 1.0, t)
    D.text(ctx, "fur + reflex", -190, 80, 36, INK)
    ctx.save(); ctx.translate(230, -40); ctx.scale(0.5, 0.5); _bumps(ctx, -300, 300, 0, k); ctx.restore()
    D.text(ctx, "reflex, no fur", 230, 80, 36, INK)
    D.label(ctx, "KEPT THE REFLEX, LOST THE FUR", 0, 250, size=36, fg=WHITE, bg=CORAL)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    two_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("fact") - 0.1, s("fact") + 0.2))))
    muscle_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    cat_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    human_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    two_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
