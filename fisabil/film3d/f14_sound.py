"""Story sounds of film 14, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A lake that holds its breath: the hiss of a bottle opened by a hair, a roar that climbs up from two hundred metres, the jet out of the pipe, a siren on a pole, one cricket; and in scene 2 almost nothing: the night, a far rumble, silence.
The rest comes from films 5 to 13."""
import numpy as np
import sfx as FX
import f13_sound                                                   # registers the sounds of films 5 to 13 as well

SR = FX.SR
R = np.random.default_rng(54000)
_env = f13_sound._env


def hiss():
    """The cap turned by a hair: a long, thin, happy hiss that sinks a little."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    a, b = FX._norm(FX._bp(R.standard_normal(n), 5200, 11000)), FX._norm(FX._bp(R.standard_normal(n), 3000, 6000))
    x = a * np.exp(-t * .5) + b * .5 * (t / 3) + .05 * np.sin(2 * np.pi * (6100 * t - 260 * t ** 2))
    return FX._norm(x * (1 + .15 * np.sin(2 * np.pi * 21 * t))) * _env(n, .03, .9)


def eruption():
    """From far below: a hum, bubbles that crowd together, then the column goes up with a roar without fire."""
    n = int(4.2 * SR)
    t = np.arange(n) / SR
    k = np.clip(t / 1.9, 0, 1)
    x = .5 * k ** 2 * np.sin(2 * np.pi * np.cumsum(38 + 26 * k) / SR)
    for i in range(70):
        s = int(1.9 * (1 - (1 - i / 70) ** 2) * SR * .98)
        m = min(n - s, int(.10 * SR))
        u = np.arange(m) / SR
        f = R.uniform(180, 420)
        x[s:s + m] += .35 * (i / 70) * np.sin(2 * np.pi * (f * u + 1500 * u ** 2)) * np.exp(-u * 34)
    g = np.clip((t - 1.8) / .16, 0, 1) * np.exp(-np.clip(t - 2.0, 0, 9) * .55)
    x += g * (FX._norm(FX._bp(R.standard_normal(n), 60, 900)) + .45 * FX._norm(FX._bp(R.standard_normal(n), 900, 6000)))
    return FX._norm(x) * _env(n, .2, 1.1)


def jet():
    """Water that shoots out of a pipe as high as a tower and falls back as rain."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    x = FX._norm(FX._bp(R.standard_normal(n), 300, 3200)) * np.minimum(1, .35 + 1.2 * np.exp(-t * 1.4)) + .4 * FX._norm(FX._bp(R.standard_normal(n), 3200, 9000)) * np.clip(t - .5, 0, 1)
    return FX._norm(x * (1 + .12 * np.sin(2 * np.pi * 7 * t))) * _env(n, .03, 1.2)


def cricket():
    """One cricket: groups of three short strokes, very high, with rests."""
    n = int(4.0 * SR)
    x = np.zeros(n)
    for g in np.arange(0, 3.7, .62):
        for j in range(3):
            k = int((g + .052 * j) * SR)
            m = int(.040 * SR)
            u = np.arange(m) / SR
            x[k:k + m] += np.sin(2 * np.pi * 4350 * u) * np.sin(np.pi * u / .040) * (.55 + .45 * np.sin(2 * np.pi * 210 * u))
    return FX._norm(x) * _env(n, .002, .3)


def siren():
    """The device on the pole: two sniffs, then a cry that goes up and down."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    f = 640 + 330 * np.sin(2 * np.pi * 1.5 * t - 1.5)
    p = 2 * np.pi * np.cumsum(f) / SR
    return FX._norm(np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * _env(n, .03, .3)


def sniff():
    """A big nose takes the air in, twice."""
    n = int(.9 * SR)
    t = np.arange(n) / SR
    g = sum(np.clip(1 - np.abs(t - c) / .13, 0, 1) ** .7 for c in (.18, .52))
    return FX._norm(FX._bp(R.standard_normal(n), 900, 4200) * g) * _env(n, .01, .1)


def march():
    """Many very small feet on dry earth."""
    n = int(2.8 * SR)
    x = np.zeros(n)
    for i in range(120):
        k = int((.023 * i + R.uniform(0, .008)) * SR)
        m = min(n - k, int(.020 * SR))
        u = np.arange(m) / SR
        x[k:k + m] += R.uniform(.4, 1) * (1.4 if i % 6 == 0 else .7) * np.sin(2 * np.pi * R.uniform(1500, 3000) * u) * np.exp(-u * 330)
    return FX._norm(x) * _env(n, .1, .5)


def sleepers():
    """Hundreds of tiny ones breathe in their sleep, together."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    g = np.maximum(0, np.sin(2 * np.pi * t / 1.8)) ** 1.5
    h = np.maximum(0, -np.sin(2 * np.pi * t / 1.8)) ** 1.5
    x = FX._norm(FX._bp(R.standard_normal(n), 700, 1900)) * g + .7 * FX._norm(FX._bp(R.standard_normal(n), 350, 1000)) * h + .10 * np.sin(2 * np.pi * (980 + 60 * np.sin(2 * np.pi * t / 1.8)) * t) * h
    return FX._norm(x) * _env(n, .1, .5)


