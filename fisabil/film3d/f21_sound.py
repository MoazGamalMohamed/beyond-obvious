"""Story sounds of film 21, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

An applicant that talks in bubbles; a river that beats and turns round; slime in many alleys; the bell of a tower and its dry wind; threads that let go; a dome that opens; a steam whistle, big and as small as a toy; a pick in a mine; something huge that breathes in its sleep.
The rest comes from films 5 to 20."""
import numpy as np
import sfx as FX
import f20_sound                                                   # registers the sounds of films 5 to 20 as well
from f20_sound import _noise, _add, _ding, _env, moves

SR = FX.SR
R = np.random.default_rng(21000)


def _blip(f0, f1, d):
    """One round bubble: a sine that slides up and closes."""
    u = np.arange(int(d * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (u / d) ** 1.7) / SR) * np.sin(np.pi * u / d) ** .7


def blob():
    """The applicant answers: bl-bloob, with a small question at the end."""
    n = int(1.1 * SR)
    x = np.zeros(n)
    for s, a, b, d, g in ((.02, 150, 330, .17, 1), (.23, 190, 420, .15, .8), (.43, 170, 640, .26, 1)):
        _add(x, s, _blip(a, b, d), g)
        _add(x, s, _blip(a * 2.02, b * 2.1, d), .22 * g)
    u = np.arange(int(.03 * SR)) / SR
    _add(x, .70, _noise(len(u), 600, 3000) * np.exp(-u * 160), .35)
    return FX._norm(x) * _env(n, .004, .1)


def blobjoy():
    """Two oat flakes at once: a run of happy bubbles up a scale, a pop on top."""
    n = int(1.7 * SR)
    x = np.zeros(n)
    for i, f in enumerate((262, 330, 392, 523, 440, 523, 659, 784)):
        _add(x, .03 + .13 * i, _blip(f * .72, f * 1.12, .14), .7 + .04 * i)
    _add(x, 1.12, _blip(500, 1300, .16), .9)
    u = np.arange(int(.05 * SR)) / SR
    _add(x, 1.29, np.sin(2 * np.pi * 900 * u) * np.exp(-u * 90), .8)
    return FX._norm(x) * _env(n, .004, .2)


def goldriver(back=False):
    """Inside a vein: a slow double beat and a thick stream that swells, stands still and runs the other way."""
    n = int(4.2 * SR)
    t = np.arange(n) / SR
    sw = np.abs(np.sin(np.pi * t / 2.1))
    x = .55 * _noise(n, 90, 520) * sw + .16 * _noise(n, 700, 2200) * sw ** 3
    u = np.arange(int(.6 * SR)) / SR
    for s in (.10, 2.2):
        for d, a in ((0, 1.), (.26, .7)):
            _add(x, s + d, np.sin(2 * np.pi * np.cumsum(44 + 46 * np.exp(-u * 20)) / SR) * np.exp(-u * 8), a * 1.3)
    for _ in range(16):
        _add(x, 3.9 * R.random(), _blip(R.uniform(180, 380), R.uniform(420, 800), R.uniform(.06, .14)), R.uniform(.08, .25))
    return FX._norm(x) * _env(n, .15, .6)


def slimerun():
    """Slime runs into many alleys at once: wet fingers, more and more of them."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = .20 * _noise(n, 160, 900) * np.interp(t, (0, 2.6, 3.2), (.2, 1, 0))
    for _ in range(95):
        s = 2.9 * R.random() ** .65
        _add(x, s, _blip(R.uniform(160, 520), R.uniform(380, 1100), R.uniform(.04, .13)), R.uniform(.15, .6))
    return FX._norm(np.tanh(1.1 * x)) * _env(n, .05, .4)


def towerdong():
    """The great bell of a clock tower, heard from inside: a deep stroke and a long hum."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * 110 * k * t + i) * np.exp(-t * d) for i, (k, a, d) in enumerate(((.5, .7, .8), (1, 1, 1.1), (1.19, .7, 1.5), (1.5, .4, 1.9), (2, .7, 2.2), (2.74, .35, 3.4), (4.07, .2, 6))))
    x += .5 * _noise(n, 300, 2500) * np.exp(-t * 70)
    return FX._norm(x) * _env(n, .002, 1.)


