# -*- coding: utf-8 -*-
"""Posable neon figures for the Physics of Danger films (same faceless look as neon.character, but they can ACT).

figure(): an adult with a bending body, a tilting head, two arms and two legs solved with two-bone IK, so a hand can
grab a throat, wrap round a belly, strike a back, hold a phone, carry a baby. baby(): an infant that can be turned
(cradled, flipped face-down along a forearm).

Coordinates: hip = the hem of the bell body (where the legs start). Targets are SCREEN coordinates.
facing = +1 looks right, -1 looks left, 0 = front. lean = degrees the upper body bends toward where it faces.
"""
import math
import skia

from neon import col, glow_blob, fill, WHITE, DIM, RED, clamp, eout, lerp

BGC = (10, 10, 14)
LEG = 60                                     # hip height above the floor for a standing figure, in units of s
FAR = (196, 198, 206)                       # far-side limbs a shade darker so the pose reads


def _rot(px, py, ang):
    c_, s_ = math.cos(ang), math.sin(ang)
    return px * c_ - py * s_, px * s_ + py * c_


def ik(sx, sy, tx_, ty_, l1, l2, bend=1.0):
    """Elbow/knee for a two-bone limb from (sx,sy) reaching (tx,ty); bend = +1/-1 picks the side of the joint."""
    dx, dy = tx_ - sx, ty_ - sy; d = max(1e-3, math.hypot(dx, dy))
    if d > l1 + l2 - 0.5:
        k = (l1 + l2 - 0.5) / d; tx_, ty_ = sx + dx * k, sy + dy * k; d = l1 + l2 - 0.5
    a = math.atan2(ty_ - sy, tx_ - sx)
    ca = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1.0, 1.0)
    al = math.acos(ca)
    ex, ey = sx + l1 * math.cos(a + bend * al), sy + l1 * math.sin(a + bend * al)
    return (ex, ey), (tx_, ty_)


def _limb(c, p0, p1, p2, w, color, a, outline=True):
    pth = skia.Path(); pth.moveTo(*p0); pth.lineTo(*p1); pth.lineTo(*p2)
    if outline:
        c.drawPath(pth, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w + 7,
                                   StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color=col(BGC, a)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                               StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color=col(color, a)))


