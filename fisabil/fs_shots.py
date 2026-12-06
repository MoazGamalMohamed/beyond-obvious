# -*- coding: utf-8 -*-
"""فى سبيل العلم — shared shot helpers for episode modules (camera, characters with idle life, transitions, FX).
Episode modules (eps/FS_*.py) build their shots from these + the cartoon kit (fs_cartoon)."""
import math, random
import cairo
import fs_cartoon as C
from fs_cartoon import (W, H, INK, WHITE, GOLD, GOLD_D, GOLD_L, CYAN, CYAN_D, NAVY, RED, PINK, GREEN_T, BLUE_T,
                        clamp, lerp, prog, ease, ease_out, ease_in, back, mix, ellipse, rrect, fill_ink)

GROUND = 1330          # feet line for full-body shots (captions sit below, inside the platform-safe zone)
CAP_Y = 1520

def kick(t, t0, amp=0.06, dec=7.0):
    d = t - t0
    if d < 0:
        return 0.0
    return amp * min(1.0, d / 0.05) * math.exp(-d * dec)


def shake_xy(t, amt):
    if amt <= 0.001:
        return 0.0, 0.0
    return (amt * 16 * (math.sin(t * 53.0) + 0.6 * math.sin(t * 97.0 + 1.3)),
            amt * 16 * (math.sin(t * 61.0 + 0.7) + 0.6 * math.sin(t * 89.0 + 2.1)))


def camera(ctx, t, zoom=1.0, cx=W / 2, cy=H / 2, shake=0.0, rot=0.0):
    """zoom about (cx,cy); never shows past the world edges (overscan when shaking)."""
    zoom = max(1.0, zoom) * (1.0 + 0.035 * min(1.0, shake))
    hw, hh = W / (2 * zoom), H / (2 * zoom)
    cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
    sx, sy = shake_xy(t, shake)
    ctx.translate(W / 2 + sx, H / 2 + sy); ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)


def char(ctx, who, x, y, flip=False, **kw):
    """character with an always-alive layer: idle sway + talk bounce (nobody ever stands frozen)."""
    t = kw.get("t", 0.0); talk = kw.get("talk", 0.0); sd = 0.0 if who == "P" else 1.7
    if not kw.get("eyes_only") and kw.get("run") is None:
        kw["lean"] = kw.get("lean", 0.0) + 0.035 * math.sin(t * 2.1 + sd) + 0.04 * talk * math.sin(t * 9 + sd)
        kw["squash"] = kw.get("squash", 0.0) + 0.035 * talk * math.sin(t * 17 + sd)
        kw["hop"] = kw.get("hop", 0.0) + 0.06 * talk * abs(math.sin(t * 8.5 + sd))
    if flip:
        ctx.save(); ctx.translate(x, 0); ctx.scale(-1, 1); C.character(ctx, who, 0, y, **kw); ctx.restore()
    else:
        C.character(ctx, who, x, y, **kw)


def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def cloud(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, dy, r in ((-60, 10, 48), (0, -15, 62), (62, 8, 46), (20, 22, 50), (-25, 25, 44)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.new_sub_path()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.restore()


def bg_sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.42, 0.72, 0.98); g.add_color_stop_rgb(0.7, 0.8, 0.93, 1.0)
    g.add_color_stop_rgb(1, 0.92, 0.97, 1.0); ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    for k, (x0, y0, s, v) in enumerate(((100, 520, 1.2, 18), (760, 720, 1.5, 12), (420, 980, 1.0, 22), (980, 1150, 1.3, 15))):
        cloud(ctx, (x0 + t * v) % (W + 300) - 150, y0, s, 0.9)
    ctx.rectangle(0, GROUND - 10, W, H); ctx.set_source_rgb(0.55, 0.82, 0.45); ctx.fill()        # grass strip
    ctx.move_to(0, GROUND - 10); ctx.line_to(W, GROUND - 10); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def flash(ctx, a, col=WHITE):
    if a > 0.003:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*col, a); ctx.fill()


def wipe(ctx, k, d=1, col1=GOLD, col2=CYAN):
    """full-cover slanted panel wipe; covers the whole frame at k=0.5 (the cut)."""
    if k <= 0 or k >= 1:
        return
    sl = 420
    x = lerp(W + sl + 40, -W - sl - 40, ease(k)) if d > 0 else lerp(-W - sl - 40, W + sl + 40, ease(k))
    for j, (col, wd) in enumerate(((col2, 140), (col1, W + 2 * sl))):
        off = (j * 150) * d
        ctx.save(); ctx.translate(x + off, 0)
        ctx.move_to(0, 0); ctx.line_to(wd, 0); ctx.line_to(wd - sl, H); ctx.line_to(-sl, H); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()


def stink_lines(ctx, x, y, t, a=1.0):
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        xx = x + (k - 1) * 70; yy = y - ph * 160
        ctx.move_to(xx, yy)
        for j in range(1, 6):
            ctx.line_to(xx + (14 if j % 2 else -14), yy - j * 18)
        ctx.set_source_rgba(0.35, 0.65, 0.25, a * (1 - ph)); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def fly(ctx, x, y, t, seed):
    ang = t * 6 + seed; fx = x + 90 * math.cos(ang) + 30 * math.sin(t * 13 + seed); fy = y + 50 * math.sin(ang * 1.3)
    ctx.arc(fx, fy, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for s in (-1, 1):
        ellipse(ctx, fx + s * 9, fy - 10, 9, 5 + 3 * abs(math.sin(t * 60))); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()


def big_number(ctx, n_zero, x, y, px, a=1.0):
    s = "١" + "٠" * n_zero
    C.ar_draw(ctx, s, x, y, px, GOLD, 6, INK, alpha=a)



# ------------------------------------------------------------------ reusable shot templates
def closeup(ctx, s, who, mood="shock", bg=(RED, GOLD), arms="up", sticker=None, size=2.0, shake=0.3, **kw):
    """big reaction close-up on a comic burst; sticker=(text, word_index) pops an impact star on that word."""
    t, lt = s.t, s.lt
    ctx.save(); camera(ctx, t, 1.0 + kick(lt, 0.0, 0.08, 5), 540, 1000, shake=shake * (1 - prog(lt, 0, 0.7)))
    C.bg_burst(ctx, t, bg[0], bg[1], cy=900)
    char(ctx, who, 540, 1420, s=size, t=t, mood=mood, talk=s.talk(who), arms=arms, **kw)
    ctx.restore()
    if sticker:
        C.impact_star(ctx, 540, 560, 220, lt, s.w(sticker[1]) if sticker[1] is not None else 0.0, text=sticker[0],
                      dur=1.1)


def narrator(ctx, s, who="P", left=True, mood="smug"):
    """small presenter in a lower corner pointing at the explainer scene (clear of the captions)."""
    if left:
        char(ctx, who, 150, 1400, s=0.8, t=s.t, mood=mood, talk=s.talk(who), arms="point", look=(0.6, -0.4))
    else:
        char(ctx, who, 930, 1400, s=0.8, t=s.t, mood=mood, talk=s.talk(who), arms="point", flip=True, look=(-0.6, -0.5))


def pop_in(ctx, s, word, x, y, painter, dur=None):
    """scale-pop a prop in on a given word (back-eased), optional fade-out after dur seconds."""
    k = prog(s.lt, s.w(word) - 0.05, s.w(word) + 0.3)
    if k <= 0:
        return
    a = 1.0 if dur is None else 1 - prog(s.lt, s.w(word) + dur, s.w(word) + dur + 0.2)
    if a <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(max(1e-3, back(k)), max(1e-3, back(k)))
    painter(ctx)
    ctx.restore()
