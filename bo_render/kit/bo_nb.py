"""Beyond Obvious NEW-BAR episode framework (Jan 2027 batch).

The render harness (supersample x1.34, 2-tap motion blur over a 0.6 shutter, HUD drawn crisp
after the blur, grade/bloom/grain/vignette, 60 fps, CRF 18) and the cast/voices/music are
copied unchanged from the approved reference engine samples_newbar/bo_duo_demo.py.
Each episode file (bo_ep_XXX.py) supplies only META / SCRIPT / SFX / EQS, its camera
keyframes, the cast moods/poses and its scene painters, then calls bo_nb.main(module).

Shared per-episode extras (viral criteria): a designed frame-0 cover (A1, three rotating
styles: character + teasing line, unfinished sentence with a highlighted word, red arrow),
an on-screen countdown for self-experiments, and Pip's indirect follow nudge chip with a
winking face and a pulsing red + button in the last ~3 s (D2).

Usage: python bo_ep_XXX.py after out.mp4 | python bo_ep_XXX.py frame <t> out.png
"""
import os, sys, math, random
import numpy as np
import cairo
from PIL import Image, ImageFilter

KIT = os.path.dirname(os.path.abspath(__file__))                       # repo kit: bo_render/kit (self-contained)
sys.path.insert(0, KIT)
import core
core.ROOT = os.environ.get("BO_ROOT", os.path.join(KIT, ".."))          # holds models/kokoro-*
HERE = os.environ.get("BO_WORK", os.path.join(KIT, "..", "work"))
os.makedirs(HERE, exist_ok=True)
core.CACHE = os.path.join(HERE, "tts_cache")
_USED = []                     # cache keys this episode uses (for `vo` export)


def _seed_vo():
    """Seed the TTS cache from the episode's committed narration (bo_render/vo/<ID>/), so a runner
    renders the exact audio that was previewed locally and needs no voice model."""
    import shutil
    d = os.environ.get("BO_VO") or os.path.join(KIT, "..", "vo", EP.META["id"])
    if os.path.isdir(d):
        os.makedirs(core.CACHE, exist_ok=True)
        for f in os.listdir(d):
            if f.endswith(".wav") and not os.path.exists(os.path.join(core.CACHE, f)):
                shutil.copy(os.path.join(d, f), core.CACHE)
    _tts = core.tts
    def tts(who, text, speed=None):
        import hashlib
        c = core.CAST[who]; sp = speed or c["speed"]
        _USED.append(hashlib.sha1(f"{c['voice']}|{sp}|{core.speakable(text)}".encode()).hexdigest()[:16])
        return _tts(who, text, speed)
    core.tts = tts
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
import bo_draw as D          # BO's own draw: pipeline draw.py + typeset maths, glyph guard, label wrap (Dec 12)
import music_wl as M
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp
from bo_draw import INK, WHITE, GOLD, TEAL, CORAL, CREAM, YELLOW, SKY

RED = (0.93, 0.16, 0.22)
GREEN = (0.20, 0.78, 0.38)
NOODLE_X, PIP_X, FEET = 352, 742, 1210
EP = None                      # the episode module (set by main)
EQ = {}                        # rendered LaTeX pngs by name


# ==================================================================== equations
def eq_png(tex, name, color=INK, fs=54):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    p = os.path.join(HERE, "eq_" + name + ".png")
    if os.path.exists(p):
        return p
    fig = plt.figure(figsize=(8, 1.6)); fig.patch.set_alpha(0); plt.axis("off")
    plt.text(0.5, 0.5, tex, ha="center", va="center", fontsize=fs, color=tuple(color))
    plt.savefig(p, transparent=True, dpi=240, bbox_inches="tight", pad_inches=0.12); plt.close()
    return p


def blit(ctx, path, cx, cy, scale, alpha=1.0):
    img = cairo.ImageSurface.create_from_png(path); w, h = img.get_width(), img.get_height()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale)
    ctx.set_source_surface(img, -w / 2, -h / 2); ctx.paint_with_alpha(alpha); ctx.restore()


def eq_card(ctx, t, t0, t1, path, cy=820, maxw=520, sub=None):
    a = ease_out_back(prog(t, t0, t0 + 0.35)); o = ease(prog(t, t1, t1 + 0.3))
    if a <= 0.03 or o >= 1:
        return
    img = cairo.ImageSurface.create_from_png(path); w, h = img.get_width(), img.get_height()
    sc = min(maxw / w, 1.0); cw, ch = w * sc + 110, h * sc + 80 + (56 if sub else 0)
    ctx.save(); ctx.translate(W / 2, cy); ctx.scale(a, a); ctx.rotate(-0.012)
    D.rrect(ctx, -cw / 2 + 7, -ch / 2 + 10, cw, ch, 34); ctx.set_source_rgba(0, 0, 0, 0.12 * (1 - o)); ctx.fill()
    D.rrect(ctx, -cw / 2, -ch / 2, cw, ch, 34)
    ctx.set_source_rgba(*WHITE, 1 - o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 1 - o); ctx.set_line_width(7); ctx.stroke()
    if sub:
        D.text(ctx, sub, 0, ch / 2 - 46, 40, (0.30, 0.33, 0.48), alpha=1 - o)
    ctx.restore()
    blit(ctx, path, W / 2, cy - (28 if sub else 0) * a, a * sc, alpha=1 - o)


