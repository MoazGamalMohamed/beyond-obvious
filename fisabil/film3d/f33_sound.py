"""Story sounds of film 33, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A sky that flashes without a sound, a time clock on a raft, a letter on a kite, nights that only tick, a swamp that burps, a tin sheet as thunder, a lake that simmers, a wind that wipes its feet,
cold air like silk, a balloon rope, dry mud, dominoes, the first drop on tin, the whole sky back at once, a stadium of clouds, a hum on metal, mosquitoes on holiday, a burnt signature.
The rest comes from films 5 to 32."""
import numpy as np
import sfx as FX
import f32_sound                                                   # registers the sounds of films 5 to 32 as well
from f32_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, _pot, moves, _tone, _creak, _swell, _bellm, _gust, _boom

SR = FX.SR
R = np.random.default_rng(33000)
sin, pi = np.sin, np.pi


def _tck(k=1.):
    """One silent flash: a soft electric tick with a little air."""
    x = _z(.22)
    _add(x, .004, _hit(.05, 1400, 5200, 70), .55 * k)
    _add(x, .008, _hit(.16, 180, 620, 22), .50 * k)
    return x


def _far(d=3.2, k=1.):
    """Thunder from very far away, over water."""
    u = _t(d)
    n = _noise(len(u), 38, 170)
    m = np.interp(u, (0, .25 * d, .4 * d, .55 * d, .7 * d, d), (0, 1, .45, .8, .35, 0))
    return n * m * k


def skyflicker():
    """Flash after flash without thunder: ticks in little groups, and a breath of far rumble under them."""
    x = _z(4.2)
    for s in (.05, .12, .30, .85, .92, 1.40, 1.95, 2.02, 2.10, 2.75, 3.30, 3.36):
        _add(x, s, _tck(R.uniform(.6, 1)), .8)
    _add(x, .3, _far(3.6), .55)
    return FX._norm(x) * _env(len(x), .002, .5)


def firstflash():
    """The whole sky lights up: one wide soft burst, the air rings, the water answers."""
    x = _z(3.4)
    _add(x, .03, _tck(1.), 1.)
    _add(x, .05, _hit(1.2, 120, 1500, 5), .55)
    for i, f in enumerate((262, 392, 523, 784)):
        _add(x, .10 + .05 * i, _ping(f, 2.4, 1.7, (1, .25, .06)), .24)
    _add(x, .5, _far(2.7), .60)
    return FX._norm(x) * _env(len(x), .002, .6)


def closebolt():
    """A bolt that is really near: a tearing crack, then the body of the thunder."""
    x = _z(4.6)
    for i in range(16):
        _add(x, .03 + .021 * i + R.uniform(0, .008), _hit(.05, 700, 4200, 60), .75 * (1 - i / 22))
    _add(x, .32, _hit(1.0, 60, 1400, 5), 1.)
    _add(x, .34, _boom(48, 2.2, 2.2), .8)
    _add(x, .8, _far(3.7), .95)
    return FX._norm(np.tanh(1.3 * x)) * _env(len(x), .001, .7)


def punchclock():
    """The time clock on the raft: lever, stamp, bell."""
    x = _z(1.8)
    _add(x, .02, _creak(.22, 240, 330), .40)
    _add(x, .26, _wood(.10, 1.), .95)
    _add(x, .27, _hit(.08, 200, 1500, 40), .7)
    _add(x, .42, _bellm(1175, 1.3, 3.4), .50)
    return FX._norm(x) * _env(len(x), .002, .3)


def abacus():
    """Beads run along their rods."""
    x = _z(1.7)
    for i, s in enumerate(np.cumsum([.03] + [R.uniform(.05, .13) for _ in range(15)])):
        if s < 1.55:
            _add(x, s, _ping(1500 + 130 * (i % 5), .05, 60, (1, .5, .2)) * .6 + 0, .6)
            _add(x, s, _wood(.03, .8), .5)
    return FX._norm(x) * _env(len(x), .002, .2)


def panthunder():
    """A pan and a wooden spoon play thunder: bang, bang, bang-bang."""
    x = _z(2.4)
    for s, g in ((.02, 1.), (.50, .85), (.92, .8), (1.10, 1.)):
        _add(x, s, _pot(.9), .8 * g)
        _add(x, s, _hit(.10, 180, 900, 30), .45 * g)
    return FX._norm(x) * _env(len(x), .002, .4)


def kitefly():
    """A kite takes the wind: cloth flutters, the line hums."""
    x = _z(2.8)
    u = _t(2.7)
    _add(x, .03, _noise(len(u), 260, 1300) * (.35 + .65 * np.abs(sin(2 * pi * 8.5 * u)) ** 3) * np.interp(u, (0, .4, 1.8, 2.7), (.2, 1, .7, 0)), .75)
    _add(x, .4, sin(2 * pi * np.cumsum(np.interp(_t(2.2), (0, 2.2), (190, 260))) / SR) * np.hanning(int(2.2 * SR)), .22)
    return FX._norm(x) * _env(len(x), .003, .3)