def figure(c, hip, s=1.0, t=0.0, a=1.0, facing=1, lean=0.0, head_tilt=0.0, hands=(None, None), feet=(None, None),
           fear=0.0, eyes=1.0, fist=(False, False), glow=True, red=0.0, tremble=None, bend=(1, 1), knee=(-1, -1),
           head_off=(0.0, 0.0), parts="all", arm_len=46, gaze=None, leg_len=32):
    """Draw an adult. hands/feet = screen targets or None (hang / stand). hands[0] is the far arm, hands[1] the near one.
    red = 0..1 red glow on the face (choking). eyes = 1 open .. 0 closed.
    parts: "all", "back" (everything except the near arm) or "front" (the near arm only) - to wrap an arm round
    someone, draw the helper's "back", then the other person, then the helper's "front"."""
    if a <= 0.003: return
    hx, hy = hip
    tr = (fear if tremble is None else tremble) * 3.0 * s
    hx += math.sin(t * 61) * tr; hy += math.cos(t * 53) * tr * 0.5
    f = facing if facing else 0
    ang = math.radians(lean * (f if f else 1))
    bodh = 118 * s; hr = 46 * s
    W = lambda lx, ly: (hx + _rot(lx, ly, ang)[0], hy + _rot(lx, ly, ang)[1])
    # ---- legs
    for k in ((0, 1) if parts not in ("front", "arm0", "arm1") else ()):
        off = (-13 * s if k == 0 else 13 * s) * (0.35 if f else 1.0)
        top = (hx + off, hy - 4 * s)
        tgt = feet[k] if feet[k] is not None else (hx + off, hy + LEG * s)
        kn, ft = ik(top[0], top[1], tgt[0], tgt[1], leg_len * s, leg_len * s, knee[k] * (f if f else 1))
        _limb(c, top, kn, ft, 11 * s, FAR if (k == 0 and f) else WHITE, a, outline=bool(f))
    # ---- far arm (behind the body)
    sh_local = (6 * s * (f if f else 1), -92 * s)
    def arm(k, color):
        tgt = hands[k]
        sx, sy = W(sh_local[0] + (0 if f else (-22 * s if k == 0 else 22 * s)), sh_local[1])
        if tgt is None:
            tgt = (sx + (f * 18 * s if f else (-26 * s if k == 0 else 26 * s)), sy + 84 * s)
        el, hd = ik(sx, sy, tgt[0], tgt[1], arm_len * s, arm_len * s, bend[k] * ((f if f else (-1 if k == 0 else 1))))
        _limb(c, (sx, sy), el, hd, 12 * s, color, a)
        c.drawCircle(hd[0], hd[1], (11.5 if fist[k] else 8.5) * s, skia.Paint(AntiAlias=True, Color=col(color, a)))
    if parts == "front":
        if f: arm(1, WHITE)
        return
    if parts in ("arm0", "arm1"):
        arm(0 if parts == "arm0" else 1, WHITE); return
    if f and parts != "body": arm(0, FAR)
    # ---- body (bell), in the leaned frame
    c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang))
    b = skia.Path(); ty = -bodh
    b.moveTo(-26 * s, ty + 8 * s)
    b.cubicTo(-30 * s, ty - 16 * s, 30 * s, ty - 16 * s, 26 * s, ty + 8 * s)
    b.cubicTo(34 * s, ty + bodh * 0.5, 50 * s, -16 * s, 46 * s, -6 * s)
    b.quadTo(0, 12 * s, -46 * s, -6 * s)
    b.cubicTo(-50 * s, -16 * s, -34 * s, ty + bodh * 0.5, -26 * s, ty + 8 * s)
    b.close()
    if glow: glow_blob(c, 0, -bodh * 0.6, 190 * s, WHITE, 0.14 * a)
    fill(c, b, WHITE, a)
    # head
    stroke_neck = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=22 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, a))
    c.drawLine(0, -bodh + 4 * s, head_off[0] * s * 0.5, -bodh - 22 * s, stroke_neck)
    c.save(); c.translate(head_off[0] * s, -bodh - 0.72 * hr - 20 * s + head_off[1] * s); c.rotate(head_tilt * (f if f else 1))
    if red > 0: glow_blob(c, 0, 0, 80 * s, RED, 0.6 * red * a)
    hc = tuple(int(255 - (255 - v) * 0.55 * red) for v in (255, 120, 120)) if red > 0 else WHITE
    c.drawCircle(0, 0, hr, skia.Paint(AntiAlias=True, Color=col(hc, a)))
    er = (5.6 + 2.4 * fear) * s; bl = max(0.12, eyes) if ((t * 0.9) % 3.4) > 0.11 else 0.12
    for off in (-15 * s, 15 * s):
        g = f if gaze is None else gaze
        ex = off * (1 - 0.45 * abs(g)) + g * 14 * s; ey = 3 * s
        c.drawOval(skia.Rect.MakeLTRB(ex - er, ey - er * bl, ex + er, ey + er * bl), skia.Paint(AntiAlias=True, Color=skia.Color(24, 26, 32, int(255 * a))))
    c.restore(); c.restore()
    # ---- near arm (in front)
    if parts in ("back", "body"): return
    if f: arm(1, WHITE)
    else: arm(0, WHITE); arm(1, WHITE)


def point(hip, s, facing, lean, lx, ly):
    """Screen position of a point given in the body's own frame (lx forward, ly up negative), e.g. the throat."""
    f = facing if facing else 1
    ang = math.radians(lean * f)
    rx, ry = _rot(lx * f, ly, ang)
    return hip[0] + rx * s, hip[1] + ry * s


