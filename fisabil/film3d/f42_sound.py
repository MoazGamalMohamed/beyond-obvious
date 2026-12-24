"""Story sounds of film 42, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A printing house at midnight: a press that breathes, type that rattles in its drawers, a beak that clicks and a handbag that keeps its secret; old motors in the red sand, a brush, a stamp as high as a
door; a lamp in the face; an egg that opens like a gate, and inside it a heart; paper rain, a brake, a house of cards; a tray full of sand; a bakery where only rings are baked, a hippo on a see-saw;
paint, a moustache, a coin that will not fall; a dinosaur of cotton with a sewing machine; twenty-four little lamps; a wall of sand, and then nothing at all; the press again; and a peep.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 41."""
import numpy as np
import sfx as FX
import f41_sound                                                   # registers the sounds of films 5 to 41 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _swish, _flap
from f32_sound import _noise, _add, _t, _z, _hit, _ping, moves, _creak, _boom

SR = FX.SR
R = np.random.default_rng(42000)
sin, pi = np.sin, np.pi


def _click(f=700, a=1.):
    """A beak closes: two small pieces of wood."""
    x = _z(.09)
    _add(x, 0, _hit(.03, 500, 2000, 110), .8 * a)
    _add(x, .004, _boom(f, .05, 70), .5 * a)
    return x


def _wood(f=190, q=26, a=1.):
    return a * _boom(f, .22, q)


def _sheet(l_=.3, a=1.):
    """One sheet of paper goes through the air."""
    n = int(l_ * SR)
    return a * _noise(n, 450, 2100) * np.hanning(n) ** 1.4 * (.6 + .4 * sin(2 * pi * 17 * np.arange(n) / SR))


def _peep(f=900, a=.5):
    """The child: a round short whistle that goes up."""
    return a * _tone(((0, f), (.05, f * 1.35), (.12, f * 1.1)), .13, .012, .05)


def _hum(f, d, a=.4):
    """Somebody hums without words."""
    return a * _tone(f, d, min(.25, d / 4), min(.5, d / 2), .010)


def nightpress():
    """The press breathes in the dark: a drum turns, a belt slaps, letters sleep."""
    d = 3.6
    x = _z(d)
    for i in range(6):
        t = .05 + .55 * i
        _add(x, t, _swish(.42, 90, 420), .7)
        _add(x, t + .30, _hit(.10, 120, 650, 34), .55)
        _add(x, t + .44, _wood(96, 20), .45)
    return x


def beakclicks():
    """A telegram in a language of beaks: short, short, long."""
    x = _z(1.7)
    for t in (.02, .16, .42, .56, .70, 1.02, 1.32):
        _add(x, t, _click(R.uniform(600, 780)), .9)
    return x


def bagshut():
    """The brass clasp of an old handbag."""
    return _seq(.7, [(.02, _creak(.18, 260, 340), .3), (.24, _click(980), .9), (.27, _ping(760, .3, 12), .35), (.30, _wood(150), .4)])


def typerattle():
    """A hundred drawers full of letters shiver."""
    x = _z(1.8)
    for i in range(60):
        _add(x, R.uniform(0, 1.5) * R.uniform(.3, 1), _hit(.022, 600, 2100, 140), R.uniform(.12, .45))
    return x


def oldmotors():
    """Three old cars climb a dune: coughs, a horn like a goose."""
    d = 3.6
    u = _t(d)
    f = np.interp(u, [0, 1.4, 2.2, d], [11, 14, 10, 13])
    ph = np.cumsum(f) / SR
    e = np.exp(-(ph % 1) * 6)
    x = _noise(len(u), 70, 420) * e * 1.1 + .5 * sin(2 * pi * 62 * u) * e
    _add(x, 1.5, _tone(((0, 330), (.12, 300), (.3, 312)), .3, .03, .08), .35)
    _add(x, 1.9, _tone(((0, 330), (.10, 290), (.36, 300)), .36, .03, .1), .35)
    return x * _env(d, (0, 0), (.3, 1), (3., 1), (d, 0))


def camelsays():
    """A camel has an opinion."""
    u = _t(1.5)
    x = np.tanh(2.2 * _tone(((0, 120), (.4, 165), (.9, 140), (1.5, 98)), 1.5, .15, .4, .03)) * (.6 + .4 * sin(2 * pi * 23 * u))
    return FX._lp(x, 850)


def sandbrush():
    """A soft brush takes sand off an egg, stroke by stroke."""
    x = _z(2.5)
    for i in range(7):
        _add(x, .04 + .33 * i, _swish(.24, 500 + 60 * (i % 2), 2000), .55)
        _add(x, .20 + .33 * i, _drip(1000 + 70 * i, .12), .3)
    return x


def eggspoon():
    """A spoon is about to knock on a breakfast that is seventy-five million years old: stone."""
    return _seq(1.2, [(.05, _swish(.2, 300, 1000), .4), (.30, _hit(.05, 400, 1700, 70), 1.), (.31, _ping(620, .5, 8), .4), (.62, _hit(.05, 400, 1700, 70), .7), (.63, _ping(590, .5, 9), .3)])


def doorstamp():
    """A stamp as high as a door comes down; the room jumps; dust."""
    return _seq(1.8, [(.0, _swish(.34, 90, 600), .7), (.32, _boom(52, 1.1, 5), 1.2), (.33, _hit(.2, 90, 900, 18), .8), (.55, _swish(.9, 300, 1100), .22)])


def teaquestion():
    """The steam of a cup of tea bends into a question mark."""
    x = _z(2.)
    _add(x, 0, _swish(1.7, 350, 1300), .3)
    _add(x, .35, _hum(((0, 300), (.35, 380), (.6, 340), (1., 520)), 1.05), .55)
    return x


def lineup():
    """A police wall: a lamp clacks on, a shutter, a number is hung up."""
    return _seq(1.9, [(.02, _hit(.05, 200, 1200, 60), .8), (.03, _tone(118, 1.6, .02, .7), .12), (.62, _click(520), 1.), (.70, _hit(.05, 400, 1600, 90), .5), (1.2, _wood(210), .6), (1.32, _creak(.3, 240, 200), .25)])


def carpetwalkers():
    """Many shoes pass by on stone, nobody stops."""
    x = _z(3.)
    for i in range(22):
        _add(x, R.uniform(0, 2.7), _hit(.045, 180, 900, 60), R.uniform(.25, .7))
    return x * _env(3., (0, .3), (1., 1), (2.4, .8), (3., 0))


def lampface():
    """A lamp is bent down on a long arm: springs, a hot hiss, a small ouch."""
    return _seq(2.2, [(.02, _creak(.6, 150, 230), .5), (.7, _hit(.03, 300, 1300, 90), .6), (1.15, _swish(.4, 700, 2200), .35), (1.3, _tone(((0, 420), (.1, 640), (.3, 380)), .32, .02, .1, .01), .45)])


