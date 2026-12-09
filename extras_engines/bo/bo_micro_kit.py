"""Shared helpers for the Beyond Obvious 6-7 s micro shorts (January 2027 set, BO-M08..M16).

Each micro is: question on screen at frame 0 (hook badge + the scene already visible), the number,
one plain why-line, a 1.5 s follow chip (from Feb 2027), loop back to frame 0. These helpers keep every micro on the same look:
a scene card in the upper half, big animated numbers, clean labels, no overlap with the hook badge
(badge occupies y ~150-370 until META["hook_out"]).
"""
import math
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

CY = 700          # scene centre (below the hook badge)

# February 2027 onward (moaz, Dec 8): every micro ends with a ~1.5 s follow chip right after the
# payoff, tied to a reason, then loops. Spread into META:  META = dict(id=..., cap_y=1330, ..., **K.NUDGE)
# (do not also pass tail or nudge*: NUDGE sets them; use {**K.NUDGE, "nudge_y": 1400} if cap_y differs). For an open loop, override the text with a tease
# of the next BO micro, e.g. nudge="Next: why the sea is salty". The first comment (a question or
# tease, never a subscribe link) goes in the manifest's first_comment field.
# clean_audio=True (from Feb 2027): tonal SFX, slow duck, bed -15/-24 dB re voice, band-limited bed,
# then audio_qa_micro.py runs on the final mp4 and the build fails if the mix is noisy.
NUDGE = dict(nudge="New weird fact every day", nudge_len=1.5, nudge_gap=0.1, nudge_y=1330, nudge_k=1.3,
             tail=1.3, clean_audio=True)
SKY = ((0.80, 0.91, 1.00), (0.95, 0.98, 1.00))


def words(tl):
    """{(line_id, word_lower): start_time} for every narrated word."""
    wt = {}
    for ln in tl.lines:
        for w in ln.words:
            wt.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'\"").lower()), w[1])
    return wt


def seg(tl, lid):
    return tl.marks[lid]


def std_cam(tl, beats, z0=1.16, zp=1.24, y=620):
    """Gentle push on each beat time in `beats`, back out at the end (loops cleanly)."""
    kf = [(0.0, z0, 540, y)]
    for b in beats:
        kf += [(b - 0.05, zp, 540, y - 20)]
    kf += [(tl.duration + 1, z0, 540, y)]
    kf.sort(key=lambda k: k[0])
    return B.fill_b2(kf, tl, beats, limit=1.8)


def std_cast(t, tl, q_pose=("shocked", "up"), a_pose=("happy", "chin"), w_pose=("neutral", "present"),
             p_q=("smug", "hips"), p_a=("smug", "point_l"), p_w=("neutral", "point_l")):
    a0 = seg(tl, "a")[0]; w0 = seg(tl, "why")[0]
    if t < a0:
        (nm, npo), (pm, ppo) = q_pose, p_q
    elif t < w0:
        (nm, npo), (pm, ppo) = a_pose, p_a
    else:
        (nm, npo), (pm, ppo) = w_pose, p_w
    return {"n": dict(x=300, s=0.62, mood=nm, pose=npo, look=(0.4, -0.7)),
            "p": dict(x=800, s=0.62, mood=pm, pose=ppo)}


def fmt(v):
    return f"{int(round(v)):,}"


def count_up(t, t0, t1, v0, v1):
    k = ease_out(prog(t, t0, t1))
    return lerp(v0, v1, k)


def big_number(ctx, s, x, y, size, k=1.0, fg=WHITE, stroke=INK, rot=-0.03, sub=None, sub_bg=YELLOW):
    """A large outlined number with an optional pill sub-label under it."""
    if k < 0.03:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    D.text(ctx, s, 0, 0, size, fg, stroke, sw=size * 0.14)
    if sub:
        D.label(ctx, sub, 0, size * 0.78, int(size * 0.36), INK, sub_bg)
    ctx.restore()


def panel(ctx, x, y, w, h, fill=(1.0, 0.99, 0.94), r=40, lw=8, alpha=1.0):
    D.rrect(ctx, x - w / 2, y - h / 2, w, h, r)
    ctx.set_source_rgba(0, 0, 0, 0.18 * alpha); ctx.fill()
    D.rrect(ctx, x - w / 2 - 6, y - h / 2 - 8, w, h, r)
    ctx.set_source_rgba(*fill, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(lw); ctx.stroke()


def thermo(ctx, x, y, h, frac, col=RED, alpha=1.0, w=56):
    """Thermometer: bulb at (x, y), tube up by h, filled to `frac` (0..1)."""
    r = w * 0.85
    D.rrect(ctx, x - w / 2, y - h, w, h, w / 2)
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(7); ctx.stroke()
    fh = max(0.0, min(1.0, frac)) * (h - w * 0.6)
    D.rrect(ctx, x - w / 2 + 12, y - fh - w * 0.3, w - 24, fh + w * 0.3, (w - 24) / 2)
    ctx.set_source_rgba(*col, alpha); ctx.fill()
    ctx.arc(x, y + r * 0.55, r, 0, 2 * math.pi)
    ctx.set_source_rgba(*col, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(7); ctx.stroke()
    for i in range(1, 6):                                       # tick marks
        yy = y - h * i / 6
        ctx.move_to(x + w / 2, yy); ctx.line_to(x + w / 2 + 16, yy)
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke()


def glow(ctx, x, y, r, col=(1, 0.95, 0.6), a=0.6):
    import cairo
    g = cairo.RadialGradient(x, y, r * 0.05, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def arrow(ctx, x0, y0, x1, y1, col=INK, lw=8, head=26, alpha=1.0):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    ctx.set_source_rgba(*col, alpha); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45))
    ctx.line_to(x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))
    ctx.close_path(); ctx.fill()


def fade_out_end(t, tl, d=0.25):
    return 1 - ease(prog(t, tl.duration - d, tl.duration))
