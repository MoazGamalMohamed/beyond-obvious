"""Story sounds of film 12, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A thousand umbrellas: the flump of cloth that opens, and eight kinds of rain: glass, iron, stone, acid that never lands, gas that floats, diamonds, one hand made with sticks, and at last water.
The rest comes from films 5 to 11."""
import numpy as np
import sfx as FX
import f11_sound                                                   # registers the sounds of films 5 to 11 as well

SR = FX.SR
R = np.random.default_rng(52000)
_env = f11_sound._env


def flump():
    """An umbrella opens: a slide of the runner, a click, the cloth goes taut with a dull breath."""
    n = int(.62 * SR)
    t = np.arange(n) / SR
    x = .30 * FX._norm(FX._bp(R.standard_normal(n), 1800, 6000)) * np.interp(t, [0, .10, .13, .62], [.2, .8, 0, 0])
    k = int(.13 * SR)
    u = np.arange(n - k) / SR
    x[k:] += FX._norm(FX._bp(R.standard_normal(n - k), 90, 900)) * np.exp(-u * 13) + .8 * np.sin(2 * np.pi * (120 - 60 * u) * u) * np.exp(-u * 18) + .4 * np.sin(2 * np.pi * 2600 * u) * np.exp(-u * 140)
    return FX._norm(x)


def rainfall():
    """Rain on wet sand and cloth, broad and soft, with single fat drops in it."""
    n = int(5.2 * SR)
    x = .45 * FX._norm(FX._bp(R.standard_normal(n), 900, 7000))
    for k in R.integers(0, n - 2600, 420):
        m = int(R.integers(500, 2400))
        t = np.arange(m) / SR
        x[k:k + m] += R.uniform(.05, .5) * np.sin(2 * np.pi * R.uniform(420, 1700) * t * (1 + 2 * t)) * np.exp(-t * R.uniform(90, 200))
    return FX._norm(x) * _env(n, .5, 1.1)


def ironrain():
    """Hot drops of iron on an anvil and a deck: bells of many sizes, not in step."""
    n = int(2.6 * SR)
    x = np.zeros(n)
    for i in range(15):
        k = int(R.uniform(0, 1.9) * SR)
        t = np.arange(n - k) / SR
        f = R.choice((523, 659, 784, 988, 1175, 1480))
        x[k:] += R.uniform(.3, 1) * sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * d) for a, h, d in ((1, 1, 5), (.6, 2.76, 9), (.35, 5.4, 16)))
    return FX._norm(x) * _env(n, .002, .5)


def pebbles():
    """Stones rain down on stone."""
    n = int(2.0 * SR)
    x = np.zeros(n)
    for i in range(26):
        k = int(R.uniform(0, 1.6) * SR)
        t = np.arange(n - k) / SR
        f = R.uniform(240, 900)
        x[k:] += R.uniform(.3, 1) * (np.sin(2 * np.pi * f * t) * np.exp(-t * 55) + .7 * FX._norm(FX._bp(R.standard_normal(n - k), 500, 4000)) * np.exp(-t * 90))
    return FX._norm(x) * _env(n, .002, .3)


def gems():
    """Small hard things fall into a cup and turn in it, very high, very clean."""
    n = int(2.4 * SR)
    x = np.zeros(n)
    for i in range(44):
        k = int(R.uniform(0, 1.7) * SR)
        t = np.arange(n - k) / SR
        f = R.uniform(2600, 6400)
        x[k:] += R.uniform(.2, 1) * (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * R.uniform(14, 40))
    return FX._norm(x) * _env(n, .002, .4)


def taptap():
    """Ten umbrella points drum on dry sand."""
    n = int(3.4 * SR)
    x = np.zeros(n)
    for i in range(41):
        k = int((.08 * i + R.uniform(-.008, .008) + .01) * SR)
        t = np.arange(n - k) / SR
        a = 1. if i % 4 == 0 else .55
        x[k:] += a * (np.sin(2 * np.pi * (150 if i % 4 else 105) * t) * np.exp(-t * 42) + .5 * FX._norm(FX._bp(R.standard_normal(n - k), 700, 3800)) * np.exp(-t * 95))
    return FX._norm(x) * _env(n, .002, .15)


FX.FX.update(flump=flump, rainfall=rainfall, ironrain=ironrain, pebbles=pebbles, gems=gems, taptap=taptap)


