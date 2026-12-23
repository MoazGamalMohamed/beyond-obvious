"""Story sounds of film 18, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

An insurance comedy in a wood: a samovar that sings, a fair machine that shoots up to the sky, matches that run like a fire, a belly on hard water, a stone that skips away into space, a town of windows, a bill without an end, a branch that shoots back.
The rest comes from films 5 to 17."""
import numpy as np
import sfx as FX
import f17_sound                                                   # registers the sounds of films 5 to 17 as well

SR = FX.SR
R = np.random.default_rng(18000)
_env = f17_sound._env


def _noise(n, a, b):
    return FX._norm(FX._bp(R.standard_normal(n), a, b))


def _add(x, s, y, a=1.):
    k = int(s * SR)
    m = min(len(y), len(x) - k)
    if m > 0:
        x[k:k + m] += a * y[:m]


def samovar():
    """Tea water that begins to sing: bubbles, steam, a thin whistle that finds its note."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    f = 900 + 700 * np.clip(t / 1.8, 0, 1) ** 2 + 14 * np.sin(2 * np.pi * 6 * t)
    x = .5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.clip(t / 1.8, 0, 1) ** 2 + .30 * _noise(n, 3000, 9000) * np.clip(t / 1.4, .2, 1)
    s = .05
    while s < 2.4:
        u = np.arange(int(.06 * SR)) / SR
        _add(x, s, np.sin(2 * np.pi * (260 + 900 * u + R.uniform(0, 160)) * u) * np.exp(-u * 60), .5)
        s += R.uniform(.05, .13)
    return FX._norm(x) * _env(n, .1, .5)


def striker():
    """The strong man game: thud of the hammer, the weight races up, far away a bell as big as a house."""
    n = int(2.9 * SR)
    t = np.arange(n) / SR
    x = 1.1 * np.sin(2 * np.pi * np.cumsum(55 + 120 * np.exp(-t * 40)) / SR) * np.exp(-t * 16)
    m = int(1.15 * SR)
    u = np.arange(m) / SR
    _add(x, .06, (np.sin(2 * np.pi * np.cumsum(180 * 2 ** (u * 3.1)) / SR) * .35 + .25 * _noise(m, 1200, 6000)) * np.interp(u, (0, .05, 1.1, 1.15), (0, .6, 1, 0)))
    v = np.arange(int(1.6 * SR)) / SR
    _add(x, 1.24, sum(a * np.sin(2 * np.pi * q * v) * np.exp(-v * d) for q, a, d in ((392, 1, 2.0), (784, .7, 2.6), (1180, .5, 3.4), (1660, .3, 5), (2350, .2, 8))), .7)
    return FX._norm(x) * _env(n, .001, .3)


def matchrun():
    """Bang, and a ring runs through a wood of matches: hundreds of tiny wooden falls, near to far."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = 1.3 * np.tanh(3 * _noise(n, 60, 1800)) * np.exp(-t * 22) + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 12)
    for _ in range(420):
        s = .05 + 1.7 * R.random() ** .8
        u = np.arange(int(.022 * SR)) / SR
        _add(x, s, np.sin(2 * np.pi * R.uniform(1700, 4200) * u) * np.exp(-u * 260), .34 * np.exp(-s * .9) * R.uniform(.4, 1))
    return FX._norm(x) * _env(n, .001, .2)