def bonescreen():
    """A screen of light is switched on: a hum, and somewhere little bones."""
    x = _z(2.6)
    u = _t(2.6)
    _add(x, 0, (sin(2 * pi * 100 * u) + .5 * sin(2 * pi * 151 * u)) * _env(2.6, (0, 0), (.1, 1), (2.2, .8), (2.6, 0)), .22)
    for i in range(6):
        _add(x, .7 + .13 * i, _boom(420 + 60 * ((i * 3) % 5), .14, 34), .35)
    return x


def lizardturns():
    """A lizard turns round very slowly, gulps, and is gone."""
    return _seq(2.2, [(.1, _creak(.8, 190, 330, 5, 9), .35), (1.0, _drip(260, .8), .8)] + [(1.45 + .055 * i, _hit(.03, 300, 1300, 100), .5 - .04 * i) for i in range(10)])


def bagshower():
    """A handbag is turned out over a table: comb, glasses, a ball of wool, a stone."""
    return _seq(2.4, [(.1, _swish(.4, 250, 1100), .5), (.45, _hit(.05, 400, 1700, 70), .7), (.70, _ping(560, .3, 14), .4), (.95, _wood(130), .5), (1.10, _hit(.06, 200, 900, 50), .4), (1.35, _boom(240, .16, 24), .7), (1.62, _hit(.03, 500, 1800, 90), .5), (1.72, _hit(.03, 500, 1800, 90), .3)])


def cardhouse():
    """A tower of cards breathes in, leans, and lies down."""
    x = _z(2.6)
    _add(x, 0, _creak(.8, 200, 260, 6, 12), .25)
    for i in range(34):
        _add(x, .85 + 1.1 * (i / 34) ** .7, _hit(.035, 450, 1900, 80), R.uniform(.3, .75))
    _add(x, 1.9, _swish(.5, 250, 900), .35)
    return x


def calendarwind():
    """Seventy years leave a calendar, leaf by leaf, faster and faster."""
    x = _z(3.2)
    t, s = 0., .34
    while t < 2.8:
        _add(x, t, _sheet(.22), .6)
        t += s
        s = max(.045, s * .86)
    return x


def egggates():
    """An egg as high as a tower opens: a crack like lightning, two hinges of shell, warm air."""
    return _seq(4., [(.05, _hit(.12, 200, 1700, 24), .9), (.10, _hit(.3, 150, 900, 12), .5), (.55, _creak(1.6, 74, 104, 5, 11), .7), (.8, _boom(48, 1.6, 3), .5), (1.6, _hum(196, 2.2), .35), (1.6, _hum(294, 2.2), .25)])


def withinegg():
    """Inside the egg: a small heart in warm water."""
    x = _z(4.)
    _add(x, 0, _noise(int(4 * SR), 60, 240) * _env(4., (0, 0), (.6, 1), (3.2, 1), (4., 0)), .35)
    for i in range(6):
        _add(x, .25 + .62 * i, _boom(74, .22, 18), .95)
        _add(x, .42 + .62 * i, _boom(62, .22, 20), .6)
    return x


def babysneeze():
    """Somebody not yet born sneezes."""
    return _seq(1.5, [(.05, _hum(((0, 420), (.25, 560), (.5, 700)), .55), .35), (.66, _swish(.22, 500, 2100), .9), (.66, _tone(((0, 760), (.12, 430)), .16, .01, .06), .4), (1.05, _peep(620), .4)])


def beakcarousel():
    """Five beaks go round on a ring of brass: quack, squawk, hoot, snip."""
    x = _z(2.8)
    for i in range(14):
        _add(x, .02 + .19 * i, _ping(420 + 50 * (i % 4), .2, 22), .22)
    _add(x, .30, np.tanh(3 * _tone(((0, 260), (.14, 210)), .18, .02, .05)), .30)
    _add(x, .95, _tone(((0, 600), (.1, 830), (.2, 560)), .22, .01, .06, .03), .35)
    _add(x, 1.5, _hum(((0, 280), (.2, 300), (.45, 270)), .5), .5)
    _add(x, 2.2, _click(900), .9)
    return x


def nestlights():
    """One egg after the other gets a light: a soft glass row upwards."""
    x = _z(2.8)
    for i, f in enumerate((294, 330, 392, 440, 494, 588, 660, 784)):
        _add(x, .05 + .24 * i, _ping(f, 1., 5), .34)
    return x


def prampush():
    """A pram on brass wheels over cobbles, on tiptoe."""
    x = _z(3.)
    for i in range(17):
        _add(x, .04 + .17 * i, _hit(.04, 200, 1000, 70), .35 + .2 * (i % 2))
        if i % 3 == 0:
            _add(x, .06 + .17 * i, _creak(.14, 330, 420), .22)
    return x


def newsrain():
    """It rains newspapers."""
    x = _z(3.4)
    for i in range(40):
        _add(x, R.uniform(0, 3.), _sheet(R.uniform(.18, .42)), R.uniform(.2, .55))
    for i in range(9):
        _add(x, R.uniform(.5, 3.1), _hit(.07, 150, 900, 40), .4)
    return x


def clawprints():
    """A small foot on an ink pad, a small foot on paper."""
    x = _z(2.)
    for i in range(5):
        _add(x, .03 + .38 * i, _hit(.05, 120, 600, 60), .7)
        _add(x, .20 + .38 * i, _hit(.04, 300, 1400, 80), .6)
        _add(x, .25 + .38 * i, _peep(780 + 40 * i), .18)
    return x


def pressbrake():
    """The great press is stopped with a lever and a whole robot: a groan of iron, then it swallows its pages backwards."""
    d = 4.
    x = _z(d)
    t, s = 0., .13
    while t < 1.5:
        _add(x, t, _hit(.10, 100, 700, 30), .7)
        t += s
        s *= 1.13
    _add(x, .55, _creak(1.25, 330, 150, 26, 10), .55)
    _add(x, 1.75, _boom(58, .9, 6), .9)
    t = 2.35
    while t < 3.7:
        _add(x, t, (_hit(.16, 120, 700, 16))[::-1], .5)
        t += .22
    return x


def paperblind():
    """A headline as long as a street rolls out, holds, and snaps back like a blind."""
    return _seq(2.6, [(.02, _sheet(.9), .8), (.95, _creak(.6, 260, 380), .3), (1.62, _hit(.05, 300, 1700, 60), 1.), (1.64, _swish(.4, 400, 1800), .7), (2.0, _wood(140), .6)])


def scaletip():
    """A mountain of newspapers falls into the pan; the chick goes up like a cork."""
    return _seq(2.4, [(.03 + .15 * i, _hit(.08, 110, 700, 36), .7) for i in range(7)] + [(1.05, _creak(.5, 190, 300), .4), (1.25, _tone(((0, 260), (.4, 700)), .42, .02, .1), .35), (1.7, _peep(1000), .7), (1.9, _ping(470, .5, 9), .3)])


