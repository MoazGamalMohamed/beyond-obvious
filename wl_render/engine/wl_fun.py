"""What If Lab — FUN layer (POP v4).  Added on top of every auto episode by wl_auto.build:

  * Watt quip stickers: a mini Watt pops in with a comic speech bubble
    ("WAIT FOR IT..." before the reveal, "NO WAY!" right after it) + cartoon boing.
  * Suspense beat: the screen dims to a spotlight and a snare drumroll builds
    from the start of the reveal line up to the reveal word.
  * Reveal payoff: anime focus lines, a confetti cannon from both corners, floating
    reaction emojis, and an RGB-split glitch on the hit (plus a short glitch on every
    whip / flash cut and on the opening flash-forward).

All drawing is screen space, under the captions, so subtitles always stay readable.
Pure numpy / pycairo — free, no external tools.
"""
import math, random
import numpy as np
import cairo
import wl_pop as P
import wl_kit as K
from core import W, H, SR, prog, ease, ease_out, ease_out_back, clamp, lerp

SETUP = [("WAIT FOR IT...", "👀"), ("HERE IT COMES...", None), ("BRACE YOURSELF", "😬"),
         ("OK, LISTEN...", "👂"), ("IT GETS WEIRDER", None),
         ("HOLD ON...", "✋"), ("NOW THE CRAZY PART", None), ("READY?", "👀")]
REVEAL = [("NO WAY!", "🤯"), ("WAIT, WHAT?!", None), ("EXCUSE ME?!", "😳"), ("MIND = BLOWN", "🤯"),
          ("I'M SHOOK!", "😱"), ("THAT'S WILD!", "🔥"), ("WHAAAT?!", None), ("SAY WHAT?!", "😮"),
          ("UNREAL!", "🔥"), ("NO WAAAY!", None)]
REACT = ["🤯", "😱", "🔥", "😳", "💥", "🤩", "😮", "⚡"]
CONF = [(1.0, 0.86, 0.10), (0.98, 0.30, 0.55), (0.25, 0.85, 0.95), (0.62, 0.45, 1.0),
        (0.62, 1.0, 0.25), (1, 1, 1), (1.0, 0.55, 0.15)]
QY = 610            # quip sticker row: under the main stamp (y~300), above the scene centre


