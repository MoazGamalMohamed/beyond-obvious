"""BO-104 (Mon Mar 8 2027): a growling stomach isn't hunger itself, it's the gut's cleanup wave (borborygmi).

Claim: the loud stomach growl that comes when you're hungry is not the feeling of hunger.
Reason: between meals the stomach and small intestine run the MIGRATING MOTOR COMPLEX: roughly every 90-120
minutes a strong wave of contractions sweeps along the gut, pushing leftover food, mucus, fluid and gas onward
("housekeeping"). With little food in the way, the gas and fluid slosh audibly through the tube; the rumble is
called borborygmi. Its phase III coincides with a rise in the hunger hormone ghrelin, which is why the growl and
the hunger tend to arrive together. Growling also happens after eating (digestion moves gas too), just muffled.
Sources: Deloose et al., Nat. Rev. Gastroenterol. Hepatol. 9, 271 (2012) (migrating motor complex); Scientific
American "Why does my stomach growl?".
Cover style: unfinished sentence + highlighted word + red arrow at the rumbling belly (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-104", hook="THAT STOMACH GROWL\nISN'T *HUNGER*", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="How loud has yours ever been? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a great song give you goosebumps?")

SCRIPT = [
    ("noodle", "My stomach just growled like a monster. That means I'm hungry, right?", {"id": "claim"}),
    ("pip", "Not exactly. That noise is your gut doing a cleanup sweep.", {"id": "fact"}),
    ("noodle", "A cleanup? But I'm starving!", {"id": "shock"}),
    ("pip", "Between meals, your gut squeezes in strong waves, about every ninety minutes to two hours.", {"id": "test"}),
    ("pip", "Each wave pushes leftover food, fluid and air down the pipe.", {"id": "build"}),
    ("noodle", "So why is it so loud?", {"id": "ask"}),
    ("pip", "An empty gut has lots of air and no food to muffle it, so the gurgle echoes.", {"id": "slam"}),
    ("noodle", "My belly is basically a drum!", {"id": "wow"}),
    ("pip", "The rumble is called borborygmi. It's the gut's housekeeping wave, and it peaks right when hunger does.", {"id": "why", "caption": "Borborygmi: the gut's housekeeping wave."}),
    ("noodle", "Wait. So my stomach is just vacuuming?", {"id": "loop"}),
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
    return [_wt(("fact", "cleanup"), s("fact") + 1.6), _wt(("test", "waves"), s("test") + 2.4),
            _wt(("build", "air"), s("build") + 2.6), _wt(("slam", "echoes"), s("slam") + 3.6),
            _wt(("why", "housekeeping"), s("why") + 3.6)]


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
    D.vgrad(ctx, (0.99, 0.92, 0.80), (1.00, 0.97, 0.90), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.86, 0.72, 0.56); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


GUT = (0.96, 0.62, 0.62)
GUT_D = (0.80, 0.38, 0.42)


def _waves(ctx, x, y, t, k, n=3, col=INK, r0=60):
    for j in range(n):
        ph = (t * 1.6 + j / n) % 1.0
        ctx.arc(x, y, r0 + 120 * ph, -0.7, 0.7)
        ctx.set_source_rgba(*col, (1 - ph) * k); ctx.set_line_width(9); ctx.stroke()


def belly_card(ctx, t, tl, a):
    if a < 0.03:
        return
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.95), lw=8)
    # a simple torso with the stomach drawn in
    D.rrect(ctx, -230, -300, 460, 600, 200); D.fill_stroke(ctx, (1.0, 0.84, 0.70), lw=8)
    wob = 1 + 0.05 * math.sin(t * 18) * (0.5 + 0.5 * math.sin(t * 2.3))
    ctx.save(); ctx.translate(-20, -20); ctx.scale(wob, 1 / wob)
    ctx.move_to(-60, -150); ctx.curve_to(-160, -60, -140, 120, 20, 130); ctx.curve_to(150, 130, 160, 20, 90, -30)
    ctx.curve_to(40, -60, 0, -100, 10, -160); ctx.close_path(); D.fill_stroke(ctx, GUT, lw=7)
    ctx.restore()
    _waves(ctx, 120, -20, t, 1.0, col=GUT_D, r0=150)
    D.label(ctx, "GRRRRR", 250, -250, size=54, fg=WHITE, bg=CORAL, r=24)
    ctx.restore()


def _tube(ctx, t, x0, x1, y, r, squeeze_x, full, bub_k):
    """A horizontal stretch of gut; a squeeze ring at squeeze_x; contents = food blobs (full) or bubbles."""
    n = 80
    def rad(x):
        return r * (1 - 0.55 * math.exp(-((x - squeeze_x) / 45.0) ** 2))
    ctx.move_to(x0, y - rad(x0))
    for i in range(n + 1):
        x = lerp(x0, x1, i / n); ctx.line_to(x, y - rad(x))
    for i in range(n, -1, -1):
        x = lerp(x0, x1, i / n); ctx.line_to(x, y + rad(x))
    ctx.close_path(); D.fill_stroke(ctx, GUT, lw=7)
    rng = __import__("random").Random(int(full) + 7)
    for j in range(9):
        bx = lerp(x0 + 30, x1 - 30, rng.random()); bx = bx if bx > squeeze_x else bx + (squeeze_x - bx) * 0.0
        if full:
            ctx.arc(bx, y + rng.uniform(-0.4, 0.4) * r, 0.42 * r, 0, 2 * math.pi); ctx.set_source_rgb(0.72, 0.52, 0.30); ctx.fill()
        else:
            ctx.arc(bx + 6 * math.sin(t * 5 + j), y + rng.uniform(-0.4, 0.4) * r, 0.22 * r, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.85 * bub_k); ctx.fill_preserve(); ctx.set_source_rgba(*GUT_D, bub_k); ctx.set_line_width(4); ctx.stroke()


def wave_card(ctx, t, tl, a):
    """The migrating squeeze: a constriction ring sweeps along the gut, pushing contents ahead of it."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.95), lw=8)
    sx = -400 + ((t - s("test")) * 260) % 800
    _tube(ctx, t, -400, 400, 0, 110, sx, False, 1.0)
    ctx.move_to(sx - 10, -190); ctx.line_to(sx + 90, -190); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(sx + 90, -190); ctx.line_to(sx + 66, -206); ctx.line_to(sx + 66, -174); ctx.close_path(); ctx.fill()
    D.label(ctx, "SQUEEZE WAVE", 0, -300, size=42, fg=INK, bg=YELLOW)
    D.label(ctx, "about every 90-120 min between meals", 0, 270, size=32, fg=WHITE, bg=TEAL)
    ctx.restore()


