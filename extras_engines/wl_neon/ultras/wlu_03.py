# -*- coding: utf-8 -*-
"""WL-N03 (neon ultra, February 2027): the DNA in one of your cells, unrolled, is about 2 metres long.

Fact: a human diploid cell holds about 6.4 billion base pairs; at 0.34 nm per base pair that is ~2.2 m of DNA,
usually quoted as "about 2 metres" (Annunziato A., "DNA Packaging: Nucleosomes and Chromatin", Nature Education
1(1):26 (2008); NIH NHGRI). Drawn to scale in the wide shot: 340 px per metre, a 1.7 m adult for comparison.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N03", "dna-two-metres"
TITLE = "What If You Unrolled the DNA in One Cell? 🧬"
LINES = ["Unroll the DNA in just one of your cells.", "It stretches two metres.", "Taller than you!"]
GAP = [0.26, 0.22, 0.0]
HOOK = [("ONE CELL'S DNA,", WHITE), ("UNROLLED", GOLD)]
CHORDS = [K.Am, K.F, K.C]
PPM = 340.0
HX = 760                                         # helix x


def HOOK_OUT(): return K.S[1] - 0.12


def T_TWO(): return K.wt("two", "2", after=K.S[1])


def cell(c, x, y, r, t, a=1.0, coil=1.0):
    """a cell: cyan membrane, gold nucleus with a tight DNA coil inside"""
    wob = 1 + 0.02 * math.sin(t * 3)
    fill(c, circle(x, y, r * wob), CYAN, 0.10 * a); K.stroke(c, circle(x, y, r * wob), CYAN, max(3, r * 0.04), a, 1.0)
    rn = r * 0.45
    fill(c, circle(x, y, rn), GOLD, 0.14 * a); K.stroke(c, circle(x, y, rn), GOLD, max(2.5, r * 0.03), a, 0.9)
    if coil > 0.01:
        p = K.skia.Path()
        for i in range(181):
            u = i / 180; ang = u * 26 + t * 1.5; rr = rn * 0.75 * (0.25 + 0.75 * abs(math.sin(u * 9)))
            q = (x + math.cos(ang) * rr, y + math.sin(ang) * rr)
            p.moveTo(*q) if i == 0 else p.lineTo(*q)
        K.stroke(c, p, WHITE, max(2, r * 0.018), 0.8 * a * coil, 0.6, core=False)


def helix(c, x, y0, y1, t, a=1.0, w=46):
    """a double helix standing from y0 (bottom) up to y1"""
    if y0 - y1 < 4: return
    n = int((y0 - y1) / 6) + 2
    for strand, colr in ((0, GOLD), (math.pi, CYAN)):
        p = K.skia.Path()
        for i in range(n):
            yy = y0 - (y0 - y1) * i / (n - 1)
            q = (x + w * math.sin((y0 - yy) / 38 + t * 3 + strand), yy)
            p.moveTo(*q) if i == 0 else p.lineTo(*q)
        K.stroke(c, p, colr, 6, a, 0.9)
    yy = y0 - 10
    while yy > y1 + 6:                                      # rungs
        ph = (y0 - yy) / 38 + t * 3
        xa, xb = x + w * math.sin(ph), x + w * math.sin(ph + math.pi)
        K.stroke(c, line((xa, yy), (xb, yy)), WHITE, 3, 0.45 * a, 0.3, core=False)
        yy -= 19


def sc_hook(c, t):
    """close-up: one cell, its DNA coiled tight in the nucleus; Watt peers through a magnifier"""
    K.stage(c, t, ground=False)
    with K.cam(c, 1.0 + 0.06 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, 0.02, 9, 0.35), t):
        cell(c, 600, 900, 250, t)
        K.ring(c, 600, 900, t, K.wt("cells") if K.WORDS else 1.5, 340, GOLD, 0.6)
        K.watt(c, 200, 1380, 1.0, t, look=0.9, arm=(330, 1080))
        K.stroke(c, circle(380, 1040, 60), WHITE, 6, 0.9, 0.8)                  # the magnifier
        K.stroke(c, line((338, 1082), (300, 1120)), WHITE, 9, 0.9, 0.6)


def sc_unroll(c, t):
    """the to-scale wide: the DNA unspools up out of the cell to 2 m; camera pulls back from the cell"""
    K.stage(c, t)
    t2 = T_TWO()
    grow = smooth(seg(t, K.S[1], t2 + 0.35))
    zk = eout(seg(t, K.S[1] - 0.04, K.S[1] + 0.7))
    z = lerp(1.18, 1.0, zk)                                                     # gentle settle after the hard cut
    fx, fy = lerp(HX - 130, W / 2, zk), lerp(G - 200, H / 2, zk)
    with K.cam(c, z, fx, fy, K.punch(t, t2, 9), t):
        cell(c, HX - 130, G - 34, 32, t, coil=1 - grow)
        K.stroke(c, line((HX - 100, G - 30), (HX - 30, G - 8)), GOLD, 4, grow, 0.6, core=False)
        helix(c, HX, G - 6, G - 6 - 2.0 * PPM * grow, t)
        K.vdim_arrow(c, HX + 140, G, G - 2.0 * PPM, "2 M", GOLD, seg(t, t2, t2 + 0.5), 60, side=1)
        K.watt(c, 330, G, 1.7 * PPM / K.WATT_H, t, look=1.0)
        if t >= K.S[2] - 0.05:                                                 # your height, dashed
            ky = seg(t, K.S[2], K.S[2] + 0.35)
            yy = G - 1.7 * PPM
            K.stroke(c, line((200, yy), (lerp(200, HX + 60, ky), yy)), CYAN, 4, 0.9, 0.6, dash=(16, 12), core=False)
            K.text(c, "YOU", 150, yy, 46, CYAN, ky, wt_="ExtraBold")
            K.ring(c, HX, G - 6 - 2.0 * PPM, t, K.S[2] + 0.1, 90, GOLD, 0.6)
            K.sparks(c, HX, G - 6 - 2.0 * PPM, t, K.S[2] + 0.1, 14, GOLD, 150, 3, 0.6)


def shots():
    return [(0.0, sc_hook), (K.S[1] - 0.04, sc_unroll)]


def captions(c, t):
    t2 = T_TWO()
    K.cap(c, "STRETCHED OUT", t, K.S[1], t2 - 0.1, 300, 112, WHITE)
    K.cap(c, "2 METRES", t, t2, K.S[2] - 0.12, 300, 126, GOLD)
    K.cap(c, "LONG", t, t2 + 0.2, K.S[2] - 0.12, 428, 118, WHITE)
    K.cap(c, "TALLER", t, K.S[2], K.NUDGE_T - 0.08, 300, 126, GOLD)
    K.cap(c, "THAN YOU!", t, K.S[2] + 0.2, K.NUDGE_T - 0.08, 428, 118, WHITE)


def cues():
    return [(0.02, "open"), (K.wt("cells"), "ding2"), (K.S[1], "cut"), (T_TWO(), "land"), (K.S[2], "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
