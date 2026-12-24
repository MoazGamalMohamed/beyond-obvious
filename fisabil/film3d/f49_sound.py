"""Story sounds of film 49, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A comedy on the run: crows (_caw, and _caws for many at once, always round and low), nuts that knock like wood, and Burghi's loose head, which rattles (_rattle) until its screw is back in the last scene.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 48."""
import numpy as np
import sfx as FX
import f48_sound                                                   # registers the sounds of films 5 to 48 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f46_sound import _swish, _ping, _clap, _drum, _ooh, _paws, _tarr, _heart, _spr
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

from f48_sound import _glow, _needle, _tin, _caw

SR = FX.SR
R = np.random.default_rng(49000)
sin, pi = np.sin, np.pi


def _rattle(d=.9, a=.5):
    """A loose head: small knocks of tin, uneven."""
    x = _z(d + .3)
    t = 0.
    while t < d:
        _add(x, t, _hit(.035, R.uniform(210, 290), 900, 46), a * R.uniform(.5, 1))
        t += R.uniform(.05, .09)
    return x


def _pop49(f=220, a=.6):
    """A small round pop."""
    return _tone(((0, f), (.05, f * 1.6)), .09, .008, .05) * a


def _caws(n=5, a=.5):
    """Many crows, one over the other."""
    x = _z(1.5)
    for i in range(n):
        _add(x, R.uniform(0, .9), _caw(.5, R.uniform(240, 350)), a / (1 + .10 * n) * R.uniform(.6, 1.1))
    return x


def boltsslam():
    """A door slams; bolt after bolt; a cactus."""
    return _seq(3.8, [(.0, _hit(.2, 70, 480, 14), .9), (.5, _click(420), .7), (.8, _click(440), .7), (1.1, _click(460), .7), (1.5, _creak(.5, 140, 170), .4), (2.1, _rattle(), .7)])


def curtaininch():
    """A curtain, a finger wide; behind his back seven feet."""
    return _seq(3.6, [(.0, _swish(.5, 250, 900), .4), (.9, _swish(.5, 250, 900), .4), *[(1.9 + .14 * i, _hit(.04, 190, 800, 40), .35) for i in range(7)]])


def sevencommas():
    """Seven on the bough; one says it."""
    return _seq(3.6, [(.0, _swish(1.4, 140, 500), .4), *[(1.0 + .2 * i, _click(300 + 20 * i), .3) for i in range(7)], (2.7, _caw(), .6)])


def swinglamp():
    """A lamp swings over a stool."""
    return _seq(3.6, [(.0, _creak(.6, 170, 150), .4), (.9, _creak(.6, 150, 170), .4), (1.7, _click(400), .6), (1.8, _hum(((0, 98), (1.4, 98)), 1.6, .4), .35), (2.6, _gulp(), .5)])


def napkinclaw():
    """A nut, a napkin; a claw takes it."""
    return _seq(3.8, [(.0, _wood(420, 34), .5), (.5, _swish(.3, 300, 1000), .3), (1.3, _creak(.6, 260, 340), .35), (2.1, _pop49(), .6), (2.6, _crunch(), .7)])


def troublegauge():
    """A hammer; the ball climbs; a bell."""
    return _seq(3.6, [(.1, _hit(.14, 70, 420, 18), .9), (.2, _tone(((0, 196), (1.2, 587)), 1.3, .05, .2), .25), (1.5, _bell(523, 1.1), .6), (2.4, _hit(.08, 110, 500, 28), .5)])


def lemonscale():
    """A lemon on the scales, with eyes."""
    return _seq(3.6, [(.0, _plop(200), .5), (.5, _creak(.5, 150, 130), .4), (1.3, _pen(.4), .6), (2.2, _creak(.4, 130, 160), .4), (2.7, _hit(.04, 200, 800, 40), .4)])


def crankyears():
    """A crank; the years go past the window."""
    return _seq(4.0, [*[(.0 + .24 * i, _click(380 + 15 * (i % 3)), .4) for i in range(13)], (.2, _swish(1.2, 160, 700), .35), (1.5, _swish(1.2, 160, 700), .35), (3.2, _caw(.5, 270), .4)])


def forthisnut():
    """For this? A small nut held high."""
    return _seq(3.6, [(.0, _wood(440, 36), .6), (.7, _tone(((0, 330), (.4, 440)), .6, .05, .2), .25), (1.5, _swish(1.2, 150, 600), .4), (2.6, _caws(3), .5)])


def teastrainernet():
    """Peanuts; two eyebrows in a bush; whoosh."""
    return _seq(3.6, [*[(.0 + .2 * i, _hit(.04, 190, 700, 42), .35) for i in range(6)], (1.5, _swish(.6, 200, 1200), .8), (2.1, _hit(.12, 85, 420, 20), .6), (2.3, _wing(), .6), (2.6, _wing(), .5)])


def maskrummage():
    """Out of the chest, one after another."""
    return _seq(3.6, [(.0, _creak(.4, 200, 260), .4), *[(.5 + .5 * i, _pop49(200 + 30 * i), .6) for i in range(5)], (3.0, _wood(180, 14), .4)])


def jokeshop():
    """A stand of noses turns; one light."""
    return _seq(3.6, [(.0, _roll(1.8, 70), .35), (.3, _bell(698, .5), .3), (1.9, _click(480), .6), (2.0, _hum(((0, 87), (1.3, 82)), 1.5, .4), .45)])


def turnipcover():
    """A silver cover, and a turnip."""
    return _seq(3.4, [(.0, _ice(520, .7), .5), (.8, _ice(560, .7), .4), (1.6, _plop(170), .7), (2.2, _tone(((0, 294), (.4, 220)), .5, .05, .2), .25)])


def jewelqueue():
    """Next, please! a ring, a hop."""
    return _seq(3.8, [*[(.1 + .7 * i, _ice(700 + 40 * i, .5), .45) for i in range(5)], *[(.4 + .7 * i, _hit(.05, 180, 700, 38), .4) for i in range(5)]])


def happyend():
    """A book closes; violins; a paper sun sets."""
    return _seq(3.8, [(.0, _hit(.14, 85, 420, 18), .6), (.4, _tone(((0, 330), (.6, 392), (1.4, 440)), 1.8, .2, .5), .25), (.4, _tone(((0, 262), (.6, 330), (1.4, 349)), 1.8, .2, .5), .2), (2.4, _creak(.7, 170, 130), .35)])


def whistlewalk():
    """Hands behind the back, a whistled tune."""
    return _seq(3.8, [*[(.0 + .45 * i, _hit(.07, 110, 460, 28), .4) for i in range(7)], *[(.2 + .4 * i, _tone(((0, f), (.25, f)), .32, .04, .1), .14) for i, f in enumerate((659, 587, 659, 784, 659))], (2.8, _creak(.3, 220, 260), .3)])


