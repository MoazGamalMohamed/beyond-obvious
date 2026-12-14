# -*- coding: utf-8 -*-
"""Fi Sabil long films in the NEON cinematic style (16:9). Pictures only: the narration (wavs + text) comes from the
Fi Sabil sound pipeline and is never changed here. Every scene is keyed to the START TIME OF ITS LINE, computed from
the wav durations, so a re-voiced line moves its scene automatically.

    python fisabil/cine/neon_film.py render VO_DIR OUT.mp4     # VO_DIR holds lines.json + 00.wav, 01.wav, …
    python fisabil/cine/neon_film.py sheet  VO_DIR OUT.png

Film 1 (the Great Pyramid), cold open = chunk FS-F0100. See NEON_METHOD.md section 10.
"""
import json, math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image

import neon as N
from neon import (stroke, fill, circle, line, glow_blob, text, caption, character, clamp, seg, smooth, eout, ein,
                  back, lerp, col, ar_num, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)

W, H, FPS = 1920, 1080, 30
if os.environ.get("NEON_VERTICAL") == "1": W, H = 1080, 1920     # 9:16 shorts (neon_short.py sets this before importing)
N.W, N.H, N.CX = W, H, W / 2
G = N.G = 880 if W > H else 1300
CX = W / 2
SAND = (236, 200, 132); PINK = (255, 120, 170)


# ------------------------------------------------------------------ timing from the voice
def load_vo(vo_dir):
    lines = json.load(open(os.path.join(vo_dir, "lines.json"), encoding="utf-8"))
    T, t = [], 0.35
    for l in lines:
        T.append(t); t += float(l["dur"]) + (0.45 if l["text"].rstrip().endswith(("!", "؟")) else 0.32)
    return lines, T, t + 0.9


# ------------------------------------------------------------------ set pieces
_ST = np.random.default_rng(11).random((90, 3))
def sky(c, t, a=1.0):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, 700), 1500, [skia.Color(44, 46, 60), skia.Color(18, 19, 26), skia.Color(8, 8, 12)])))
    for x, y, p in _ST:
        tw = 0.45 + 0.55 * math.sin(t * (1.5 + 3 * p) + p * 20)
        c.drawCircle(x * W, y * 560, 1.6 + 2.2 * p, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.75 * tw * a)))

def dunes(c, t, off=0.0, a=1.0, y=None):
    y = G if y is None else y
    for k, (amp, shade, sp) in enumerate(((70, (24, 26, 34), 0.3), (40, (30, 32, 41), 0.6))):
        p = skia.Path(); p.moveTo(-60, H + 40)
        for xx in range(-60, W + 100, 40):
            p.lineTo(xx, y - 30 + 26 * k - amp * (0.5 + 0.5 * math.sin((xx + off * sp) * 0.004 + k * 2.1)))
        p.lineTo(W + 60, H + 40); p.close(); fill(c, p, shade, a)
    stroke(c, line((-40, y + 6), (W + 40, y + 6)), DIM, 3, 0.5 * a, glow=0.3, core=False)

def pyramid(c, cx, by, w, h, a=1.0, draw=1.0, rows=1.0, color=YEL, wd=8):
    tri = skia.Path(); tri.moveTo(cx - w / 2, by); tri.lineTo(cx, by - h); tri.lineTo(cx + w / 2, by); tri.close()
    fill(c, tri, (20, 20, 24), a)
    glow_blob(c, cx, by - h * 0.45, h * 0.9, color, 0.10 * a)
    c.save(); c.clipPath(tri, True)
    sh = skia.Path(); sh.moveTo(cx, by - h); sh.lineTo(cx + w / 2, by); sh.lineTo(cx + w * 0.16, by); sh.close()
    fill(c, sh, color, 0.10 * a)
    n = 16
    for i in range(1, n):
        if i / n > rows: break
        yy = by - h * i / n
        stroke(c, line((cx - w / 2, yy), (cx + w / 2, yy)), color, 2.5, 0.30 * a, glow=0.2, core=False)
    c.restore()
    stroke(c, tri, color, wd, a, trim=(0, draw))
    stroke(c, line((cx, by - h), (cx + w * 0.16, by)), color, wd * 0.6, 0.7 * a * seg(draw, 0.6, 1), glow=0.5)