def s01(T):
    w, e = T.w, T.we
    k = e(4) + .2
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(9, -1)), ("muffle", w(9, -1), T.dur)],
            [("flump", .20, 3), ("whoosh", .9, -2), ("coins", w(0, -1), -9), ("wind", w(1), -2), ("flump", w(2) + .2, -4), ("flump", w(2) + .5, -5), ("ding", w(2, -1), -5), ("paper", w(3), -2), ("boing", w(4, -1), -5), ("wind", k, -4), ("paper", k + .7, 0), ("thud", k + 1.2, 1), ("harp", w(5), -4), ("flump", w(5) + 1.0, -4), ("flump", w(5) + 1.3, -5), ("flump", w(5) + 1.55, -6), ("paper", w(6), -3), ("sting", w(7, -1), -5), ("boing", w(8, -1), -6), ("creep", w(9), -4), ("sting", w(9, -1), -4)])


def s02(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("tick", .2, -5), ("flump", w(1), 1), ("aurora", w(1, -1), -5), ("boing", w(2), -6), ("twist", w(2, -1), -6), ("creep", w(3), -5), ("aurora", w(4), -4), ("ding", w(4, -1), -4), ("waves", w(5), -3), ("gull", w(5, -1), -8), ("sting", w(6), -5), ("paper", w(7), -2), ("deskbell", w(7, -1), -5), ("flump", w(8), 0), ("boing", w(8, -1), -4)])


def s03(T):
    w, e = T.w, T.we
    k = e(2) + .2
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", k - .1, k + 2.4), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), T.dur)],
            [("harp", .1, -3), ("deskbell", w(0, -1), -5), ("tick", w(1), -5), ("splash", w(2, -1), -4), ("bubble", w(2, -1) + .4, -5), ("riser", k - .3, -5), ("flump", k + 1.0, 4), ("whoosh", k + 1.4, 1), ("boom", k + 1.5, -3), ("wind", w(3), -4), ("aurora", w(4), -5), ("clock", w(4, -1), -5), ("boing", w(5, -1), -5), ("creep", w(6), -6), ("whoosh", w(7), 0), ("horn", w(7, 1), -13), ("aurora", w(8), -4)])


def s04(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), T.dur)],
            [("aurora", 0, -4), ("ding", w(0, -1), -5), ("rumble", w(1), -6), ("tick", w(1, -1), -4), ("creep", w(2), -5), ("boing", w(2, -1), -6), ("aurora", w(3), -4), ("harp", w(3, -1), -5), ("tick", w(4), -4), ("chew", w(5), -5), ("icesing", w(5, -1), -7), ("stamp", w(6), 0), ("ding", w(6, -1), -4), ("sting", w(7, -1), -5), ("squish", w(7, -1), -4), ("sneeze", w(8, -1), -6), ("whoosh", w(9), 0), ("wind", w(9, -1), -4), ("boing", w(10), -4)])


def s05(T):
    w, e = T.w, T.we
    k = e(5) + .2
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("cut", k - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("harp", 0, -3), ("wind", .3, -5), ("ding", w(1, -1), -5), ("tick", w(2), -5), ("riser", w(3), -5), ("wind", w(3), -2), ("glassrain", w(4), 0), ("wind", w(4), 0), ("ding", w(5), -5), ("glassrain", k, 2), ("smash", k + .5, -5), ("flump", k + .25, 0), ("jet", w(6), -6), ("whoosh", w(6, -1), 1), ("wind", w(7), 0), ("scream", w(7, -1), -13), ("glassrain", w(8), -4), ("drip", w(8, -1), -4), ("tick", w(9), -4), ("flump", w(10), 0), ("thud", w(10, -1), 1), ("glassrain", w(10, -1), -5), ("boing", w(11), -5), ("whoosh", w(12), 0)])


def s06(T):
    w, e = T.w, T.we
    k = e(6) + .1
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(10), T.dur)],
            [("whoosh", 0, -1), ("ding", w(0, -1), -5), ("aurora", w(1), -4), ("sizzle", w(1, 2), -5), ("tick", w(2), -5), ("sizzle", w(3), -3), ("rumble", w(3), -5), ("whistle", w(4), -8), ("boing", w(4, -1), -6), ("wind", w(5), -2), ("riser", w(6), -7), ("clang", k + .25, 3), ("bong", k + .30, 0), ("ironrain", w(7) - .3, 0), ("ironrain", w(8), -7), ("quill", w(8), -3), ("ironrain", w(9), -9), ("birdsong", w(9, -2), -9), ("clang", w(10), -4), ("boing", w(10, -1), -5), ("ironrain", w(11), -3), ("deskbell", w(11, -1), -3)])