def chalkdraw():
    """A shining chalk draws a back, a neck, two wings on the air."""
    x = _z(2.8)
    for i, l_ in enumerate((.5, .3, .42, .42, .3, .2)):
        _add(x, .03 + .45 * i, _swish(l_, 700, 2300), .42)
        _add(x, .03 + .45 * i, _ping(392 * 1.122 ** i, .7, 6), .16)
    return x


def groundopens():
    """A stair of layers goes down into the time before; far below, one click of a camera."""
    return _seq(3.4, [(.05 + .16 * i, _boom(96 - 5 * i, .5, 9), .8 - .05 * i) for i in range(11)] + [(2.35, _click(500), .8), (2.37, _swish(.5, 300, 1300), .25)])


def sandtray():
    """A tray full of dry sand is rocked, to and fro."""
    x = _z(3.4)
    for i in range(6):
        _add(x, .02 + .52 * i, _swish(.62, 380, 1900 if i % 2 else 1500), .5)
        _add(x, .3 + .52 * i, _creak(.14, 170, 150), .14)
    return x


def picturecomes():
    """The sand goes back like a tide, and under it lies the picture: slow chord."""
    x = _z(4.2)
    _add(x, 0, _swish(2.6, 260, 1500), .5)
    for i, f in enumerate((147, 220, 294, 370)):
        _add(x, 1. + .28 * i, _hum(f, 2.9 - .28 * i), .34)
    return x


def fathen():
    """A fat hen, asked for her opinion."""
    x = _z(2.2)
    for i, t in enumerate((.03, .22, .40, .62, 1.05, 1.24, 1.44)):
        f = 330 if i % 7 != 3 else 470
        _add(x, t, np.tanh(2 * _tone(((0, f), (.04, f * 1.5), (.13, f * .9)), .15 + .16 * (i in (3, 6)), .012, .06)), .33)
    return FX._lp(x, 1900)


def wiresit():
    """Five birds sit down on one wire: it sings, it sags."""
    return _seq(2.8, [(.03 + .28 * i, _tone(((0, 210 - 18 * i), (.5, 196 - 18 * i)), .9, .01, .7, .02), .35) for i in range(5)] + [(1.75, _tone(((0, 150), (.3, 96), (1., 104)), 1., .02, .7, .04), .6)])


def threeeggs():
    """Crack. A smile. Crack. No smile. Crack."""
    x = _z(3.2)
    for t in (.10, 1.15, 2.20):
        _add(x, t, _hit(.05, 400, 2000, 60), 1.)
        _add(x, t + .02, _hit(.09, 200, 1100, 34), .6)
        _add(x, t + .10, _drip(210, .8), .7)
        _add(x, t + .28, _drip(170, .6), .5)
    return x


def threesafes():
    """A safe in a safe in a safe: the wheel ticks, the door, again, again smaller."""
    x = _z(3.6)
    for k in range(3):
        t = 1.12 * k
        for i in range(5):
            _add(x, t + .02 + .09 * i, _hit(.02, 600, 2100, 150), .45)
        _add(x, t + .52, _boom(80 * 1.5 ** k, .35, 14), .9 - .2 * k)
        _add(x, t + .60, _creak(.42, 130 * 1.4 ** k, 180 * 1.4 ** k), .3)
    return x


def springscale():
    """The hand of the scale goes round three times and the spring takes leave."""
    return _seq(2.4, [(.0, _tone(((0, 170), (.8, 620)), .85, .05, .1), .3), (.86, _click(420), .8)] + [(.95 + .16 * i, _tone(((0, 300), (.05, 420), (.12, 280)), .15, .01, .08, .02), .5 - .06 * i) for i in range(7)])


def ringbakery():
    """The bell over the door, trays, and a cake that rolls away."""
    x = _z(3.2)
    for i in range(4):
        _add(x, .02 + .16 * i, _ping(784 if i % 2 else 988, .7, 7), .32)
    for i in range(12):
        _add(x, .9 + .16 * i, _boom(120 + 14 * (i % 2), .1, 30), .5)
    return x


def lonelyfiddle():
    """A violin plays by itself for a cake without a middle."""
    x = _z(3.6)
    for t, f, l_ in ((.05, 440, .9), (.85, 415, .7), (1.5, 370, .6), (2.05, 330, 1.4)):
        y = _tone(f, l_, .12, .3, .022) + .4 * _tone(2 * f, l_, .14, .3, .022) + .2 * _tone(3 * f, l_, .16, .3, .022)
        _add(x, t, FX._lp(y, 1900), .32)
    return x


def liftdown():
    """She comes down like a lift, exactly into the hole."""
    return _seq(3., [(.02, _tone(((0, 392), (2., 147)), 2.1, .1, .3), .35), (.02, _swish(2.1, 160, 700), .3), (2.1, _hit(.16, 90, 500, 20), .7), (2.25, _ping(494, .7, 6), .4)])


def craneegg():
    """A crane sets down one egg: a winch, a hook, done."""
    x = _z(2.8)
    for i in range(15):
        _add(x, .02 + .12 * i, _hit(.03, 260, 1200, 90), .4)
    _add(x, .02, _tone(((0, 130), (1.7, 98)), 1.8, .1, .2), .25)
    return x + _seq(2.8, [(1.95, _hit(.06, 300, 1300, 50), .6), (2.1, _ping(588, .6, 8), .35)])


def hippofly():
    """A see-saw: an enormous foot, and a hippopotamus leaves the picture upwards."""
    return _seq(3.2, [(.02, _boom(44, 1., 5), 1.2), (.04, _hit(.25, 80, 600, 14), .8), (.12, _tone(((0, 130), (1.2, 760)), 1.25, .02, .4), .42), (1.35, _hum(((0, 170), (.2, 230), (.7, 150)), .8), .4), (2.45, _hit(.05, 200, 900, 50), .4), (2.6, _hit(.05, 200, 900, 50), .25)])


def hippobed():
    """A hippo turns round three times on straw and falls asleep."""
    x = _z(3.6)
    for i in range(9):
        _add(x, .02 + .21 * i, _swish(.2, 300, 1500), .45)
        _add(x, .05 + .21 * i, _boom(66, .2, 18), .55)
    _add(x, 2.05, _hit(.3, 70, 450, 10), .8)
    u = _t(1.2)
    _add(x, 2.4, _noise(len(u), 80, 420) * np.hanning(len(u)) * (.5 + .5 * sin(2 * pi * 24 * u)), .7)
    return x


def giantnest():
    """The great cousin takes one step beside the nest."""
    return _seq(3., [(.02, _boom(40, 1.6, 3.4), 1.2), (.05, _hit(.3, 70, 420, 11), .6), (1.45, _boom(42, 1.4, 3.6), 1.), (1.9, _hum(((0, 82), (.5, 98), (1., 74)), 1.), .5)])


