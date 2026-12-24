"""Shared helpers for the compact Idiom Zoo scene packs (IZ-008 onward)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog, ease_out_back
import draw as D
from draw import INK, WHITE


def backdrop(ctx, P, room=True):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    E.ground(ctx, P["floor"])
    if room:
        ctx.move_to(0, GROUND_Y); ctx.line_to(W, GROUND_Y)
        ctx.set_source_rgba(*INK, 0.18); ctx.set_line_width(5); ctx.stroke()


def pop(t, act="explain"):
    h0 = E._TL.act_start(act)
    h0 = t if h0 is None else h0
    return ease_out_back(prog(t, h0 - 0.1, h0 + 0.9))


_FIXED = {}   # Dec 7: the explain sign is drawn by the engine's HUD pass (screen space), not in the world,
             # so the explain camera (mid_k / mid_b / top punch-ins) never crops its text (VIRAL E2).


def sign(ctx, t, txt, col, y=470, w=620):
    _FIXED["sign"] = (txt, col, y, w)


def draw_fixed(ctx, t):
    """Called by iz_engine.draw_hud after the world pass of the same frame."""
    s = _FIXED.pop("sign", None)
    if s:
        txt, col, y, w = s
        E.signboard(ctx, W / 2, min(y, 390), [(txt, 50, col)], a=pop(t), w=min(w, 960))   # above the props at every zoom


def keep_in(ctx, x, y, rx, ry, m=22):
    """Move a pop-up (centre x, y; half-size rx, ry in user units) just far enough that the current
    camera shows all of it, m px clear of the frame edge. Stops close-ups cutting its text in half."""
    try:
        tg = ctx.get_target(); Wd, Hd = tg.get_width(), tg.get_height()
    except Exception:
        return x, y
    if Wd <= 0 or Hd <= 0:
        return x, y
    k = Wd / W                                   # supersample factor of the surface
    cx, cy = ctx.user_to_device(x, y)
    ex = max(abs(v) for v in (ctx.user_to_device_distance(rx, ry)[0], ctx.user_to_device_distance(rx, -ry)[0]))
    ey = max(abs(v) for v in (ctx.user_to_device_distance(rx, ry)[1], ctx.user_to_device_distance(rx, -ry)[1]))
    mm = m * k
    sx = max(0.0, mm + ex - cx) - max(0.0, cx + ex + mm - Wd)
    sy = max(0.0, mm + ey - cy) - max(0.0, cy + ey + mm - Hd)
    if cx + sx - ex < 330 * k and cy + sy - ey < (125 + m) * k:        # Dec 22: never under the IDIOM ZOO tag
        sy += (125 + m) * k - (cy + sy - ey)
    if sx == 0 and sy == 0:
        return x, y
    ux, uy = ctx.device_to_user_distance(sx, sy)
    return x + ux, y + uy


def burst(ctx, cx, cy, r, label, size=40, fill=(1.0, 0.93, 0.45), col=(0.86, 0.22, 0.24), n=11):
    cx, cy = keep_in(ctx, cx, cy, r, r)
    ctx.new_path()
    for i in range(2 * n):
        a = math.pi * i / n
        rr = r if i % 2 == 0 else r * 0.70
        ctx.line_to(cx + rr * math.cos(a), cy + rr * math.sin(a))
    ctx.close_path(); D.fill_stroke(ctx, fill, lw=6)
    D.text(ctx, label, cx, cy + size * 0.35, size, col, WHITE, sw=0)


def cloud(ctx, cx, cy, s, col=(0.55, 0.58, 0.66)):
    for dx, dy, r in ((-60, 10, 48), (0, -12, 62), (62, 8, 50), (14, 22, 44)):
        ctx.arc(cx + dx * s, cy + dy * s, r * s, 0, 2 * math.pi)
        ctx.set_source_rgb(*col); ctx.fill()


def zzz(ctx, t, x, y, n=3, size=46):
    for i in range(n):
        ph = (t * 0.5 + i / n) % 1.0
        D.text(ctx, "z", x + 40 * ph + i * 10, y - 140 * ph, size * (0.6 + 0.6 * ph), WHITE, INK, sw=3, alpha=1 - ph)


def duo(ctx, t, act, beat, gag, gag_dx=(-10, 0)):
    """gag = (bruno_mood, bruno_pose, bruno_look, kiki_mood, kiki_pose, kiki_look)."""
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        bm, bp, bl, km, kp, kl = gag
        E.bruno(ctx, t, bm, bp, bl, dx=gag_dx[0])
        E.kiki(ctx, t, km, kp, kl, dx=gag_dx[1])
    elif act == "hook":
        sway = 15 * math.sin(t * 1.8)
        E.bruno(ctx, t, "excited", "wave", (0, -0.1), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "both_up", (0, -0.1), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.35, -0.1), scale=0.92, dx=150, dy=12)
    else:
        sway = 8 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "wave", (0.2, 0), dy=bounce * 9, dx=-sway)
        E.kiki(ctx, t, "happy", "up", (0, 0), dy=bounce * 10, dx=sway)


# ---- anchors that follow the characters' own bob, so props held/worn stay attached ----
def bruno_at(t, rx, ry, dx=0, dy=0, s=1.06):
    m = E.mouth("bruno", t)
    bob = 5 * math.sin(t * 2 * math.pi * 0.7 + 1)
    return E.BRUNO_X + dx + rx * s, GROUND_Y + dy - 4 * m * s + bob * s + ry * s


def kiki_at(t, rx, ry, dx=0, dy=0, s=1.02):
    m = E.mouth("kiki", t)
    bob = 5 * math.sin(t * 2 * math.pi * 0.8)
    return E.KIKI_X + dx - rx * s, GROUND_Y + dy - 4 * m * s + bob * s + ry * s


def bruno_paw(t, pose, side=1, dx=0, dy=0, s=1.06):
    """Screen position of Bruno's paw (side=1 right/towards Kiki, -1 left) for a static pose."""
    la, ra = E.IZ.ARMS.get(pose, E.IZ.ARMS["rest"])
    ax, ay = ra if side > 0 else la
    return bruno_at(t, side * 92 + ax, -150 + ay, dx, dy, s)