def ufo(c, x, y, s, t, a=1.0, beam=0.0):
    if beam > 0:
        b = skia.Path(); b.moveTo(x - 50 * s, y + 14 * s); b.lineTo(x + 50 * s, y + 14 * s)
        b.lineTo(x + 210 * s, y + 520 * s); b.lineTo(x - 210 * s, y + 520 * s); b.close()
        c.drawPath(b, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
            [(0, y), (0, y + 520 * s)], [col(CYAN, 0.42 * beam * a), col(CYAN, 0.0)]),
            MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(x - 150 * s, y - 26 * s, x + 150 * s, y + 26 * s))
    fill(c, body, (18, 20, 28), a); stroke(c, body, CYAN, 6, a, glow=1.3)
    dome = skia.Path(); dome.addArc(skia.Rect.MakeLTRB(x - 70 * s, y - 78 * s, x + 70 * s, y + 30 * s), 180, 180)
    stroke(c, dome, CYAN, 5, a, glow=1.0)
    for k in range(5):
        on = (int(t * 8) + k) % 5 == 0
        c.drawCircle(x + (k - 2) * 52 * s, y + 2 * s, 7 * s, skia.Paint(AntiAlias=True, Color=col(YEL if on else WHITE, a)))

def block(c, x, y, w, h, a=1.0, color=SAND):
    r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y), 8, 8)
    fill(c, r, (30, 27, 22), a); stroke(c, r, color, 6, a, glow=0.9)

def haul(c, x, t, a=1.0, n=4, s=0.9):
    """A gang hauling a block on a sledge, walking right. x = sledge centre."""
    stroke(c, line((x - 150, G - 6), (x + 150, G - 6), (x + 190, G - 34)), SAND, 7, a)
    block(c, x, G - 14, 230, 150, a)
    for i in range(n):
        wx = x + 330 + i * 135; ph = t * 6.5 + i * 1.3
        hand = (wx - 40, G - 150 * s)
        stroke(c, line((x + 115, G - 110), hand), SAND, 4, 0.8 * a, glow=0.3)
        character(c, wx, G, s, t, a, walk=ph, look=0.8, arm=hand, blink_seed=i * 0.7)
    for k in range(6):                                   # sand kicked up
        ph = (t * 1.8 + k / 6) % 1.0
        c.drawCircle(x - 170 - 120 * ph, G - 6 - 40 * math.sin(ph * math.pi), 5 * (1 - ph),
                     skia.Paint(AntiAlias=True, Color=col(SAND, 0.7 * (1 - ph) * a)))

_GL = np.random.default_rng(5).random((7, 16, 4))
def papyrus(c, cx, cy, w, h, k, t, a=1.0):
    """A scroll unrolling (k 0..1) while lines of signs write themselves."""
    ww = w * (0.12 + 0.88 * eout(k)); L = cx - ww / 2; R = cx + ww / 2
    sheet = skia.Path(); sheet.addRect(skia.Rect.MakeLTRB(L, cy - h / 2, R, cy + h / 2))
    fill(c, sheet, (38, 33, 24), a); glow_blob(c, cx, cy, w * 0.6, SAND, 0.12 * a)
    stroke(c, sheet, SAND, 6, a, glow=0.8)
    for xx in (L, R):
        roll = skia.Path(); roll.addRoundRect(skia.Rect.MakeLTRB(xx - 22, cy - h / 2 - 26, xx + 22, cy + h / 2 + 26), 22, 22)
        fill(c, roll, (30, 26, 19), a); stroke(c, roll, SAND, 6, a, glow=0.8)
    c.save(); c.clipPath(sheet, True)
    wr = seg(k, 0.25, 1.0) * 7; pen = None
    for r in range(7):
        pr = clamp(wr - r)
        if pr <= 0: break
        yy = cy - h / 2 + 62 + r * (h - 110) / 6
        for j in range(16):
            if j / 16 > pr: break
            gx = cx + w / 2 - 70 - j * (w - 140) / 15; q = _GL[r, j]
            p = skia.Path(); p.moveTo(gx - 14, yy - 16 + 30 * q[0]); p.lineTo(gx + 12 * q[1], yy - 18 + 8 * q[2])
            p.lineTo(gx + 14, yy + 16 - 28 * q[3])
            if q[0] > 0.55: p.addCircle(gx, yy, 6 + 6 * q[1])
            stroke(c, p, YEL, 3.5, 0.95 * a, glow=0.7, core=False); pen = (gx - 20, yy)
    c.restore()
    if pen and wr < 7:                                    # the writer's hand and reed pen
        px, py = pen[0] + math.sin(t * 30) * 4, pen[1] + math.cos(t * 26) * 5
        stroke(c, line((px, py), (px - 70, py + 120)), WHITE, 6, a, glow=0.6)
        c.drawCircle(px - 78, py + 134, 30, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))

