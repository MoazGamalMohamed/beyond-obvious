"""Scene-driven stage for Beyond Obvious shorts (April 2027 on).

Why: the Feb-Mar shorts all shared one white card, one camera path and one ten-line script. Here every episode is a list
of SHOTS inside full-bleed painted sets, with its own camera moves, cuts and staging.

An episode module supplies META, SCRIPT, SFX and
    STAGE = Stage([Shot("claim", paint_porch, cam=((1.0, 540, 960), (1.2, 500, 900))), ...], shakes=[...], beats=[...])
`Shot.at` and every beat is a TIME SPEC: "mark", ("mark", offset) or ("mark", "word"[, offset]) for the moment a word is
spoken. Word times are measured from the narration (words.json beside the wavs), not guessed from syllables.

A painter is paint(c, t): `c` is a Cam with c.ctx, c.tl, c.u (0..1 through the shot), c.t0, c.w(spec) and
    with c.plane(depth): ...   draws a parallax plane (1 = the action plane, < 1 further away, > 1 in front)
Static art goes through layer(): painted once, optionally blurred for depth of field, then only copied.
"""
import os, json, math, re, random
from contextlib import contextmanager
import numpy as np
import cairo
from PIL import Image, ImageFilter
import core
import bo_nb as B
import bo_draw as D
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp
from bo_draw import INK, WHITE, GOLD, TEAL, CORAL, YELLOW

SAFE_X = 900                      # captions stay inside this width (platform buttons sit on the right)
TAU = 2 * math.pi


# ==================================================================== cached art
_LAYERS = {}


def layer(ctx, name, painter, x, y, w, h, res=1.34, blur=0.0, alpha=1.0):
    """Paint `painter(ctx)` (world units, origin at the layer's top-left) once at `res` px/unit, optionally blurred by
    `blur` units, and copy it to (x, y)."""
    if name not in _LAYERS:
        r = res if not blur else min(res, max(0.25, 3.0 / blur))       # a blurred layer needs few pixels
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(math.ceil(w * r)), int(math.ceil(h * r)))
        c = cairo.Context(s); c.scale(r, r); painter(c); s.flush()
        if blur:
            st = s.get_stride(); a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), st // 4, 4)
            im = Image.fromarray(a.copy(), "RGBA").filter(ImageFilter.GaussianBlur(blur * r))
            a[:] = np.asarray(im); s.mark_dirty()
        _LAYERS[name] = (s, r)
    s, r = _LAYERS[name]
    ctx.save(); ctx.translate(x, y); ctx.scale(1 / r, 1 / r); ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint_with_alpha(alpha); ctx.restore()


# ==================================================================== shots
class Shot:
    def __init__(self, at, paint, cam=((1.0, 540, 960), (1.06, 540, 960)), cut="cut", keys=()):
        """cam = framing (zoom, centre x, centre y) at the start and end; `keys` adds framings in between as
        (time spec, (zoom, x, y)). cut = how the shot enters: cut | left | right | up | down | iris | zoom."""
        self.at, self.paint, self.cam, self.cut, self.keys = at, paint, cam, cut, keys


class Cam:
    def __init__(self, stage, ctx, t, i, z, x, y):
        self.stage, self.ctx, self.t, self.i, self.z, self.x, self.y = stage, ctx, t, i, z, x, y
        self.tl = stage.tl; self.t0 = stage.starts[i]; self.t1 = stage.starts[i + 1]; self.u = prog(t, self.t0, self.t1)

    def w(self, *spec):
        return self.stage.time(spec if len(spec) > 1 else spec[0])

    def on(self, *spec, d=0.35):
        """0..1 (with a small overshoot) pop after a time spec."""
        return ease_out_back(prog(self.t, self.w(*spec), self.w(*spec) + d))

    @contextmanager
    def plane(self, depth=1.0):
        z = self.z ** depth; sx, sy = self.stage.shake(self.t)
        self.ctx.save()
        self.ctx.translate(W / 2 + sx * depth, H / 2 + sy * depth); self.ctx.scale(z, z)
        self.ctx.translate(-W / 2 - (self.x - W / 2) * depth, -H / 2 - (self.y - H / 2) * depth)
        try:
            yield self.ctx
        finally:
            self.ctx.restore()


