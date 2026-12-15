# -*- coding: utf-8 -*-
"""FS-T003 — تسوتومو ياماغوتشي: survived BOTH atomic bombs (Hiroshima 6 Aug + Nagasaki 9 Aug 1945), the one
person Japan officially recognised as a double-hibakusha; lived to 93. Verified true.

Runs on the shared engine: `python st_t003.py sheet /tmp/t003.png`  or  `render OUT.mp4 <pkgdir> FS-T003`.
On-screen captions carry NO harakat; «ناجازاكي» spelled with ج to match the Egyptian voice.
"""
import math, skia
import story_engine as E
from story_engine import S, W, H, CX, col, seg, eout, lerp, GOLD, AMBER, PAPER, INK, INK2, CYANW


# ---- signature elements (atomic flash + a skyline), composed from the shared primitives ----
def _skyline(c, basey, color, seed=3, pan=0.0, n=15):
    r = __import__("numpy").random.RandomState(seed)
    xs = r.uniform(-60, W + 60, n); ws = r.uniform(44, 120, n); hs = r.uniform(120, 420, n)
    for i in range(n):
        x = (xs[i] - pan) % (W + 120) - 60
        S.soft_rect(c, x - ws[i] / 2, basey - hs[i], x + ws[i] / 2, basey, color, 0.97)
        S.soft_rect(c, x - ws[i] / 2, basey - hs[i], x - ws[i] / 2 + 8, basey, E.lerp3(color, (70, 80, 110), 0.3), 0.4)


def _bloom(c, x, y, k, a=1.0):
    """An atomic flash: blinding core → expanding dome → rising mushroom column + ground underlight."""
    if a <= 0.01: return
    r = 120 + 520 * E.ein(k)
    S.glow(c, x, y, r * 1.6, (255, 250, 235), 0.85 * a)
    S.glow(c, x, y, r, (255, 210, 150), 0.7 * a)
    dome = skia.Path(); dome.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180, 180)
    dome.close()
    S.soft_rect(c, x - r, y, x + r, y + 40, (255, 190, 120), 0.5 * a, blur=30)
    # mushroom column rising
    col_h = 420 * E.eout(seg(k, 0.3, 1.0))
    for i in range(6):
        yy = y - col_h * (i / 5); rr = (60 + 120 * (i / 5)) * E.eout(seg(k, 0.4, 1.0))
        S.blob(c, x + 18 * math.sin(i + k * 3), yy, rr, rr * 0.8, (255, 170, 110), 0.4 * a, blur=18, add=True)
    S.blob(c, x, y - col_h, 160 * E.eout(seg(k, 0.5, 1.0)), 110 * E.eout(seg(k, 0.5, 1.0)),
           (255, 150, 90), 0.4 * a, blur=24, add=True)


@E.scene("twin")
def _twin(c, t, u, p):
    E.stage(c, "STORM")
    for bx, ph in ((W * 0.24, 0.0), (W * 0.76, 1.2)):
        _bloom(c, bx, 980, 0.4 + 0.5 * abs(math.sin(u * 1.1 + ph)), a=0.8)
    E.actor(c, "stand", (CX, 1360), 0.84, t, rim=AMBER, rim_a=0.55, fear=0.2)


@E.scene("city")
def _city(c, t, u, p):
    E.stage(c, "DAWN", ground_y=1380, ground_col=INK2, t=t)
    _skyline(c, 1380, (12, 14, 24), seed=3, pan=6 * math.sin(t * 0.1))
    S.glow(c, W * 0.7, 300, 300, GOLD, 0.2)
    E.actor(c, "walk", (lerp(W * 0.22, W * 0.5, eout(seg(u, 0, 4))), 1346), 0.56, t, facing=1)


@E.scene("blast")
def _blast(c, t, u, p):
    E.stage(c, "STORM", ground_y=1380, ground_col=INK, t=t)
    _skyline(c, 1380, (9, 11, 19), seed=p.get("seed", 3))
    k = seg(u, 0.1, 2.6)
    _bloom(c, p.get("bx", W * 0.5), 940, k)
    E.actor(c, "stand", (CX, 1352), 0.5, t, facing=1, rim=(255, 180, 120), rim_a=0.6, fear=0.7)
    if u < 0.4: S.flash(c, 1 - u / 0.4, (255, 250, 240))


@E.scene("ash_walk")
def _ash(c, t, u, p):
    E.stage(c, "STORM", ground_y=1360, ground_col=INK, t=t)
    S.soft_rect(c, 0, 0, W, 520, (60, 40, 36), 0.4, blur=70)          # dust-choked sky
    for x in (W * 0.2, W * 0.5, W * 0.8):                            # broken skyline stumps
        S.soft_rect(c, x - 40, 1360 - 180, x + 40, 1360, (8, 9, 15), 0.95)
    S.motes(c, t, 70, (150, 130, 120), 0.45, y0=0, y1=1360, speed=40, seed=7)
    E.actor(c, "walk", (lerp(W * 0.6, W * 0.34, eout(seg(u, 0, 4))), 1330), 0.58, t, facing=-1,
            rim=(230, 150, 110), rim_a=0.5, cadence=3.0)