FX.FX.update(hiss=hiss, eruption=eruption, jet=jet, cricket=cricket, siren=siren, sniff=sniff, march=march, sleepers=sleepers)


def s01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("cut", w(10), w(11)), ("muffle", w(11), T.dur)],
            [("heart", .1, 0), ("tick", .5, -4), ("sting", w(0, -1), -5), ("waves", w(1), -9), ("harp", w(1, -1), -7), ("deephum", w(2), -4), ("tick", w(3), -3), ("tick", w(3) + .5, -3), ("creep", w(4), -5), ("boing", w(4, -1), -6), ("rustle", w(5), -4), ("fizz", w(5, -1), -6), ("harp", w(6), -5), ("pop", w(6, -1), -5), ("fizz", w(7), -3), ("boing", w(7, -1), -7), ("drip", w(8), -2), ("sting", w(8, -1), -6), ("wind", w(9), -7), ("creep", w(9, -1), -7), ("tick", w(10), -5), ("deephum", w(11), -3), ("rumble", w(11, -1), -4)])


def s02(T):
    w, e = T.w, T.we
    k = e(4) + .3
    return ([("muffle", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, T.dur)],
            [("cricket", .1, -9), ("cricket", w(0, -1), -12), ("aurora", w(1), -9), ("sizzle", w(1, 2), -11), ("rumble", w(2, -2), -3), ("deephum", w(3), -7), ("wind", w(4), -7), ("deephum", w(4, 1), -8), ("wind", k + 1.0, -13), ("heart", w(7), -9)])


def s03(T):
    w, e = T.w, T.we
    k = e(2) + .25
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", k, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(8, -2)), ("muffle", w(8, -2), T.dur)],
            [("sting", .1, -6), ("whistle", w(0, -1), -9), ("rumble", w(0, 3), -4), ("drip", w(1), -4), ("pop", w(1, -1), -4), ("reels", w(2), -6), ("reels", k, -4), ("splash", k + .1, -5), ("bubble", k + .9, -3), ("boing", w(3), -6), ("icesing", w(3, -1), -5), ("bubble", w(4), -4), ("sizzle", w(4, -1), -5), ("creep", w(5), -5), ("dig", w(5, 2), -5), ("ding", w(6, -1), -4), ("cuffs", w(7), -2), ("cheer", w(7, -1), -9), ("deephum", w(8), -5), ("rumble", w(8, -1), -3)])


def s04(T):
    w, e = T.w, T.we
    k = e(1) + .25
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", k - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), T.dur)],
            [("whoosh", .3, -3), ("whoosh", 1.0, -4), ("boing", w(0, -1), -7), ("spark", w(1, -1), -4), ("creep", k, -5), ("sizzle", k + 1.2, -7), ("whoosh", k + 2.2, -8), ("sting", w(2), -5), ("deephum", w(3), -4), ("bubble", w(4), -4), ("pop", w(4, -1), -3), ("ding", w(5, 1), -6), ("snore", w(5, -1), -8), ("creep", w(6), -6), ("flump", w(7), -3), ("waves", w(7, 3), -5), ("harp", w(8), -5), ("wind", w(8, 1), -6), ("aurora", w(9), -5)])


def s05(T):
    w, e = T.w, T.we
    k = e(2) + .15
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", k, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), T.dur)],
            [("creep", .1, -5), ("paper", w(1), -4), ("whoosh", w(1, 1), -4), ("waves", w(2), -7), ("reels", w(2, 2), -7), ("fizz", k + .2, -5), ("riser", k + .4, -7), ("pop", w(3) - .35, 2), ("fizz", w(3) - .2, -1), ("splash", w(3, 1), -5), ("bubble", w(4), -4), ("cheer", w(4, -1), -11), ("ding", w(5, -1), -4), ("rustle", w(6), -4), ("fizz", w(6, -1), -7), ("boing", w(7), -5), ("heart", w(7, -1), -4)])


