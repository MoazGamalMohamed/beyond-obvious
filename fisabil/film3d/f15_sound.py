"""Story sounds of film 15, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A spy story among leafcutter ants: jaws that buzz like a saw, a hundred mouths that chew, feelers that drum the alarm, a rolling seed, thousands of wings at dawn, a lunch box that creaks, and at the end one lonely call in the sea.
The rest comes from films 5 to 14."""
import numpy as np
import sfx as FX
import f14_sound                                                   # registers the sounds of films 5 to 14 as well

SR = FX.SR
R = np.random.default_rng(55000)
_env = f14_sound._env


def jawsaw():
    """A jaw that shivers a thousand times a second while it cuts: a tiny electric saw that bites, twice."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    load = np.clip(np.sin(2 * np.pi * t / 1.1), 0, 1) ** .6
    f = 1000 - 190 * load
    p = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(p) + .5 * np.sin(2 * p) + .35 * np.sin(3 * p) + .7 * load * FX._norm(FX._bp(R.standard_normal(n), 1800, 6000))
    return FX._norm(x * (.35 + .65 * load) * (1 + .3 * np.sin(2 * np.pi * 34 * t))) * _env(n, .05, .3)


def munch():
    """A hall full of small mouths: wet little bites that never quite fall together."""
    n = int(3.2 * SR)
    x = np.zeros(n)
    for i in range(95):
        k = int((R.uniform(0, 3.05)) * SR)
        m = min(n - k, int(R.uniform(.03, .07) * SR))
        u = np.arange(m) / m
        x[k:k + m] += R.uniform(.3, 1) * FX._norm(FX._bp(R.standard_normal(max(m, 64)), 500, 3400))[:m] * np.sin(np.pi * u) ** 2
    return FX._norm(x) * _env(n, .15, .5)


def feelers():
    """The alarm: feelers drum on hard earth, faster and faster, from one side and then from all sides."""
    n = int(2.8 * SR)
    x = np.zeros(n)
    s, gap = 0., .19
    while s < 2.65:
        k = int(s * SR)
        for f, g in ((210, 1.), (430, .5), (1500, .22)):
            m = min(n - k, int(.07 * SR))
            u = np.arange(m) / SR
            x[k:k + m] += g * R.uniform(.7, 1) * np.sin(2 * np.pi * f * R.uniform(.92, 1.08) * u) * np.exp(-u * 60)
        s += gap
        gap = max(.045, gap * .94)
    return FX._norm(x * np.linspace(.5, 1, n)) * _env(n, .002, .3)


def seedroll():
    """A round seed rolls down a tunnel of earth and hops over the bumps."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    turn = np.cumsum(3 + 5 * t / 3.4) / SR
    x = FX._norm(FX._bp(R.standard_normal(n), 70, 520)) * (.55 + .45 * np.sin(2 * np.pi * turn)) + .25 * FX._norm(FX._bp(R.standard_normal(n), 900, 2600)) * np.clip(np.sin(2 * np.pi * turn), 0, 1) ** 3
    for s in (.7, 1.5, 2.1, 2.6):
        k = int(s * SR)
        m = int(.16 * SR)
        u = np.arange(m) / SR
        x[k:k + m] += 1.3 * np.sin(2 * np.pi * (150 * u - 190 * u ** 2)) * np.exp(-u * 26)
    return FX._norm(x) * _env(n, .08, .6)


