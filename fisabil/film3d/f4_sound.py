"""Story sounds of film 4, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

The voices of the animals are made here: the judge coos three notes, and in scene 14 the hen answers with the same three notes, two octaves higher."""
import numpy as np
import sfx as FX

SR = FX.SR


def _notes(f0, notes, harm, warble=0., lp=2500, breath=0.):
    """notes = (ratio, length, loudness): every note swells and leans a little; between them a soft gap."""
    out, ph = [], 0.
    for r, d, g in notes:
        t = np.arange(int(d * SR)) / SR
        u = t / d
        f = f0 * r * (1 + .05 * np.sin(np.pi * u) - .05 * u) * (1 + warble * np.sin(2 * np.pi * 17 * t))
        p = 2 * np.pi * np.cumsum(f) / SR + ph
        x = sum(a * np.sin(k * p) for k, a in harm)
        if breath:
            x = x + breath * FX._lp(np.random.default_rng(int(d * 1e4)).standard_normal(len(t)), 900)
        out += [x * np.sin(np.pi * u) ** .55 * g, np.zeros(int(.045 * SR))]
    return FX._norm(FX._lp(np.concatenate(out), lp))


TUNE = ((1., .30, .7), (1.26, .62, 1.), (1.06, .46, .8))


def coo():
    """Six tonnes of dove."""
    return _notes(118, TUNE, ((1, 1.), (2, .75), (3, .30), (4, .12)), .012, 1400, .25)


def coo1():
    """One low, soft note."""
    return _notes(104, ((1.12, 1.25, 1.),), ((1, 1.), (2, .70), (3, .25)), .010, 1100, .25)


def coohen():
    """The same three notes from a very small grandchild."""
    return _notes(472, TUNE, ((1, 1.), (2, .55), (3, .45), (4, .30), (5, .15)), .035, 5000, .12)


def coodove():
    return _notes(430, TUNE, ((1, 1.), (2, .22), (3, .06)), .020, 2200, .15)


def cluck():
    """buk, buk, bu-KAW"""
    r = []
    for f, d, g, up in ((560, .07, .6, .0), (590, .07, .7, .0), (540, .06, .6, .0), (620, .30, 1., .55)):
        t = np.arange(int(d * SR)) / SR
        u = t / d
        q = f * (1 + up * np.sin(np.pi * np.minimum(1, u * 1.4)) - .12 * u)
        p = 2 * np.pi * np.cumsum(q) / SR
        x = np.tanh(1.6 * sum(np.sin(k * p) / k ** .7 for k in range(1, 9)))
        r += [x * np.minimum(1, t / .006) * (1 - u) ** .7 * g, np.zeros(int((.10 if d < .2 else .02) * SR))]
    return FX._norm(FX._bp(np.concatenate(r), 420, 5200))


def buk():
    c = cluck()
    return FX._norm(c[:int(.16 * SR)])


def scream():
    """Two small people at once."""
    t = np.arange(int(1.05 * SR)) / SR
    x = 0
    for f, v, k in ((620, 6.5, 0.), (880, 8., 1.3)):
        q = f * (1 + .22 * np.minimum(1, t / .16)) * (1 + .030 * np.sin(2 * np.pi * v * t + k))
        p = 2 * np.pi * np.cumsum(q) / SR
        x = x + sum(np.sin(n * p) / n for n in range(1, 8))
    e = np.minimum(1, t / .03) * np.clip((1.05 - t) / .2, 0, 1)
    return FX._norm(FX._bp(np.tanh(x), 500, 4500) * e)


def clap():
    """Two rocks that mean well."""
    return FX._norm(FX.dig()[:int(.12 * SR)] + .8 * FX.thud()[:int(.12 * SR)])


def wiper():
    a = FX.air()[:int(.34 * SR)]
    return FX._norm(FX._bp(a * np.sin(np.linspace(0, np.pi, len(a))), 300, 2600))


FX.FX.update(coo=coo, coo1=coo1, coohen=coohen, coodove=coodove, cluck=cluck, buk=buk, scream=scream, clap=clap, wiper=wiper)