def skyoff():
    """Somebody switches the sky off: the hum sinks, click, then nothing but one cricket."""
    x = _z(2.9)
    u = _t(1.1)
    f = np.interp(u, (0, 1.1), (180, 45))
    _add(x, .02, sin(2 * pi * np.cumsum(f) / SR) * np.interp(u, (0, .1, 1.1), (0, 1, 0)), .7)
    _add(x, 1.05, _wood(.05, 1.), .8)
    for i in range(3):
        _add(x, 1.8 + .30 * i, _ping(3300, .09, 40, (1, .1, .02)) * np.abs(sin(2 * pi * 32 * _t(.09))), .16)
    return FX._norm(x) * _env(len(x), .002, .3)


def swampblop():
    """The swamp talks: thick bubbles, big and small."""
    x = _z(3.0)
    for s, a, b, d in ((.05, 90, 260, .22), (.42, 130, 340, .16), (.78, 80, 210, .26), (1.30, 150, 420, .13), (1.55, 170, 460, .12), (2.05, 70, 230, .30)):
        _add(x, s, _blip(a, b, d), .85)
        _add(x, s + d - .02, _hit(.06, 300, 1100, 50), .28)
    return FX._norm(x) * _env(len(x), .003, .3)


def swampburp():
    """It holds its breath... and lets it all out."""
    x = _z(2.2)
    u = _t(1.25)
    f = np.interp(u, (0, .15, .8, 1.25), (70, 105, 88, 58))
    p = np.cumsum(f) / SR
    b = np.tanh(3.2 * sin(2 * pi * p + .8 * sin(2 * pi * 23 * u))) * np.interp(u, (0, .05, .9, 1.25), (0, 1, .8, 0))
    _add(x, .02, b * (.7 + .3 * sin(2 * pi * 11 * u)), .85)
    _add(x, .10, _noise(len(u), 140, 620) * np.hanning(len(u)), .40)
    for s in (1.35, 1.52, 1.75):
        _add(x, s, _blip(170, 420, .10), .45)
    return FX._norm(x) * _env(len(x), .003, .25)


def moo():
    """The cow has the last word."""
    x = _z(1.9)
    u = _t(1.6)
    f = np.interp(u, (0, .25, 1.0, 1.6), (150, 205, 196, 128))
    p = 2 * pi * np.cumsum(f * (1 + .008 * sin(2 * pi * 5.2 * u))) / SR
    v = sum(a * sin(k * p) for k, a in ((1, .6), (2, 1.), (3, .55), (4, .28), (5, .12)))
    _add(x, .05, v * np.interp(u, (0, .18, 1.2, 1.6), (0, 1, .8, 0)), .6)
    return FX._norm(x) * _env(len(x), .004, .2)


def hoot():
    """The owl: hoo... hoo-hoo."""
    x = _z(2.3)
    for s, d, g in ((.05, .42, .9), (.80, .20, .7), (1.08, .62, 1.)):
        u = _t(d)
        f = 372 * (1 - .05 * u / d) * (1 + .02 * np.exp(-u * 20))
        p = 2 * pi * np.cumsum(f) / SR
        _add(x, s, (sin(p) + .16 * sin(2 * p) + .05 * _noise(len(u), 300, 900)) * np.sin(pi * u / d) ** .5, .8 * g)
    return FX._norm(x) * _env(len(x), .004, .25)


def squeezebox():
    """A small squeeze box opens the shadow theatre."""
    x = _z(3.4)
    for i, (s, n, d) in enumerate(((.03, (147, 294, 349), .5), (.55, (110, 330, 392), .22), (.80, (110, 330, 440), .22), (1.06, (147, 349, 440), .5), (1.60, (131, 330, 392), .22), (1.85, (131, 294, 392), .22), (2.12, (147, 294, 349), 1.1))):
        u = _t(d)
        y = sum(sin(2 * pi * f * (1 + e) * u) + .45 * sin(4 * pi * f * (1 + e) * u) + .22 * sin(6 * pi * f * u) for f in n for e in (-.003, .004))
        _add(x, s, y * np.interp(u, (0, .04, d * .8, d), (0, 1, .85, 0)) * (1 + .12 * sin(2 * pi * 5 * u)), .11)
    return FX._norm(x) * _env(len(x), .004, .5)