def tower(c, x, h, a=1.0, color=CYAN):
    p = skia.Path(); p.moveTo(x - 46, G); p.lineTo(x - 46, G - h * 0.55); p.lineTo(x - 16, G - h * 0.55)
    p.lineTo(x, G - h); p.lineTo(x + 16, G - h * 0.55); p.lineTo(x + 46, G - h * 0.55); p.lineTo(x + 46, G)
    stroke(c, p, color, 6, a, glow=1.0)

def bow(c, x, y, s, a=1.0, color=PINK):
    """Mariam's mark: a small neon bow on the head (Mohammed has none)."""
    hy = y - (52 + 118 + 46 * 0.72 + 46 * 0.78) * s; hx = x + 26 * s
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(hx, hy); p.lineTo(hx + sg * 26 * s, hy - 16 * s); p.lineTo(hx + sg * 26 * s, hy + 16 * s); p.close()
        fill(c, p, color, a)
    glow_blob(c, hx, hy, 60 * s, color, 0.5 * a)

def cam(c, zoom, px=None, py=None, shake=0.0, t=0.0):
    px = CX if px is None else px; py = H / 2 if py is None else py
    c.translate(CX + math.sin(t * 83) * shake, H / 2 + math.cos(t * 71) * shake); c.scale(zoom, zoom); c.translate(-px, -py)

def big(c, s, y, px, color, a=1.0, k=1.0):
    text(c, s, CX, y, px, color, a, 0.8 + 0.2 * back(k), maxw=W * 0.8)

def cap(c, s, t, t0, t1, color=WHITE, px=84, y=118):
    if t < t0 or t > t1 + 0.25: return
    k = back(seg(t, t0, t0 + 0.28)); a = seg(t, t0, t0 + 0.12) * (1 - seg(t, t1, t1 + 0.2))
    if y < 400:                                   # soft dark band so the caption never sits on bright art
        c.save(); c.resetMatrix()
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, y + px * 1.1)],
                                            [skia.Color(10, 10, 14, int(170 * a)), skia.Color(10, 10, 14, 0)])
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, y + px * 1.1), skia.Paint(Shader=sh)); c.restore()
    text(c, s, CX, y + (1 - eout(seg(t, t0, t0 + 0.3))) * 20, px, color, a, 0.72 + 0.28 * k, maxw=W * 0.8)