# ==================================================================== shared art
def bg(ctx, t, top=(0.72, 0.88, 0.98), bot=(0.90, 0.96, 1.00), dot=(0.80, 0.90, 1.00)):
    D.vgrad(ctx, top, bot, 0, H)
    off = (t * 10) % 80
    for yy in range(-80, H + 160, 80):
        for xx in range(-80, W + 160, 80):
            ctx.arc(xx + off * 0.6, yy + off * 0.3, 3.4, 0, 2 * math.pi); ctx.set_source_rgba(*dot, 0.55); ctx.fill()


def floor(ctx, y=FEET, col=(0.62, 0.78, 0.92), a=0.55):
    ctx.save(); ctx.translate(W / 2, y + 4); ctx.scale(560, 34); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*col, a); ctx.fill()


def hand_pos(who, x, y, s, pose, side="r", flip=False):
    """World position of a character's hand for a pose (for props held in a hand)."""
    la, ra = D.ARM_POSES.get(pose, D.ARM_POSES["rest"])
    if who == "noodle":
        sh, k = (118, -120), 1.0
    else:
        sh, k = (88, -95), 0.75
    dx, dy = (ra if side == "r" else la)
    hx = (sh[0] if side == "r" else -sh[0]) + dx * k
    hy = sh[1] + dy * k
    return x + s * hx * (-1 if flip else 1), y + s * hy


def red_arrow(ctx, tx, ty, ang, t, L=190, a=1.0, bob=16):
    """Bold red arrow whose TIP sits at (tx,ty); it comes in from direction `ang` (radians)."""
    if a < 0.03:
        return
    d = bob * (0.5 + 0.5 * math.sin(t * 9))
    ux, uy = math.cos(ang), math.sin(ang)
    x1, y1 = tx + ux * d, ty + uy * d                    # tip
    ctx.save(); ctx.translate(x1, y1); ctx.rotate(ang); ctx.scale(a, a)
    path = [(0, 0), (70, -48), (70, -20), (L, -20), (L, 20), (70, 20), (70, 48)]
    for k, (col, lw) in enumerate(((INK, 16), (WHITE, 9))):
        ctx.move_to(*path[0])
        for p in path[1:]:
            ctx.line_to(*p)
        ctx.close_path(); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.stroke()
    ctx.move_to(*path[0])
    for p in path[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.restore()


def red_circle(ctx, x, y, rx, ry, t, a=1.0, draw_k=1.0):
    """Hand-drawn red ring (slightly over-closed) around a detail."""
    if a < 0.03 or draw_k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12); ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, -2.3, -2.3 + 2 * math.pi * 1.08 * draw_k); ctx.restore()
    ctx.set_line_cap(1); ctx.set_source_rgba(*WHITE, a); ctx.set_line_width(20); ctx.stroke_preserve()
    ctx.set_source_rgba(*RED, a); ctx.set_line_width(11); ctx.stroke()


def tick(ctx, x, y, s, ok=True, a=1.0):
    """Green check or red cross badge."""
    if a < 0.03:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.arc(0, 0, 34, 0, 2 * math.pi); ctx.set_source_rgb(*(GREEN if ok else RED)); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgb(*WHITE); ctx.set_line_width(9); ctx.set_line_cap(1)
    if ok:
        ctx.move_to(-15, 1); ctx.line_to(-4, 13); ctx.line_to(17, -12)
    else:
        ctx.move_to(-13, -13); ctx.line_to(13, 13); ctx.move_to(13, -13); ctx.line_to(-13, 13)
    ctx.stroke(); ctx.restore()


def sweat(ctx, x, y, t, s=1.0, n=3):
    for i in range(n):
        k = ((t * 1.6 + i / n) % 1)
        xx = x + (i - 1) * 36 * s; yy = y + k * 90 * s
        ctx.save(); ctx.translate(xx, yy); ctx.scale(s, s)
        ctx.move_to(0, -18); ctx.curve_to(12, 0, 10, 12, 0, 12); ctx.curve_to(-10, 12, -12, 0, 0, -18)
        ctx.set_source_rgba(0.45, 0.75, 1.0, 1 - k); ctx.fill(); ctx.restore()