def tinsheet():
    """Theatre thunder: a sheet of tin is shaken behind the cloth."""
    x = _z(2.8)
    u = _t(2.6)
    w = 1 + .5 * sin(2 * pi * 9 * u) + .3 * sin(2 * pi * 13.7 * u)
    y = _noise(len(u), 90, 900) * w + .35 * sum(sin(2 * pi * f * u + 3 * sin(2 * pi * 6.5 * u)) for f in (143, 211, 307))
    _add(x, .02, y * np.interp(u, (0, .04, .5, 1.5, 2.6), (0, 1, .6, .5, 0)), .8)
    return FX._norm(x) * _env(len(x), .003, .4)


def shadowsteps():
    """Tiptoes of a paper pirate on a paper plank."""
    x = _z(2.5)
    for i in range(6):
        _add(x, .05 + .39 * i, _ping(330 + 70 * (i % 2), .14, 26, (1, .3, .1)), .6)
        _add(x, .05 + .39 * i, _hit(.04, 700, 2200, 70), .35)
    return FX._norm(x) * _env(len(x), .003, .2)


def simmerlake():
    """A lake that simmers like soup, cicadas far off."""
    x = _z(4.0)
    for i in range(34):
        s = R.uniform(.02, 3.6)
        f = R.uniform(180, 420)
        _add(x, s, _blip(f, f * 1.8, R.uniform(.05, .10)), R.uniform(.15, .45))
    u = _t(3.8)
    _add(x, .05, _noise(len(u), 3000, 4600) * (.5 + .5 * np.sign(sin(2 * pi * 21 * u))) * np.interp(u, (0, 1, 2, 3.8), (0, 1, .5, 0)), .05)
    _add(x, .05, _noise(len(u), 300, 1100) * np.hanning(len(u)), .22)
    return FX._norm(x) * _env(len(x), .004, .5)


def windguest():
    """The warm wind comes to visit: huff, huff, two wet feet on the mat: wip, wip."""
    x = _z(3.0)
    _add(x, .03, _gust(1.4, 170, 800, .4), .9)
    _add(x, 1.15, _gust(.8, 200, 900, .4), .6)
    for s in (1.85, 2.12, 2.38):
        _add(x, s, _noise(int(.16 * SR), 700, 2300) * np.hanning(int(.16 * SR)), .55)
    return FX._norm(x) * _env(len(x), .004, .3)


def doorbang():
    """The only door falls shut: a long creak, bang, the lock."""
    x = _z(1.9)
    _add(x, .02, _creak(.42, 170, 330), .55)
    _add(x, .46, _boom(74, .8, 7), 1.)
    _add(x, .46, _wood(.16, 1.), .8)
    _add(x, .84, _ping(620, .10, 36, (1, .6, .3)), .5)
    return FX._norm(x) * _env(len(x), .002, .3)


def coldsilk():
    """Cold air slides down the mountains: a long falling breath with small glass in it."""
    x = _z(4.2)
    u = _t(4.0)
    for j, (a, b) in enumerate(((1500, 380), (1100, 260))):
        f = np.interp(u, (0, 4.0), (a, b))
        c = np.cumsum(f) / SR
        n = _noise(len(u), 20, 130)
        _add(x, .05 + .5 * j, n * sin(2 * pi * c) * np.hanning(len(u)), .8 if j == 0 else .6)
    for i in range(9):
        _add(x, .3 + .36 * i, _ping(1900 - 130 * i, .5, 9, (1, .1, .02)), .07)
    return FX._norm(x) * _env(len(x), .01, .6)


def warmscrew():
    """The warm air finds the way up: a whirl that climbs and climbs."""
    x = _z(3.4)
    u = _t(3.2)
    f = 70 * 2 ** (np.interp(u, (0, 3.2), (0, 2.4)))
    p = 2 * pi * np.cumsum(f) / SR
    w = .6 + .4 * sin(2 * pi * np.cumsum(np.interp(u, (0, 3.2), (3, 11))) / SR)
    _add(x, .02, (sin(p) + .4 * sin(1.5 * p)) * w * np.interp(u, (0, .4, 2.8, 3.2), (0, .7, 1, 0)), .55)
    _add(x, .02, _noise(len(u), 250, 1500) * w * np.interp(u, (0, 2.8, 3.2), (.1, 1, 0)), .55)
    return FX._norm(x) * _env(len(x), .004, .3)


def balloonup():
    """A rubber squeak, a rope goes tight: twang, and up."""
    x = _z(2.2)
    u = _t(.38)
    _add(x, .02, sin(2 * pi * np.cumsum(np.interp(u, (0, .2, .38), (520, 760, 610)) * (1 + .05 * sin(2 * pi * 44 * u))) / SR) * np.hanning(len(u)), .45)
    _add(x, .45, _ping(165, .7, 7, (1, .6, .35)), .8)
    _add(x, .60, _swell(1.4, 250, 1400), .55)
    return FX._norm(x) * _env(len(x), .003, .3)