def s07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("rumble", 0, -2), ("groan", .4, -6), ("rumble", w(1), -3), ("bubble", w(1, -1), -2), ("sting", w(2), -5), ("pebbles", w(3), -2), ("sizzle", w(3, 1), -3), ("pebbles", w(4), 0), ("boing", w(4, -1), -6), ("wind", w(5), -3), ("thud", w(5, -1), 0), ("waves", w(6), -5), ("bubble", w(6, -1), -3), ("splash", w(7, -1), -5), ("rumble", w(7), -4), ("creep", w(8), -5), ("pebbles", w(9), -4), ("flump", w(9, -1), -1)])


def s08(T):
    w, e = T.w, T.we
    k = e(4) + .2
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", k - .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), T.dur)],
            [("aurora", 0, -4), ("wind", .2, -5), ("rainfall", w(1), -7), ("sizzle", w(2), -1), ("fizz", w(2, -1), -3), ("whoosh", w(3), -1), ("clock", w(4), -5), ("tick", k + .4, -3), ("tick", k + 1.2, -3), ("tick", k + 2.0, -3), ("wind", k, -5), ("sting", w(5), -6), ("fizz", w(6), -3), ("icepop", w(6, -1), -4), ("sizzle", w(6, 3), -3), ("fiddle", w(7), -8), ("drip", w(7, -1), -4), ("stamp", w(8), -2), ("snap", w(8, -1), -4), ("whoosh", w(9), -1), ("flump", w(9, -1), -2)])


def s09(T):
    w, e = T.w, T.we
    k, k2 = e(4) + .1, e(6) + .1
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), k + 3.2), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), T.dur)],
            [("aurora", 0, -4), ("bubble", .5, -4), ("aurora", w(1), -5), ("pop", w(1, -1), -3), ("boing", w(2, -1), -6), ("bubble", w(2), -5), ("icesing", w(3), -7), ("whoosh", w(4), -1), ("harp", k, -2), ("swing", k + .5, -4), ("bubble", k + 1.2, -4), ("swing", k + 1.9, -4), ("cheer", w(5), -10), ("ding", w(5, -1), -5), ("creep", w(6), -4), ("squish", k2 + .05, 1), ("splash", k2 + .45, 1), ("drip", w(7), -3), ("fizz", w(8), -4), ("icesing", w(8, -1), -4), ("sting", w(9), -6), ("spoon", w(9, -1), -4), ("pour", w(10), -4), ("aurora", w(10, -1), -5), ("splash", w(11), -6), ("blower", w(11, -1), -5)])


def s10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(3, 5)), ("muffle", w(3, 5), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8, 3)), ("cut", w(8, 3), w(9)), ("lift", w(9), T.dur)],
            [("aurora", 0, -4), ("gems", w(0, -1), -5), ("tick", w(1), -5), ("rumble", w(1, 1), -4), ("bubble", w(1, 2), -5), ("boing", w(2), -7), ("riser", w(3), -4), ("smash", w(3, 5) - .95, -2), ("boom", w(3, 5) - .95, -3), ("gems", w(3, 5), -3), ("boing", w(4), -4), ("sting", w(4, 1), -6), ("snap", w(4, -1), -3), ("ding", w(5, -1), -6), ("flump", w(6) + .2, 0), ("gems", w(6, 2), -1), ("suck", w(7) - .1, -2), ("gems", w(8), -9), ("sting", w(8, -1), -3), ("harp", w(9), -1), ("cheer", w(9, -1), -8), ("whoosh", w(9, 1), 0)])


def s11(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0, 3)), ("muffle", w(0, 3), e(0)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(8, -1)), ("muffle", w(8, -1), T.dur)],
            [("creep", 0, -5), ("paper", w(0, 1), -2), ("tick", w(0, -1), -5), ("paper", w(1), 0), ("pour", w(1, 1), -6), ("creep", w(2), -5), ("ding", w(2, -1), -4), ("harp", w(3), -4), ("pop", w(3) + .5, -2), ("pop", w(3) + .8, -3), ("flump", w(4) + .3, -3), ("drip", w(4) + 1.3, -1), ("drip", w(5) + .7, -3), ("drip", w(5) + .95, -3), ("drip", w(5) + 1.2, -3), ("slide", w(5, -1), -8), ("tick", w(6), -4), ("tick", w(6, 2), -4), ("boing", w(7), -5), ("whoosh", w(7, -1), -1), ("sting", w(8), -5), ("snore", w(8, 1), -5), ("bong", w(8, -1), -6)])


