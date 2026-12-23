"""Story sounds of film 17, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A hospital comedy on the ice: a siren that sings out of tune, one heavy drop, a stethoscope that hears nothing, a radar call and its echo, a hot needle that eats ice, a crackling plaster, a mouth that gurgles and spits, a ball that yawns, a microscope like a church organ, a million trees.
The rest comes from films 5 to 16."""
import numpy as np
import sfx as FX
import f16_sound                                                   # registers the sounds of films 5 to 16 as well

SR = FX.SR
R = np.random.default_rng(17000)
_env = f16_sound._env


def _noise(n, a, b):
    return FX._norm(FX._bp(R.standard_normal(n), a, b))


def wail():
    """An ambulance horn that cannot hold its note: two tones, both a little wrong, coming nearer."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    f = np.where((t * 1.25) % 1 < .5, 466, 349) * (1 + .025 * np.sin(2 * np.pi * 5.3 * t) + .03 * np.sin(2 * np.pi * .8 * t))
    f = np.convolve(f, np.ones(900) / 900, "same")
    p = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(p) + .55 * np.sin(2 * p) + .4 * np.sin(3 * p) + .2 * np.sin(5 * p)
    return FX._norm(np.tanh(x) * np.interp(t, (0, 2.6, 3.4), (.25, 1, .7))) * _env(n, .05, .4)


def onedrop():
    """One heavy drop on ice in a great silence, with a long clear tail."""
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    p = 2 * np.pi * np.cumsum(420 + 900 * np.exp(-t * 26)) / SR
    x = np.sin(p) * np.exp(-t * 16) + .25 * np.sin(2 * np.pi * 1870 * t) * np.exp(-t * 6)
    y = x.copy()
    for d, a in ((.19, .28), (.43, .15), (.74, .07)):
        k = int(d * SR)
        y[k:] += a * x[:-k]
    return FX._norm(y) * _env(n, .002, .3)


def tape():
    """A sticking plaster comes off: a long dry rip that gets faster."""
    n = int(1.0 * SR)
    t = np.arange(n) / SR
    ph = np.cumsum(60 + 240 * t ** 1.6) / SR
    x = _noise(n, 900, 7000) * (np.exp(-(ph % 1) * 5) + .15) * np.interp(t, (0, .1, .85, 1), (.3, .7, 1, 0))
    return FX._norm(x) * _env(n, .01, .06)


def hollow():
    """A stethoscope on something without a heart: breath, a tap on ice, nothing."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = .16 * _noise(n, 80, 420) * (.6 + .4 * np.sin(2 * np.pi * .5 * t))
    for s in (.25, .95):
        k = int(s * SR)
        u = t[: n - k]
        x[k:] += (np.sin(2 * np.pi * 640 * u) + .5 * np.sin(2 * np.pi * 1710 * u)) * np.exp(-u * 30)
    return FX._norm(x) * _env(n, .05, .5)


def echo():
    """A bat's cry made slow enough for us: chirp down, and the ice sends it back three times, each time softer and later."""
    n = int(2.8 * SR)
    m = int(.13 * SR)
    u = np.arange(m) / SR
    c = np.sin(2 * np.pi * np.cumsum(3400 * np.exp(-u * 7)) / SR) * np.sin(np.pi * u / .13)
    x = np.zeros(n)
    for s, a in ((0, 1), (.52, .42), (.94, .22), (1.5, .11)):
        k = int(s * SR)
        x[k:k + m] += a * c
    return FX._norm(x) * _env(n, .002, .5)


def hotneedle():
    """A hot copper head melts its way down: hiss, bubbles, a small patient motor."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = .5 * _noise(n, 2200, 8000) * (.6 + .4 * np.sin(2 * np.pi * 3.1 * t) ** 2) + .35 * np.sin(2 * np.pi * 120 * t + 2 * np.sin(2 * np.pi * 15 * t))
    s = .1
    while s < 3.0:
        k = int(s * SR)
        m = min(n - k, int(.07 * SR))
        u = np.arange(m) / SR
        x[k:k + m] += .6 * np.sin(2 * np.pi * (R.uniform(300, 700) + 3200 * u) * u) * np.exp(-u * 40)
        s += R.uniform(.07, .2)
    return FX._norm(x) * _env(n, .2, .5)


def gurgle():
    """A stomach as large as a mountain."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    f = 85 + 38 * np.sin(2 * np.pi * 1.7 * t) + 24 * np.sin(2 * np.pi * 5.1 * t + 1)
    p = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(p) + .6 * np.sin(2.02 * p) + .3 * np.sin(3 * p)) * (.35 + .65 * np.clip(np.sin(2 * np.pi * 6.3 * t + 2 * np.sin(2 * np.pi * 1.1 * t)), 0, 1))
    return FX._norm(np.tanh(1.6 * x)) * _env(n, .08, .3)