def s06(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), T.dur)],
            [("glassrod", 0, -8), ("tick", w(1), -5), ("sleepers", w(2), -4), ("squish", w(2, 4), -5), ("snore", w(2, -1), -8), ("boing", w(3, -1), -6), ("splash", w(4), -5), ("deephum", w(4, 2), -4), ("thud", w(5), -1), ("groan", w(5, 1), -7), ("ding", w(6, -1), -5), ("sleepers", w(6), -7), ("pop", w(7), -2), ("pop", w(7) + .3, -2), ("squish", w(7, 2), -4), ("pop", w(7, -1), -1), ("clock", w(8), -5), ("bubble", w(8, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    k = e(9) + .15
    return ([("muffle", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), k), ("lift", k, T.dur)],
            [("wind", .1, -6), ("rumble", w(1), -2), ("bubble", w(1, 4), -4), ("boing", w(2, -1), -6), ("snore", w(3), -5), ("ding", w(3, -1), -6), ("heart", w(4), -4), ("icesing", w(5), -5), ("flump", w(5, -2), -3), ("waves", w(5, -1), -5), ("aurora", w(6), -6), ("flump", w(7), -1), ("lullaby", w(7, -1), -7), ("sleepers", w(8), -5), ("clock", w(8, 2), -5), ("suck", w(9), -4), ("groan", w(9, -1), -5), ("whistle", k, -6), ("whoosh", k + .1, 0), ("whoosh", k + 1.0, -1), ("splash", k + 2.3, 0)])


def s08(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), T.dur)],
            [("sting", .1, -7), ("tick", w(0, -1), -4), ("pebbles", w(1), -2), ("thud", w(1, 2), 1), ("splash", w(1, -1), -3), ("wind", w(2), -2), ("waves", w(2, -1), -5), ("icesing", w(3), -4), ("shriek", w(3, 2), -12), ("splash", w(3, -1), -5), ("creep", w(4), -5), ("spark", w(5), -4), ("wind", w(5, 1), -7), ("bubble", w(6), -4), ("pop", w(6, -1), -3), ("rails", w(7), -5), ("whistle", w(7) + .3, -10), ("cheer", w(7, -1), -11)])


def s09(T):
    w, e = T.w, T.we
    k = e(1) + .15
    return ([("cut", 0, w(1)), ("cut", w(1), w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), T.dur)],
            [("rumble", 0, 0), ("creep", w(0), -7), ("bubble", w(1), -3), ("bubble", w(1, 2), -2), ("eruption", max(0, k - 1.2), 3), ("jet", w(2), -6), ("wind", w(3), -7), ("glassrod", w(4), -7), ("deephum", w(4, 3), -5), ("wind", w(5), -4), ("wind", w(6), -3), ("whoosh", w(6, 1), -7), ("drip", w(7), -3), ("boing", w(7, -1), -7), ("fizz", w(8), -7), ("ding", w(8, -1), -5), ("sting", w(9), -5), ("shriek", w(9, -1), -8)])


def s10(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(10, 1)), ("lift", w(10, 1), T.dur)],
            [("creep", .1, -8), ("boing", w(0, -1), -6), ("sting", w(1), -6), ("clock", w(1, 1), -4), ("coins", w(1, -1), -12), ("heart", w(2), -3), ("slurp", w(2, -1), -5), ("ding", w(3), -4), ("fiddle", w(3, -1), -9), ("tick", w(4), -3), ("boom", w(4, -1), -4), ("horn", w(5), -8), ("pour", w(5, 2), -4), ("coins", w(6), -1), ("till", w(6, -1), -2), ("drill", w(7), -6), ("dig", w(7, -1), -4), ("coins", w(8), 1), ("coins", w(8, -1), 0), ("till", w(8, -1) + .3, -3), ("groan", w(9), -5), ("sting", w(10), -8), ("slurp", w(10, -1), -3)])


def s11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), w(8, -3)), ("muffle", w(8, -3), e(8)), ("cut", w(9) - .1, T.dur)],
            [("slide", .1, -2), ("whoosh", w(0, 2), -4), ("deephum", w(1), -5), ("bubble", w(1, -1), -4), ("suck", w(2), -1), ("boing", w(2, -1), -5), ("pump", w(3), -3), ("slurp", w(3, -1), -3), ("sleepers", w(4), -6), ("pop", w(4, 3), -2), ("pop", w(4, 4), -2), ("whoosh", w(4, -2), -3), ("snap", w(5), -3), ("boing", w(5, -1), -6), ("jet", w(6), -4), ("harp", w(6, -1), -4), ("ding", w(7), -4), ("cheer", w(7, -1), -8), ("jet", w(8), -6), ("cheer", w(8, 1), -9), ("clock", w(8, -2), -4), ("tick", w(9), -2), ("tick", w(9) + .5, -2), ("snore", w(9, 1), -7), ("sting", w(9, -1), -6)])


