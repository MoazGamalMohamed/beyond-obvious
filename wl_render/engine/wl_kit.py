"""What If Lab — story-driven short engine (host: WATT, the lightbulb).

The new WL format (replaces the Kiki & Bruno standing-still quiz):
  * a fascinating question, answered as a short self-contained STORY;
  * WATT, a single curious lab-mascot host (a lightbulb = a pun on the unit of
    power), distinct from every other brand's cast;
  * real motion on every beat: camera push-ins/pans, animated motion-graphics
    (an exponential climb, a map, ticking clocks, a spinning globe);
  * an original score that RISES into the reveal (music_wl.py);
  * a strong curiosity-gap hook in the first frame; a loop line + comment at the end.

An EPISODE is a tiny Python module exposing:
    META  = dict(id, title, hook, comment, bpm, peak="markname", cta_t=..)
    SCRIPT = [ ("watt","line",{opts}), ("wait",secs,{id}), ("mark","name"), ... ]
    draw(ctx, t, tl)   # paints the WORLD for time t (uses the primitives below)
    SFX = [ ("mark_or_number", "whoosh"|"ding"|..), ... ]   # optional, baked to score

Render:   python render.py <episode_module>   (see render.py)
"""
import os, sys, math, json, argparse, subprocess
import multiprocessing as mp
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core, draw as D, music_wl as M
from core import W, H, SR, FPS, prog, ease, ease_out, ease_out_back, clamp, lerp
from draw import INK, WHITE, GOLD, TEAL, CORAL, CREAM, YELLOW, SKY

# ---------------- WL lab palette (distinct from BO cream/gold & IZ) ----------
LAB_TOP = (0.12, 0.15, 0.30)
LAB_BOT = (0.05, 0.06, 0.13)
GRID    = (0.40, 0.62, 0.95)
BULB_ON = (1.00, 0.86, 0.34)
BULB_OFF= (0.80, 0.84, 0.90)
GLASS   = (0.84, 0.93, 1.00)
METAL   = (0.60, 0.63, 0.70)
GLOW    = (1.00, 0.92, 0.52)
MOONC   = (0.90, 0.92, 0.80)


# ============================ backgrounds ============================
def grid_bg(ctx, t, c0=LAB_TOP, c1=LAB_BOT, drift=18.0):
    D.vgrad(ctx, c0, c1, 0, H)
    off = (t * drift) % 90
    ctx.set_line_width(1.5)
    ctx.set_source_rgba(*GRID, 0.10)
    x = -90 + off
    while x < W:
        ctx.move_to(x, 0); ctx.line_to(x, H); x += 90
    y = -90 + off
    while y < H:
        ctx.move_to(0, y); ctx.line_to(W, y); y += 90
    ctx.stroke()


def vignette(ctx, strength=0.34):
    rg = __import__("cairo").RadialGradient(W / 2, H * 0.44, 260, W / 2, H * 0.44, H * 0.75)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    rg.add_color_stop_rgba(1, 0, 0, 0, strength)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()


def starfield(ctx, t, n=90, alpha=1.0):
    for i in range(n):
        x = (i * 137.5) % W
        y = (i * 311.7 + 40 * math.sin(i)) % H
        r = 1.2 + (i % 3) * 0.9
        tw = 0.5 + 0.5 * math.sin(t * 1.7 + i)
        ctx.arc(x, y, r, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, alpha * (0.3 + 0.5 * tw)); ctx.fill()


# ============================ camera ============================
def cam_kf(t, kfs):
    """Interpolate camera keyframes [(time, zoom, fx, fy), ...] (eased)."""
    if t <= kfs[0][0]:
        return kfs[0][1:]
    for a, b in zip(kfs, kfs[1:]):
        if a[0] <= t <= b[0]:
            k = ease(prog(t, a[0], b[0]))
            return tuple(lerp(a[1 + i], b[1 + i], k) for i in range(3))
    return kfs[-1][1:]