def chestnutbucket():
    """A bucket of chestnuts, further and further forward."""
    return _seq(3.6, [*[(.0 + .4 * i, _crunch(), .35) for i in range(4)], (1.6, _creak(1.0, 160, 230), .5), (2.8, _click(400), .4)])


def crowstorm():
    """From every tree at once."""
    return _seq(4.4, [*[(.0 + .13 * i, _wing(), .5) for i in range(20)], (.1, _caws(9), .8), (1.4, _caws(9), .7), (2.6, _caws(6), .6)])


def hatplunger():
    """A rail of hats; stamp, stamp, stamp."""
    return _seq(3.8, [(.0, _motor(2.8, 44, 50), .35), *[(.3 + .55 * i, _hit(.12, 80, 460, 20), .7) for i in range(6)], (3.3, _steam(.4), .4)])


def breadqueue():
    """The mask goes along the line like a loaf."""
    return _seq(3.6, [*[(.0 + .5 * i, _swish(.3, 260, 900), .45) for i in range(6)], *[(.2 + .5 * i, _pop49(180 + 20 * i), .35) for i in range(6)]])


def shirtglide():
    """Behind shirts and coats and socks."""
    return _seq(3.6, [(.0, _roll(2.4, 60), .35), *[(.1 + .45 * i, _flap(), .45) for i in range(6)], (3.0, _spr(230, .4), .4)])


def threestrips():
    """Turn the legs, turn the coat; the face stays."""
    return _seq(3.6, [*[(.1 + .42 * i, _sheet(.28), .6) for i in range(7)], (3.0, _bell(294, .7), .35)])


def skatehead():
    """Upside down on one skate."""
    return _seq(3.4, [(.0, _roll(2.6, 110), .5), (.4, _rattle(1.4), .5), (2.6, _spr(170, .5), .5)])


def mirrorlamps():
    """A tent, a mirror; the chin goes on top."""
    return _seq(3.6, [(.0, _click(500), .4), (.2, _click(500), .4), (.8, _spr(200, .4), .5), (1.4, _swish(.4, 700, 200), .4), (2.2, _tone(((0, 392), (.4, 262)), .5, .05, .2), .22)])


def kneeslide():
    """Please! A long slide over a polished floor."""
    return _seq(3.6, [(.0, _creak(2.2, 320, 300), .35), (.3, _tone(((0, 440), (.5, 330), (1., 440), (1.5, 330)), 1.7, .1, .4), .15), *[(.2 + .55 * i, _hit(.07, 110, 460, 28), .4) for i in range(5)]])


def headclicks():
    """Click, click, click: seven heads turn over."""
    return _seq(3.8, [*[(.3 + .24 * i, _click(320 + 26 * i), .6) for i in range(8)], (2.6, _creak(.4, 200, 260), .3), (3.0, _caws(4), .6)])


def paddlepolice():
    """A crossing: two paddles and a small lamp."""
    return _seq(3.8, [*[(.0 + .5 * i, _tone(((0, 392 if i % 2 else 494), (.4, 392 if i % 2 else 494)), .45, .05, .1), .18) for i in range(6)], (1.0, _motor(1.6, 50, 60), .4), (3.0, _peep(560), .3)])


def twodoorhouse():
    """Out of the left door, thunder; out of the right, sun."""
    return _seq(4.0, [(.0, _creak(.4, 180, 220), .4), (.4, _boom(60, .6, 2.2), .7), (1.8, _creak(.4, 220, 180), .4), (2.2, _bell(523, .9), .4), (2.4, _bell(659, .9), .35)])


def reporterdive():
    """A pencil rolls away; he goes after it."""
    return _seq(3.4, [(.0, _pen(.6), .7), (.8, _roll(.7, 120), .4), (1.5, _plop(170), .6), (2.2, _pop49(240), .5)])


def ducklingwalk():
    """A paper bag, and feet, feet, feet."""
    return _seq(3.8, [(.0, _sheet(.4), .4), *[(.2 + .16 * i, _hit(.04, 180 + 12 * (i % 3), 700, 40), .35) for i in range(20)]])


def clayfoot():
    """Masks fly up; the foot goes down."""
    return _seq(3.6, [(.0, _creak(.8, 150, 100), .5), (.8, _hit(.3, 48, 380, 10), 1.), (1.2, _swish(.5, 250, 1100), .5), *[(1.7 + .2 * i, _pop49(200 + 20 * i), .35) for i in range(5)]])


def cardindex():
    """Acorns on the left, claws on the right."""
    return _seq(3.6, [(.0, _wood(180, 14), .5), *[(.4 + .16 * i, _sheet(.16), .4) for i in range(9)], (2.1, _bell(587, .6), .35), (2.7, _brass(156, .4), .4)])


def bookladder():
    """Books, a chair, a cake stand."""
    return _seq(3.6, [*[(.0 + .32 * i, _wood(170 + 18 * i, 16), .55) for i in range(6)], (1.8, _creak(.9, 150, 230), .5), (2.9, _spr(200, .4), .5)])


def lineupfive():
    """Five step out before the bars."""
    return _seq(3.6, [*[(.0 + .22 * i, _hit(.06, 150, 640, 32), .5) for i in range(5)], (1.4, _click(420), .7), (1.6, _hum(((0, 98), (1.5, 98)), 1.7, .4), .3), (2.6, _creak(.4, 200, 240), .3)])


def sameflags():
    """A flag, and the same, and the same."""
    return _seq(3.6, [*[(.1 + .42 * i, _wood(330, 26), .6) for i in range(6)], (2.8, _tone(((0, 349), (.4, 262)), .5, .05, .2), .25)])


def revolveglass():
    """Noses on glass; it turns; now they look."""
    return _seq(3.8, [(.0, _ice(420, .5), .4), (.5, _roll(1.6, 50), .5), (2.2, _hit(.10, 90, 400, 22), .5), *[(2.6 + .1 * i, _click(300 + 20 * i), .3) for i in range(7)]])


def foammike():
    """A bath tub, a brush, a song."""
    return _seq(3.6, [*[(.0 + .3 * i, _bub(), .4) for i in range(5)], (.3, _tone(((0, 262), (.4, 330), (.8, 294), (1.2, 349)), 1.5, .08, .3), .2), (2.2, _plop(220), .6), (2.7, _hit(.04, 200, 800, 40), .4)])


def ringroofs():
    """A call runs over the roofs."""
    return _seq(4.0, [(.1, _caw(), .7), (.9, _caw(.5, 280), .5), (1.4, _caw(.5, 320), .4), (1.8, _caws(5), .5), (2.6, _caws(8), .5)])


def newsboycap():
    """A press on a tread wheel; extra! extra!"""
    return _seq(3.8, [*[(.0 + .28 * i, _hit(.10, 80, 440, 22), .5) for i in range(9)], *[(.1 + .28 * i, _sheet(.18), .4) for i in range(9)], (2.8, _caw(.5, 340), .6), (3.1, _caw(.5, 340), .5)])