def i01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .2), ("muffle", w(1) - .2, e(2)), ("lift", w(3), e(3)), ("cut", w(7, -1) - .1, w(8, 1)), ("muffle", w(9), e(9)), ("lift", w(15), e(15)), ("cut", w(16) - .1, w(16, 1)), ("cut", w(17) - .1, T.dur)],
            [("air", .1, -4), ("groan", .3, -8), ("tick", w(1), -5), ("groan", w(2) + .2, -6), ("stamp", w(3), -2), ("boom", w(3, 1), -2), ("clang", w(4), -9), ("boing", w(6), -6), ("riser", w(7) - .4, -6), ("scream", e(7) + .05, 0), ("coo", e(7) + .95, 4), ("tick", w(8, 1), -4), ("pop", w(9), -5),
             ("coodove", w(10), -3), ("coo", w(11) + .1, -5), ("stamp", w(11, 1), 0), ("rumble", w(11, 1) + .1, -4), ("pop", w(12), -4), ("dig", w(13), -8), ("sting", w(13, 1), -7), ("stamp", w(15), -5), ("stamp", w(15) + .5, -4), ("boing", w(16, 1), -5), ("tick", w(17), -4), ("coo1", e(17) + .1, -4)])


def i02(T):
    w, e = T.w, T.we
    return ([("lift", w(1), e(1)), ("cut", w(2) - .1, w(3) - .1), ("muffle", w(4), e(4)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(9), e(9)), ("cut", w(10) - .1, w(11) - .2), ("cut", w(13) - .05, T.dur)],
            [("dig", .3, -6), ("air", w(1), -2), ("groan", w(1) + .4, -9), ("whoosh", w(2), 2), ("ding", w(3, 1), -8), ("tick", w(4), -4), ("tick", w(4) + .5, -4), ("tick", w(6), -2), ("tick", w(6) + .4, -2), ("dig", w(7), 0), ("rumble", w(7, 1), -5), ("clang", w(8), -6), ("clang", w(8) + .5, -7),
             ("pop", w(9), -3), ("pop", w(9) + .35, -3), ("pop", w(9) + .7, -3), ("pop", w(9) + 1.05, -3), ("thud", e(10) - .1, -4), ("groan", e(10) + .5, 0), ("groan", e(10) + 1.4, 1), ("boing", e(10) + 2.2, -6), ("tick", w(12), -3), ("riser", w(13) - .3, -6), ("sting", w(14), -4)])


def i03(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .1), ("lift", w(0), e(0)), ("cut", w(1) - .1, w(1, 1) + .1), ("cut", w(3) - .1, e(3)), ("muffle", w(4), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8) - .1), ("lift", w(10), e(10)), ("cut", w(12) - .15, T.dur)],
            [("groan", .1, 0), ("clang", .5, -6), ("boom", w(0, 1), -2), ("groan", w(1, 1), -4), ("splash", w(2), -4), ("stamp", e(2) + .3, -1), ("clang", e(2) + .35, -8), ("stamp", e(2) + .75, 0), ("groan", w(3) + .2, -1), ("fizz", w(4), -3), ("fizz", w(5), -2), ("pop", w(5, 1), -3), ("sting", w(6, 1), -7),
             ("tick", w(7), -3), ("whoosh", w(8), 3), ("boing", w(8, 1), -4), ("dig", w(9), -7), ("coo1", w(10), -8), ("ding", w(10, 2), -5), ("pop", w(11), -5), ("fizz", w(12) - .15, 3), ("boing", w(12) + .3, -3)])


def i04(T):
    w, e = T.w, T.we
    return ([("lift", w(0), w(0, 2)), ("cut", w(1) - .1, e(1)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(6) - .1, w(7) - .1), ("cut", w(8) - .1, w(9) - .2), ("cut", w(11) - .1, T.dur)],
            [("whoosh", w(0), 0), ("boom", w(0, 3), -4), ("rumble", w(0, 4), -3), ("groan", w(1), -7), ("stamp", w(2), -3), ("stamp", w(2, 1), -2), ("stamp", w(2, 2), -1), ("fizz", w(4), -2), ("air", w(4, 2), 0), ("tick", w(5), -4), ("pop", w(6), 0), ("pop", w(6) + .4, 0), ("bubble", w(7), -2), ("splash", w(7, 1), -5),
             ("air", w(8, 1), 3), ("rumble", w(8), -6), ("sting", e(8) + .15, 0), ("coo1", e(8) + 1.3, 3), ("groan", w(9), -4), ("riser", w(10), -8), ("boing", w(11), -2)])


