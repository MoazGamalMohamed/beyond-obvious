"""Story sounds of film 36, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

Lanes of glass that hum, a policeman who snores through his whistle, a radar flash, ropes that sing, a rubber stamp as big as a man, a dot that winks, a pancake that flips, a car lift, a push that never
stops, six hours of silence with one cricket, ice with prisoners, signs on small wheels, a road without sound, twenty telescopes that turn, a splash of comet, a switch that puts out a whole road, ten
thousand small bells, an old radio beep, a strange policeman's whistle, a paper that is torn, and under the street: tick, tick, tick. The rest comes from films 5 to 35."""
import numpy as np
import sfx as FX
import f35_sound                                                   # registers the sounds of films 5 to 35 as well
from f32_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _gust, _boom

SR = FX.SR
R = np.random.default_rng(36000)
sin, pi = np.sin, np.pi


def _tone(f, d, a=.05, r=None, vib=0.):
    """A plain warm tone with two overtones; f = number or curve ((time, Hz), ...)."""
    u = _t(d)
    g = np.interp(u, [p[0] for p in f], [p[1] for p in f]) if isinstance(f, (list, tuple)) else np.full(len(u), float(f))
    ph = 2 * pi * np.cumsum(g * (1 + vib * sin(2 * pi * 5.5 * u))) / SR
    r = d * .5 if r is None else r
    return (sin(ph) + .28 * sin(2 * ph) + .10 * sin(3 * ph)) * np.interp(u, (0, a, max(a + .01, d - r), d), (0, 1, .85, 0))


def lanes():
    """Eight lanes of glass hum: a chord that turns round the lamp."""
    d = 3.6
    u = _t(d)
    x = 0 * u
    for i, f in enumerate((131, 165, 196, 247, 294, 330, 392, 494)):
        x = x + (.42 - .035 * i) * sin(2 * pi * f * u + i) * (.55 + .45 * sin(2 * pi * (.9 - .08 * i) * u + 1.9 * i))
    return FX._norm(x * np.interp(u, (0, .6, 2.6, d), (0, 1, .8, 0)))


def whistlesnore():
    """He sleeps with the whistle in his mouth: a breath in, and out comes a tiny tired trill."""
    d = 2.8
    u = _t(d)
    x = _noise(len(u), 110, 520) * np.interp(u, (0, .8, 1.15, 1.25), (0, .8, .5, 0))
    e = np.interp(u, (1.35, 1.6, 2.3, 2.7), (0, .8, .5, 0))
    f = 1150 + 60 * np.sign(sin(2 * pi * 13 * u)) - 90 * (u - 1.4)
    return FX._norm(x + .35 * sin(2 * pi * np.cumsum(f) / SR) * e + .25 * _noise(len(u), 700, 1500) * e)


def radarflash():
    """The radar takes its picture: a charge that climbs, clack, and the flash dies away."""
    x = _z(1.5)
    _add(x, 0, _tone(((0, 500), (.34, 1450)), .36, .2, .02), .25)
    _add(x, .36, _hit(.05, 300, 2600, 60), 1.)
    _add(x, .40, _boom(70, .5, 8), .6)
    _add(x, .40, _noise(int(SR * .9), 500, 2400) * np.exp(-_t(.9) * 6), .45)
    return FX._norm(x)


def printout():
    """The little printer of the police: a fast rattle, a tear."""
    x = _z(1.5)
    for i in range(20):
        _add(x, .02 + .048 * i, _hit(.026, 420, 2000, 130), .45 + .2 * (i % 3 == 0))
    _add(x, 1.05, _noise(int(SR * .3), 600, 2600) * _env(int(SR * .3), .05, .3), .6)
    return FX._norm(x)


def tockcity():
    """From one town to the next in one tick: tock, whoosh, tock, whoosh."""
    x = _z(2.7)
    for i in range(3):
        _add(x, .05 + .9 * i, _wood(.12), 1.)
        _add(x, .10 + .9 * i, _noise(int(SR * .5), 250, 1500) * _env(int(SR * .5), .25, .5), .35)
    return FX._norm(x)


def sunropes():
    """The ropes of the Sun: eight strings are plucked, low to high."""
    x = _z(2.8)
    for i, f in enumerate((73, 98, 110, 147, 165, 196, 220, 294)):
        _add(x, .05 + .16 * i, sin(2 * pi * f * _t(1.4)) * np.exp(-_t(1.4) * 2.8) + .3 * sin(2 * pi * 2.01 * f * _t(1.4)) * np.exp(-_t(1.4) * 5), .5)
    return FX._norm(x)


def ropeslip():
    """A loop goes tight, sings, slips... and falls on the road."""
    x = _z(2.4)
    _add(x, .0, _creak(.7, 180, 420), .7)
    _add(x, .55, _tone(((0, 240), (.45, 620)), .5, .05, .05), .5)
    _add(x, 1.02, _hit(.05, 500, 2400, 70), .9)
    _add(x, 1.05, _noise(int(SR * .35), 300, 1800) * np.exp(-_t(.35) * 9), .5)
    for i in range(4):
        _add(x, 1.55 + .11 * i, _hit(.07, 120, 700, 45), .6 - .1 * i)
    return FX._norm(x)


