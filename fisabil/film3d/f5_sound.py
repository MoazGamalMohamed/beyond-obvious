"""Story sounds of film 5, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A house in a storm: thunder, wind, a clock and a quill are made here, and so are the snore of a mountain, an offended horse and a telegraph that nobody touches."""
import numpy as np
import sfx as FX

SR = FX.SR
R = np.random.default_rng(1816)


def _env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.clip((n / SR - t) / r, 0, 1)


def thunder():
    """A crack, then furniture moving in the sky."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    x = FX._lp(R.standard_normal(n), 170) * 6 * np.exp(-t * 1.3) * (1 + .7 * FX._lp(R.standard_normal(n), 5) * 60)
    c = FX._bp(R.standard_normal(n), 700, 5000) * np.exp(-t * 16)
    return FX._norm(FX._norm(x) + .55 * FX._norm(c))


def wind():
    """The kind of wind that has read a ghost story."""
    n = int(2.8 * SR)
    t = np.arange(n) / SR
    f = 420 + 170 * np.sin(2 * np.pi * .38 * t) + 60 * np.sin(2 * np.pi * 1.1 * t)
    p = 2 * np.pi * np.cumsum(f * (1 + .02 * FX._lp(R.standard_normal(n), 12) * 20)) / SR
    return FX._norm((.35 * np.sin(p) + FX._bp(R.standard_normal(n), 250, 1100)) * np.sin(np.pi * t / 2.8) ** 1.2)


def quill():
    """Five quick words in ink."""
    n = int(1.0 * SR)
    t = np.arange(n) / SR
    g = np.clip(np.sin(2 * np.pi * 6.5 * t) + .4 * np.sin(2 * np.pi * 11 * t + 1), 0, 1) ** .6
    return FX._norm(FX._bp(R.standard_normal(n), 2200, 7000) * g * _env(n, .02, .1))


def clock():
    a = FX.tick()
    b = np.zeros(int(.95 * SR))
    b[:min(len(a), len(b))] += a[:len(b)]
    k = int(.5 * SR)
    m = min(len(a), len(b) - k)
    b[k:k + m] += .7 * a[:m]
    return FX._norm(b)


def snore():
    """A mountain, asleep: in through the lava, out through the clouds."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    a = np.where(t < 1.1, np.sin(np.pi * t / 1.1), 0) * (1 + .8 * np.sign(np.sin(2 * np.pi * 27 * t)))
    b = np.where(t > 1.3, np.sin(np.pi * np.clip((t - 1.3) / 1.1, 0, 1)), 0)
    x = FX._lp(R.standard_normal(n), 260) * 5 * a + .5 * FX._bp(R.standard_normal(n), 500, 1500) * b
    return FX._norm(x)


def gun():
    """A cannon that is sixteen hundred kilometres away."""
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    return FX._norm(np.sin(2 * np.pi * (62 * t - 14 * t * t)) * np.exp(-t * 5) + .6 * FX._lp(R.standard_normal(n), 240) * np.exp(-t * 7))


def harp():
    """The wedding of the queen of the sea."""
    n = int(1.7 * SR)
    x = np.zeros(n)
    for i, f in enumerate((523, 659, 784, 988, 1175, 1568, 1976)):
        k = int(i * .085 * SR)
        t = np.arange(n - k) / SR
        x[k:] += (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 3.4)
    return FX._norm(x)


def neigh():
    """A horse with an opinion."""
    n = int(1.25 * SR)
    t = np.arange(n) / SR
    u = t / 1.25
    f = (760 + 520 * np.sin(np.pi * np.minimum(1, u * 1.7)) - 420 * u) * (1 + .075 * np.sin(2 * np.pi * 13 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * p) / k ** .8 for k in range(1, 8)) * (1 + .5 * np.sin(2 * np.pi * 13 * t))
    b = FX._lp(R.standard_normal(n), 900) * np.where(u > .8, 1, 0) * (1 + np.sin(2 * np.pi * 24 * t))
    return FX._norm(FX._bp(np.tanh(x), 450, 4800) * _env(n, .04, .3) + 1.5 * b * _env(n, .01, .1))