def i05(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4) - .1), ("lift", w(4), e(4)), ("muffle", w(6), e(6)), ("lift", w(8), e(8) + 2.0), ("cut", w(9) - .1, w(10)), ("cut", w(11) - .1, T.dur)],
            [("boom", w(0) - .1, 0), ("sting", w(0) + .05, -4), ("tick", w(1), -4), ("ding", w(2, 3), -9), ("tick", w(4), -4), ("fizz", w(5), -3), ("thud", w(5, 2), -2), ("thud", w(5, 2) + .4, -2), ("boom", w(5, -1), -5), ("whoosh", w(6), 1), ("splash", w(7), -8), ("pop", w(7, 1), -4), ("pop", w(7, 1) + .3, -4),
             ("splash", w(8), -6), ("ding", w(8, 3), -5), ("laugh", e(8) + .15, 0), ("coo", e(8) + .3, 0), ("clap", e(8) + 1.4, 4), ("clap", e(8) + 1.75, 4), ("clap", e(8) + 2.1, 4), ("dig", w(9), -6), ("coins", w(10), -2), ("ding", w(10) + .2, -3), ("riser", w(11), -5), ("rumble", w(11, 2), -2)])


def i06(T):
    w, e = T.w, T.we
    return ([("cut", 0, .5), ("lift", w(0), e(0)), ("muffle", w(2), w(2, 3)), ("cut", w(2, 3) - .1, w(3)), ("lift", w(4), e(4)), ("cut", w(6, 1) - .1, w(8) - .1), ("muffle", w(8), e(8)), ("cut", w(11) - .1, T.dur)],
            [("whoosh", .2, 4), ("ding", w(0, 1), -7), ("tick", w(1), -4), ("dig", w(1, 1), -6), ("clang", w(2, 1), -11), ("air", w(2, 4), 0), ("pop", w(4), -2), ("pop", w(4, 2), -2), ("pop", w(4, 4), -2), ("whoosh", w(5), 2), ("ding", w(6), -8), ("dig", w(6, 1), -2), ("sting", w(7), -2), ("ding", w(8), -7),
             ("ding", w(8) + .3, -8), ("ding", w(8, 2), -7), ("coins", w(8, 2) + .2, -7), ("dig", w(9), -3), ("tick", w(10), -4), ("whoosh", w(11, 2), 5), ("thud", w(11, -1), 1), ("ding", e(11) + .05, -6), ("groan", e(11) + .5, -4), ("groan", e(11) + 1.0, -5), ("riser", w(12) - .2, -7), ("coo1", w(12, -1), -6)])


def i07(T):
    w, e = T.w, T.we
    return ([("lift", w(0), e(0)), ("cut", w(1) - .1, w(1, 1)), ("cut", w(2) - .1, w(3) - .1), ("cut", w(6) - .1, w(7, 1) - .1), ("muffle", w(7, 1), e(8)), ("cut", w(9) - .1, w(10) - .1), ("cut", w(11) - .1, w(12) - .1), ("lift", w(12), e(12)), ("cut", w(13) - .1, T.dur)],
            [("sting", w(0), -8), ("splash", w(1), -2), ("bubble", w(2), -2), ("splash", w(2, 3), -2), ("rumble", w(2, 3), -3), ("tick", w(3), -3), ("dig", w(4, 2), -5), ("ding", w(4, 4), -8), ("ding", w(4, 4) + .3, -8), ("ding", w(4, 4) + .6, -8), ("pop", w(5), -2), ("dig", w(6), -6), ("dig", w(7) - .1, -5),
             ("ding", w(7, 1), -5), ("air", w(8), 0), ("dig", w(9), -5), ("pop", w(9, 1), -2), ("ding", w(10, 2), -8), ("ding", w(10, 2) + .15, -9), ("ding", w(11), -3), ("fizz", w(12), -3), ("coins", w(12, 1), -5), ("coins", w(12, 3), -6), ("tick", w(13), -2), ("tick", w(13) + .3, -2), ("coins", w(13, 1), -5)])


def i08(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .1), ("cut", w(2) - .1, w(3)), ("lift", w(4), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(9) - .1, w(10, 1)), ("cut", w(11) - .1, T.dur)],
            [("thud", .10, 0), ("thud", .35, 0), ("thud", .60, 0), ("whoosh", w(0), 2), ("ding", w(1), -8), ("whoosh", w(2) - .1, 5), ("boom", w(2, 1), -2), ("boing", w(3), -6), ("stamp", w(4, 1), -1), ("sting", w(4, 2), -6), ("coins", w(5), -4), ("rumble", w(6), -4), ("whoosh", w(6, 2), 2), ("ding", w(7), -5),
             ("ding", w(7) + .25, -4), ("whoosh", w(8), 6), ("air", w(8) + .1, 4), ("tick", w(8, 1), 0), ("tick", w(8, 2), 0), ("tick", w(8, -1), 0), ("dig", w(9), -3), ("dig", w(9, 1), -3), ("pop", w(10), -4), ("riser", w(11) - .2, -1), ("air", w(11), 4), ("rumble", w(11, 1), 2)])


