"""Story sounds of film 16, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A night radio show for the sea: red telephones, a dial that looks for a station, a tick like a bomb (a herring), a hum that shakes a village, the deepest bloop, and one call that nobody answers.
The rest comes from films 5 to 15."""
import numpy as np
import sfx as FX
import f15_sound                                                   # registers the sounds of films 5 to 15 as well

SR = FX.SR
R = np.random.default_rng(52000)
_env = f15_sound._env


def ring():
    """An old telephone with two brass bells and a clapper: two rings."""
    n = int(2.1 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    on = ((t % 1.0) < .62) & (t < 1.9)
    k = 0
    while k < n:
        if on[k]:
            f = (1180, 1475)[(k // int(.043 * SR)) % 2]
            m = min(n - k, int(.22 * SR))
            u = np.arange(m) / SR
            for h, g in ((1, 1.), (2.41, .5), (4.1, .22)):
                x[k:k + m] += g * np.sin(2 * np.pi * f * h * u) * np.exp(-u * (17 + 9 * h))
        k += int(.043 * SR)
    return FX._norm(x) * _env(n, .002, .15)


def tuning():
    """A finger on the dial: hiss, a whistle that slides through zero, a scrap of a far melody, hiss."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    s = FX._norm(FX._bp(R.standard_normal(n), 500, 4200)) * (.45 + .35 * np.sin(2 * np.pi * .9 * t) ** 2)
    f = np.abs(1500 * np.cos(2 * np.pi * .55 * t)) + 60
    w = .35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-((t - .9) / .55) ** 2)
    x = s + w
    for i, h in enumerate((523, 659, 784, 659)):
        k = int((1.25 + .16 * i) * SR)
        m = int(.17 * SR)
        u = np.arange(m) / SR
        x[k:k + m] += .55 * np.sin(2 * np.pi * h * u) * np.sin(np.pi * u / .17)
    return FX._norm(x) * _env(n, .05, .4)


def jingle():
    """The jingle of the programme on a small glockenspiel: five notes, the last one stays."""
    n = int(2.6 * SR)
    x = np.zeros(n)
    for s, f in ((0, 784), (.18, 988), (.36, 1175), (.62, 988), (.88, 1568)):
        k = int(s * SR)
        u = np.arange(n - k) / SR
        x[k:] += (np.sin(2 * np.pi * f * u) + .35 * np.sin(2 * np.pi * 2.76 * f * u) * np.exp(-u * 9)) * np.exp(-u * 3.6)
    return FX._norm(x) * _env(n, .002, .6)


def lowjingle():
    """The same five notes, sung by something as long as a street: two octaves and a half lower, slow, with an echo."""
    n = int(5.4 * SR)
    t = np.arange(n) / SR
    T_ = [0, .75, 1.35, 2.1, 2.85, 4.4]
    F_ = [139, 175, 208, 175, 277, 262]
    f = np.interp(t, np.ravel([[a, a + .55] for a in T_[:-1]]), np.repeat(F_[:-1], 2))
    p = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 4.6 * t))) / SR
    g = np.clip(t / .3, 0, 1) * np.clip((4.0 - t) / .9, 0, 1) * (.75 + .25 * np.cos(2 * np.pi * t / .75))
    x = g * (np.sin(p) + .5 * np.sin(2 * p) + .25 * np.sin(3 * p))
    y = x.copy()
    for d, a in ((.42, .4), (.84, .24), (1.3, .13)):
        k = int(d * SR)
        y[k:] += a * x[:-k]
    return FX._norm(y) * _env(n, .1, .9)


def herring():
    """Tick tick tick tick, very fast: small bubbles that leave a small fish."""
    n = int(2.0 * SR)
    x = np.zeros(n)
    s = 0.
    while s < 1.8:
        k = int(s * SR)
        m = min(n - k, int(.028 * SR))
        u = np.arange(m) / SR
        x[k:k + m] += R.uniform(.6, 1) * np.sin(2 * np.pi * (1700 + 26000 * u) * u) * np.exp(-u * 150)
        s += .062 + .012 * np.sin(s * 5)
    return FX._norm(x) * _env(n, .002, .2)


def mudsong():
    """The fat singer in the mud: a hum like an old motor, on one note, for a very long time."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    p = 2 * np.pi * 103 * t + .5 * np.sin(2 * np.pi * .7 * t)
    x = sum(np.sin(k * p) / k ** .8 for k in range(1, 8))
    return FX._norm(np.tanh(1.3 * FX._norm(x) * 3)) * (.85 + .15 * np.sin(2 * np.pi * 3.1 * t)) * _env(n, .25, .6)


def bloop():
    """The famous one: it starts under the floor and rises; then everything rattles."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    f = 48 + 95 * np.clip(t / 1.5, 0, 1) ** 2.4
    p = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(p) + .7 * np.sin(2 * p) + .35 * np.sin(3 * p)) * np.clip(t / .15, 0, 1) * np.clip((1.75 - t) / .3, 0, 1)
    x += .35 * FX._norm(FX._bp(R.standard_normal(n), 60, 400)) * np.exp(-np.abs(t - 1.2) * 1.4)
    s = 1.0
    while s < 3.0:
        k = int(s * SR)
        m = min(n - k, int(.05 * SR))
        u = np.arange(m) / SR
        x[k:k + m] += .30 * np.exp(-(s - 1) * 1.3) * np.sin(2 * np.pi * R.uniform(1800, 4200) * u) * np.exp(-u * 90)
        s += R.uniform(.03, .09)
    return FX._norm(x) * _env(n, .02, .5)


def lowkey():
    """One key of a piano as long as a canyon: wood, wire, and a long dark tail."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * 69 * k * (1 + .0006 * k * k) * t) * np.exp(-t * (.7 + .28 * k)) / k ** .55 for k in range(1, 12))
    return FX._norm(x + .15 * FX._norm(FX._bp(R.standard_normal(n), 100, 900)) * np.exp(-t * 60)) * _env(n, .002, .7)


def goldkey():
    """The same piano, one key far away from all the others."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * 208 * k * (1 + .0004 * k * k) * t) * np.exp(-t * (.9 + .4 * k)) / k ** .9 for k in range(1, 9))
    return FX._norm(x) * _env(n, .002, .8)


def engines():
    """A thousand ships: many slow motors, none of them in step."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in (47, 58, 66, 73, 88):
        b = R.uniform(4, 9)
        x += (np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * 2 * f * t) + .4 * np.sin(2 * np.pi * 3 * f * t)) * (.6 + .4 * np.sin(2 * np.pi * b * t + R.uniform(0, 6)))
    x = FX._norm(x) + .5 * FX._norm(FX._bp(R.standard_normal(n), 90, 900)) * (.6 + .4 * np.sin(2 * np.pi * 7.3 * t))
    return FX._norm(x) * _env(n, .3, .7)


def motoroff():
    """The small motor coughs three times, and there is silence."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    rate = np.interp(t, (0, .7, 1.3, 1.9, 2.2), (24, 22, 9, 4, 3))
    ph = np.cumsum(rate) / SR
    x = np.exp(-(ph % 1) * 5) * np.sin(2 * np.pi * 88 * t) + .4 * np.exp(-(ph % 1) * 9) * FX._norm(FX._bp(R.standard_normal(n), 200, 1500))
    return FX._norm(x * np.interp(t, (0, .7, 1.95, 2.0), (1, 1, .8, 0))) * _env(n, .05, .15)


def plugin():
    """A brass plug finds its hole: a scratch, a click, a small hum of the line."""
    n = int(.9 * SR)
    t = np.arange(n) / SR
    x = .3 * FX._norm(FX._bp(R.standard_normal(n), 1500, 6000)) * np.exp(-((t - .06) / .05) ** 2)
    k = int(.14 * SR)
    u = t[: n - k]
    x[k:] += (np.sin(2 * np.pi * 2300 * u) + .6 * np.sin(2 * np.pi * 3650 * u)) * np.exp(-u * 85) + .10 * np.sin(2 * np.pi * 150 * u) * np.exp(-u * 4)
    return FX._norm(x) * _env(n, .002, .3)


def answer():
    """Two low voices: one calls; a pause; the other one answers, a little higher; then both together."""
    n = int(6.6 * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for f0, a, b in ((104, 0, 1.7), (131, 2.6, 4.3), (104, 4.5, 6.0), (131, 4.6, 6.1)):
        g = np.clip((t - a) / .4, 0, 1) * np.clip((b - t) / .5, 0, 1)
        p = 2 * np.pi * np.cumsum(f0 + 3 * np.sin(2 * np.pi * .45 * (t - a))) / SR
        y += g * (np.sin(p) + .55 * np.sin(2 * p) + .3 * np.sin(3 * p) + .1 * np.sin(5 * p))
    x = y.copy()
    for d, a in ((.5, .3), (1.05, .16)):
        k = int(d * SR)
        x[k:] += a * y[:-k]
    return FX._norm(x) * _env(n, .1, .5)


FX.FX.update(ring=ring, tuning=tuning, jingle=jingle, lowjingle=lowjingle, herring=herring, mudsong=mudsong, bloop=bloop, lowkey=lowkey, goldkey=goldkey, engines=engines, motoroff=motoroff, plugin=plugin, answer=answer)


def s01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("waves", 0, -8), ("ring", .1, -3), ("ring", w(0) + .1, -12), ("lonely", e(0) + .5, 0), ("sting", w(1, -1), -6), ("lonely", w(2), -9), ("deephum", w(3), -7), ("tuning", w(4), -7), ("boing", w(4, -1), -7), ("creep", w(5), -7), ("aurora", w(6), -9), ("deephum", w(7), -6), ("waves", w(8), -8), ("camera", w(9, -1), -4), ("lonely", w(10), -7), ("riser", w(11), -10), ("jingle", w(11, -1), -4)])


def s02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", e(4) + .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("cut", w(10) - .1, T.dur)],
            [("jingle", .05, -2), ("boing", w(1, -1), -8), ("bubble", w(2), -6), ("deephum", w(3), -7), ("lonely", w(4), -10), ("ring", e(4) + .15, -2), ("ring", e(4) + .7, -4), ("alarm", e(4) + 1.2, -14), ("ring", w(5), -9), ("creep", w(6), -7), ("trumpet", w(7), -11), ("boing", w(7, -1), -6), ("plugin", w(8, -1), -2), ("tuning", w(9), -12), ("herring", e(9) + .15, 1), ("herring", w(10), -7), ("sting", w(10, -1), -4)])


def s03(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("horn", .1, -9), ("propel", w(0), -8), ("siren", w(1, -1), -15), ("creep", w(2), -6), ("propel", w(2, -1), -8), ("clang", w(3), -8), ("boing", w(3, -1), -7), ("march", w(4), -6), ("waves", w(4, -1), -8), ("tick", w(5), -5), ("ding", w(5, -1), -6), ("sniff", w(6, -1), -4), ("boing", w(7, -1), -6), ("bubble", e(7) + .3, 0), ("herring", e(7) + 1.0, 0), ("herring", w(8, -1), -3), ("sting", w(9, -1), -6), ("march", w(10), -5), ("whoosh", w(10, -1), -4), ("fizz", w(11), -7), ("cheer", w(11, -1), -10)])


def s04(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("mudsong", .1, -3), ("spoon", w(0, -1), -6), ("mudsong", w(1), -10), ("snore", w(1, -1), -5), ("splash", w(2), -6), ("waves", w(3), -7), ("clang", w(4), -7), ("till", w(4, -1), -10), ("bubble", w(5), -4), ("splash", w(5, -1), -5), ("creep", w(6), -5), ("mudsong", w(7), -7), ("trumpet", w(7, -1), -11), ("mudsong", w(8), -11), ("harp", w(9), -6), ("tinybell", w(9, -1), -5), ("flump", w(10), -4), ("mudsong", w(10, -1), -11), ("waves", w(11), -7), ("lonely", w(11, -1), -8)])


def s05(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0)), ("cut", w(0) - .1, w(1)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("bloop", .15, 2), ("clang", .15 + 1.9, -8), ("rumble", w(0), -6), ("drums", w(1), -8), ("groan", w(2), -4), ("scream", w(2, -1), -13), ("bloop", w(3), -8), ("ding", w(3, -1), -7), ("ring", w(4), -10), ("boing", w(4, -1), -6), ("creep", w(5), -6), ("sting", w(6), -6), ("teeth", w(6, -1), -7), ("boom", w(7), -5), ("icepop", w(7, 1), -3), ("splash", w(7, -1), -3), ("glassrod", w(8, -1), -6), ("boing", w(8, -1) + .4, -7), ("thud", w(9), -3), ("plugin", w(10), -6), ("lonely", w(11), -2)])


def s06(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("cut", w(4) - .1, w(5)), ("cut", w(5) - .1, w(6)), ("cut", w(6) - .1, w(7)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("ding", w(0, 1), -8), ("clang", w(0, 3), -10), ("icepop", w(0, -1), -6), ("whalesong", w(1), -9), ("cheer", w(2, -1), -11), ("lowkey", w(3), -3), ("lowkey", w(4), -3), ("boing", w(4, -1), -7), ("lowkey", w(5), -1), ("lowkey", w(5, 2), -3), ("lowkey", w(5, -1), -4), ("rumble", w(6), -8), ("goldkey", w(7) + .3, -1), ("goldkey", w(7, -1), -4), ("paper", w(8), -5), ("goldkey", w(9), -5), ("stamp", w(9, -1), -4), ("sting", w(10, -1), -7), ("glassrod", w(11), -8), ("goldkey", w(11, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("horn", .1, -10), ("creep", w(1), -5), ("deephum", w(1, -1), -5), ("bubble", w(2), -5), ("tick", w(3), -5), ("propel", w(3, -1), -8), ("march", w(4), -7), ("boing", w(4, -1), -7), ("lidcreak", w(5), -2), ("doorknock", w(5) - .1, -7), ("harp", w(6, -1), -7), ("lonely", w(6, 1), -9), ("reels", w(7), -7), ("clock", w(7, -1), -5), ("rewind", w(8), -8), ("wind", w(9), -8), ("lonely", w(9, -1), -7), ("jingle", w(10, -1), -7), ("plugin", w(10), -6)])


def s08(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, w(11)), ("muffle", w(11), T.dur)],
            [("lonely", .1, -9), ("aurora", w(0, -1), -8), ("harp", w(1), -6), ("rustle", w(2), -6), ("wind", w(2, -1), -7), ("stamp", w(3), -5), ("boing", w(3, -1), -7), ("ding", w(4), -7), ("ding", w(4, -1), -6), ("splash", w(5), -6), ("march", w(6), -5), ("tick", w(6, -2), -6), ("spoon", w(7), -7), ("clock", w(8), -5), ("cheer", w(8, -1), -11), ("whoosh", w(9), -5), ("tinybell", w(9, -1), -5), ("lonely", w(10), -4), ("paper", w(11), -5), ("lonely", w(11, -1), -10)])


def s09(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", e(1) + .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), T.dur)],
            [("waves", .1, -8), ("horn", w(0, -1), -12), ("bells", w(1), -9), ("splash", w(1, -1), -5), ("bubble", e(1) + .4, -1), ("aurora", e(1) + 1.6, -2), ("harp", w(2), -4), ("sizzle", w(3), -9), ("icesing", w(3, -1), -8), ("lonely", w(4), -8), ("boing", w(4, -1), -9), ("drag", w(5), -6), ("clang", w(5, -1), -8), ("whoosh", w(6), -5), ("harp", w(6, -1), -7), ("jingle", w(7), -9), ("whoosh", w(7, -1), -7), ("jet", w(8), -10), ("whistle", w(8, -1), -10), ("spoon", w(9), -6), ("ding", w(9, -1), -6), ("whalesong", w(10), -7), ("boing", w(10, -1), -7)])


def s10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("stamp", .1, -5), ("creep", w(0), -7), ("swing", w(1), -8), ("tick", w(1, -1), -5), ("drill", w(2), -10), ("clang", w(2, -1), -7), ("quill", w(3), -5), ("lonely", w(3, -1), -10), ("paper", w(4), -4), ("whalesong", w(4, -1), -9), ("bells", w(5), -6), ("cheer", w(5, -1), -10), ("whalesong", w(6), -7), ("harp", w(6, -1), -7), ("march", w(7), -7), ("ding", w(7, -1), -6), ("tick", w(8), -5), ("gems", w(9), -5), ("sting", w(9, -1), -6), ("jingle", w(10), -9), ("boing", w(10, -1), -6)])


def s11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("motoroff", .05, -14), ("splash", w(0, -1), -7), ("engines", w(1), -13), ("engines", w(2), -4), ("engines", w(2, -1), -3), ("alarm", w(2, -1), -13), ("engines", w(3), -8), ("horn", w(3, -1), -8), ("engines", w(4), -10), ("whalesong", w(4, -1), -9), ("snap", w(5), -3), ("clang", w(5, -1), -8), ("waves", w(6), -7), ("gull", w(6, -1), -11), ("bubble", w(7), -4), ("whalesong", w(8), -7), ("harp", w(8, -1), -7), ("drums", w(9), -8), ("doorknock", w(9, -1), -3), ("motoroff", w(10) + .3, -3), ("waves", w(10, -1), -9)])


def s12(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0)), ("lift", w(0), e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("waves", 0, -13), ("lonely", .9, -5), ("harp", w(0), -7), ("lonely", w(0, -1), -10), ("goldkey", w(1), -6), ("lowkey", w(1, -1), -6), ("boing", w(2, -1), -7), ("reels", w(3), -6), ("stamp", w(4), -6), ("whalesong", w(4, 1), -8), ("lowkey", w(4, -1), -5), ("swing", w(5), -8), ("ding", w(5, -1), -7), ("chop", w(6), -7), ("paper", w(6, -1), -5), ("slide", w(7), -5), ("whoosh", w(7, -1), -6), ("ding", w(8), -6), ("answer", w(9), -7)])


def s13(T):
    w, e = T.w, T.we
    r = w(10) - 1.9
    return ([("muffle", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", e(9) + .1, T.dur)],
            [("waves", 0, -9), ("whalesong", w(1), -7), ("heart", w(1, -1), -6), ("tinybell", w(2) + .3, -3), ("ding", w(2, -1), -6), ("creep", w(3), -8), ("sniff", w(4), -4), ("sniff", w(4, -1), -5), ("sneeze", w(5), -7), ("flood", w(5, -1), -10), ("paper", w(6), -5), ("fiddle", w(6, 1), -11), ("ding", w(7), -7), ("lidcreak", w(8) + .1, -3), ("harp", w(8, -1), -8), ("spoon", w(9), -5), ("slurp", w(9, -1), -3), ("cheer", w(9, -1) + .3, -11), ("ring", r + .1, -5), ("ring", r + .95, -2), ("sting", w(10, -1), -7)])


def s14(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("cut", e(10) + .1, T.dur)],
            [("ring", .1, -7), ("blower", w(0, 1), -9), ("waves", w(1), -8), ("lonely", w(1, 2), -7), ("ding", w(1, -1), -7), ("boing", w(2, -1), -7), ("reels", w(3), -8), ("march", w(3, -1), -6), ("twist", w(4), -6), ("boing", w(4, -1), -4), ("clang", w(5), -9), ("tick", w(5, -1), -5), ("boom", w(6), -9), ("splash", w(6, 1), -4), ("splash", w(6, -1), -3), ("sting", w(6, -1) + .1, -6), ("pop", w(7), -4), ("pop", w(7, 1), -4), ("pop", w(7, -1), -3), ("jingle", w(8), -6), ("cheer", w(8, -1), -9), ("creep", w(9), -8), ("plugin", w(10), -4), ("riser", w(10, 1), -10), ("plugin", e(10) + .2, 1), ("answer", e(10) + .6, 1)])


def s15(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("cut", e(1) + .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("cut", w(9) - .1, w(10)), ("cut", w(10) - .1, T.dur)],
            [("birdsong", .1, -10), ("jingle", w(0, -1), -9), ("shutter", w(1), -5), ("rustle", w(1, -1), -5), ("rumble", e(1) + .3, -5), ("splash", e(1) + .5, -2), ("blower", e(1) + 1.1, 0), ("lowjingle", e(1) + 2.0, 0), ("drip", w(2), -4), ("boing", w(2, -1), -6), ("waves", w(3), -7), ("lowjingle", w(4), -13), ("boing", w(5, -1), -5), ("whalesong", w(5), -9), ("waves", w(6), -9), ("heart", w(6, -1), -5), ("ring", w(7), -10), ("jingle", w(7, -1), -6), ("deephum", w(8), -4), ("pour", w(8, 3), -5), ("rumble", w(8, -1), -7), ("sting", w(9), -4), ("wind", w(9, -1), -6), ("pour", w(10), -7), ("riser", w(10, 1), -8), ("deephum", w(10, -1), -3)])


SCENES = {f"W{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