def nestmatch():
    """A stadium full of eggs: a whistle, a kick, the wave."""
    x = _z(3.4)
    u = _t(.5)
    _add(x, .02, sin(2 * pi * 1250 * u + 5 * sin(2 * pi * 28 * u)) * np.hanning(len(u)) ** .4, .16)
    _add(x, .70, _boom(110, .2, 20), 1.)
    for i in range(26):
        _add(x, 1. + .08 * i, _peep(520 + 30 * (i % 9)), .3)
    return x


def brushsplash():
    """Wide strokes of brown, and some for the neighbours."""
    x = _z(3.)
    for i in range(5):
        _add(x, .02 + .55 * i, _swish(.42, 280, 1300), .7)
        for k in range(3):
            _add(x, .38 + .55 * i + .05 * k, _drip(R.uniform(260, 520)), .4)
    return x


def bucketwash():
    """A bucket tips; the brown runs off; below it something rings like glass."""
    return _seq(3.4, [(.02, _creak(.3, 200, 260), .4), (.32, _swish(1.6, 180, 1500), .9), (.36, _hit(.2, 100, 800, 14), .6)] + [(1.6 + .13 * i, _drip(R.uniform(330, 700)), .4) for i in range(6)] + [(2.2, _ping(588, 1.1, 4), .45), (2.35, _ping(740, 1., 5), .3)])


def colourclimbs():
    """A colour climbs up in a glass pipe."""
    x = _z(2.6)
    _add(x, 0, _tone(((0, 180), (2.2, 720)), 2.3, .2, .3, .008), .3)
    for i in range(16):
        _add(x, .05 + .14 * i, _drip(260 + 32 * i), .32)
    return x


def poolthud():
    """He runs, he jumps, and the pool is a desert."""
    return _seq(2.6, [(.02 + .11 * i, _hit(.04, 200, 900, 60), .5) for i in range(7)] + [(.85, _tone(((0, 320), (.35, 640), (.7, 380)), .72, .03, .15), .3), (1.58, _hit(.3, 80, 700, 12), 1.1), (1.6, _swish(.7, 300, 1400), .4), (2.0, _creak(.3, 420, 330), .25)])


def nightsniff():
    """Something large sniffs to the left and to the right; an egg holds its breath."""
    x = _z(3.2)
    for t in (.1, .3, .5, 1.35, 1.55, 1.75):
        _add(x, t, _swish(.17, 350, 1500), .7)
    _add(x, 2.25, _hum(((0, 78), (.4, 92), (.8, 70)), .85), .7)
    return x


def boxhops():
    """A box with a bow hops; something in it whistles."""
    return _seq(2.6, [(.02 + .5 * i, _wood(120 + 10 * i, 18), .9) for i in range(4)] + [(.28 + .5 * i, _tone(((0, 620), (.08, 800), (.18, 700)), .2, .02, .06), .25) for i in range(4)])


def chairpile():
    """A chair, a table, a footstool, a glass: he sits. Creak."""
    return _seq(3.2, [(.02, _wood(150), .8), (.42, _wood(190), .7), (.75, _hit(.05, 400, 1600, 70), .5), (.80, _ping(660, .4, 10), .3), (1.1, _wood(230), .6), (1.6, _swish(.4, 200, 800), .4), (2.1, _creak(.6, 170, 120, 5, 14), .5), (2.8, _hit(.06, 200, 1100, 40), .8)])


def hatparade():
    """His hat, her hat, his hat."""
    x = _z(2.6)
    for i in range(3):
        _add(x, .03 + .82 * i, _swish(.26, 250, 1100), .5)
        _add(x, .27 + .82 * i, _hit(.06, 120, 700, 50), .6)
        _add(x, .36 + .82 * i, _ping((392, 494, 392)[i], .5, 9), .3)
    return x


def tenbows():
    """Ten robots bow in time: ten neck springs."""
    x = _z(3.2)
    for i in range(3):
        for k in range(5):
            _add(x, .02 + 1.05 * i + .06 * k, _creak(.26, 230 + 18 * k, 170 + 14 * k), .24)
        _add(x, .5 + 1.05 * i, _tone(((0, 190), (.1, 260), (.3, 210)), .35, .01, .2, .03), .3)
    return x


def bonerings():
    """A lamp goes along a sawn bone: ring after ring; one place stays silent."""
    return _seq(3., [(.05 + .3 * i, _ping(330 * 1.09 ** i, .8, 6), .34) for i in range(6)] + [(2.2, _boom(90, .5, 9), .5)])


def tashfalls():
    """Flash; a moustache slides, slides, and falls into a handbag."""
    return _seq(3., [(.02, _hit(.05, 300, 1700, 60), .8), (.04, _swish(.5, 500, 1900), .3), (1.0, _tone(((0, 520), (.9, 240)), .95, .05, .1, .015), .35), (2.05, _hit(.05, 200, 900, 60), .5), (2.3, _click(980), .9)])


def coinspins():
    """A coin as big as a table that does not want to fall."""
    d = 3.8
    x = _z(d)
    u = _t(d)
    f = np.interp(u, [0, d], [6.5, 9.5])
    ph = np.cumsum(f) / SR
    _add(x, 0, (sin(2 * pi * 410 * u) + .5 * sin(2 * pi * 634 * u)) * (.45 + .55 * np.abs(sin(pi * ph))) * _env(d, (0, 0), (.2, 1), (3.3, .9), (d, 0)), .28)
    return x


def threekeys():
    """A machine with three keys: Sir: crossed out. Madam: crossed out. Neighbour: a bell."""
    x = _z(3.4)
    for i in range(3):
        t = 1.08 * i
        _add(x, t + .02, _hit(.07, 120, 900, 40), 1.)
        _add(x, t + .14, _sheet(.35), .5)
        if i < 2:
            _add(x, t + .58, _swish(.12, 600, 2100), .7)
            _add(x, t + .74, _swish(.12, 600, 2100), .7)
    _add(x, 2.85, _ping(784, .8, 6), .5)
    return x


def emudrum():
    """The emu speaks from deep in the throat, like a drum in a barrel; crickets of a warm evening."""
    x = _z(3.2)
    for i in range(7):
        _add(x, .05 + .36 * i + .04 * (i % 2), _boom(66 + 5 * (i % 3), .34, 9), .9)
    return x


def suitcasestroll():
    """Somebody goes on holiday: long steps, a hum, a handle that squeaks."""
    x = _z(3.6)
    for i in range(9):
        _add(x, .02 + .36 * i, _hit(.06, 120, 650, 44), .5)
        if i % 2:
            _add(x, .1 + .36 * i, _creak(.12, 360, 420), .16)
    for t, f, l_ in ((.3, 330, .3), (.65, 392, .3), (1., 440, .5), (1.6, 392, .3), (1.95, 330, .3), (2.3, 294, .8)):
        _add(x, t, _hum(f, l_), .4)
    return x