def legtorch():
    """A torch along a row of knees."""
    return _seq(3.6, [(.0, _swish(1.8, 140, 500), .35), (.7, _ice(740, .5), .5), *[(1.3 + .25 * i, _click(280), .35) for i in range(5)], (2.9, _creak(.3, 240, 300), .3)])


def placards():
    """Down with him! shouts he, too."""
    return _seq(4.0, [*[(.0 + .4 * i, _drum(.12), .5) for i in range(8)], (.2, _caws(6), .5), (1.8, _caws(6), .5), (3.2, _rattle(), .5)])


def ninewindows():
    """A shutter, and one more, and nine."""
    return _seq(3.8, [*[(.1 + .28 * i, _wood(170 + 16 * i, 16), .6) for i in range(9)], (2.4, _caws(7), .6)])


def nestlullaby():
    """A nest rocks; one eye opens."""
    return _seq(3.8, [(.0, _creak(.7, 130, 150), .35), (.9, _creak(.7, 150, 130), .35), (.2, _tone(((0, 294), (.6, 262), (1.2, 294), (1.8, 247)), 2.2, .2, .5), .2), (2.7, _hit(.04, 220, 800, 40), .5), (2.9, _hit(.04, 220, 800, 40), .5), (3.2, _pop49(300), .4)])


def chalkface():
    """Father says it, the class says it."""
    return _seq(3.8, [(.0, _pen(.6), .6), (.8, _wood(360, 28), .6), (1.1, _caw(.5, 250), .6), (1.8, _caw(.4, 380), .4), (2.0, _caw(.4, 400), .4), (2.2, _caw(.4, 390), .4)])


def grandpachase():
    """Along the ridge, and the last with a stick."""
    return _seq(4.0, [(.0, _rattle(2.8), .6), *[(.1 + .15 * i, _hit(.05, 160 + 10 * (i % 4), 680, 36), .4) for i in range(16)], (1.0, _caws(6), .5), (3.0, _wood(300, 24), .5), (3.4, _wood(300, 24), .5)])


def suitcasejump():
    """Shut! no. Shut! no."""
    return _seq(3.8, [(.1, _hit(.14, 80, 420, 18), .7), (.7, _spr(180, .5), .5), (.9, _tin(300), .5), (1.2, _pop49(320), .4), (2.0, _hit(.14, 80, 420, 18), .8), (2.3, _click(420), .7), (3.0, _creak(.4, 220, 280), .4)])


def dividersteps():
    """Giant dividers walk over the town."""
    return _seq(3.6, [*[(.1 + .55 * i, _wood(260 + 14 * i, 22), .65) for i in range(5)], (.4, _roll(2.2, 90), .3), (2.9, _tin(360), .4)])


def tramstops():
    """A tram; one stop, two; a small bell."""
    return _seq(4.0, [(.0, _motor(3.2, 42, 46), .4), *[(.1 + .36 * i, _hit(.06, 100, 420, 30), .35) for i in range(9)], (1.4, _bell(587, .4), .45), (1.6, _bell(587, .4), .45), (3.0, _bell(587, .5), .45)])


def lampstring():
    """A string for a kilometre; then the whole town glows."""
    return _seq(3.8, [(.0, _creak(.6, 260, 320), .3), (.8, _click(440), .5), (1.4, _click(420), .7), (1.6, _swish(1.6, 140, 800), .45), *[(1.7 + .12 * i, _ping([392, 494, 587, 659][i % 4], .5, 7), .22) for i in range(13)]])


def wateringcan():
    """A gate, a watering can, a bow to both sides."""
    return _seq(3.6, [(.0, _creak(.4, 240, 300), .4), (.6, _pour(1.4, 350, 1400), .35), (2.2, _tone(((0, 392), (.2, 494)), .35, .04, .1), .2), (2.7, _tone(((0, 392), (.2, 494)), .35, .04, .1), .2)])


def tincanphone():
    """A tin can on a string: do not turn round."""
    return _seq(3.6, [(.0, _tin(420), .4), (.5, _hum(((0, 131), (.3, 147), (.8, 131)), 1.0, .4), .35), (1.8, _swish(.3, 300, 1000), .4), (2.4, _hum(((0, 73), (.9, 69)), 1.1, .4), .5)])


def spoonmirror():
    """In a tea spoon: somebody."""
    return _seq(3.6, [(.0, _ice(760, .8), .4), (.9, _ooh(233, .3), .3), (1.4, _creak(.4, 300, 340), .3), (2.0, _pop49(260), .4), (2.4, _pop49(280), .4), (2.8, _pop49(300), .4)])


def seventeenhere():
    """On the fence, the roof, the can: seventeen."""
    return _seq(4.0, [*[(.0 + .15 * i, _hit(.05, 150 + 9 * i, 680, 36), .45) for i in range(17)], (2.8, _creak(.4, 240, 300), .3), (3.2, _caw(), .6)])


def mustardcar():
    """A hoot, a map, three on the roof."""
    return _seq(3.8, [(.0, _motor(2.8, 48, 64), .5), (.5, _brass(220, .2), .5), (.8, _brass(220, .3), .5), (1.6, _sheet(.4), .4), (2.6, _swish(.8, 700, 150), .5)])


def teacuphead():
    """A tape; a tea cup fits."""
    return _seq(3.6, [(.0, _roll(.5, 120), .3), (.6, _click(460), .5), (1.2, _ice(640, .5), .6), (2.0, _wood(130, 12), .7), (2.6, _wood(110, 10), .8)])


def feathersub():
    """A hatch between feathers; warm light."""
    return _seq(3.8, [(.0, _creak(1.0, 110, 160), .5), (1.0, _steam(.6), .4), (1.6, _hum(((0, 131), (1.6, 165)), 1.8, .5), .35), (2.6, _wood(220, 20), .4), (2.9, _wood(230, 20), .4)])


def rushhour():
    """A station at rush hour, inside a head."""
    return _seq(4.2, [*[(.0 + .07 * i, _pop49(180 + 25 * (i % 7)), .28) for i in range(44)], (.5, _bell(523, .5), .35), (1.8, _roll(1.6, 80), .35), (3.4, _bell(392, .6), .35)])


def peasjar():
    """Seven fat ones: full. The small ones never end."""
    return _seq(3.8, [*[(.0 + .12 * i, _plop(150 + 8 * i), .5) for i in range(7)], (1.1, _grit(2.2, 40, 500, 1700), .45), (1.2, _pour(2.0, 400, 1500), .3)])


def sardinekey():
    """A key rolls up the lid: asleep in a row."""
    return _seq(3.8, [(.0, _creak(1.2, 260, 200), .5), (1.4, _tin(250), .5), (1.8, _tone(((0, 98), (.6, 123)), .8, .3, .3), .35), (2.8, _tone(((0, 110), (.5, 139)), .7, .25, .3), .3)])