def swarm():
    """Thousands of glassy wings lift off together and rise away."""
    n = int(4.2 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for i in range(26):
        f = R.uniform(105, 190) * (1 + .05 * np.sin(2 * np.pi * R.uniform(.3, 1.1) * t + R.uniform(0, 6)))
        p = 2 * np.pi * np.cumsum(f) / SR
        a = np.clip((t - R.uniform(0, 1.6)) / .5, 0, 1)
        x += a * (np.sin(p) + .6 * np.sin(2 * p) + .4 * np.sin(3 * p)) * R.uniform(.4, 1)
    return FX._norm(FX._norm(x) + .35 * FX._norm(FX._bp(R.standard_normal(n), 2500, 7000)) * np.clip(t / 2, 0, 1)) * _env(n, .1, 1.4)


def lidcreak():
    """The lunch box opens slowly: a small rusty hinge that complains in steps and goes up."""
    n = int(1.7 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    s = 0.
    while s < 1.6:
        k = int(s * SR)
        m = min(n - k, int(.030 * SR))
        u = np.arange(m) / SR
        f = 420 + 520 * s / 1.6
        x[k:k + m] += (np.sin(2 * np.pi * f * u) + .6 * np.sin(2 * np.pi * 2.7 * f * u)) * np.exp(-u * 120)
        s += .030 * (1 - .45 * np.sin(np.pi * s / 1.6)) * R.uniform(.85, 1.15)
    return FX._norm(x) * _env(n, .02, .2)


def lonely():
    """One very low voice in a very big sea; nobody answers. (Lifted to 104 Hz, one octave up, so that a phone can play it.)"""
    n = int(4.4 * SR)
    t = np.arange(n) / SR
    f = 104 + 3 * np.sin(2 * np.pi * .4 * t)
    p = 2 * np.pi * np.cumsum(f) / SR
    g = np.clip(t / .5, 0, 1) * np.clip((2.6 - t) / .8, 0, 1)
    x = g * (np.sin(p) + .55 * np.sin(2 * p) + .3 * np.sin(3 * p) + .12 * np.sin(5 * p))
    y = x.copy()
    for d, a in ((.55, .35), (1.1, .2), (1.7, .1)):
        k = int(d * SR)
        y[k:] += a * x[:-k]
    return FX._norm(y) * _env(n, .1, .8)


FX.FX.update(jawsaw=jawsaw, munch=munch, feelers=feelers, seedroll=seedroll, swarm=swarm, lidcreak=lidcreak, lonely=lonely)


def s01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("cut", w(8) - .1, w(9)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("rumble", .1, -3), ("deephum", w(0), -5), ("wind", w(0, -1), -6), ("boing", w(1, -1), -9), ("wind", w(2), -8), ("deephum", w(2, 3), -6), ("timber", w(3, -1), -10), ("wind", w(4), -9), ("rumble", w(5), -9), ("wind", w(6), -8), ("creep", w(7), -9), ("pop", e(7) + 1.2, -4), ("pop", e(7) + 1.9, -2), ("pop", e(7) + 2.3, -3), ("pop", e(7) + 2.6, 0), ("sting", w(8), -7), ("harp", w(8, -1), -7), ("munch", w(9), -7), ("harp", w(10), -8), ("tinybell", w(10, -1), -5), ("march", w(11), -6), ("riser", w(11, 2), -9), ("sting", w(11, -1), -6)])


def s02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), T.dur)],
            [("cricket", .1, -9), ("march", .5, -3), ("boing", w(0, -1), -7), ("creep", w(1), -6), ("sting", w(2), -6), ("march", w(2, 1), -1), ("march", w(3), -4), ("alarm", w(4), -13), ("rustle", w(4, -1), -4), ("cricket", w(5), -11), ("riser", w(5, 1), -10), ("chew", w(6), -7), ("boing", w(6, -1), -6), ("deephum", w(7), -5), ("cuffs", w(8), -7), ("stamp", w(8, -1), -7), ("ding", w(8, -1) + .5, -6), ("cricket", w(9), -11), ("boing", w(10), -6), ("burp", w(10, -1), -8)])


def s03(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), T.dur)],
            [("creep", .1, -7), ("tick", w(1), -4), ("ding", w(2, -1), -6), ("shrink", e(2) + .4, 0), ("whoosh", e(2) + 1.8, -5), ("sting", w(3), -6), ("wind", w(3, -1), -7), ("paper", w(4), -3), ("snap", w(4, -1), -4), ("tick", w(5), -5), ("ding", w(6), -6), ("pop", w(6, 3), -4), ("pop", w(6, 5), -4), ("pop", w(6, -1), -4), ("boing", w(7), -5), ("slide", w(7, -1), -8), ("harp", w(8), -8), ("sniff", w(8, -1), -3), ("sniff", w(9), -5), ("drip", w(10), -4), ("clang", w(10, 1), -10), ("squish", w(10, -1), -5), ("trumpet", w(11), -10), ("cheer", w(11, -1), -12)])