def eggrelay():
    """A relay with an egg: running feet, a gentle hand-over, a stopwatch."""
    return _seq(3., [(.02 + .10 * i, _hit(.05, 130, 700, 50), .6) for i in range(11)] + [(1.2, _drip(420, .8), .7), (1.45, _click(900), .8)] + [(1.6 + .10 * i, _hit(.05, 130, 700, 50), .5 - .05 * i) for i in range(9)])


def feverglass():
    """A thermometer goes up like a rocket, comes down with a sigh."""
    return _seq(3., [(.05, _tone(((0, 230), (.9, 980)), .95, .05, .08), .34), (1.0, _ping(880, .5, 9), .3), (1.45, _tone(((0, 620), (1.1, 170)), 1.2, .05, .3, .01), .34), (1.5, _swish(1., 200, 800), .3)])


def plandrops():
    """A plan as high as a house rolls down; lines light up."""
    return _seq(3., [(.02, _sheet(1.), .9), (.95, _wood(110), .8)] + [(1.3 + .12 * i, _ping(440 * 1.06 ** (2 * i), .6, 8), .24) for i in range(9)])


def dinoapart():
    """The model flies apart politely: lid, wings, head on a spring; hello? and back."""
    return _seq(3.4, [(.02, _hit(.06, 200, 1100, 50), .7), (.12, _tone(((0, 210), (.35, 640)), .4, .02, .1, .02), .4), (.55, _hum(((0, 260), (.2, 330)), .3), .4), (.95, _hum(((0, 260), (.2, 330)), .3), .18), (1.3, _hum(((0, 260), (.2, 330)), .3), .08), (2.0, _swish(.3, 200, 900), .5), (2.3, _hit(.2, 90, 700, 18), .9), (2.6, _wood(180), .5)])


def sewsong():
    """The sewing machine sings while the cotton flies."""
    d = 3.6
    x = _z(d)
    for i in range(66):
        _add(x, .02 + .05 * i, _hit(.022, 300, 1500, 130), .34 + .12 * (i % 2))
    for t, f in ((.2, 294), (.7, 370), (1.2, 440), (1.7, 370), (2.2, 330), (2.7, 294)):
        _add(x, t, _hum(f, .55), .34)
    return x


def timeclock():
    """The best job of the world: slippers, a sip, a card in the clock."""
    return _seq(2.6, [(.05, _swish(.25, 250, 1000), .3), (.55, _drip(300, .6), .5), (.75, _drip(260, .5), .4), (1.35, _hit(.05, 300, 1400, 60), 1.), (1.36, _ping(660, .6, 7), .35), (1.9, _hum(((0, 290), (.6, 210)), .65), .4)])


def warmwaves():
    """Warmth, if one could hear it: slow swells that do not reach the edge."""
    x = _z(4.)
    for i in range(3):
        _add(x, .05 + 1.2 * i, _hum(((0, 98), (.7, 147), (1.5, 104)), 1.6), .8)
        _add(x, .25 + 1.2 * i, _hum(((0, 196), (.6, 294), (1.2, 208)), 1.3), .32)
    return x


def eggteeth():
    """Nine cold eggs: little teeth."""
    x = _z(3.)
    for i in range(80):
        t = R.uniform(0, 2.8)
        if (t * 2.2) % 1 < .7:
            _add(x, t, _hit(.016, 700, 2200, 200), R.uniform(.15, .5))
    return x


def sunapron():
    """The sun gets up, ties an apron, rolls up its sleeves."""
    x = _z(4.)
    for i, f in enumerate((147, 185, 220, 294, 370, 440)):
        _add(x, .05 + .3 * i, _hum(f, 3.6 - .3 * i), .30)
    _add(x, 2.4, _swish(.25, 300, 1200), .4)
    _add(x, 2.75, _swish(.25, 300, 1200), .4)
    return x


def roofslides():
    """A roof with tiles, a chimney and a weathercock slides off like a hat."""
    x = _z(3.2)
    _add(x, .02, _creak(.7, 150, 110, 6, 14), .5)
    for i in range(30):
        _add(x, .7 + 1.4 * (i / 30) ** .8, _hit(.05, 220, 1300, 50), R.uniform(.25, .6))
    _add(x, 2.15, _boom(70, .7, 7), 1.)
    _add(x, 2.45, _creak(.4, 520, 430), .2)
    return x


def lamphours():
    """Twenty-four small lamps go on in a ring, like hours."""
    x = _z(4.4)
    for i in range(24):
        _add(x, .04 + .165 * i, _ping((294, 370, 440, 588)[i % 4] * (1 if i < 12 else 1.122), 1., 5), .22)
    return x


def onceupon():
    """A big book by a small lantern: a page turns, a paper figure stands up; a lullaby hummed by a robot."""
    x = _z(4.)
    _add(x, .05, _sheet(.5), .5)
    _add(x, .70, _hit(.05, 300, 1300, 60), .4)
    for t, f, l_ in ((1., 294, .5), (1.5, 370, .5), (2., 330, .5), (2.5, 294, 1.2)):
        _add(x, t, _hum(f, l_), .42)
    return x


def sevenknocks():
    """Seven little ones knock from inside: one asks, the others answer."""
    x = _z(3.4)
    for t, f in ((.1, 480), (.22, 480), (1.1, 520), (1.45, 430), (1.8, 560), (2.02, 500), (2.35, 460), (2.65, 540)):
        _add(x, t, _boom(f, .10, 38), .7)
        _add(x, t, _hit(.02, 500, 1700, 140), .4)
    return x


def lampdark():
    """A lamp follows footprints through mud, stops, and is switched off."""
    return _seq(3.4, [(.05 + .42 * i, _swish(.2, 120, 600), .5) for i in range(5)] + [(.16 + .42 * i, _drip(230, .5), .35) for i in range(5)] + [(2.75, _click(480), .7)])


def slowbreath():
    """Somebody large breathes over twenty-four eggs."""
    x = _z(4.6)
    _add(x, .05, _swish(1.9, 120, 620), .8)
    _add(x, 2.25, _swish(2.2, 90, 430), .7)
    return x


def shadowstays():
    """Two fern wings rustle: up, down, up; then only the wind."""
    return _seq(3.6, [(.05, _swish(.4, 300, 1400), .5), (.95, _swish(.4, 300, 1400), .5), (1.75, _swish(.4, 300, 1400), .4), (2.3, _swish(1.2, 110, 420), .5)])


def nightriver():
    """Rain on a river that rises, far from the nest."""
    d = 4.6
    x = _noise(int(d * SR), 200, 1500) * _env(d, (0, 0), (1.2, .5), (3.6, .8), (d, 0)) * .30
    x = x + _noise(len(x), 60, 260) * _env(d, (0, 0), (2., .7), (3.8, 1), (d, 0)) * .55
    return x