def s12(T):
    w, e = T.w, T.we
    k, q = e(5) + .1, e(6) + .25
    m = q + .60 * (w(7) - .3 - q)
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("cut", w(2), w(3)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, m), ("lift", m, e(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), T.dur)],
            [("waves", .1, -7), ("wind", w(0, 3), -9), ("clang", w(1), -9), ("heart", w(1), -3), ("heart", w(2), -4), ("sleepers", w(3), -5), ("creep", w(3, -1), -6), ("ding", w(4, 1), -5), ("ding", w(4, 2), -5), ("ding", w(4, -1), -5), ("tick", w(5), -3), ("snap", w(5, 1), -5), ("tick", w(5, 2), -3), ("snap", w(5, 2) + .2, -5), ("groan", k + .1, -3), ("drip", k + 1.3, 1), ("drip", k + 1.95, 1), ("deephum", w(6), -6), ("eruption", max(0, m - 1.85), 3), ("jet", m + .4, 0), ("pop", m + .1, 0), ("jet", w(7), -6), ("whoosh", w(7, -1), -4), ("rails", w(8, 3), -8), ("harp", w(8, -1), -5), ("rainfall", w(9), -5), ("cheer", w(9, -1), -8)])


def s13(T):
    w, e = T.w, T.we
    k = w(7) - .3 + .54 * (T.dur - w(7) + .3)
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, T.dur)],
            [("jet", 0, -7), ("clock", .3, -5), ("harp", w(0, -1), -5), ("pop", w(1), -4), ("boing", w(1, -1), -7), ("jet", w(2, 2), -5), ("jet", w(2, -1), -5), ("splash", w(2, 2), -6), ("horn", w(3, 1), -12), ("cheer", w(3, 3), -7), ("trumpet", w(3, -1), -11), ("snore", w(4), -9), ("aurora", w(4, 3), -5), ("wind", w(4, -1), -9), ("harp", w(5), -4), ("cheer", w(5, -1), -7), ("rumble", w(6, 3), -4), ("bubble", w(6, -2), -4), ("sniff", w(7), -1), ("sniff", w(7, 3), -1), ("siren", k, -5), ("whoosh", k + .1, -2), ("splash", k + .9, -4)])


def s14(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), T.dur)],
            [("creep", .1, -5), ("drip", w(0, -1), -3), ("harp", w(1), -5), ("waves", w(1, 1), -6), ("deephum", w(2), -5), ("splash", w(2, 1), -5), ("bong", w(2, -1), -6), ("sting", w(3), -5), ("boing", w(3, -1), -6), ("ding", w(4, 1), -6), ("ding", w(4, 2), -6), ("sleepers", w(4, -1), -6), ("bubble", w(5), -3), ("clang", w(5, 2), -10), ("sizzle", w(6, 3), -7), ("spark", w(6, -1), -4), ("clang", w(7), -6), ("spark", w(7, 1), -4), ("harp", w(7, -1), -3), ("glassrod", w(8), -8), ("spark", w(8, 4), -6), ("quill", w(9), -3), ("boing", w(9, -1), -6)])


def s15(T):
    w, e = T.w, T.we
    k = e(5) + .15
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), e(11)), ("cut", w(12) - .1, w(13)), ("lift", w(13), T.dur)],
            [("wind", 0, -10), ("cricket", 1.55, -3), ("cricket", w(0, -1), -7), ("birdsong", w(1), -7), ("cricket", w(1, 1), -9), ("spark", w(2), -5), ("spark", w(2, 2), -5), ("harp", w(2, -1), -4), ("sizzle", w(3), -9), ("baa", w(3, -1), -8), ("fizz", w(4, -1), -5), ("sting", w(5), -5), ("fizz", w(5, -1), -5), ("twist", k + .3, -5), ("hiss", k + .6, -2), ("hiss", w(6), -8), ("ding", w(7), -4), ("cheer", w(7, -1), -9), ("suck", w(8) - .3, -5), ("burp", w(8, 1), -2), ("bubble", w(8, -1), -5), ("cricket", w(9), -10), ("spark", w(9, -1), -9), ("fizz", w(10, 2), -4), ("riser", w(10, -2), -8), ("whoosh", w(11), -4), ("aurora", w(11, 3), -5), ("drip", w(12), -4), ("creep", w(12, 1), -6), ("march", w(13), 0), ("harp", w(13, -1), -3), ("march", w(13, -1), -1)])


SCENES = {f"U{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