def i09(T):
    """The heart of the film: hardly any music. The first long silence belongs to the light."""
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .2), ("muffle", w(1) - .2, w(1, 5) - .1), ("cut", w(1, 5) - .1, w(3) - .1), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(9) + .1), ("muffle", w(9) + .1, T.dur)],
            [("air", .1, -5), ("riser", .5, -4), ("whoosh", 1.2, 6), ("boom", w(0) - .1, 6), ("rumble", w(0) + .3, 4), ("rumble", e(0) + .3, 3), ("boom", e(0) + .5, 2), ("coo1", e(0) + 1.0, -3), ("rumble", w(1), 0), ("splash", w(1, 5), 3), ("air", w(1, 5), 5), ("splash", w(2, 3), 1), ("whoosh", w(3), 2), ("splash", w(3, 3), -2),
             ("dig", w(4), -5), ("fizz", w(4) + .2, -3), ("bubble", w(5), -1), ("boom", w(5, 1), -4), ("tick", w(6), -5), ("tick", w(7), -4), ("boing", w(8), -2), ("rumble", w(9), -5), ("air", w(9, 2), -2), ("sting", w(9, -1), -9)])


def i10(T):
    w, e = T.w, T.we
    return ([("cut", w(0) - .2, w(1) - .1), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3) - .1), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5) - .1), ("muffle", w(5), e(6)), ("cut", w(7) - .1, w(7, 1)), ("cut", w(9) - .1, T.dur)],
            [("dig", .2, -7), ("ding", w(1), -9), ("whoosh", w(1, 1), 4), ("boom", w(2, 1), -5), ("air", w(3), 1), ("rumble", w(3, 2), -4), ("boing", w(4, 1), -6), ("groan", w(5), -6), ("tick", w(5, 3), -3), ("tick", w(5, 3) + .3, -3), ("tick", w(5, 3) + .6, -3), ("air", w(6), 2), ("ding", w(6, 3), -8), ("whoosh", w(7), 1), ("thud", w(7, 2), 1),
             ("thud", w(7, -1), 1), ("whoosh", w(8), 1), ("thud", w(8, 2), 2), ("thud", w(8, -1), 2), ("groan", w(9), -5), ("boom", e(9) + .2, 0), ("coo1", e(9) + .5, 0), ("tick", w(10), -4), ("air", w(10) + .3, -2), ("pop", w(11), -3)])


def i11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3) - .1), ("lift", w(3), e(3)), ("cut", w(4, 2) - .1, w(5) - .1), ("cut", w(5, 2), w(6) - .1), ("muffle", w(7), e(7)), ("cut", w(8) - .1, T.dur)],
            [("dig", .2, -1), ("dig", w(0), -2), ("splash", .6, -9), ("whoosh", w(1), 2), ("splash", w(1, 2), -6), ("ding", w(2, 2), -4), ("ding", w(2, 2) + .25, -5), ("ding", w(2, 2) + .5, -4), ("clang", w(3), -6), ("pump", w(3, 1), -4), ("dig", w(4), 0), ("rumble", w(4), -4), ("clang", w(4, 3), 1), ("dig", w(5), -4),
             ("fizz", w(5, 3), 0), ("air", w(5, 3), 1), ("clang", w(6), -7), ("air", w(7), 0), ("ding", w(7, 2), -9), ("tick", w(8), -4), ("clang", w(9, 1), -7), ("ding", w(9, 1), -6), ("tick", e(9) + .5, -3), ("tick", e(9) + 1.0, -3), ("groan", e(9) + 1.35, -2), ("sting", w(10), 0), ("boing", w(10, 1), 0)])


def i12(T):
    w, e = T.w, T.we
    return ([("lift", 0, w(0) - .1), ("cut", w(1) - .1, w(2) - .1), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(4, 1)), ("cut", w(5, 2) - .2, w(6) - .1), ("lift", w(6), e(6)), ("cut", w(7) - .1, T.dur)],
            [("ding", .2, -6), ("ding", .5, -7), ("whoosh", e(0) - .65, 4), ("thud", e(0) - .3, 0), ("boing", w(1), -6), ("rumble", w(2), -5), ("bubble", w(2, 4), -2), ("fizz", w(2, -1), -2), ("whoosh", w(3), 1), ("tick", w(3) + .3, -3), ("tick", w(3) + .6, -3), ("tick", w(3) + .9, -3), ("groan", w(4), -9), ("ding", w(4, 1), -7),
             ("whoosh", w(5), 3), ("riser", w(5), -7), ("pop", w(5, 3), 4), ("boom", w(5, 3), -5), ("ding", w(6), -4), ("ding", w(6) + .3, -4), ("stamp", w(6, 1), -7), ("tick", w(7), -5), ("tick", w(8), -3), ("air", w(8, 1), -1), ("tick", e(8) + .2, -5)])