class Stage:
    CUT_D = 0.24

    def __init__(self, shots, shakes=(), beats=(), cap_y=1420, caption_size=78, cover=None, banners=()):
        self.shots, self.shakes, self.beats = shots, shakes, beats
        self.cap_y, self.cap_size, self.cover = cap_y, caption_size, cover
        self.tl = None

    # ---------------------------------------------------------------- time
    def setup(self, tl, vo_dir):
        self.tl = tl
        p = os.path.join(vo_dir, "words.json")
        self.measured = os.path.exists(p)
        if self.measured:
            for ln, ws in zip(tl.lines, json.load(open(p))["lines"]):
                toks = [w[0] for w in ln.words]
                assert [w[0] for w in ws] == toks, f"words.json is out of date for line {ln.idx}: re-run `vo`"
                ln.words = [(w, ln.start + a, ln.start + b) for w, a, b in ws]
        self.starts = [self.time(s.at) if s.at else 0.0 for s in self.shots]
        self.starts[0] = 0.0; self.starts.append(tl.duration)
        assert self.starts == sorted(self.starts), f"shots out of order: {self.starts}"
        pts = sorted({0.0, tl.duration, *self.starts, *self.events(tl), *(self.time(k) for q in self.shots for k, _ in q.keys), *(ln.start for ln in tl.lines)})
        for a, b in zip(pts, pts[1:]):                           # B2: something new at least every 2.5 s
            if b - a > 2.5:
                print(f"  B2: nothing new from {a:.2f} to {b:.2f} s: add a beat")
        self.shk = [(self.time(m), d, a) for m, d, a in self.shakes]

    def time(self, spec):
        if isinstance(spec, (int, float)):
            return float(spec)
        if isinstance(spec, str):
            return self.tl.s(spec)
        mark, second = spec[0], spec[1]
        if isinstance(second, str):
            for ln in self.tl.lines:
                if ln.opts.get("id") == mark:
                    for w, a, b in ln.words:
                        if re.sub(r"[^a-z0-9']", "", w.lower()) == second.lower():
                            return a + (spec[2] if len(spec) > 2 else 0.0)
            raise KeyError(f"no word {second!r} in line {mark!r}")
        return self.tl.s(mark) + second

    def shake(self, t):
        x = y = 0.0
        for t0, d, a in self.shk:
            dx, dy = D.shake(t, t0, dur=d, amp=a); x += dx; y += dy
        return x, y

    # ---------------------------------------------------------------- bo_qa interface
    def cam(self, tl):
        out = [(a, *s.cam[0]) for a, s in zip(self.starts, self.shots)]
        for s in self.shots:
            out += [(self.time(k), *f) for k, f in s.keys]
        return sorted(out)

    def events(self, tl):
        return sorted([self.time(b) for b in self.beats] + [B.end_t(tl), B.end_t(tl) + 0.55])      # + follow chip, tease card

    # ---------------------------------------------------------------- drawing
    def frame(self, i, t):
        s = self.shots[i]; ks = [(self.starts[i], s.cam[0])] + [(self.time(k), f) for k, f in s.keys] + [(self.starts[i + 1], s.cam[1])]
        for (ta, fa), (tb, fb) in zip(ks, ks[1:]):
            if t < tb or tb == ks[-1][0]:
                k = ease(prog(t, ta, tb)); break
        z, x, y = (lerp(a, b, k) for a, b in zip(fa, fb))
        return z, x + 5 * math.sin(t * 0.9), y + 4 * math.sin(t * 1.3 + 1)      # a breath of hand-held drift

    def _shot(self, ctx, i, t):
        ctx.save(); self.shots[i].paint(Cam(self, ctx, t, i, *self.frame(i, t)), t); ctx.restore()

    def draw(self, ctx, t, tl):
        i = max(j for j in range(len(self.shots)) if self.starts[j] <= t or j == 0)
        k = prog(t, self.starts[i], self.starts[i] + self.CUT_D); cut = self.shots[i].cut
        if i == 0 or cut == "cut" or k >= 1:
            self._shot(ctx, i, t); return
        e = ease_out(k)
        if cut in ("left", "right", "up", "down"):
            dx, dy = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}[cut]
            for j, off in ((i - 1, e), (i, e - 1)):
                ctx.save(); ctx.translate(dx * off * W, dy * off * H); ctx.rectangle(0, 0, W, H); ctx.clip()
                self._shot(ctx, j, t); ctx.restore()
        elif cut == "iris":
            self._shot(ctx, i - 1, t)
            ctx.save(); ctx.arc(W / 2, H * 0.45, max(1, 1250 * e), 0, TAU); ctx.clip(); self._shot(ctx, i, t); ctx.restore()
        elif cut == "zoom":                                     # fall through the old picture into the new one
            ctx.push_group(); self._shot(ctx, i, t); g = ctx.pop_group()
            ctx.save(); ctx.translate(W / 2, H * 0.45); ctx.scale(1 + 0.9 * e, 1 + 0.9 * e); ctx.translate(-W / 2, -H * 0.45)
            self._shot(ctx, i - 1, t); ctx.restore(); ctx.set_source(g); ctx.paint_with_alpha(e)
        else:
            raise ValueError(cut)

    # ---------------------------------------------------------------- HUD: hook, captions, brand, end card
    def hud(self, ctx, t, tl, meta):
        if hasattr(B.EP, "hud"):
            B.EP.hud(ctx, t, tl)
        te = B.end_t(tl)
        hook(ctx, meta["hook"], t, meta.get("hook_out", 2.2), meta.get("hook_y", 330), meta.get("hook_size", 104))
        if t < te:
            captions(ctx, tl, t, meta.get("cap_y", self.cap_y), self.cap_size)
        B.bo_brand_tag(ctx)
        if meta.get("comment") and "cta_t" in meta and meta["cta_t"] <= t < te:
            a = ease_out_back(prog(t, meta["cta_t"], meta["cta_t"] + 0.4))
            if a > 0.03:
                ctx.save(); ctx.translate(W / 2, meta.get("cta_y", 1570)); ctx.scale(a, a)
                D.label(ctx, B.no_emoji(meta["comment"]).strip(), 0, 0, size=46, fg=INK, bg=YELLOW, max_w=SAFE_X); ctx.restore()
        if t >= te:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*INK, 0.35 * prog(t, te, te + 0.3)); ctx.fill()
        B.end_card(ctx, t, tl, meta)

    # ---------------------------------------------------------------- narration word times
    def export_words(self, tl, out):
        """Measure each spoken word with Whisper and save it on the caption's own words."""
        import difflib
        from faster_whisper import WhisperModel
        from scipy.signal import resample_poly
        m = WhisperModel("small.en", device="cpu", compute_type="int8"); lines = []
        norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
        for ln in tl.lines:
            segs, _ = m.transcribe(resample_poly(ln.audio, 2, 3).astype(np.float32), word_timestamps=True, beam_size=5)
            heard = [(norm(w.word), float(w.start), float(w.end)) for s in segs for w in s.words]
            toks = [w[0] for w in core.Line(0, ln.who, ln.text, 0.0, ln.audio, ln.opts).words]
            got = [None] * len(toks)
            for a, b, n in difflib.SequenceMatcher(None, [norm(x) for x in toks], [h[0] for h in heard]).get_matching_blocks():
                for k in range(n):
                    got[a + k] = heard[b + k][1:]
            i = 0                                               # words it wrote differently: share the gap by length
            while i < len(toks):
                if got[i]:
                    i += 1; continue
                j = i
                while j < len(toks) and not got[j]:
                    j += 1
                a = got[i - 1][1] if i else 0.0; b = got[j][0] if j < len(toks) else ln.dur
                tot = sum(len(x) + 1 for x in toks[i:j]); c = a
                for k in range(i, j):
                    d = (b - a) * (len(toks[k]) + 1) / tot; got[k] = (c, c + d); c += d
                print(f"  line {ln.idx}: {toks[i:j]} not matched, timed by length"); i = j
            lines.append([[w, round(a, 3), round(b, 3)] for w, (a, b) in zip(toks, got)])
        json.dump({"lines": lines}, open(os.path.join(out, "words.json"), "w"))