class Fun:
    def __init__(self, num, hit, peak_key, setup_key, glitch_keys, side_watt, keys=None):
        rng = random.Random(num * 7919)
        self.keys = keys                        # line keys; when given, Fizz the sidekick is on (WL-167+)
        self.hit_f, self.peak_key, self.setup_key = hit, peak_key, setup_key
        self.glitch_keys = glitch_keys
        self.side_watt = side_watt              # {line_key: True} lines where the big Watt is on screen
        self.setup = SETUP[(num * 4) % len(SETUP)]
        self.reveal = REVEAL[(num * 3) % len(REVEAL)]
        self.react = [rng.choice(REACT) for _ in range(8)]
        self.seed = num
        self._r = None
        self.conf = self._confetti(random.Random(num))
        self.emos = [(rng.uniform(0, 1.1), rng.choice((rng.uniform(95, 250), rng.uniform(830, 985))),
                      rng.uniform(95, 135), rng.uniform(-0.3, 0.3), rng.uniform(0, 6.28)) for _ in range(8)]

    # ---------------------------------------------------------------- timing
    def r(self, tl):
        """Resolve the timing once (deterministic, so every render worker agrees)."""
        if self._r is None:
            hit = self.hit_f(tl)
            ps = tl.s(self.peak_key)
            sus = ps + 0.30 if hit - ps > 0.85 else None
            q = []
            if self.setup_key:
                s0 = tl.s(self.setup_key) + 0.35
                s1 = min(tl.s(self.setup_key + "_end") + 0.05, s0 + 1.5)
                if s1 - s0 > 0.7:
                    q.append((s0, s1, self.setup, "idea", self.setup_key))
            q.append((hit + 0.55, hit + 1.75, self.reveal, "shocked", self.peak_key))
            gl = [(0.0, 0.16, 0.8)] + [(tl.s(k), tl.s(k) + 0.1, 0.55) for k in self.glitch_keys] + [(hit, hit + 0.24, 1.0)]
            self._r = dict(hit=hit, sus=sus, quips=q, glitch=gl)
        return self._r

    def sfx(self):
        """Extra SFX for wl_pop.mix: (when, name, gain); names may be callables of tl."""
        out = [(lambda tl: self.r(tl)["hit"] + 0.02, "sparkle", 0.55)]
        out.append((lambda tl: self.r(tl)["sus"] or self.r(tl)["hit"],
                    lambda tl: ("drumroll:%.2f" % (self.r(tl)["hit"] - self.r(tl)["sus"])) if self.r(tl)["sus"] else "none", 0.6))
        for i in range(2):
            out.append(((lambda i: (lambda tl: self.r(tl)["quips"][i][0] if i < len(self.r(tl)["quips"]) else 0.0))(i),
                        (lambda i: (lambda tl: "boing" if i < len(self.r(tl)["quips"]) else "none"))(i), 0.5))
        return out

    # ---------------------------------------------------------------- layers
    def under(self, ctx, t):
        """Anime focus lines behind the scene on the reveal (and on the opening flash-forward)."""
        R = self.r(P._TL)
        for t0, dur in ((R["hit"], 0.8), (0.0, 0.5)):
            k = prog(t, t0, t0 + dur)
            if 0 < k < 1:
                self._focus_lines(ctx, t, 1 - k ** 2)
        # Fizz sits BEHIND the scene, so scene labels and the payoff text always stay on top of it;
        # during the drumroll it is drawn after the spotlight instead (lit, trembling)
        if self.keys and not (R["sus"] is not None and R["sus"] <= t < R["hit"]):
            fizz_layer(self, ctx, t, R, self.keys, self.side_watt)

    def over_scene(self, ctx, t):
        """Spotlight dims everything but the centre while the drumroll builds (under the stamps)."""
        R = self.r(P._TL)
        if R["sus"] is None or not (R["sus"] <= t < R["hit"]):
            return
        a = 0.78 * ease(prog(t, R["sus"], R["sus"] + 0.35))
        cx, cy = W / 2, H / 2 - 40
        g = cairo.RadialGradient(cx, cy, 200, cx, cy, 900)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.35, 0, 0, 0, a * 0.6)
        g.add_color_stop_rgba(1, 0, 0, 0, a)
        ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
        if self.keys:
            fizz_layer(self, ctx, t, R, self.keys, self.side_watt)

    def over(self, ctx, t):
        """Confetti, reaction emojis and quip stickers (drawn before the captions)."""
        R = self.r(P._TL)
        hit = R["hit"]
        if hit <= t < hit + 2.2:
            self._confetti_draw(ctx, t - hit)
        if hit + 0.1 <= t < hit + 2.4:
            for (d, x, s, rot, ph), ch in zip(self.emos, self.react):
                u = t - hit - 0.1 - d
                if 0 <= u < 1.25:
                    y = 1420 - 760 * ease_out(u / 1.25)
                    a = clamp((1.25 - u) / 0.35)
                    sc = ease_out_back(clamp(u / 0.22), 2.4)
                    ctx.push_group()
                    P.emoji(ctx, ch, x + 28 * math.sin(u * 7 + ph), y, s * max(sc, 0.05), rot=rot)
                    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        for (q0, q1, (text, emo), mood, key) in R["quips"]:
            if q0 <= t < q1:
                self._quip(ctx, t, q0, q1, text, emo, mood, self.side_watt.get(key))

    # ---------------------------------------------------------------- pixel post
    def post(self, data, t):
        """RGB-split + slice-shift glitch on the hit and on hard cuts."""
        R = self.r(P._TL)
        amt = 0.0
        for (g0, g1, a) in R["glitch"]:
            if g0 <= t < g1:
                amt = max(amt, a * (1 - prog(t, g0, g1)))
        if amt < 0.05:
            return data
        a = np.frombuffer(data, np.uint8).reshape(H, W, 4)
        out = a.copy()
        k = max(2, int(18 * amt))
        out[:, k:, 2] = a[:, :-k, 2]               # red right
        out[:, :-k, 0] = a[:, k:, 0]               # blue left
        rng = np.random.default_rng(int(t * 1000) + self.seed)
        for _ in range(int(2 + 4 * amt)):          # a few displaced horizontal slices
            y0 = int(rng.integers(0, H - 60)); h = int(rng.integers(12, 60)); dx = int(rng.integers(-60, 60) * amt)
            out[y0:y0 + h] = np.roll(out[y0:y0 + h], dx, axis=1)
        return out.tobytes()

    # ---------------------------------------------------------------- pieces
    def _focus_lines(self, ctx, t, a):
        cx, cy = W / 2, H / 2 - 40
        rng = random.Random(int(t * 30) + self.seed)          # re-randomise every frame: flicker
        for j in range(54):
            ang = j / 54 * 2 * math.pi + rng.uniform(-0.03, 0.03)
            r0 = rng.uniform(430, 620); r1 = 1500; w = rng.uniform(0.006, 0.02)
            ctx.move_to(cx + r1 * math.cos(ang - w), cy + r1 * math.sin(ang - w))
            ctx.line_to(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang))
            ctx.line_to(cx + r1 * math.cos(ang + w), cy + r1 * math.sin(ang + w))
            ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.fill()

    def _confetti(self, rng):
        out = []
        for side in (-1, 1):
            for _ in range(42):
                ang = math.radians(rng.uniform(62, 86))
                v = rng.uniform(1700, 2900)
                out.append(dict(x0=540 - side * 560, y0=1560, vx=side * v * math.cos(ang), vy=-v * math.sin(ang),
                                c=rng.choice(CONF), w=rng.uniform(16, 30), h=rng.uniform(9, 16),
                                spin=rng.uniform(5, 14), ph=rng.uniform(0, 6.28), d=rng.uniform(0, 0.12)))
        return out

    def _confetti_draw(self, ctx, u):
        g, drag = 2300.0, 1.9
        for p in self.conf:
            s = u - p["d"]
            if s <= 0:
                continue
            e = (1 - math.exp(-drag * s)) / drag              # linear-drag ballistic path
            x = p["x0"] + p["vx"] * e
            y = p["y0"] + p["vy"] * e + g * (s - e) / drag
            if y > H + 40:
                continue
            a = clamp((2.2 - u) / 0.5)
            ctx.save(); ctx.translate(x, y); ctx.rotate(p["ph"] + p["spin"] * s)
            ctx.scale(1.0, abs(math.cos(p["ph"] + p["spin"] * 0.7 * s)) + 0.15)
            ctx.rectangle(-p["w"] / 2, -p["h"] / 2, p["w"], p["h"])
            ctx.set_source_rgba(*p["c"], a); ctx.fill()
            ctx.restore()

    def _quip(self, ctx, t, q0, q1, text, emo, mood, big_x=None):
        mini = big_x is None
        k_in = ease_out_back(prog(t, q0, q0 + 0.26), 2.6)
        k_out = 1 - ease(prog(t, q1 - 0.16, q1))
        sc = max(0.0, k_in * k_out)
        if sc < 0.03:
            return
        size = 80
        tw = P.tw(ctx, text, size) + (size * 1.05 if emo else 0)
        bw, bh = tw + 70, size * 1.45
        bx = W / 2 + (85 if mini else (90 if big_x > W / 2 else -90))
        rot = 0.035 * math.sin((t - q0) * 7)
        ctx.save(); ctx.translate(bx, QY); ctx.rotate(rot - 0.025); ctx.scale(sc, sc)
        # tail pointing down-left toward the mini Watt (or down toward the big one)
        right = not mini and big_x > W / 2
        tx = (bw / 2 - 90) if right else (-bw / 2 + 60 if mini else -bw / 2 + 90)
        lean = 1 if right else -1
        for col, grow in ((P.INK, 9), ((1, 1, 1), 0)):
            ctx.move_to(tx - 26 - grow, bh / 2 - 4); ctx.line_to(tx + lean * (48 + grow * 1.3), bh / 2 + 62 + grow)
            ctx.line_to(tx + 26 + grow, bh / 2 - 4); ctx.close_path()
            ctx.set_source_rgb(*col); ctx.fill()
        P.rrect(ctx, -bw / 2 + 10, -bh / 2 + 14, bw, bh, bh * 0.45); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
        P.rrect(ctx, -bw / 2, -bh / 2, bw, bh, bh * 0.45); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*P.INK); ctx.set_line_width(9); ctx.stroke()
        x0 = -tw / 2
        txt_w = P.tw(ctx, text, size)
        shocked = mood == "shocked"
        P.txt(ctx, text, x0 + txt_w / 2, 0, size, (0.98, 0.30, 0.55) if shocked else P.INK,
              stroke=P.INK, sw=7 if shocked else 1, shadow=False)
        if emo:
            P.emoji(ctx, emo, x0 + txt_w + size * 0.62, 0, size * 0.95, rot=0.1)
        ctx.restore()
        if mini:
            hop = -abs(math.sin((t - q0) * 9)) * 22
            wx = max(95, bx - bw / 2 * sc - 60)
            K.watt(ctx, wx, QY + 250 + hop + (1 - sc) * 300, 0.44, t, mouth=0.55 if mood == "shocked" else 0.2,
                   mood=mood, look=(0.7, -0.4), pose="up" if mood == "shocked" else "point_r", lit=1.0)