def cam_push(ctx, zoom, fx, fy, shake=(0.0, 0.0)):
    ctx.save()
    ctx.translate(W / 2 + shake[0], H / 2 + shake[1])
    ctx.scale(zoom, zoom)
    ctx.translate(-fx, -fy)


# ============================ WATT the lightbulb ============================
def idea_rays(ctx, cx, cy, t, a=1.0, R=150):
    if a <= 0:
        return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * 0.5)
    for i in range(12):
        ang = i * math.pi / 6
        r0, r1 = R * 0.9, R * (1.25 + 0.12 * math.sin(t * 6 + i))
        ctx.move_to(r0 * math.cos(ang), r0 * math.sin(ang))
        ctx.line_to(r1 * math.cos(ang), r1 * math.sin(ang))
    ctx.set_source_rgba(*GLOW, 0.55 * a); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def watt(ctx, x, y, s=1.0, t=0.0, mouth=0.0, mood="happy", look=(0, 0), pose="rest",
         flip=False, lit=1.0, squash=0.0):
    """WATT: a friendly lightbulb. (x,y) = point between the feet.
    lit in [0,1] fades the glow / warm colour (off = pale glass)."""
    import cairo
    breathe = 0.02 * math.sin(t * 2 * math.pi * 0.8)
    sy = 1 + breathe + squash
    sx = 1 - 0.6 * (breathe + squash)
    bulbc = tuple(BULB_OFF[i] * (1 - lit) + BULB_ON[i] * lit for i in range(3))

    # soft glow halo (screen space, behind everything, before the local transform)
    if lit > 0.05:
        gx, gy = x, y - 250 * s
        rg = cairo.RadialGradient(gx, gy, 20, gx, gy, 260 * s)
        rg.add_color_stop_rgba(0, *GLOW, 0.45 * lit)
        rg.add_color_stop_rgba(1, *GLOW, 0.0)
        ctx.arc(gx, gy, 260 * s, 0, 2 * math.pi); ctx.set_source(rg); ctx.fill()
    if mood == "idea":
        idea_rays(ctx, x, y - 250 * s, t, a=lit, R=150 * s)

    ctx.save(); ctx.translate(x, y - 6 * mouth * s); ctx.rotate(0.0)
    ctx.scale(s * sx * (-1 if flip else 1), s * sy)

    # feet
    for fx in (-42, 42):
        ctx.save(); ctx.translate(fx, -6); ctx.scale(30, 13); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, INK, lw=2)
    # arms
    la, ra = D.ARM_POSES.get(pose, D.ARM_POSES["rest"])
    shoulders = ((-70, -150), (70, -150))
    for (sx0, sy0), (dx, dy) in zip(shoulders, (la, ra)):
        wig = 6 * math.sin(t * 6 + sx0) if pose in ("up", "shrug", "wave") else 0
        D._arm(ctx, sx0, sy0, sx0 + dx, sy0 + dy + wig, METAL, 0.85)

    # screw base (metal) under the bulb
    ctx.move_to(-56, -92); ctx.line_to(56, -92); ctx.line_to(44, -168); ctx.line_to(-44, -168)
    ctx.close_path()
    g = cairo.LinearGradient(0, -168, 0, -92)
    g.add_color_stop_rgb(0, *[min(1, c * 1.15) for c in METAL]); g.add_color_stop_rgb(1, *[c * 0.8 for c in METAL])
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for yy in (-110, -130, -150):                       # thread ridges
        ctx.move_to(-52 + (yy + 92) * 0.16, yy); ctx.line_to(52 - (yy + 92) * 0.16, yy)
        ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(4); ctx.stroke()

    # glass bulb
    ctx.arc(0, -258, 132, 0, 2 * math.pi)
    g = cairo.RadialGradient(-40, -300, 20, 0, -258, 160)
    top = tuple(min(1, c * 1.12 + 0.06) for c in bulbc)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bulbc)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # filament (little glow coil) behind the face, dim
    ctx.save(); ctx.set_line_width(5); ctx.set_source_rgba(*GLOW, 0.5 + 0.4 * lit)
    ctx.move_to(-26, -205)
    ctx.curve_to(-26, -232, -10, -232, 0, -214)
    ctx.curve_to(10, -232, 26, -232, 26, -205)
    ctx.stroke(); ctx.restore()
    # highlight
    ctx.save(); ctx.translate(-56, -308); ctx.rotate(-0.5); ctx.scale(26, 14)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

    # face on the bulb
    lk = (-look[0], look[1]) if flip else look
    D._eyes(ctx, 50, -278, 34, 42, lk, D._blink(t, 0.6), mood if mood != "idea" else "happy", 1.0)
    D._brows(ctx, 50, -278, 34, 42, mood if mood != "idea" else "happy", 1.0)
    D._mouth(ctx, 0, -200, mouth, mood if mood != "idea" else "happy", 1.0, w=40)
    ctx.restore()


