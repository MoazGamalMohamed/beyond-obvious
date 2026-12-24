"""Story sounds of film 40, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A night post office among the stars: stamps, a desk telephone, a hum that comes from fifty years away, envelopes that beat like birds; foil, a trolley, arcs of current round a giant; a moon that cooks;
rings that tinkle, a signpost that spins, fog; the silence of the last photo; a gold disc with 55 small singers; the skin of a bubble, a wave, one great bell; a fridge lamp, an ant, a dish as wide as a
field; words as glass marbles; four old engines that snore and wake; a drawer without an end, dominoes that stand up again; a clock that moves one minute; a shutter that comes down.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 39."""
import numpy as np
import sfx as FX
import f39_sound                                                   # registers the sounds of films 5 to 39 as well
from f39_sound import _bub, _env, _roar, _g
from f32_sound import _noise, _add, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _boom
from f36_sound import _tone

SR = FX.SR
R = np.random.default_rng(40000)
sin, pi = np.sin, np.pi


def _flap(k=1.):
    """One beat of a paper wing."""
    n = int(.09 * SR)
    return _noise(n, 350 * k, 1500 * k) * np.hanning(n)


def _seq(d, items):
    x = _z(d)
    for t, y, a in items:
        _add(x, t, y, a)
    return x


def letterflock():
    """A flock of envelopes flies past: dry small wings, near, then far."""
    d = 3.0
    x = _z(d)
    for i in range(12):
        t, p = R.uniform(0, .5), 1 / R.uniform(9, 13)
        while t < d - .15:
            _add(x, t, _flap(R.uniform(.8, 1.2)), .28 * np.interp(t, (0, .8, 1.6, d), (.2, 1, .7, .05)))
            t += p
    return x


def stamprow():
    """Stamp, stamp, stamp: rubber on paper on wood, faster and faster."""
    d = 2.4
    x, t, g = _z(d), .05, .30
    while t < d - .2:
        _add(x, t, _boom(92, .16, 22), .8)
        _add(x, t, _hit(.06, 300, 1500, 60), .5)
        _add(x, t + g * .45, _creak(.06, 300, 380), .10)
        t += g
        g = max(.13, g * .88)
    return x


def farhum():
    """The voice without words: one low tone from very far away that breathes, with a slow beat in it."""
    d = 3.6
    u = _t(d)
    x = sin(2 * pi * 146.8 * u) + .6 * sin(2 * pi * 148.1 * u + 1) + .32 * sin(2 * pi * 293.6 * u) + .14 * sin(2 * pi * 440.4 * u + 2)
    return x * np.interp(u, (0, .5, 2.7, d), (0, 1, .85, 0)) * (.8 + .2 * sin(2 * pi * .7 * u))


def wiresing():
    """A brass wire carries a word away: a tone that runs up and up from pole to pole."""
    d = 2.8
    x = _z(d)
    for i in range(9):
        _add(x, i * .28, _ping(330 * 1.09 ** i, .6, 7, (1, .3, .1)), .5 * .90 ** i)
    _add(x, 0, _tone(((0, 220), (2.6, 330)), 2.7, .3, .8, .004), .12)
    return x


def dialwhir():
    """A telephone dial is turned and runs back, twice."""
    d = 2.1
    x = _z(d)
    for t0, n in ((0, 7), (1.05, 5)):
        _add(x, t0, _creak(.30, 180, 260, 8, 40), .3)
        for i in range(n):
            _add(x, t0 + .36 + i * .062, _hit(.03, 500, 1700, 90), .55)
        _add(x, t0 + .36 + n * .062, _boom(180, .08, 40), .4)
    return x


def rocketrise():
    """A rocket climbs: a warm thunder that swells, passes and goes up."""
    d = 4.0
    u = _t(d)
    x = _noise(len(u), 40, 420) * _env(d, (0, 0), (.5, .8), (2, 1), (d, .1)) * (.8 + .2 * sin(2 * pi * 9 * u) * sin(2 * pi * 3.1 * u))
    _add(x, 0, _tone(((0, 48), (2, 66), (4, 92)), 4.0, .6, 1.6, .02), .5)
    return x


def coughout():
    """The big engine coughs, coughs, and is out; a small hiss and nothing."""
    d = 2.4
    x = _z(d)
    _add(x, 0, _noise(int(.5 * SR), 50, 500) * _env(.5, (0, 1), (.4, .8), (.5, 0)), .8)
    for t, a in ((.62, .8), (.98, .55), (1.36, .3)):
        _add(x, t, _hit(.22, 60, 520, 16), a)
    _add(x, 1.5, _noise(int(.8 * SR), 500, 1700) * np.exp(-_t(.8) * 5), .16)
    return x


def foilcrackle():
    """Kitchen foil is folded round something: soft, round crackles."""
    d = 2.2
    x = _z(d)
    for _ in range(75):
        t = R.uniform(0, d - .1)
        _add(x, t, _hit(.045, 600, 2300, R.uniform(60, 130)), R.uniform(.08, .5) * (.4 + .6 * abs(sin(2 * pi * .9 * t))))
    return x


def foilspin():
    """A roll of foil unwinds, faster, faster, and stops with a flap."""
    d = 2.6
    x = _z(d)
    t = 0
    while t < 2.1:
        p = np.interp(t, (0, 2.1), (.16, .045))
        _add(x, t, _hit(.05, 500, 2000, 70), .32)
        _add(x, t, _blip(200 + 90 * t, 260 + 90 * t, .04), .16)
        t += p
    _add(x, 2.15, _flap(.8), .9)
    _add(x, 2.2, _boom(130, .15, 24), .5)
    return x