# handy body landmarks (lx, ly) in units of s, for a figure facing +1
THROAT = (16, -122)          # front of the neck, just under the chin
MOUTH = (42, -166)
BELLY = (36, -58)          # front of the belly, above the navel
UPPER_BACK = (-34, -88)    # between the shoulder blades
CHEST = (36, -80)
EAR = (26, -184)


def baby(c, x, y, s, t, a=1.0, ang=0.0, eyes=1.0, red=0.0, kick=0.0, face=1, flip=1.0, side=False):
    """Infant, its centre at (x, y), turned by ang degrees (0 = upright, 90 = lying with the head to the right).
    face = +1 eyes toward local +x (the front)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(flip if abs(flip) > 0.04 else 0.04, 1.0)
    for k in (-1, 1):                                                   # legs
        kk = kick * math.sin(t * 9 + k)
        p = skia.Path(); p.moveTo(k * 10 * s, 26 * s); p.quadTo(k * 16 * s + 8 * s * face, 44 * s, k * 12 * s + (14 + 6 * kk) * s * face, 52 * s)
        c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, a)))
    bd = skia.Path(); bd.addOval(skia.Rect.MakeLTRB(-26 * s, -30 * s, 26 * s, 34 * s)); fill(c, bd, WHITE, a)
    glow_blob(c, 0, 0, 90 * s, WHITE, 0.15 * a)
    for k in (-1, 1):                                                   # arms
        kk = kick * math.sin(t * 8 + 2 * k)
        p = skia.Path(); p.moveTo(k * 18 * s, -18 * s); p.quadTo(k * 30 * s + 10 * s * face, -4 * s, (k * 18 + 22 * face) * s, (8 + 6 * kk) * s)
        c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, a)))
    if red > 0: glow_blob(c, 0, -58 * s, 60 * s, RED, 0.6 * red * a)
    c.drawCircle(0, -58 * s, 32 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    er = 4.5 * s
    for off in (-9 * s, 9 * s):
        ex = (off * 0.35 + face * 22 * s) if side else (off * 0.55 + face * 12 * s); ey = (-56 * s + off * 0.9) if side else -56 * s
        c.drawOval(skia.Rect.MakeLTRB(ex - er, ey - er * max(0.12, eyes), ex + er, ey + er * max(0.12, eyes)), skia.Paint(AntiAlias=True, Color=skia.Color(24, 26, 32, int(255 * a))))
    c.restore()


def baby_point(x, y, s, ang, lx, ly):
    rx, ry = _rot(lx * s, ly * s, math.radians(ang)); return x + rx, y + ry


def on_forearm(hip, s, facing, lean, hand, bend=1.0):
    """Where a figure's far forearm lies when its far hand is at `hand`: returns (elbow, hand)."""
    sx, sy = point(hip, s, facing, lean, 6, -92)
    return ik(sx, sy, hand[0], hand[1], 46 * s, 46 * s, bend * (facing if facing else -1))


def lay_baby(elbow, hand, bs, lift=1.0):
    """Centre and angle of a baby lying along a forearm (elbow -> hand), head at the hand end, resting on top."""
    dx, dy = hand[0] - elbow[0], hand[1] - elbow[1]; L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    ang = math.degrees(math.atan2(ux, -uy))
    nx, ny = uy, -ux                                   # normal pointing "up" from the forearm
    if ny > 0: nx, ny = -nx, -ny
    cx_ = elbow[0] + dx * 0.42 + nx * 26 * bs * lift; cy_ = elbow[1] + dy * 0.42 + ny * 26 * bs * lift
    return cx_, cy_, ang