# ============================ scientific-number helper ============================
_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sci(x, sig=1):
    """'4.4e5' -> '4.4x10^5' with a unicode superscript exponent."""
    s = f"{x:.{sig}e}"
    m, e = s.split("e")
    e = str(int(e))
    return f"{m}×10{e.translate(_SUP)}"


# ============================ exponential "doubling" graph ============================
PAPER_M = 1e-4          # 0.1 mm sheet
MOON_M = 3.844e8        # 384,400 km
_LO = math.log10(PAPER_M)
_HI = math.log10(4.4e8)         # fold 42 ~ 4.4e5 km
_YB, _YT = 1500, 360


def _logy(log10m):
    return lerp(_YB, _YT, clamp((log10m - _LO) / (_HI - _LO)))


def thick_m(n):
    return PAPER_M * 2.0 ** n


def thick_str(n):
    m = thick_m(n)
    if m < 1:
        return f"{m*1000:.1f} mm"
    if m < 1000:
        return f"{m:.0f} m"
    km = m / 1000.0
    if km < 1e4:
        return f"{km:,.0f} km"
    return f"{sci(km)} km"


MILES = [  # (fold, label)   milestones on the climb
    (14, "YOU  (1.6 m)"),
    (20, "30-storey tower  (~105 m)"),
    (30, "edge of space  (107 km)"),
    (42, "THE MOON  (3.8×10⁵ km)"),
]


def doubling_graph(ctx, t, n_fold, flash=0.0):
    """Animated exponential climb. n_fold is the (fractional) current fold count."""
    xa = 150                                   # axis x
    # axis
    ctx.move_to(xa, _YT - 40); ctx.line_to(xa, _YB + 10)
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); ctx.stroke()
    # milestones
    for fold, lab in MILES:
        y = _logy(math.log10(thick_m(fold)))
        on = n_fold >= fold - 0.3
        ctx.move_to(xa - 16, y); ctx.line_to(W - 70, y)
        ctx.set_source_rgba(*(GOLD if on else WHITE), 0.75 if on else 0.22)
        ctx.set_line_width(3 if on else 2); ctx.stroke()
        D.label(ctx, lab, xa + 290, y, size=40,
                fg=INK, bg=GOLD if on else (0.8, 0.84, 0.9), alpha=1.0 if on else 0.65)
    # moon icon at top
    my = _logy(math.log10(MOON_M))
    ctx.arc(W - 150, my, 54, 0, 2 * math.pi); ctx.set_source_rgb(*MOONC); ctx.fill()
    for (cxk, cyk, rk) in ((-18, -8, 12), (16, 10, 9), (0, 20, 7)):
        ctx.arc(W - 150 + cxk, my + cyk, rk, 0, 2 * math.pi)
        ctx.set_source_rgba(0.72, 0.74, 0.62, 0.8); ctx.fill()
    # the climbing bar
    yc = _logy(math.log10(thick_m(n_fold)))
    gcol = GOLD
    ctx.rectangle(xa - 22, yc, 44, _YB - yc)
    import cairo
    g = cairo.LinearGradient(0, _YB, 0, yc)
    g.add_color_stop_rgba(0, *CORAL, 0.9); g.add_color_stop_rgba(1, *gcol, 0.95)
    ctx.set_source(g); ctx.fill()
    ctx.arc(xa, yc, 16, 0, 2 * math.pi); ctx.set_source_rgb(*gcol); ctx.fill()
    # readout
    D.label(ctx, f"Fold {int(round(n_fold))}", xa + 150, yc - 2, size=46, fg=INK, bg=WHITE)
    D.label(ctx, thick_str(n_fold), xa + 150, yc + 58, size=42, fg=WHITE, bg=INK)
    if flash > 0:
        D.sparks(ctx, W - 150, my, t, t - 0.001, dur=0.6, n=16, s=1.4)