def trolleyrun():
    """A shopping trolley with one mad wheel comes at us."""
    d = 3.0
    u = _t(d)
    x = _noise(len(u), 160, 900) * _env(d, (0, .1), (2.3, .7), (d, .2)) * (.7 + .3 * np.sign(sin(2 * pi * 17 * u)))
    for i in range(40):
        _add(x, i * .072, _ping(R.uniform(620, 1250), .08, 45, (1, .3)), .12 * np.interp(i, (0, 32, 40), (.2, 1, .4)))
    for i in range(9):
        _add(x, .2 + i * .3, _creak(.14, 420, 610), .16)
    return x


def arcs():
    """Current jumps from cable to cable: short warm buzzes and snaps."""
    d = 2.8
    x = _z(d)
    for _ in range(15):
        t, l_ = R.uniform(0, d - .35), R.uniform(.05, .26)
        u = _t(l_)
        f = R.uniform(70, 125)
        _add(x, t, np.tanh(4 * sin(2 * pi * f * u)) * _env(l_, (0, 0), (.004, 1), (l_, 0)) + .5 * _hit(l_, 500, 2100, 16), R.uniform(.15, .5))
    return x


def moonsrun():
    """Four moons run past like children: four small runs of bells, each on its own note."""
    d = 2.8
    x = _z(d)
    for k, f in enumerate((294, 370, 440, 587)):
        for i in range(5):
            _add(x, .1 + k * .5 + i * .11, _ping(f * (1, 1.125, 1.25, 1.125, 1.5)[i], .3, 12, (1, .25, .08)), .45)
    return x


def ioplume():
    """A mountain on a moon blows: a deep push, then grains that rise and rain without an end."""
    d = 3.6
    u = _t(d)
    x = _noise(len(u), 45, 300) * _env(d, (0, 0), (.25, 1), (1.6, .55), (d, .1))
    _add(x, 0, _boom(44, 1.2, 4), .9)
    for _ in range(80):
        t = R.uniform(.6, d - .1)
        _add(x, t, _ping(R.uniform(500, 1300), .07, 50, (1, .2)), .05 + .07 * R.random())
    return x


def lidrattle():
    """A pot boils over: the lid dances, the brew mutters."""
    d = 2.7
    x = _z(d)
    _bub(x, 26, 0, 2.6, .28, (110, 260))
    t = .1
    while t < d - .2:
        _add(x, t, _ping(R.choice((520, 610, 690)), .10, 30, (1, .5, .3)), R.uniform(.12, .4))
        t += R.uniform(.05, .17)
    return x


def tapeup():
    """A measuring tape shoots up without an end."""
    d = 2.4
    x = _z(d)
    n = 46
    for i in range(n):
        _add(x, d * (i / n) ** .86 * .95, _blip(260 + 9 * i, 340 + 11 * i, .035), .4)
    _add(x, 0, _tone(((0, 180), (2.3, 460)), 2.35, .1, .2), .10)
    return x


def ringtinkle():
    """The rings of a giant: a thousand little ice bells, one after the other from low to high and back."""
    d = 3.8
    x = _z(d)
    sc = [220 * 2 ** (k / 12) for k in (0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24)]
    for i in range(60):
        f = sc[int(abs((i * .37) % 20 - 10))]
        _add(x, .05 + i * .055, _ping(f, .5, 8, (1, .22, .06)), .20 + .10 * R.random())
    return x


def signspin():
    """Two arms of a signpost whirl round on brass collars."""
    d = 2.7
    x = _z(d)
    t, p = 0, .11
    while t < d - .25:
        n = int(.12 * SR)
        _add(x, t, _noise(n, 180, 850) * np.hanning(n), .5)
        t += p
        p *= 1.035
    for i in range(6):
        _add(x, .1 + i * .42, _creak(.16, 330, 480), .13)
    return x


def fogwalk():
    """Steps in thick fog: soft, a lantern that swings, a far horn."""
    d = 3.0
    x = _z(d)
    for i in range(6):
        _add(x, .1 + i * .4, _hit(.16, 80, 380, 24), .55)
    for i in range(4):
        _add(x, .3 + i * .66, _creak(.18, 520, 620), .07)
    _add(x, 1.0, _tone(((0, 98), (1.8, 92)), 1.9, .3, .6), .28)
    return x


def flungup():
    """Round the giant, and up, and away: a swing that lets go."""
    d = 3.2
    u = _t(d)
    x = _noise(len(u), 120, 900) * _env(d, (0, .05), (1.1, .6), (1.4, .9), (d, 0))
    _add(x, 0, _tone(((0, 150), (1.1, 105), (1.4, 170), (3.1, 780)), 3.15, .15, 1.2), .42)
    return x


def lastglow():
    """One low note, held; a grain of glass above it."""
    d = 4.6
    u = _t(d)
    x = (sin(2 * pi * 110 * u) + .4 * sin(2 * pi * 165 * u + 1) + .12 * sin(2 * pi * 220 * u)) * _env(d, (0, 0), (1.2, .7), (3.2, .6), (d, 0))
    _add(x, 1.3, _ping(880, 2.4, 2.0, (1, .15)), .16)
    return x


def lidsdown():
    """Two eyes are closed for good: a soft leaf shutter, very slow."""
    d = 2.0
    x = _z(d)
    n = int(1.0 * SR)
    _add(x, 0, _noise(n, 200, 800) * np.hanning(n), .35)
    _add(x, .95, _boom(120, .3, 14), .55)
    _add(x, 1.0, _ping(440, .9, 5, (1, .2)), .16)
    return x