def s04(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("march", .1, -3), ("till", w(0, -1), -9), ("sizzle", w(1), 0), ("rustle", w(2), -4), ("groan", w(3), -4), ("thud", w(3, -1), -4), ("drums", w(4), -10), ("ding", w(4, -1), -6), ("tinybell", w(5), -5), ("swing", w(5, -1), -9), ("cuffs", w(6, -1), -9), ("creep", w(7), -5), ("sting", w(8), -6), ("buzz", w(8, 1), -3), ("buzz", w(9), -5), ("boing", w(9, -1), -5), ("buzz", e(9) + .2, -1), ("whoosh", e(9) + 1.3, -3), ("flump", e(9) + 1.8, 0), ("buzz", e(9) + 2.2, -9), ("trumpet", w(10), -10), ("cheer", w(10, -1), -9), ("harp", w(11), -7), ("tinybell", w(11, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("jawsaw", .1, -3), ("jawsaw", w(0, -1), -7), ("jawsaw", w(1, -1), -4), ("gems", w(2, 1), -8), ("clang", w(2, -1), -11), ("clang", w(3), -9), ("boing", w(3, -1), -6), ("clock", w(4), -6), ("jawsaw", w(5), -12), ("clock", w(5, -2), -5), ("groan", w(6), -9), ("harp", w(7), -7), ("march", w(7, -1), -6), ("ding", w(8), -5), ("rustle", w(9), -5), ("creep", w(9, -1), -7), ("march", w(10), -3), ("whoosh", w(10, -1), -6)])


def s06(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("march", .1, -5), ("deephum", w(0, -1), -5), ("stamp", w(1), -3), ("boing", w(1, -1), -6), ("heart", w(2), -3), ("sniff", e(2) + .2, 0), ("sniff", e(2) + 1.1, -1), ("sneeze", e(2) + 2.1, 0), ("splash", w(3), -6), ("boing", w(3, -1), -6), ("squish", w(4), -6), ("whoosh", w(4, -1), -5), ("slide", w(5), -4), ("deephum", w(5, -1), -5), ("tick", w(6, 2), -6), ("ding", w(6, -1), -7), ("creep", w(7), -8), ("riser", w(8), -10), ("harp", w(8, -2), -6), ("doorknock", w(9), -8), ("boing", w(9, -1), -6), ("march", w(10), -3), ("aurora", w(11), -7), ("harp", w(11, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), T.dur)],
            [("munch", .1, 0), ("munch", w(0), -7), ("munch", w(1), -9), ("sting", w(2), -9), ("boing", w(2, -1), -6), ("squish", w(3), -3), ("squish", w(3, -1), -4), ("creep", w(4), -7), ("bubble", w(4, -1), 0), ("tick", w(5), -4), ("tick", w(5) + .5, -4), ("ding", w(6), -7), ("squish", w(7), -3), ("shriek", w(7, -1), -13), ("harp", w(8), -8), ("riser", w(8, 2), -10), ("sting", w(9), -6), ("heart", w(10), -4), ("aurora", w(10, -1), -7), ("boing", w(11), -6), ("suck", w(11, -1), -5)])


def s08(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("aurora", 0, -4), ("harp", .2, -5), ("spark", w(0, -1), -5), ("glassrod", w(1), -9), ("harp", w(1, -1), -7), ("munch", w(2), -10), ("ding", w(3), -7), ("swing", w(3, -1), -9), ("gems", w(4, -1), -7), ("pop", w(5), -4), ("boing", w(5, -1), -7), ("tinybell", w(6), -6), ("munch", w(6, -1), -8), ("slurp", w(7), -4), ("alarm", w(8), -14), ("slide", e(8) + .3, 0), ("whistle", e(8) + .8, -7), ("flump", e(8) + 1.9, 1), ("sting", w(9), -6), ("boing", w(9, -1), -5), ("sniff", w(10), -2), ("harp", w(10, -1), -6), ("trumpet", w(11), -10), ("cheer", w(11, -1), -10)])


def s09(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("creep", .1, -3), ("squish", w(0, -1), -6), ("sting", w(1), -4), ("sizzle", w(1, 3), -7), ("alarm", w(2), -11), ("feelers", e(2) + .2, 1), ("march", e(2) + 1.2, -1), ("march", w(3), -3), ("paper", w(4), 0), ("squish", w(4, -1), -5), ("whoosh", w(4, -1) + .3, -6), ("dig", w(5), -5), ("birdsong", w(5, -1), -9), ("glassrod", w(6), -8), ("ding", w(6, -1), -6), ("boing", w(7, -1), -6), ("fizz", w(8), -6), ("spark", w(8, -1), -5), ("sting", w(9), -7), ("deskbell", w(9, -1), -5), ("clock", w(10), -7), ("bubble", w(10, -1), -6)])


def s10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("trumpet", .1, -11), ("boing", w(0, -1), -7), ("paper", w(1), -5), ("creep", w(1, -1), -7), ("harp", w(2), -8), ("clock", e(2) + .2, -3), ("aurora", e(2) + .8, -9), ("groan", e(2) + 1.9, -6), ("heart", w(3), -2), ("sting", w(4), -4), ("groan", w(5), -7), ("boing", w(5, -1), -7), ("clock", w(6), -5), ("march", w(6, -1), -5), ("stamp", w(7), -4), ("cuffs", w(7, -1), -9), ("sniff", w(8, 1), -3), ("bubble", w(8, -2), -6), ("ding", w(8, -1), -5), ("tick", w(9), -5), ("clock", w(9, -1), -6), ("reels", w(10), -8), ("sting", w(10, -1), -5), ("riser", w(11), -8), ("deephum", w(11, -1), -3)])