# ============================ arctic map (Diomede) ============================
def _flag(ctx, cx, cy, kind, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    D.rrect(ctx, -34, -22, 68, 44, 5)
    if kind == "US":
        ctx.set_source_rgb(0.90, 0.93, 1.0); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        for i, yy in enumerate(range(-18, 22, 8)):
            ctx.rectangle(-34, yy, 68, 4); ctx.set_source_rgba(0.80, 0.16, 0.22, 0.9); ctx.fill()
        ctx.rectangle(-34, -22, 30, 22); ctx.set_source_rgb(0.15, 0.22, 0.55); ctx.fill()
    else:  # RU: white / blue / red bands
        for i, col in enumerate(((1, 1, 1), (0.1, 0.25, 0.65), (0.78, 0.12, 0.16))):
            ctx.rectangle(-34, -22 + i * 15, 68, 15); ctx.set_source_rgb(*col); ctx.fill()
        D.rrect(ctx, -34, -22, 68, 44, 5); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def clock(ctx, cx, cy, r, hour, minute, label, t, tick=0.0):
    import cairo
    ctx.arc(cx, cy, r, 0, 2 * math.pi); D.fill_stroke(ctx, CREAM, lw=6)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a))
        ctx.line_to(cx + (r - 20) * math.cos(a), cy + (r - 20) * math.sin(a))
        ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(3); ctx.stroke()
    ha = (hour % 12 + minute / 60.0) * math.pi / 6 - math.pi / 2
    ma = (minute / 60.0) * 2 * math.pi - math.pi / 2 + tick * 0.4
    ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.5 * math.cos(ha), cy + r * 0.5 * math.sin(ha))
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.75 * math.cos(ma), cy + r * 0.75 * math.sin(ma))
    ctx.set_source_rgb(*CORAL); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(cx, cy, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    D.label(ctx, label, cx, cy + r + 34, size=36, fg=INK, bg=WHITE)


def measure(ctx, x0, x1, y, txt):
    ctx.move_to(x0, y - 16); ctx.line_to(x0, y + 16)
    ctx.move_to(x1, y - 16); ctx.line_to(x1, y + 16)
    ctx.move_to(x0, y); ctx.line_to(x1, y)
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(4); ctx.stroke()
    D.label(ctx, txt, (x0 + x1) / 2, y - 44, size=40, fg=INK, bg=TEAL)


def island(ctx, cx, cy, rx, ry, label):
    import cairo
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    g = cairo.LinearGradient(cx, cy - ry, cx, cy + ry)
    g.add_color_stop_rgb(0, 0.96, 0.98, 1.0); g.add_color_stop_rgb(1, 0.68, 0.78, 0.90)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(0.55, 0.70, 0.9, 1.0); ctx.set_line_width(5); ctx.stroke()
    D.label(ctx, label, cx, cy + ry + 30, size=34, fg=INK, bg=WHITE)


def date_line(ctx, x, t):
    """Shimmering dashed International Date Line."""
    ctx.save(); ctx.set_dash([18, 16], (t * 40) % 34)
    ctx.move_to(x, 40); ctx.line_to(x, H - 40)
    ctx.set_source_rgba(*GOLD, 0.9); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    D.label(ctx, "International Date Line", x, 150, size=34, fg=INK, bg=GOLD)


def globe(ctx, cx, cy, r, t, hotspot_ang=0.0):
    import cairo
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.2, cx, cy, r)
    g.add_color_stop_rgb(0, 0.30, 0.62, 0.92); g.add_color_stop_rgb(1, 0.10, 0.30, 0.6)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    for k in range(-2, 3):                                  # drifting land blobs
        bx = cx + ((k * 70 + t * 22) % (2 * r + 120) - r - 60)
        ctx.arc(bx, cy + k * 34, 46 - abs(k) * 6, 0, 2 * math.pi)
        ctx.set_source_rgba(0.45, 0.75, 0.42, 0.9); ctx.fill()
    ctx.restore()
    hx = cx + r * 0.55 * math.cos(hotspot_ang)
    hy = cy - r * 0.45
    pr = 10 + 5 * math.sin(t * 5)
    ctx.arc(hx, hy, pr, 0, 2 * math.pi); ctx.set_source_rgb(*CORAL); ctx.fill()
    D.sparks(ctx, hx, hy, t, t - 0.001, dur=0.5, n=8, s=0.6)