def bigstamp():
    """A stamp as big as a man: a breath, a fall, and the desk jumps."""
    x = _z(1.5)
    _add(x, 0, _noise(int(SR * .35), 200, 900) * _env(int(SR * .35), .3, .05), .3)
    _add(x, .36, _boom(62, .8, 6), 1.)
    _add(x, .36, _wood(.25), .8)
    for i in range(6):
        _add(x, .48 + .07 * i, _hit(.03, 500, 1900, 100), .3 - .04 * i)
    return FX._norm(x)


def rubout():
    """A rubber on paper: left, right, left, right, crumbs."""
    x = _z(1.7)
    for i in range(9):
        k = int(SR * .15)
        _add(x, .02 + .17 * i, _noise(k, 350, 1500 + 250 * (i % 2)) * np.sin(np.linspace(0, pi, k)), .7)
    return FX._norm(x)


def pageturn():
    """A page as large as a sail goes over."""
    d = 1.9
    u = _t(d)
    x = _noise(len(u), 120, 900) * np.interp(u, (0, .6, 1.25, 1.4), (0, .7, 1, 0)) * (.8 + .2 * sin(2 * pi * 9 * u))
    _add(x, 1.32, _boom(75, .5, 9), .7)
    _add(x, 1.32, _noise(int(SR * .3), 200, 1200) * np.exp(-_t(.3) * 10), .5)
    return FX._norm(x)


def islandsea():
    """A calm night sea at a beach, one far drum: a messenger comes."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 160, 1100) * (np.interp(u, (0, 1.1, 1.9, 2.9, d), (0, .8, .25, .75, 0)))
    for s in (.35, .95, 1.25, 2.15, 2.75, 3.05):
        _add(x, s, _boom(88, .5, 8), .5)
    return FX._norm(x)


def dotwink():
    """A dot shines, fades, shines: a tone that swells and goes, three times."""
    d = 3.9
    u = _t(d)
    e = np.clip(.5 - .5 * np.cos(2 * pi * u / 1.3), 0, 1) ** 1.6
    return FX._norm((sin(2 * pi * 523 * u) + .4 * sin(2 * pi * 659 * u) + .15 * sin(2 * pi * 1046 * u)) * e)


def tenlamps():
    """Ten small lamps come on, one after the other, and go out again."""
    x = _z(2.4)
    for i in range(10):
        f = 330 * 2 ** (i * 2 / 12)
        _add(x, .03 + .09 * i, _tone(f, .28, .01, .24), .5)
        _add(x, 1.25 + .09 * i, _tone(330 * 2 ** ((9 - i) * 2 / 12), .22, .01, .19), .3)
    return FX._norm(x)


def pancakeflip():
    """Hiss, hup, turn, turn, plap."""
    x = _z(1.9)
    _add(x, 0, _noise(int(SR * .5), 900, 2600) * _env(int(SR * .5), .05, .3), .25)
    _add(x, .42, _tone(((0, 260), (.18, 520)), .2, .02, .08), .5)
    for i in range(4):
        _add(x, .62 + .17 * i, _noise(int(SR * .13), 220, 900) * np.sin(np.linspace(0, pi, int(SR * .13))), .35)
    _add(x, 1.36, _hit(.09, 140, 1100, 38), 1.)
    _add(x, 1.42, _noise(int(SR * .4), 900, 2600) * np.exp(-_t(.4) * 6), .3)
    return FX._norm(x)


def scalepans():
    """Marbles drop into a pan, the balance gives way with a creak."""
    x = _z(2.8)
    for i, s in enumerate((.05, .3, .5, .72, .95, 1.15, 1.4, 1.65, 1.9)):
        _add(x, s, _ping(880 + 60 * (i % 3), .25, 14), .35)
        _add(x, s, _hit(.03, 500, 2000, 90), .35)
    _add(x, .6, _creak(.8, 210, 300), .3)
    _add(x, 1.7, _creak(.9, 260, 190), .4)
    return FX._norm(x)


def carlift():
    """A car lift goes up: air, a low motor, a clunk at the top."""
    d = 2.6
    u = _t(d)
    x = _noise(len(u), 300, 1500) * np.interp(u, (0, .15, 1.9, 2.05), (0, .4, .3, 0))
    x = x + .6 * sin(2 * pi * np.cumsum(np.interp(u, (0, 2), (62, 96))) / SR) * np.interp(u, (0, .3, 1.9, 2.05), (0, 1, 1, 0))
    _add(x, 2.03, _hit(.12, 120, 900, 30), 1.)
    return FX._norm(x)


def softpush():
    """A push that never stops: a rolling ball that starts from nothing and gets faster."""
    d = 3.4
    u = _t(d)
    f = 1.2 + 13 * (u / d) ** 2
    ph = 2 * pi * np.cumsum(f) / SR
    x = _noise(len(u), 70, 420) * (.55 + .45 * np.maximum(0, sin(ph))) * np.interp(u, (0, 2.9, d), (.05, 1, 0))
    return FX._norm(x + .35 * sin(2 * pi * np.cumsum(np.interp(u, (0, d), (74, 150))) / SR) * np.interp(u, (0, 2.8, d), (0, .8, 0)))


def cometjets():
    """A comet's gas hisses out in three places."""
    d = 2.8
    u = _t(d)
    x = _noise(len(u), 500, 2300) * np.interp(u, (0, .2, 2.2, d), (0, .6, .5, 0)) * (.75 + .25 * sin(2 * pi * 2.2 * u))
    x = x + _noise(len(u), 120, 500) * np.interp(u, (0, .5, 2.3, d), (0, .8, .6, 0))
    return FX._norm(x)


