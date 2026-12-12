# -*- coding: utf-8 -*-
"""Physics of Danger, film 7: "the brakes failed going downhill". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9008_*.wav + json exist.
    python fisabil/cine/neon_j07.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics: braking turns the car's motion energy into heat; long braking downhill overheats the brakes (brake fade).
Safe options move that energy elsewhere: engine braking (low gear), a slow handbrake, an uphill or escape ramp,
friction along a barrier. Never switch the engine off (steering lock, no power assist).
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
import rig as R
from rig import figure, point
from neon_j01 import arrow, ring, tx, wt

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9008"; SCRIPT = os.path.join(HERE, "films", "J07_brake_failure.md")
SECTION = {3, 8, 11, 18, 22, 25}
ANG = 13.0                                   # slope of the mountain road, degrees
S = math.tan(math.radians(ANG))
RY = 640                                     # road height at x = CX
BG = skia.Color(10, 10, 14)


def heat_col(h):
    """0 cold (white) -> 0.5 orange -> 1 red."""
    h = clamp(h)
    a, b, k = (WHITE, ORANGE, h / 0.5) if h < 0.5 else (ORANGE, RED, (h - 0.5) / 0.5)
    return tuple(int(lerp(a[j], b[j], k)) for j in range(3))


def road_y(x, y0=RY): return y0 + (x - CX) * S


def mountain(c, t, off=0.0, a=1.0, y0=RY, night=True):
    """Side view of a downhill mountain road; off (px) scrolls posts and dashes to show speed."""
    sky(c, t, a) if night else c.drawPaint(skia.Paint(Color=BG))
    pk = skia.Path(); x = -600 - (off * 0.12) % 700
    pk.moveTo(x, 520)
    while x < W + 700:
        pk.lineTo(x + 175, 300 + 60 * math.sin(x * 0.01)); pk.lineTo(x + 350, 500); x += 350
    stroke(c, pk, DIM, 4, 0.5 * a, glow=0.2)
    rd = line((-300, road_y(-300, y0)), (W + 300, road_y(W + 300, y0)))
    cliff = skia.Path(); cliff.moveTo(-300, road_y(-300, y0)); cliff.lineTo(W + 300, road_y(W + 300, y0))
    cliff.lineTo(W + 300, H + 400); cliff.lineTo(-300, H + 400); cliff.close(); fill(c, cliff, (14, 15, 20), a)
    stroke(c, rd, WHITE, 8, a, glow=0.5)
    ln = math.hypot(1, S)
    for k in range(-2, 16):                  # guard-rail posts behind the car, scrolling uphill-to-downhill
        px = ((k * 220 - off) % (220 * 16)) - 400
        py = road_y(px, y0)
        stroke(c, line((px, py), (px, py - 70)), DIM, 6, 0.7 * a, glow=0.2)
    stroke(c, line((-300, road_y(-300, y0) - 60), (W + 300, road_y(W + 300, y0) - 60)), DIM, 5, 0.6 * a, glow=0.2)


def car_at(c, x, y0, t, s=0.62, ang=ANG, **kw):
    """Neon car (film 1 rig) with its wheels on the road at x."""
    c.save(); c.translate(x, road_y(x, y0) if y0 is not None else 0); c.rotate(ang); c.scale(s, s); c.translate(0, -G)
    N.car(c, 0, t, **kw); c.restore()


def speed_lines(c, t, x, y, a=1.0, n=6):
    for k in range(n):
        ph = (t * 3 + k / n) % 1.0
        x0 = x - 260 - 500 * ph; y0 = y - 120 + k * 40 + (x0 - x) * S
        stroke(c, line((x0, y0), (x0 - 140, y0 - 140 * S)), WHITE, 4, a * (1 - ph), glow=0.6, core=False)


def gauge(c, x, y, r, v, vmax=160, a=1.0, label=True):
    """Speedometer: 240 degree arc, needle at v km/h; turns red over 100."""
    cc = RED if v > 100 else WHITE
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 150, 240)
    stroke(c, arc, DIM, 8, a, glow=0.3)
    hot = skia.Path(); hot.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 150 + 240 * 100 / vmax, 240 * 60 / vmax)
    stroke(c, hot, RED, 8, 0.6 * a, glow=0.6)
    for k in range(9):
        an = math.radians(150 + 240 * k / 8)
        stroke(c, line((x + 0.82 * r * math.cos(an), y + 0.82 * r * math.sin(an)), (x + r * math.cos(an), y + r * math.sin(an))), WHITE, 5, 0.8 * a, glow=0)
    an = math.radians(150 + 240 * clamp(v / vmax))
    stroke(c, line((x, y), (x + 0.86 * r * math.cos(an), y + 0.86 * r * math.sin(an))), cc, 9, a, glow=1.0)
    c.drawCircle(x, y, 14, skia.Paint(AntiAlias=True, Color=col(cc, a)))
    if label: tx(c, ar_num(round(v)) + " كم/س", x, y + 0.62 * r, 0.36 * r, cc, a, 1, maxw=2 * r)


def pedal(c, x, y, press, t, a=1.0, col_=WHITE):
    """Brake pedal close-up seen from the side (car front to the right), a shoe pressing it;
    press 0 = pedal up .. 1 = pedal on the floor."""
    px, py, L = x + 150, y - 330, 470                                                           # pivot under the dash
    stroke(c, line((px - 380, py), (px + 260, py)), DIM, 8, a, glow=0.3)
    stroke(c, line((x - 560, py + L + 120), (x + 460, py + L + 120)), DIM, 8, a, glow=0.3)          # floor
    ph = math.radians(lerp(28, -12, clamp(press)))
    ex, ey = px - L * math.sin(ph), py + L * math.cos(ph)
    stroke(c, line((px, py), (ex, ey)), col_, 10, a)
    c.drawCircle(px, py, 12, skia.Paint(AntiAlias=True, Color=col(col_, a)))
    c.save(); c.rotate(-math.degrees(ph), ex, ey)
    pad = skia.Path(); pad.addRoundRect(skia.Rect.MakeLTRB(ex - 18, ey - 70, ex + 18, ey + 70), 12, 12)
    fill(c, pad, (22, 23, 30), a); stroke(c, pad, col_, 8, a)
    sh = skia.Path(); sh.addRoundRect(skia.Rect.MakeLTRB(ex - 150, ey - 80, ex - 24, ey + 90), 40, 40)
    fill(c, sh, (22, 23, 30), a); stroke(c, sh, WHITE, 6, a, glow=0.4); c.restore()
    stroke(c, line((ex - 90, ey - 70), (ex - 420, ey - 420)), WHITE, 16, a, glow=0.3)              # shin


def disc(c, x, y, r, heat, spin, a=1.0, waves=True):
    """Brake disc + caliper; heat 0..1 shifts the glow from white to orange to red."""
    hc = heat_col(heat)
    glow_blob(c, x, y, r * 1.5, hc, (0.15 + 0.55 * heat) * a)
    stroke(c, circle(x, y, r), hc, 10, a, glow=0.6 + heat)
    stroke(c, circle(x, y, r * 0.38), hc, 7, a, glow=0.4)
    for k in range(10):
        an = spin + k * math.pi / 5
        c.drawCircle(x + 0.68 * r * math.cos(an), y + 0.68 * r * math.sin(an), r * 0.05, skia.Paint(AntiAlias=True, Color=col(hc, a)))
    cal = skia.Path(); cal.addRoundRect(skia.Rect.MakeLTRB(x + 0.55 * r, y - 0.95 * r, x + 1.1 * r, y - 0.2 * r), 18, 18)
    fill(c, cal, (20, 21, 28), a); stroke(c, cal, RED if heat > 0.7 else WHITE, 7, a)
    if waves and heat > 0.2:
        for k in range(4):
            ph = (t_w(spin) + k / 4) % 1.0; xx = x - 0.6 * r + k * 0.4 * r
            wv = skia.Path(); wv.moveTo(xx, y - r - 30 - 140 * ph)
            for j in range(1, 6): wv.lineTo(xx + 14 * math.sin(j * 1.6 + k), y - r - 30 - 140 * ph - j * 22)
            stroke(c, wv, hc, 4, heat * (1 - ph) * a, glow=0.8, core=False)


def t_w(spin): return spin * 0.05


def wheel(c, x, y, r, rot, a=1.0, lock=0.0, col_=WHITE):
    """Steering wheel seen by the driver; lock 0..1 draws a red padlock over it."""
    stroke(c, circle(x, y, r), col_, 14, a, glow=0.6)
    stroke(c, circle(x, y, r * 0.2), col_, 8, a)
    for k in (90, 210, 330):
        an = math.radians(k + rot)
        stroke(c, line((x + 0.2 * r * math.cos(an), y + 0.2 * r * math.sin(an)), (x + r * math.cos(an), y + r * math.sin(an))), col_, 10, a)
    if lock > 0:
        k = back(lock); s = 0.55 * k
        bd = skia.Path(); bd.addRoundRect(skia.Rect.MakeLTRB(x - 120 * s, y - 40 * s, x + 120 * s, y + 140 * s), 20 * s, 20 * s)
        sh = skia.Path(); sh.addArc(skia.Rect.MakeLTRB(x - 80 * s, y - 150 * s, x + 80 * s, y + 10 * s), 180, 180)
        fill(c, bd, (30, 10, 12), lock * a); stroke(c, bd, RED, 9, lock * a); stroke(c, sh, RED, 9, lock * a)


def key(c, x, y, k, a=1.0, color=WHITE):
    """Ignition: a key in its lock, turning from ON (k = 0) to OFF (k = 1)."""
    stroke(c, circle(x, y, 120), DIM, 8, a, glow=0.3)
    for lab, an in (("ON", -40), ("OFF", -140)):
        r = math.radians(an); tx(c, lab, x + 190 * math.cos(r), y + 190 * math.sin(r), 44, DIM, a, 1, maxw=160)
    c.save(); c.rotate(lerp(-40, -140, smooth(k)) + 90, x, y)
    kp = skia.Path(); kp.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - 170, x + 22, y + 10), 10, 10)
    hd = skia.Path(); hd.addOval(skia.Rect.MakeLTRB(x - 70, y - 290, x + 70, y - 160))
    stroke(c, kp, color, 8, a); stroke(c, hd, color, 8, a); c.restore()


GATE = {1: (-1, -1), 2: (-1, 1), 3: (0, -1), 4: (0, 1), 5: (1, -1)}


def gear(c, x, y, s, g0, g1, k, a=1.0, color=WHITE):
    """Gear stick H-pattern; the knob travels from gear g0 to g1 through neutral as k goes 0..1."""
    P = lambda g: (x + GATE[g][0] * 150 * s, y + GATE[g][1] * 150 * s)
    hp = line((x - 150 * s, y), (x + 150 * s, y))
    stroke(c, hp, DIM, 10, a, glow=0.2)
    for g in GATE:
        gx, gy = P(g); stroke(c, line((gx, y), (gx, gy)), DIM, 10, a, glow=0.2)
        tx(c, ar_num(g), gx, gy + (-60 if gy < y else 60) * s, 56 * s, YEL if g == g1 and k >= 1 else DIM, a, 1, maxw=100)
    a0, b0 = P(g0), P(g1)
    pts = [a0, (a0[0], y), (b0[0], y), b0]
    seg_l = [math.hypot(pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]) for j in range(3)]
    d = smooth(k) * sum(seg_l); px, py = pts[0]
    for j in range(3):
        if d <= seg_l[j] or j == 2:
            f = 0 if seg_l[j] == 0 else clamp(d / seg_l[j]); px = lerp(pts[j][0], pts[j + 1][0], f); py = lerp(pts[j][1], pts[j + 1][1], f); break
        d -= seg_l[j]
    glow_blob(c, px, py, 70 * s, color, 0.4 * a)
    c.drawCircle(px, py, 40 * s, skia.Paint(AntiAlias=True, Color=col((24, 25, 32), a)))
    stroke(c, circle(px, py, 40 * s), color, 8, a)


def hbrake(c, x, y, k, a=1.0, color=WHITE, notch=True):
    """Handbrake lever from the side; k 0 down .. 1 pulled up."""
    an = math.radians(lerp(-8, -38, k))
    L = 380; ex, ey = x + L * math.cos(an), y + L * math.sin(an)
    base = skia.Path(); base.addRoundRect(skia.Rect.MakeLTRB(x - 120, y - 10, x + 160, y + 60), 16, 16)
    fill(c, base, (20, 21, 28), a); stroke(c, base, DIM, 6, a)
    stroke(c, line((x, y), (ex, ey)), color, 26, a, glow=0.5)
    c.drawCircle(ex, ey, 22, skia.Paint(AntiAlias=True, Color=col(color, a)))
    if notch:
        for j in range(int(6 * k) + 1):
            aj = math.radians(lerp(-8, -38, j / 6)); stroke(c, line((x + 70 * math.cos(aj), y + 70 * math.sin(aj)), (x + 100 * math.cos(aj), y + 100 * math.sin(aj))), YEL, 5, a, glow=0.6)


def car_top(c, x, y, ang, a=1.0, color=WHITE, s=1.0):
    """Car seen from above, nose pointing to ang (degrees, 0 = right)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-170, -78, 170, 78), 50, 50)
    fill(c, b, (20, 21, 28), a); stroke(c, b, color, 8, a)
    ws = skia.Path(); ws.addRoundRect(skia.Rect.MakeLTRB(30, -60, 90, 60), 16, 16); stroke(c, ws, color, 5, 0.8 * a, glow=0.3)
    rs = skia.Path(); rs.addRoundRect(skia.Rect.MakeLTRB(-130, -58, -90, 58), 14, 14); stroke(c, rs, color, 5, 0.6 * a, glow=0.3)
    for hy in (-48, 48): c.drawCircle(170, hy, 10, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
    c.restore()


def sparks(c, x, y, t, a=1.0, n=14, dirx=-1):
    for j in range(n):
        ph = (t * 2.3 + j * 0.137) % 1.0; sp = 0.6 + (j * 0.37) % 0.8
        dx = dirx * (60 + 520 * ph * sp); dy = (j % 5 - 2) * 30 * ph + 260 * ph * ph * ((j % 3) - 1)
        stroke(c, line((x + dx, y + dy), (x + dx - dirx * 40, y + dy - 6)), ORANGE if j % 3 else YEL, 4, a * (1 - ph), glow=1.0, core=False)


def ebar(c, x, y, frac, a=1.0, label="طاقة الحركة", color=ORANGE, w=520):
    bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - 26, x + w / 2, y + 26), 14, 14)
    stroke(c, bx, DIM, 5, a, glow=0.2)
    if frac > 0.01:
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(x + w / 2 - w * clamp(frac), y - 20, x + w / 2 - 6, y + 20), 10, 10)
        fill(c, f, color, 0.85 * a); glow_blob(c, x + w / 2 - w * frac / 2, y, w * frac / 2, color, 0.3 * a)
    tx(c, label, x, y - 70, 50, color, a, 1, maxw=w)