def spit():
    """A thin jet in a neat arc: psss, and a wet splat."""
    n = int(1.5 * SR)
    t = np.arange(n) / SR
    x = .5 * _noise(n, 1800, 9000) * np.interp(t, (0, .05, .62, .72, 1.5), (0, 1, .8, 0, 0))
    k = int(.62 * SR)
    u = t[: n - k]
    x[k:] += 1.2 * _noise(n - k, 120, 1800) * np.exp(-u * 13) + .9 * np.sin(2 * np.pi * (170 - 90 * u) * u) * np.exp(-u * 16)
    for s in (.95, 1.12, 1.24):
        j = int(s * SR)
        v = t[: n - j]
        x[j:] += .22 * np.sin(2 * np.pi * (700 + 900 * v) * v) * np.exp(-v * 45)
    return FX._norm(x) * _env(n, .01, .1)


def yawn():
    """A very lazy small ball."""
    n = int(2.0 * SR)
    t = np.arange(n) / SR
    f = np.interp(t, (0, .5, 1.1, 2.0), (210, 330, 300, 120))
    p = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 5 * t))) / SR
    o = np.interp(t, (0, .6, 1.3, 2), (.1, 1, .7, .1))
    x = np.sin(p) + (.2 + .7 * o) * np.sin(2 * p) + .5 * o * np.sin(3 * p) + .25 * o * np.sin(4 * p) + .12 * _noise(n, 500, 3000) * o
    return FX._norm(x) * _env(n, .15, .5)