def s11(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), T.dur)],
            [("tick", 0, -3), ("clang", w(0, -1), -6), ("boing", w(0, -1) + .5, -6), ("heart", w(1), -2), ("feelers", w(1, -1), -8), ("stamp", w(2), -1), ("thud", w(2, -1), -1), ("gems", w(3, 3), -6), ("glassrod", w(3, -1), -8), ("stamp", w(4), -3), ("boing", w(4, -1), -6), ("deephum", w(5), -6), ("alarm", w(6), -10), ("scream", w(6, -1), -12), ("seedroll", e(6) + .1, 1), ("march", e(6) + .6, -1), ("whoosh", e(6) + 1.9, -4), ("seedroll", w(7), -6), ("thud", w(7, -1), -4), ("doorknock", w(8), -6), ("whoosh", w(8, -1), -5), ("slide", w(9), -5), ("creep", w(10), -4), ("deephum", w(10, -1), -3)])


def s12(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("deephum", .1, -4), ("fizz", w(0), -7), ("shriek", w(0, -1), -14), ("bubble", w(1), -5), ("dig", w(1, -1), -5), ("creep", w(2), -7), ("dig", w(3), -6), ("teeth", w(3, -1), -10), ("tick", w(4, -1), -6), ("sting", w(5), -9), ("heart", w(5, -1), -4), ("tinybell", w(6), -8), ("harp", w(6, -1), -8), ("spark", w(7, -1), -6), ("stamp", w(8), -6), ("ding", w(8, -1), -7), ("creep", w(9), -5), ("heart", w(9, -1), -4), ("whoosh", w(10), -5), ("slide", w(10, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("muffle", w(11), e(11)), ("lift", w(12), T.dur)],
            [("deephum", .1, 0), ("stamp", w(0), -2), ("sting", w(0, -1), -6), ("harp", w(1), -4), ("trumpet", w(1, -1), -12), ("tick", w(2), -6), ("pop", w(3), -4), ("pop", w(3, 2), -4), ("pop", w(3, 3), -4), ("pop", w(3, -1), -4), ("dig", w(4, -1), -7), ("aurora", w(5), -8), ("gems", w(5, -1), -6), ("coins", w(6, 1), -10), ("ding", w(6, -1), -6), ("suck", w(7), -5), ("tinybell", w(7, -1), -4), ("boing", w(8), -5), ("birdsong", e(8) + .1, -6), ("swarm", e(8) + .5, 1), ("harp", e(8) + 2.6, -5), ("swarm", w(9), -7), ("dig", w(9, 2), -5), ("tick", w(10), -6), ("wind", w(11), -7), ("glassrod", w(11, -1), -8), ("harp", w(12), -7), ("birdsong", w(12, -1), -8)])


def s14(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("sting", .1, -7), ("ding", w(0, -1), -6), ("riser", w(1), -8), ("deephum", w(1, -1), -3), ("boing", w(2), -5), ("wind", w(3), -5), ("sizzle", w(3, -2), -8), ("march", w(4), -6), ("wind", w(4, -1), -6), ("glassrod", w(5), -8), ("lullaby", w(5, 2), -13), ("creep", w(6), -8), ("heart", w(7), -4), ("harp", w(7, -1), -7), ("trumpet", w(8), -11), ("clap", w(8, -1), -7), ("clock", w(9), -4), ("dig", w(9, -1), -6), ("boing", w(10), -6), ("march", w(11), -4), ("harp", w(11, 1), -8), ("tinybell", w(11, -1), -4)])


def s15(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(11)), ("muffle", w(11), T.dur)],
            [("harp", .1, -6), ("rewind", e(0) + .2, -4), ("whoosh", e(0) + 1.3, -3), ("birdsong", w(1), -7), ("boing", w(1, -1), -7), ("lidcreak", e(1) + .3, 0), ("aurora", e(1) + 1.5, -6), ("sting", w(2), -4), ("squish", w(2, -1), -5), ("glassrod", w(3), -8), ("clock", w(3, -1), -6), ("harp", w(4), -7), ("trumpet", w(4, -1), -10), ("alarm", w(5), -14), ("lullaby", w(6, 1), -8), ("suck", w(7), -7), ("ding", w(7, -1), -6), ("pop", w(8), -4), ("bubble", w(8, -1), -5), ("waves", w(9), -6), ("lonely", w(9, 2), 0), ("lonely", w(9, -2), -3), ("waves", w(10), -9), ("lonely", w(10, -1), -4), ("waves", w(11), -9), ("lonely", w(11, -1), -5)])


SCENES = {f"V{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