def farlamps():
    """One small light answers another over a whole dark land."""
    x = _z(4.8)
    for i in range(14):
        _add(x, .05 + .28 * i, _ping((294, 440, 370, 588, 330)[i % 5], 1.6, 3.2), .26 * (1 - .035 * i))
    _add(x, .2, _hum(147, 4.4), .26)
    return x


def redwall():
    """A wall of sand stands up at the edge of the world."""
    d = 5.
    u = _t(d)
    x = _noise(len(u), 50, 260) * _env(d, (0, 0), (3.6, 1), (d, .0)) * (.8 + .2 * sin(2 * pi * .7 * u))
    return x + .35 * _noise(len(u), 260, 900) * _env(d, (0, 0), (4., 1), (d, 0))


def grainrivers():
    """Sand runs between eggs; a beak blows it away; more comes."""
    x = _z(3.8)
    _add(x, 0, _swish(3.6, 500, 2000), .32)
    for t in (.7, 1.8, 2.9):
        _add(x, t, _swish(.5, 300, 1300), .6)
    return x


def wingsopen():
    """Two wings open, feather by feather, against the wind."""
    x = _z(4.2)
    for i in range(18):
        _add(x, .05 + .19 * i, _flap(.55 + .02 * i), .55)
    _add(x, .4, _hum(147, 3.6), .4)
    _add(x, 1.4, _hum(220, 2.7), .32)
    _add(x, 2.3, _hum(294, 1.8), .26)
    return x


def lastheart():
    """A heart under soft sand; slower; then only a star."""
    x = _z(5.6)
    for t, a in ((.1, 1.), (1.05, .8), (2.15, .55), (3.45, .3)):
        _add(x, t, _boom(66, .3, 14), a)
        _add(x, t + .22, _boom(56, .3, 16), .6 * a)
    _add(x, 0, _swish(4.2, 260, 1100), .20)
    _add(x, 4.45, _ping(588, 1.1, 4), .28)
    return x


def wipemask():
    """A claw wipes sand off paper."""
    return _seq(2., [(.05, _swish(.5, 450, 1700), .5), (.65, _swish(.5, 450, 1700), .45), (1.3, _hum(((0, 220), (.5, 196)), .6), .35)])


def drawershut():
    """A page is folded once, twice; a drawer is pushed shut."""
    return _seq(2.6, [(.05, _sheet(.25), .5), (.6, _sheet(.22), .45), (1.2, _creak(.7, 110, 96, 6, 9), .35), (1.95, _wood(92, 14), .9)])


def swordpen():
    """A pen as long as a robot is drawn like a sword; it writes; the lamps come back."""
    x = _z(3.6)
    _add(x, .02, _tone(((0, 420), (.3, 980)), .4, .02, .2), .28)
    for i in range(9):
        _add(x, .45 + .33 * i, _swish(.28, 500, 1900), .55)
    for i in range(3):
        _add(x, .7 + .55 * i, _click(420), .7)
    return x


def presssings():
    """The press sings: a dance of iron with paper wings."""
    d = 4.
    x = _z(d)
    for i in range(20):
        t = .02 + .195 * i
        _add(x, t, _hit(.09, 100, 800, 36), .75 if i % 4 == 0 else .4)
        if i % 2:
            _add(x, t, _sheet(.18), .4)
        _add(x, t, _ping((294, 370, 440, 370, 330, 440, 494, 440)[i % 8], .25, 14), .26)
    return x


def platestack():
    """A brass plate, behind it a brass plate, behind it a brass plate... all of them."""
    return _seq(3.4, [(.05, _ping(330, .8, 7), .5), (.85, _ping(330, .8, 7), .45), (1.6, _ping(330, .8, 7), .4)] + [(2.2 + .09 * i, _ping(330 * 1.05 ** i, .5, 9), .34) for i in range(10)])


def plungerstuck():
    """An eraser, a chisel, a plunger. Plop. Too well."""
    return _seq(3.4, [(.02 + .13 * i, _swish(.12, 350, 1500), .55) for i in range(6)] + [(.95 + .2 * i, _hit(.05, 300, 1500, 60), .7) for i in range(4)] + [(1.95, _drip(150, 1.), .9), (2.3, _creak(.4, 160, 230), .4), (2.75, _boom(230, .16, 22), 1.), (2.95, _ping(330, .5, 9), .35)])


def namehall():
    """A hall of a million little drawers: a stamp, and its echo, and its echo."""
    x = _z(3.6)
    for t in (.05, 1.25, 2.45):
        for k in range(5):
            _add(x, t + .17 * k, _hit(.09, 110, 900 - 130 * k, 34), .9 * .5 ** k)
    return x


def necksinks():
    """The spring of a neck gives up; a wing pats; a feather in the nose."""
    return _seq(3.4, [(.02, _tone(((0, 330), (.8, 130)), .85, .03, .2, .03), .42), (.95, _hit(.06, 150, 800, 44), .4), (1.7, _flap(.8), .7), (1.95, _flap(.8), .7), (2.2, _flap(.8), .7), (2.7, _swish(.2, 500, 2000), .9), (2.72, _tone(((0, 520), (.14, 300)), .18, .01, .08), .4)])


def paintruns():
    """Colour goes over the edge of the paper, along the wall, and does not stop."""
    x = _z(3.6)
    for i, f in enumerate((294, 330, 370, 440, 494, 588, 660, 740)):
        _add(x, .05 + .4 * i, _swish(.34, 300, 1300 + 60 * i), .5)
        _add(x, .15 + .4 * i, _ping(f, .7, 7), .28)
    return x


def medalhug():
    """A medal is hung; then two wings close round a robot."""
    return _seq(3.4, [(.05, _ping(494, .9, 5), .4), (.25, _ping(740, .9, 5), .3)] + [(1.2 + .07 * i, _flap(.6), .55) for i in range(8)] + [(1.75, _hit(.25, 80, 480, 12), .6), (1.9, _hum(((0, 262), (.4, 330), (1.1, 294)), 1.2), .45)])


def fandance():
    """Tail feathers open like a fan, in time."""
    x = _z(3.8)
    for i in range(16):
        t = .02 + .235 * i
        _add(x, t, _hit(.05, 130, 700, 46), .55 if i % 2 == 0 else .3)
        _add(x, t + .11, _flap(.7), .5)
    for i in range(8):
        _add(x, .1 + .07 * i, _swish(.1, 500, 1800), .35)
    return x


def pentail():
    """A tail of pens and newspaper: rattle, rustle, wiggle."""
    x = _z(3.)
    for i in range(12):
        _add(x, .02 + .23 * i, _hit(.03, 500, 1900, 100), .55)
        _add(x, .10 + .23 * i, _sheet(.14), .45)
    return x


def baghops():
    """A handbag hops over a desk; nobody touched it."""
    return _seq(2.6, [(.02 + .06 * i, _hit(.025, 300, 1300, 120), .35) for i in range(7)] + [(.62, _wood(150), .9), (.64, _click(980), .4), (1.15, _wood(160), .9), (1.17, _click(980), .4), (1.68, _wood(170), .9), (1.70, _click(980), .4)])