def mudcracks():
    """Dry mud: small cracks run away over the ground; one fly."""
    x = _z(3.0)
    s = .03
    while s < 2.2:
        _add(x, s, _hit(R.uniform(.02, .05), 500, 2600, 80), R.uniform(.3, .9))
        s += R.exponential(.09) + .015
    u = _t(1.5)
    f = 178 + 14 * sin(2 * pi * 1.3 * u)
    _add(x, 1.3, np.tanh(2 * sin(2 * pi * np.cumsum(f) / SR)) * np.hanning(len(u)) * (.6 + .4 * sin(2 * pi * 2.1 * u)), .13)
    return FX._norm(x) * _env(len(x), .002, .3)


def dominoes():
    """Three heavy pieces: clack... clack... clack, and the light goes out."""
    x = _z(2.3)
    for i, s in enumerate((.05, .55, 1.05)):
        _add(x, s, _wood(.12, 1.), 1.)
        _add(x, s, _boom(120 - 18 * i, .3, 16), .55)
    u = _t(.6)
    _add(x, 1.25, sin(2 * pi * np.cumsum(np.interp(u, (0, .6), (900, 160))) / SR) * np.exp(-4 * u), .28)
    return FX._norm(x) * _env(len(x), .002, .3)


def fevercup():
    """An ocean with a fever: the thermometer climbs, a slow sick gurgle."""
    x = _z(3.0)
    u = _t(1.6)
    _add(x, .05, sin(2 * pi * np.cumsum(np.interp(u, (0, 1.6), (300, 980))) / SR) * np.interp(u, (0, .1, 1.4, 1.6), (0, .8, 1, 0)), .32)
    _add(x, 1.62, _bellm(1320, .9, 5), .30)
    for s, a, b in ((.3, 80, 150), (1.0, 95, 170), (2.0, 70, 160), (2.35, 90, 200)):
        _add(x, s, _blip(a, b, .34), .75)
    return FX._norm(x) * _env(len(x), .004, .3)


def firsttink():
    """One drop on tin after ninety nights."""
    x = _z(1.5)
    _add(x, .03, _ping(1480, 1.1, 5.5, (1, .42, .2)), .9)
    _add(x, .03, _hit(.03, 1500, 5000, 90), .5)
    return FX._norm(x) * _env(len(x), .001, .4)


def tinrain():
    """Ten drops, twenty, a roof full."""
    x = _z(3.4)
    s, i = .05, 0
    while s < 3.0:
        _add(x, s, _ping(1050 + 95 * int(R.integers(0, 9)), .32, 15, (1, .4, .2)), R.uniform(.25, .75))
        s += max(.018, .30 * np.exp(-s * 1.1))
        i += 1
    return FX._norm(x) * _env(len(x), .002, .5)


def skyback():
    """It is back: a held breath, the bolt, the whole sky, thunder that rolls from one shore to the other, and a chord like sunrise."""
    x = _z(6.4)
    _add(x, .02, closebolt(), 1.)
    for s in (.24, .62, .87, 1.32, 1.72, 2.02, 2.52, 2.92):
        _add(x, s, _tck(1.), .8)
        _add(x, s + .02, _hit(.5, 80, 1100, 8), .40)
    _add(x, 1.2, _far(5.0), .9)
    for i, f in enumerate((131, 196, 262, 330, 392, 523)):
        u = _t(4.6)
        _add(x, .9 + .07 * i, (sin(2 * pi * f * u) + .3 * sin(4 * pi * f * u)) * np.interp(u, (0, 1.0, 3.0, 4.6), (0, 1, .7, 0)), .13)
    return FX._norm(np.tanh(1.15 * x)) * _env(len(x), .001, 1.0)


def potparty():
    """A village beats pots and pans for joy."""
    x = _z(3.6)
    for i in range(30):
        s = .05 + .112 * i + R.uniform(-.012, .012)
        _add(x, s, _ping((520, 690, 830, 1040, 390)[(i * 3) % 5], .22, 18, (1, .5, .3)), .5 * (1 if i % 4 else 1.4))
        if i % 4 == 0:
            _add(x, s, _boom(95, .25, 16), .7)
    return FX._norm(x) * _env(len(x), .003, .4)


def refwhistle():
    """A referee in space: prrrt!"""
    x = _z(1.0)
    u = _t(.62)
    f = 2050 + 210 * np.sign(sin(2 * pi * 27 * u))
    _add(x, .02, (sin(2 * pi * np.cumsum(f) / SR) + .15 * _noise(len(u), 1500, 3200)) * np.interp(u, (0, .03, .5, .62), (0, 1, 1, 0)), .55)
    return FX._norm(x) * _env(len(x), .003, .2)