# ============================ HUD / overlays ============================
def no_emoji(s):
    return "".join(c for c in s if ord(c) < 0x2500 or c in "×⁰¹²³⁴⁵⁶⁷⁸⁹")


def brand_tag(ctx):
    D.font(ctx, 34)
    s = "WHAT IF LAB"
    w = D.text_w(ctx, s) + 90
    D.rrect(ctx, 40, H - 92, w, 56, 28); ctx.set_source_rgba(*INK, 0.55); ctx.fill()
    ctx.arc(74, H - 64, 15, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()   # bulb dot
    D.text(ctx, s, 40 + 44 + (w - 44) / 2, H - 64, 34, WHITE, align="center")


def comment_cta(ctx, t, t0, txt):
    if t < t0:
        return
    a = ease_out_back(prog(t, t0, t0 + 0.4))
    if a < 0.03:                                  # scale(0) guard
        return
    ctx.save(); ctx.translate(W / 2, 1300); ctx.scale(a, a)
    D.label(ctx, no_emoji(txt), 0, 0, size=46, fg=INK, bg=YELLOW)
    ctx.restore()


def _cover_banner(ctx, s, y=300):
    lines = s.split("\n")
    size = 94
    D.font(ctx, size)
    w = max(D.text_w(ctx, l) for l in lines) + 84
    h = size * 1.18 * len(lines) + 46
    ctx.save(); ctx.translate(W / 2, y); ctx.rotate(-0.02)
    D.rrect(ctx, -w / 2, -h / 2, w, h, 38); ctx.set_source_rgba(*INK, 0.93); ctx.fill()
    for i, l in enumerate(lines):
        yy = -h / 2 + 24 + size * 1.18 * (i + 0.5)
        D.text(ctx, l, 0, yy, size, GOLD if i == len(lines) - 1 else WHITE)
    ctx.restore()


def make_cover(ep, path):
    """Render a single bold, character-driven cover frame -> jpg (playbook rule)."""
    global _EP, _TL, _META
    _EP = ep; _META = dict(ep.META)
    _TL = core.Timeline(ep.SCRIPT, lead_in=0.35, default_gap=0.18, tail=1.0)
    t0, line = _META.get("cover", (0.0, ""))
    surf, ctx = D.new_surface()
    if hasattr(ep, "cover"):
        ep.cover(ctx)
    else:
        ep.draw(ctx, t0, _TL)
    _cover_banner(ctx, no_emoji(line))
    brand_tag(ctx)
    surf.flush()
    png = path + ".png"; surf.write_to_png(png)
    from PIL import Image
    Image.open(png).convert("RGB").save(path, quality=92)
    os.remove(png)
    print(f"OK  cover -> {path}")
    return path


# ============================ render driver ============================
_EP = None
_TL = None
_META = None


def _hud(ctx, t, tl, meta):
    vignette(ctx, 0.10)
    D.hook_banner(ctx, no_emoji(meta["hook"]), t, 0.25, meta.get("hook_out", 2.7), y=300)
    D.captions(ctx, tl, t, y=meta.get("cap_y", 1150), size=74)
    brand_tag(ctx)
    if "comment" in meta and "cta_t" in meta:
        comment_cta(ctx, t, meta["cta_t"], meta["comment"])


def _frame(i):
    t = i / FPS
    surf, ctx = D.new_surface()
    _EP.draw(ctx, t, _TL)
    _hud(ctx, t, _TL, _META)
    surf.flush()
    return bytes(surf.get_data())


def _mix(tl, music_bed, sfx_events, wav):
    n = int(tl.duration * SR) + SR
    dia = np.zeros(n, np.float32)
    for ln in tl.lines:
        i = int(ln.start * SR); seg = ln.audio[: n - i]; dia[i:i + len(seg)] += seg
    fx = np.zeros(n, np.float32)
    for (tt, arr, g) in sfx_events:
        i = int(tt * SR); seg = (arr * g)[: n - i]; fx[i:i + len(seg)] += seg
    mb = np.zeros(n, np.float32); mb[: min(n, len(music_bed))] = music_bed[:n]
    env = np.abs(dia); k = int(0.09 * SR)
    env = np.convolve(env, np.ones(k) / k, mode="same")
    duck = 1.0 - 0.65 * np.clip(env / 0.03, 0, 1)         # music ducks under narration
    out = dia + 0.5 * fx + mb * duck
    out = out[: int(tl.duration * SR)]
    m = np.max(np.abs(out)) + 1e-9
    if m > 0.98:
        out = out / m * 0.98
    sf.write(wav, out, SR)
    return wav


def render(ep, out_mp4, workers=4):
    global _EP, _TL, _META
    _EP = ep
    _META = dict(ep.META)
    _TL = core.Timeline(ep.SCRIPT, lead_in=0.35, default_gap=0.18, tail=1.0)
    dur = _TL.duration
    if _META.get("cta_mark") in _TL.marks:
        _META["cta_t"] = _TL.s(_META["cta_mark"])
    peak_t = _TL.s(_META["peak"]) if _META.get("peak") in _TL.marks else dur * 0.65
    bed = M.bed(dur, peak_t, bpm=_META.get("bpm", 100))
    # resolve SFX events (mark name -> time, or absolute seconds)
    sfx = []
    gen = {"whoosh": M.whoosh(), "ding": M.ding(), "pop": M.pop(), "riser": M.riser(1.4),
           "ding_hi": M.ding(1760)}
    for (where, name) in getattr(ep, "SFX", []):
        tt = _TL.s(where) if where in _TL.marks else float(where)
        sfx.append((tt, gen.get(name, M.pop()), 0.8))
    wav = _mix(_TL, bed, sfx, out_mp4 + ".mix.wav")
    n = int(dur * FPS)
    os.makedirs(os.path.dirname(out_mp4) or ".", exist_ok=True)
    with mp.get_context("fork").Pool(workers) as pool:
        frames = pool.imap(_frame, range(n), chunksize=4)
        core.encode(frames, wav, out_mp4)
    os.remove(wav)
    print(f"OK  {dur:5.1f}s  {n} frames  peak@{peak_t:.1f}s  -> {out_mp4}")
    return out_mp4