def ramp_scene(c, t, k, a=1.0):
    """Side view: the road goes downhill, a sand-filled escape ramp climbs off it. k 0..1 = car progress."""
    sky(c, t)
    x0, y0 = -100, 330; xj = 980; yj = y0 + (xj - x0) * S
    rd = line((x0, y0), (xj, yj), (W + 200, yj + (W + 200 - xj) * S)); stroke(c, rd, WHITE, 8, a, glow=0.5)
    rs = -math.tan(math.radians(14)); xe = 1800; ye = yj + (xe - xj) * rs
    rp = line((xj, yj), (xe, ye)); stroke(c, rp, YEL, 10, a, glow=0.9)
    for j in range(40):
        u = j / 40.0; xx = lerp(xj + 30, xe, u); yy = yj + (xx - xj) * rs + 16 + (j * 7) % 22
        c.drawCircle(xx, yy, 4, skia.Paint(AntiAlias=True, Color=col(YEL, 0.6 * a)))
    stroke(c, line((xe, ye - 40), (xe, ye + 40)), RED, 10, a, glow=0.8)
    # car: down the road (k < 0.5) then up the ramp, decelerating
    if k < 0.5:
        f = k / 0.5; x = lerp(80, xj, f); y = y0 + (x - x0) * S; an = ANG
    else:
        f = eout((k - 0.5) / 0.5); x = lerp(xj, xe - 220, f); y = yj + (x - xj) * rs; an = -14
    c.save(); c.translate(x, y); c.rotate(an); c.scale(0.5, 0.5); c.translate(0, -G)
    N.car(c, 0, t, spin=t * (14 if k < 0.6 else 14 * (1 - f)), fear=0.6, hazard=1.0); c.restore()
    return x, y