def parcelopen():
    """String springs off, paper unfolds, a lid; warm light."""
    d = 3.0
    x = _z(d)
    _add(x, .02, _ping(240, .35, 12, (1, .6, .3)), .6)
    for i in range(9):
        _add(x, .25 + i * .09, _hit(.09, 300, 1500, 30), R.uniform(.2, .5))
    _add(x, 1.0, _creak(.3, 150, 210), .18)
    for i, f in enumerate((294, 370, 440, 587, 740)):
        _add(x, 1.25 + i * .10, _ping(f, 1.4, 3, (1, .25, .08)), .34)
    return x


def hornback():
    """He sings into the horn; the horn sings back, larger."""
    d = 2.7
    x = _z(d)
    _add(x, 0, _tone(((0, 330), (.3, 440), (.8, 392)), .85, .04, .2, .02), .28)
    _add(x, 1.15, _tone(((0, 165), (.35, 220), (1.3, 196)), 1.45, .05, .5, .025), .95)
    _add(x, 1.15, _noise(int(1.3 * SR), 90, 480) * _env(1.3, (0, 0), (.1, 1), (1.3, 0)), .35)
    return x


def eggchoir():
    """Fifty five small voices, everyone in a beat of its own: la, lo, lu."""
    d = 3.8
    x = _z(d)
    sc = [196, 220, 247, 294, 330, 392, 440, 494, 587]
    for i in range(55):
        t = .05 + 2.9 * (i / 55) ** .8 * R.uniform(.7, 1)
        f = sc[int(R.integers(0, 9))]
        _add(x, t, _tone(((0, f * .94), (.05, f), (.3, f)), R.uniform(.24, .5), .03, .15, .012), .13)
    return x


def goldwhale():
    """A whale leaps out of a sea of gold: a long bent song, spray, a kiss."""
    d = 4.2
    x = _z(d)
    n = int(1.2 * SR)
    _add(x, 0, _noise(n, 200, 1300) * _env(1.2, (0, 0), (.1, 1), (1.2, 0)), .35)
    _add(x, .2, _tone(((0, 170), (.8, 330), (1.5, 260), (2.4, 390)), 2.5, .2, .6, .012), .55)
    _add(x, 2.95, _blip(700, 330, .07), .6)
    _add(x, 3.03, _hit(.05, 500, 1900, 70), .6)
    return x


def aliensreach():
    """Five guests stretch out an arm, one after the other, and take it back."""
    d = 3.0
    x = _z(d)
    for i, f in enumerate((180, 260, 130, 330, 220)):
        _add(x, .05 + i * .52, _tone(((0, f), (.22, f * 1.7), (.45, f * 1.05)), .48, .04, .12, .02), .42)
        _add(x, .27 + i * .52, _blip(f * 2, f * 2.6, .06), .25)
    return x


def boardnail():
    """String, a board, four nails; a cactus is put down."""
    d = 2.2
    x = _z(d)
    _add(x, 0, _hit(.2, 80, 500, 14), .8)
    for i in range(4):
        for k in range(2):
            _add(x, .35 + i * .34 + k * .13, _ping(620 + 70 * i, .06, 55, (1, .5)), .4)
            _add(x, .35 + i * .34 + k * .13, _boom(170, .08, 36), .45)
    _add(x, 1.85, _boom(110, .2, 20), .7)
    return x


def skinstretch():
    """A skin of light is pushed in, sings, sings higher, and lets him through: plop, and rings."""
    d = 3.4
    x = _z(d)
    _add(x, 0, _tone(((0, 120), (1.7, 420)), 1.75, .3, .05, .02), .42)
    _add(x, 0, _creak(1.7, 100, 260, 6, 22), .16)
    _add(x, 1.76, _blip(160, 640, .14), 1.)
    for i in range(5):
        _add(x, 1.95 + i * .2, _ping(330 * (1 + .12 * i), .8, 5, (1, .2)), .36 * .72 ** i)
    return x


def sunpuff():
    """An angry star draws breath, more, more... and blows a wall of wind."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 160, 800) * _env(d, (0, 0), (1.2, .45), (1.35, 0), (1.55, 0), (1.62, 1), (2.6, .6), (d, 0))
    _add(x, 0, _tone(((0, 82), (1.3, 123)), 1.35, .2, .05, .03), .4)
    _add(x, 1.55, _boom(40, 1.6, 2.6), 1.)
    return x


def goldsurf():
    """A long wave with a rolling lip; a board hisses down its side."""
    d = 3.6
    x = _roar(d, 70, 700, .35, 1.3) * _env(d, (0, .3), (1.4, 1), (d, .2))
    n = int(2.6 * SR)
    _add(x, .4, _noise(n, 700, 1900) * np.hanning(n), .20)
    return x


def spacebell():
    """The great bell of space: one stroke, and it goes on for ever."""
    d = 5.2
    u = _t(d)
    x = _z(d)
    for f, a, q in ((65.4, 1, .55), (130.8, .8, .7), (155.6, .55, .9), (196, .45, 1.1), (261.6, .40, 1.5), (392, .22, 2.4), (523, .12, 3.6)):
        x = x + a * sin(2 * pi * f * u + f) * np.exp(-u * q) * (1 + .12 * sin(2 * pi * 1.7 * u))
    _add(x, 0, _hit(.12, 80, 700, 30), .7)
    return x * np.interp(u, (0, 4.4, d), (1, 1, 0)) * np.minimum(1, u / .003)


def fridgeopen():
    """The rubber lip of a fridge lets go, two bottles touch, it hums."""
    d = 2.6
    x = _z(d)
    _add(x, 0, _blip(120, 70, .12), .9)
    _add(x, .04, _hit(.12, 150, 700, 30), .6)
    _add(x, .35, _ping(780, .5, 9, (1, .3)), .26)
    _add(x, .47, _ping(930, .4, 11, (1, .3)), .18)
    u = _t(2.0)
    _add(x, .5, (sin(2 * pi * 98 * u) + .5 * sin(2 * pi * 196 * u)) * _env(2.0, (0, 0), (.3, 1), (1.6, .8), (2.0, 0)), .22)
    return x


def antwhisper():
    """An ant whispers as loudly as it can: tiny breaths with a word's shape."""
    d = 2.5
    x = _z(d)
    for i, t in enumerate((.05, .28, .46, .80, 1.02, 1.30, 1.72, 1.92)):
        n = int(R.uniform(.09, .20) * SR)
        c = R.uniform(700, 1300)
        _add(x, t, _noise(n, c * .7, c * 1.5) * np.hanning(n), R.uniform(.25, .5))
    return x