# ---------------------------------------------------------------- SFX (added to wl_pop.sfx)
_RNG = np.random.default_rng(11)


def sfx(name):
    if name.startswith("drumroll"):
        dur = max(0.3, float(name.split(":")[1]) if ":" in name else 1.2)
        n = int(dur * SR); out = np.zeros(n + int(0.1 * SR), np.float32)
        hl = int(0.05 * SR); env = np.exp(-np.arange(hl) / (0.011 * SR))
        t = 0.0
        while t < dur:
            rate = 13 + 11 * (t / dur)                       # accelerating roll
            amp = 0.25 + 0.75 * (t / dur) ** 1.6              # crescendo
            nz = _RNG.standard_normal(hl).astype(np.float32)
            hit = np.diff(nz, prepend=0) * env * amp          # crude high-pass = snare rattle
            body = np.sin(2 * np.pi * 190 * np.arange(hl) / SR) * env * 0.5 * amp
            i = int(t * SR); out[i:i + hl] += (hit + body)[: len(out) - i]
            t += 1.0 / rate
        return out * 0.55
    if name == "boing":
        n = int(0.5 * SR); tt = np.arange(n) / SR
        f = 260 * (1 + 0.45 * np.exp(-5 * tt) * np.sin(2 * np.pi * 11 * tt)) + 140 * tt
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-6 * tt) * 0.55).astype(np.float32)
    if name == "sparkle":
        n = int(0.9 * SR); out = np.zeros(n, np.float32); tt = np.arange(int(0.35 * SR)) / SR
        rng = np.random.default_rng(5)
        for k in range(9):
            i = int(k * 0.07 * SR); f = rng.uniform(2200, 5200)
            p = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 18) * 0.22
            out[i:i + len(p)] += p[: n - i]
        return out
    return None