def drywind():
    """The window of the tower opens: a creak and a dry cold draught with a thin whistle in it."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    g = np.interp(t, (0, .25, 1.6, 2.6), (0, 1, .7, 0))
    f = 620 + 90 * np.sin(2 * np.pi * .7 * t)
    x = .8 * _noise(n, 350, 2400) * g + .14 * np.sin(2 * np.pi * np.cumsum(f) / SR) * g ** 2
    c = np.arange(int(.35 * SR)) / SR
    _add(x, .0, np.maximum(0, np.sin(2 * np.pi * (30 + 60 * c) * c)) ** 6 * np.sin(2 * np.pi * 520 * c) * np.sin(np.pi * c / .35), .6)
    return FX._norm(x) * _env(n, .01, .6)


def threadsnaps():
    """Thin veins let go one after the other: soft plucks that fall in pitch, further and further apart."""
    n = int(2.4 * SR)
    x = np.zeros(n)
    for s in (.03, .20, .33, .52, .80, 1.05, 1.42, 1.85):
        u = np.arange(int(.32 * SR)) / SR
        f = R.uniform(330, 760)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(f * (.55 + .45 * np.exp(-u * 9))) / SR) * np.exp(-u * 15) + .4 * np.sin(2 * np.pi * 2.6 * f * u) * np.exp(-u * 40), R.uniform(.5, 1))
    return FX._norm(x) * _env(n, .002, .3)


def domeopen():
    """An observatory dome opens: a motor, heavy rollers, then the wide air of the night."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    g = np.interp(t, (0, .3, 2.2, 2.5), (0, 1, 1, 0))
    p = 2 * np.pi * np.cumsum(np.interp(t, (0, .5, 2.2, 2.5), (38, 62, 62, 30))) / SR
    x = .6 * np.tanh(1.5 * sum(np.sin(k * p) / k for k in range(1, 7))) * g + .5 * _noise(n, 60, 380) * g * (.6 + .4 * np.sin(2 * np.pi * 5.2 * t)) + .16 * _noise(n, 900, 4200) * np.interp(t, (0, 1.6, 2.6, 3.2), (0, .2, 1, 0))
    _add(x, 2.45, np.sin(2 * np.pi * np.cumsum(50 + 80 * np.exp(-t[:int(.6 * SR)] * 24)) / SR) * np.exp(-t[:int(.6 * SR)] * 8), .9)
    return FX._norm(x) * _env(n, .02, .5)


def _steam(k, dur, far):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = k * (1 + .02 * np.exp(-t * 9) - .05 * np.maximum(0, t - dur * .7) / dur)
    p = 2 * np.pi * np.cumsum(f) / SR
    g = np.interp(t, (0, .08, dur * .72, dur), (0, 1, .85, 0))
    x = (np.sin(p) + .8 * np.sin(1.26 * p) + .6 * np.sin(1.5 * p) + .25 * np.sin(2 * p)) * (1 + .1 * np.sin(2 * np.pi * 6 * t)) * g + .35 * _noise(n, 1200, 5000) * g
    y = np.zeros(n + int(1.2 * SR))
    for s, a in ((0, 1), (.21, .4 * far), (.45, .25 * far), (.8, .12 * far)):
        _add(y, s, x, a)
    return FX._norm(y) * _env(len(y), .01, .5)


def firsttrain():
    """The whistle of the first train over the morning land."""
    return _steam(349, 1.5, 1.)


def toytrain():
    """The same whistle, a hand wide, from inside an oven."""
    return _steam(1175, .5, .3)