def dishturns():
    """A dish as wide as a field tips over: a deep motor, steel that sings, a stop."""
    d = 4.0
    u = _t(d)
    x = (np.tanh(1.6 * sin(2 * pi * 55 * u)) + .4 * sin(2 * pi * 110 * u)) * _env(d, (0, 0), (.4, .6), (3.2, .6), (3.5, 0), (d, 0))
    for t in (.6, 1.5, 2.3):
        _add(x, t, _creak(.8, 110, 190, 5, 16), .26)
    _add(x, 3.45, _boom(70, .5, 9), .8)
    return x


def souprow():
    """A bread boat is rowed over a lake of soup."""
    d = 3.0
    x = _z(d)
    for i in range(4):
        n = int(.45 * SR)
        _add(x, .05 + i * .74, _noise(n, 110, 600) * np.hanning(n), .55)
        _bub(x, 5, .2 + i * .74, .6 + i * .74, .3, (130, 300))
        _add(x, .02 + i * .74, _creak(.2, 170, 240), .13)
    return x


def shelfbreak():
    """One shelf cracks; the words of glass roll, drop, and hop away over the floor."""
    d = 4.2
    x = _z(d)
    _add(x, .0, _creak(.7, 170, 330, 9, 32), .35)
    _add(x, .78, _hit(.12, 200, 1600, 36), 1.)
    _add(x, .78, _boom(120, .2, 18), .7)
    for i in range(13):
        t, g, a = 1.15 + .10 * i + R.uniform(0, .05), R.uniform(.26, .36), R.uniform(.3, .55)
        f = R.uniform(620, 1150)
        while t < d - .15 and g > .03:
            _add(x, t, _ping(f, .16, 24, (1, .35, .1)), a)
            t += g
            g *= .66
            a *= .70
    return x


def ravewords():
    """He talks nonsense: bup, wee, dloo, all notes upside down."""
    d = 3.0
    x = _z(d)
    t = .02
    while t < d - .3:
        f, l_ = R.uniform(150, 420), R.uniform(.08, .24)
        _add(x, t, _tone(((0, f), (l_ * .5, f * R.uniform(.6, 1.8)), (l_, f * R.uniform(.6, 1.6))), l_, .015, .04, .02), .5)
        t += l_ * R.uniform(.7, 1.2)
    return x


def minitractor():
    """A very small tractor at walking pace: tuck, tuck, tuck."""
    d = 3.6
    x = _z(d)
    t = .02
    while t < d - .2:
        _add(x, t, _boom(88 + R.uniform(-5, 5), .11, 30), .8)
        _add(x, t + .012, _hit(.05, 250, 1100, 55), .30)
        t += .135 + .012 * sin(5 * t)
    return x


def grabber(n=9):
    """A brass arm of scissors goes out link by link; a click; a glass word is set down."""
    d = 3.2
    x = _z(d)
    for i in range(n):
        _add(x, .05 + i * .17, _ping(420 + 32 * i, .10, 34, (1, .4)), .38)
        _add(x, .05 + i * .17, _creak(.10, 210 + 12 * i, 270 + 12 * i), .16)
    _add(x, 1.85, _hit(.04, 400, 1500, 80), .6)
    _add(x, 2.2, _ping(780, .6, 8, (1, .3, .1)), .55)
    _add(x, 2.2, _boom(160, .1, 30), .35)
    return x


def lampsoff12():
    """Switch after switch goes down; with every one the hum gets thinner."""
    d = 4.0
    x = _z(d)
    fs = (98, 123, 147, 165, 196, 220, 247, 294, 330)
    u = _t(d)
    for i, f in enumerate(fs):
        t = .4 + i * .36
        x = x + .16 * sin(2 * pi * f * u + i) * np.interp(u, (0, .2, max(.21, 4 - t - .05), max(.22, 4 - t)), (0, 1, 1, 0))
        _add(x, t, _hit(.04, 300, 1500, 80), .8)
        _add(x, t, _boom(190, .06, 45), .5)
    return x


def clogged():
    """A small bell spits, coughs, gargles: pf, pf, krr."""
    d = 2.6
    x = _z(d)
    for i in range(5):
        t = .05 + i * .5
        _add(x, t, _hit(.12, 250, 1100, 22), .5 + .1 * (i % 2))
        if i % 2:
            u = _t(.26)
            _add(x, t + .10, np.tanh(3 * sin(2 * pi * 46 * u)) * np.hanning(len(u)) * (1 + .5 * sin(2 * pi * 17 * u)), .42)
    return x


