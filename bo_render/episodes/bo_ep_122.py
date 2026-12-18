"""BO-122 (Fri Mar 26 2027): why a limb "falls asleep" and then tingles (pins and needles).

Claim: lean on your arm or sit on your leg and it goes numb; when you move, it fizzes with pins and needles.
Reason: pressure squeezes a nerve (and the small blood vessels feeding it), so it stops carrying signals ->
numbness. When the pressure comes off, the recovering nerve fibres fire irregular bursts of signals on their own
before settling; the brain reads that noise as tingling. Medical name: (transient) paresthesia.
Sources: NHS, "Pins and needles"; Merrington & Nathan, J. Neurol. Neurosurg. Psychiatry 12, 1 (1949), on
post-ischaemic paraesthesiae.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-122", hook="WHY YOUR FOOT\n*FALLS ASLEEP*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Which limb falls asleep on you most? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does popping candy pop?")

SCRIPT = [
    ("noodle", "I sat on my foot for ten minutes. Now I can't feel it at all.", {"id": "claim"}),
    ("pip", "Your foot isn't asleep. One of its nerves just stopped talking.", {"id": "fact"}),
    ("noodle", "Stopped talking? Is it broken?", {"id": "shock"}),
    ("pip", "No. Stand up and wait a few seconds. Feel that fizzing?", {"id": "test"}),
    ("pip", "A nerve is a wire carrying signals to your brain. Sitting on it squeezes the wire.", {"id": "build"}),
    ("noodle", "So the signals get stuck?", {"id": "ask"}),
    ("pip", "Yes, it goes quiet. Then when the pressure lifts, the nerve wakes up firing random bursts.", {"id": "slam"}),
    ("noodle", "So the tingles are my nerve rebooting!", {"id": "wow"}),
    ("pip", "Pretty much. Doctors call that tingling paresthesia. It fades once the nerve settles.", {"id": "why", "caption": "Paresthesia: a squeezed nerve waking up."}),
    ("noodle", "Wait. So why does it never happen while I'm walking?", {"id": "loop"}),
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
    return [_wt(("fact", "nerves"), s("fact") + 2.2), _wt(("test", "fizzing"), s("test") + 3.0),
            _wt(("build", "squeezes"), s("build") + 3.8), _wt(("slam", "lifts"), s("slam") + 3.0),
            _wt(("why", "paresthesia"), s("why") + 2.4)]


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
    D.vgrad(ctx, (0.95, 0.85, 0.80), (1.00, 0.95, 0.92), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.97, 0.90, 0.86); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.60, 0.45, 0.40); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


NERVE = (0.98, 0.80, 0.20)


def _nerve_path(ctx, pinch):
    """Nerve from brain (left) to foot (right) along y=0, pinched at x=60 by `pinch` (0..1)."""
    ctx.move_to(-330, 0)
    ctx.curve_to(-120, 0, 0, 0, 60 - 40, 0)
    ctx.line_to(60, 0); ctx.line_to(60 + 40, 0)
    ctx.curve_to(200, 0, 260, 0, 330, 0)


def _wire(ctx, t, pinch, mode):
    # brain icon and foot icon
    B.emoji(ctx, "🧠", -370, 0, 90)
    B.emoji(ctx, "🦶", 370, 0, 90)
    w = 22 * (1 - 0.8 * pinch)
    ctx.move_to(-320, 0); ctx.line_to(20, 0); ctx.set_source_rgb(*NERVE); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(100, 0); ctx.line_to(320, 0); ctx.stroke()
    ctx.move_to(20, 0); ctx.line_to(100, 0); ctx.set_line_width(max(w, 3)); ctx.stroke()
    if pinch > 0.05:                                   # the clamp (body weight)
        for sgn in (-1, 1):
            D.rrect(ctx, 20, sgn * (16 + 70 * (1 - pinch)) - (60 if sgn < 0 else 0), 80, 60, 12)
            D.fill_stroke(ctx, (0.55, 0.45, 0.42), lw=5)
    # signals
    if mode == "flow":
        for j in range(8):
            x = 320 - ((t * 260 + j * 80) % 640)
            ctx.arc(x, 0, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.25, 0.25); ctx.fill()
    elif mode == "blocked":
        for j in range(4):
            x = 320 - ((t * 260 + j * 55) % 220)
            ctx.arc(max(x, 110), 0, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.25, 0.25); ctx.fill()
    elif mode == "burst":
        for j in range(18):
            ph = (t * 3.0 + j * 0.37) % 1.0
            x = 320 - 640 * ((j * 0.618) % 1.0) - ph * 60
            y = 40 * math.sin(j * 2.1 + t * 9)
            ctx.arc(x, y, 9 + 6 * (1 - ph), 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.25, 0.25, 1 - ph); ctx.fill()
            ctx.move_to(x - 16, y - 16); ctx.line_to(x + 16, y + 16); ctx.move_to(x + 16, y - 16); ctx.line_to(x - 16, y + 16)
            ctx.set_source_rgba(1.0, 0.75, 0.10, 0.8 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def nerve_card(ctx, t, tl, a, which):
    if a < 0.03:
        return
    s = tl.s
    tq = _wt(("build", "squeezes"), s("build") + 3.8)
    tlft = _wt(("slam", "lifts"), s("slam") + 3.0)
    tfz = _wt(("test", "fizzing"), s("test") + 3.0)
    _panel(ctx, a, (0.98, 0.96, 0.94))
    ctx.save(); ctx.translate(0, 20)
    if which == 0:                                    # intro: numb foot, then fizz on 'test'
        if t < s("test"):
            _wire(ctx, t, 1.0, "blocked"); lab, col = "SQUEEZED: NO SIGNAL", CORAL
        else:
            _wire(ctx, t, 0.0, "burst"); lab, col = "PRESSURE OFF: FIZZ", (0.95, 0.55, 0.15)
    else:                                             # build/slam: normal -> squeeze -> release burst
        if t < tq:
            _wire(ctx, t, 0.0, "flow"); lab, col = "NORMAL: SIGNALS FLOW", TEAL
        elif t < tlft:
            _wire(ctx, t, ease(prog(t, tq, tq + 0.4)), "blocked"); lab, col = "SQUEEZED: SIGNALS STOP", CORAL
        else:
            _wire(ctx, t, 1 - ease(prog(t, tlft, tlft + 0.3)), "burst"); lab, col = "RELEASED: RANDOM BURSTS", (0.95, 0.55, 0.15)
    ctx.restore()
    D.label(ctx, lab, 0, -290, size=40, fg=WHITE, bg=col)
    if which == 0 and t < s("test"):
        D.label(ctx, "NUMB", 250, 200, size=46, fg=INK, bg=(0.85, 0.88, 0.95))
    if which == 0 and t > tfz:
        D.label(ctx, "PINS + NEEDLES", 0, 260, size=46, fg=INK, bg=YELLOW)
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    _panel(ctx, a, (0.98, 0.96, 0.94))
    ctx.save(); ctx.translate(0, 60); _wire(ctx, t, 0.0, "burst"); ctx.restore()
    D.label(ctx, "PARESTHESIA", 0, -260, size=60, fg=WHITE, bg=INK)
    D.label(ctx, "= A NERVE WAKING UP", 0, -170, size=36, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    nerve_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), 0)
    nerve_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))), 1)
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