def goldenbag():
    """The clasp, a warm light, one tap from an egg."""
    return _seq(3.4, [(.02, _click(980), .8), (.12, _hum(220, 2.8), .32), (.22, _hum(330, 2.6), .26), (.32, _hum(440, 2.4), .20), (1.6, _boom(500, .1, 38), .8), (2.3, _boom(500, .1, 38), .8), (2.45, _boom(500, .1, 38), .7)])


def shellcracks():
    """The egg gives way: tick, crick, crack; a splinter flies."""
    x = _z(3.)
    for i, t in enumerate((.05, .42, .74, 1.02, 1.25, 1.44, 1.6, 1.74, 1.86)):
        _add(x, t, _hit(.03, 500, 2100, 90), .4 + .06 * i)
    _add(x, 2.1, _hit(.09, 300, 1800, 34), 1.)
    _add(x, 2.15, _tone(((0, 700), (.25, 420)), .28, .01, .1), .25)
    _add(x, 2.45, _hit(.05, 200, 900, 60), .5)
    return x


def firstpeep():
    """Light. A face. Peep?"""
    return _seq(3., [(.05, _hum(((0, 196), (1.2, 294)), 1.7), .35), (1.35, _peep(760, .6), .9), (1.75, _peep(860, .6), .9), (2.25, _peep(1000, .6), .8), (2.36, _peep(1080, .6), .8)])


def twosteps():
    """He rolls, it patters; he stops, it stops."""
    x = _z(3.4)
    for s in (0., 1.75):
        for i in range(6):
            _add(x, s + .02 + .2 * i, _creak(.12, 190, 230), .25)
            _add(x, s + .09 + .2 * i, _hit(.025, 350, 1500, 120), .55)
            _add(x, s + .19 + .2 * i, _hit(.025, 350, 1500, 120), .45)
    _add(x, 1.45, _peep(820), .7)
    return x


def pagefalls():
    """The wrong page is let go: it slides down through the air for a long time."""
    return _seq(3.4, [(.05, _sheet(.6), .5), (.75, _sheet(.6), .4), (1.45, _sheet(.6), .32), (2.2, _hit(.08, 120, 700, 36), .4), (.6, _hum(196, 2.6), .28), (.9, _hum(294, 2.3), .22)])


def papermunch():
    """A caterpillar with a beak eats the correction; at the end a small burp."""
    x = _z(3.6)
    for i in range(22):
        _add(x, .02 + .125 * i, _hit(.045, 450, 2000, 60), R.uniform(.4, .7))
    _add(x, 3.05, np.tanh(2 * _tone(((0, 190), (.1, 260), (.25, 200)), .28, .02, .08, .03)), .35)
    return x


def paperhatch():
    """A robot sits down in newspapers, very gently; they give; nothing breaks."""
    return _seq(3.6, [(.05 + .18 * i, _sheet(.26), .42) for i in range(7)] + [(1.5, _swish(.6, 200, 900), .4), (2.1, _hum(((0, 294), (.5, 247), (1.1, 220)), 1.3), .42), (2.5, _peep(640), .4)])


def earthbook():
    """The book of the Earth opens: covers of stone; a page as heavy as a mountain; then a gap with wind in it."""
    d = 5.4
    x = _seq(d, [(.02, _creak(1.6, 62, 84, 4, 8), .7), (.1, _boom(42, 2., 2.6), .9), (1.7, _swish(1.3, 110, 700), .9), (2.9, _boom(50, 1.2, 5), 1.)])
    u = _t(2.2)
    _add(x, 3.1, (_noise(len(u), 160, 620) * .6 + .35 * _tone(((0, 196), (1., 233), (2.2, 185)), 2.2, .5, .8, .012)) * np.hanning(len(u)) ** .5, .7)
    return x


NEW = {f.__name__: f for f in (
    nightpress, beakclicks, bagshut, typerattle, oldmotors, camelsays, sandbrush, eggspoon, doorstamp, teaquestion, lineup, carpetwalkers, lampface, bonescreen, lizardturns, bagshower, cardhouse,
    calendarwind, egggates, withinegg, babysneeze, beakcarousel, nestlights, prampush, newsrain, clawprints, pressbrake, paperblind, scaletip, chalkdraw, groundopens, sandtray, picturecomes, fathen,
    wiresit, threeeggs, threesafes, springscale, ringbakery, lonelyfiddle, liftdown, craneegg, hippofly, hippobed, giantnest, nestmatch, brushsplash, bucketwash, colourclimbs, poolthud, nightsniff,
    boxhops, chairpile, hatparade, tenbows, bonerings, tashfalls, coinspins, threekeys, emudrum, suitcasestroll, eggrelay, feverglass, plandrops, dinoapart, sewsong, timeclock, warmwaves, eggteeth,
    sunapron, roofslides, lamphours, onceupon, sevenknocks, lampdark, slowbreath, shadowstays, nightriver, farlamps, redwall, grainrivers, wingsopen, lastheart, wipemask, drawershut, swordpen,
    presssings, platestack, plungerstuck, namehall, necksinks, paintruns, medalhug, fandance, pentail, baghops, goldenbag, shellcracks, firstpeep, twosteps, pagefalls, papermunch, paperhatch, earthbook)}
