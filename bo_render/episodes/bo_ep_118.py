"""BO-118 (Mon Mar 22 2027): does the fridge light really turn off when you close the door?

Claim: yes - a small spring-loaded push button in the door frame switches it.
Reason: door open, the spring pushes the button out and its contacts close the lamp circuit (light on); closing the
door presses the button in, opening the circuit (light off). Same kind of door switch runs a car's dome light.
(Some modern fridges use a magnetic reed switch instead of a button; same job.)
Sources: appliance door-switch / plunger switch (normally-closed when released); manufacturers' service manuals.
Cover: unfinished sentence + highlighted word + red arrow at the fridge.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-118", hook="FRIDGE SHUT,\nIS IT REALLY *OFF*?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Prove it: how would you check? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a ghost color float on the wall after you stare at a dot?")

SCRIPT = [
    ("noodle", "When I close the fridge, does the light really turn off? I've never seen it happen.", {"id": "claim"}),
    ("pip", "It does. There's a tiny button in the door frame, and the door presses it.", {"id": "fact"}),
    ("noodle", "So it's been hiding from me?", {"id": "shock"}),
    ("pip", "Open the door, find the little button, and push it with your finger. Watch the light.", {"id": "test"}),
    ("pip", "Door open, a spring pops the button out, and the circuit connects. Light on.", {"id": "build"}),
    ("noodle", "And when the door closes?", {"id": "ask"}),
    ("pip", "The door pushes the button in. That breaks the circuit, and the light goes dark, every single time.", {"id": "slam"}),
    ("noodle", "So the fridge was telling the truth!", {"id": "wow"}),
    ("pip", "It's a simple door switch. The same trick turns on a car's ceiling light when you open the door.", {"id": "why", "caption": "A door switch."}),
    ("noodle", "But how do I know it's off, if I can't see inside?", {"id": "loop"}),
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
    return [_wt(("fact", "button"), s("fact") + 2.0), _wt(("test", "button"), s("test") + 2.4),
            _wt(("build", "circuit"), s("build") + 3.0), _wt(("slam", "dark"), s("slam") + 4.8),
            _wt(("why", "switch"), s("why") + 1.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.24, 540, 560),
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
        nm, npo = "neutral", "point_r"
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
    D.vgrad(ctx, (0.90, 0.95, 0.98), (0.98, 0.99, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.72, 0.78, 0.84); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


FR = (0.93, 0.95, 0.97)


def _fridge(ctx, open_k=0.0, lit=1.0, alpha=1.0):
    """Fridge front: body, inside glow when lit, door swinging open (open_k 0..1)."""
    D.rrect(ctx, -170, -300, 340, 560, 30); D.fill_stroke(ctx, FR, lw=7)
    D.rrect(ctx, -150, -280, 300, 520, 20); ctx.set_source_rgb(lerp(0.25, 1.0, lit), lerp(0.27, 0.97, lit), lerp(0.32, 0.80, lit)); ctx.fill()
    for y in (-120, 40):
        ctx.move_to(-150, y); ctx.line_to(150, y); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    if lit > 0.05:
        ctx.arc(0, -250, 18, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.95, 0.5, lit); ctx.fill()
    w = 340 * (1 - open_k)
    if w > 8:
        D.rrect(ctx, -170, -300, w, 560, 30); D.fill_stroke(ctx, FR, lw=7)
        ctx.move_to(-170 + w - 30, -120); ctx.line_to(-170 + w - 30, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-170, -300); ctx.line_to(-170 - 120 * open_k, -330 * 0 - 280); ctx.line_to(-170 - 120 * open_k, 240); ctx.line_to(-170, 260)
    ctx.close_path(); ctx.set_source_rgba(*FR, open_k); ctx.fill_preserve(); ctx.set_source_rgba(*INK, open_k); ctx.set_line_width(6); ctx.stroke()


def fridge_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ko = ease(prog(t, 0.6, 1.4)) * (1 - ease(prog(t, 2.4, 3.0)))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.save(); ctx.translate(-60, 20); _fridge(ctx, open_k=ko, lit=ko); ctx.restore()
    if ko < 0.2:
        D.text(ctx, "?", 260, -80, 160, CORAL, stroke=INK, sw=8)
    D.label(ctx, "LIGHT ON OR OFF?", 0, -330, size=44, fg=WHITE, bg=CORAL)
    ctx.restore()


def _switch(ctx, pressed, lit):
    """Door-frame push switch in a circuit with a battery and a bulb."""
    ctx.set_line_cap(1)
    ctx.rectangle(-330, -60, 80, 120); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-314, -80, 48, 20); ctx.fill()
    D.text(ctx, "battery", -170, 10, 30, INK)
    ctx.move_to(-290, -80); ctx.line_to(-290, -220); ctx.line_to(220, -220); ctx.line_to(220, -60)
    ctx.move_to(-290, 60); ctx.line_to(-290, 200); ctx.line_to(60, 200)
    ctx.move_to(140, 200); ctx.line_to(220, 200); ctx.line_to(220, 60)
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    # contact: a bar that bridges 60..140 when NOT pressed (door open), drops away when pressed
    dy = 60 * pressed
    ctx.move_to(50, 200 + dy - 12); ctx.line_to(150, 200 + dy - 12); ctx.set_source_rgb(*GOLD); ctx.set_line_width(12); ctx.stroke()
    D.rrect(ctx, 85, 200 + dy - 120, 30, 108, 8); D.fill_stroke(ctx, (0.9, 0.3, 0.3), lw=5)
    for k in range(5):
        ctx.move_to(88, 210 + dy + 10 * k); ctx.line_to(112, 215 + dy + 10 * k)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    D.text(ctx, "button", 100, 200 + dy - 135, 30, INK)
    if pressed > 0.5:
        D.label(ctx, "GAP", 100, 150 + dy + 110, size=34, fg=WHITE, bg=CORAL)
    else:
        D.label(ctx, "TOUCHING", -10, 270, size=30, fg=INK, bg=YELLOW)
    if lit > 0.05:
        g_r = 110
        import cairo
        g = cairo.RadialGradient(220, 0, 10, 220, 0, g_r)
        g.add_color_stop_rgba(0, 1, 0.92, 0.45, 0.9 * lit); g.add_color_stop_rgba(1, 1, 0.92, 0.45, 0)
        ctx.arc(220, 0, g_r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.arc(220, 0, 56, 0, 2 * math.pi); ctx.set_source_rgb(lerp(0.85, 1.0, lit), lerp(0.86, 0.92, lit), lerp(0.88, 0.4, lit)); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def circuit_card(ctx, t, tl, a):
    """Door open: button out, contact bridges the gap, bulb on. Door shut: button in, gap, bulb off."""
    if a < 0.03:
        return
    s = tl.s
    kp = ease(prog(t, _wt(("slam", "pushes"), s("slam") + 1.0) - 0.1, _wt(("slam", "pushes"), s("slam") + 1.0) + 0.3))
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _switch(ctx, kp, 1 - kp)
    if kp < 0.5:
        D.label(ctx, "DOOR OPEN: LIGHT ON", 0, -330, size=40, fg=INK, bg=YELLOW)
    else:
        D.label(ctx, "DOOR SHUT: CIRCUIT BROKEN", 0, -330, size=38, fg=WHITE, bg=CORAL)
    ctx.restore()


def car_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    kc = ease(prog(t, _wt(("why", "car's"), s("why") + 3.0) - 0.2, _wt(("why", "car's"), s("why") + 3.0) + 0.3))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.label(ctx, "DOOR SWITCH", 0, -290, size=52, fg=WHITE, bg=CORAL)
    ctx.save(); ctx.translate(-190, 60); ctx.scale(0.55, 0.55); _fridge(ctx, 0.0, 0.0); ctx.restore()
    B.emoji(ctx, "\U0001F697", 190, 60, 200, alpha=max(0.2, kc))
    D.text(ctx, "fridge", -190, 260, 36, INK)
    D.text(ctx, "car ceiling light", 190, 260, 36, INK, alpha=max(0.2, kc))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    fridge_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    circuit_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    car_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    fridge_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