def dash(c, t, v, a=1.0, shake=0.0):
    """Driver's view down the mountain road; v sets how fast the lane marks rush at the camera."""
    c.drawPaint(skia.Paint(Color=BG))
    hx, hy = CX + 120, 430
    stroke(c, line((-200, 380), (W + 200, 480)), DIM, 4, 0.5 * a, glow=0.2)                      # tilted horizon
    for sg in (-1, 1): stroke(c, line((hx, hy), (CX + sg * 1100, H + 60)), WHITE, 7, a, glow=0.5)
    for j in range(8):
        z = ((t * v * 0.25 + j / 8) % 1.0); zz = z * z
        y1 = lerp(hy, H + 60, zz); y2 = lerp(hy, H + 60, min(1, zz + 0.04 + 0.05 * z))
        stroke(c, line((lerp(hx, CX, zz), y1), (lerp(hx, CX, min(1, zz + 0.05)), y2)), YEL, lerp(3, 18, z), a, glow=0.7)
    for j in range(6):                                                                               # rail posts, right
        z = ((t * v * 0.25 + j / 6) % 1.0); zz = z * z
        px = lerp(hx + 40, CX + 1200, zz); py = lerp(hy, H + 60, zz)
        stroke(c, line((px, py), (px, py - lerp(10, 260, zz))), DIM, lerp(2, 12, z), a, glow=0.3)
    ws = skia.Path(); ws.moveTo(-50, 160); ws.quadTo(CX, 60, W + 50, 160)
    stroke(c, ws, DIM, 10, a, glow=0.2)
    hood = skia.Path(); hood.moveTo(-50, 900); hood.quadTo(CX, 800, W + 50, 900); hood.lineTo(W + 50, H + 50); hood.lineTo(-50, H + 50); hood.close()
    fill(c, hood, (14, 15, 20), a); stroke(c, hood, WHITE, 6, 0.6 * a, glow=0.3)


