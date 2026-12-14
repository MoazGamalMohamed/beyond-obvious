# -*- coding: utf-8 -*-
"""WL-N13 (neon ultra, March 2027): shuffle a deck of cards and that order has probably never existed before.

Fact: a 52-card deck can be ordered in 52! = 80,658,175,170,943,878,571,660,636,856,403,766,975,289,505,440,
883,277,824,000,000,000,000 ways (about 8 x 10^67). Even if every person who ever lived had shuffled a deck every
second since the Big Bang, they would have made only a vanishing fraction of the possible orders, so a well-
shuffled deck is almost certainly in an order no deck has ever been in.
Source: the factorial 52! (exact value); e.g. Bayer D. & Diaconis P., "Trailing the dovetail shuffle to its lair",
Annals of Applied Probability 2, 294 (1992).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N13", "deck-never-before"
TITLE = "What If You Shuffled a Deck of Cards? 🃏"
LINES = ["Shuffle a deck of cards.", "That order has probably never existed before!"]
GAP = [0.42, 0.0]
HOOK = [("SHUFFLE A DECK", WHITE), ("OF CARDS", GOLD)]
CHORDS = [K.F, K.C, K.Am]
F52 = "80658175170943878571660636856403766975289505440883277824000000000000"
RANKS = ["A", "K", "Q", "J", "7", "3"]


def HOOK_OUT(): return K.S[1] - 0.12


def T_NEVER(): return K.wt("never", after=K.S[1])


def card(c, x, y, ang, s, a, i):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    r = K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(-80, -112, 160, 224), 16, 16)
    p = K.skia.Path(); p.addRRect(r)
    fill(c, p, (20, 26, 60), 0.95 * a); K.stroke(c, p, WHITE if i % 2 else CYAN, 5, a, 0.7)
    K.text(c, RANKS[i % 6], 0, 0, 110, RED if i % 3 == 0 else WHITE, a, wt_="Black")
    c.restore()


def sc_shuffle(c, t):
    """two half-decks riffle into one, over and over"""
    K.stage(c, t)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, 0, t):
        for i in range(14):
            ph = (t * 1.6 + i * 0.071) % 1.0
            side = -1 if i % 2 == 0 else 1
            x = lerp(540 + side * 230, 540, smooth(seg(ph, 0.2, 0.7)))
            y = lerp(860, 900 - i * 4, smooth(seg(ph, 0.2, 0.7))) - 140 * math.sin(math.pi * seg(ph, 0.2, 0.7))
            ang = side * 12 * (1 - seg(ph, 0.3, 0.7))
            card(c, x, y, ang, 1.15, 1.0, i)
        K.watt(c, 900, G, 0.9, t, look=-0.6)


def sc_number(c, t):
    """52! written out in full: 68 digits that pour in row by row"""
    K.stage(c, t, ground=False)
    tn = T_NEVER()
    k = seg(t, K.S[1], tn)
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, tn, 10), t):
        K.text(c, "52 CARDS CAN LINE UP IN", W / 2, 620, 52, DIM, seg(t, K.S[1], K.S[1] + 0.3), wt_="ExtraBold")
        rows = [F52[i:i + 12] for i in range(0, len(F52), 12)]
        shown = int(len(F52) * smooth(k))
        n = 0
        for j, rw in enumerate(rows):
            for i, ch in enumerate(rw):
                if n >= shown: break
                K.text(c, ch, 540 - 5.5 * 70 + i * 70, 740 + j * 104, 84, GOLD if n < 2 else WHITE, 1.0, wt_="ExtraBold")
                n += 1
        K.text(c, "WAYS", W / 2, 740 + 6 * 104 + 30, 84, CYAN, seg(t, tn - 0.1, tn + 0.2), wt_="Black")


def shots():
    return [(0.0, sc_shuffle), (K.S[1] - 0.04, sc_number)]


def captions(c, t):
    tn = T_NEVER()
    K.cap(c, "THAT EXACT ORDER?", t, K.S[1], tn - 0.04, 300, 104, WHITE)
    K.cap(c, "NEVER BEFORE", t, tn, K.NUDGE_T - 0.08, 330, 140, GOLD)


def cues():
    tn = T_NEVER()
    return [(0.02, "open"), (K.S[1], "cut")] + [(K.S[1] + 0.15 + i * 0.12, "tick") for i in range(int((tn - K.S[1]) / 0.12))] \
        + [(tn, "land"), (tn + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
