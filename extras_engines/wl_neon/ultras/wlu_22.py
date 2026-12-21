# -*- coding: utf-8 -*-
"""WL-N22 (neon ultra, April 2027, WL-E42): Antarctic icefish have clear blood: no red blood cells, no haemoglobin.

Fact: icefish (family Channichthyidae) are the only vertebrates without red blood cells and haemoglobin; their thin,
colourless blood carries less than 10 % of the oxygen of red-blooded relatives, and they make up for it with bigger
hearts that pump more blood and wider blood vessels.
Source: American Museum of Natural History, "Cold-blooded and clear-blooded" (amnh.org); Kim B.-M. et al.,
"Antarctic blackfin icefish genome reveals adaptations to extreme environments", Nat. Ecol. Evol. 3, 469 (2019).
New this episode: side-by-side test tubes (yours red, the icefish's clear) after a swim under the ice.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N22", "icefish-clear-blood"
TITLE = "What If Your Blood Was Clear? 🐟"
LINES = ["Antarctic icefish have no red blood cells at all.", "Their blood is as clear as water!"]
GAP = [0.45, 0.0]
SPEED = 0.98
HOOK = [("WHAT IF YOUR", WHITE), ("BLOOD WAS CLEAR?", GOLD)]
CHORDS = [K.Dm, K.Am, K.F]
FOLLOW_REASON = "NEXT: THE FASTEST WIND EVER"


def HOOK_OUT(): return K.S[0] + 0.1


def T_NO(): return K.wt("no", after=K.S[0])
def T_CLEAR(): return K.wt("clear", after=K.S[1])


def icefish(c, x, y, s, t, a=1.0):
    """long-snouted neon icefish, see-through body with its big heart glowing"""
    sw = 10 * math.sin(t * 5)
    p = K.skia.Path(); p.moveTo(x - 260 * s, y)
    p.quadTo(x - 120 * s, y - 90 * s, x + 120 * s, y - 50 * s); p.lineTo(x + 230 * s, y - 20 * s)
    p.lineTo(x + 240 * s, y + 4 * s); p.quadTo(x + 60 * s, y + 70 * s, x - 260 * s, y); p.close()
    fill(c, p, CYAN, 0.08 * a); K.stroke(c, p, CYAN, 6 * s, a, 1.0)
    tail = K.poly((x - 260 * s, y), (x - 340 * s, y - 70 * s + sw), (x - 330 * s, y + 70 * s + sw))
    K.stroke(c, tail, CYAN, 5 * s, a, 0.9)
    K.stroke(c, line((x - 40 * s, y - 70 * s), (x - 120 * s, y - 150 * s), (x + 20 * s, y - 72 * s)), CYAN, 4 * s, a, 0.7)   # fin
    K.stroke(c, circle(x + 170 * s, y - 24 * s, 12 * s), WHITE, 4 * s, a, 0.9)                                    # eye
    hb = 1 + 0.15 * max(0.0, math.sin(t * 9))
    K.glow_blob(c, x + 90 * s, y + 10 * s, 50 * s * hb, PINK, 0.5 * a)
    K.stroke(c, circle(x + 90 * s, y + 10 * s, 18 * s * hb), PINK, 4 * s, a, 1.0)


def sc_swim(c, t):
    """under the Antarctic ice: an icefish glides past"""
    K.stage(c, t, ground=False)
    tn = T_NO()
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, tn, 7), t):
        for i in range(7):                                                 # ice ceiling
            x = i * 170 - 20
            K.stroke(c, K.poly((x, 640), (x + 85, 700 + (i % 3) * 25), (x + 170, 640), close=False), WHITE, 4, 0.7, 0.6, core=False)
        K.text(c, "ANTARCTIC ICE", W / 2, 600, 40, DIM, 1.0, wt_="ExtraBold")
        x = lerp(470, 640, seg(t, 0, K.S[1]))
        icefish(c, x, 1000, 1.25, t)
        kn = seg(t, tn - 0.05, tn + 0.3)
        if kn > 0:
            K.text(c, "NO RED BLOOD CELLS", W / 2, 1250, 58, GOLD, kn, 0.8 + 0.2 * back(kn), wt_="ExtraBold")


def tube(c, x, y, col_, t, k, label, lc):
    body = K.skia.Path(); body.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 70, y - 420, 140, 440), 70, 70))
    lvl = y - 40 - 320 * k
    liq = K.skia.Path(); liq.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 58, lvl, 116, y + 8 - lvl), 58, 58))
    fill(c, liq, col_, 0.55 if col_ != WHITE else 0.06)
    K.stroke(c, line((x - 58, lvl), (x + 58, lvl)), col_, 5, 1.0, 1.0)
    K.stroke(c, body, WHITE, 6, 1.0, 0.9)
    K.text(c, label, x, y + 90, 52, lc, 1.0, wt_="ExtraBold")


def sc_tubes(c, t):
    """two test tubes: yours fills red, the icefish's stays clear"""
    K.stage(c, t)
    tc = T_CLEAR()
    k = eout(seg(t, K.S[1] + 0.05, tc + 0.3))
    with K.cam(c, 1.0, W / 2, 980, K.punch(t, tc, 10), t):
        tube(c, 330, G - 40, RED, t, k, "YOU", WHITE)
        tube(c, 750, G - 40, WHITE, t, k, "ICEFISH", CYAN)
        if t > tc:
            K.sparks(c, 750, G - 380, t, tc, 12, CYAN, 200, 3)


def shots():
    return [(0.0, sc_swim), (K.S[1] - 0.04, sc_tubes)]


def captions(c, t):
    K.cap(c, "CLEAR AS WATER", t, T_CLEAR(), K.NUDGE_T - 0.08, 330, 116, GOLD)


def cues():
    return [(0.02, "open"), (T_NO(), "no"), (K.S[1], "cut"), (T_CLEAR(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