def forearm(c, p0, p1, s, a=1.0, color=WHITE, cup=0.0, w=58):
    """Close-up adult forearm from elbow p0 to wrist p1 (thick, outlined), with a hand at p1.
    cup 0..1 curls the fingers (to cup a jaw / support a chest)."""
    _limb(c, p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), p1, w * s, color, a)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    c.save(); c.translate(*p1); c.rotate(math.degrees(ang))
    hp = skia.Path(); hp.addRoundRect(skia.Rect.MakeLTRB(-8 * s, -34 * s, 70 * s, 30 * s), 28 * s, 28 * s)
    c.drawPath(hp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color=col(BGC, a)))
    fill(c, hp, color, a)
    fg = skia.Path(); fg.moveTo(60 * s, -26 * s); fg.quadTo((100 - 30 * cup) * s, (-30 + 20 * cup) * s, (96 - 26 * cup) * s, (-6 + 34 * cup) * s)
    c.drawPath(fg, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=30 * s + 7, StrokeCap=skia.Paint.kRound_Cap, Color=col(BGC, a)))
    c.drawPath(fg, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=30 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(color, a)))
    c.restore()


def palm(c, x, y, s, a=1.0, ang=0.0, color=WHITE):
    """Close-up open hand, fingers along +x after rotating by ang degrees, heel of the hand at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(ang)
    hp = skia.Path(); hp.addRoundRect(skia.Rect.MakeLTRB(-10 * s, -36 * s, 70 * s, 36 * s), 30 * s, 30 * s)
    c.drawPath(hp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color=col(BGC, a))); fill(c, hp, color, a)
    for k in range(4):
        fy = (-27 + 18 * k) * s
        fp = skia.Path(); fp.moveTo(60 * s, fy); fp.lineTo(112 * s - abs(k - 1.5) * 10 * s, fy)
        c.drawPath(fp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=15 * s + 6, StrokeCap=skia.Paint.kRound_Cap, Color=col(BGC, a)))
        c.drawPath(fp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=15 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(color, a)))
    tp = skia.Path(); tp.moveTo(20 * s, 30 * s); tp.lineTo(56 * s, 56 * s)
    c.drawPath(tp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16 * s + 6, StrokeCap=skia.Paint.kRound_Cap, Color=col(BGC, a)))
    c.drawPath(tp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(color, a)))
    c.restore()


def infant_hold(c, x, y, s, t, turn=0.0, tilt=0.0, top=0.0, under=1.0, red=0.0, kick=0.6, a=1.0):
    """Close-up of the infant back-blow position (Red Cross / AHA):
    the baby lies face-up along the rescuer's forearm, the head in the hand (turn=0); the other forearm closes on top
    (top 0..1), the stack turns over about its long axis (turn 0 -> 1) so the baby ends FACE-DOWN on the other forearm,
    then the stack tilts head-down by `tilt` degrees. under = alpha of the arm that started underneath (fade it after
    the turn: that hand is the one that pats). Returns the screen point between the baby's shoulder blades."""
    sy = math.cos(math.pi * clamp(turn)); sy = sy if abs(sy) > 0.2 else (0.2 if turn < 0.5 else -0.2)
    def X(lx, ly):
        px, py = lx * s, ly * s * sy; rx, ry = _rot(px, py, math.radians(tilt)); return x + rx, y + ry
    bs = 3.3 * s; by = 92 * s - 29 * s - 27 * bs; bx = -90 * s; ty = by - 27 * bs - 27 * s
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(1.0, sy)
    # local frame: forearms run along x, head to the right; "up" (-y) = the side the baby's face points to before the turn
    forearm(c, (-470 * s, 100 * s), (110 * s, 88 * s), s, a * under, cup=0.8)              # arm under (holds the jaw)
    baby(c, bx, by, bs, t, a, ang=90, face=-1, red=red, kick=kick, side=True)              # face-up
    if top > 0:
        k = eout(clamp(top)); p0 = (-470 * s, lerp(-420 * s, ty, k)); p1 = (130 * s, lerp(-380 * s, ty + 6 * s, k))
        forearm(c, p0, p1, s, a * clamp(top * 3), cup=0.5)
    c.restore()
    sx_ = (bx / s - 8); sy_ = (by - 27 * bs) / s
    return X(sx_, sy_ * 0.0 + (by / s + 27 * 3.3 * 0.9))