def foursnores():
    """Four old engines asleep: four snores, each in its own key, a small whistle at the end."""
    d = 4.0
    x = _z(d)
    for k, (t, f) in enumerate(((0, 58), (.9, 73), (1.8, 49), (2.7, 65))):
        u = _t(.75)
        _add(x, t, np.tanh(2 * sin(2 * pi * f * u)) * (.6 + .4 * sin(2 * pi * 21 * u)) * np.hanning(len(u)), .42)
        _add(x, t + .72, _tone(((0, 620 + 40 * k), (.35, 480)), .40, .08, .15), .12)
    return x


def fourwake():
    """An alarm clock; then one, two, three, four: they light and stay lit."""
    d = 4.4
    x = _z(d)
    for i in range(22):
        _add(x, .02 + i * .050, _ping((880, 1046)[i % 2], .10, 28, (1, .25)), .30)
    for k in range(4):
        t = 1.7 + k * .30
        _add(x, t, _boom(70 + 8 * k, .3, 12), .7)
        l_ = d - t - .02
        _add(x, t, _noise(int(l_ * SR), 120, 700) * _env(l_, (0, 0), (.06, 1), (max(.1, l_ - .5), .7), (l_, 0)), .20)
    return x


def pufcloud():
    """A very small explosion: pof! and a ring of smoke."""
    d = 2.6
    x = _z(d)
    _add(x, .03, _boom(62, .8, 6), 1.)
    _add(x, .03, _hit(.4, 90, 800, 9), .7)
    for i in range(8):
        _add(x, .35 + i * .12 + R.uniform(0, .05), _ping(R.uniform(500, 1000), .12, 26, (1, .4)), .14)
    _add(x, 1.5, _tone(((0, 210), (.7, 290)), .8, .2, .4), .16)
    return x


def songstops():
    """He sings; the song stops in the middle; leaves of paper fall."""
    d = 3.8
    x = _z(d)
    for i, f in enumerate((294, 330, 392, 440)):
        _add(x, .05 + i * .28, _tone(f, .30, .03, .1, .012), .42)
    for i in range(12):
        n = int(.16 * SR)
        _add(x, 1.7 + i * .16, _noise(n, 250, 1000) * np.hanning(n), .16 * R.uniform(.5, 1))
    return x


def reelyawn():
    """A computer as old as a grandfather: two reels tick, it yawns, a strip of paper comes out."""
    d = 3.8
    x = _z(d)
    for i in range(24):
        _add(x, i * .15, _hit(.03, 300, 1200, 90), .26)
    _add(x, .9, _tone(((0, 130), (.6, 210), (1.7, 82)), 1.8, .3, .5, .02), .55)
    for i in range(16):
        _add(x, 2.3 + i * .08, _hit(.03, 400, 1700, 90), .32)
    return x


def steamsnore():
    """A copper grandfather: a rattling breath in, and a whistle of steam out."""
    d = 3.4
    x = _z(d)
    u = _t(1.2)
    _add(x, 0, np.tanh(2.5 * sin(2 * pi * 47 * u)) * (.6 + .4 * sin(2 * pi * 15 * u)) * np.hanning(len(u)), .6)
    _add(x, 1.35, _tone(((0, 520), (.15, 700), (1.0, 660), (1.2, 480)), 1.25, .08, .3, .01), .26)
    n = int(1.2 * SR)
    _add(x, 1.35, _noise(n, 500, 1800) * np.hanning(n), .22)
    return x


def ladderroll():
    """A ladder on wheels shoots along a wall of drawers; paper after it."""
    d = 3.4
    u = _t(d)
    x = _noise(len(u), 110, 650) * _env(d, (0, .2), (2.4, .9), (2.8, .1), (d, 0))
    t = .05
    while t < 2.7:
        _add(x, t, _hit(.05, 200, 1000, 50), .4)
        t += .11
    _add(x, 2.75, _boom(105, .2, 18), .7)
    for i in range(12):
        _add(x, .5 + i * .2, _flap(.8), .22)
    return x


def paperdive():
    """Out of a hill of paper: rustle, rustle, up!"""
    d = 2.0
    x = _z(d)
    for i in range(34):
        n = int(R.uniform(.05, .14) * SR)
        _add(x, R.uniform(0, 1.2), _noise(n, 300, 1500) * np.hanning(n), R.uniform(.1, .4))
    _add(x, 1.0, _blip(190, 480, .16), .5)
    return x


def eightlegs():
    """A spider lets itself down on its thread and knits."""
    d = 2.8
    x = _z(d)
    _add(x, 0, _tone(((0, 760), (1.0, 360)), 1.05, .1, .2, .01), .20)
    for i in range(16):
        _add(x, 1.15 + i * .098, _ping((560, 640)[i % 2], .05, 60, (1, .3)), .30)
    return x


def domback():
    """A whole row of fallen dominoes stands up again, one after the other, and each gives a higher note."""
    d = 3.6
    x = _z(d)
    n = 52
    for i in range(n):
        f = 196 * 2 ** (i / n * 1.8)
        _add(x, .03 + 2.9 * i / n, _ping(f, .12, 26, (1, .35, .12)), .36)
        _add(x, .03 + 2.9 * i / n, _hit(.03, 300, 1300, 90), .22)
    _add(x, 3.05, _boom(150, .2, 18), .7)
    return x