def drumroll():
    """The drum roll before the winner."""
    x = _z(2.4)
    s = .02
    while s < 2.0:
        _add(x, s, _hit(.07, 160, 1500, 38), .30 + .45 * s / 2)
        s += .036
    _add(x, 2.03, _hit(.4, 120, 1800, 9), 1.)
    _add(x, 2.03, _ping(2400, .3, 9, (1, .7, .5)), .10)
    return FX._norm(x) * _env(len(x), .003, .1)


def cloudcrowd():
    """A stadium full of clouds: soft and very happy."""
    x = _z(3.6)
    for j in range(26):
        d = R.uniform(.6, 1.5)
        u = _t(d)
        f = R.uniform(230, 520) * (1 + .35 * np.sin(pi * u / d))
        p = 2 * pi * np.cumsum(f * (1 + .012 * sin(2 * pi * 6 * u + j))) / SR
        _add(x, R.uniform(.02, 2.0), (sin(p) + .3 * sin(2 * p)) * np.hanning(len(u)), .20)
    u = _t(3.4)
    _add(x, .03, _noise(len(u), 350, 1600) * np.interp(u, (0, .4, 2.2, 3.4), (0, 1, .7, 0)), .50)
    return FX._norm(x) * _env(len(x), .005, .6)


def metalhum():
    """The hum before a bolt: thin, on metal, with small sparks; it gets higher."""
    x = _z(2.8)
    u = _t(2.6)
    f = np.interp(u, (0, 2.6), (116, 168))
    p = 2 * pi * np.cumsum(f) / SR
    _add(x, .02, (sin(p) + .6 * sin(3 * p) + .4 * sin(5 * p) + .25 * sin(9 * p)) * np.interp(u, (0, 2.3, 2.6), (.1, 1, 0)), .30)
    s = .3
    while s < 2.4:
        _add(x, s, _hit(.018, 1800, 5200, 120), R.uniform(.2, .55))
        s += R.exponential(.12) + .02
    return FX._norm(x) * _env(len(x), .004, .2)


def polezip():
    """Down the pole: a long falling zip, a bump, a wheel that spins on."""
    x = _z(2.4)
    u = _t(1.45)
    f = np.interp(u, (0, 1.45), (980, 210))
    _add(x, .02, sin(2 * pi * np.cumsum(f * (1 + .02 * sin(2 * pi * 30 * u))) / SR) * np.interp(u, (0, .1, 1.35, 1.45), (0, .8, 1, 0)), .40)
    _add(x, .02, _noise(len(u), 500, 1900) * np.interp(u, (0, 1.4, 1.45), (.2, 1, 0)), .45)
    _add(x, 1.48, _boom(90, .5, 9), 1.)
    for i in range(7):
        _add(x, 1.66 + .055 * i * (1 + .1 * i), _hit(.02, 900, 2600, 90), .40 * (1 - i / 9))
    return FX._norm(x) * _env(len(x), .003, .25)


def forecastjingle():
    """Good evening, here is the weather."""
    x = _z(2.4)
    for i, (s, f) in enumerate(((.02, 523), (.20, 659), (.38, 784), (.56, 1047), (.92, 880), (1.10, 1047))):
        _add(x, s, _ping(f, 1.0, 5, (1, .3, .12)), .55)
        _add(x, s, _ping(f / 2, .7, 7, (1, .4, .1)), .35)
    return FX._norm(x) * _env(len(x), .003, .6)


def mosquitofarewell():
    """A column of fat mosquitoes goes on holiday: they hum a small march."""
    x = _z(3.4)
    for i, (s, f, d) in enumerate(((.03, 392, .30), (.36, 392, .14), (.52, 440, .30), (.86, 392, .30), (1.20, 523, .30), (1.54, 494, .60), (2.20, 392, .95))):
        u = _t(d)
        y = sum(np.tanh(1.8 * sin(2 * pi * f * e * u + 6 * sin(2 * pi * 5 * u) / 5)) for e in (.994, 1., 1.007))
        _add(x, s, y * np.interp(u, (0, .03, d - .04, d), (0, 1, .8, 0)), .15)
    return FX._norm(x) * _env(len(x), .004, .6)


def sandreveal():
    """The desert wind takes the sand away; something old knocks: tok, tok."""
    x = _z(3.8)
    _add(x, .02, _gust(3.5, 220, 1500, .5), .75)
    for s in (1.2, 1.95, 2.02, 2.8):
        _add(x, s, _wood(.09, .9), .55)
    _add(x, .5, _tone((73, 110, 147), 3.0) * np.hanning(int(3.0 * SR)), .30)
    return FX._norm(x) * _env(len(x), .005, .6)


def ringbell():
    """A boxing bell: ding ding ding."""
    x = _z(1.9)
    for s in (.02, .24, .46):
        _add(x, s, _bellm(880, 1.3, 3.2), .6)
    return FX._norm(x) * _env(len(x), .001, .4)