def burst(ctx, x, y, t, t0, col, R=230, n=26, dur=1.4, seed=1, trail=True, glow=True):
    """Firework peony burst at (x,y) starting at t0."""
    k = prog(t, t0, t0 + dur)
    if k <= 0 or k >= 1:
        return
    rnd = random.Random(seed); e = ease_out(min(1, k * 1.25)); fade = 1 - k ** 1.6
    if glow:
        g = cairo.RadialGradient(x, y, 0, x, y, R * 1.3 * e + 1)
        g.add_color_stop_rgba(0, *col, 0.35 * fade); g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g); ctx.arc(x, y, R * 1.3 * e + 1, 0, 2 * math.pi); ctx.fill()
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.08, 0.08); rr = R * (0.85 + 0.25 * rnd.random())
        px, py = x + math.cos(a) * rr * e, y + math.sin(a) * rr * e + 90 * k * k
        if trail:
            qx, qy = x + math.cos(a) * rr * e * 0.62, y + math.sin(a) * rr * e * 0.62 + 50 * k * k
            ctx.move_to(qx, qy); ctx.line_to(px, py); ctx.set_source_rgba(*col, 0.55 * fade)
            ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
        ctx.arc(px, py, 9 * (1 - 0.5 * k), 0, 2 * math.pi)
        ctx.set_source_rgba(*[min(1, c * 0.4 + 0.6) for c in col], fade); ctx.fill()


def wave_lines(ctx, x, y, t, n=3, s=1.0, col=INK, a=1.0, ang=0.0, spread=0.8):
    """Sound-wave arcs radiating from (x,y) towards angle ang."""
    for i in range(n):
        k = ((t * 1.4 + i / n) % 1)
        r = (30 + 110 * k) * s
        ctx.arc(x, y, r, ang - spread / 2, ang + spread / 2)
        ctx.set_source_rgba(*col, a * (1 - k)); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.stroke()


_EMO = {}


def _emoji_surface(ch):
    if ch in _EMO:
        return _EMO[ch]
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((8, 8), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    a = np.asarray(im).astype(np.float32); al = a[..., 3:4] / 255.0
    bgra = np.concatenate([a[..., 2:3] * al, a[..., 1:2] * al, a[..., 0:1] * al, a[..., 3:4]], -1)
    buf = np.ascontiguousarray(bgra.astype(np.uint8)); h, w = buf.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    if stride != w * 4:
        pad = np.zeros((h, stride // 4, 4), np.uint8); pad[:, :w] = buf; buf = pad
    surf = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, stride)
    _EMO[ch] = (surf, w, h)
    return _EMO[ch]


def emoji(ctx, ch, x, y, size, k=1.0, rot=0.0, alpha=1.0):
    """Colour emoji sticker centred at (x,y), `size` px tall, scaled by k (pop-in)."""
    if k < 0.03 or alpha < 0.03:
        return
    surf, w, h = _emoji_surface(ch); sc = size / h * k
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.set_source_surface(surf, -w / 2, -h / 2); ctx.paint_with_alpha(alpha); ctx.restore()


# ==================================================================== HUD widgets (crisp)
def no_emoji(s):
    return "".join(c for c in s if ord(c) < 0x2500)


def cover_banner(ctx, s, t, t1=2.2, y=300, size=84):
    """Frame-0 curiosity line (A1): fully on screen at t=0 (no pop-in), clears at t1.
    `*word*` marks the one highlighted word (unfinished-sentence style); otherwise the
    last line is yellow."""
    if t > t1 + 0.3:
        return
    fade = 1 - prog(t, t1, t1 + 0.3)
    if fade <= 0.02:
        return
    pulse = 1 + 0.025 * math.sin(t * 7)
    lines = no_emoji(s).split("\n"); hl_mode = "*" in s
    D.font(ctx, size)
    clean = [l.replace("*", "") for l in lines]
    w = max(D.text_w(ctx, l) for l in clean) + 90
    h = size * 1.3 * len(lines) + 46
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(pulse, pulse); ctx.rotate(-0.025)
    D.rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 36); ctx.set_source_rgba(0, 0, 0, 0.22 * fade); ctx.fill()
    D.rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(*INK, fade); ctx.fill()
    for i, l in enumerate(lines):
        yy = -h / 2 + 23 + size * 1.3 * (i + 0.5)
        if hl_mode:
            parts = l.split("*"); D.font(ctx, size)
            tot = D.text_w(ctx, l.replace("*", "")); x = -tot / 2
            for j, p in enumerate(parts):
                if not p:
                    continue
                pw = D.text_w(ctx, p)
                if j % 2 == 1:                             # highlighted word
                    D.rrect(ctx, x - 12, yy - size * 0.62, pw + 24, size * 1.18, 18)
                    ctx.set_source_rgba(*YELLOW, fade); ctx.fill()
                    D.text(ctx, p, x + pw / 2, yy, size, INK, alpha=fade)
                else:
                    D.text(ctx, p, x + pw / 2, yy, size, WHITE, alpha=fade)
                x += pw
        else:
            D.text(ctx, l, 0, yy, size, YELLOW if i == len(lines) - 1 else WHITE, alpha=fade)
    ctx.restore()


def countdown(ctx, t, ts, x=W / 2, y=1530, r=92, label=None):
    """3-2-1 ring countdown. ts = [t3, t2, t1, t_end]. Crisp HUD widget."""
    if not (ts[0] <= t < ts[-1] + 0.25):
        return
    if t >= ts[-1]:
        a = 1 - prog(t, ts[-1], ts[-1] + 0.25)
        n = None
    else:
        a = 1.0; n = 3 - max(i for i in range(3) if t >= ts[i])
    k_in = ease_out_back(prog(t, ts[0], ts[0] + 0.3))
    if k_in < 0.03 or a < 0.03:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k_in, k_in)
    if label:
        D.label(ctx, label, 0, -r - 52, size=40, fg=WHITE, bg=INK, alpha=a)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.88 * a); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*WHITE, a); ctx.set_line_width(8); ctx.stroke()
    if n is not None:
        i = 3 - n; seg = prog(t, ts[i], ts[i + 1])
        ctx.arc(0, 0, r - 16, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - seg))
        ctx.set_source_rgba(*YELLOW, a); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
        pk = 1 + 0.25 * (1 - ease_out(prog(t, ts[i], ts[i] + 0.25)))
        ctx.save(); ctx.scale(pk, pk); D.text(ctx, str(n), 0, 4, 104, WHITE, alpha=a); ctx.restore()
    else:
        D.text(ctx, "GO!", 0, 4, 64, YELLOW, alpha=a)
    ctx.restore()