def twocounters():
    """Two counters run; a bell for both."""
    return _seq(3.8, [*[(.0 + .10 * i, _click(400 + 60 * (i % 2)), .4) for i in range(26)], (2.8, _bell(523, .8), .5), (3.0, _bell(659, .8), .45)])


def tubespost():
    """Capsules shoot through glass tubes."""
    return _seq(3.8, [*[(.0 + .5 * i, _swish(.45, 200, 1200), .5) for i in range(7)], *[(.4 + .5 * i, _hit(.08, 110, 540, 26), .5) for i in range(6)]])


def sevenboltdoor():
    """Seven bolts, a gallery of faces."""
    return _seq(4.0, [*[(.0 + .18 * i, _click(300 + 12 * i), .6) for i in range(7)], (1.4, _creak(1.0, 90, 70), .6), (2.4, _click(480), .5), (2.7, _click(480), .5), (3.0, _hum(((0, 82), (.8, 78)), 1., .4), .5)])


def fullcheeks():
    """A photograph: caught with full cheeks."""
    return _seq(3.6, [(.0, _click(520), .6), (.1, _hit(.05, 140, 700, 34), .4), (.8, _crunch(), .4), (1.6, _swish(.3, 400, 900), .4), (2.1, _swish(.3, 400, 900), .4), (2.8, _tone(((0, 330), (.4, 440)), .5, .05, .2), .22)])


def nutbank():
    """Plink, plonk, plink into the bank."""
    return _seq(3.8, [*[(.1 + .36 * i, _ice([520, 440, 580, 490][i % 4], .5), .5) for i in range(8)], (3.1, _bell(523, .7), .4)])


def popupforest():
    """A forest of paper stands up."""
    return _seq(3.6, [(.0, _creak(.6, 110, 90), .4), *[(.5 + .22 * i, _sheet(.3), .55) for i in range(7)], (2.4, _click(440), .4), (2.8, _caw(.4, 320), .4)])


def trenchcoat():
    """Rain, one lamp, a long shadow."""
    return _seq(4.0, [(.0, _pour(3.4, 300, 1300), .3), *[(.6 + .6 * i, _hit(.08, 100, 400, 26), .5) for i in range(4)], (.3, _brass(147, .9), .25), (3.0, _click(420), .5)])


def tubelook():
    """A clear tube; from above, from the side."""
    return _seq(3.6, [(.0, _ice(480, .7), .5), (.7, _hit(.04, 200, 800, 40), .4), (1.1, _hit(.04, 200, 800, 40), .4), (1.8, _ice(500, .7), .4), (2.6, _creak(.3, 260, 300), .3)])


def featherboa():
    """An opera; two jets of tears."""
    return _seq(3.8, [(.0, _ooh(262, .9), .5), (.9, _ooh(330, 1.0), .5), (.8, _pour(2.2, 400, 1500), .4), (1.0, _tin(320), .4), (2.6, _tin(300), .4), (3.0, _clap(.5, 8), .3)])


def steelbend():
    """All her weight on a wire: it bends."""
    return _seq(3.8, [(.0, _click(520), .5), (.6, _creak(1.4, 240, 420), .5), (2.1, _spr(300, .5), .5), (2.7, _ice(700, .4), .4)])


def bucketfloats():
    """The hook: no... no... yes!"""
    return _seq(3.8, [(.1, _ice(560, .3), .4), (.7, _ice(580, .3), .4), (1.3, _click(480), .7), (1.6, _tone(((0, 262), (1.2, 523)), 1.4, .1, .4), .25), (2.8, _bell(659, .9), .45)])


def tentubes():
    """Nine bells, and one that falls."""
    return _seq(4.4, [*[(.1 + .3 * i, _bell(262 * 2 ** ([0, 2, 4, 5, 7, 9, 11, 12, 14][i] / 12), .7), .4) for i in range(9)], (3.0, _tone(((0, 523), (.5, 196)), .6, .02, .2), .25), (3.5, _tin(280), .8)])


def manualtin():
    """Page 812; a drill, an umbrella, a head."""
    return _seq(3.8, [(.0, _sheet(.4), .5), (.6, _motor(.6, 90, 110), .4), (1.4, _flap(), .5), (2.0, _tin(260), .8), (2.4, _tin(250), .8), (3.0, _hit(.14, 75, 400, 18), .6)])


def benchvice():
    """The handle bends, not the nut."""
    return _seq(3.6, [(.0, _creak(.9, 150, 260), .6), (1.0, _spr(150, .5), .5), (1.7, _crunch(), .3), (2.1, _ice(820, .5), .5), (2.7, _roll(.4, 130), .3)])


def autumntram():
    """A wide avenue; a wing beats beside us."""
    return _seq(4.0, [*[(.0 + .4 * i, _wing(), .4) for i in range(7)], (.6, _swish(2.2, 150, 600), .4), (1.6, _bell(587, .4), .3), (3.0, _caw(.5, 280), .4)])


def aprononecrow():
    """A hammer three times her size."""
    return _seq(3.8, [(.0, _pour(1.0, 90, 400), .3), (.6, _creak(.6, 140, 200), .4), (1.4, _swish(.4, 250, 900), .5), (1.9, _hit(.25, 60, 420, 12), .9), (2.1, _bell(440, .8), .4), (2.8, _roll(.4, 90), .4)])


def wheeltrack():
    """One finger to the left; back in line."""
    return _seq(3.6, [(.0, _wood(420, 34), .6), (.7, _creak(.3, 280, 300), .3), (1.0, _wood(430, 34), .4), *[(1.6 + .14 * i, _hit(.04, 190, 760, 40), .4) for i in range(5)], (2.6, _motor(1.0, 40, 56), .4)])


def wheelhuge():
    """A wheel as large as a house; crack."""
    return _seq(4.0, [(.0, _motor(1.6, 34, 48), .7), (1.5, _crunch(), 1.), (1.6, _hit(.2, 60, 480, 14), .8), (2.0, _tone(((0, 440), (1.2, 392)), 1.5, .2, .5), .2), (3.3, _wood(440, 36), .5)])


def zebradinner():
    """The cars wait; dinner is served."""
    return _seq(3.8, [(.0, _bell(440, .4), .4), (.4, _swish(.5, 250, 900), .5), *[(1.0 + .24 * i, _ice(620 + 30 * (i % 3), .3), .35) for i in range(8)], (3.2, _gulp(), .4)])


def greenredgreen():
    """Green; red; green; leaves; a spider."""
    return _seq(3.8, [*[(.0 + .45 * i, _click(400 + 60 * (i % 2)), .5) for i in range(7)], (1.0, _swish(1.4, 200, 700), .3), (3.2, _ooh(175, .4), .3)])


def blueprintdice():
    """To and fro on a rope: planned? chance?"""
    return _seq(3.8, [(.0, _creak(1.0, 130, 170), .5), (1.0, _creak(1.0, 170, 130), .5), (2.0, _creak(.8, 130, 170), .5), (.5, _grit(.3, 26, 400, 1500), .4), (2.6, _sheet(.4), .4), (3.1, _caw(.4, 320), .4)])