def organ():
    """The microscope plays: one great chord with pedal, and a click of valves."""
    n = int(3.8 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((73.4, 1.), (146.8, .8), (220, .6), (293.7, .6), (349.2, .5), (440, .4), (587.3, .3)):
        for h, g in ((1, 1.), (2, .5), (3, .22), (4, .18)):
            x += a * g * np.sin(2 * np.pi * f * h * (1 + .0008 * h) * t + R.uniform(0, 6)) * np.clip((t - .02 * h) / .12, 0, 1)
    return FX._norm(x * (1 + .06 * np.sin(2 * np.pi * 6 * t))) * _env(n, .03, 1.1)


def monitor():
    """The pulse machine by the bed: beep, beep, and the paper runs."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    x = .05 * _noise(n, 1500, 5000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * t)))
    for s in (.1, .95, 1.8):
        k = int(s * SR)
        m = int(.13 * SR)
        u = np.arange(m) / SR
        x[k:k + m] += np.sin(2 * np.pi * 988 * u) * np.sin(np.pi * u / .13) ** .5
    return FX._norm(x) * _env(n, .01, .3)


def forestfall():
    """A wind like a wall, and a whole wood lies down: cracks in their hundreds, near and far, then dust."""
    n = int(5.0 * SR)
    t = np.arange(n) / SR
    x = .8 * _noise(n, 40, 500) * np.interp(t, (0, .25, 1.6, 5), (0, 1, .7, 0))
    for _ in range(170):
        s = .25 + 3.4 * R.random() ** 1.3
        k = int(s * SR)
        m = min(n - k, int(.16 * SR))
        u = np.arange(m) / SR
        q = R.normal(size=m)
        x[k:k + m] += R.uniform(.05, .5) * np.exp(-s * .35) * (q * np.exp(-u * R.uniform(35, 90)) + .8 * np.sin(2 * np.pi * R.uniform(70, 240) * u) * np.exp(-u * 24))
    return FX._norm(np.tanh(1.4 * FX._norm(x) * 2)) * _env(n, .02, 1.3)


def fireball():
    """Something draws a line over the sky: a roar that falls, silence, a thunder that comes too late."""
    n = int(5.2 * SR)
    t = np.arange(n) / SR
    a = np.interp(t, (0, 1.3, 1.5, 5.2), (.1, 1, 0, 0))
    f = np.interp(t, (0, 1.5, 5.2), (520, 160, 160))
    x = a * (.8 * _noise(n, 90, 1600) + .5 * np.sin(2 * np.pi * np.cumsum(f) / SR))
    k = int(1.85 * SR)
    u = t[: n - k]
    x[k:] += 1.5 * _noise(n - k, 28, 260) * np.exp(-u * 1.1) * (.7 + .3 * np.sin(2 * np.pi * 3.3 * u)) + 1.2 * np.sin(2 * np.pi * (52 - 7 * u) * u) * np.exp(-u * 1.5)
    return FX._norm(x) * _env(n, .1, 1.)


NEW = dict(wail=wail, onedrop=onedrop, tape=tape, hollow=hollow, echo=echo, hotneedle=hotneedle, gurgle=gurgle, spit=spit, yawn=yawn, organ=organ, monitor=monitor, forestfall=forestfall, fireball=fireball)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .6), ("lift", w(0) - .5, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", e(8) + .1, w(9)), ("lift", w(9), T.dur)],
            [("wind", 0, -11), ("onedrop", 1.05, 0), ("onedrop", 2.25, -2), ("wail", w(0) - 1.9, -9), ("whoosh", w(0, -1), -5), ("lonely", w(1), -8), ("splash", w(2), -6), ("squish", w(2, -1), -6), ("deephum", w(3), -7), ("boing", w(4, 1), -7), ("march", w(5), -7), ("twist", w(6), -7), ("ding", w(7, -1), -7), ("stamp", w(8, -1), -6), ("tape", e(8) + .3, -5), ("slide", e(8) + 1.0, -4), ("bubble", e(8) + 2.2, 0), ("sting", w(9, -1), -7)])


def s02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), T.dur)],
            [("clang", .1, -8), ("shears", w(0, 1), -5), ("clang", w(0, 3), -7), ("spoon", w(0, -1), -5), ("paper", w(1), -9), ("hollow", w(2), -1), ("gun", w(2, -1), -30), ("sting", w(2, -1), -7), ("icesing", w(3), -6), ("teeth", w(4), -6), ("boing", w(4, -1), -6), ("onedrop", w(5, -1), -2), ("ding", w(6, -1), -7), ("wind", w(7), -10), ("splash", w(7, -1), -7), ("rustle", w(8), -6), ("lidcreak", w(9), -4), ("paper", w(9, 2), -4)])


def s03(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), T.dur)],
            [("wind", 0, -7), ("clock", w(0, 1), -8), ("icepop", w(1), -4), ("teeth", w(1, -1), -7), ("quill", w(2), -4), ("sting", w(3), -5), ("onedrop", w(3, -1), -2), ("lonely", w(4), -8), ("groan", w(4, -1), -11), ("whoosh", w(5, -1), -4), ("creep", w(6), -7), ("ding", w(6, -1), -7), ("bubble", w(7, -1), -3), ("stamp", w(8, 2), -4), ("tick", w(8, -1), -7), ("deskbell", w(9), -5), ("boing", w(9, -1), -7)])


def s04(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .5), ("lift", w(0) - .4, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("cut", e(9) + .1, T.dur)],
            [("lullaby", .1, -9), ("swing", 1.3, -7), ("tinybell", 2.2, -5), ("boing", w(0), -7), ("sting", w(0, -1), -8), ("sniff", w(1, -1), -6), ("hammer", w(2, -1), -5), ("wind", w(3), -11), ("squish", w(3, -1), -6), ("cuffs", w(4), -3), ("pour", w(5), -5), ("glassrod", w(5, -1), -5), ("twist", w(6), -7), ("fizz", w(7, -1), -5), ("riser", w(8), -11), ("squish", w(8, -1), -3), ("tick", w(9), -6), ("lidcreak", e(9) + .3, -2), ("snap", e(9) + 1.3, -8), ("sting", w(10, -1), -7)])


def s05(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), T.dur)],
            [("lidcreak", .3, -5), ("fizz", w(0, -1), -5), ("alarm", w(1), -13), ("scream", w(1, -1), -13), ("pour", w(2), -5), ("bubble", w(2, -1), -3), ("lidcreak", w(3), -4), ("pour", w(4), -8), ("glassrod", w(4, 5), -6), ("fizz", w(4, -1), -6), ("rumble", w(5), -8), ("harp", w(5, -1), -6), ("heart", w(6), -4), ("clang", w(7), -8), ("clang", w(7, 2), -8), ("cheer", w(7, -1), -10), ("creep", w(8), -6), ("jawsaw", w(9), -8), ("camera", w(10, -1), -3)])


def s06(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), w(2, -2)), ("cut", w(2, -2), w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("wind", 0, -11), ("rumble", w(0, -1), -8), ("echo", w(1), -3), ("flump", w(1, -1), -7), ("trumpet", w(2), -11), ("rumble", e(2) + .4, -5), ("flump", e(2) + 1.3, -2), ("echo", w(3, 3), -6), ("ding", w(3, -1), -7), ("drag", w(4), -6), ("march", w(5), -7), ("tinybell", w(5, -1), -4), ("clock", w(6), -6), ("harp", w(7), -6), ("boing", w(8, -1), -6), ("tuning", w(9), -12), ("aurora", w(9, -1), -6), ("sting", w(10, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0) - .3), ("lift", w(0) - .2, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("slide", .1, -2), ("whoosh", 1.2, -4), ("splash", 2.3, 0), ("splash", w(0, -1), -7), ("waves", w(1), -10), ("ding", w(1, -1), -7), ("icesing", w(2), -7), ("onedrop", w(3), -3), ("slurp", w(4), -6), ("whalesong", w(4, -1), -7), ("pour", w(5), -7), ("seedroll", w(5, -1), -6), ("boing", w(6, -1), -7), ("icepop", w(7), -4), ("sizzle", w(7, -1), -7), ("sting", w(8, -1), -6), ("harp", w(9, -1), -7), ("till", w(10, -1), -7), ("coins", w(10, -1), -9), ("icesing", w(11), -8), ("waves", w(11, -1), -8)])


def s08(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", e(1) + .1, w(2)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("tinybell", w(0, -1), -7), ("creep", w(1), -7), ("clang", e(1) + .4, -2), ("sting", e(1) + .9, -4), ("thud", e(1) + 1.7, -2), ("boing", w(2, -1), -8), ("cricket", w(3, -1), -9), ("hotneedle", w(4, 2), -5), ("whoosh", w(5, -1), -8), ("clock", w(6), -5), ("horn", w(7), -11), ("tick", w(7, -1), -6), ("wash", w(8), -6), ("bubble", w(8, -1), -5), ("sneeze", w(9, -1), -8), ("doorknock", w(10, -1), -7), ("deephum", w(11), -5), ("heart", w(11, -1), -4), ("icepop", e(11) + .3, -1), ("gurgle", e(11) + 1.0, -2)])


def s09(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("deephum", .1, -3), ("onedrop", w(0), -4), ("groan", w(0, 3), -8), ("lidcreak", w(1), -5), ("waves", w(2), -5), ("gull", w(2, 1), -12), ("boing", w(3, -1), -7), ("rumble", w(4), -5), ("slam" if "slam" in FX.FX else "thud", w(4, -1), -1), ("paper", w(5), -5), ("clock", w(6), -5), ("rewind", w(6, 2), -8), ("lullaby", w(7), -10), ("deephum", w(8), -4), ("lonely", w(9), -4), ("sting", w(10, -1), -7), ("snap", e(10) + .5, -5), ("snap", e(10) + 1.3, -6), ("tinybell", e(10) + 1.9, -4), ("aurora", e(10) + 2.2, -5)])


def s10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("swarm", .1, -13), ("doorknock", w(0, -1), -5), ("shrink", w(1), -5), ("bubble", w(1, -1), -4), ("deskbell", w(2), -4), ("deskbell", w(2, -1), -5), ("march", w(3), -5), ("cheer", w(3, -1), -10), ("deephum", w(4), -6), ("waves", w(5), -5), ("lidcreak", w(5, 5), -5), ("thud", w(5, -1), -2), ("hammer", w(6, 1), -8), ("snore", w(6, -1), -6), ("birdsong", w(7), -9), ("rustle", w(7, -1), -6), ("trumpet", w(8), -11), ("cricket", w(9), -7), ("cheer", w(10), -8), ("tinybell", w(10, -1), -5)])


def s11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", e(8) + .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("spoon", .1, -5), ("deskbell", w(0, -1), -5), ("lidcreak", w(1), -5), ("sneeze", w(1, -1), -9), ("squish", w(2, 3), -4), ("boing", w(2, -1), -7), ("sniff", w(3, -1), -2), ("suck", w(4, -1), -6), ("slurp", w(5), -4), ("munch", w(5, -1), -7), ("sting", w(6, -1), -5), ("march", w(7), -7), ("ding", w(7, -1), -7), ("alarm", w(8), -14), ("clang", w(8, -1), -6), ("sniff", e(8) + .4, 1), ("whoosh", e(8) + 1.2, -3), ("sizzle", w(9), -7), ("pour", w(9, -1), -6), ("onedrop", w(10, -1), -2), ("blower", w(11), -6), ("lonely", w(11, -1), -5)])


def s12(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0)), ("lift", w(0), e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(11)), ("lift", w(11), T.dur)],
            [("snore", .05, -8), ("groan", w(0, -1), -7), ("wind", w(1), -10), ("camera", w(1, -1), -4), ("creep", w(2), -7), ("slide", w(3), -7), ("clock", w(3, -1), -7), ("snore", w(4), -2), ("camera", w(5), -4), ("camera", w(5, 3), -5), ("splash", w(5, -1), -6), ("sting", w(6, -1), -6), ("squish", w(7), -4), ("gurgle", w(7, 5), -4), ("trumpet", w(8, 1), -9), ("squish", w(8, -1), -1), ("gurgle", w(9), -5), ("splash", w(9, -2), -6), ("monitor", w(10) - .1, -4), ("heart", w(10, -1), -2), ("cheer", w(11, -1), -9), ("ding", w(11, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("quill", .1, -5), ("stamp", w(0, -1), -1), ("glassrod", w(1), -7), ("tick", w(1, -1), -6), ("ding", w(2), -7), ("ding", w(2, -1), -6), ("seedroll", w(3), -4), ("tinybell", w(3, -1), -3), ("sting", w(4, -1), -6), ("swarm", w(4), -13), ("organ", w(5), -8), ("harp", w(5, 5), -8), ("laugh", w(6, -1), -12), ("whoosh", w(7), -6), ("deephum", w(7, -1), -6), ("yawn", w(8, 1), -4), ("ding", w(9, 1), -5), ("thud", w(9, 3), -6), ("ding", w(9, -1), -5), ("boing", w(10, -1), -5), ("lullaby", w(11), -10), ("tinybell", w(11, -1), -6)])


def s14(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), T.dur)],
            [("ring", .1, -3), ("plugin", w(0) - .2, -3), ("aurora", w(1), -7), ("twist", w(1, -1), -7), ("flump", w(2), -5), ("teeth", w(2, -1), -4), ("propel", w(3), -9), ("wind", w(3, 3), -10), ("yawn", w(3, -1), -8), ("fizz", w(4), -7), ("riser", w(4, 3), -10), ("shrink", w(4, -1), -3), ("lidcreak", w(5), -5), ("clang", w(5, -1), -8), ("hollow", w(6), -3), ("doorknock", w(6, -1), -6), ("doorknock", w(7), -5), ("deephum", w(7, 1), -7), ("tinybell", w(7, -1), -5), ("glassrod", w(8), -6), ("lullaby", w(9), -8), ("lonely", w(9, -1), -6)])


def s15(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("cut", e(4) + .1, w(5)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("cut", w(9) - .1, w(10)), ("cut", w(10) - .1, T.dur)],
            [("quill", .1, -5), ("wind", 0, -12), ("ding", w(0, -1), -7), ("rustle", w(1), -5), ("tape", w(2), -3), ("bubble", w(2, 4), -4), ("bubble", w(2, -1), -3), ("clap", w(3), -5), ("flump", w(3, -1), -3), ("paper", w(4), -4), ("coins", w(4, -1), -7), ("gurgle", e(4) + .2, 0), ("spit", e(4) + .75, 1), ("drip", w(5), -4), ("laugh", w(5, -1), -11), ("pop", w(6, 1), -5), ("pop", w(6, 3), -5), ("pop", w(6, -1), -4), ("whoosh", w(7), -7), ("wail", w(7, 3), -11), ("cheer", w(7, -1), -10), ("wind", w(8), -7), ("forestfall", w(8, 3), -2), ("cricket", w(9), -8), ("boing", w(9, -1), -7), ("fireball", w(10), -3), ("lonely", w(10, -1), -5)])


SCENES = {f"X{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