# ==================================================================== HUD text
def hook(ctx, s, t, t1, y, size):
    """Frame-0 line set straight on the picture: heavy outline, one *highlighted* word."""
    f = 1 - prog(t, t1, t1 + 0.25)
    if f <= 0.02:
        return
    lines = B.no_emoji(s).split("\n"); D.font(ctx, size)
    size = min(size, size * 960 / max(D.text_w(ctx, l.replace("*", "")) for l in lines))
    ctx.save(); ctx.translate(W / 2, y - 60 * (1 - f)); k = 1 + 0.02 * math.sin(t * 6); ctx.scale(k, k); ctx.rotate(-0.02)
    for i, l in enumerate(lines):
        yy = (i - (len(lines) - 1) / 2) * size * 1.16; D.font(ctx, size); x = -D.text_w(ctx, l.replace("*", "")) / 2
        for j, p in enumerate(l.split("*")):
            if p:
                D.font(ctx, size); w = D.text_w(ctx, p)
                D.text(ctx, p, x + w / 2 + 4, yy + 9, size, INK, INK, sw=size * 0.26, alpha=0.45 * f)
                D.text(ctx, p, x + w / 2, yy, size, YELLOW if j % 2 else WHITE, INK, sw=size * 0.22, alpha=f); x += w
    ctx.restore()