def sun_car(c, t, k, a=1.0):
    """Teaser: parked car under a hard sun, a thermometer climbing beside it."""
    c.drawPaint(skia.Paint(Color=BG))
    glow_blob(c, 1700, 400, 260, ORANGE, 0.5 * a); stroke(c, circle(1700, 400, 90), YEL, 10, a, glow=1.2)
    for j in range(12):
        an = j * math.pi / 6 + t * 0.4
        stroke(c, line((1700 + 120 * math.cos(an), 400 + 120 * math.sin(an)), (1700 + 170 * math.cos(an), 400 + 170 * math.sin(an))), YEL, 6, a, glow=0.8)
    stroke(c, line((-100, 900), (W + 100, 900)), WHITE, 6, a, glow=0.3)
    c.save(); c.translate(760, 900); c.scale(0.62, 0.62); c.translate(0, -G); N.car(c, 0, t, occupant=False, glass=1.0); c.restore()
    tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(1360, 420, 1420, 820), 30, 30); stroke(c, tb, WHITE, 6, a)
    lv = lerp(780, 470, k); f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(1372, lv, 1408, 808), 16, 16)
    fill(c, f, heat_col(k), a); glow_blob(c, 1390, 850, 60, heat_col(k), a)
    c.drawCircle(1390, 850, 46, skia.Paint(AntiAlias=True, Color=col(heat_col(k), a)))
    tx(c, "°" + ar_num(round(lerp(30, 60, k))), 1250, lv, 80, heat_col(k), a, 1, maxw=260)


# ------------------------------------------------------------------ inside the car: the driver acts
DHIP, DS = (650, 776), 2.0
WHL = (820, 560)                              # steering wheel centre
GRIP = (806, 500)
KEYP = (858, 640)
HAZ = (900, 498)
PEDAL = (800, 868)
GEAR_BASE, GEAR_KNOB = (850, 900), (826, 742)
HB_PIV = (690, 890)