def baa():
    n = int(.75 * SR)
    t = np.arange(n) / SR
    p = 2 * np.pi * np.cumsum(330 * (1 + .05 * np.sin(2 * np.pi * 8.5 * t) - .10 * t)) / SR
    x = sum(np.sin(k * p) / k ** .5 for k in range(1, 10)) * (1 + .45 * np.sin(2 * np.pi * 8.5 * t))
    return FX._norm(FX._bp(x, 500, 2600) * _env(n, .05, .15))


MORSE = "... --- ..  -. "


def morse():
    """The same letters that the key writes in the picture (9.5 units a second)."""
    out, u = [], 1 / 9.5
    for _ in range(2):
        for ch in MORSE:
            d = {".": 1, "-": 3}.get(ch, 0)
            if d:
                n = int(d * u * SR)
                t = np.arange(n) / SR
                x = .35 * np.sin(2 * np.pi * 640 * t) * _env(n, .004, .008)
                c = FX.tick()[:int(.03 * SR)]
                m = min(len(c), n)
                x[:m] += c[:m]
                out += [x, np.zeros(int(u * SR))]
            else:
                out.append(np.zeros(int(2 * u * SR)))
    return FX._norm(np.concatenate(out)[:int(2.6 * SR)])


def birdsong():
    n = int(1.5 * SR)
    x = np.zeros(n)
    for k0, f0, up in ((0., 2600, 700), (.22, 3000, -500), (.40, 2500, 900), (.85, 3100, 400), (1.0, 2700, 800), (1.18, 3300, -900)):
        k, m = int(k0 * SR), int(.13 * SR)
        t = np.arange(m) / SR
        p = 2 * np.pi * np.cumsum(f0 + up * np.sin(np.pi * t / .13)) / SR
        x[k:k + m] += np.sin(p) * np.sin(np.pi * t / .13)
    return FX._norm(x)