def trainin():
    """The train rolls in: joints of the rails slower and slower, steam, a long soft brake."""
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    x = .5 * _noise(n, 45, 260) * np.interp(t, (0, .6, 3., 3.6), (.4, 1, .5, 0)) + .28 * _noise(n, 1500, 7000) * np.interp(t, (0, 2.4, 2.9, 4.), (.1, .2, 1, 0))
    s, d = .05, .17
    while s < 3.0:
        for o in (0, .075 + .25 * (d - .17)):
            u = np.arange(int(.12 * SR)) / SR
            _add(x, s + o, np.sin(2 * np.pi * 96 * u) * np.exp(-u * 32) + .4 * _noise(len(u), 500, 2500) * np.exp(-u * 60), .9)
        d *= 1.13
        s += d * 1.6
    f = np.interp(t, (1.8, 3.2), (900, 640))
    x += .10 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.interp(t, (1.7, 2.1, 3.0, 3.3), (0, 1, .7, 0))
    return FX._norm(x) * _env(n, .1, .6)


def pickaxe():
    """A pick in a gallery: three strokes on rock, the last one breaks through; stones slide."""
    n = int(3.2 * SR)
    x = np.zeros(n)
    for s, a in ((.05, .8), (.78, .85), (1.5, 1.)):
        for e_, g in ((0, 1), (.13, .28), (.29, .12)):
            u = np.arange(int(.4 * SR)) / SR
            _add(x, s + e_, sum(b * np.sin(2 * np.pi * f * u) * np.exp(-u * d) for f, b, d in ((1870, .6, 22), (2910, .35, 34), (310, 1, 30))) + .7 * _noise(len(u), 400, 4500) * np.exp(-u * 75), a * g)
    for _ in range(60):
        q = np.arange(int(.07 * SR)) / SR
        _add(x, 1.6 + 1.3 * R.random() ** 1.3, np.sin(2 * np.pi * R.uniform(140, 900) * q) * np.exp(-q * R.uniform(50, 110)), R.uniform(.1, .6))
    return FX._norm(np.tanh(1.2 * x)) * _env(n, .002, .4)


def sleepbreath():
    """Something very big asleep under the mountain: one breath in, one breath out."""
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    g = np.interp(t, (0, 1.4, 1.7, 2.0, 2.6, 4.), (0, .8, .1, .1, 1, 0))
    x = _noise(n, 70, 460) * g + .5 * np.sin(2 * np.pi * np.cumsum(np.interp(t, (0, 1.6, 2., 4.), (46, 54, 50, 36))) / SR) * g * (.7 + .3 * np.sin(2 * np.pi * 17 * t)) + .12 * _noise(n, 900, 2600) * g ** 2
    return FX._norm(x) * _env(n, .2, 1.)