# ============================ Fizz, Watt's lab sidekick (Jan 2027, from WL-167) ============================
# A small flask with a face that reacts on every beat (VIRAL CRITERIA B3: a reacting sidekick beside
# Watt, with an energy swing). Moods: curious, skeptic, nervous (shaking in the drumroll spotlight),
# shock (the reaction punch-in on the reveal: jumps, foam erupts, eyes pop), happy, laugh (the ending).
FIZZ_LIQ = (0.22, 0.88, 0.74)


def fizz(ctx, x, y, s, t, mood="curious", look=(0.0, 0.0), glow=0.0):
    """Draw Fizz with the base at (x, y); about 230*s px tall."""
    if s < 0.03:                                             # scale(0) guard
        return
    INK = P.INK
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(0, 30, 92, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()

    def body():
        ctx.move_to(-36, -232); ctx.line_to(36, -232); ctx.line_to(36, -218); ctx.line_to(28, -214)
        ctx.line_to(28, -166); ctx.line_to(84, -40)
        ctx.curve_to(98, -8, 80, 0, 56, 0); ctx.line_to(-56, 0)
        ctx.curve_to(-80, 0, -98, -8, -84, -40); ctx.line_to(-28, -166); ctx.line_to(-28, -214)
        ctx.line_to(-36, -218); ctx.close_path()
    body(); ctx.set_source_rgba(0.93, 0.98, 1.0, 0.92); ctx.fill()
    ctx.save(); body(); ctx.clip()
    lvl = -96 + (-26 if mood == "shock" else 0)
    ctx.move_to(-110, 10)
    for k in range(23):
        xx = -110 + k * 10
        ctx.line_to(xx, lvl + 6 * math.sin(xx * 0.06 + t * 7))
    ctx.line_to(110, 10); ctx.close_path()
    g = min(1.0, 0.85 + glow)
    ctx.set_source_rgba(FIZZ_LIQ[0] * g + 0.15 * glow, FIZZ_LIQ[1] * g + 0.1 * glow, FIZZ_LIQ[2] * g, 0.9); ctx.fill()
    for j in range(7):                                       # rising bubbles
        ph = (t * (0.8 + 0.15 * j) + j * 0.37) % 1.0
        bx = -55 + j * 18 + 6 * math.sin(t * 5 + j)
        by = -8 - ph * (abs(lvl) - 14)
        ctx.arc(bx, by, 4 + (j % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75 * (1 - ph * 0.6)); ctx.fill()
    ctx.restore()
    ctx.move_to(-60, -30); ctx.line_to(-34, -150); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(9)
    ctx.set_line_cap(1); ctx.stroke()                        # glass glint
    body(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.set_line_join(1); ctx.stroke()
    # face
    ey, ex = -128, 25
    lx, ly = look[0] * 6, look[1] * 5
    big = mood == "shock"
    r = 21 if big else 16
    ctx.set_line_width(5)
    for sx in (-1, 1):
        cx = sx * ex
        if mood == "laugh":
            ctx.arc(cx, ey + 4, 11, math.pi * 1.1, math.pi * 1.9); ctx.set_source_rgb(*INK); ctx.stroke()
            continue
        ctx.arc(cx, ey, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.stroke()
        ctx.arc(cx + lx, ey + ly, 5 if big else 7.5, 0, 2 * math.pi); ctx.fill()
        if mood in ("skeptic", "nervous", "shock"):          # brows
            if mood == "skeptic":
                dy = -12 if sx > 0 else 0
                ctx.move_to(cx - 15, ey - 26 + dy); ctx.line_to(cx + 15, ey - 26 + dy - 4 * sx)
            elif mood == "nervous":
                ctx.move_to(cx - 14 * sx, ey - 22); ctx.line_to(cx + 14 * sx, ey - 31)
            else:
                ctx.move_to(cx - 14, ey - 35); ctx.line_to(cx + 14, ey - 37)
            ctx.stroke()
    my = -68
    if mood == "shock":
        ctx.save(); ctx.translate(0, my); ctx.scale(1.0, 1.25); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*INK); ctx.fill()
    elif mood == "laugh":
        ctx.move_to(-24, my - 8); ctx.curve_to(-20, my + 22, 20, my + 22, 24, my - 8); ctx.close_path()
        ctx.set_source_rgb(*INK); ctx.fill_preserve(); ctx.stroke()
    elif mood == "nervous":
        ctx.move_to(-20, my)
        for k in range(1, 9):
            ctx.line_to(-20 + k * 5, my + (4 if k % 2 else -4))
        ctx.stroke()
        ctx.move_to(70, -150); ctx.curve_to(82, -130, 82, -118, 70, -114); ctx.curve_to(58, -118, 58, -130, 70, -150)
        ctx.set_source_rgb(0.55, 0.85, 1.0); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    elif mood == "skeptic":
        ctx.move_to(-16, my + 2); ctx.line_to(18, my - 4); ctx.stroke()
    else:
        ctx.arc(0, my - 10, 16, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.restore()


def _foam(ctx, x, y, s, u, out=1):
    """Foam erupting out of the flask's neck on the reveal (u = seconds since the hit); it sprays
    up and toward the outer edge (out = -1 left, +1 right), away from the centre of the frame."""
    if not (0 <= u < 1.0):
        return
    rng = random.Random(11)
    for j in range(16):
        ang = -math.pi / 2 + out * rng.uniform(-0.15, 0.9)
        sp = rng.uniform(180, 330) * s
        d = u + rng.uniform(-0.08, 0.0)
        if d < 0:
            continue
        px = x + math.cos(ang) * sp * d
        py = y - 232 * s + math.sin(ang) * sp * d + 520 * s * d * d
        rr = rng.uniform(10, 20) * s * (1 - 0.5 * u)
        ctx.arc(px, py, rr, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95 * (1 - u)); ctx.fill_preserve()
        ctx.set_source_rgba(*FIZZ_LIQ, 0.8 * (1 - u)); ctx.set_line_width(3); ctx.stroke()


def fizz_layer(fun, ctx, t, R, keys, side_watt):
    """Place and animate Fizz for this frame (screen space; blurred with the world)."""
    tl = P._TL
    if t < tl.s(keys[0]):
        return
    i = max(k for k in range(len(keys)) if tl.s(keys[k]) <= t)
    key = keys[i]
    def side_of(k):
        wx = side_watt.get(keys[k])
        if wx is not None:
            return 0 if wx > W / 2 else 1                    # opposite Watt
        return None
    side = None
    for k in range(i, -1, -1):
        side = side_of(k)
        if side is not None:
            break
    side = 1 if side is None else side
    x = 108 if side == 0 else W - 108                         # small and tight in the corner: clear of scene labels
    y = 1450
    t_line = tl.s(key)
    prev_side = None
    for k in range(i - 1, -1, -1):
        prev_side = side_of(k)
        if prev_side is not None:
            break
    prev_side = 1 if prev_side is None else prev_side
    a_in = 1.0
    if i == 0 or prev_side != side:                         # pop in on the new side
        a_in = ease_out_back(prog(t, t_line + 0.05, t_line + 0.4), 2.2)
        if a_in < 0.03:
            return
    hit, sus = R["hit"], R["sus"]
    look = (1.0 if side == 0 else -1.0, -0.4)
    mood, s, dy, dx, glow = "curious", 0.66, 0.0, 0.0, 0.0
    if fun.setup_key and tl.s(fun.setup_key) <= t < tl.s(fun.peak_key):
        mood = "skeptic"
    if sus is not None and sus <= t < hit:
        mood = "nervous"; dx = 3.5 * math.sin(t * 61)
    elif hit <= t < hit + 1.5:                               # the reaction punch-in: the energy swing
        u = t - hit
        k = ease_out_back(prog(u, 0.0, 0.25), 2.0) * (1 - ease(prog(u, 1.15, 1.5)))
        mood = "shock"; s = 0.66 + 0.14 * k; glow = 0.35 * k    # stays low in its corner: never covers the payoff
        dy = -30 * abs(math.sin(min(u, 0.9) * math.pi / 0.9)) * (1 - prog(u, 0.9, 1.2))
        dx = 5 * math.sin(t * 70) * k
        _foam(ctx, x + dx, y + dy, s, u, -1 if side == 0 else 1)
    elif t >= hit + 1.5:
        mood = "happy"
    if t >= tl.s(keys[-1]):
        mood = "laugh"; dy = -abs(math.sin((t - tl.s(keys[-1])) * 6.0)) * 22
    elif mood in ("curious", "happy"):
        dy = -abs(math.sin((t - t_line) * 4.4)) * 12
    fizz(ctx, x + dx, y + dy, s * a_in, t, mood, look, glow)