def slingplane():
    """Rubber is drawn, creaks... and a paper plane is gone."""
    d = 3.2
    x = _z(d)
    _add(x, 0, _creak(1.0, 110, 270, 6, 26), .40)
    _add(x, 1.12, _tone(((0, 105), (.12, 210), (.5, 140)), .6, .004, .4, .05), .75)
    n = int(1.7 * SR)
    _add(x, 1.15, _noise(n, 300, 1500) * _env(1.7, (0, 1), (.4, .5), (1.7, 0)), .30)
    _add(x, 1.2, _tone(((0, 300), (1.7, 900)), 1.75, .05, 1.2), .14)
    return x


def oneminute():
    """A very large clock: tock... it gathers itself... tock."""
    d = 2.8
    x = _z(d)
    for t in (0, .5):
        _add(x, t, _ping(190, .3, 14, (1, .5, .3)), .45)
    _add(x, .95, _creak(.55, 90, 150, 5, 18), .32)
    _add(x, 1.55, _boom(78, .7, 6), 1.)
    _add(x, 1.55, _ping(247, .9, 5, (1, .5, .25)), .5)
    return x


def popthrice():
    """A head pops up here, there, and from the ceiling."""
    d = 3.0
    x = _z(d)
    for t, f in ((.02, 220), (1.02, 277), (2.0, 370)):
        _add(x, t, _blip(f, f * 2.4, .13), .9)
        _add(x, t + .02, _boom(130, .12, 26), .5)
        _add(x, t + .16, _creak(.2, f * 1.1, f * 1.5), .14)
    return x


def slowlids():
    """Sleep comes: a spring sinks coil by coil, a last small breath."""
    d = 3.4
    x = _z(d)
    for i in range(7):
        _add(x, i * .30, _ping(392 * .89 ** i, .28, 13, (1, .3)), .34 * .93 ** i)
    n = int(1.1 * SR)
    _add(x, 2.2, _noise(n, 120, 480) * np.hanning(n), .30)
    return x