@E.scene("reveal_city")
def _reveal(c, t, u, p):
    E.stage(c, "DUSK", ground_y=1380, ground_col=INK2, t=t)
    _skyline(c, 1380, (14, 16, 26), seed=9, pan=4 * math.sin(t * 0.1))
    S.glow(c, CX, 1200, 120 + 30 * math.sin(t * 2), CYANW, 0.25 * seg(u, 0.4, 1.6))   # a location pin glow
    E.actor(c, "stand", (CX, 1352), 0.56, t, facing=1)


@E.scene("office")
def _office(c, t, u, p):
    E.stage(c, "VOID", ground_y=1440, ground_col=INK2, t=t)
    S.soft_rect(c, W * 0.58, 520, W * 0.94, 1040, (40, 52, 80), 0.6)     # window
    S.soft_rect(c, W * 0.58, 520, W * 0.94, 1040, (120, 150, 200), 0.25, blur=20)
    E.actor(c, "stand", (W * 0.34, 1410), 0.56, t, facing=1)
    E.actor(c, "stand", (W * 0.5, 1410), 0.54, t, facing=-1)
    k = seg(u, max(0.0, p.get("dur", 4) - 1.1), p.get("dur", 4))         # second flash floods the window
    if k > 0:
        S.glow(c, W * 0.76, 760, 600 * k, (255, 250, 240), 0.9 * k)


@E.scene("stand_ash")
def _stand_ash(c, t, u, p):
    E.stage(c, "DAWN", ground_y=1360, ground_col=INK, haze=(840, (120, 90, 80), 0.16), t=t)
    S.motes(c, t, 40, (170, 150, 140), 0.35, y1=1360, speed=20, seed=11)
    S.rays(c, W * 0.7, -120, GOLD, 0.14, t)
    E.actor(c, "stand", (CX, 1340), 0.62, t, facing=1, rim=GOLD, rim_a=0.55)


@E.scene("soleman")
def _soleman(c, t, u, p):
    E.stage(c, "VOID")
    S.glow(c, CX, 1080, 460, (44, 40, 60), 0.5)
    import numpy as np
    r = np.random.RandomState(5)
    for i in range(40):                                   # a field of faint figures
        x = 120 + (i % 8) * (W - 240) / 7; y = 620 + (i // 8) * 150
        if abs(x - CX) < 60 and abs(y - 1070) < 80: continue
        a = seg(u, 0.2 + i * 0.01, 0.8 + i * 0.01) * 0.5
        S._mini(c, x, y, a, color=(66, 70, 88), rim=(84, 90, 112))
    lit = E.smooth(seg(u, 1.4, 2.4))
    S.glow(c, CX, 1060, 70 + 30 * lit, GOLD, 0.6 * lit)
    S._mini(c, CX, 1086, 1.0, color=E.lerp3(PAPER, GOLD, lit), rim=GOLD)


SPEC = {
    "pre": "FS-T003", "title": "Yamaguchi — survived both atomic bombs",
    "bed": "../music/Darkest_Child.mp3", "bed_start": 0.0,
    "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "P",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "P", "Z"],
    "caps": [
        "راجل واحد عاش قنبلتين نوويتين في ٣ أيام... وعاش بعدهم ٦٥ سنة",
        "٦ أغسطس ١٩٤٥ — تسوتومو في هيروشيما لرحلة شغل",
        "نور أبيض غطى السما — القنبلة وقعت على بعد ٣ كيلومتر",
        "اتحرق نص جسمه وطبلة ودنه فرقعت... بس قام ورجع بلده",
        "بلده كانت... ناجازاكي",
        "بعد ٣ أيام، وهو بيحكي لمديره... نور أبيض تاني غطى السما",
        "القنبلة التانية وقعت على نفس المسافة بالظبط",
        "ومرة تانية... عاش",
        "الوحيد اللي اتسجّل رسمي إنه نجا من القنبلتين",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.4, "D": 4.6, "E": 3.6, "F": 4.6, "G": 4.2, "H": 3.8, "P": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "twin", "audio": "hook", "cam": (CX, 1100), "z0": 1.06, "zk": 0.10},
        "B": {"scene": "city", "audio": "calm", "cam": (CX, 1100)},
        "C": {"scene": "blast", "audio": "strike", "cam": (W * 0.5, 1000), "shake": 24, "shake_at": 0.6, "flash": [0.1]},
        "D": {"scene": "ash_walk", "audio": "quiet", "cam": (CX, 1120)},
        "E": {"scene": "reveal_city", "audio": "build", "cam": (CX, 1150)},
        "F": {"scene": "office", "audio": "build", "cam": (W * 0.6, 980), "dur": 4.6},
        "G": {"scene": "blast", "audio": "strike", "cam": (W * 0.5, 1000), "shake": 24, "shake_at": 0.6,
              "bx": W * 0.52, "seed": 7, "flash": [0.1]},
        "H": {"scene": "stand_ash", "audio": "rise", "cam": (CX, 1120)},
        "P": {"scene": "soleman", "audio": "peak", "cam": (CX, 1000)},
        "Z": {"scene": "endcard", "audio": "end", "tease": "بكرة: راجل تاه ٩ أيام في الصحرا ومشي ٣٠٠ كيلومتر غلط", "motif": "spark"},
    },
}

if __name__ == "__main__":
    E.run(SPEC)