def cabin(c, t, speed=1.0, a=1.0, press=0.0, key_k=0.0, haz=0.0, gear_off=0.0, hb=0.0, hands=None, fear=0.0, lean=-6,
          feet=None, lock=0.0, wheel_rot=0.0):
    """Side cut of the car interior, driver facing right. press 0..1 pushes the brake pedal down; key_k turns the key;
    haz blinks the hazard button; gear_off moves the gear knob (-1 back .. 1 forward); hb lifts the handbrake lever."""
    c.drawPaint(skia.Paint(Color=BG))
    sh = skia.Path(); sh.moveTo(360, 900); sh.lineTo(360, 330); sh.quadTo(380, 250, 520, 240); sh.lineTo(1000, 240)
    sh.lineTo(1290, 470); sh.quadTo(1420, 500, 1460, 600); sh.lineTo(1460, 900); sh.close()
    fill(c, sh, (14, 15, 20), a); stroke(c, sh, WHITE, 6, a, glow=0.3)
    ws = skia.Path(); ws.moveTo(1000, 250); ws.lineTo(1280, 470); ws.lineTo(1000, 470); ws.close()
    c.save(); c.clipPath(ws, True); fill(c, ws, (14, 30, 44), a)
    for j in range(6):                                                     # the road streaming past
        ph = (t * (0.4 + 1.2 * speed) + j / 6) % 1.0; x = lerp(1300, 980, ph)
        stroke(c, line((x, 420 + 30 * ph), (x - 60, 425 + 30 * ph)), YEL, 6, a * 0.8, glow=0.8)
    c.restore(); stroke(c, ws, CYAN, 5, a, glow=0.6)
    stroke(c, line((360, 900), (1460, 900)), DIM, 8, a, glow=0.2)
    st = skia.Path(); st.moveTo(520, 790); st.lineTo(760, 790); st.lineTo(760, 830); st.lineTo(540, 840); st.lineTo(500, 420); st.lineTo(540, 410); st.close()
    fill(c, st, (24, 24, 30), a); stroke(c, st, DIM, 5, a, glow=0.3)
    dsh = skia.Path(); dsh.moveTo(900, 480); dsh.quadTo(1100, 460, 1290, 480); dsh.lineTo(1300, 640); dsh.lineTo(940, 660); dsh.close()
    fill(c, dsh, (22, 22, 28), a); stroke(c, dsh, WHITE, 5, a, glow=0.3)
    stroke(c, line(WHL, (960, 610)), DIM, 14, a, glow=0.2)                                 # column
    hb_ = (haz > 0) and (math.sin(t * 9) > 0)
    tri = skia.Path(); tri.moveTo(HAZ[0], HAZ[1] - 18); tri.lineTo(HAZ[0] + 18, HAZ[1] + 14); tri.lineTo(HAZ[0] - 18, HAZ[1] + 14); tri.close()
    fill(c, tri, ORANGE if hb_ else (60, 40, 20), a); stroke(c, tri, ORANGE, 3, a, glow=0.8 if hb_ else 0.2)
    if hb_: glow_blob(c, HAZ[0], HAZ[1], 60, ORANGE, 0.6 * a)
    stroke(c, circle(KEYP[0], KEYP[1], 20), DIM, 4, a)
    c.save(); c.rotate(lerp(0, -90, smooth(key_k)), KEYP[0], KEYP[1]); stroke(c, line(KEYP, (KEYP[0] + 30, KEYP[1])), YEL, 8, a, glow=0.6)
    stroke(c, circle(KEYP[0] + 46, KEYP[1], 16), YEL, 6, a, glow=0.6); c.restore()
    kn = (GEAR_KNOB[0] + 40 * gear_off, GEAR_KNOB[1] + 4 * abs(gear_off))
    an = math.radians(lerp(-6, -32, hb)); he = (HB_PIV[0] + 190 * math.cos(an), HB_PIV[1] + 190 * math.sin(an))
    pv = (PEDAL[0] + 40, 700); pe = (lerp(PEDAL[0] - 10, PEDAL[0] + 30, press), lerp(PEDAL[1] - 40, PEDAL[1] + 12, press))
    stroke(c, line(pv, pe), WHITE, 7, a, glow=0.3); stroke(c, line((pe[0] - 6, pe[1] - 24), (pe[0] + 6, pe[1] + 24)), WHITE, 11, a)
    figure(c, DHIP, DS, t, a, facing=1, lean=lean, hands=hands or (GRIP, GRIP), feet=feet or ((pe[0] - 14, pe[1] + 6), (pe[0] - 40, 896)), knee=(1, 1),
           fear=fear, arm_len=60, leg_len=46, fist=(True, True))
    stroke(c, line(GEAR_BASE, kn), WHITE, 9, a, glow=0.3); c.drawCircle(kn[0], kn[1], 16, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    stroke(c, line(HB_PIV, he), GREEN if hb > 0 else DIM, 12, a, glow=0.5)
    if hands is not None and hands[1] is not None and (abs(hands[1][0] - kn[0]) < 30 or abs(hands[1][0] - he[0]) < 30):
        figure(c, DHIP, DS, t, a, facing=1, lean=lean, hands=hands, arm_len=60, fist=(True, True), parts="front")
    # wheel rim
    c.save(); c.translate(*WHL); c.rotate(-18 + wheel_rot)
    rim = skia.Path(); rim.addOval(skia.Rect.MakeLTRB(-26, -110, 26, 110)); stroke(c, rim, RED if lock > 0.5 else WHITE, 10, a, glow=0.5); c.restore()
    return pe, kn, he


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # wide: night mountain road, the car coming down
        cam(c, lerp(1.0, 1.12, seg(u, 0, d)), CX, 560, t=t); off = 900 * u; mountain(c, t, off)
        car_at(c, CX - 120, RY, t, spin=t * 10, look=0.3)
        speed_lines(c, t, CX - 320, road_y(CX - 120) - 80, 0.6)
    elif i == 1:
        wa = wt(1, "والعربية", 1.4)
        if u < wa:                               # he stamps on the brake: it sinks, nothing happens
            pr = eout(seg(u, 0.1, wa - 0.1))
            cam(c, lerp(1.25, 1.35, seg(u, 0, wa)), 820, 600, t=t)
            cabin(c, t, speed=1.0, press=pr, fear=0.4 * pr, lean=-6 - 6 * pr)
        else:
            cam(c, 1.25, CX, 560, shake=6, t=t); mountain(c, t, 2200 * u)
            car_at(c, CX - 60, RY, t, spin=t * 16, fear=1.0, look=-0.4)
            speed_lines(c, t, CX - 260, road_y(CX - 60) - 80, 0.9)
            xmark(c, CX + 520, 330, 80, seg(u, wa + 0.3, wa + 0.6), 1.0, w=16)
    elif i == 2:                                 # POV + speedometer climbing
        k = seg(u, 0, d); dash(c, t, lerp(2.0, 5.0, k)); cam(c, 1.0, CX, 540, shake=4 + 8 * k, t=t)
        gauge(c, CX + 520, 760, 190, lerp(70, 130, ein(k)))
    elif i == 3:                                 # motion energy: big arrow riding with the car
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 700 * u)
        car_at(c, CX - 200, RY, t, spin=t * 9)
        k = eout(seg(u, 0.4, 1.0)); arrow(c, CX + 120, road_y(CX + 120) - 160, CX + 120 + 420 * k, road_y(CX + 120 + 420 * k) - 160, ORANGE, 16, k, head=40)
        tx(c, "طاقة حركة", CX + 330, road_y(CX + 330) - 270, 64, ORANGE, seg(u, 0.6, 0.9), seg(u, 0.6, 1.0), maxw=500)
    elif i == 4:                                 # brakes convert it to heat
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        h = seg(u, 0.5, d); ebar(c, 520, 560, 1 - 0.6 * h)
        arrow(c, 830, 560, 1090, 560, ORANGE, 12, seg(u, 0.3, 0.6), head=30)
        disc(c, 1420, 600, 210, 0.15 + 0.5 * h, t * 6)
        tx(c, "حرارة", 1420, 920, 64, heat_col(0.15 + 0.5 * h), seg(u, 0.6, 0.9), 1, maxw=400)
    elif i == 5:                                 # riding the brakes all the way: heat piles up
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 600 * u, night=False)
        car_at(c, 520, RY, t, spin=t * 8)
        h = seg(u, 0.2, d); disc(c, 1400, 640, 170, 0.3 + 0.5 * h, t * 5)
        ring(c, 1400, 640, 240, h, "", ORANGE, 0.8)
    elif i == 6:                                 # past 500 degrees
        cam(c, lerp(1.15, 1.0, eout(seg(u, 0, 0.8))), CX, 560, shake=3, t=t); c.drawPaint(skia.Paint(Color=BG))
        disc(c, 650, 600, 240, 0.85 + 0.15 * seg(u, 0.3, 1.0), t * 4)
        k = seg(u, 0.3, 0.7); tx(c, "°" + ar_num(500), 1380, 600, 230, RED, k, k, maxw=700)
    elif i == 7:                                 # brake fade: the pedal goes down, the car keeps going
        wa = wt(7, "ده", 1.6)
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        disc(c, 520, 600, 190, 1.0, t * 6)
        pedal(c, 1380, 620, 0.5 + 0.5 * math.sin(clamp(u / 1.2) * math.pi / 2), t, 1.0, RED)
        if u > wa: k = seg(u, wa, wa + 0.3); tx(c, "فرامل سخنت", 960, 980, 70, RED, k, k, maxw=700)
    elif i == 8:                                 # the instinct: his hand goes to the key to switch off
        k = smooth(seg(u, 0.15 * d, 0.55 * d)); kk = seg(u, 0.55 * d, 0.8 * d)
        cam(c, lerp(1.3, 1.4, seg(u, 0, d)), 840, 590, shake=3, t=t)
        cabin(c, t, speed=1.2, key_k=kk, fear=0.6, hands=(GRIP, (lerp(GRIP[0], KEYP[0] + 20, k), lerp(GRIP[1], KEYP[1], k))))
    elif i == 9:                                 # a big mistake
        cam(c, 1.4, 840, 590, t=t)
        cabin(c, t, speed=1.2, key_k=0.3 * (1 - seg(u, 0.4, 0.8)), fear=0.6, hands=(GRIP, (KEYP[0] + 20, KEYP[1])))
        xmark(c, KEYP[0] + 20, KEYP[1], 70, seg(u, 0.1, 0.45), 1.0, w=12)
    elif i == 10:                                # steering lock
        wa = wt(10, "ومش", 1.4)
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); dash(c, t, 4.0, 0.6)
        rot = 12 * math.sin(t * 9) * (1 - seg(u, 0.4, 0.8)) + 4 * math.sin(t * 40) * seg(u, 0.6, d)
        wheel(c, CX - 120, 900, 320, rot, lock=seg(u, 0.4, 0.8))
        if u > wa:
            for sg in (-1, 1): arrow(c, CX - 120 + sg * 420, 520, CX - 120 + sg * 560, 600, RED, 8, seg(u, wa, wa + 0.2), head=22)
    elif i in (11, 12):                          # pump the pedal; pressure comes back
        pump = 0.5 + 0.5 * math.sin(u * 2 * math.pi * 1.6 - math.pi / 2)
        if i == 11:
            cam(c, 2.2, 820, 860, t=t)
            cabin(c, t, speed=1.0, press=pump, lean=-6 - 4 * pump)
            n = min(5, int(u * 1.6) + 1); tx(c, "× " + ar_num(n), 930, 760, 40, YEL, 1.0, 1, maxw=160)
        else:
            cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
            pedal(c, CX - 260, 620, pump * lerp(1.0, 0.55, seg(u, 0, d)), t)
            k = seg(u, 0.2, d); ebar(c, 1480, 560, 0.2 + 0.7 * k, 1.0, "ضغط الفرامل", GREEN, 420)
    elif i == 13:                                # shift down, one gear at a time: his hand on the stick
        n = d / 3.0; g = 5 - min(3, int(u / n)); f = (u % n) / n
        k = seg(f, 0.15, 0.75) if g > 2 else 1.0
        cam(c, lerp(1.3, 1.38, seg(u, 0, d)), 760, 610, t=t)
        go = -math.sin(math.pi * k) * 0.8
        kn_x = GEAR_KNOB[0] + 40 * go
        cabin(c, t, speed=lerp(1.0, 0.5, seg(u, 0, d)), gear_off=go, hands=(GRIP, (kn_x, GEAR_KNOB[1] - 6)))
        c.restore(); c.save()
        gear(c, 1560, 560, 0.85, g, max(2, g - 1), k)
        gauge(c, 1560, 900, 110, lerp(120, 70, seg(u, 0.4, d)), label=False)
    elif i == 14:                                # the engine itself brakes
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 900 * (1 - 0.5 * seg(u, 0, d)) * u)
        car_at(c, CX - 260, RY, t, spin=t * 8, look=0.2)
        k = seg(u, 0.3, 0.8); arrow(c, CX + 140, road_y(CX + 140) - 200, CX - 60, road_y(CX - 60) - 200, GREEN, 14, k, head=34)
        gauge(c, 1560, 760, 150, lerp(110, 60, seg(u, 0.3, d)))
    elif i == 15:                                # handbrake: pulled up slowly by his hand
        k = smooth(seg(u, 0.35 * d, d - 0.2))
        cam(c, lerp(1.3, 1.38, seg(u, 0, d)), 760, 610, t=t)
        an = math.radians(lerp(-6, -32, k)); he = (HB_PIV[0] + 190 * math.cos(an), HB_PIV[1] + 190 * math.sin(an))
        cabin(c, t, speed=lerp(1.0, 0.6, k), hb=k, hands=(GRIP, (he[0] - 4, he[1] - 6)))
        c.restore(); c.save()
        gauge(c, 1560, 640, 150, lerp(95, 55, seg(u, 0.4 * d, d)))
    elif i == 16:                                # not all at once: yanked, the wheels lock and the car spins
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        wa = wt(16, "عشان", 1.0)
        hbrake(c, 420, 800, seg(u, 0.1, 0.25), 1.0, RED)
        stroke(c, line((820, 220), (820, 1000)), DIM, 4, 0.5, glow=0)
        stroke(c, line((900, 300), (1900, 300)), DIM, 4, 0.6, glow=0); stroke(c, line((900, 900), (1900, 900)), DIM, 4, 0.6, glow=0)
        sp = 300 * ein(seg(u, wa, d - 0.3)); car_top(c, lerp(1150, 1500, seg(u, wa, d)), 600, sp, 1.0, WHITE, 0.9)
        for j in range(4): stroke(c, line((lerp(1000, 1450, seg(u, wa, d)) - 140 * j, 560 + 40 * math.sin(j + sp / 50)), (lerp(1000, 1450, seg(u, wa, d)) - 140 * j - 90, 560 + 40 * math.sin(j + 1 + sp / 50))), DIM, 6, 0.7 * seg(u, wa, wa + 0.3), glow=0)
        xmark(c, 1420, 600, 200, seg(u, d - 0.9, d - 0.5), 1.0, w=20)
    elif i == 17:                                # hazards on, then the palm on the horn; then outside: blinking + sound
        wa = wt(17, "واضرب", 1.5)
        if u < wa + 0.6:
            cam(c, 1.35, 860, 590, t=t)
            k = smooth(seg(u, 0.1, 0.5)); hz = seg(u, 0.5, 0.6); hk = smooth(seg(u, wa - 0.3, wa))
            hand = (lerp(GRIP[0], HAZ[0], k * (1 - hk)), lerp(GRIP[1], HAZ[1] + 6, k * (1 - hk)))
            hand = (lerp(hand[0], WHL[0], hk), lerp(hand[1], WHL[1], hk))
            cabin(c, t, haz=hz, hands=(GRIP, hand))
            if hk >= 1:
                for j in range(3):
                    ph = (t * 1.6 + j / 3) % 1.0; stroke(c, circle(WHL[0], WHL[1], 40 + 120 * ph), YEL, 5, 1 - ph, glow=0.8)
        else:
            cam(c, lerp(1.2, 1.3, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 600 * u)
            car_at(c, CX - 80, RY, t, spin=t * 8, hazard=1.0, look=0.4)
            for j in range(3):
                ph = (t * 1.4 + j / 3) % 1.0; r = 60 + 260 * ph
                arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(CX + 300 - r, road_y(CX + 300) - 200 - r, CX + 300 + r, road_y(CX + 300) - 200 + r), -50, 100)
                stroke(c, arc, YEL, 6, 1 - ph, glow=0.8)
    elif i in (18, 19):                          # escape ramp / uphill / sand
        cam(c, 1.0, CX, 540, t=t)
        k = lerp(0.0, 0.5, seg(u, 0, d)) if i == 18 else lerp(0.5, 1.0, seg(u, 0, d - 0.3))
        x, y = ramp_scene(c, t, k)
        if i == 18:
            kk = seg(u, wt(18, "منحدر", 2.2), wt(18, "منحدر", 2.2) + 0.3)
            tx(c, "منحدر الطوارئ", 1500, 250, 64, YEL, kk, kk, maxw=600)
        else:
            gauge(c, 360, 800, 140, lerp(90, 0, eout(seg(u, 0, d - 0.3))))
            check(c, 1250, 300, 60, seg(u, d - 0.9, d - 0.5))
    elif i in (20, 21):                          # no ramp: rub the barrier, top view
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        stroke(c, line((-100, 820), (W + 100, 820)), WHITE, 12, 1.0, glow=0.6)                       # barrier
        for j in range(14): stroke(c, line(((j * 160 - 900 * u) % 2200 - 100, 820), ((j * 160 - 900 * u) % 2200 - 100, 850)), DIM, 6, 0.7, glow=0)
        stroke(c, line((-100, 340), (W + 100, 340)), DIM, 6, 0.6, glow=0)
        for j in range(10): stroke(c, line(((j * 260 - 900 * u) % 2600 - 100, 580), ((j * 260 - 900 * u) % 2600 + 20, 580)), DIM, 6, 0.5, glow=0)
        k = seg(u, 0.3, 1.0) if i == 20 else 1.0
        cy = lerp(580, 732, smooth(k)); car_top(c, 820, cy, lerp(0, 4, smooth(k)) - (2 if k >= 1 else 0), 1.0, WHITE, 1.0)
        if k > 0.9: sparks(c, 820 - 80, 812, t, 1.0)
        if i == 21: ebar(c, 1500, 320, lerp(0.9, 0.25, seg(u, 0.2, d)), 1.0)
    elif i == 22:                                # prevention: long descents, don't lean on the brakes
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 400 * u, night=False)
        car_at(c, 520, RY, t, spin=t * 6)
        disc(c, 1420, 640, 160, 0.55, t * 4)
        xmark(c, 1420, 640, 150, seg(u, 0.6, 1.0), 0.9, w=16)
    elif i == 23:                                # shift down before the slope
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        top = line((-100, 760), (760, 760), (W + 200, 760 + (W + 200 - 760) * S)); stroke(c, top, WHITE, 8, 1.0, glow=0.5)
        c.save(); c.translate(lerp(240, 560, seg(u, 0, d)), 760); c.scale(0.5, 0.5); c.translate(0, -G); N.car(c, 0, t, spin=t * 4); c.restore()
        gear(c, 1420, 420, 1.0, 4, 2, seg(u, 0.3, 1.2))
    elif i == 24:                                # let the engine carry the load: cool brakes
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); mountain(c, t, 300 * u, night=False)
        car_at(c, 560, RY, t, spin=t * 5, look=0.3)
        disc(c, 1420, 640, 160, 0.05, t * 3, waves=False)
        check(c, 1420, 380, 60, seg(u, 0.5, 0.9))
        tx(c, "٢", 1660, 640, 160, YEL, 1.0, seg(u, 0.1, 0.4), maxw=200)
    elif i in (25, 26):                          # energy has to go somewhere
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        k = seg(u, 0, 0.5); glow_blob(c, 380, 600, 200, ORANGE, 0.6 * k); c.drawCircle(380, 600, 90 * back(k), skia.Paint(AntiAlias=True, Color=col(ORANGE, k)))
        if i == 26:
            ws = [wt(26, "الفرامل", 0.6), wt(26, "الموتور", 1.4), wt(26, "الطلعة", 2.2)]
            for j, (yy, wa) in enumerate(zip((300, 600, 900), ws)):
                kk = seg(u, wa - 0.1, wa + 0.3); arrow(c, 500, 600, lerp(500, 1150, kk), lerp(600, yy, kk), ORANGE, 10, min(1, kk * 3), head=26)
                if kk > 0:
                    if j == 0: disc(c, 1400, yy, 100, 0.5, t * 3, kk, waves=False)
                    elif j == 1: gear(c, 1400, yy, 0.55, 3, 2, 1.0, kk)
                    else:
                        rp = line((1260, yy + 70), (1560, yy - 40)); stroke(c, rp, YEL, 9, kk, glow=0.8)
    elif i == 27:                                # ... just not into you
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        glow_blob(c, 380, 600, 160, ORANGE, 0.5); c.drawCircle(380, 600, 80, skia.Paint(AntiAlias=True, Color=col(ORANGE, 1.0)))
        arrow(c, 500, 600, 1150, 600, RED, 10, 1.0 - seg(u, 0.6, 0.9), head=26)
        xmark(c, 830, 600, 90, seg(u, 0.4, 0.7), 1.0, w=16)
        character(c, 1400, 800, 1.2, t, look=-0.4)
        check(c, 1640, 420, 60, seg(u, 0.9, 1.3))
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); mountain(c, t, 200 * u)
            car_at(c, CX + 200, RY, t, spin=t * 3, hazard=1.0)
        else:
            v = u - wa; cam(c, lerp(1.2, 1.05, eout(seg(v, 0, 1.4))), CX, 560, t=t); sun_car(c, t, seg(v, 0.3, d - wa))
    c.restore()

    # ================= words =================
    if i == 0: C("الطريق الجبلي… نزلة", -1.0, px=100)
    elif i == 1: C("دست فرامل… والعربية ما وقفتش", 0.0, color=RED, px=96)
    elif i == 2: C("والسرعة بتزيد", 0.0, color=RED, px=110)
    elif i == 3: C("العربية وهي نازلة عندها طاقة حركة كبيرة", 0.0, color=ORANGE, px=84)
    elif i == 4: C("الفرامل بتحول الطاقة دي لحرارة", 0.0, px=96)
    elif i == 5: C("دايس فرامل طول النزلة؟ الحرارة بتتجمع", 0.0, color=ORANGE, px=86)
    elif i == 6: C("أكتر من ٥٠٠ درجة", 0.0, color=RED, px=110)
    elif i == 7: C("وساعتها الفرامل بتفقد قوتها", 0.0, color=RED, px=98)
    elif i == 8: C("أول حاجة هتعملها: تطفي العربية", 0.0, px=96)
    elif i == 9: C("ودي غلطة كبيرة", 0.0, color=RED, px=110)
    elif i == 10: C("الدركسيون ممكن يتقفل", 0.0, color=RED, px=104)
    elif i == 11: C("دوس على الفرامل كذا مرة ورا بعض", 0.3, color=GREEN, px=94)
    elif i == 12: C("أحيانا الضغط بيرجع", 0.0, color=GREEN, px=104)
    elif i == 13: tx(c, "٢", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("نزل السرعات واحدة واحدة", 0.3, color=GREEN, px=98)
    elif i == 14: C("الموتور نفسه هيبقى فرامل", 0.0, color=GREEN, px=104)
    elif i == 15: tx(c, "٣", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اشد فرامل اليد بالراحة", 0.3, color=GREEN, px=100)
    elif i == 16: C("مش مرة واحدة… العجل يتقفل والعربية تلف", 0.0, color=RED, px=86)
    elif i == 17: tx(c, "٤", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("شغل الانتظار… واضرب كلاكس", 0.3, color=YEL, px=96)
    elif i == 18: C("دور على طلعة… أو رملة… أو منحدر الطوارئ", 0.0, color=YEL, px=84)
    elif i == 19: C("الطلعة بتاخد من سرعتك من غير فرامل", 0.0, color=GREEN, px=90)
    elif i == 20: C("مفيش؟ احتك بالسور براحة بجنب العربية", 0.0, color=YEL, px=88)
    elif i == 21: C("الاحتكاك بيشيل الطاقة شوية شوية", 0.0, color=GREEN, px=92)
    elif i == 22: C("في النزلات الطويلة ما تعتمدش على الفرامل بس", 0.0, px=82)
    elif i == 23: C("نزل سرعة قبل ما تنزل", 0.0, color=GREEN, px=104)
    elif i == 24: C("خلي الموتور يشيل معاك", 0.0, color=GREEN, px=104)
    elif i == 25: C("الطاقة لازم تروح في حتة", 0.0, color=ORANGE, px=104)
    elif i == 26: C("في الفرامل… في الموتور… في الطلعة", 0.0, color=ORANGE, px=96)
    elif i == 27: C("المهم… ما تروحش فيك", 0.0, color=GREEN, px=110)
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(28, "ليه", 3.4)
            C("المرة الجاية: طفل في العربية عشر دقايق بس", wa, d - 0.2, px=82)
            C("ليه ده ممكن يموته؟", wq, d + 9, color=YEL, px=104, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1010, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2, G1 = K.E2, K.F1, K.A1, K.C2, K.D2, K.G1
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, F1, A1], clock=(0, 3), quiet=(T[11], T[13]),
                bright=[(T[11], T[18]), (T[25], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[1] + 0.6, T[6], T[9], T[16] + 0.8, T[27]), chimes=(T[11], T[13], T[15], T[17]),
                risers=((T[0], T[1]), (T[5], T[6]), (T[18], T[19])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j07")