def flop():
    """A belly on hard water: one flat slap, then the whole pool comes down again."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    x = 1.6 * _noise(n, 500, 7000) * np.exp(-t * 48) + 1.1 * np.sin(2 * np.pi * np.cumsum(70 + 190 * np.exp(-t * 60)) / SR) * np.exp(-t * 22)
    x += .55 * _noise(n, 700, 6000) * np.interp(t, (0, .12, .42, .8, 1.9), (0, .1, .8, .35, 0)) * (.6 + .4 * R.random(n))
    return FX._norm(x) * _env(n, .001, .3)


def skip():
    """A stone skips on a lake: plip, plip, plip, quicker and higher; at the end it only sings, going away."""
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for i, s in enumerate((.02, .52, .92, 1.24)):
        u = np.arange(int(.22 * SR)) / SR
        _add(x, s, np.sin(2 * np.pi * np.cumsum((520 + 150 * i) * (1 + 1.4 * np.exp(-u * 30))) / SR) * np.exp(-u * 24) + .4 * _noise(len(u), 1500, 7000) * np.exp(-u * 40), 1 - .12 * i)
    v = t - 1.3
    g = np.where(v > 0, np.exp(-np.maximum(v, 0) * 2.4), 0)
    x += .28 * np.sin(2 * np.pi * np.cumsum(1100 * 2 ** (np.maximum(v, 0) * 1.1)) / SR) * g * (1 - np.exp(-np.maximum(v, 0) * 30))
    return FX._norm(x) * _env(n, .001, .5)


def windows():
    """The late bang: a blow in the chest, then a whole street of glass, near, far, and the last pieces that ring on the pavement."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = 1.5 * np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 14)) / SR) * np.exp(-t * 4.5) + .9 * _noise(n, 40, 500) * np.exp(-t * 6)
    x += .55 * _noise(n, 2600, 10000) * np.interp(t, (0, .06, .12, .6, 1.4), (0, 0, 1, .3, 0))
    for _ in range(170):
        s = .08 + 2.4 * R.random() ** 2.2
        u = np.arange(int(.12 * SR)) / SR
        q = R.uniform(2300, 7200)
        _add(x, s, (np.sin(2 * np.pi * q * u) + .5 * np.sin(2 * np.pi * q * 1.51 * u)) * np.exp(-u * R.uniform(35, 90)), .22 * R.uniform(.3, 1) * np.exp(-s * .5))
    return FX._norm(x) * _env(n, .001, .5)


def unroll():
    """A paper roll leaps down a hill: flap, flap, flap, faster, and rolls out of hearing."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    ph = np.cumsum(5 + 9 * t) / SR
    x = _noise(n, 500, 5500) * (np.exp(-(ph % 1) * 6) + .22) * np.interp(t, (0, .1, 1.0, 2.6), (.2, 1, .8, 0))
    return FX._norm(x) * _env(n, .01, .5)


def twang():
    """A bent branch: a slow creak, then it lets go, and something flat hits a forehead."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    ph = np.cumsum(14 + 26 * np.clip(t / .9, 0, 1)) / SR
    x = .45 * _noise(n, 300, 2200) * np.exp(-(ph % 1) * 9) * (t < .95)
    u = np.arange(int(.8 * SR)) / SR
    _add(x, .95, np.sin(2 * np.pi * 96 * u + 5 * np.exp(-u * 5) * np.sin(2 * np.pi * 23 * u)) * np.exp(-u * 6), .8)
    v = np.arange(int(.2 * SR)) / SR
    _add(x, 1.07, np.tanh(2 * _noise(len(v), 300, 4200)) * np.exp(-v * 45) + np.sin(2 * np.pi * 230 * v) * np.exp(-v * 30), 1.2)
    return FX._norm(x) * _env(n, .01, .2)


NEW = dict(samovar=samovar, striker=striker, matchrun=matchrun, flop=flop, skip=skip, windows=windows, unroll=unroll, twang=twang)
FX.FX.update(NEW)


def moves(T, p):
    """One letter a line: L the music rises, M it goes under the voice, C it stops until the next line. "-" after a letter = silence in the pause after that line."""
    out, i = [], 0
    n = len(T.lines)
    for j, ch in enumerate(p):
        if ch == "-":
            out.append(("cut", T.we(i - 1) + .1, T.w(i) if i < n else T.dur))
            continue
        a, b = (0 if i == 0 else T.w(i)), T.we(i)
        if ch == "C":
            out.append(("cut", max(0, T.w(i) - .1), T.w(i + 1) if i + 1 < n else T.dur))
        else:
            out.append(("lift" if ch == "L" else "muffle", a, b if i < n - 1 or p[-1] == "-" else T.dur))
        i += 1
    assert i == n, (i, n)
    return out