def follow_nudge(ctx, t, tl, txt_s, span=3.3, end_gap=0.3, y=178, k=1.0):
    """Indirect follow reminder (D2): chip with a winking mini-Pip and a pulsing red + button,
    shown from duration-span to duration-end_gap, so it clears before the loop
    (episodes: 3.3 s; 6-7 s micros: META nudge_len ~1.5 s right after the payoff)."""
    t0, t1 = tl.duration - span, tl.duration - end_gap
    if not txt_s or not (t0 <= t < t1):
        return
    a = ease_out_back(prog(t, t0, t0 + 0.35), 2.0)
    if a < 0.03:
        return
    o = 1 - prog(t, t1 - 0.25, t1)
    size = 44; D.font(ctx, size); tw = D.text_w(ctx, txt_s)
    w = tw + 64 + 128; h = 94
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(a * k, a * k); ctx.rotate(-0.02)
    D.rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, h / 2); ctx.set_source_rgba(0, 0, 0, 0.3 * o); ctx.fill()
    D.rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*WHITE, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(7); ctx.stroke()
    bx = -w / 2 + 52                                        # winking mini-Pip (teal, glasses)
    ctx.arc(bx, 2, 32, 0, 2 * math.pi); ctx.set_source_rgba(*TEAL, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(5); ctx.stroke()
    wink = (t - t0) % 1.6 < 0.3
    for sd in (-1, 1):
        ex = bx + 12 * sd
        ctx.arc(ex, -4, 9, 0, 2 * math.pi); ctx.set_source_rgba(*WHITE, o); ctx.fill()
        ctx.arc(ex, -4, 11, 0, 2 * math.pi); ctx.set_source_rgba(*INK, o); ctx.set_line_width(3.5); ctx.stroke()
        if sd < 0 and wink:
            ctx.move_to(ex - 7, -4); ctx.line_to(ex + 7, -4); ctx.set_line_width(4); ctx.stroke()
        else:
            ctx.arc(ex, -3, 3.8, 0, 2 * math.pi); ctx.fill()
    ctx.arc(bx, 12, 9, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(4); ctx.stroke()
    D.text(ctx, txt_s, bx + 44 + tw / 2, 2, size, INK, alpha=o)
    px = w / 2 - 52
    pr = 32 * (1 + 0.1 * math.sin((t - t0) * 9))
    ctx.arc(px, 0, pr, 0, 2 * math.pi); ctx.set_source_rgba(*RED, o); ctx.fill()
    ctx.set_source_rgba(*WHITE, o); ctx.set_line_width(7); ctx.set_line_cap(1)
    ctx.move_to(px - 13, 0); ctx.line_to(px + 13, 0); ctx.move_to(px, -13); ctx.line_to(px, 13); ctx.stroke()
    ctx.restore()


# ==================================================================== end card (Dec 8, moaz)
# Growth change for every batch from February 2027 on (and anything rebuilt): after the LAST spoken
# line (so always after the payoff) comes a ~2 s end card: Pip's follow chip ("a new one every
# day") pops first, then the open loop, a TOMORROW card with a one-line tease of the next BO
# episode, which stays on the last frame. META keys: "next_tease" (the tease, no answer in it),
# "follow" (chip text), "endcard" (False = old 3.3 s nudge). 6-7 s micros (META nudge_len) keep
# their own short nudge.
END_TAIL = 2.1
FOLLOW_BO = "Follow: a new one every day"
TEASE_BO = "Tomorrow's is even weirder."


def endcard_on(meta):
    return meta.get("endcard", "nudge_len" not in meta)


def end_t(tl):
    """End card start: just after the last spoken line."""
    return tl.lines[-1].end + 0.08


def _wrap(ctx, s, size, maxw):
    D.font(ctx, size); out = [""]
    for w in s.split():
        c = (out[-1] + " " + w).strip()
        if not out[-1] or D.text_w(ctx, c) <= maxw:
            out[-1] = c
        else:
            out.append(w)
    return out


def tease_card(ctx, t, t0, text, y, label="TOMORROW"):
    """Open-loop card: GOLD 'TOMORROW' tab on a white card with the tease; a red arrow points in."""
    k = ease_out_back(prog(t, t0, t0 + 0.4), 1.8)
    if k < 0.03:                                           # scale(0) guard
        return
    size = 60; lines = _wrap(ctx, text, size, 820)
    if len(lines) > 2:
        size = 50; lines = _wrap(ctx, text, size, 880)
    D.font(ctx, size)
    w = max(560, max(D.text_w(ctx, s) for s in lines) + 110)
    lh = size * 1.18; h = len(lines) * lh + 76
    bob = 7 * math.sin((t - t0) * 5.0)
    ctx.save(); ctx.translate(W / 2, y + bob); ctx.scale(k, k); ctx.rotate(0.015)
    D.rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 40); ctx.set_source_rgba(0, 0, 0, 0.32); ctx.fill()
    D.rrect(ctx, -w / 2, -h / 2, w, h, 40); ctx.set_source_rgb(*WHITE); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for j, s in enumerate(lines):
        D.text(ctx, s, 0, -h / 2 + 46 + lh * (j + 0.5), size, INK)
    ctx.save(); ctx.translate(-w / 2 + 150, -h / 2 - 4); ctx.rotate(-0.05)
    D.label(ctx, label, 0, 0, size=40, fg=INK, bg=GOLD); ctx.restore()
    ctx.restore()
    red_arrow(ctx, W / 2 + w * 0.22 * k, y + bob + h / 2 * k + 8, math.radians(75), t, L=150, a=min(1.0, k))


def end_card(ctx, t, tl, meta):
    te = end_t(tl)
    if t < te:
        return
    follow_nudge(ctx, t, tl, meta.get("follow", FOLLOW_BO), span=tl.duration - te, end_gap=-1.0)
    tease_card(ctx, t, te + 0.55, meta.get("next_tease") or TEASE_BO, meta.get("tease_y", 1440))


def bo_brand_tag(ctx):
    D.font(ctx, 34); s = "BEYOND OBVIOUS"; w = D.text_w(ctx, s) + 92
    D.rrect(ctx, 40, H - 92, w, 56, 28); ctx.set_source_rgba(*INK, 0.80); ctx.fill()
    ctx.arc(74, H - 64, 15, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    D.text(ctx, s, 40 + 44 + (w - 44) / 2, H - 64, 34, WHITE, align="center")


def bo_hud(ctx, t, tl, meta):
    if hasattr(EP, "STAGE"):
        EP.STAGE.hud(ctx, t, tl, meta)
        return
    if hasattr(EP, "hud"):
        EP.hud(ctx, t, tl)
    c = tl.caption_at(t)
    if c:
        D.rrect(ctx, 70, meta["cap_y"] - 66, W - 140, 132, 40); ctx.set_source_rgba(*INK, 0.5); ctx.fill()
    cover_banner(ctx, meta["hook"], t, meta.get("hook_out", 2.2), y=meta.get("hook_y", 300))
    D.captions(ctx, tl, t, y=meta.get("cap_y", 1330), size=72)
    bo_brand_tag(ctx)
    if "cta_t" in meta and t < tl.duration - 3.4:
        a = ease_out_back(prog(t, meta["cta_t"], meta["cta_t"] + 0.4))
        if a > 0.03:
            ctx.save(); ctx.translate(W / 2, meta.get("cta_y", 1520)); ctx.scale(a, a)
            D.label(ctx, no_emoji(meta["comment"]), 0, 0, size=46, fg=INK, bg=YELLOW); ctx.restore()
    if endcard_on(meta):
        end_card(ctx, t, tl, meta)
        return
    follow_nudge(ctx, t, tl, meta.get("nudge", "Tomorrow's is even weirder."),
                 span=meta.get("nudge_len", 3.3), end_gap=meta.get("nudge_gap", 0.3),
                 y=meta.get("nudge_y", 178), k=meta.get("nudge_k", 1.0))


# ==================================================================== camera + cast
def cam(t, tl):
    """Keyframe i = (t_i, zoom, fx, fy): at t_i the camera PUSHES (0.4 s ease) from framing i-1 into
    framing i, then creeps in slowly so no framing is ever static (B2)."""
    kf = EP.cam(tl)
    i = max([j for j in range(len(kf)) if kf[j][0] <= t] or [0])
    a = kf[i - 1] if i > 0 else kf[0]; b = kf[i]
    k = ease(prog(t, b[0], b[0] + 0.4)) if i > 0 else 1.0
    z = lerp(a[1], b[1], k) * (1 + 0.014 * max(0.0, t - b[0] - 0.4))
    fx = lerp(a[2], b[2], k); fy = lerp(a[3], b[3], k)
    shx = shy = 0.0
    for (m, dur, amp) in getattr(EP, "SHAKES", []):
        t0 = tl.s(m) if isinstance(m, str) else m
        dx, dy = D.shake(t, t0, dur=dur, amp=amp); shx += dx; shy += dy
    return z, fx, fy, shx, shy


def draw_cast(ctx, t, tl):
    spec = EP.cast(t, tl)
    nm = tl.mouth("noodle", t); pm = tl.mouth("pip", t)
    order = spec.get("order", ("p", "n"))
    for who in order:
        d = spec.get(who)
        if d is None:
            continue
        d = dict(d)
        if who == "n":
            m = nm; x = d.pop("x", NOODLE_X); y = d.pop("y", FEET); s = d.pop("s", 0.52)
            hop = -10 * abs(math.sin(t * 16)) if m > 0.05 else 0
            d.setdefault("color", GOLD); d.setdefault("look", (0.75, -0.08))
            D.noodle(ctx, x, y + hop, s=s, t=t, mouth=m, **d)
        else:
            m = pm; x = d.pop("x", PIP_X); y = d.pop("y", FEET); s = d.pop("s", 0.56)
            hop = -10 * abs(math.sin(t * 16)) if m > 0.05 else 0
            d.setdefault("flip", True); d.setdefault("look", (0.7, -0.05))
            D.pip(ctx, x, y + hop, s=s, t=t, mouth=m, **d)


def draw(ctx, t, tl):
    if hasattr(EP, "STAGE"):                                # scene-driven episodes (kit/bo_stage.py, April 2027 on)
        EP.STAGE.draw(ctx, t, tl)
        return
    if hasattr(EP, "background"):
        EP.background(ctx, t, tl)
    else:
        bg(ctx, t)
    z, fx, fy, shx, shy = cam(t, tl)
    ctx.save(); ctx.translate(W / 2 + shx, H / 2 + shy); ctx.scale(z, z); ctx.translate(-fx, -fy)
    if hasattr(EP, "back"):
        EP.back(ctx, t, tl)
    draw_cast(ctx, t, tl)
    if hasattr(EP, "front"):
        EP.front(ctx, t, tl)
    ctx.restore()
    if hasattr(EP, "screen"):
        EP.screen(ctx, t, tl)


# ==================================================================== render harness (unchanged)
PRESETS = {"after": dict(fps=60, ss=1.34, mblur=2, shutter=0.6, finish=True, crf="18")}
_VIG = {}


def _vig(h, w):
    k = (h, w)
    if k not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.46) / (h * 0.64)) ** 2)
        _VIG[k] = (1.0 - 0.15 * np.clip((d - 0.62) / 0.7, 0, 1) ** 2)[..., None]
    return _VIG[k]