def threadwall():
    """Every thread leads to one nut."""
    return _seq(3.8, [*[(.0 + .35 * i, _spr(260 + 24 * i, .3), .35) for i in range(6)], (2.2, _click(420), .6), (2.5, _tarr(), .5), (3.2, _crunch(), .6)])


def hornear():
    """A horn; rings of gold; he shakes."""
    return _seq(3.8, [(.0, _creak(.4, 200, 230), .3), (.6, _caw(.6, 290), .8), (1.1, _rattle(1.2), .7), (2.6, _bell(262, 1.), .4)])


def abacusnuts():
    """Caw, a bead; caw, a bead."""
    return _seq(3.8, [*[(.1 + .85 * i, _caw(.45, 300), .5) for i in range(4)], *[(.5 + .85 * i, _wood(380, 32), .7) for i in range(4)]])


def tillduck():
    """A duck at the till, a goose with a stamp."""
    return _seq(3.8, [(.0, _click(420), .5), (.2, _bell(698, .5), .5), (.9, _hit(.14, 80, 440, 18), .7), (1.5, _hit(.14, 80, 440, 18), .7), (2.2, _sheet(.3), .4), (2.7, _ooh(208, .4), .35), (3.1, _ooh(233, .4), .3)])


def oneacorn():
    """One calls once, two calls twice."""
    return _seq(4.0, [(.0, _tarr(), .4), (.7, _caw(.5, 300), .5), (1.4, _caw(.5, 280), .5), (1.7, _caw(.5, 280), .5), (2.4, _caw(.5, 320), .5), (2.7, _caw(.5, 320), .5), (3.0, _caw(.5, 320), .5)])


def strictpencil():
    """Right; right; ha! a fly."""
    return _seq(3.6, [(.0, _pen(.25), .7), (.5, _pen(.25), .7), (1.0, _pen(.25), .7), (1.6, _sheet(.3), .5), (2.0, _bee(.7, 165, .3), .4), (2.9, _pen(.3), .5)])


def wheelbarrowballs():
    """Over stones with four balls; one gets away."""
    return _seq(3.8, [(.0, _creak(.4, 220, 180), .4), *[(.3 + .5 * i, _hit(.08, 130, 560, 26), .5) for i in range(4)], (1.9, _roll(.5, 100), .4), (2.5, _plop(170), .8), (3.0, _ooh(220, .3), .3)])


def crunchcount():
    """One, two, crunch. Two, three, crunch."""
    return _seq(3.8, [(.0, _ice(640, .3), .4), (.4, _ice(660, .3), .4), (.8, _crunch(), .7), (1.4, _ice(640, .3), .4), (1.8, _ice(660, .3), .4), (2.2, _crunch(), .7), (2.9, _gulp(), .6)])


def stavewires():
    """Five wires, three notes, one missing."""
    return _seq(4.0, [(.0, _caw(.5, 300), .5), (.7, _caw(.5, 320), .5), (1.4, _caw(.5, 300), .5), (2.4, _hum(((0, 110), (1.2, 104)), 1.4, .5), .5)])


def lookbehind():
    """Under the pot? in the box? behind the lamp?"""
    return _seq(3.8, [(.0, _ice(420, .4), .5), (.6, _tin(330), .5), (1.2, _creak(.3, 220, 260), .3), (2.0, _hum(((0, 82), (1.3, 73)), 1.5, .4), .5), (3.2, _caw(.5, 260), .6)])


def notasound():
    """Forty of them; not a sound."""
    return _seq(3.8, [(.0, _roll(.5, 60), .4), (.6, _hit(.06, 110, 460, 30), .4), (1.0, _hum(((0, 73), (2.4, 73)), 2.6, .7), .45), (2.6, _swish(.8, 130, 350), .25)])


def featherduster():
    """Face after face; and one that is not one."""
    return _seq(3.8, [(.0, _hum(((0, 82), (2.2, 82)), 2.4, .5), .4), *[(.3 + .4 * i, _heart(), .35) for i in range(5)], (2.8, _creak(.3, 260, 300), .3), (3.1, _gulp(), .4)])


def onefeather():
    """A round of thirty and one feather."""
    return _seq(4.2, [(.0, _swish(2.4, 110, 350), .3), (.4, _tone(((0, 196), (1.4, 220), (2.6, 196)), 3.2, .6, .9), .28), (1.2, _tone(((0, 294), (1.8, 262)), 2.2, .5, .8), .18)])


def panerain():
    """Drops on a pane; two breaths."""
    return _seq(4.0, [(.0, _pour(3.4, 350, 1300), .25), *[(.3 + .5 * i, _plop(260 + 20 * (i % 3)), .3) for i in range(6)], (2.4, _tone(((0, 247), (.9, 220)), 1.2, .3, .5), .2)])


def heartkeys():
    """No key fits; the map opens by itself."""
    return _seq(3.8, [*[(.0 + .4 * i, _click(360 + 30 * i), .6) for i in range(4)], (1.8, _creak(.3, 180, 160), .3), (2.4, _sheet(.6), .6), (3.0, _bell(494, .7), .4)])


def bootchalk():
    """Seven detectives, one boot print."""
    return _seq(3.8, [(.0, _pen(1.0), .6), (1.2, _roll(.3, 120), .3), (1.7, _click(500), .6), (1.8, _hit(.05, 140, 700, 34), .4), (2.5, _creak(.3, 230, 270), .3), (2.9, _pen(.4), .5)])


def moonpasses():
    """The moon comes, and comes, and comes."""
    return _seq(4.0, [*[(.0 + .62 * i, _swish(.6, 140, 500), .4) for i in range(6)], *[(.3 + .62 * i, _bell([392, 349, 330, 294, 262, 247][i], .8), .25) for i in range(6)]])


def tiptoeparcel():
    """A postman on tiptoe; twelve heads."""
    return _seq(3.8, [*[(.0 + .48 * i, _creak(.25, 200 + 20 * (i % 2), 240), .45) for i in range(6)], *[(.3 + .48 * i, _click(300), .3) for i in range(6)], (3.1, _gulp(), .4)])


def grandmasteps():
    """He looks: nothing. He looks away: closer."""
    return _seq(4.0, [*[(.0 + .10 * i, _hit(.04, 170, 700, 40), .35) for i in range(5)], *[(1.2 + .10 * i, _hit(.04, 170, 700, 40), .4) for i in range(5)], *[(2.4 + .10 * i, _hit(.04, 170, 700, 40), .45) for i in range(5)], (3.3, _hum(((0, 87), (.5, 82)), .7, .4), .5)])


def ticketwindow():
    """A number, flowers; the blind comes down."""
    return _seq(3.8, [(.0, _tock(440), .4), (.7, _tock(440), .4), (1.4, _tock(440), .4), (.3, _sheet(.2), .4), (2.6, _roll(.7, 90), .6), (3.3, _wood(160, 14), .6)])