def s01(T):
    w, e = T.w, T.we
    m = [("cut", 0, w(0) - .5)] + moves(T, "LMLMLMLMC-")
    m[1] = ("lift", w(0) - .4, e(0))
    return (m, [("birdsong", .1, -6), ("fireball", .7, -6), ("forestfall", 1.7, 0), ("stamp", w(0, -1), -5), ("lonely", w(1), -8), ("flump", w(2), -5), ("jingle", w(2, 1), -8), ("sting", w(2, -1), -7), ("deskbell", w(3), -6), ("quill", w(4), -6), ("clock", w(5), -8), ("whoosh", w(5, -1), -8), ("wind", w(6), -9), ("tick", w(7), -7), ("snap", w(7, 3), -8), ("pebbles", w(7, 5), -7), ("paper", w(8), -4), ("whistle", e(8) + .5, -9), ("timber", e(8) + 1.0, -3), ("smash", e(8) + 1.75, -4)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLC-LMLML"),
            [("samovar", .1, -6), ("spoon", w(0, 4), -6), ("slurp", w(0, -1), -5), ("whoosh", w(1), -7), ("tape", w(2), -9), ("ding", w(3), -6), ("laugh", w(3, -1), -13), ("riser", w(4), -10), ("rumble", w(4, 2), -4), ("fireball", w(4, -2), -3), ("wind", e(4) + .1, -3), ("boom", e(4) + .75, 0), ("creep", e(4) + .4, -8), ("spoon", w(5), -4), ("whistle", w(6), -7), ("slide", w(6, 1), -6), ("squish", w(6, -1), -5), ("pour", w(7), -5), ("ding", w(7, -1), -6), ("wind", w(8, 1), -7), ("baa", w(8, -1), -9), ("sting", w(9, -1), -6)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMLMLML"),
            [("clock", .1, -7), ("bells", w(0, -1), -8), ("whoosh", w(1), -7), ("boing", w(1, -1), -6), ("tick", w(2), -7), ("harp", w(2, -1), -7), ("yawn", w(3), -6), ("coo", w(3, -1), -5), ("paper", w(4), -4), ("cricket", w(4, 3), -10), ("swing", w(5), -7), ("lonely", w(6), -8), ("forestfall", w(6, -4), -10), ("flashes", w(7), -7), ("whistle", w(7, 2), -8), ("timber", w(7, 4), -8), ("groan", w(7, -1), -7), ("quill", w(8), -6), ("rumble", w(8, 2), -5), ("sting", w(9, -1), -6)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "CLMLMLMLML"),
            [("clock", .05, -4), ("paper", w(0, 2), -5), ("paper", w(0, -1), -4), ("boing", w(1), -6), ("snore", w(1, 2), -7), ("wind", w(2), -9), ("doorknock", w(2, 5), -6), ("propel", w(3), -9), ("swarm", w(4), -4), ("splash", w(4, -1), -4), ("slurp", w(5), -6), ("rails", w(6), -8), ("cricket", w(6, 5), -10), ("tinybell", w(6, -1), -6), ("quill", w(7), -7), ("dig", w(8), -5), ("clang", w(8, -2), -5), ("ding", w(9), -6), ("laugh", w(9, -1), -9)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "M-LMLMLCLMLM"),
            [("drag", .1, -8), ("wind", w(0, -1), -6), ("lonely", e(0) + .5, -3), ("snore", w(1), -9), ("lidcreak", w(1, -1), -7), ("whoosh", w(2), -7), ("march", w(3), -7), ("trumpet", w(3, -1), -9), ("taptap", w(4), -7), ("sniff", w(4, -1), -6), ("sting", w(5, -1), -6), ("snap", w(6, 1), -6), ("hollow", w(6, -1), -4), ("boom", w(7), -9), ("wind", w(8), -9), ("ring", w(8, -1), -6), ("tick", w(9), -7), ("timber", w(9, 2), -6), ("deskbell", w(10), -6), ("tinybell", w(10, -1), -5)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMLM-CCLMLM"),
            [("splash", .1, -4), ("bubble", w(0, 1), -4), ("splash", w(0, -1), -5), ("harp", w(1), -9), ("bubble", w(1, -1), -5), ("alarm", w(2), -10), ("pump", w(2, -2), -3), ("dig", w(3), -4), ("pump", w(3, 1), -5), ("groan", w(3, 2), -7), ("gurgle", e(3) + .2, 0), ("suck", e(3) + 1.3, -2), ("riser", w(4), -9), ("sting", w(5, 1), -4), ("knock", w(5, -1), -4), ("boing", w(6), -5), ("squish", w(6, -1), -6), ("rumble", w(7), -7), ("ding", w(7, -1), -7), ("flump", w(8), -5), ("slide", w(8, -1), -6), ("paper", w(9), -5), ("lonely", w(9, -1), -6)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLML"),
            [("breaker", .05, -5), ("march", w(0), -6), ("clap", w(0, 2), -6), ("whalesong", w(1), -9), ("taptap", w(1, 3), -6), ("clap", w(2), -5), ("bloop", w(2, -1), -5), ("paper", w(3), -5), ("pop", w(3, -1), -5), ("twist", w(4), -6), ("sniff", w(4, -1), -3), ("hiss", w(5), -5), ("fizz", w(5, -1), -5), ("sneeze", w(6), -5), ("swarm", w(7), -11), ("fireball", w(7, 3), -6), ("drip", w(8, 2), -3), ("ding", w(8, -1), -6), ("sizzle", w(9), -6), ("pebbles", w(9, -1), -5), ("sting", w(10, -1), -5)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLC-LMLM"),
            [("taptap", .1, -6), ("shutter", w(0, -1), -7), ("seedroll", w(1), -5), ("deskbell", w(1, -1), -7), ("tick", w(2), -6), ("clock", w(2, 3), -8), ("slide", w(2, -1), -6), ("boing", w(3), -6), ("harp", w(3, -1), -8), ("tick", w(4, 1), -3), ("tick", w(4, 2), -3), ("matchrun", e(4) + .55, 2), ("spark", w(5), -7), ("yawn", w(5, -1), -4), ("glassrod", w(6), -7), ("tinybell", w(7, 0), -4), ("harp", w(7, -1), -5), ("whoosh", w(8), -6), ("forestfall", w(8, 3), -7), ("aurora", w(8, -1), -7)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMCMLMLML"),
            [("wind", .1, -7), ("whoosh", w(0, -1), -7), ("tape", w(1), -7), ("ding", w(1, -1), -7), ("tuning", w(2), -8), ("fireball", w(3), -4), ("boom", w(3, 2), -2), ("sting", w(4), -4), ("lonely", w(5), -8), ("clock", w(5, 3), -8), ("riser", w(6), -8), ("ding", w(6, -1), -3), ("snap", w(7, 3), -4), ("snap", w(7, 4), -5), ("tinybell", w(7, -1), -6), ("wind", w(8, 1), -4), ("timber", w(8, -1), -2), ("jingle", w(9), -6), ("cheer", w(9, -1), -10), ("coins", w(10), -5), ("boing", w(10, -1), -6)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "LM-CMLMLMLM"),
            [("wind", .1, -9), ("knock", w(0, 2), -5), ("harp", w(1), -8), ("creep", w(1, 3), -7), ("drums", w(1, 4), -9), ("slide", e(1) + .1, -4), ("flop", e(1) + 1.45, 3), ("groan", w(2), -6), ("knock", w(2, -1), -3), ("jet", w(3), -7), ("fireball", w(3, 3), -5), ("jingle", w(4), -8), ("thud", w(4, -1), -3), ("sizzle", w(5), -5), ("riser", w(5, 2), -7), ("boom", w(5, -1), -1), ("pebbles", w(6), -5), ("boing", w(6, -1), -7), ("hiss", w(7), -5), ("aurora", w(7, -1), -8), ("ding", w(8, 1), -5), ("ding", w(8, -1), -4), ("bells", w(9), -9), ("tinybell", w(9, -1), -6)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "LCLCLCMMLM"),
            [("swing", .1, -8), ("quill", w(0, 2), -6), ("drag", w(1), -8), ("striker", w(1, 2), 1), ("paper", w(2), -4), ("tape", w(2, -1), -5), ("deephum", w(3), -5), ("lonely", w(3, -1), -4), ("reels", w(4), -7), ("tinybell", w(4, -1), -5), ("cricket", w(5), -9), ("spark", w(5, 2), -7), ("lonely", w(5, -1), -7), ("creep", w(6), -9), ("wind", w(7), -3), ("whistle", w(7, 3), -6), ("squish", w(7, -1), -5), ("ding", w(8, -1), -4), ("harp", w(9), -7), ("aurora", w(9, -1), -8)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMCC-LMLM"),
            [("quill", .1, -5), ("lidcreak", w(0, 1), -7), ("clap", w(0, -1), -3), ("glassrod", w(1), -7), ("tinybell", w(1, -1), -4), ("paper", w(1, 3), -6), ("lidcreak", w(2), -4), ("clap", w(2, 2), -5), ("paper", w(2, -1), -3), ("whoosh", w(3), -7), ("clang", w(3, 7), -1), ("twist", w(3, -1), -6), ("creep", w(4), -5), ("fireball", w(5), -4), ("riser", w(5, 2), -8), ("skip", e(5) + .15, 2), ("swing", w(6), -7), ("onedrop", w(6, -1), -2), ("bubble", w(7), -5), ("aurora", w(7, -1), -8), ("reels", w(8), -8), ("ding", w(8, -1), -6), ("lidcreak", w(9), -4), ("tinybell", w(9, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-CMLM"),
            [("wind", .1, -8), ("clang", w(0, 1), -5), ("bells", w(1), -8), ("rails", w(1, 2), -9), ("cricket", w(2), -10), ("swing", w(2, -1), -7), ("creep", w(3), -5), ("deephum", w(3, 2), -6), ("hammer", w(4), -3), ("hammer", w(4, 1) - .1, -3), ("riser", w(5), -7), ("propel", w(5, 1), -7), ("windows", e(5) + 2.04, 3), ("alarm", w(6), -9), ("glassrain", w(6, -1), -3), ("drums", w(7), -8), ("boom", w(7, 3), -5), ("lonely", w(7, -1), -7), ("squish", w(8), -5), ("slide", w(8, 4), -7), ("deskbell", w(8, -1), -5), ("tape", w(9), -9), ("harp", w(9, -1), -6)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLM-CMLM"),
            [("creep", .1, -7), ("clang", w(0, -1), -5), ("wind", w(1), -8), ("drag", w(1, 4), -5), ("rumble", w(1, -1), -3), ("jingle", w(2), -5), ("coins", w(2, -1), -3), ("countdown", w(3), -10), ("jet", w(3, 1), -4), ("motoroff", w(3, 4), -7), ("harp", w(3, -1), -8), ("tick", w(4), -4), ("knock", w(4, 0) + .25, -2), ("boing", w(4, -1), -6), ("lullaby", w(5), -8), ("ding", w(5, -1), -7), ("riser", e(5) + .1, -9), ("deephum", e(5) + 1.65, -1), ("tuning", w(6), -7), ("tinybell", w(6, -1), -4), ("clock", w(7), -5), ("snap", w(7, 3), -4), ("ding", w(7, -1), -5), ("drag", w(8), -4), ("rumble", w(8, 2), -4), ("cheer", w(8, -1), -10), ("tick", w(9, 1), -3), ("swing", w(9, 3), -7), ("aurora", w(9, -1), -7)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LMLL-MMLCLC"),
            [("trumpet", .05, -10), ("paper", w(0, -1), -5), ("birdsong", w(0, 2), -10), ("unroll", w(1), -2), ("coins", w(1, -1), -7), ("tick", w(2), -5), ("bloop", w(2, 2), -4), ("rustle", w(2, 4), -3), ("cheer", w(2, -1), -11), ("whoosh", w(3), -7), ("birdsong", w(3, 2), -7), ("twang", e(3) + .55, 3), ("laugh", w(4), -11), ("boing", w(4, -1), -6), ("cricket", w(5), -10), ("fireball", w(5, 2), -9), ("paper", w(6), -4), ("lidcreak", w(6, -2), -6), ("eruption", w(7), -5), ("waves", w(7, 2), -7), ("clang", w(7, -1), -6), ("splash", w(8), -5), ("march", w(8, -1), -7), ("wind", w(9), -7), ("lonely", w(9, 3), -6), ("pop", w(9, -1), -2)])


SCENES = {f"Y{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