def s12(T):
    w, e = T.w, T.we
    k = e(9) + .1
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), e(9)), ("cut", k - .1, w(10)), ("lift", w(10), e(10)), ("cut", w(11) - .1, w(11, 3)), ("muffle", w(11, 3), T.dur)],
            [("wind", 0, -3), ("twist", w(0, 3), -6), ("snore", w(1), -4), ("sting", w(1, -1), -5), ("boing", w(2), -3), ("clock", w(3), -5), ("snore", w(3, -1), -7), ("whoosh", w(4), -3), ("clang", w(4, -1), -9), ("chew", w(5), -3), ("burp", w(5, -1), -5), ("chew", w(6), -2), ("alarm", w(7, 2) + .1, -5), ("boing", w(7, -1), -5), ("rainfall", w(8), -4), ("thud", w(8) + .3, -1), ("thud", w(8) + .8, -1), ("heart", w(8, -1), -3), ("flump", w(9), -2), ("snap", w(9, -1), -3), ("taptap", k, 1), ("snore", w(10, -1), -5), ("boing", w(10), -6), ("wind", w(11), -4), ("thunder", w(11, -1), -4)])


def s13(T):
    w, e = T.w, T.we
    k, k2 = e(3) + .15, e(6) + .1
    d = w(4) - .3 - k
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), T.dur)],
            [("wind", 0, -2), ("thunder", w(0, -1), -5), ("wind", w(1), -4), ("suck", w(2), -5), ("harp", w(2, 1), -4), ("drip", w(3), -2), ("bubble", w(3, 1), -4), ("fizz", w(3, -1), -6), ("thunder", k, 1), ("whistle", k + .5, -12), ("drip", k + .52 * d, 4), ("rainfall", k + .52 * d + .55, 1), ("rainfall", w(4) + 1.6, -3), ("splash", w(4), -5), ("cheer", w(4, -1), -10), ("rainfall", w(5), -9), ("snap", w(5, 1), -3), ("clang", w(5, 3), -8), ("thud", w(5, -1), -1), ("rumble", w(6), -4), ("dig", w(6, -1), -4), ("pop", k2 + .65, 3), ("squish", k2 + .75, 0), ("rainfall", k2, -9), ("boing", w(7), -5), ("rainfall", w(8), -8), ("harp", w(8), -3), ("sting", w(8, 3), -4), ("ding", w(8, -1), -3)])


def s14(T):
    w, e = T.w, T.we
    k = e(0) + .1
    return ([("lift", 0, e(0)), ("cut", k - .1, w(1)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(7, 2)), ("lift", w(7, 2), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("lift", w(11), e(11)), ("lift", w(12), T.dur)],
            [("rainfall", 0, -8), ("baa", k + .2, 4), ("baa", w(1, -1), -6), ("chew", w(1), -5), ("rainfall", w(2), -9), ("baa", w(2), -9), ("splash", w(2, -1), -5), ("whoosh", w(3), -1), ("splash", w(3) + .5, -4), ("splash", w(3) + 1.0, -4), ("clock", w(4), -5), ("sizzle", w(4, -1), -6), ("rainfall", w(5), -10), ("tick", w(5, -1), -5), ("bubble", w(6), -3), ("squish", w(6, 3), -4), ("splash", e(6), -3), ("sting", w(7, 1), -6), ("harp", w(7, 2), -1), ("rainfall", w(8), -5), ("aurora", w(8, -1), -6), ("pop", w(9), -3), ("pop", w(9) + .3, -3), ("pop", w(9) + .6, -3), ("bubble", w(10), -3), ("gems", w(10, 2), -8), ("sting", w(10, -1), -6), ("splash", w(11), -4), ("boing", w(11, -1), -5), ("thud", w(12), 1), ("flump", w(12) + .6, 0), ("flump", w(12) + .85, -1), ("flump", w(12) + 1.05, -1), ("flump", w(12) + 1.3, -2), ("cheer", w(12, -1), -8)])


def s15(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(7, 7)), ("muffle", w(7, 7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), T.dur)],
            [("harp", 0, -2), ("whoosh", .5, -3), ("aurora", w(1), -4), ("drip", w(1, 4), -2), ("bubble", w(1, -1), -5), ("till", w(2), -4), ("pour", w(2, 1), -8), ("tick", w(2, -1), -3), ("splash", w(3), -6), ("ding", w(3, -1), -4), ("squish", w(4), -4), ("boing", w(4, 2), -5), ("baa", w(4, -1), -9), ("wind", w(5), -6), ("aurora", w(5, -1), -5), ("deskbell", w(6), -3), ("flump", w(6) + .15, -3), ("flump", w(6) + .4, -4), ("flump", w(6) + .7, -5), ("splash", w(6, 3), -5), ("deephum", w(7), -4), ("bubble", w(7, 3), -4), ("sting", w(7, 7), -5), ("pop", w(7, -1), -2), ("boing", w(8), -5), ("sting", w(8, -1), -5), ("aurora", w(9), -3), ("harp", w(9, -1), -4)])


SCENES = {f"S{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