# ------------------------------------------------------------------ FILM 1 · cold open (FS-F0100, 8 lines)
def f01_cold(c, t, T, END):
    i = max(k for k in range(len(T)) if t >= T[k] - 0.18) if t >= T[0] - 0.18 else 0
    u = t - (T[i] - 0.18); nxt = (T[i + 1] - 0.18) if i + 1 < len(T) else END
    d = nxt - (T[i] - 0.18)
    c.save()
    if i == 0:                      # "how was it even built?" — tiny figure, giant pyramid drawing itself
        cam(c, lerp(1.0, 1.12, seg(u, 0, d)), CX + 60, 560, t=t)
        sky(c, t); dunes(c, t)
        pyramid(c, CX + 120, G, 1180, 700, draw=eout(seg(u, 0.0, 1.1)), rows=seg(u, 0.5, 1.6))
        character(c, 360, G, 0.62, t, look=0.9, arm=(400, G - 190) if u > 0.9 else None); bow(c, 360, G, 0.62)
    elif i == 1:                    # "aliens built it in a night!"
        cam(c, lerp(1.25, 1.12, eout(seg(u, 0, 0.6))), CX + 120, 420, t=t)
        sky(c, t); dunes(c, t)
        pyramid(c, CX + 120, G, 1180, 700)
        ux = CX + 120 + 30 * math.sin(t * 2.1); uy = lerp(-120, 110, back(seg(u, 0, 0.55))) + 8 * math.sin(t * 5)
        ufo(c, ux, uy, 1.0, t, beam=smooth(seg(u, 0.5, 0.9)))
        for k in range(4):
            ph = (u * 0.9 + k / 4) % 1.0
            if u > 0.7: block(c, ux - 90 + k * 60, lerp(G - 700 + 380, uy + 60, ph), 46, 34, 1 - ph)
    elif i == 2:                    # "no — Egyptian hands": the saucer is struck out, cut to the gang hauling
        if u < 0.75:
            cam(c, 1.14, CX + 120, 420, shake=10 * max(0, 1 - u / 0.4), t=t)
            sky(c, t); dunes(c, t); pyramid(c, CX + 120, G, 1180, 700)
            ufo(c, CX + 120 + 1500 * ein(seg(u, 0.35, 0.75)), 110 - 300 * ein(seg(u, 0.35, 0.75)), 1.0, t)
            N.xmark(c, CX + 120, 110, 110, seg(u, 0.02, 0.3), 1 - seg(u, 0.4, 0.7), w=22)
        else:
            v = u - 0.75
            cam(c, lerp(1.45, 1.25, eout(seg(v, 0, 0.8))), CX + 100 + 60 * v, G - 170, t=t)
            sky(c, t); dunes(c, t, off=v * 300)
            pyramid(c, 1500 - 40 * v, G, 760, 450, a=0.55, wd=5)
            haul(c, 560 + 70 * v, t)
    elif i == 3:                    # "a written proof, by the hand of a man who moved the stone himself"
        cam(c, lerp(1.0, 1.1, seg(u, 0, d)), t=t)
        sky(c, t, 0.5)
        papyrus(c, CX, 600, 1250, 560, seg(u, 0.0, d - 0.3), t)
    elif i == 4:                    # "written?! 4,000 years ago?" — her face
        cam(c, lerp(2.3, 2.6, seg(u, 0, d)), 700, G - 250, t=t)
        sky(c, t, 0.6); dunes(c, t)
        character(c, 700, G + 40, 1.5, t, look=0.5, fear=0.5 * smooth(seg(u, 0.1, 0.5)), legs=False); bow(c, 700, G + 40 + 78, 1.5)
    elif i == 5:                    # "more — about 4,500": the count runs past her guess
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), t=t)
        sky(c, t, 0.6); dunes(c, t)
        pyramid(c, CX, G, 900, 520, a=0.35, wd=5)
    elif i == 6:                    # "tallest building on Earth for ~3,800 years"
        k = seg(u, 1.6, d - 0.5)
        cam(c, lerp(1.05, 0.96, smooth(seg(u, 0, d))), CX, 520, t=t)
        sky(c, t); dunes(c, t)
        pyramid(c, 620, G, 980, 610)
        stroke(c, line((80, G - 610), (W - 80, G - 610)), YEL, 4, 0.9, glow=0.8, dash=(26, 22), phase=-t * 60)
        for j, (x, h) in enumerate(((1180, 300), (1340, 420), (1500, 520), (1680, 670))):
            g = eout(seg(k, j * 0.22, j * 0.22 + 0.3))
            if g > 0: tower(c, x, h * g, color=CYAN if j < 3 else WHITE)
    else:                           # "tell me the story from the start!" — title
        cam(c, lerp(1.12, 1.0, eout(seg(u, 0, 1.0))), CX, 560, t=t)
        sky(c, t); dunes(c, t)
        pyramid(c, CX, G, 1180, 700, a=0.9)
        character(c, 300, G, 0.6, t, look=0.8, arm=(345, G - 185 - 12 * math.sin(t * 9))); bow(c, 300, G, 0.6)
        character(c, 440, G, 0.66, t, look=-0.5, blink_seed=1.1)
    c.restore()
    # ---- words on screen (screen space)
    if i == 0: cap(c, "الهرم ده اتبنى إزاي؟", t, T[0], nxt - 0.2)
    elif i == 1: cap(c, "فضائيين؟!", t, T[1] + 0.2, nxt - 0.2, CYAN, 110)
    elif i == 2: cap(c, "بإيدين مصريين", t, T[2] + 0.9, nxt - 0.2, YEL, 104)
    elif i == 3: cap(c, "وعندنا دليل مكتوب", t, T[3], nxt - 0.2, SAND)
    elif i == 4:
        k = seg(u, 0.5, 0.8); big(c, "٤٬٠٠٠ سنة؟", 520, 170, WHITE, k * (1 - seg(t, nxt - 0.2, nxt)), k)
    elif i == 5:
        k = seg(u, 0.5, 1.6); n = int(round(lerp(4000, 4500, eout(k)) / 10) * 10)
        big(c, ar_num(n)[0] + "٬" + ar_num(n)[1:] + " سنة", 470, 220, YEL, seg(u, 0, 0.2) * (1 - seg(t, nxt - 0.2, nxt)), seg(u, 0, 0.3))
        cap(c, "أكتر", t, T[5], T[5] + 1.0, YEL, 104)
    elif i == 6:
        cap(c, "أعلى مبنى في الدنيا", t, T[6], nxt - 0.2, YEL, 96)
        k = seg(u, 1.6, d - 0.5); n = int(round(3800 * eout(k) / 100) * 100)
        if k > 0: text(c, (ar_num(n)[0] + "٬" + ar_num(n)[1:] if n >= 1000 else ar_num(n)) + " سنة", 1430, 250, 120, WHITE, seg(k, 0, 0.1), maxw=700)
    else:
        k = seg(u, 0.5, 0.9)
        big(c, "الهرم الأكبر اتبنى إزاي بجد؟", 330, 124, YEL, k, k)
    fl = max((0.0,) + tuple(1 - abs(t - (x - 0.18)) / 0.07 for x in T[1:]))      # a 2-frame light cut between shots
    if fl > 0: c.drawPaint(skia.Paint(Color=skia.Color(255, 250, 230, int(60 * fl))))