def captions(ctx, tl, t, y, size):
    """Two to three outlined words at a time, no bar behind them; the word being spoken lifts and takes the speaker's colour."""
    c = tl.caption_at(t)
    if not c:
        return
    who, words, act = c; D.font(ctx, size); sp = size * 0.28
    ws = [D.text_w(ctx, w) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    k = min(1.0, SAFE_X / tot); x = W / 2 - tot * k / 2; hl = YELLOW if who == "noodle" else (0.45, 0.97, 0.90)
    for i, (w, wd) in enumerate(zip(words, ws)):
        on = i == act
        ctx.save(); ctx.translate(x + wd * k / 2, y - (6 if on else 0)); ctx.scale(k * (1.07 if on else 1), k * (1.07 if on else 1))
        D.text(ctx, w, 0, 7, size, INK, INK, sw=size * 0.26, alpha=0.4)
        D.text(ctx, w, 0, 0, size, hl if on else WHITE, INK, sw=size * 0.23); ctx.restore()
        x += (wd + sp) * k


# ==================================================================== acting
def _pose(p):
    return p if isinstance(p, tuple) else D.ARM_POSES[p]


class Actor:
    """A character with keyed acting: keys = [(time spec, dict(x, y, s, mood, pose, look, rot, flip))]. Position, size, tilt and
    arms glide to each key (with a hop when it travels); mood and flip switch on the key."""
    def __init__(self, who, keys, glide=0.32):
        self.who, self.keys, self.glide = who, keys, glide

    def draw(self, c, t, lit=None):
        st = dict(x=540, y=1500, s=0.8, mood="neutral", pose="rest", look=(0.0, 0.0), rot=0.0, flip=False)
        cur = dict(st); hop = 0.0; squash = 0.0
        for spec, d in self.keys:
            tk = c.w(spec) if spec is not None else -9.0
            if t < tk:
                break
            nxt = {**cur, **d}; g = d.get("glide", self.glide); k = prog(t, tk, tk + g); e = ease_out_back(k, 1.2)
            if k < 1:
                la, ra = _pose(cur["pose"]); lb, rb = _pose(nxt["pose"])
                mix = lambda a, b: tuple(lerp(p, q, e) for p, q in zip(a, b))
                dist = math.hypot(nxt["x"] - cur["x"], nxt["y"] - cur["y"])
                hop = -min(90, dist * 0.35) * math.sin(math.pi * k); squash = 0.07 * math.sin(TAU * k) * (1 if dist or nxt["mood"] != cur["mood"] else 0.4)
                nxt = {**nxt, "x": lerp(cur["x"], nxt["x"], ease(k)), "y": lerp(cur["y"], nxt["y"], ease(k)), "s": lerp(cur["s"], nxt["s"], ease(k)),
                       "rot": lerp(cur["rot"], nxt["rot"], e), "pose": (mix(la, lb), mix(ra, rb)), "look": mix(cur["look"], nxt["look"])}
            cur = nxt
        m = c.tl.mouth(self.who, t); ctx = c.ctx; s = cur["s"]
        shadow(ctx, cur["x"], cur["y"], 170 * s, 26 * s, 0.30 * (1 + hop / 200))
        f = D.noodle if self.who == "noodle" else D.pip
        f(ctx, cur["x"], cur["y"] + hop - (7 * s * abs(math.sin(t * 13)) if m > 0.05 else 0), s=s, t=t, mouth=m, mood=cur["mood"],
          look=cur["look"], pose=cur["pose"], flip=cur["flip"], squash=squash, rot=cur["rot"] + (0.02 * math.sin(t * 9) if m > 0.05 else 0))
        return cur


# ==================================================================== light and effects
def shadow(ctx, x, y, rx, ry, a=0.3):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0.05, 0.05, 0.15, a); g.add_color_stop_rgba(0.6, 0.05, 0.05, 0.15, a * 0.6); g.add_color_stop_rgba(1, 0.05, 0.05, 0.15, 0)
    ctx.set_source(g); ctx.arc(0, 0, 1, 0, TAU); ctx.fill(); ctx.restore()