def allletters():
    """Everything rings at once: telephone, desk bell, a thousand wings."""
    d = 3.4
    x = _z(d)
    for i in range(44):
        if (i // 14) % 2 == 0:
            _add(x, i * .055, _ping((784, 988)[i % 2], .10, 26, (1, .25)), .32)
    for i in range(60):
        _add(x, R.uniform(.2, d - .1), _flap(R.uniform(.8, 1.2)), R.uniform(.08, .30))
    for i, f in enumerate((294, 370, 440, 587)):
        _add(x, .3 + i * .16, _ping(f, 1.2, 3.5, (1, .25)), .26)
    return x


def stampmany():
    """Stamp on the parcel, on the desk, on a letter... and on his own forehead."""
    d = 3.0
    x = _z(d)
    for t in (.28, .72, 1.16):
        _add(x, t, _boom(92, .16, 22), .9)
        _add(x, t, _hit(.06, 300, 1500, 60), .5)
    _add(x, 1.72, _ping(310, .5, 9, (1, .5, .3)), .8)
    _add(x, 1.72, _boom(140, .14, 24), .8)
    return x


def leafstorm():
    """One day falls, ten days, a storm of days."""
    d = 3.8
    x = _z(d)
    n = 90
    for i in range(n):
        t = d * .92 * (i / n) ** .45
        _add(x, t, _flap(R.uniform(.6, 1.2)), R.uniform(.12, .42))
    u = _t(d)
    return x + _noise(len(u), 140, 700) * _env(d, (0, 0), (2, .12), (3.3, .5), (d, 0))


def beardgrow():
    """Time runs through a glass; a beard grows over the floor."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 700, 1900) * .10 * _env(d, (0, 0), (.3, 1), (3.4, 1), (d, 0))
    _add(x, .3, _tone(((0, 110), (3.0, 262)), 3.2, .6, .4, .008), .30)
    for i in range(12):
        _add(x, .3 + i * .27, _blip(200 + 14 * i, 260 + 18 * i, .07), .22)
    return x


def shutterdown():
    """A wooden shutter rolls down, slat after slat, and touches the sill."""
    d = 3.4
    x = _z(d)
    n = 26
    for i in range(n):
        t = .05 + 2.6 * i / n
        _add(x, t, _hit(.07, 130, 800, 34), .5)
        _add(x, t, _ping(300 - 4 * i, .05, 50, (1, .4)), .16)
    _add(x, 2.75, _boom(85, .4, 10), .9)
    return x


def ropefish():
    """A fish like a rope glides out of golden weed, ties a knot, opens it: a long bent tone under water, bubbles."""
    d = 4.2
    x = _z(d)
    _add(x, 0, _tone(((0, 98), (.9, 147), (1.6, 262), (2.2, 262), (3.0, 131), (4.0, 110)), 4.1, .4, .8, .015), .55)
    _bub(x, 22, .2, 4.0, .30, (180, 480))
    return x


NEW = {f.__name__: f for f in (letterflock, stamprow, farhum, wiresing, dialwhir, rocketrise, coughout, foilcrackle, foilspin, trolleyrun, arcs, moonsrun, ioplume, lidrattle, tapeup, ringtinkle,
                               signspin, fogwalk, flungup, lastglow, lidsdown, parcelopen, hornback, eggchoir, goldwhale, aliensreach, boardnail, skinstretch, sunpuff, goldsurf, spacebell, fridgeopen,
                               antwhisper, dishturns, souprow, shelfbreak, ravewords, minitractor, grabber, lampsoff12, clogged, foursnores, fourwake, pufcloud, songstops, reelyawn, steamsnore,
                               ladderroll, paperdive, eightlegs, domback, slingplane, oneminute, popthrice, slowlids, allletters, stampmany, leafstorm, beardgrow, shutterdown, ropefish)}
OLD = set(FX.FX)
assert not OLD & set(NEW), OLD & set(NEW)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMLML-MC-LC"),
            [("letterflock", .05, 0), ("stamprow", g(0, .35), -2), ("deskbell", w(0, -1), -8), ("tiptoeoff", w(1) - .1, -9), ("thud", w(1, -1), -6), ("thump" if "thump" in FX.FX else "thud", w(2) - .1, -5), ("pageturn", w(2, 2), -7),
             ("tapezip", w(3, 1), -8), ("teasugar", w(4, 2), -4), ("spoon", w(4, -1), -9), ("spacepedal", w(5) - .1, -3), ("ding", w(5, -1), -11), ("dialwhir", w(6, 1), -2), ("squeak", w(7) - .1, -10), ("farhum", w(8) - .15, -3)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLM-C-"),
            [("wiresing", .05, 0), ("farhum", g(0, .55), -9), ("taptap", w(1) + .1, -8), ("pfff", w(1, -1), -8), ("letterflock", w(2, 1), -9), ("pageturn", w(3) + .2, -5), ("boing", w(3, -1), -10), ("whoosh", w(4, 1), -5),
             ("ringtinkle", w(4, -2), -10), ("eightlegs", w(5, 2), -6), ("smallcar", w(6) - .1, -4), ("honk" if "honk" in FX.FX else "badhorn", w(6, -1), -11), ("bigchew" if "bigchew" in FX.FX else "chew", w(7) + .2, -7), ("towerfall", w(7, -1), -11),
             ("allletters", w(8) - .15, -6), ("farhum", w(8, -1) - .1, -4)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLMC-L"),
            [("drawerrun", .05, -3), ("paper", w(0, -1), -8), ("rocketrise", w(1) - .1, 1), ("teacup" if "teacup" in FX.FX else "tinybell", w(2) + .1, -9), ("wind", w(2, -1), -9), ("coughout", w(3, 2) - .3, 2), ("squeak", w(4) - .05, -8),
             ("breathheld", w(4, -1), -6), ("enginebird" if False else "rocketrise", w(5) - .1, -4), ("countwheel", w(6) - .1, -7), ("tick", w(6, -1), -7), ("onedropfall", w(7) - .1, -1), ("drip", w(7, -1), -7), ("sniff", w(8) + .1, -7), ("sneeze", w(8, -1), -4),
             ("letterflock", w(8, -1) + .1, -5)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLC-ML"),
            [("pageturn", .1, -6), ("squeak", g(0, .5), -9), ("foilcrackle", w(0, -1) - .1, -5), ("darkroad" if False else "rumble", w(1) + .1, -6), ("boing", w(2) - .05, -8), ("coins", w(2, -1), -7), ("arcs", w(3) - .1, 0),
             ("manyfeet", w(4) - .1, -6), ("clock", w(4, -1), -9), ("shopdoor", w(5) - .15, -7), ("trolleyrun", w(5, 1), 0), ("sniff", w(6) + .1, -8), ("stoneknock", w(6, -1), -6), ("foilspin", w(7) - .1, 0), ("spark", w(7, -1) - .2, -5),
             ("foilspin", w(8) - .1, -2), ("foilcrackle", w(8, -1) - .1, -4)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLMLM"),
            [("moonsrun", .05, 0), ("camera", g(0, .5), -9), ("camera", g(0, .85), -9), ("stoneknock", w(1, 1), -8), ("yawn", w(1, -2), -8), ("paper", w(2) - .1, -9), ("breathheld", w(2, -2), -6), ("springjets" if False else "boing", w(3) + .1, -9),
             ("squeak", w(3, -1), -9), ("goldswell", w(4) - .1, -5), ("ioplume", w(4, -2), -8), ("lidrattle", w(5) - .1, 1), ("ioplume", w(6) - .1, 2), ("tapeup", w(7) - .1, 0), ("ioplume", w(8) + .1, -7), ("tinybell", w(8, -1), -10)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-MLC-"),
            [("spacepedal", .05, -2), ("paper", g(0, .5), -9), ("ringtinkle", w(1) - .1, 0), ("brakes", w(1, -2), -8), ("signspin", w(2) - .1, 1), ("goldswell", w(3) - .1, -8), ("mistbell", w(3, -2), -8), ("drumdance", w(4) - .1, -4), ("cheer", w(4, -1), -12),
             ("postbell", w(5) - .1, -4), ("sniff", w(5, -2), -10), ("fogwalk", w(6) - .1, 1), ("squeak", e(6) - .15, -8), ("fogwalk", w(7) - .1, -8), ("flungup", w(7, 2) - .1, 2), ("pageturn", w(8) - .05, -8), ("groan", w(8, -1), -10)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLC-MC-MM-MC-"),
            [("lastglow", .1, -3), ("brakes", g(0, .5), -14), ("camera", w(1, 1), -8), ("tinybell", w(1, -1), -11), ("lastglow", w(2) - .15, 1), ("squeak", w(3) + .1, -9), ("pfff", w(3, 2), -9), ("lastglow", w(4) - .15, -1),
             ("lullaby", w(5) + .1, -8), ("creep", w(5, -1), -12), ("goldswell", w(6) - .1, -9), ("lastglow", w(7) - .1, -5), ("lidsdown", w(8, 0) - .1, 1), ("spacepedal", w(8, -1), -9)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LC-"),
            [("sniff", .1, -6), ("boxsearch", g(0, .4), -5), ("parcelopen", w(1) - .1, 1), ("goldgroove", w(1, -2), -8), ("hornback", w(2) - .1, 1), ("eggchoir", w(3) - .1, 1), ("boxsearch", w(4) - .1, 0), ("drop" if "drop" in FX.FX else "drip", w(4, -1), -8),
             ("goldwhale", w(5) - .1, 1), ("squeak", w(6) - .05, -7), ("boing", w(6, -1), -8), ("aliensreach", w(7) - .1, 0), ("lidslam", w(8) - .1, -4), ("boardnail", w(8, 1), 0)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMC-L"),
            [("paper", .1, -6), ("paper", g(0, .5), -7), ("skinstretch", w(1) - .1, 2), ("shopdoor", w(2) + .1, -8), ("slurp", w(2, -2), -11), ("goldswell", w(3) - .1, -6), ("bubbleborn", w(3, -1) - .3, -7), ("tiptoeoff", w(4) - .1, -3), ("creep", w(4, -2), -9),
             ("latchclack", e(4) - .1, -7), ("sunpuff", w(5) - .1, 2), ("goldsurf", w(6) - .1, 1), ("scream" if False else "squeak", w(6, -1), -8), ("spacebell", w(7, 2) - .2, 3), ("fanfare", w(8) - .1, -7), ("clap", w(8, -1), -9)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLMC-M"),
            [("creep", .1, -8), ("pfff", g(0, .5), -8), ("fridgeopen", w(1) + .1, 0), ("twinkle" if "twinkle" in FX.FX else "tinybell", w(1, -1), -11), ("fridgeopen", w(2) - .1, -3), ("fridgeopen", w(2, -1), -5), ("onedropfall", w(3) - .1, -4), ("antwhisper", w(3, -2), 1),
             ("knuckle", w(4, 0) + .3, -9), ("antwhisper", w(4, -1), -3), ("dishturns", w(5) - .1, 1), ("souprow", w(6) - .1, 1), ("slurp", w(6, -1), -10), ("hush", w(7) - .1, -3), ("tiptoeoff", w(8) - .1, -8), ("antwhisper", w(8, -1), -4)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LMMLMC-LML"),
            [("lidcreak", .1, -6), ("flyband" if False else "tinybell", g(0, .6), -11), ("scalepans", w(1) - .1, -4), ("boing", w(1, -2), -9), ("groan", w(2) - .05, -11), ("coldsilk" if False else "squeak", w(2, -1), -10), ("ravewords", w(3, 1), 1), ("bellyhum", w(4) - .1, -5),
             ("bitecrack", w(4, -1), -6), ("shelfbreak", w(5) - .1, 3), ("minitractor", w(6) - .1, 1), ("grabber", w(7, 1) - .1, 2), ("grabber", w(7, -4), -3), ("brushes", w(8) - .1, -4), ("sneeze", w(8, -1) - .2, -11)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "MLMC-MC-LMC-"),
            [("lampsoff12", .2, 1), ("clothfall", w(1) + .1, -4), ("hops", w(1, -1), -9), ("clogged", w(2) - .1, 1), ("sniff", w(3) - .05, -7), ("sneeze", w(3, -1), -3), ("foursnores", w(4) - .1, 2), ("noseblow", w(5) + .1, -5), ("groan", w(5, -1), -11),
             ("fourwake", w(6, 2) - .1, 2), ("smallroar" if False else "rocketrise", w(6, -1) - .3, -8), ("potparty" if False else "glasshum", w(7) - .1, -11), ("teeth", w(7, 1), -5), ("pufcloud", w(8, 2) - .25, 3), ("squeak", w(8, -1), -10)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLC-LC-"),
            [("songstops", .1, 1), ("farhum", w(1) - .1, -3), ("ropehum", w(1, 2), -10), ("reelyawn", w(2) + .1, 1), ("steamsnore", w(3) - .1, 1), ("hush", w(3, -1), -10), ("ladderroll", w(4) - .1, 1), ("paperdive", w(5) - .15, 1), ("sneeze", w(5, 1), -8),
             ("eightlegs", w(5, 2), -2), ("paperdive", w(6) - .2, 0), ("goldswell", w(6, 1), -8), ("hammer", w(7) + .1, -9), ("suck", w(7, -1), -7), ("domback", w(8) - .1, 2), ("letterflock", w(8, -1) - .1, -5)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMMC-LL"),
            [("slingplane", .05, 1), ("ding", w(0, -1), -12), ("clock", w(1) - .1, -7), ("squeak", w(1, -1), -10), ("oneminute", w(2) - .3, 3), ("popthrice", w(3) - .1, 1), ("clothfall", w(4) + .1, -7), ("lullaby", w(4, 2), -8), ("slowlids", w(5) + .1, 0),
             ("snore", w(5, -1), -9), ("allletters", w(6) - .2, 2), ("cheer", w(7) - .1, -10), ("drumdance", w(7, 1), -5), ("spacepedal", w(8) - .1, -4), ("letterflock", w(8, 1), -2)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-MLC"),
            [("stampmany", .05, 1), ("goldswell", w(1) - .1, -6), ("lastglow", w(1, -2), -6), ("leafstorm", w(2) - .1, 2), ("lastglow", w(3) - .1, -4), ("moonblink", w(3, -2), -8), ("beardgrow", w(4) - .1, 1), ("lidsdown", w(5) + .3, -2), ("lastglow", w(5, 3), 0),
             ("postbell", w(5, -2), -12), ("shutterdown", w(6) - .1, 1), ("ropefish", w(7, 2) - .1, 1), ("creep", w(7, -2), -10), ("squeak", w(8) - .05, -9), ("tiptoeoff", w(8, 1), -9), ("boing", w(8, -1), -8)])


SCENES = {f"o{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