def stars(ctx, t, beat=None, n=26, y1=900, seed=3):
    for i in range(n):
        x = (i * 397 + seed * 131) % W
        y = 120 + (i * 241 + seed * 53) % (y1 - 120)
        tw = 0.55 + 0.45 * math.sin(t * (2 * math.pi / beat if beat else 2.0) + i)
        r = 4 + (i % 3) * 2.5
        ctx.arc(x, y, r * (0.7 + 0.5 * tw), 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.97, 0.80, 0.45 + 0.55 * tw); ctx.fill()


def disc(ctx, x, y, r, col, lw=7):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=lw)


def sun(ctx, t, x, y, r=110, col=(1.0, 0.84, 0.30), rays=10):
    for k in range(rays):
        a = k * 2 * math.pi / rays + t * 0.4
        ctx.move_to(x + (r + 30) * math.cos(a), y + (r + 30) * math.sin(a))
        ctx.line_to(x + (r + 80) * math.cos(a), y + (r + 80) * math.sin(a))
    ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    disc(ctx, x, y, r, col)


def flower(ctx, x, y, s=1.0, col=(0.98, 0.45, 0.55), sway=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -110); ctx.set_source_rgb(0.30, 0.62, 0.32); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(-22, -50); ctx.rotate(-0.6); ctx.scale(26, 12); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.40, 0.74, 0.38), lw=4)
    for k in range(6):
        a = k * math.pi / 3
        ctx.arc(26 * math.cos(a), -110 + 26 * math.sin(a), 20, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=4)
    disc(ctx, 0, -110, 17, (1.0, 0.86, 0.30), lw=4)
    ctx.restore()


def pot(ctx, x, y, s=1.0, col=(0.82, 0.46, 0.30)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -90); ctx.line_to(60, -90); ctx.line_to(44, 0); ctx.line_to(-44, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    D.rrect(ctx, -70, -112, 140, 30, 8); D.fill_stroke(ctx, col, lw=6)
    ctx.restore()


def wall_window(ctx, x, y, w, h, sky=(0.70, 0.84, 0.98), frame=(0.98, 0.96, 0.92)):
    D.rrect(ctx, x, y, w, h, 14); D.fill_stroke(ctx, sky, lw=7)
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2)
    ctx.set_source_rgb(*frame); ctx.set_line_width(12); ctx.stroke()
    D.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()


def drop(ctx, x, y, s=1.0, col=(0.45, 0.72, 0.98), a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -26); ctx.curve_to(14, -6, 16, 4, 16, 10); ctx.arc(0, 10, 16, 0, math.pi); ctx.curve_to(-16, 4, -14, -6, 0, -26)
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.8 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def heart(ctx, x, y, s=1.0, col=(0.95, 0.36, 0.46), a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 18); ctx.curve_to(-40, -10, -22, -42, 0, -20); ctx.curve_to(22, -42, 40, -10, 0, 18); ctx.close_path()
    ctx.set_source_rgba(*col, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def rest(ctx, t, act, beat):
    """The shared non-gag staging (hook bounce, explain, payoff)."""
    duo(ctx, t, act, beat, None)


def tilted(ctx, ang, px, py, fn):
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang); ctx.translate(-px, -py); fn(); ctx.restore()