def scanline():
    """A light goes over the stone: a thin tone goes up and down; nothing answers."""
    d = 2.6
    u = _t(d)
    f = 420 + 260 * (.5 - .5 * np.cos(2 * pi * u / d))
    x = sin(2 * pi * np.cumsum(f) / SR) * np.interp(u, (0, .2, 2.2, d), (0, .7, .6, 0))
    _add(x, 2.3, _hit(.04, 300, 1200, 80), .5)
    return FX._norm(x)


def dishturn():
    """A dish as wide as a valley turns: gears, a long low groan, a stop."""
    d = 3.2
    x = _z(d)
    _add(x, 0, _creak(2.2, 74, 98), .8)
    for i in range(14):
        _add(x, .1 + .17 * i, _hit(.05, 160, 800, 60), .28)
    _add(x, 2.55, _boom(52, .6, 6), .8)
    return FX._norm(x)


def longquiet():
    """Six hours of nothing: a paper that runs, and far away one cricket."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 300, 900) * .12 * np.interp(u, (0, .3, 3.4, d), (0, 1, 1, 0))
    for s in (1.1, 1.24, 1.38, 2.7, 2.84, 2.98):
        k = _t(.09)
        _add(x, s, sin(2 * pi * 2350 * k) * np.sin(pi * k / .09) * (.5 + .5 * np.sign(sin(2 * pi * 60 * k))), .30)
    return FX._norm(x)


def coldvault():
    """The door of the cold store: a wheel, a sigh of cold air, frost that creaks."""
    x = _z(2.8)
    for i in range(5):
        _add(x, .02 + .09 * i, _hit(.04, 300, 1500, 70), .5)
    _add(x, .55, _noise(int(SR * 1.7), 200, 1500) * _env(int(SR * 1.7), .3, 1.2), .6)
    _add(x, .5, _creak(1.1, 120, 150), .5)
    for s in R.uniform(1.4, 2.6, 9):
        _add(x, s, _ping(R.uniform(900, 1700), .15, 26), .18)
    return FX._norm(x)


def worldchip():
    """A rock strikes a small world: a thud under everything, then ice splinters that go away."""
    x = _z(3.2)
    _add(x, .02, _boom(46, 1.6, 2.6), 1.)
    _add(x, .02, _noise(int(SR * .7), 100, 1400) * np.exp(-_t(.7) * 6), .8)
    for i, s in enumerate(np.sort(R.uniform(.15, 2.9, 34))):
        _add(x, s, _ping(R.uniform(700, 1900), .22, 18), .26 * (1 - s / 3.4))
    return FX._norm(x)


def bubblejail():
    """In the ice: small bubbles that knock from inside."""
    x = _z(2.8)
    for s in np.sort(R.uniform(.05, 2.5, 26)):
        _add(x, s, _blip(R.uniform(420, 900), R.uniform(900, 1300), .05), R.uniform(.2, .5))
    return FX._norm(x + .12 * _tone(196, 2.8, .8, 1.2))


def rayrain():
    """Rays go through: fast thin strokes from all sides, each leaves a grain of tone."""
    x = _z(3.0)
    for i, s in enumerate(np.sort(R.uniform(.02, 2.6, 22))):
        _add(x, s, _tone(((0, 1500), (.09, 600)), .10, .005, .06), .22)
        _add(x, s + .09, _ping(523 * 2 ** (R.integers(0, 6) * 2 / 12), .35, 9), .28)
    return FX._norm(x)


def mumusigh():
    """One very soft sigh."""
    d = 2.2
    u = _t(d)
    x = _noise(len(u), 180, 900) * np.interp(u, (0, .5, .75, 1.0, d), (0, .4, .1, .9, 0))
    return FX._norm(x + .5 * sin(2 * pi * np.cumsum(np.interp(u, (0, .9, d), (300, 330, 190))) / SR) * np.interp(u, (0, .85, 1.05, d), (0, 0, .5, 0)))


def signwheels():
    """Street signs walk away on small wheels, squeaking, and stop at once."""
    x = _z(2.2)
    for i in range(16):
        _add(x, .03 + .10 * i, _hit(.04, 250, 1200, 70), .4)
        if i % 3 == 0:
            _add(x, .05 + .10 * i, _tone(((0, 760 + 40 * (i % 4)), (.12, 940)), .13, .02, .05), .22)
    _add(x, 1.72, _wood(.10), .9)
    return FX._norm(x)


def giantthrow():
    """The giant: a very low turn, then a sling that lets go."""
    d = 3.6
    u = _t(d)
    x = sin(2 * pi * np.cumsum(np.interp(u, (0, 1.7, 2.0, d), (48, 60, 92, 70))) / SR) * np.interp(u, (0, .8, 2.1, 3.2, d), (0, .9, 1, .2, 0))
    x = x + _noise(len(u), 150, 1300) * np.interp(u, (1.3, 2.0, 2.2, 3.5), (0, .9, .8, 0))
    return FX._norm(x + .25 * sin(2 * pi * np.cumsum(np.interp(u, (1.6, 2.1, d), (180, 560, 240))) / SR) * np.interp(u, (1.6, 2.1, 3.3), (0, 1, 0)))


def darkroad():
    """The road between the stars: almost nothing, one tone very far below."""
    d = 4.2
    u = _t(d)
    return FX._norm((sin(2 * pi * 65.4 * u) + .5 * sin(2 * pi * 98.2 * u) + .2 * sin(2 * pi * 130.6 * u)) * np.interp(u, (0, 1.6, 2.8, d), (0, 1, .8, 0)) + .04 * _noise(len(u), 200, 700))


def warmlight():
    """A small light that grows and grows: a chord opens from one tone."""
    d = 4.0
    u = _t(d)
    x = 0 * u
    for i, f in enumerate((131, 196, 262, 330, 392, 523)):
        x = x + (.5 - .05 * i) * sin(2 * pi * f * u) * np.interp(u, (.45 * i, .45 * i + 1.0, 3.3, d), (0, 1, 1, 0))
    return FX._norm(x)


def scopesturn():
    """Fifteen telescopes turn at once: a wave of small brass clicks."""
    x = _z(1.9)
    for i in range(24):
        _add(x, .05 + .055 * i, _hit(.03, 420, 1900, 95), .55)
        if i % 4 == 0:
            _add(x, .05 + .055 * i, _ping(640 + 12 * i, .3, 12), .2)
    return FX._norm(x)


def sandglass():
    """An hourglass goes over; the sand is in a hurry."""
    d = 2.8
    x = _z(d)
    _add(x, .0, _creak(.45, 160, 230), .5)
    _add(x, .5, _wood(.16), .9)
    k = int(SR * 2.1)
    _add(x, .62, _noise(k, 700, 2400) * _env(k, .1, .5), .35)
    return FX._norm(x)


def flybuzz():
    """A fly: here, there, on the whistle."""
    d = 2.2
    u = _t(d)
    f = 205 + 28 * sin(2 * pi * 1.3 * u) + 14 * sin(2 * pi * 4.1 * u)
    ph = 2 * pi * np.cumsum(f) / SR
    x = (sin(ph) + .6 * sin(2 * ph) + .35 * sin(3 * ph)) * (.4 + .6 * np.abs(sin(2 * pi * .8 * u))) * np.interp(u, (0, .1, 1.3, 1.36, 1.6, 2.1, d), (0, 1, 1, 0, 0, .8, 0))
    return FX._norm(x)


def wheelpump():
    """Pff, pff, pff, the wheel gets fat, squeak, and it is off."""
    x = _z(3.2)
    for i in range(6):
        k = int(SR * .24)
        _add(x, .03 + .34 * i, _noise(k, 250 + 60 * i, 1500 + 80 * i) * np.sin(np.linspace(0, pi, k)), .7)
        _add(x, .22 + .34 * i, _hit(.03, 300, 1200, 90), .3)
    _add(x, 2.1, _creak(.3, 420, 640), .5)
    k = int(SR * .75)
    _add(x, 2.42, _noise(k, 400, 1900) * _env(k, .02, .7), .8)
    _add(x, 2.42, _tone(((0, 700), (.35, 980), (.7, 420)), .72, .02, .2, .03), .35)
    return FX._norm(x)


def cometsplash():
    """The one with the tail: a truck through a puddle, but the puddle is light."""
    d = 2.8
    u = _t(d)
    x = _noise(len(u), 200, 1900) * np.interp(u, (0, .8, 1.05, d), (0, .4, 1, 0)) ** 1.3
    for s in np.sort(R.uniform(.9, 2.6, 22)):
        _add(x, s, _blip(R.uniform(500, 900), R.uniform(900, 1500), .06), .22)
    return FX._norm(x + .5 * _tone(((0, 92), (1., 130), (d, 70)), d, .7, 1.4))


def assemble():
    """A telescope puts itself together: tube, rings, mirror, eight screws."""
    x = _z(2.8)
    for i, s in enumerate((.05, .35, .55, .85)):
        _add(x, s, _hit(.08, 180 + 60 * i, 1300, 45), .8)
        _add(x, s, _ping(330 * 2 ** (i * 3 / 12), .5, 7), .3)
    for i in range(8):
        _add(x, 1.15 + .10 * i, _hit(.025, 600, 2100, 120), .5)
    _add(x, 2.1, _creak(.4, 200, 260), .4)
    _add(x, 2.45, _ping(784, .35, 7), .4)
    return FX._norm(x)


def thirdpass():
    """The fastest: silence, and then it was already here."""
    d = 2.6
    u = _t(d)
    x = _noise(len(u), 140, 2000) * np.interp(u, (0, .5, .72, .95, d), (0, .15, 1, .45, 0))
    x = x + .8 * sin(2 * pi * np.cumsum(np.interp(u, (0, .65, .8, d), (420, 460, 250, 180))) / SR) * np.interp(u, (0, .5, .7, 1., d), (0, .15, 1, .4, 0))
    for i, f in enumerate((392, 494, 587, 740)):
        _add(x, .82 + .07 * i, _ping(f, 1.2, 2.6), .28)
    return FX._norm(x)


def roadlampsoff():
    """A main switch; then lamp after lamp goes out towards us; last the great one."""
    x = _z(3.2)
    _add(x, .0, _creak(.35, 150, 120), .5)
    _add(x, .38, _hit(.14, 90, 900, 26), 1.)
    for i in range(7):
        _add(x, .75 + .24 * i, _hit(.05, 200, 1100, 55), .65)
        _add(x, .75 + .24 * i, _tone(((0, 300), (.18, 150)), .2, .01, .12), .3)
    _add(x, 2.5, _tone(((0, 130), (.6, 48)), .65, .02, .5), .9)
    return FX._norm(x)


def tenthousand():
    """Ten thousand travellers without lamps: very small bells, more and more, far and near."""
    d = 4.6
    x = _z(d)
    S_ = (523, 587, 659, 784, 880, 1047, 1175)
    for s in np.sort(d * .93 * R.random(210) ** .55):
        _add(x, min(s, d - .5), _ping(S_[R.integers(0, 7)], .42, 9), R.uniform(.03, .20))
    return FX._norm(x)


def matchlit():
    """A match: scratch, flare, a small flame."""
    x = _z(1.4)
    _add(x, 0, _noise(int(SR * .16), 700, 2600) * _env(int(SR * .16), .1, .05), .7)
    k = int(SR * 1.1)
    _add(x, .17, _noise(k, 250, 1700) * np.exp(-_t(1.1) * 3.4)[:k], .8)
    return FX._norm(x)


def openeye():
    """A small craft that waits: a slow hum; then its eye opens: two notes."""
    x = _z(2.8)
    _add(x, 0, _tone(110, 2.8, .6, 1.), .35)
    _add(x, 1.35, _hit(.05, 250, 1300, 60), .5)
    _add(x, 1.42, _tone(392, .5, .03, .4), .4)
    _add(x, 1.72, _tone(587, .9, .03, .8), .4)
    return FX._norm(x)


def oldradio():
    """A very old radio, very far away: beep... beep-beep... beep, in soft wind."""
    d = 3.6
    u = _t(d)
    x = _noise(len(u), 300, 1300) * .16 * np.interp(u, (0, .5, 3., d), (0, 1, 1, 0))
    for s, k in ((.35, .22), (1.15, .10), (1.35, .10), (2.2, .30)):
        _add(x, s, _tone(690, k, .01, .03), .5)
        _add(x, s + .28, _tone(690, k, .01, .03), .14)
    return FX._norm(x)


def aliencop():
    """A policeman somewhere else: a whistle with two throats, and a hop, hop on soft feet."""
    d = 2.2
    u = _t(d)
    e = np.interp(u, (0, .04, .5, .56, .66, .70, 1.25, 1.35), (0, 1, 1, 0, 0, 1, 1, 0))
    t = np.sign(sin(2 * pi * 17 * u))
    x = (sin(2 * pi * np.cumsum(830 + 45 * t) / SR) + .7 * sin(2 * pi * np.cumsum(1040 - 60 * t) / SR)) * e * .6
    for i in range(4):
        _add(x, 1.3 + .2 * i, _blip(130, 260, .12), .8)
    return FX._norm(x)


def goldgroove():
    """A golden record turns: under the crackle two voices that hum."""
    d = 3.4
    u = _t(d)
    x = _noise(len(u), 400, 1500) * .07
    for s in R.uniform(.1, 3.2, 26):
        _add(x, s, _hit(.008, 500, 2200, 260), R.uniform(.1, .35))
    for f, p in ((220, 0), (277.2, 1.)):
        x = x + .4 * sin(2 * pi * f * u + .9 * sin(2 * pi * 5 * u)) * np.interp(u, (.3 * (1 + p), 1. + .3 * p, 2.7, d), (0, 1, .9, 0))
    return FX._norm(x)


def bigrip():
    """A long paper is torn in two, and then a flock of scraps flies up."""
    x = _z(2.5)
    k = int(SR * .6)
    _add(x, .02, _noise(k, 500, 2500) * np.linspace(.5, 1, k) * (.6 + .4 * np.sign(sin(2 * pi * 46 * _t(.6)[:k]))), .9)
    for i in range(26):
        q = int(SR * .07)
        _add(x, .75 + 1.5 * R.random(), _noise(q, 300, 1600) * np.sin(np.linspace(0, pi, q)), R.uniform(.1, .4))
    return FX._norm(x)


def paintline():
    """A brush as long as a broom writes on a board."""
    x = _z(2.6)
    for i, (s, k) in enumerate(((.02, .4), (.46, .3), (.8, .45), (1.3, .3), (1.65, .5), (2.2, .25))):
        n = int(SR * k)
        _add(x, s, _noise(n, 180, 1100 + 150 * (i % 3)) * np.sin(np.linspace(0, pi, n)) ** .6, .7)
    return FX._norm(x)


def undertick():
    """Under the street somebody counts: tick, tick, tick, in a wooden room, very patient."""
    x = _z(3.4)
    for i in range(4):
        _add(x, .05 + .82 * i, _wood(.09), .9)
        _add(x, .07 + .82 * i, _boom(120, .25, 16), .4)
        _add(x, .20 + .82 * i, _wood(.06), .22)
    return FX._norm(x)


NEW = {f.__name__: f for f in (lanes, whistlesnore, radarflash, printout, tockcity, sunropes, ropeslip, bigstamp, rubout, pageturn, islandsea, dotwink, tenlamps, pancakeflip, scalepans, carlift, softpush,
                               cometjets, scanline, dishturn, longquiet, coldvault, worldchip, bubblejail, rayrain, mumusigh, signwheels, giantthrow, darkroad, warmlight, scopesturn, sandglass, flybuzz,
                               wheelpump, cometsplash, assemble, thirdpass, roadlampsoff, tenthousand, matchlit, openeye, oldradio, aliencop, goldgroove, bigrip, paintline, undertick)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "L-MLMLMLMLM"),
            [("lanes", .02, -3), ("whistlesnore", .15, -4), ("printout", w(0), -3), ("squeak", w(0, -1), -8), ("creep", w(1), -8), ("boing", w(2, -1), -8), ("lidslam", w(2, -1) + .2, -9), ("thirdpass", w(3) - .1, -2),
             ("rustle", w(3, -1), -8), ("brakes", w(4), -7), ("lanes", w(5) - .1, -5), ("starturn", w(5, -1) - .3, -6), ("refwhistle", w(6) - .1, -5), ("unroll", w(6, -1), -7), ("deephum", w(7), -7),
             ("clang", w(8), -9), ("flop", w(8, -1), -8), ("darkroad", w(9) - .1, -4)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLML"),
            [("wind", .02, -8), ("domeopen", w(0, -1) - .4, -5), ("camera", w(0, -1), -7), ("paper", w(1), -5), ("rustle", w(1, -1), -7), ("quill", w(2), -8), ("glasshum", w(2, -1) - .2, -7), ("squeak", w(3), -7),
             ("rubout", w(3, -1) - .2, -7), ("creep", w(4), -7), ("camera", g(4, .3), -7), ("camera", g(4, .55), -7), ("camera", g(4, .8), -7), ("barrier", w(5), -4), ("clang", w(5, -1), -7), ("rustle", w(6), -5),
             ("yearsrun", g(6, .4), -8), ("tinybell", w(7, -1), -5), ("lanes", w(8), -5), ("darkroad", w(8, -1), -6)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLC-LM"),
            [("siren", .02, -10), ("limpwheel", .1, -7), ("lanes", w(0, -1), -7), ("tockcity", w(1) - .1, -1), ("squeak", w(2), -8), ("shadowsteps", w(2, -1), -7), ("deephum", w(3), -7), ("thirdpass", w(3, -1) - .7, -3),
             ("squeak", w(4), -7), ("sunropes", w(5) - .1, 0), ("lanes", w(5, -1), -7), ("ropeslip", w(6), -7), ("slide", w(6, -1), -7), ("ropeslip", g(7, .35), 1), ("boing", w(8), -8), ("sunropes", w(9), -6),
             ("harp", w(9, -1), -10)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLMC-"),
            [("creep", .02, -8), ("bigstamp", g(0, .6), 0), ("deephum", w(1), -8), ("squeak", w(1, -1), -9), ("harp", w(2), -9), ("glasshum", w(2, -1), -9), ("rubout", w(3) - .1, -2), ("bigstamp", w(3, -1) - .4, 0),
             ("dominoes", w(4, -1) - .2, -7), ("pageturn", w(5, -1) - .9, 0), ("goldswell", w(5, -1), -8), ("echo", w(6), -8), ("limpwheel", w(6, 1), -7), ("ropeslip", w(7) - .1, -7), ("bigong", g(7, .4), -7),
             ("quill", w(8), -6), ("islandsea", w(9) - .2, -1), ("squeak", w(10), -8), ("flop", w(10, 1), -8), ("fanfare", w(10, -1), -12)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MLC-LMLM"),
            [("pasteup", .02, -4), ("limpwheel", .3, -8), ("curtainring", w(1) - .1, -5), ("tinybell", w(1, -1), -6), ("hush", w(2), -9), ("squeak", w(2, -1), -7), ("starturn", w(3), -6), ("darkroad", w(3, -1), -7),
             ("quill", w(4), -4), ("quill", g(4, .5), -5), ("dotwink", w(5) - .2, 0), ("tinybell", w(6), -7), ("tinybell", w(6, -1), -6), ("tenlamps", w(7, 2) - .2, -1), ("gasbelly", w(7), -10), ("boing", w(8, 1), -6),
             ("clang", w(8, -1), -8), ("tenlamps", w(9, -1) - .8, -7), ("glasshum", w(9), -9)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLMC-"),
            [("doorknock", .05, -8), ("tapslap", g(0, .6), -5), ("lanternon", w(1), -7), ("spinhall", w(1, 2), -9), ("glasshum", w(1, -1), -9), ("stonebook", w(2, -1) - .2, -5), ("sneeze", w(2, -1) + .4, -9),
             ("pancakeflip", w(3) - .1, 0), ("tinybell", w(4), -8), ("squeak", w(4, -1), -7), ("scalepans", w(5) - .1, -1), ("thirdpass", w(6) - .2, -4), ("squeak", w(6, -1), -7), ("deephum", w(7) - .1, -5), ("cheer", w(7, -1), -11),
             ("paper", w(8), -5), ("squish", w(9) - .1, -7), ("goldswell", w(9, -1) - .3, -8), ("lidcreak", w(10) - .1, -5), ("sizzle", w(10, -1) - .4, -4)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLMLC-L"),
            [("carlift", .02, 0), ("squeak", w(1), -7), ("squeak", w(1, -1), -7), ("tinybell", w(2), -8), ("lanes", w(2, 1), -8), ("starturn", w(2, -1) - .3, -6), ("siren", w(3), -9), ("printout", w(3, 2), -4),
             ("softpush", w(4) - .2, 1), ("hammer", w(5), -7), ("clang", w(5, -1), -6), ("clang", w(5, -1) + .3, -8), ("cometjets", w(6, 2) - .3, 0), ("limpwheel", w(7), -8), ("swing", w(7, -1), -6), ("scanline", w(8) - .1, -2),
             ("scanline", w(8, -1) - .8, -5), ("creep", w(9), -6), ("deephum", w(9, -1), -7)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LML"),
            [("siren", .02, -8), ("refwhistle", w(0, 1), -7), ("deephum", w(1), -8), ("tentflap", w(1, -1) - .9, -4), ("bigstamp", w(2), -5), ("stamp", g(2, .45), -5), ("stamp", w(2, -1), -5), ("dishturn", w(3) - .1, 0),
             ("candlesout", w(3, -1), -8), ("squeak", w(4), -8), ("stonebook", w(4, -1), -7), ("longquiet", w(5) - .1, 2), ("creep", w(6), -7), ("hush", w(6, -1), -8), ("drawerall", w(7) - .1, -5), ("drawer", w(7, -1), -6),
             ("brushes", w(8), -5), ("rubout", w(8, -1) - .8, -5)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMMLC-LLM"),
            [("coldvault", .02, 0), ("tinybell", w(1, -1) - .4, -4), ("squeak", w(1), -8), ("worldchip", w(2, 3), 0), ("squeak", w(3), -7), ("tapslap", w(3, -1) - .3, -6), ("bubblejail", w(4) - .1, -1), ("clang", w(5), -7),
             ("creep", w(5, -1), -8), ("rayrain", w(6) - .2, 0), ("warmlight", w(7) - .3, -5), ("mumusigh", w(7, -1) - .6, -2), ("glasshum", w(8), -8), ("hush", w(8, -1), -9), ("mumusigh", w(9) - .1, -3), ("squeak", g(9, .7), -11),
             ("mumusigh", w(10, -1) - .5, 0), ("lonely", w(10), -10), ("spinhall", w(11), -9), ("harp", w(11, -1), -10)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLC-LMC-"),
            [("paper", .05, -5), ("squeak", w(0, -1), -8), ("starturn", w(1) - .1, -5), ("darkroad", w(1, -1), -7), ("doorknock", w(2), -4), ("doorknock", w(2, -1), -5), ("yearsrun", w(3) - .1, -7), ("paper", g(3, .5), -6),
             ("creep", w(3, -1), -8), ("rustle", w(4, -1), -5), ("flop", w(4), -8), ("signwheels", w(5) - .1, 0), ("signwheels", g(5, .55), -2), ("refwhistle", w(6), -6), ("signwheels", w(6, -1) - 1.0, -4), ("lidcreak", w(7), -6),
             ("lonely", w(7, -1), -9), ("glasshum", w(8), -8), ("giantthrow", w(9) - .1, 2), ("deephum", w(10), -8), ("mumusigh", w(10, -1), -5)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LC-LLMLC-"),
            [("crickets", .02, -10), ("squeak", w(0, -1), -10), ("darkroad", w(1) - .1, 2), ("frostcreep", w(1, -1) - .4, -7), ("lanternon", w(2), -8), ("shadowsteps", w(2, -1), -8), ("darkroad", w(3) - .2, 0),
             ("yearsrun", w(3, 2), -9), ("wind", w(4), -9), ("knock", w(4, -1), -9), ("warmlight", w(5) - .2, 0), ("twigfire", w(6) - .1, -2), ("clothfall", w(6, -1) - .4, -7), ("lanes", w(7) - .1, -5), ("goldswell", w(7, -1), -8),
             ("paper", w(8), -6), ("twigfire", w(8, -1) - .5, -8)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLMLC-"),
            [("scopesturn", .1, 0), ("tinybell", w(0, -1), -7), ("sandglass", w(1) - .1, 0), ("lampchain", w(2), -6), ("glasshum", w(2, -1), -9), ("flybuzz", w(3, 2) - .5, 0), ("clap", w(3, -1), -6), ("darkroad", w(4) - .1, -3),
             ("tinybell", w(4, -1), -11), ("paper", w(5), -4), ("paper", w(5, -1), -6), ("deephum", w(6) - .1, -4), ("starturn", w(6, -1) - .4, -8), ("wheelpump", w(7) - .1, 0), ("propel", w(8), -8), ("thirdpass", w(8, -1) - 1.2, -4),
             ("lonebell", w(9), -9), ("mumusigh", w(9, -1), -7)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LML-M"),
            [("birdsong", .02, -9), ("radarflash", g(0, .25), 0), ("splash", g(0, .7), -8), ("cometsplash", w(1) - .1, 1), ("squeak", w(2), -8), ("cometsplash", w(2, 1), -5), ("creep", w(2, -1), -9), ("assemble", w(3) - .1, 0),
             ("domeopen", w(3, -1) - .3, -7), ("squeak", w(4), -7), ("pansfall", w(4, -1) - .6, -4), ("limpwheel", w(4, -1) + .2, -8), ("thirdpass", w(5, 2) - .5, 3), ("papersea", w(6), -5), ("wind", w(6, 1), -7), ("boing", w(6, -1), -8),
             ("medalset", w(7), -7), ("lonely", w(7, -1), -8), ("whistlesnore", w(8), -4), ("scopesturn", w(9) - .1, -4), ("warmlight", w(9, -1) - .6, -8)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MC-LMC-LMLML"),
            [("lanes", .02, -7), ("roadlampsoff", w(0, -1) - .6, 2), ("matchlit", w(1, 1) - .1, -1), ("teeth", w(1, -1), -6), ("tenthousand", w(2, -1) - 2.2, 2), ("stonebook", w(3), -8), ("squeak", w(3, -1), -7), ("manyfeet", w(3, 1), -8),
             ("darkroad", w(4) - .1, -2), ("tenthousand", w(4), -8), ("clang", w(5), -7), ("rustle", w(5, -1), -7), ("tinybell", w(6), -8), ("darkroad", w(6, -1) - .6, -5), ("squeak", w(7), -8), ("clang", w(7, -1), -8), ("flop", w(7, -1) + .2, -8),
             ("openeye", w(8) + .1, 0), ("refwhistle", w(9), -9), ("whistlesnore", w(9, -1) - .3, -2)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LMLMC-"),
            [("birdsong", .02, -8), ("clothfall", g(0, .3), -4), ("goldswell", w(0, -1) - .3, -6), ("yearsrun", w(1), -6), ("squeak", w(1, -1), -8), ("oldradio", w(2) - .1, 0), ("bellstring", w(3), -10), ("lidcreak", w(3, -1), -8),
             ("warmlight", w(4) - .1, -3), ("aliencop", w(5, -1) - .5, 1), ("goldgroove", w(6) - .1, 0), ("bigrip", w(7, -1) - .8, 1), ("birdsong", w(8), -8), ("creep", w(8, -1), -8), ("paintline", w(9) - .1, -1), ("fanfare", w(9, -1), -10),
             ("rumble", w(10), -7), ("undertick", w(10, 4), 0), ("shriek", w(10, -1), -13), ("lidslam", w(11, -1), -6), ("undertick", w(11) - .2, -4), ("whistle", w(11, -1) + .8, -9)])


SCENES = {f"k{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
