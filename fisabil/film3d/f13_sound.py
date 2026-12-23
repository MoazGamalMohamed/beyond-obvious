"""Story sounds of film 13, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A grand club under the sea: the tiny bell at the door, the flash of the cameras, the song of a whale through the wall, a clam played like a record, a glass rod that sings, a heart that gets slower and smaller until it is a drop,
a film projector that runs backwards. The rest comes from films 5 to 12."""
import numpy as np
import sfx as FX
import f12_sound                                                   # registers the sounds of films 5 to 12 as well

SR = FX.SR
R = np.random.default_rng(53000)
_env = f12_sound._env


def tinybell():
    """The smallest guest rings: two very small, very high bells."""
    n = int(1.3 * SR)
    x = np.zeros(n)
    for t0, a in ((0, .8), (.17, 1.)):
        k = int(t0 * SR)
        t = np.arange(n - k) / SR
        x[k:] += a * sum(g * np.sin(2 * np.pi * 2350 * h * t) * np.exp(-t * d) for g, h, d in ((1, 1, 5), (.5, 2.71, 9), (.25, 4.9, 15)))
    return FX._norm(x) * _env(n, .002, .4)


def flashes():
    """Reporters: old flash guns, a puff and a small whine each, all at once."""
    n = int(2.2 * SR)
    x = np.zeros(n)
    for i in range(9):
        k = int((.02 + .19 * i + R.uniform(-.06, .06) if i else 0) * SR)
        t = np.arange(n - k) / SR
        x[k:] += R.uniform(.5, 1) * (FX._norm(FX._bp(R.standard_normal(n - k), 700, 7000)) * np.exp(-t * 26) + .10 * np.sin(2 * np.pi * (2500 * t + 1700 * t ** 2)) * np.exp(-t * 7))
    return FX._norm(x) * _env(n, .001, .4)


def whalesong():
    """A bowhead behind the wall: slow notes that slide, far down, with their echo."""
    n = int(4.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for t0, d, a, b, g in ((.0, 1.7, 130, 82, 1), (1.5, 1.2, 96, 205, .8), (2.5, 1.7, 190, 74, 1)):
        u = np.clip((t - t0) / d, 0, 1)
        f = a + (b - a) * u ** 1.4 + 3.5 * np.sin(2 * np.pi * 5.2 * t)
        p = 2 * np.pi * np.cumsum(f) / SR
        x += g * np.sin(np.pi * u) ** 1.3 * (np.sin(p) + .45 * np.sin(2 * p) + .22 * np.sin(3 * p))
    y = x.copy()
    for d, g in ((.31, .45), (.67, .28), (1.05, .16)):
        k = int(d * SR)
        y[k:] += g * x[:-k]
    return FX._norm(y) * _env(n, .1, .9)


def record():
    """The needle runs over 507 years: crackle, and a small waltz on a music box, a little out of tune."""
    n = int(3.0 * SR)
    x = .10 * FX._norm(FX._bp(R.standard_normal(n), 900, 5000)) * .3
    for k in R.integers(0, n - 200, 70):
        x[k:k + 60] += R.uniform(.05, .22) * R.standard_normal(60)
    for i, f in enumerate((523, 784, 659, 587, 880, 784, 523, 784, 1047, 988, 784, 1047)):
        k = int((.12 + .21 * i) * SR)
        t = np.arange(n - k) / SR
        w = 1 + .006 * np.sin(2 * np.pi * 1.8 * (t + i * .21))
        x[k:] += (1. if i % 3 == 0 else .6) * (np.sin(2 * np.pi * f * t * w) + .35 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9)) * np.exp(-t * 4.2)
    return FX._norm(x) * _env(n, .02, .5)