NEW = dict(blob=blob, blobjoy=blobjoy, goldriver=goldriver, slimerun=slimerun, towerdong=towerdong, drywind=drywind, threadsnaps=threadsnaps, domeopen=domeopen, firsttrain=firsttrain, toytrain=toytrain, trainin=trainin, pickaxe=pickaxe, sleepbreath=sleepbreath)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    m = [("cut", 0, w(0) - .5)] + moves(T, "LMLMLMLMC-L")
    m[1] = ("lift", w(0) - .4, e(0))
    return (m, [("slime", .1, -3), ("blob", 1.5, -5), ("rails", w(0) - .8, -9), ("creep", w(0, 1), -7), ("coo", w(1), -8), ("tinybell", w(1, -1), -8), ("unroll", w(2), -6), ("rails", w(2, 3), -7), ("harp", w(2, -1), -7), ("boing", w(3), -6), ("squish", w(3, -1), -6), ("pop", w(4), -6), ("pop", w(4, 2), -6), ("pop", w(4, -1), -6), ("paper", w(5), -7), ("clock", w(5, -1), -8), ("sting", w(6), -8), ("unroll", w(6, -2), -6), ("slime", w(7), -4), ("heart", w(7, -1), -5), ("whistle", w(8), -8), ("slurp", e(8) + .25, 1), ("blob", e(8) + .9, -3), ("boing", w(9), -5), ("munch", w(9, -1), -6)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLMC-LL"),
            [("ring", .1, -5), ("deskbell", .9, -6), ("paper", 1.5, -4), ("rewind", w(0) - .3, -7), ("cheer", w(0, -1), -10), ("rails", w(1), -8), ("sting", w(1, -1), -7), ("paper", w(2), -6), ("firsttrain", w(2, 2), -12), ("boing", w(2, -1), -7), ("clock", w(3), -6), ("ding", w(4), -4), ("tick", w(4, 1), -4), ("tick", w(4, -1), -4), ("coo", w(5), -8), ("whoosh", w(6), -4), ("whoosh", w(6, 2), -5), ("whistle", w(6, -1), -9), ("unroll", w(7), -5), ("slurp", w(7, -1), -4), ("quill", w(8), -4), ("yawn", w(8, -2), -7), ("coins", w(9), -6), ("flump", w(10), -4), ("corn", w(10, -1), -7), ("doorknock", e(10) + .3, 1), ("squish", e(10) + .5, -3), ("lidcreak", w(11), -7), ("thud", w(12), -4), ("sleepbreath", w(12, 2), -5), ("blob", w(12, -1) + .2, -6)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLMLM"),
            [("lidcreak", .1, -2), ("pop", 1.2, -2), ("squish", w(0), -5), ("boing", w(0, -1), -7), ("trumpet", w(1), -6), ("blob", w(1, -1) + .3, -5), ("squish", w(2), -4), ("blob", e(2) + .1, 0), ("baa", w(3), -8), ("rustle", w(3, 2), -7), ("pop", w(3, -1), -6), ("spoon", w(4), -5), ("slurp", w(4, -1), -4), ("harp", w(5), -7), ("deephum", w(5, -1), -6), ("tinybell", w(6), -7), ("shutter", w(6, -1), -6), ("slime", w(7), -4), ("unroll", w(7, -1), -5), ("drag", w(8), -5), ("coo", w(8, -1), -8), ("drip", w(9), -4), ("rustle", w(9, 1), -4), ("birdsong", w(9, -1), -8), ("stamp", w(10), -5), ("flump", w(10, 1), -5), ("squish", w(10, -1), -4)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLMLMLML"),
            [("goldriver", .05, -1), ("bubble", w(0), -8), ("boing", w(0, -1), -7), ("goldriver", w(1), -7), ("goldriver", e(1) + .05, 1), ("whoosh", w(2), -6), ("riser", w(2, -1), -10), ("tick", w(3), -5), ("whoosh", w(3, 1), -5), ("doorknock", w(4), -6), ("boing", w(4, -1), -6), ("heart", w(5), -3), ("squish", w(5, 2), -5), ("squish", w(5, -1), -5), ("tinybell", w(6), -6), ("harp", w(7), -7), ("gems", w(7, -1), -5), ("deskbell", w(8), -6), ("clock", w(8, -1), -7), ("slime", w(9), -5), ("tick", w(9, 1), -5), ("whoosh", w(9, -1), -6), ("stamp", w(10), -4), ("paper", w(10, -1), -5), ("heart", w(11), -2), ("heart", w(11, 2), -2), ("goldriver", w(11, -1) - .3, -7), ("skip", w(12), -5), ("munch", w(12, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLMLML"),
            [("deskbell", .1, -4), ("clang", w(0, 2), -5), ("laugh", w(0, -1), -12), ("corn", w(1), -5), ("lidcreak", w(1, -1), -6), ("slimerun", e(1) + .05, 2), ("whistle", w(2), -5), ("slimerun", w(2, 2), -8), ("tick", w(3), -6), ("creep", w(3, -1), -5), ("suck", w(4), -3), ("squish", w(4, -1), -5), ("harp", w(5), -6), ("goldriver", w(5, 2), -8), ("lullaby", w(6), -8), ("ding", w(7), -5), ("trumpet", w(7, -1), -5), ("coins", w(8), -6), ("boing", w(8, -1), -7), ("rewind", w(9), -6), ("tick", w(9, 2), -5), ("ding", w(9, -1), -5), ("clang", w(10), -5), ("cricket", w(10, -1), -7), ("stamp", e(10) + .3, 2)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMC-LC-MLMLL"),
            [("paper", .1, -5), ("sting", w(0, -1), -7), ("birdsong", w(1), -7), ("slime", w(1, 1), -5), ("twang", w(1, -1), -5), ("lidcreak", w(2), -7), ("boing", w(2, -1), -7), ("cricket", w(3), -8), ("bloop", w(3, 1), -5), ("shriek", w(3, -1), -13), ("coo", w(4), -7), ("riser", w(5), -8), ("ghostcloud", w(5, 2), -6), ("siren", e(5) + .05, -4), ("pour", e(5) + .7, -3), ("siren", w(6), -9), ("propel", w(6, 1), -4), ("splash", w(6, -1), -4), ("harp", w(7), -7), ("bloop", e(7) + .15, 0), ("bloop", e(7) + .65, 1), ("bloop", e(7) + 1.1, 2), ("splash", w(8), -5), ("sting", w(8, -1), -6), ("monitor", w(9), -8), ("paper", w(9, 2), -6), ("birdsong", w(9, -1), -7), ("deskbell", w(10), -7), ("rustle", w(11), -4), ("drip", w(11, 1), -4), ("yawn", w(11, -1), -6), ("snore", w(12), -5), ("rustle", w(12, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLML"),
            [("lidcreak", .1, -4), ("trumpet", w(0, 1), -7), ("laugh", w(0, -1), -12), ("clang", w(1), -4), ("corn", w(1, -1), -6), ("rewind", w(2), -5), ("coins", w(2, -1), -6), ("tick", w(3), -6), ("slime", w(3, 1), -5), ("squish", w(4), -3), ("flop", w(4, -1), -5), ("tinybell", w(5), -5), ("tinybell", w(5, 2), -5), ("boing", w(5, -1), -7), ("harp", w(6), -6), ("quill", w(6, -1), -5), ("drums", w(7), -8), ("pop", w(7, 1), -4), ("cheer", w(7, -1), -8), ("pour", w(8), -4), ("squish", w(8, -1), -4), ("lonely", w(9), -7), ("groan", w(9, -1), -7), ("jingle", w(10), -3), ("squish", w(10, -1), -4)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "MLC-LMLMLC-LL"),
            [("wind", .1, -7), ("trumpet", w(0), -7), ("corn", w(0, -1), -4), ("coo", w(1), -8), ("sting", w(1, -1), -7), ("boing", w(2), -5), ("slurp", w(2, -1), -5), ("creep", e(2) + .05, -3), ("boing", e(2) + .85, -1), ("lowkey", w(3), -8), ("clock", w(3, -1), -6), ("tick", w(4), -5), ("creep", w(5), -5), ("slime", w(5, 2), -5), ("tinybell", w(5, -1), -6), ("tick", w(6), -4), ("tick", w(6, -1), -4), ("slime", w(7), -3), ("trumpet", w(7, -1), -6), ("record", w(8), -4), ("sting", w(8, -1), -4), ("harp", w(9), -5), ("bells", w(9, 2), -8), ("cheer", w(9, -1), -10), ("tick", w(10), -5), ("till", w(10, 2), -7), ("boing", w(10, -1), -6)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-LMLMLLL"),
            [("deskbell", .1, -5), ("blob", .8, -5), ("blob", w(0, -1), -7), ("coo", w(1), -8), ("spit", w(1, -1), -6), ("boing", w(2), -6), ("tinybell", w(3), -6), ("creep", w(3, 2), -5), ("riser", w(3, -1), -10), ("blob", e(3) + .1, -1), ("squish", e(3) + .7, 0), ("bloop", e(3) + 1.0, 1), ("slurp", w(4), -4), ("clock", w(5), -5), ("goldriver", w(5, 1), -6), ("snip", w(5, -1), -3), ("heart", w(6), -4), ("skip", w(7), -4), ("trumpet", w(7, -1), -7), ("paper", w(8), -5), ("chop", w(8, -1), -7), ("harp", w(9), -5), ("squish", w(9, -1), -6), ("clap", w(10), -5), ("quill", w(10, -1), -5)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMLMC-LLL"),
            [("sneeze", .05, -3), ("clang", .85, -4), ("squish", 1.2, 0), ("shriek", w(0), -13), ("flop", w(0, -1), -4), ("tick", w(1), -5), ("tick", w(1, -1), -5), ("slurp", w(2), -4), ("blob", w(2, 1), -5), ("blob", w(2, -1), -4), ("bloop", w(3), -4), ("bloop", w(3, -1), -3), ("coins", w(4), -4), ("trumpet", w(4, -1), -7), ("wind", w(5), -8), ("sizzle", w(5, 1), -6), ("snore", w(5, -1), -6), ("paper", w(6), -5), ("doorknock", w(6, 1), -6), ("lonely", w(6, -1), -8), ("drip", w(7), -5), ("hiss", e(7) + .1, -4), ("hiss", e(7) + .5, -4), ("yawn", e(7) + .8, -5), ("blob", e(7) + 1.2, -4), ("birdsong", w(8), -6), ("harp", w(8, -1), -7), ("snore", w(9), -6), ("tinybell", w(9, 1), -6), ("heart", w(9, -1), -5), ("yawn", w(10), -6), ("coo", w(10, -1), -7)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LC-LC-LMLML"),
            [("clock", .1, -4), ("tick", w(0), -5), ("firsttrain", w(0, -1), -12), ("lidcreak", w(1), -5), ("wind", w(1, -1), -7), ("towerdong", e(1) + .05, 1), ("drywind", e(1) + .7, 0), ("slime", w(2), -6), ("groan", w(2, -1), -8), ("tick", w(3), -4), ("tick", w(3, 1), -4), ("tick", w(3, -1), -4), ("towerdong", e(3) + .05, 0), ("drywind", e(3) + .5, -2), ("towerdong", e(3) + 1.2, 0), ("drywind", e(3) + 1.6, -2), ("coo", w(4), -8), ("riser", w(4, -1), -11), ("tick", e(5) + .2, 0), ("tick", e(5) + .8, 0), ("tick", e(5) + 1.4, 0), ("creep", w(6), -7), ("squish", w(6, -1), -5), ("sting", w(7), -4), ("clock", w(8), -5), ("boing", w(8, -1), -6), ("heart", w(9), -2), ("goldriver", w(9, 1), -7), ("ding", w(9, -1), -6), ("cheer", w(10), -7), ("deskbell", w(10, 1), -5), ("lidcreak", w(10, 2), -6), ("burp", w(10, -1) + .2, -4)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMC-LC-LML"),
            [("tick", .1, -4), ("tick", .6, -4), ("drums", .9, -5), ("domeopen", w(0), -9), ("harp", w(0, -1), -6), ("boing", w(1), -6), ("toytrain", w(1, -1), -7), ("corn", w(2), -4), ("pop", w(2, 1), -4), ("gems", w(2, -1), -6), ("wind", w(3), -7), ("waves", w(3, -1), -5), ("shutter", w(4), -4), ("buzz", w(4, 1), -9), ("shrink", w(4, -1), -5), ("trumpet", w(5), -5), ("stamp", w(5, -1), -4), ("clock", w(6), -5), ("slimerun", w(6, 1), -1), ("slimerun", w(6, -1), -3), ("scream", w(7), -13), ("squish", w(7, 1), -4), ("flop", w(7, -1), -4), ("clock", w(8), -5), ("slimerun", w(8, -1), -2), ("munch", w(9), -4), ("groan", w(9, -1), -5), ("riser", w(10), -8), ("sting", w(10, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-LMLMLML"),
            [("threadsnaps", .05, 1), ("threadsnaps", w(0, 1), -5), ("squish", w(0, -1), -6), ("goldriver", w(1), -3), ("unroll", w(1, -1), -6), ("cricket", w(2), -7), ("threadsnaps", w(3), -3), ("pop", w(3, -1), -5), ("coo", w(4), -7), ("harp", w(5), -4), ("slimerun", w(5, 1), -7), ("threadsnaps", w(5, 3), -5), ("sting", w(5, -1), -5), ("towerdong", e(5) + .05, 2), ("ring", w(6), -6), ("unroll", w(6, -2), -4), ("harp", w(7), -5), ("ding", w(7, 1), -5), ("ding", w(7, -1), -5), ("paper", w(8), -5), ("munch", w(8, -1), -4), ("trumpet", w(9), -7), ("snip", w(9, 2), -2), ("rails", w(9, -1), -8), ("ring", w(10), -5), ("coo", w(11), -8), ("wind", w(12), -5), ("whistle", w(12, -1), -7)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-LMLMLMLLL"),
            [("deskbell", .1, -4), ("paper", w(0), -3), ("boing", w(0, -1), -7), ("coo", w(1), -8), ("echo", w(2), -7), ("wind", w(2, -1), -7), ("quill", w(3), -5), ("till", w(3, -1), -7), ("domeopen", e(3) + .02, 2), ("gems", w(4), -5), ("harp", w(4, 2), -4), ("corn", w(4, -1), -6), ("spoon", w(5), -5), ("munch", w(5, -1), -4), ("aurora", w(6), -5), ("threadsnaps", w(6, 2), -7), ("tinybell", w(6, -1), -6), ("coo", w(7), -8), ("camera", w(8), -5), ("deephum", w(8, 1), -5), ("sting", w(8, -1), -6), ("paper", w(9), -4), ("boing", w(9, -1), -6), ("rustle", w(10), -4), ("birdsong", w(10, -1), -7), ("drip", w(11), -3), ("harp", w(11, 1), -4), ("aurora", w(11, -1), -5), ("goldriver", w(12), -5), ("unroll", w(12, 2), -7), ("bells", w(12, -1), -7)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LLC-LMC-LMLMLL"),
            [("firsttrain", .15, 0), ("birdsong", .9, -7), ("trainin", w(0) - .2, 0), ("cheer", w(0, -1), -8), ("trumpet", w(1), -5), ("bells", w(1, -1), -6), ("till", w(2), -5), ("corn", w(2, 2), -4), ("corn", w(2, -1), -3), ("blobjoy", e(2) + .05, 1), ("sting", w(3), -7), ("echo", w(3, -1), -8), ("spoon", w(4), -5), ("sizzle", w(4, 2), -7), ("flop", w(4, -1), -4), ("sting", w(5), -6), ("slimerun", w(5, 1), -5), ("creep", e(5) + .05, 0), ("slimerun", e(5) + .3, -1), ("toytrain", e(5) + 1.25, 1), ("clang", w(6), -4), ("toytrain", w(6, 2), -5), ("skip", w(6, -1), -6), ("tinybell", w(7), -6), ("blob", w(7, 2), -5), ("harp", w(7, -1), -7), ("paper", w(8), -5), ("squish", w(8, 1), -4), ("munch", w(8, -1), -4), ("pickaxe", w(9), -2), ("rumble", w(9, 2), -6), ("sleepbreath", w(9, -1) - .2, -2), ("boing", w(10), -5), ("sleepbreath", w(10, 1), -4), ("sleepbreath", w(11), -2), ("deephum", w(11, 2), -6), ("sleepbreath", min(w(11, -1), T.dur - 2.6), 0)])


SCENES = {f"C{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