def seventrees():
    """Seven trees; louder at each."""
    return _seq(4.4, [*[(.1 + .55 * i, _caws(1 + i, .4), .30 + .06 * i) for i in range(7)], *[(.0 + .4 * i, _hit(.06, 120, 460, 30), .3) for i in range(9)]])


def nightcaps():
    """Lamp out: sixteen eyes. Lamp on: asleep."""
    return _seq(4.0, [(.0, _ping([523, 440, 494, 392], 1.0, 4), .3), (1.0, _click(420), .7), (1.7, _click(460), .7), (2.3, _click(420), .7), (2.9, _click(460), .7), (3.3, _swish(.3, 250, 900), .6), (3.5, _hit(.14, 90, 350, 20), .7)])


def operaboxes():
    """The first box, and the wave runs round."""
    return _seq(4.6, [(.2, _caw(), .6), (.8, _caws(4), .5), (1.4, _caws(7), .6), (2.2, _caws(10), .7), (3.0, _caws(12), .7)])


def hourglassnuts():
    """Walnuts run instead of sand."""
    return _seq(3.8, [*[(.0 + .11 * i, _wood(300 + 30 * (i % 5), 34), .35) for i in range(30)], (1.4, _creak(.8, 180, 240), .3)])


def heartwood():
    """Ring by ring, seventeen."""
    return _seq(4.6, [*[(.2 + .19 * i, _bell(196 * 2 ** ([0, 2, 4, 7, 9][i % 5] / 12 + i // 5), .7), .28) for i in range(17)], (3.8, _creak(.3, 260, 310), .3)])


def squeakyivy():
    """Rust, a spring, ivy; an oil can."""
    return _seq(4.0, [(.0, _creak(1.6, 160, 90), .5), (.8, _spr(130, .6), .5), (1.7, _pop49(240), .4), (2.4, _creak(.3, 260, 300), .3), (2.8, _pop49(300), .5), (3.2, _pop49(300), .5)])


def blossomquiet():
    """A stick, a bee; and nobody says a word."""
    return _seq(4.4, [*[(.0 + .7 * i, _wood(240, 24), .35) for i in range(4)], (.8, _bee(2.4, 147, .3), .25), (2.8, _ooh(196, .7), .3)])


def whoisthat():
    """The poster is turned, and turned again."""
    return _seq(3.8, [(.0, _sheet(.6), .6), (1.0, _swish(.4, 250, 900), .4), (1.8, _swish(.4, 250, 900), .4), (2.6, _tone(((0, 330), (.3, 440)), .4, .05, .15), .22), (3.0, _caw(.35, 380), .35)])


def scarfbrake():
    """Running on the spot; held by the scarf."""
    return _seq(3.8, [(.0, _roll(1.6, 130), .5), *[(.0 + .09 * i, _hit(.04, 130, 560, 36), .35) for i in range(18)], (1.8, _spr(170, .5), .6), (2.6, _wood(300, 24), .4)])


def cardboardwings():
    """He flies! until they let go."""
    return _seq(4.2, [*[(.0 + .15 * i, _flap(), .4) for i in range(10)], (.8, _tarr(), .5), (2.4, _creak(.3, 240, 280), .3), (3.0, _tone(((0, 523), (.9, 165)), 1.0, .03, .2), .28), (3.8, _hit(.14, 80, 400, 18), .5)])


def yeargarden():
    """Every day, leaves, snow, flowers, grass."""
    return _seq(4.2, [*[(.1 + .62 * i, _grit(.3, 30, 500, 1700), .45) for i in range(6)], *[(.3 + .62 * i, _bell(262 * 2 ** ([0, 2, 4, 7, 9, 12][i] / 12), .7), .3) for i in range(6)], (1.0, _wing(), .3), (2.2, _wing(), .3), (3.2, _wing(), .3)])


def teapotpaws():
    """A beak on the wall; hands into the pot."""
    return _seq(3.8, [(.0, _hum(((0, 73), (1.6, 98)), 1.8, .5), .5), (1.2, _tin(280), .6), (1.35, _ice(420, .5), .5), (2.0, _rattle(.6), .5), (3.0, _caw(.35, 390), .4)])


def lenscapback():
    """Glass, a button, a bead; the lens cap."""
    return _seq(4.2, [*[(.1 + .6 * i, _ice([700, 620, 760, 660][i], .5), .5) for i in range(4)], (2.7, _wood(320, 26), .7), (2.9, _ping([523, 659, 784], 1.2, 4), .35)])


def scarfdrawer():
    """A drawer of lost things: is this yours?"""
    return _seq(3.8, [(.0, _sheet(.3), .5), (.5, _sheet(.3), .5), (1.1, _wood(170, 14), .6), (1.9, _swish(.4, 250, 900), .5), (2.6, _tone(((0, 262), (.3, 392)), .45, .05, .2), .25)])


def seesawask():
    """A seesaw: a heap here, a question there."""
    return _seq(3.8, [(.0, _creak(.9, 130, 160), .5), (1.0, _ice(600, .4), .4), (1.6, _creak(.9, 160, 130), .5), (2.6, _hit(.05, 150, 640, 36), .5), (3.0, _tone(((0, 294), (.4, 392)), .5, .05, .2), .22)])


def lanternhead():
    """A lantern pops out of his head."""
    return _seq(3.8, [(.1, _spr(220, .4), .6), (.5, _bell(659, .9), .5), (.7, _hum(((0, 196), (1.2, 196)), 1.4, .3), .2), (2.0, _roll(.7, 100), .5), (2.9, _roll(.8, 110), .5)])


def sackmountain():
    """A basket at speed on a hill of sacks."""
    return _seq(3.8, [(.0, _roll(2.4, 60), .6), *[(.2 + .14 * i, _wood(200 + 20 * (i % 3), 20), .3) for i in range(14)], (2.6, _creak(.6, 200, 120), .5), (3.2, _wood(420, 34), .5)])


def hundrednuts():
    """One on a cushion; then a hundred."""
    return _seq(4.2, [(.3, _wood(420, 36), .6), (1.2, _creak(.6, 130, 180), .5), *[(1.8 + .055 * i, _wood(300 + 35 * (i % 5), 34), .32) for i in range(36)]])


def lastrolling():
    """One still rolls; seven pairs of eyes."""
    return _seq(3.8, [(.0, _roll(2.8, 150), .35), (2.9, _wood(420, 34), .5), (3.2, _hum(((0, 82), (.5, 82)), .6, .2), .3)])


def barometerhang():
    """He hangs on the hand; it springs back."""
    return _seq(3.8, [(.0, _creak(1.4, 120, 90), .5), (1.6, _spr(120, .9), .7), (1.9, _hit(.16, 75, 400, 16), .8), (2.4, _tock(300), .4), (2.8, _tock(300), .4)])


def hatchest():
    """Off with the hats; a plain mirror."""
    return _seq(3.8, [*[(.1 + .38 * i, _swish(.3, 250, 900), .45) for i in range(4)], *[(.4 + .38 * i, _hit(.08, 110, 440, 26), .45) for i in range(4)], (2.0, _wood(150, 12), .8), (2.6, _bell(587, 1.), .4)])


def tendaysturn():
    """Sun, rain, wind, moon; ten strokes of chalk."""
    return _seq(4.4, [*[(.1 + .4 * i, _pen(.15), .7) for i in range(10)], (.8, _pour(.4, 400, 1400), .3), (1.2, _swish(.5, 200, 900), .4), (2.0, _pour(.4, 400, 1400), .3), (3.2, _pour(.4, 400, 1400), .3)])


def mushroomhop():
    """A hop; hide; a hop."""
    return _seq(3.8, [(.1, _pop49(300), .5), (.7, _pop49(320), .5), (1.3, _pop49(340), .5), (1.6, _swish(.3, 300, 900), .3), (2.5, _pop49(320), .5), (3.1, _pop49(340), .5)])


def nuttaken():
    """Tock: it takes the nut."""
    return _seq(4.0, [*[(.0 + .4 * i, _heart(), .5) for i in range(3)], (1.4, _wood(440, 34), .7), (1.7, _ping([523, 659, 784, 1047], 1.6, 3), .35), (2.6, _ooh(262, .7), .3)])


def bellymouse():
    """Gears, a sandwich, a mouse; no lungs."""
    return _seq(4.2, [(.0, _creak(.5, 180, 230), .4), *[(.4 + .13 * i, _tock(400 + 30 * (i % 2)), .3) for i in range(24)], (1.8, _tin(380), .6), (2.6, _tin(390), .6), (3.4, _tin(400), .6)])


def unneededair():
    """All the air he never needed."""
    return _seq(4.2, [(.0, _swish(.6, 700, 200), .4), (.6, _steam(1.8), .7), (.6, _swish(1.8, 200, 1000), .7), (1.4, _spr(180, .5), .4), (2.9, _ooh(233, .5), .4), (3.4, _clap(.6, 8), .4)])


def matgleam():
    """A round door; on the mat something gleams."""
    return _seq(4.2, [(.0, _creak(.8, 140, 180), .4), (1.2, _ping([784, 988], 1.0, 5), .35), (2.0, _ooh(294, .4), .4), (2.6, _click(440), .4), (3.0, _roll(1.0, 130), .6)])


def bigbrassturn():
    """A screw as high as a lighthouse turns."""
    return _seq(4.0, [(.0, _roll(3.0, 40), .45), (.3, _bell(262, 1.4), .4), (1.5, _bell(330, 1.4), .35), (2.6, _click(480), .4)])


def crrrkquiet():
    """Rattle, rattle; crrrk; quiet."""
    return _seq(4.6, [(.0, _rattle(2.2), .8), *[(.0 + .13 * i, _tin(280 + 20 * (i % 5)), .22) for i in range(16)], (1.6, _creak(1.0, 200, 120), .7), (2.7, _click(360), .9), (3.2, _ooh(220, .9), .4)])


def pardonseal():
    """A brush, a wreath, a red seal."""
    return _seq(3.8, [(.0, _swish(.6, 300, 800), .4), *[(.7 + .14 * i, _sheet(.12), .3) for i in range(10)], (2.4, _hit(.18, 62, 440, 14), .9), (2.9, _tarr(), .5)])


def framesfrommind():
    """His face, five times, by heart."""
    return _seq(4.0, [*[(.0 + .5 * i, _wood(260 + 20 * i, 24), .45) for i in range(5)], (.3, _pen(1.6), .35), (2.8, _ooh(262, .8), .4)])


def walnutcake():
    """A long table; plates; everybody."""
    return _seq(4.4, [*[(.0 + .3 * i, _ice(560 + 40 * (i % 4), .35), .3) for i in range(12)], (.6, _ooh(233, .3), .3), (1.6, _caw(.35, 350), .3), (2.4, _ooh(262, .3), .3), (3.4, _clap(.7, 10), .3)])


def seacarpet():
    """A map rolls out; a chair; a parasol."""
    return _seq(4.2, [(.0, _roll(1.3, 60), .5), (.1, _sheet(1.0), .5), (1.7, _wood(200, 16), .8), (2.3, _flap(), .7), (2.6, _wood(220, 18), .5), (3.2, _sea(.8), .4)])


def fourcaptains():
    """Four ships, one buoy, no island."""
    return _seq(4.4, [(.0, _sea(3.8), .6), (.4, _brass(131, .5), .4), (1.0, _brass(165, .5), .35), (1.7, _bell(392, 1.), .4), (2.4, _swish(.8, 150, 600), .4), (3.2, _pop49(180), .6)])


def chairglug():
    """A chair, a bird on it, and glug."""
    return _seq(4.4, [(.0, _sea(3.6), .5), (.8, _plop(200), .5), (1.8, _wing(), .5), (2.2, _hit(.10, 90, 400, 22), .5), (2.8, _flap(), .5), (3.3, _bub(), .7), (3.7, _bub(), .6)])


NEW = {f.__name__: f for f in (
    boltsslam, curtaininch, sevencommas, swinglamp, napkinclaw, troublegauge, lemonscale, crankyears, forthisnut, teastrainernet, maskrummage, jokeshop, turnipcover, jewelqueue, happyend,
    whistlewalk, chestnutbucket, crowstorm, hatplunger, breadqueue, shirtglide, threestrips, skatehead, mirrorlamps, kneeslide, headclicks, paddlepolice, twodoorhouse, reporterdive, ducklingwalk,
    clayfoot, cardindex, bookladder, lineupfive, sameflags, revolveglass, foammike, ringroofs, newsboycap, legtorch, placards, ninewindows, nestlullaby, chalkface, grandpachase, suitcasejump,
    dividersteps, tramstops, lampstring, wateringcan, tincanphone, spoonmirror, seventeenhere, mustardcar, teacuphead, feathersub, rushhour, peasjar, sardinekey, twocounters, tubespost,
    sevenboltdoor, fullcheeks, nutbank, popupforest, trenchcoat, tubelook, featherboa, steelbend, bucketfloats, tentubes, manualtin, benchvice, autumntram, aprononecrow, wheeltrack, wheelhuge,
    zebradinner, greenredgreen, blueprintdice, threadwall, hornear, abacusnuts, tillduck, oneacorn, strictpencil, wheelbarrowballs, crunchcount, stavewires, lookbehind, notasound, featherduster,
    onefeather, panerain, heartkeys, bootchalk, moonpasses, tiptoeparcel, grandmasteps, ticketwindow, seventrees, nightcaps, operaboxes, hourglassnuts, heartwood, squeakyivy, blossomquiet,
    whoisthat, scarfbrake, cardboardwings, yeargarden, teapotpaws, lenscapback, scarfdrawer, seesawask, lanternhead, sackmountain, hundrednuts, lastrolling, barometerhang, hatchest, tendaysturn,
    mushroomhop, nuttaken, bellymouse, unneededair, matgleam, bigbrassturn, crrrkquiet, pardonseal, framesfrommind, walnutcake, seacarpet, fourcaptains, chairglug)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def x01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("boltsslam", .05, 0), ("curtaininch", w(1) - .15, 0), ("sevencommas", w(2) - .15, 0), ("swinglamp", w(3) - .15, 0), ("napkinclaw", w(4) - .15, 0),
             ("troublegauge", w(5) - .15, 0), ("lemonscale", w(6) - .15, 0), ("crankyears", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("forthisnut", w(8) - .15, 0)])


def x02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("teastrainernet", .05, 0), ("maskrummage", w(1) - .15, 0), ("jokeshop", w(2) - .15, 0), ("turnipcover", w(3) - .15, 0), ("jewelqueue", w(4) - .15, 0),
             ("happyend", w(5) - .15, 0), ("whistlewalk", w(6) - .15, 0), ("chestnutbucket", w(7) - .15, 0), ("crowstorm", w(8) - .15, 0)])


def x03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("hatplunger", .05, 0), ("breadqueue", w(1) - .15, 0), ("shirtglide", w(2) - .15, 0), ("threestrips", w(3) - .15, 0), ("skatehead", w(4) - .15, 0),
             ("mirrorlamps", w(5) - .15, 0), ("kneeslide", w(6) - .15, 0), ("headclicks", w(7) - .15, 0), ("paddlepolice", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def x04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("twodoorhouse", .05, 0), ("reporterdive", w(1) - .15, 0), ("ducklingwalk", w(2) - .15, 0), ("clayfoot", w(3) - .15, 0), ("cardindex", w(4) - .15, 0),
             ("bookladder", w(5) - .15, 0), ("lineupfive", w(6) - .15, 0), ("sameflags", w(7) - .15, 0), ("revolveglass", w(8) - .15, 0)])


def x05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("foammike", .05, 0), ("ringroofs", w(1) - .15, 0), ("newsboycap", w(2) - .15, 0), ("legtorch", w(3) - .15, 0), ("placards", w(4) - .15, 0),
             ("ninewindows", w(5) - .15, 0), ("nestlullaby", w(6) - .15, 0), ("chalkface", w(7) - .15, 0), ("grandpachase", w(8) - .15, 0)])


def x06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("suitcasejump", .05, 0), ("dividersteps", w(1) - .15, 0), ("tramstops", w(2) - .15, 0), ("lampstring", w(3) - .15, 0), ("wateringcan", w(4) - .15, 0),
             ("tincanphone", w(5) - .15, 0), ("spoonmirror", w(6) - .15, 0), ("seventeenhere", w(7) - .15, 0), ("mustardcar", w(8) - .15, 0)])