def glassrod():
    """A wet finger on glass: one long, clear note that swells, and its fifth."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    v = 1 + .004 * np.sin(2 * np.pi * 4.6 * t)
    x = np.sin(2 * np.pi * 1046 * t * v) + .6 * np.sin(2 * np.pi * 1570 * t) * np.clip(t - .7, 0, 1) + .18 * np.sin(2 * np.pi * 2093 * t)
    return FX._norm(x * np.sin(np.pi * np.clip(t / 3.4, 0, 1)) ** .8) * _env(n, .3, 1.)


def shrink():
    """She gets smaller: a glass tone slides down and gets shorter and shorter, the last one is a drop."""
    n = int(2.5 * SR)
    x = np.zeros(n)
    k, g = 0., .34
    for i in range(11):
        a = int(k * SR)
        t = np.arange(n - a) / SR
        f = 900 * .90 ** i
        x[a:] += (1 - .055 * i) * np.sin(2 * np.pi * (f * t - 90 * t ** 2)) * np.exp(-t * (7 + 2.2 * i))
        k += g
        g *= .84
    return FX._norm(x) * _env(n, .002, .5)


def rewind():
    """The film runs backwards: chatter of the projector that gets faster, voices of the reel upside down."""
    n = int(2.3 * SR)
    t = np.arange(n) / SR
    p = np.cumsum(14 + 13 * t) / SR
    c = np.exp(-((p % 1) * 9))
    x = c * FX._norm(FX._bp(R.standard_normal(n), 600, 5200)) + .30 * np.sin(2 * np.pi * np.cumsum(300 + 420 * np.abs(np.sin(5.2 * t)) + 200 * t) / SR) * (.5 + .5 * np.sin(2 * np.pi * 8.5 * t))
    return FX._norm(x) * _env(n, .06, .12)


def bells():
    """Hundreds of small bells swim out, each one a note higher than the last."""
    n = int(4.4 * SR)
    x = np.zeros(n)
    sc = (523, 587, 659, 784, 880)
    for i in range(46):
        k = int((3.0 * (i / 46) ** .62 + R.uniform(0, .03)) * SR)
        t = np.arange(n - k) / SR
        f = sc[i % 5] * 2 ** (min(3, i // 9)) * R.choice((1, 1, 1.5 if i % 5 < 2 else 1))
        x[k:] += R.uniform(.3, .8) * (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 8)) * np.exp(-t * 4.5)
    return FX._norm(x) * _env(n, .002, .9)


FX.FX.update(tinybell=tinybell, flashes=flashes, whalesong=whalesong, record=record, glassrod=glassrod, shrink=shrink, rewind=rewind, bells=bells)


def s01(T):
    w, e = T.w, T.we
    k = e(4) + .35
    return ([("cut", 0, w(1)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", k - .3, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("muffle", w(10), e(10)), ("cut", w(11) - .1, w(12)), ("lift", w(12), e(12)), ("muffle", w(13), T.dur)],
            [("stamp", .15, 0), ("bubble", .5, -6), ("boing", w(1, -1), -6), ("harp", w(2), -4), ("deephum", w(2, 3), -7), ("ding", w(3, -1), -6), ("sting", w(4), -7), ("tinybell", k, 1), ("creep", w(5), -5), ("tinybell", w(6) - .2, -3), ("pop", w(6, -1), -4), ("sting", w(7), -6), ("bubble", w(7, 3), -6), ("paper", w(8), -2), ("ding", w(9), -4), ("ding", w(9, 2), -4), ("deskbell", w(9, -1), -4), ("aurora", w(10), -5), ("alarm", w(11, -1), -9), ("harp", w(12, 1), -4), ("creep", w(13), -4), ("snap", w(13, 1), -3)])


def s02(T):
    w, e = T.w, T.we
    k = e(3) + .35
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("cheer", 0, -7), ("flashes", .25, -1), ("flashes", w(0, 3), -4), ("sting", w(1), -5), ("paper", w(2, -1), -4), ("riser", w(2), -9), ("snap", w(3, 3), -3), ("twist", w(3, -1), -6), ("groan", k, -6), ("rustle", k + .3, -1), ("pop", k + 1.6, 1), ("flump", w(4), -4), ("boing", w(4, -1), -5), ("heart", w(5), -4), ("heart", w(5, 4), -4), ("thud", w(6), 1), ("sting", w(6, -1), -5), ("stamp", w(7), -1), ("whoosh", w(7, -1), -3), ("harp", w(8), -4), ("spoon", w(9), -3), ("ding", w(9, -1), -4)])


def s03(T):
    w, e = T.w, T.we
    k = e(3) + .2
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(5)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), T.dur)],
            [("rumble", 0, 1), ("coins", .3, -9), ("whalesong", w(1), -2), ("bubble", w(1, -1), -5), ("tinybell", w(2) + .1, -8), ("boing", w(2, -1), -5), ("whalesong", w(3), -9), ("ding", k + .3, -3), ("tick", w(4), -4), ("hammer", w(5), -5), ("clang", w(5, 2), -8), ("sting", w(6), -5), ("whalesong", w(6, 2), -4), ("clock", w(7), -5), ("aurora", w(7, -1), -5), ("snap", w(8, -1), -5), ("harp", w(9), -4), ("whoosh", w(10), -2), ("rumble", w(10, 3), -2), ("thud", w(10, -1), 0), ("whalesong", w(10, -1), -5)])


def s04(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(8, 3)), ("lift", w(8, 3), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("icesing", 0, -4), ("snore", .5, -6), ("deephum", w(1), -4), ("clock", w(1, 3), -5), ("spoon", w(2), -2), ("slurp", w(2, 1), -5), ("tick", w(3), -5), ("aurora", w(3), -5), ("whoosh", w(4), -4), ("glassrod", w(5), -7), ("icepop", w(5, 3), -5), ("harp", w(6), -4), ("ding", w(6, -1), -5), ("creep", w(7), -6), ("deskbell", w(7, -1), -4), ("sting", w(8), -5), ("rails", w(8, 3), -8), ("whistle", w(8, 3) + .3, -13), ("snap", w(8, -1), -4), ("lullaby", w(9), -7), ("boing", w(10, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    k = e(5) + .3
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, k), ("cut", k, w(6)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("muffle", w(9), T.dur)],
            [("tick", .2, -5), ("harp", w(1), -4), ("clock", w(1, 4), -5), ("bubble", w(2), -5), ("splash", w(3), -5), ("coins", w(3, 2), -8), ("boing", w(4, -1), -7), ("groan", w(5), -5), ("snap", w(5) + .3, -1), ("tick", w(5, 2), -4), ("tick", w(5, 3), -4), ("record", k, 0), ("sting", w(6), -7), ("cheer", w(6, -1), -11), ("bong", w(7, -1), -5), ("clock", w(8), -5), ("bong", w(8, -1), -7), ("aurora", w(9), -5), ("tinybell", w(9, -1), -8)])


def s06(T):
    w, e = T.w, T.we
    k = e(5) + .3
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", k - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), T.dur)],
            [("aurora", 0, -4), ("bubble", .5, -5), ("trumpet", w(1, 1), -10), ("fiddle", w(1, -1), -8), ("tick", w(2), -5), ("pop", w(2, 3), -4), ("sting", w(3), -5), ("rustle", w(3, -1), -2), ("harp", w(4), -3), ("deskbell", w(4, -1), -4), ("flump", w(5), -4), ("rustle", w(5, 2), -1), ("suck", k, -3), ("squish", k + .25, 0), ("sneeze", k + .7, -5), ("bubble", w(6), -5), ("pop", w(6, 5), -3), ("tinybell", w(6, -1), -7), ("boing", w(7), -5), ("creep", w(8), -5), ("rewind", w(8, 4), -9)])


def s07(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), T.dur)],
            [("deephum", 0, -3), ("aurora", .3, -6), ("tick", w(1), -4), ("glassrain", w(1, -1), -11), ("glassrod", w(2), -4), ("riser", w(2, 4), -7), ("creep", w(3), -6), ("bong", w(4), -4), ("icesing", w(4, 1), -4), ("boing", w(5), -5), ("quill", w(6), 0), ("quill", w(6, 4), -2), ("icepop", w(6, -1), -5), ("paper", w(7), -1), ("wind", w(7, -1), -5), ("ding", w(7, -1), -5), ("glassrod", w(8), -7), ("bong", w(8, -1), -6), ("tinybell", w(9), -2), ("sting", w(9, -1), -4)])


def s08(T):
    w, e = T.w, T.we
    k = e(0) + .3
    return ([("lift", 0, e(0)), ("lift", k, w(1) - 1.0), ("cut", w(1) - .75, w(4)), ("cut", w(4), w(5)), ("cut", w(5), w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("tinybell", .1, -1), ("swing", w(0, 1), -4), ("harp", k, -2), ("swing", k + .8, -5), ("bubble", k + 1.2, -6), ("creep", w(1) - 1.6, -5), ("timber", w(1) - .95, -7), ("clang", w(1) - .45, -3), ("thud", w(1) - .42, 3), ("reels", w(2), -5), ("snap", w(2, -1), -2), ("heart", w(3), -2), ("shrink", w(3, 2), -3), ("whoosh", w(4), -3), ("heart", w(4, 2), -4), ("shrink", w(5) - .2, -5), ("drip", w(5, -1), 1), ("bong", w(6), -3), ("tick", w(6, 3), -4), ("sting", w(7), -4), ("snip", w(7, -1), -1), ("snip", w(7, -1) + .25, -2), ("creep", w(8), -7), ("heart", w(9), -5), ("drip", w(9, -1), -3)])


def s09(T):
    w, e = T.w, T.we
    k = e(3) + .3
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("cut", k - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("clock", 0, -3), ("clock", w(1), -5), ("bong", w(1, -1), -7), ("sting", w(2, -1), -7), ("tick", w(3), -4), ("snore", w(3, -1), -8), ("drip", k, -2), ("twist", k + .5, -5), ("squish", k + .9, -2), ("riser", k + 1.0, -8), ("pop", w(4) - .1, 1), ("ding", w(4, -1), -4), ("tinybell", w(5), -4), ("lullaby", w(5, 3), -8), ("rewind", w(6), -5), ("sting", w(6, -1), -5), ("aurora", w(7), -4), ("harp", w(8), -1), ("cheer", w(8, 2), -7), ("tinybell", w(8, -1), -2)])


def s10(T):
    w, e = T.w, T.we
    k = e(1) + .25
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", k - .1, w(2)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), T.dur)],
            [("reels", 0, -3), ("rustle", .5, -3), ("boing", w(0, -1), -6), ("aurora", w(1), -5), ("wind", w(1, 1), -2), ("rewind", k, 1), ("pop", k + 1.7, 0), ("chew", w(2), -5), ("boing", w(2, -1), -5), ("birdsong", w(3), -7), ("harp", w(3, 3), -3), ("tick", w(4), -5), ("tinybell", w(4, 4), -3), ("squish", w(5), -5), ("bubble", w(5, 3), -5), ("twist", w(6), -5), ("pop", w(6, 1), -3), ("pop", w(6, 1) + .3, -4), ("snore", w(7), -5), ("hammer", w(7, -1), -1), ("ding", w(8), -4), ("aurora", w(8, 1), -5), ("hammer", w(9), -1), ("spoon", w(9, 3), 0), ("clang", w(9, -1), -7)])


def s11(T):
    w, e = T.w, T.we
    k = e(3) + .3
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", k - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(9, 3)), ("lift", w(9, 3), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), T.dur)],
            [("harp", 0, -4), ("gull", .4, -6), ("waves", w(1), -6), ("tick", w(1, 2), -4), ("boing", w(2), -5), ("paper", w(2, 1), -4), ("clock", w(3), -4), ("whoosh", w(3, -1), -4), ("glassrod", k, -4), ("sting", k + 1.3, -5), ("creep", w(4), -5), ("pop", w(5), -2), ("pop", w(5) + .25, -3), ("tinybell", w(5, -1), -3), ("boing", w(6, -1), -8), ("bong", w(7), -5), ("thud", w(7, -1), -1), ("creep", w(8), -6), ("snip", w(9), -1), ("rewind", w(9, 2), -4), ("pop", w(9, 3), 0), ("ding", w(9, -1), -4), ("stamp", w(10, 3), 2), ("paper", w(10, -1), 0), ("splash", w(11, -1), -5), ("boing", w(11), -6)])


def s12(T):
    w, e = T.w, T.we
    k = e(3) + .3
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(6, 4) - .1, w(7)), ("lift", w(7), T.dur)],
            [("paper", .1, -1), ("tick", w(0, -1), -5), ("aurora", w(1), -5), ("drip", w(1, 5), -3), ("clock", w(2), -5), ("boing", w(2, -1), -5), ("deskbell", w(3), -5), ("ding", w(3, -1), -4)] + [("pop", k + .1 + .2 * i, -3 + .2 * i) for i in range(10)] + [("cheer", w(4), -7), ("stamp", w(4, -1), 0), ("harp", w(5), -3), ("tick", w(6), -5), ("waves", w(6, 4), -2), ("whalesong", w(6, 5), -10), ("sting", w(7), -6), ("spoon", w(7, 2), -3), ("burp", w(7, -1), -8)])


def s13(T):
    w, e = T.w, T.we
    k = e(1) + .3
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", k - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(3, 5) - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), T.dur)],
            [("bubble", 0, -3), ("tinybell", .5, -5), ("creep", w(1), -4), ("splash", w(1, -1), -5), ("riser", k, -5), ("teeth", k + 1.0, -2), ("snap", w(2) + .1, 0), ("whoosh", w(2) - .1, 0), ("boing", w(2, -1), -5), ("aurora", w(3), -5), ("spoon", w(3, 5), -3), ("chew", w(3, -1), -4), ("tick", w(4), -5), ("horn", w(5), -10), ("pump", w(5, 2), -5), ("waves", w(5, 4), -5), ("whoosh", w(6), -2), ("till", w(6, -1), -3), ("groan", w(7, 1), -8), ("rewind", w(7, 3), -6), ("tinybell", w(7, -1), -3)])


def s14(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0, 4)), ("lift", w(0, 4), e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), T.dur)],
            [("deephum", 0, -4), ("tick", w(0, 2), -3), ("rails", w(0, 4), -8), ("spark", w(0, -1), -4), ("harp", w(1), -5), ("paper", w(1, 1), -1), ("creep", w(2), -5), ("hammer", w(3), -4), ("drill", w(3, 2), -8), ("clang", w(3, -1), -6), ("cheer", w(4), -11), ("ding", w(4, -1), -4), ("sting", w(5), -5), ("suck", w(5, 4), -3), ("creep", w(6), -7), ("heart", w(6, -1), -3), ("aurora", w(7), -5), ("quill", w(7, 6), -4), ("whoosh", w(8), -4), ("squish", w(8, 4), -4), ("harp", w(8, -2), -3), ("deskbell", w(8, -1), -4)])


def s15(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0)), ("lift", w(0), e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(7, 2)), ("lift", w(7, 2), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), e(11)), ("cut", w(12) - .1, T.dur)],
            [("aurora", 0, -4), ("twist", .7, -6), ("pop", 1.55, 1), ("tinybell", 1.65, 0), ("bells", w(0) - .1, -3), ("aurora", w(1), -5), ("bells", w(1, 1), -9), ("tick", w(2), -4), ("tick", w(2, 1), -4), ("tick", w(2, 2), -4), ("tinybell", w(3), -4), ("boing", w(4), -4), ("groan", w(4, 2), -7), ("clang", w(4, -1), -8), ("harp", w(5), -1), ("cheer", w(5, 2), -6), ("bells", w(5, -1), -5), ("spoon", w(6, -1), -5), ("spark", w(7), -5), ("wind", w(7, 1), -7), ("spark", w(7, 2) + .2, -4), ("cheer", w(7, -1), -9), ("tinybell", w(8), -5), ("boing", w(8, 3), -5), ("flump", w(9), -2), ("deskbell", w(9, 3), -4), ("snore", w(10), -9), ("creep", w(11), -5), ("snap", w(11, -1), -2), ("wind", w(12), -5), ("deephum", w(12, 3), -3), ("bubble", w(12, 5), -1), ("rumble", w(12, 5) + .5, -2), ("sting", w(13), -5), ("sizzle", w(13, 3), -5), ("suck", w(13, 3) + .8, -5), ("bong", w(14), -4), ("wind", w(14, 1), -3)])


SCENES = {f"T{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