def loud_card(ctx, t, tl, a):
    """Full gut: food muffles it. Empty gut: air and fluid slosh -> loud."""
    if a < 0.03:
        return
    s = tl.s
    ke = ease(prog(t, s("slam") + 0.6, s("slam") + 1.2))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.95), lw=8)
    _tube(ctx, t, -380, 380, -150, 80, 1000, True, 1.0)
    D.label(ctx, "FULL: MUFFLED", -200, -270, size=36, fg=INK, bg=WHITE)
    _tube(ctx, t, -380, 380, 150, 80, 1000, False, ke)
    _waves(ctx, 320, 150, t, ke, col=CORAL, r0=90)
    D.label(ctx, "EMPTY: AIR ECHOES", -170, 270, size=36, fg=WHITE, bg=CORAL, alpha=ke)
    ctx.restore()


def word_card(ctx, t, tl, a):
    if a < 0.03:
        return
    ctx.save(); ctx.translate(540, 600); ctx.scale(a, a)
    D.rrect(ctx, -400, -170, 800, 340, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.text(ctx, "BORBORYGMI", 0, -30, 88, CORAL)
    D.text(ctx, "the gut's housekeeping wave", 0, 60, 40, INK)
    _waves(ctx, 330, -20, t, 0.7, col=CORAL, r0=40)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    belly_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))))
    wave_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("ask") - 0.1, s("ask") + 0.2))))
    loud_card(ctx, t, tl, ease_out_back(prog(t, s("ask"), s("ask") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    word_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