def glow(ctx, x, y, r, col, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(0.5, *col, a * 0.3); g.add_color_stop_rgba(1, *col, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, TAU); ctx.fill()


def lin(x0, y0, x1, y1, *stops):
    """Linear gradient from (offset, colour[, alpha]) stops."""
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for s in stops:
        g.add_color_stop_rgba(s[0], *s[1], s[2] if len(s) > 2 else 1.0)
    return g


def arrow(ctx, x0, y0, x1, y1, k=1.0, w=26, col=(1.0, 0.45, 0.12), a=1.0):
    """Fat tapered arrow growing from (x0, y0) to (x1, y1), k = 0..1."""
    if k < 0.05:
        return
    L = math.hypot(x1 - x0, y1 - y0) * k; hd = min(w * 2.1, L * 0.6)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(math.atan2(y1 - y0, x1 - x0))
    ctx.move_to(0, -w * 0.32); ctx.line_to(L - hd, -w * 0.5); ctx.line_to(L - hd, -w * 1.25); ctx.line_to(L, 0)
    ctx.line_to(L - hd, w * 1.25); ctx.line_to(L - hd, w * 0.5); ctx.line_to(0, w * 0.32); ctx.close_path()
    ctx.set_line_join(1); ctx.set_source_rgba(*INK, a); ctx.set_line_width(11); ctx.stroke_preserve()
    ctx.set_source(lin(0, 0, L, 0, (0, col, a * 0.55), (1, col, a))); ctx.fill(); ctx.restore()


def tag(ctx, s, x, y, tx, ty, k=1.0, size=46, bg=WHITE, fg=INK):
    """Label with a leader line to the thing it names at (tx, ty)."""
    if k < 0.05:
        return
    kk = min(1.0, k); ex, ey = lerp(x, tx, kk), lerp(y, ty, kk)
    for lw, col in ((13, INK), (6, bg)):
        ctx.move_to(x, y); ctx.line_to(ex, ey); ctx.set_line_cap(1); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
    ctx.arc(ex, ey, 11, 0, TAU); D.fill_stroke(ctx, bg, lw=5)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); D.label(ctx, s, 0, 0, size=size, fg=fg, bg=bg, max_w=SAFE_X); ctx.restore()


def droplet(ctx, x, y, r, stretch=1.0, a=1.0):
    """A bead of water on a surface: dark lower rim, bright caustic, highlight."""
    if r < 0.8:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(r, r * stretch)
    ctx.arc(0.08, 0.14, 1.02, 0, TAU); ctx.set_source_rgba(0.05, 0.08, 0.2, 0.28 * a); ctx.fill()
    g = cairo.LinearGradient(0, -1, 0, 1); g.add_color_stop_rgba(0, 0.10, 0.25, 0.45, 0.42 * a); g.add_color_stop_rgba(0.55, 0.65, 0.86, 1, 0.38 * a)
    g.add_color_stop_rgba(1, 1, 1, 1, 0.85 * a); ctx.arc(0, 0, 1, 0, TAU); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(0.07); ctx.stroke()
    ctx.arc(-0.36, -0.42, 0.2, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill(); ctx.restore()


def vapor(ctx, x, y, r, a=1.0, col=(0.35, 0.72, 1.0)):
    """One airborne water molecule (drawn as a glowing H2O trio)."""
    glow(ctx, x, y, r * 2.6, col, 0.35 * a)
    for dx, dy, q, cc in ((-0.72, 0.52, 0.5, WHITE), (0.72, 0.52, 0.5, WHITE), (0, 0, 0.82, col)):
        ctx.arc(x + dx * r, y + dy * r, q * r, 0, TAU); ctx.set_source_rgba(*cc, a); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.7 * a); ctx.set_line_width(max(1.5, r * 0.12)); ctx.stroke()


def rng(seed):
    return random.Random(seed)