def aurora():
    """Red light has no sound. This is the sound that it does not have."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t * (1 + .002 * np.sin(2 * np.pi * .5 * t + f))) * (.6 + .4 * np.sin(2 * np.pi * (.4 + .1 * i) * t + i)) for i, f in enumerate((98, 147, 196.5, 311, 392.6)))
    return FX._norm((x + 1.2 * FX._bp(R.standard_normal(n), 200, 900)) * np.sin(np.pi * t / 3.2) ** .7)


def scream():
    t = np.arange(int(1.05 * SR)) / SR
    x = 0
    for f, v, k in ((540, 6.5, 0.), (700, 7.2, .7), (940, 8., 1.3)):
        p = 2 * np.pi * np.cumsum(f * (1 + .22 * np.minimum(1, t / .16)) * (1 + .030 * np.sin(2 * np.pi * v * t + k))) / SR
        x = x + sum(np.sin(n * p) / n for n in range(1, 8))
    return FX._norm(FX._bp(np.tanh(x), 500, 4500) * np.minimum(1, t / .03) * np.clip((1.05 - t) / .2, 0, 1))


FX.FX.update(thunder=thunder, wind=wind, quill=quill, clock=clock, snore=snore, gun=gun, harp=harp, neigh=neigh, baa=baa, morse=morse, birdsong=birdsong, aurora=aurora, scream=scream)


def j01(T):
    w, e = T.w, T.we
    return ([("lift", w(1), e(1)), ("cut", w(2) - .1, w(3) - .1), ("muffle", w(4), e(5)), ("cut", w(6) - .1, w(7) - .1), ("lift", w(7), e(7)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(11) - .1)],
            [("wind", .1, -5), ("ding", .4, -8), ("boing", w(1), -8), ("tick", w(2), -4), ("wind", w(3), -9), ("whoosh", w(4), 1), ("ding", w(5, 1), -7), ("ding", w(5, 3), -6), ("ding", w(5, -1), -5), ("dig", w(6), -6), ("whoosh", w(7), 3), ("clang", e(7), -5), ("wind", w(9), -6), ("boom", w(10), -7), ("riser", w(11), -8)])


def j02(T):
    w, e = T.w, T.we
    return ([("lift", w(0), e(0)), ("cut", w(1) - .1, e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(6) - .1, w(7)), ("cut", w(8) - .1, T.dur)],
            [("ding", .15, -3), ("ding", .45, -4), ("wind", w(1), -4), ("pop", w(2), -3), ("pop", w(2, 1), -3), ("splash", w(3, 1), -7), ("pop", w(4), -2), ("splash", w(5, 1), -7), ("boing", w(6), -5), ("air", w(7), 0), ("tick", w(8), -4), ("fizz", w(8, 1), -2), ("sting", w(9), -5)])


def j03(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(1)), ("lift", w(2), e(2)), ("cut", w(4) - .1, w(5) - .1), ("lift", w(6), e(6)), ("cut", w(8) - .1, w(9, 1)), ("cut", w(10) - .1, w(11)), ("lift", w(11), e(11))],
            [("rumble", .1, -7), ("wind", w(1), -7), ("air", w(2), 3), ("air", e(2) - .3, 5), ("wind", w(3), -4), ("tick", w(4), -4), ("ding", w(5), -7), ("laugh", w(6, 1), -6), ("boom", w(7), -5), ("riser", w(8), -6), ("whoosh", w(9), 5), ("pop", w(10), -2), ("pop", w(10) + .25, -3), ("pop", w(10) + .5, -4),
             ("thunder", w(11) - .5, 1), ("whoosh", w(11, 1), 5), ("wind", w(11, 2), 0)])


def j04(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(1)), ("muffle", w(3), e(3)), ("cut", e(3), w(5) - .1), ("cut", w(6) - .1, w(7) - .1), ("muffle", w(8), e(9)), ("cut", w(10) - .1, w(11)), ("lift", w(12), e(12))],
            [("thunder", .1, -2), ("wind", .6, -3), ("boom", w(1) - .1, -8), ("sting", w(2), -7), ("wind", w(3), -6), ("thud", e(3) + .3, 2), ("thud", e(3) + .65, 2), ("groan", e(3) + 1.0, 2), ("boing", w(4), -5), ("ding", w(6, 3), -7), ("tick", w(7, 1), -4), ("pop", w(8), -6), ("ding", w(9, 4), -8),
             ("quill", w(10), -2), ("quill", w(11, 1), 0), ("harp", w(12), -8)])


def j05(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("cut", w(3) - .1, w(4) - .1), ("lift", w(6), e(6)), ("cut", w(7) - .1, T.dur - 4.5), ("muffle", w(12), T.dur)],
            [("thunder", .2, -7), ("clock", w(1), -2), ("clock", w(2), -3), ("clock", w(2) + 1, -3), ("tick", w(3), -4), ("sting", w(4, 1), -4), ("scream", e(5) + .02, -9), ("thunder", w(6), -1), ("quill", w(6, 2), -5), ("ding", w(7), -8), ("groan", w(7, -2), -4), ("sting", w(9), -4), ("clock", e(9) + .15, -1), ("clock", e(9) + 1.1, 0),
             ("thud", e(9) + 1.5, 4), ("boing", w(10), -6), ("snore", w(11), -10), ("wind", w(12), -6), ("riser", w(13), -7), ("whoosh", w(14, 1), 3), ("rumble", w(14, -1), -3)])


def j06(T):
    w, e = T.w, T.we
    return ([("lift", w(0, 3), e(0)), ("cut", w(1) - .1, w(2) - .1), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(6) - .1, w(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("whoosh", .1, 3), ("birdsong", .5, -6), ("splash", w(0, 2), -9), ("snore", w(1), 0), ("snore", w(2), -3), ("birdsong", w(3), -9), ("dig", w(3, 3), -7), ("birdsong", w(4), -7), ("wind", w(5), -7), ("tick", w(6), -3), ("tick", w(6, 1), -3), ("rumble", w(7), -1), ("pour", w(8), -4), ("bubble", w(9, 1), -2), ("riser", w(9), -5), ("rumble", e(9) - .3, 1)])


def j07(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4) - .1), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("cut", w(9) - .1, T.dur)],
            [("gun", .25, 7), ("gun", 1.15, 8), ("birdsong", .7, -12), ("stamp", w(1), -2), ("stamp", w(1) + .45, -2), ("stamp", w(1) + .9, -2), ("gun", w(2), 3), ("whoosh", w(2) + .4, 4), ("gun", w(3, 1), 3), ("splash", w(4), -3), ("clang", w(4, 1), -8), ("ding", w(5), -7), ("harp", w(6, 3), 1), ("bubble", w(6, 3), -4), ("pop", w(7), -4),
             ("wind", w(8), -7), ("boom", w(9), -6), ("snore", w(10), 1), ("rumble", w(10), -4), ("riser", w(11), -3)])


def j08(T):
    """No music until it is over. The loudest sound in recorded history deserves a silence in front of it."""
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", e(0), w(4)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, T.dur)],
            [("clock", .1, -3), ("wind", w(0, 1), -8), ("riser", e(0) + 1.0, 2), ("boom", e(0) + 2.05, 9), ("rumble", e(0) + 2.2, 8), ("rumble", w(1) + .8, 5), ("whoosh", w(2), 5), ("rumble", w(2, 1), 4), ("whoosh", w(3), 4), ("rumble", w(4), 2), ("boom", w(4, -1), 4), ("wind", w(5), -5), ("whoosh", w(6), 6), ("dig", e(6), 1),
             ("tick", w(7, 2), -6), ("thud", w(7, -1), 2)])


def j09(T):
    """The quiet scene. A clock, some wind, and the sea."""
    w, e = T.w, T.we
    return ([("cut", 0, w(7) + .2), ("muffle", w(7) + .2, T.dur)],
            [("wind", .1, -7), ("tick", w(0), -9), ("fizz", w(1) - .1, -7), ("dig", w(2), -10), ("wind", w(3), -8), ("wind", w(4) + .4, -10), ("splash", e(4) + .9, -13), ("ding", e(4) + 1.2, -15), ("ding", e(4) + 2.0, -16), ("ding", e(4) + 2.9, -16), ("wind", w(6), -11), ("splash", w(7), -15), ("wind", w(8), -11)])


def j10(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(4), e(4)), ("lift", w(7), e(7)), ("cut", w(8) - .1, T.dur)],
            [("dig", .2, -6), ("wind", w(1), -5), ("sting", w(1, -1), -3), ("boing", w(2), -4), ("whoosh", w(3), 4), ("splash", w(3, 3), -7), ("groan", w(4), -5), ("groan", w(4) + .7, -5), ("bubble", w(5), -4), ("ding", w(5, 2), -8), ("tick", w(6), -4), ("ding", w(7), -5), ("harp", w(7, 2), -5), ("whoosh", w(7, -1), 4), ("ding", w(8), -6), ("boing", w(8, 2), -4)])


def j11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("muffle", w(3), e(3)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7) - .1), ("cut", w(8) - .1, w(9) - .1), ("lift", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("whoosh", .1, 5), ("whoosh", w(0, 4), 5), ("ding", e(0) - .1, -3), ("thud", w(1, 1), -2), ("tick", w(2), -5), ("boing", w(2, 1), -6), ("wind", w(3), -4), ("pop", w(4), 1), ("wind", w(5), -6), ("harp", w(5, 2), -8), ("clang", w(6), -10), ("groan", w(6) + .2, -8), ("wind", w(7), -5), ("boom", w(7, -1), -9), ("baa", w(8, 1), 0),
             ("pour", w(9), 0), ("baa", w(9, 2), -4), ("baa", e(9), -6), ("splash", w(9, 1), -4), ("pop", w(10), 0), ("pop", w(10) + .42, 0), ("pop", w(10) + .84, 0), ("pop", w(10) + 1.26, 0), ("pop", w(10) + 1.68, 0)])


def j12(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6) - .1), ("lift", w(6), e(6)), ("cut", w(9) - .1, e(9) + .9), ("lift", e(9) + .9, T.dur)],
            [("wind", .1, -6), ("sting", w(0, 2), -9), ("tick", w(1), -3), ("neigh", w(1) + .3, -8), ("groan", w(2), -4), ("stamp", w(2, 2), -5), ("boing", w(3), -3), ("boing", w(3) + .6, -3), ("boing", w(3) + 1.2, -3), ("clang", w(4), -2), ("clang", w(4) + .72, -2), ("clang", w(4) + 1.44, -2), ("clang", w(4) + 2.16, -3), ("tick", w(5), -3), ("whoosh", w(6) - .1, 6), ("ding", w(6), 0),
             ("ding", w(6) + .25, 0), ("scream", w(6) + .3, -8), ("dig", w(7), -5), ("groan", w(7) + .5, -6), ("dig", w(8), -6), ("dig", e(8) - .3, -4), ("tick", w(9), -4), ("neigh", e(9) + .35, 2), ("ding", e(9) + 1.3, 0), ("ding", e(9) + 1.55, 0), ("dig", e(9) + 1.7, -4), ("neigh", e(9) + 2.3, -7)])


def j13(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("cut", w(3) - .1, e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7) - .1), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9) - .1), ("muffle", w(9), e(9)), ("lift", w(10, -1), T.dur)],
            [("stamp", .1, -5), ("tick", w(0, 2), -4), ("boing", w(1), -6), ("laugh", w(2), -9), ("wind", w(3), -9), ("snore", w(3, 2), -9), ("ding", w(4), -4), ("ding", w(4) + .4, -5), ("harp", w(4, 3), -8), ("whoosh", w(5), 1), ("tick", w(5, 1), -3), ("tick", w(5, 2), -3), ("tick", w(5, 3), -3), ("sting", w(5, -1), -4), ("thud", w(6), -3), ("wind", w(6) + .4, -7),
             ("dig", w(7), -5), ("dig", w(7) + .5, -5), ("ding", w(7, -1), -4), ("bubble", w(8), -7), ("dig", w(9), 0), ("rumble", w(9, 1), -9), ("snore", w(9, -2), -4), ("groan", w(10) - .1, -3), ("harp", w(10), -7), ("ding", w(10, -1), -4)])


def j14(T):
    """First the fright, then the friend."""
    w, e = T.w, T.we
    return ([("cut", 0, w(0)), ("lift", w(0), e(0)), ("cut", w(1) - .1, w(1, 3)), ("cut", w(3) - .1, w(5) - .1), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(9) - .1), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(14) + .3), ("lift", w(14, 4), e(14)), ("cut", w(16) - .1, T.dur)],
            [("air", .45, 2), ("fizz", .6, -4), ("thunder", 1.12, 6), ("scream", 1.45, -2), ("dig", w(0), -4), ("stamp", w(0) + .4, -4), ("stamp", w(0) + .8, -4), ("thunder", w(1, -1), 0), ("fizz", w(1, 1), -5), ("tick", w(2), -5), ("ding", w(2) + .4, -5), ("quill", w(3), 0), ("quill", e(3) - .4, 0), ("quill", w(4), -1), ("whoosh", w(5), 3), ("groan", w(5, 1), -4),
             ("scream", w(5, -1), -10), ("tick", w(6), -4), ("riser", w(7) - .5, -2), ("thunder", w(7), 7), ("boom", w(7), 1), ("thunder", w(8), -5), ("pour", w(9, 5), -5), ("quill", w(9, 3), -4), ("groan", e(10) + .5, -7), ("clock", e(10) + 1.0, -5), ("wind", w(11), -13), ("ding", w(13) + .5, -10), ("harp", w(13), -11), ("harp", w(14, 4), -6), ("clang", w(15), -9),
             ("boing", w(15, 2), -5), ("thunder", w(16), 1), ("thunder", w(16, -1), 5), ("scream", e(16) - .15, 1)])


def j15(T):
    """Summer has birds in it. Then the wire writes."""
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3) - .1), ("lift", w(5), e(6)), ("muffle", w(7), e(7) - .2), ("cut", e(7) - .2, T.dur)],
            [("tick", .2, -5), ("splash", .5, -11), ("birdsong", w(1), -5), ("splash", w(1, 1), -7), ("clang", w(2), -7), ("clang", w(2) + .5, -7), ("tick", w(3), -5), ("ding", w(3, 3), -8), ("ding", w(3, 5), -7), ("whoosh", w(4), 2), ("snore", w(4) - .2, -7), ("rumble", w(4, 2), -3), ("pop", w(5, 1), 2), ("harp", w(5, 1) + .1, -3), ("birdsong", w(5, 2), -4),
             ("birdsong", w(6), -5), ("tick", w(6, 3), -4), ("tick", w(6, 3) + .3, -4), ("quill", w(7, -1), -5), ("morse", e(7) + .55, 6), ("morse", w(8) + .3, -4), ("fizz", w(9, 1), -2), ("sting", w(9, -1), -2), ("aurora", w(10) - .3, 5), ("rumble", w(10), -6), ("aurora", w(11) - .3, 2), ("riser", w(11, 1), -2), ("boom", w(11, 2), 3), ("rumble", w(11, 2) + .1, 3), ("aurora", e(11) - .8, 4)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "j" and k[1:].isdigit()}