def _finish(a):
    rgb = a[..., :3].astype(np.float32) / 255.0; x = np.clip(rgb, 0, 1)
    x = x + 0.09 * (x - 0.5); x[..., 2] *= 1.015; x[..., 0] *= 0.99
    luma = 0.0722 * x[..., 0] + 0.7152 * x[..., 1] + 0.2126 * x[..., 2]
    bright = np.clip((luma - 0.92) / 0.08, 0, 1)[..., None] * x
    bimg = Image.fromarray((np.clip(bright, 0, 1) * 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(8))
    x = 1 - (1 - x) * (1 - 0.18 * np.asarray(bimg).astype(np.float32) / 255.0)
    x = x + np.random.default_rng().normal(0, 0.007, x.shape).astype(np.float32)
    x = x * _vig(a.shape[0], a.shape[1])
    out = np.empty(a.shape, np.uint8); out[..., :3] = (np.clip(x, 0, 1) * 255).astype(np.uint8); out[..., 3] = 255
    return out


def _to_np(surf, w, h):
    st = surf.get_stride(); return np.ascontiguousarray(np.frombuffer(surf.get_data(), np.uint8).reshape(h, st // 4, 4)[:, :w, :])


def _world(t, cfg):
    ss = cfg["ss"]; Ws, Hs = int(round(W * ss)), int(round(H * ss))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Ws, Hs); ctx = cairo.Context(surf)
    if ss != 1.0:
        ctx.scale(ss, ss)
    draw(ctx, t, _TL); surf.flush()
    return _to_np(surf, Ws, Hs)


def _hud_on(acc, t):
    h, w = acc.shape[0], acc.shape[1]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)
    buf[:, :w, :3] = np.clip(acc[..., :3], 0, 255).astype(np.uint8); buf[:, :w, 3] = 255
    surf.mark_dirty()
    bo_hud(cairo.Context(surf), t, _TL, _META); surf.flush()
    return _to_np(surf, w, h).astype(np.float32)


def _frame_q(i):
    cfg = _CFG; fps, mb = cfg["fps"], cfg["mblur"]; t0 = i / fps; acc = None
    for j in range(mb):
        tt = t0 + (j / mb) * (cfg["shutter"] / fps) if mb > 1 else t0
        arr = _world(tt, cfg); acc = arr.astype(np.float32) if acc is None else acc + arr
    acc /= mb
    if cfg["ss"] != 1.0:
        acc = np.asarray(Image.fromarray(acc.astype(np.uint8), "RGBA").resize((W, H), Image.LANCZOS)).astype(np.float32)
    acc = _hud_on(acc, t0)
    if cfg["finish"]:
        return _finish(acc).tobytes()
    out = np.empty((H, W, 4), np.uint8); out[..., :3] = np.clip(acc[..., :3], 0, 255).astype(np.uint8); out[..., 3] = 255
    return out.tobytes()


def _setup():
    global _TL, _META
    _seed_vo()
    for name, tex in getattr(EP, "EQS", {}).items():
        EQ[name] = eq_png(tex, EP.META["id"] + "_" + name)
    _META = dict(EP.META)
    tail = EP.META.get("tail", 0.9)
    if endcard_on(EP.META):
        tail = max(tail, END_TAIL)                          # room for the end card after the last line
    _TL = core.Timeline(EP.SCRIPT, lead_in=EP.META.get("lead_in", 0.3), default_gap=0.14, tail=tail)
    if hasattr(EP, "STAGE"):
        EP.STAGE.setup(_TL, os.environ.get("BO_VO") or os.path.join(KIT, "..", "vo", EP.META["id"]))
    if _META.get("cta_mark") in _TL.marks:
        _META["cta_t"] = _TL.s(_META["cta_mark"])
    if hasattr(EP, "setup"):
        EP.setup(_TL)


def build(mode, out_mp4):
    import multiprocessing as mp
    global _CFG
    _CFG = PRESETS[mode]; core.FPS = _CFG["fps"]; _setup()
    peak_t = _TL.s(_META["peak"]) if _META.get("peak") in _TL.marks else _TL.duration * 0.6
    clean = bool(_META.get("clean_audio"))                  # Feb 2027 micros: clean mix + audio gate
    if clean:
        C = _clean_mod()
        bed = _clean_bed(_TL.duration, peak_t, _META.get("bpm", 100), C)
        gen = {k: C.sfx(k, core.SR) for k in ("whoosh", "ding", "pop", "riser", "ding_hi")}
        end_fx = (C.pop(core.SR), C.ding(core.SR, 1320.0))
    else:
        bed = M.bed(_TL.duration, peak_t, bpm=_META.get("bpm", 100))
        gen = {"whoosh": M.whoosh(), "ding": M.ding(), "pop": M.pop(), "riser": M.riser(1.4), "ding_hi": M.ding(1760)}
        end_fx = (M.pop(), M.ding(1320))
    from wl_kit import _mix
    sfx = []
    for ev in EP.SFX:
        w, nm = ev[0], ev[1]; off = ev[2] if len(ev) > 2 else 0.0
        sfx.append(((_TL.s(w) if w in _TL.marks else float(w)) + off, gen.get(nm, gen["pop"]), 0.9))
    if hasattr(EP, "sounds"):                               # demo sounds made by the episode itself: [(t, array, gain)]
        sfx += EP.sounds(_TL, core.SR)
    if endcard_on(_META):                                   # end card: pop on the chip, ding on the tease
        te = end_t(_TL)
        sfx += [(te, end_fx[0], 0.6), (te + 0.55, end_fx[1], 0.55)]
    wav = (_clean_mix if clean else _mix)(_TL, bed, sfx, out_mp4 + ".mix.wav")
    n = int(_TL.duration * _CFG["fps"]); os.environ["WL_CRF"] = _CFG["crf"]
    print(f"[{_META['id']}/{mode}] {_TL.duration:.1f}s {n}f @{_CFG['fps']}", flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WK", "4"))) as pool:
        core.encode(pool.imap(_frame_q, range(n), chunksize=2), wav, out_mp4, fps=_CFG["fps"])
    os.remove(wav); print("OK ->", out_mp4, flush=True)
    if clean:                                               # independent check of the final file
        lines = os.path.splitext(out_mp4)[0] + ".lines.json"
        C.write_lines(lines, [C.active_span(ln.audio, core.SR, ln.start) for ln in _TL.lines],
                      [C.accent_span(tt, arr, core.SR) for tt, arr, g in sfx])
        C.gate(out_mp4, lines)


# ---------------------------------------------------------------- clean audio (micros, Feb 2027)
def _clean_mod():
    sys.path.insert(0, os.environ.get("MICRO_TESTS", KIT))
    import micro_clean_audio
    return micro_clean_audio


def _clean_bed(dur, peak_t, bpm, C):
    """The same procedural bed, with its noise riser and 45-120 Hz kick swapped for tonal ones."""
    old = M.riser, M.kick
    M.riser = lambda dur=2.0, gain=0.5: C.riser(core.SR, dur, gain)
    M.kick = lambda dur=0.22, gain=0.9: C.kick(core.SR, 0.18, gain)
    try:
        return M.bed(dur, peak_t, bpm=bpm)
    finally:
        M.riser, M.kick = old


def _clean_mix(tl, bed, sfx_events, wav):
    import soundfile as sf
    C = _clean_mod(); sr = core.SR
    n = int(tl.duration * sr) + sr
    dia = np.zeros(n, np.float32)
    for ln in tl.lines:
        i = int(ln.start * sr); seg = C.edge_fade(ln.audio, sr)[: n - i]; dia[i:i + len(seg)] += seg
    fx = np.zeros(n, np.float32)
    for (tt, arr, g) in sfx_events:
        i = max(0, int(tt * sr)); seg = (arr * g)[: n - i]; fx[i:i + len(seg)] += seg
    mb = np.zeros(n, np.float32); mb[: min(n, len(bed))] = bed[:n]
    last = max(ln.end for ln in tl.lines)
    out = C.clean_mix(dia, fx, mb, sr, tail_t=last + 0.15)[: int(tl.duration * sr)]
    sf.write(wav, out, sr)
    return wav


def timeline_only():
    global _CFG
    _CFG = PRESETS["after"]; core.FPS = _CFG["fps"]; _setup()
    print(f"dur {_TL.duration:.2f}")
    for k, (a, b) in sorted(_TL.marks.items(), key=lambda kv: kv[1][0]):
        print(f"  {k:10s} {a:6.2f} {b:6.2f}")


def main(mod):
    global EP, _CFG
    EP = mod
    if sys.argv[1] == "frame":
        _CFG = PRESETS["after"]; core.FPS = _CFG["fps"]; _setup()
        for i in range(2, len(sys.argv) - 1, 1):
            pass
        ts = sys.argv[2].split(","); outp = sys.argv[3]
        for tstr in ts:
            b = _frame_q(int(round(float(tstr) * _CFG["fps"])))
            arr = np.frombuffer(b, np.uint8).reshape(H, W, 4)[..., [2, 1, 0]]
            p = outp if len(ts) == 1 else outp.replace(".png", f"_{float(tstr):05.2f}.png")
            Image.fromarray(arr, "RGB").save(p)
        print("frames ok, dur", round(_TL.duration, 2))
    elif sys.argv[1] == "tl":
        timeline_only()
    elif sys.argv[1] == "vo":                             # export the narration wavs: vo <dir>
        import shutil
        _CFG = PRESETS["after"]; core.FPS = _CFG["fps"]; _setup()
        os.makedirs(sys.argv[2], exist_ok=True)
        for k in dict.fromkeys(_USED):
            shutil.copy(os.path.join(core.CACHE, k + ".wav"), sys.argv[2])
        if hasattr(EP, "STAGE"):
            EP.STAGE.export_words(_TL, sys.argv[2])         # real word times (captions, beats), committed with the wavs
        print("vo ->", sys.argv[2], len(set(_USED)), "lines")
    else:
        build(sys.argv[1], sys.argv[2])


def fill_b2(kf, tl, extra=(), limit=2.3):
    """Add gentle camera pushes (+5% zoom on the current framing) inside any stretch longer than
    `limit` seconds without a camera key, an event or a new line, so B2 (<= 2.5 s) holds.
    Existing keyframes are kept unchanged."""
    out = sorted(kf)
    pts = sorted(set([0.0] + [k[0] for k in out if k[0] <= tl.duration] + list(extra)
                     + [ln.start for ln in tl.lines] + [tl.duration]))
    for a, b in zip(pts, pts[1:]):
        n = int((b - a) // limit)
        for j in range(1, n + 1):
            tm = a + (b - a) * j / (n + 1)
            prev = max((k for k in out if k[0] <= tm), key=lambda k: k[0], default=out[0])
            out.append((tm, prev[1] * 1.05, prev[2], prev[3]))
            out.sort()
    return out