def frame(t, T, END):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    N.CLOUD_A[0] = 1.0
    f01_cold(c, t, T, END)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, H / 2), 1300, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 150)])))
    fade = seg(t, END - 0.5, END)
    if fade > 0: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(255 * fade))))
    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ------------------------------------------------------------------ sound: voice + an attention-grabbing score
SR = 44100
def mix(vo_dir, T, END, out):
    n = int((END + 0.2) * SR); t = np.arange(n) / SR; m = np.zeros(n)
    # D Hijaz (D Eb F# G A Bb C): instantly "Egypt", dark and driving. Low drone + eighth-note bass + a short motif.
    D2, A2 = 73.42, 110.0
    m += (N._tone(D2 / 2, t) + 0.6 * N._tone(D2, t) + 0.4 * N._tone(A2, t)) * 0.30
    bass = [73.42, 73.42, 146.83, 73.42, 77.78, 73.42, 110.0, 92.5]; tt = 0.0; k = 0
    while tt < END - 0.6:
        N._pluck(m, tt, bass[k % 8], 0.16 if k % 4 == 0 else 0.10, 0.17); tt += 0.25; k += 1
    motif = [293.66, 311.13, 369.99, 392.0, 369.99, 311.13, 293.66, 0, 440.0, 466.16, 440.0, 392.0, 369.99, 311.13, 293.66, 0]
    tt = 0.5; k = 0
    while tt < END - 1.0:
        f = motif[k % 16]
        if f: N._pluck(m, tt, f, 0.085, 0.32); N._pluck(m, tt, f * 2, 0.03, 0.25)
        tt += 0.5; k += 1
    for x in T[1:]: N._hit(m, x - 0.18, 49, 0.32, 0.3, 146.83)
    N._hit(m, 0.02, 37, 0.8, 0.6, 73.42)
    rev = np.zeros(n)
    for d_ms, g in ((41, .30), (67, .22), (97, .17), (149, .12), (211, .08)):
        dd = int(d_ms / 1000 * SR); rev[dd:] += g * m[:n - dd]
    m = (m + 0.4 * rev) * np.clip(t / 0.05, 0, 1) * np.clip((END + 0.1 - t) / 1.0, 0, 1)
    m = np.tanh(m * 1.1); m = m / np.abs(m).max() * 0.9
    v = np.zeros(n)
    for i, at in enumerate(T):
        with wave.open(os.path.join(vo_dir, "%02d.wav" % i)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768.0; sr = w.getframerate()
        x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.16
        j = int(at * SR); x = x[:max(0, n - j)]; v[j:j + len(x)] += x
    kk = int(0.18 * SR); e = np.clip(np.convolve(np.abs(v), np.ones(kk) / kk, "same") / 0.05, 0, 1)
    m = m * (0.60 - 0.42 * e) + np.clip(v, -0.98, 0.98); m = m / np.abs(m).max() * 0.92
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())


def render(vo_dir, out):
    lines, T, END = load_vo(vo_dir); wav = out + ".wav"; mix(vo_dir, T, END, wav)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
         "-i", "-", "-i", wav, "-vf", "noise=alls=3:allf=t,scale=out_color_matrix=bt709,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(END * FPS)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS, T, END)).tobytes())
        if i % 150 == 0: print("[film] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(wav); print("[film] wrote", out, "%.1fs" % END)


if __name__ == "__main__":
    if sys.argv[1] == "render": render(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "sheet":
        lines, T, END = load_vo(sys.argv[2])
        ts = []
        for i in range(len(T)):
            nx = T[i + 1] if i + 1 < len(T) else END
            ts += [T[i] + 0.25 * (nx - T[i]), T[i] + 0.8 * (nx - T[i])]
        ims = [Image.fromarray(frame(x, T, END)).resize((480, 270)) for x in ts]
        sh = Image.new("RGB", (480 * 4, 270 * 4))
        for i, im in enumerate(ims): sh.paste(im, ((i % 4) * 480, (i // 4) * 270))
        sh.save(sys.argv[3])