def x07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("teacuphead", .05, 0), ("feathersub", w(1) - .15, 0), ("rushhour", w(2) - .15, 0), ("peasjar", w(3) - .15, 0), ("sardinekey", w(4) - .15, 0),
             ("twocounters", w(5) - .15, 0), ("tubespost", w(6) - .15, 0), ("sevenboltdoor", w(7) - .15, 0), ("fullcheeks", w(8) - .15, 0)])


def x08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("nutbank", .05, 0), ("popupforest", w(1) - .15, 0), ("trenchcoat", w(2) - .15, 0), ("tubelook", w(3) - .15, 0), ("featherboa", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("steelbend", w(5) - .15, 0), ("bucketfloats", w(6) - .15, 0), ("tentubes", w(7) - .15, 0), ("manualtin", w(8) - .15, 0)])


def x09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("benchvice", .05, 0), ("autumntram", w(1) - .15, 0), ("aprononecrow", w(2) - .15, 0), ("wheeltrack", w(3) - .15, 0), ("wheelhuge", w(4) - .15, 0),
             ("zebradinner", w(5) - .15, 0), ("greenredgreen", w(6) - .15, 0), ("blueprintdice", w(7) - .15, 0), ("threadwall", w(8) - .15, 0)])


def x10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("hornear", .05, 0), ("abacusnuts", w(1) - .15, 0), ("tillduck", w(2) - .15, 0), ("oneacorn", w(3) - .15, 0), ("strictpencil", w(4) - .15, 0),
             ("wheelbarrowballs", w(5) - .15, 0), ("crunchcount", w(6) - .15, 0), ("stavewires", w(7) - .15, 0), ("lookbehind", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def x11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("notasound", .05, 0), ("featherduster", w(1) - .15, 0), ("onefeather", w(2) - .15, 0), ("panerain", w(3) - .15, 0), ("heartkeys", w(4) - .15, 0),
             ("bootchalk", w(5) - .15, 0), ("moonpasses", w(6) - .15, 0), ("sting", w(6, -1), -10), ("tiptoeparcel", w(7) - .15, 0), ("grandmasteps", w(8) - .15, 0)])