def burntsign():
    """A tiny spark writes its name: tsss-k... and a thread of smoke; far away one soft growl of content."""
    x = _z(3.4)
    u = _t(.62)
    _add(x, .05, _noise(len(u), 1200, 4200) * np.interp(u, (0, .05, .5, .62), (0, .8, 1, 0)) * (.7 + .3 * np.sign(sin(2 * pi * 38 * u))), .50)
    _add(x, .66, _hit(.05, 900, 4200, 70), 1.)
    _add(x, .72, _ping(1760, .9, 6, (1, .2, .05)), .22)
    _add(x, 1.2, _far(2.1), .55)
    return FX._norm(x) * _env(len(x), .003, .5)


NEW = {f.__name__: f for f in (skyflicker, firstflash, closebolt, punchclock, abacus, panthunder, kitefly, skyoff, swampblop, swampburp, moo, hoot, squeezebox, tinsheet, shadowsteps, simmerlake, windguest,
                               doorbang, coldsilk, warmscrew, balloonup, mudcracks, dominoes, fevercup, firsttink, tinrain, skyback, potparty, refwhistle, drumroll, cloudcrowd, metalhum, polezip, forecastjingle,
                               mosquitofarewell, sandreveal, ringbell, burntsign)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-MLMC-"),
            [("oars", .02, -3), ("frogtock", w(0), -8), ("oars", w(1), -8), ("paper", w(2) - .1, -6), ("squeak", w(2, -1), -9), ("spoon", w(3), -10), ("frogsolo", e(3) + .05, -9), ("hush", w(4), -9), ("firstflash", e(4) + .18, 2), ("skyflicker", e(4) + 1.1, -4),
             ("boing", w(5), -9), ("skyflicker", w(6) - .2, -6), ("sting", w(7), -9), ("skyflicker", w(8), -9), ("tapslap", w(8, -1), -10)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-MMC-"),
            [("glasshum", .02, -8), ("tinybell", w(0, -1), -8), ("abacus", w(1) - .1, -3), ("skyflicker", w(1, -1) - .3, -6), ("skyflicker", w(2) - .1, -1), ("skyflicker", g(2, .6), -4), ("blob", w(3), -9), ("squeak", w(3, -1), -9), ("horn", w(4) - .1, -9), ("waves", w(4, 2), -9),
             ("skyflicker", g(4, .55), -7), ("hush", w(5), -8), ("whoosh", w(6), -9), ("limpwheel", g(6, .5), -10), ("splash", e(6) - .2, -9), ("clang", w(7, -1), -7), ("panthunder", e(7) + .12, 0), ("skyflicker", w(8), -7)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LMC-"),
            [("punchclock", .02, -1), ("quill", g(0, .5), -7), ("clock", w(1), -9), ("punchclock", w(1, -1) - .3, -4), ("stamp", w(2), -8), ("skyflicker", w(3) - .1, -7), ("yearsrun", g(3, .3), -9), ("paper", w(4), -7), ("stampno", w(4, -1), -9), ("stamp", w(5) + .1, -8), ("stamp", w(5) + .55, -8),
             ("starsdrop", w(5, 2), -8), ("flop", w(6), -7), ("yawn", w(6, -1), -7), ("coins", w(7, -1), -9), ("moonlaugh", w(8), -11), ("quill", w(8, -1), -7), ("skyflicker", w(9), -8), ("drawer", w(9, -1), -8)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MC-LMC-L"),
            [("kitefly", .02, 0), ("stamp", w(0, -1) - .1, -8), ("boing", w(1), -9), ("skyflicker", w(1, -1), -9), ("tapslap", w(2), -9), ("harp", w(2, -1), -11), ("skyoff", e(2) + .12, 1), ("clock", w(3) - .1, -5), ("tick", w(3, -1), -6), ("crickets", w(4), -7), ("deephum", w(4, -1), -9),
             ("clock", w(5), -8), ("quill", w(5, -1), -8), ("paper", w(6) - .1, -5), ("whoosh", g(6, .4), -9), ("paper", g(6, .6), -6), ("wail", w(7), -10), ("drip", w(7, -1), -8), ("camera", w(8), -9), ("camera", g(8, .45), -10), ("wind", g(8, .6), -9)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LC-MLMLC-MC-L"),
            [("waves", .02, -5), ("frogchoir", w(0, 3), -11), ("squeak", w(1), -8), ("hush", w(1, -1), -9), ("oars", w(2), -9), ("fanfare", w(3), -10), ("boing", w(3, -1), -8), ("clang", w(4, -1), -9), ("skyflicker", w(5), -8), ("clang", w(5, 1), -7), ("clang", w(5, -1), -6),
             ("thud", e(5) + .55 * max(.3, w(6) - e(5)), -4), ("poploud", e(5) + .6 * max(.3, w(6) - e(5)), -8), ("wingbeat", w(6), -7), ("sting", w(6, -1), -9), ("drip", w(7), -9), ("wind", w(8), -9), ("spoon", w(9), -8), ("riser", w(9, -1), -10)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MLMLC-M"),
            [("tick", .30, -3), ("swampblop", .45, 0), ("squeak", w(0), -9), ("swampblop", w(1) - .1, -5), ("bubble", g(1, .5), -8), ("rustle", g(1, .55), -10), ("curtainring", w(2) - .1, -5), ("trumpet", w(2, -1), -12), ("squeak", e(2) + .05, -8), ("curtainring", w(3), -8), ("drywind", g(3, .4), -9),
             ("closebolt", g(3, .72), -14), ("swampblop", w(4), -8), ("abacus", w(5), -9), ("skyflicker", g(5, .5), -9), ("tinybell", w(5, -1), -9), ("blob", w(6), -8), ("frogsolo", w(7), -9), ("swampblop", w(8), -8), ("swampburp", w(8) + .40 * (e(8) - w(8)), 0), ("frogsolo", e(8) + .05, -8)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMMLMLC-LMLM"),
            [("tick", .30, -5), ("tick", .68, -5), ("tick", 1.06, -5), ("stamp", w(0, -1), -9), ("thud", w(1), -8), ("creep", w(2), -10), ("camera", e(2) + .30, -2), ("radarnight", w(3), -9), ("sparkchain", g(3, .5), -11), ("syruppour", w(4), -6), ("squish", w(4, -1), -7), ("pump", w(5), -8), ("gurgle", g(5, .5), -7),
             ("chew", w(6), -8), ("moo", e(6) - .1, -4), ("yearsrun", w(7), -8), ("clock", g(7, .55), -8), ("skyflicker", w(7, -1), -8), ("tick", w(8), -7), ("tinybell", w(8, -1), -9), ("crickets", w(9), -10), ("deephum", w(9, -1), -10), ("tick", w(10), -8), ("hoot", w(10, -1), -2)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LMC-MLC-LM"),
            [("squeezebox", .02, 1), ("curtainring", .25, -8), ("shadowsteps", w(1) - .1, -2), ("hush", w(1, -1), -8), ("tinsheet", w(2) + .25, 0), ("sting", w(2, -1), -10), ("squeak", w(3), -7), ("groan", w(3, -1), -13), ("clap", w(4), -9), ("stamp", w(4, -1), -8), ("silkbang", w(5, -1), -8), ("walltear", e(5) - .15, -8),
             ("firedies", w(6), -7), ("fireball", g(6, .5), -10), ("waves", g(6, .4), -9), ("squeezebox", w(7), -11), ("drip", w(7, -1), -9), ("kitefly", w(8) - .1, -4), ("skyflicker", g(8, .55), -7), ("trumpet", w(9), -11), ("silkbang", w(9, -1), -7)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-MC-"),
            [("whoosh", .20, -5), ("birdsong", .8, -9), ("simmerlake", w(1) - .2, -3), ("duck", w(1, -1), -9), ("simmerlake", w(2) - .1, -2), ("harp", g(2, .55), -11), ("simmerlake", w(3), -5), ("lidcreak", w(3, -1), -7), ("wind", w(4) - .1, -4), ("windguest", g(4, .5), -5), ("windguest", w(5) - .1, -3),
             ("tinybell", w(5, 1), -9), ("splash", w(5, -1), -7), ("riser", w(6), -10), ("shopdoor", w(6, -1), -7), ("doorbang", w(7), 0), ("squeak", w(7, -1), -8), ("bigong", w(8), -7), ("deephum", w(8, -1), -8)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LMLMLLMC-"),
            [("clang", .10, -8), ("hops", w(0, -1), -9), ("coldsilk", w(1) - .2, -1), ("coldsilk", g(1, .55), -6), ("simmerlake", w(2), -7), ("boing", w(2, -1), -9), ("slide", w(3), -9), ("warmscrew", g(3, .5), -1), ("balloonup", w(4) - .1, -1), ("squeak", w(4, -1), -8), ("wind", w(5), -8), ("balloonup", w(5, 1), -8), ("spaceping", g(5, .6), -9),
             ("spaceping", g(5, .8), -10), ("scream", w(6), -9), ("wind", w(6, -1), -8), ("warmscrew", w(7) - .1, -6), ("firstflash", g(7, .6), -4), ("closebolt", w(7, -1), -7), ("clock", w(8), -9), ("skyflicker", w(8, 1), -5), ("skyflicker", w(9), -6), ("deephum", w(9, -1), -9)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLC-MLC-"),
            [("mudcracks", .02, 0), ("paper", w(0, -1), -9), ("mudcracks", w(1), -5), ("sandrun", w(1, -1), -8), ("creep", w(2) - .1, -6), ("sting", w(2, -1), -9), ("deephum", w(3), -8), ("bubble", w(3, 2), -9), ("fevercup", g(3, .5), -2), ("twist", w(4), -9),
             ("squeak", w(4, -1), -8), ("wind", w(5) - .1, -5), ("whoosh", g(5, .4), -8), ("coldpot", w(6) - .1, -5), ("ding", w(6, -1), -8), ("dominoes", w(7) + .25 * (e(7) - w(7)), -1), ("laugh", w(8), -9), ("wheeltown", w(8, -1), -9), ("drywind", w(9) - .1, -5), ("crickets", w(9, -1), -9)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LC-MLC-C-L"),
            [("kitefly", .02, -2), ("frogtock", w(0, -1), -10), ("sleepbreath", w(1), -7), ("chalksum", w(2) - .1, -4), ("clock", w(2, -1), -8), ("moonsteps", w(3) - .1, -6), ("firsttink", w(4) + .24, 3), ("boing", w(4, -1), -9), ("firsttink", g(5, .38), -1), ("tinrain", g(5, .5), -2), ("wallrise", w(6), -9), ("deephum", w(6, -1), -7),
             ("slowheart", w(7) - .1, -2), ("riser", w(7, -1), -10), ("skyback", w(8) - .22, 3), ("potparty", g(8, .55), -4), ("cheer", w(8, -1), -10), ("waves", w(9), -7), ("skyflicker", w(9, 2), -6), ("buoybell", w(9, -1), -9)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LLMM"),
            [("cloudcrowd", .02, 0), ("trumpet", w(0, 1), -10), ("refwhistle", g(1, .5), -8), ("spaceping", w(1), -8), ("skyflicker", g(1, .55), -8), ("hush", w(2), -9), ("creep", w(2, -1), -10), ("skyflicker", w(3), -5), ("rumble", w(3, -1), -8), ("capsplat", w(4) + .15, -8), ("teeth", w(4, -1), -9), ("drumroll", e(4) + .05, -2),
             ("silkbang", w(5) + .45 * (e(5) - w(5)), -5), ("fanfare", w(5, -1), -5), ("cloudcrowd", w(5, -1), -2), ("firstflash", e(5) - .3, -7), ("clang", w(6), -9), ("drip", w(6, -1), -9), ("skyflicker", w(7) - .1, -3), ("skyflicker", g(7, .45), -4), ("cloudcrowd", w(7, -1), -9), ("unroll", w(8), -6), ("cheer", w(8, -1), -10)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMC-MLM"),
            [("wind", .02, -5), ("clang", w(0, 2), -9), ("skyflicker", w(1) - .1, -7), ("echo", w(1, -1), -10), ("metalhum", w(2) - .15, 0), ("closebolt", w(3) - .15, -2), ("fireball", w(3, 2), -10), ("sizzle", g(3, .55), -7), ("drip", w(3, -1), -9), ("polezip", w(4) - .1, -1), ("doorbang", w(5) - .1, -6), ("closebolt", w(5, 1), -10),
             ("rainfall", g(5, .5), -7), ("lidslam", w(5, -1), -7), ("rainfall", w(6) - .1, -10), ("quill", w(6, -1), -9), ("forecastjingle", w(7) - .1, -4), ("stamp", g(7, .45), -8), ("windoffice", g(7, .55), -10), ("tinybell", w(7, -1), -9), ("forecastjingle", w(8), -5), ("silkbang", w(8, -1), -7)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMC-MLC-"),
            [("harbourdawn", .02, 0), ("jingle", w(0) + .70 * (e(0) - w(0)), -5), ("pfff", w(1), -9), ("spoon", w(1, -1), -10), ("waves", w(2), -9), ("skyflicker", w(2, -1), -10), ("deskbell", g(3, .28), -7), ("deskbell", g(3, .48), -7), ("deskbell", g(3, .68), -8), ("deskbell", g(3, .88), -8), ("moonblink", w(4), -9), ("firstflash", w(4, -1), -9),
             ("paper", w(5), -8), ("harp", w(5, -1), -11), ("mosquitofarewell", w(6) + .1, -4), ("quill", g(6, .55), -6), ("sandreveal", w(7) - .2, 0), ("skeleton", g(7, .5), -7), ("smallroar", w(7, -1), -10), ("ringbell", w(8), -4), ("stonebook", w(9) + .5 * (e(9) - w(9)), -5), ("paper", w(10), -7), ("sting", w(10, -1), -10),
             ("burntsign", e(10) + .1 + .36 * max(1., T.dur - e(10)), 2)])


SCENES = {f"h{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