def i13(T):
    """The party, then the quietest minute of the film: one coo in the dark."""
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(2)), ("cut", e(2) + .1, w(7) - .1), ("muffle", w(7) - .1, T.dur)],
            [("coins", .2, -2), ("ding", .3, -2), ("sting", w(0), -9), ("clang", w(1), -2), ("clang", w(1) + .3, -4), ("coins", w(1, 1), -4), ("boom", e(1) + .15, 0), ("coins", e(1) + .3, 1), ("pop", e(1) + .5, 2), ("pop", e(1) + .75, 2), ("pop", e(1) + 1.05, 2), ("laugh", e(1) + .5, -3), ("fizz", w(2) - .1, 0), ("pop", w(2, 1), -3),
             ("air", e(2) + .4, -4), ("ding", e(2) + 1.6, -9), ("air", w(4), -6), ("coo1", e(5) + .45, 3), ("air", w(6), -6), ("coo1", e(7) + .1, -6)])


def i14(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("cut", w(1) - .1, w(2) - .05), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4) - .1), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7) - .1), ("lift", w(8), e(8)), ("muffle", w(9), w(9, -2) - .1), ("lift", w(9, -2), e(9)), ("cut", w(10, 2) - .1, w(12)), ("muffle", w(12), T.dur)],
            [("dig", .1, -5), ("dig", .5, -5), ("cluck", w(0) + .15, 1), ("buk", e(0) + .1, -2), ("buk", w(1) - .2, -2), ("buk", e(1) + .05, 0), ("coins", w(2), -6), ("cluck", w(2, 1), -5), ("tick", w(3), -5), ("tick", w(4), -2), ("tick", w(4) + .3, -2), ("stamp", w(4, 2), 0), ("ding", w(5), -7), ("pop", w(5, 1), 3), ("fizz", w(5, 1) + .05, -3), ("cluck", w(5, 1) + .35, -3),
             ("boom", w(6), -2), ("groan", w(6) + .3, 1), ("bubble", w(7), -3), ("splash", w(7, 1), -5), ("coo1", w(8), -5), ("boing", w(8, 1), -7), ("air", w(9), -2), ("tick", w(9, 5), -3), ("tick", w(9, 5) + .3, -3), ("ding", w(9, -1), -5), ("sting", w(10, 1), -6), ("buk", e(10) + .05, 2), ("buk", e(11) - .1, 0),
             ("coo", e(11) + .18, 3), ("coohen", e(11) + 1.0 + .62, 1), ("coo", w(12, 1), -6), ("coohen", w(12, 1) + 1.1, -8)])


def i15(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .05), ("lift", w(0, 2), e(0)), ("cut", w(1) - .1, w(1, 3) - .1), ("lift", w(2), e(2)), ("cut", e(2) + .1, w(3) - .1), ("muffle", w(3), e(3)), ("cut", w(5) - .1, w(6) - .1), ("muffle", w(6), w(6, 3) - .2), ("cut", w(6, 3) - .2, T.dur)],
            [("buk", .25, 0), ("boom", .62, 2), ("thud", .62, 5), ("cluck", w(0) - .1, -8), ("coins", w(0, 1), -4), ("coo", w(0, 3), -5), ("buk", w(0, 4), -6), ("coodove", w(1, 3) + .3, -3), ("pop", w(1, 3) + .2, -4), ("pump", w(2), -3), ("whoosh", w(2) + .2, 4), ("coo1", w(2, 1), -5), ("air", e(2) + .1, 2), ("wiper", e(2) + .15, 6),
             ("wiper", e(2) + .75, 6), ("wiper", e(2) + 1.35, 6), ("tick", w(3), -4), ("air", w(4), -2), ("ding", w(4, -1), -8), ("air", w(5), 1), ("ding", w(5, -1), -7), ("rumble", w(6), -5), ("air", w(6), 3), ("riser", w(6, 1), -7), ("sting", w(6, -1), -1), ("boom", w(6, -1), 0)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "i" and k[1:].isdigit()}