def x12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("ticketwindow", .05, 0), ("seventrees", w(1) - .15, 0), ("nightcaps", w(2) - .15, 0), ("operaboxes", w(3) - .15, 0), ("hourglassnuts", w(4) - .15, 0),
             ("heartwood", w(5) - .15, 0), ("squeakyivy", w(6) - .15, 0), ("blossomquiet", w(7) - .15, 0), ("whoisthat", w(8) - .15, 0)])


def x13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("scarfbrake", .05, 0), ("cardboardwings", w(1) - .15, 0), ("yeargarden", w(2) - .15, 0), ("teapotpaws", w(3) - .15, 0), ("lenscapback", w(4) - .15, 0),
             ("scarfdrawer", w(5) - .15, 0), ("seesawask", w(6) - .15, 0), ("lanternhead", w(7) - .15, 0), ("sackmountain", w(8) - .15, 0)])


def x14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("hundrednuts", .05, 0), ("lastrolling", w(1) - .15, 0), ("barometerhang", w(2) - .15, 0), ("sting", w(2, -1), -10), ("hatchest", w(3) - .15, 0),
             ("tendaysturn", w(4) - .15, 0), ("mushroomhop", w(5) - .15, 0), ("nuttaken", w(6) - .15, 0), ("bellymouse", w(7) - .15, 0), ("unneededair", w(8) - .15, 0)])


def x15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("matgleam", .05, 0), ("bigbrassturn", w(1) - .15, 0), ("crrrkquiet", w(2) - .15, 0), ("pardonseal", w(3) - .15, 0), ("framesfrommind", w(4) - .15, 0),
             ("walnutcake", w(5) - .15, 0), ("seacarpet", w(6) - .15, 0), ("fourcaptains", w(7) - .15, 0), ("chairglug", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"x{i:02d}": globals()[f"x{i:02d}"] for i in range(1, 16)}