OLD = set(FX.FX)
assert not OLD & set(NEW), OLD & set(NEW)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "MLCLMCMLL"),
            [("nightpress", .05, -4), ("knock", w(0, 1), -4), ("lidcreak", w(1) - .1, -8), ("sting", w(1, -1), -9), ("typerattle", w(2) - .1, -3), ("beakclicks", w(3) - .3, 0), ("abacus", w(3, -1), -9), ("whistle", w(4) - .1, -13), ("doughpress", w(4, -1), -8),
             ("groan", w(5) - .05, -11), ("quill", w(5, -1) - .3, -9), ("bagshut", w(6, -1), -3), ("beakclicks", w(7) + .1, -5), ("deskbell", w(8) - .1, -9), ("bagshut", w(8, -1), 0)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLCMML"),
            [("oldmotors", .05, 1), ("camelsays", w(1, 1), -2), ("horn", w(1, -1), -14), ("sandbrush", w(2) - .1, 0), ("sting", w(2, -1), -9), ("eggspoon", w(3, -1) - .3, 0), ("deeplift", w(4) - .1, -4), ("pop", w(5, -1), -8), ("stonebreak", w(6) - .1, -9), ("sandbrush", w(6, 3), -5),
             ("cuffs", w(7, 1), -5), ("flashpan", w(7, -1), -10), ("measure" if "measure" in FX.FX else "tapeout", w(8) - .1, -7), ("goldswell", w(8, -2), -9)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLCMMLC"),
            [("tick", .1, -9), ("doorstamp", w(0, -1) - .3, 1), ("teaquestion", w(1) - .1, 0), ("slurp", w(1, -1), -10), ("tinyfeet", w(2) - .1, -8), ("baa", w(2, -1), -13), ("curtainring", w(3) - .1, -7), ("thud", w(3, -1), -8), ("clang", w(4, -2), -11), ("lineup", w(5) - .1, 0),
             ("papersea", w(6) - .1, -5), ("goldswell", w(6, -2), -9), ("knuckle", w(7), -9), ("sheetturn" if "sheetturn" in FX.FX else "pageturn", w(7, 1), -7), ("carpetwalkers", w(8) - .1, 0), ("lonely", w(8, 1), -9)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "CMLMLMLMC"),
            [("lampface", .05, 1), ("onedrop", w(1, -1), -8), ("bonescreen", w(2) - .1, 0), ("boing", w(2, -1), -9), ("lizardturns", w(3) - .1, 1), ("bagshower", w(4) - .1, 1), ("drawerrun", w(5) - .1, -4), ("sheetfall" if "sheetfall" in FX.FX else "paper", w(5, 1), -7), ("beakclicks", w(6, 1), -4),
             ("bitecrack", w(6, -2), -8), ("spoon", w(7, 1), -8), ("clang", w(7, -1), -12), ("cardhouse", w(8) - .2, 1)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLML"),
            [("calendarwind", .05, 1), ("sting", w(0, -1), -9), ("squeak", w(1), -10), ("snap", w(1, -1), -12), ("egggates", w(2) - .1, 1), ("withinegg", w(3) - .1, 0), ("hush", w(3, -1), -8), ("babysneeze", w(4, -1) - .5, 0), ("beakcarousel", w(5) - .1, 0), ("ding", w(5, -1), -11),
             ("drumroll", w(6) - .1, -14), ("smalllamp", w(6, -2), -7), ("withinegg", w(7) - .1, -5), ("blink" if "blink" in FX.FX else "slowlids", w(7, -1), -9), ("nestlights", w(8, 1) - .1, 1)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLCMMLC"),
            [("prampush", .05, 0), ("hush", w(0, -1), -10), ("curtainopens", w(1) - .1, -5), ("nestwarm", w(1, -2) - .2, -5), ("newsrain", w(2) - .1, 1), ("clawprints", w(3) - .1, 0), ("pressbrake", w(4) - .1, 2), ("paperblind", w(5) - .1, 0), ("scaletip", w(6) - .1, 1),
             ("chalkdraw", w(7) - .1, 0), ("groundopens", w(8) - .1, 1)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLLCMMC"),
            [("sandtray", .05, 1), ("picturecomes", w(1) - .2, 1), ("chalkdraw", w(2) - .1, -4), ("fathen", w(3) - .1, 0), ("wiresit", w(4) - .1, 1), ("threeeggs", w(5) - .1, 1), ("hush", w(6) - .1, -8), ("curtainring", w(6, -1), -10), ("threesafes", w(7) - .2, 0), ("springscale", w(8) - .1, 0)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLLMCLL"),
            [("ringbakery", .05, 1), ("cheer", w(0, -1), -13), ("pop", w(1, -1), -8), ("lonelyfiddle", w(2) - .1, 1), ("liftdown", w(3) - .1, 0), ("craneegg", w(4) - .1, 1), ("hippofly", w(5, -2) - .2, 1), ("hippobed", w(6) - .1, 1), ("giantnest", w(7) - .1, 1), ("nestmatch", w(8) - .1, 1)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LCLMLMMLC"),
            [("brushsplash", .05, 1), ("squeak", w(0, -1), -10), ("bucketwash", w(1) - .1, 1), ("liftbell", w(2) - .1, -9), ("deeplift", w(2, 1), -6), ("colourclimbs", w(3) - .1, 1), ("poolthud", w(4) - .1, 1), ("nightsniff", w(5) - .1, 1), ("growup", w(6) - .1, -9), ("cricket", w(6, -2), -11),
             ("boxhops", w(7) - .1, 1), ("chairpile", w(8) - .3, 1)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMCLMC"),
            [("flashpan", .05, -8), ("hatparade", g(0, .2), 0), ("tenbows", w(1) - .1, 1), ("steamhiss" if "steamhiss" in FX.FX else "pfff", w(1, -1), -11), ("bonerings", w(2) - .1, 1), ("tashfalls", w(3) - .1, 1), ("coinspins", w(4) - .1, 0), ("threekeys", w(5) - .1, 1),
             ("emudrum", w(6) - .1, 1), ("suitcasestroll", w(7) - .1, 0), ("eggrelay", w(8) - .2, 1)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLCLMMLLC"),
            [("feverglass", .05, 0), ("plandrops", w(1) - .1, 1), ("dinoapart", w(2) - .1, 1), ("sewsong", w(3) - .1, 0), ("timeclock", w(4) - .1, 1), ("warmwaves", w(5) - .1, 1), ("eggteeth", w(6) - .1, 0), ("sunapron", w(7) - .1, 1), ("roofslides", w(8, 1) - .1, 1)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMMMMC-C-"),
            [("lamphours", .05, 1), ("onceupon", w(1) - .1, 0), ("sevenknocks", w(2) - .1, 1), ("lampdark", w(3) - .1, 0), ("slowbreath", w(4) - .1, 0), ("shadowstays", w(5) - .1, 0), ("nightriver", w(6) - .1, 1), ("slowbreath", w(7) - .2, -3), ("farlamps", w(8) - .3, 2)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MMLMLC-C-MM"),
            [("redwall", .05, 1), ("redwall", w(1) - .2, 2), ("grainrivers", w(1, 1), -2), ("wind", w(2) - .1, -7), ("lonely", w(2, -1), -11), ("onedropfall", w(3, -1), -9), ("wingsopen", w(4) - .2, 2), ("lastheart", w(5) - .4, 2), ("wipemask", w(6) - .1, 0), ("drawershut", w(7) - .1, 0), ("swordpen", w(8) - .1, 1)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMCLLLL"),
            [("presssings", .05, 0), ("fanfare", w(0, -1), -13), ("platestack", w(1) - .1, 0), ("plungerstuck", w(2) - .1, 1), ("namehall", w(3) - .1, 1), ("necksinks", w(4) - .1, 1), ("paintruns", w(5) - .1, 0), ("medalhug", w(6) - .1, 1), ("fandance", w(7) - .1, -1), ("pentail", w(8) - .1, 0), ("cheer", w(8, -1), -14)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "CMCLMLCLL"),
            [("baghops", .05, 1), ("goldenbag", w(1) - .1, 1), ("shellcracks", w(2) - .1, 1), ("firstpeep", w(3) - .1, 1), ("twosteps", w(4) - .1, 1), ("pagefalls", w(5) - .1, 0), ("papermunch", w(6) - .1, 1), ("paperhatch", w(7) - .1, 0), ("earthbook", w(8, 1) - .1, 2)])


SCENES = {f"q{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
