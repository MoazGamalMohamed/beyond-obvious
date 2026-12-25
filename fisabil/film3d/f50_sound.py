"""Story sounds of film 50, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A treasure hunt on paper and water: water that slaps (_slosh), the calling tone of the ship that measures the deep (_sonar), a far ship's horn (_horn50), the friendly whale (_whale50); maps rustle, stones knock.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 49."""
import numpy as np
import sfx as FX
import f49_sound                                                   # registers the sounds of films 5 to 49 as well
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
R = np.random.default_rng(50000)
sin, pi = np.sin, np.pi


def _pop49(f=220, a=.6):
    """A small round pop."""
    return _tone(((0, f), (.05, f * 1.6)), .09, .008, .05) * a


def _slosh(d=1.2, a=.7):
    """Water slaps against wood and runs back."""
    x = _z(d + .2)
    _add(x, 0, _swish(d, 130, 620), .8 * a)
    _add(x, .28 * d, _hit(.12, 80, 420, 18), .35 * a)
    _add(x, .45 * d, _pour(.5 * d, 260, 900), .35 * a)
    return x


def _sonar(f=392, a=.6):
    """The ship calls into the deep; the deep answers, softer and later."""
    x = _z(1.9)
    for k, g in enumerate((1., .38, .16)):
        _add(x, .48 * k, _tone(((0, f), (.5, f * .985)), .62, .012, .5), g * a)
    return x


def _horn50(f=110, d=1.):
    """A ship's horn, far away."""
    x = _z(d + .3)
    for r, g in ((1, .5), (1.5, .25), (2.01, .14)):
        _add(x, 0, _tone(((0, f * r * .97), (.15, f * r), (d, f * r * .99)), d, .12, .3), g)
    return x


def _whale50(d=1.6, k=1.):
    """The friendly whale: two slow curves, one above the other."""
    x = _z(d + .6)
    _add(x, 0, _tone(((0, 165 * k), (.4 * d, 262 * k), (d, 147 * k)), d, .3, .5), .5)
    _add(x, .3 * d, _tone(((0, 131 * k), (.5 * d, 196 * k), (d, 123 * k)), d, .3, .5), .3)
    return x


def bowbell():
    """A bow through waves; a brass bell swings."""
    return _seq(4.4, [(.0, _sea(4.2), .5), (.3, _slosh(1.2), .5), (.9, _bell(523, .9), .5), (1.9, _bell(494, .9), .4), (2.4, _slosh(1.2), .5), (3.2, _creak(.5, 150, 190), .3)])


def spyglassturn():
    """A spy glass turns all the way round."""
    return _seq(3.6, [(.0, _creak(1.4, 200, 260), .4), (1.7, _click(420), .5), (2.0, _pop49(280), .5), (2.2, _slosh(1.0), .3)])


def dashedcoast():
    """A dashed line; palms pop out of the waves."""
    return _seq(3.8, [*[(.0 + .14 * i, _click(330 + 10 * i), .3) for i in range(12)], *[(1.8 + .3 * i, _pop49(200 + 40 * i), .55) for i in range(5)]])


def fishyawn():
    """A fish with a pillow yawns; bubbles pop on the keel."""
    return _seq(3.6, [(.0, _tone(((0, 196), (.6, 262), (1.2, 165)), 1.3, .15, .4), .28), *[(1.4 + .22 * i, _pop49(320 + 25 * i), .35) for i in range(7)]])


def deedflap():
    """A deed as large as a sail."""
    return _seq(3.6, [(.0, _sheet(.6), .8), (.7, _pen(.6), .4), (1.4, _sheet(.4), .6), (2.2, _hit(.08, 110, 500, 28), .5)])


def chairpopshut():
    """A brow; a chair pops open and shuts."""
    return _seq(3.4, [(.2, _tone(((0, 247), (.3, 330)), .4, .05, .2), .2), (1.0, _wood(300, 24), .7), (1.2, _spr(200, .4), .4), (2.0, _wood(260, 24), .7)])


def sellerrun():
    """A man with a suitcase runs; bills fly."""
    return _seq(3.8, [*[(.0 + .19 * i, _hit(.05, 160, 640, 36), .45) for i in range(12)], (.4, _sheet(.3), .5), (1.1, _sheet(.3), .5), (1.8, _sheet(.4), .4), (2.6, _bell(698, .5), .3)])


def inkcompass():
    """Ink floats; a compass rose turns."""
    return _seq(3.6, [(.0, _sea(3.4), .4), (.4, _creak(1.0, 170, 220), .35), (1.6, _click(460), .5), (2.0, _tone(((0, 294), (.5, 220)), .7, .05, .3), .22)])


def wheeldrip():
    """A wheel drips; a fish spits."""
    return _seq(3.6, [*[(.2 + .42 * i, _drip(480 + 30 * (i % 3)), .5) for i in range(5)], (2.4, _pour(.4, 400, 1400), .5), (2.8, _plop(220), .5)])


def soundrings():
    """Rings of sound wake the mountains below."""
    return _seq(4.4, [(.1, _sonar(392), .55), (1.3, _sonar(330), .45), (2.5, _sonar(294), .35), (3.0, _boom(56, .9, 2.), .3)])


def hydrophoneno():
    """A hydrophone, and a shake of the head."""
    return _seq(3.6, [(.0, _hum(((0, 98), (1.4, 104)), 1.6, .4), .3), (.8, _sheet(.4), .6), (1.7, _creak(.3, 260, 220), .35), (2.2, _creak(.3, 220, 260), .35)])


def reliefgrows():
    """A valley grows out of the wood, line by line."""
    return _seq(3.8, [*[(.0 + .22 * i, _wood(260 + 18 * i, 30), .35) for i in range(9)], (2.3, _click(500), .5), (2.7, _tone(((0, 262), (.5, 247)), .8, .05, .3), .2)])


def sonarchair():
    """Dot by dot: a folding chair on the sea floor."""
    return _seq(3.8, [(.0, _sonar(440), .5), *[(1.0 + .17 * i, _click(420 + 20 * i), .35) for i in range(8)], (2.7, _pop49(300), .6)])


def chartsquarrel():
    """Two charts on a line shout and shake."""
    return _seq(3.8, [(.0, _sheet(.4), .7), (.4, _brass(220, .3), .3), (.9, _sheet(.4), .7), (1.3, _brass(165, .3), .3), (1.8, _swish(.9, 200, 900), .5), (2.6, _creak(.4, 200, 170), .4)])


def lampstools():
    """A lamp swings over two stools."""
    return _seq(3.6, [(.0, _click(420), .5), (.1, _creak(.6, 170, 150), .4), (1.0, _creak(.6, 150, 170), .4), (2.0, _sheet(.3), .5), (2.3, _sheet(.3), .5)])


def throughcoast():
    """The coast line opens like a curtain."""
    return _seq(4.0, [(.0, _motor(3.0, 48, 52), .3), (.6, _swish(.9, 160, 800), .6), (1.6, _swish(.9, 160, 800), .5), (2.6, _slosh(1.3), .5)])


def laddertoe():
    """One wheel tries the water; a wave gives the bath."""
    return _seq(3.6, [*[(.0 + .35 * i, _wood(280 - 15 * i, 28), .5) for i in range(4)], (1.7, _drip(520), .5), (2.3, _slosh(1.2), .9)])


def plumbdown():
    """A plumb line falls and falls."""
    return _seq(4.6, [(.0, _tone(((0, 392), (3.0, 82)), 3.2, .1, .5), .3), (.4, _pour(1.6, 300, 1000), .2), (3.3, _boom(50, 1.2, 2.), .7)])


def rollhall():
    """Charts roll down from the ceiling."""
    return _seq(3.8, [*[(.0 + .30 * i, _swish(.3, 220, 900), .5) for i in range(9)], *[(.24 + .30 * i, _wood(230, 22), .45) for i in range(9)]])


def globeorange():
    """A globe opens like an orange."""
    return _seq(3.8, [(.0, _creak(1.2, 120, 170), .5), *[(1.3 + .25 * i, _click(360 + 20 * i), .45) for i in range(6)], (3.0, _ooh(220, .5), .3)])


def screenwipe():
    """A cloth on glass, then a whole body."""
    return _seq(3.6, [*[(.0 + .28 * i, _creak(.2, 380 + 40 * (i % 2), 440 - 40 * (i % 2)), .3) for i in range(6)], (2.0, _swish(.7, 200, 700), .5), (2.8, _gulp(), .5)])


def towersfold():
    """A city of paper folds up."""
    return _seq(3.8, [*[(.0 + .12 * i, _hit(.04, 170, 700, 40), .35) for i in range(12)], (1.8, _creak(.9, 110, 150), .4), (2.9, _hit(.12, 80, 440, 18), .6)])


def mapchoir():
    """The maps shake their heads in time."""
    return _seq(3.8, [*[(.0 + .5 * i, _sheet(.3), .5) for i in range(6)], (.2, _ooh(262, .5), .3), (1.2, _ooh(247, .5), .3), (3.1, _swish(.3, 250, 900), .4)])


def timetunnel():
    """Past a ship, an engine, a plane, a rocket."""
    return _seq(4.0, [(.0, _horn50(110, .6), .4), (.9, _steam(.4), .4), (1.6, _prop(.8), .4), (2.4, _swish(1.0, 160, 900), .7), (3.3, _pop49(340), .5)])


def seabell():
    """A bell on a counter, hammered."""
    return _seq(3.6, [*[(.0 + .30 * i, _bell(587 + 15 * (i % 2), .4), .4) for i in range(7)], (2.3, _hit(.1, 90, 480, 22), .7), (2.9, _click(440), .4)])


def redthread():
    """A thread goes taut through many charts."""
    return _seq(3.8, [(.0, _creak(1.6, 200, 330), .3), *[(.6 + .24 * i, _sheet(.3), .4) for i in range(7)], (2.7, _tone(((0, 147), (.3, 156)), .8, .02, .5), .35)])


def paperhill():
    """Over a paper hill; a slide."""
    return _seq(3.8, [*[(.0 + .4 * i, _hit(.06, 140, 560, 30), .35) for i in range(4)], (1.8, _swish(1.3, 240, 1000), .6), (3.1, _hit(.1, 90, 460, 22), .5)])


def starcourt():
    """A satellite comes down to the witness stand."""
    return _seq(4.0, [(.0, _tone(((0, 523), (1.4, 262)), 1.5, .1, .4), .22), (1.6, _hit(.14, 80, 440, 18), .7), (2.2, _wood(300, 24), .7), (2.5, _wood(300, 24), .7)])


def glasseye():
    """A window for an eye blinks and sweats."""
    return _seq(3.6, [(.0, _creak(.6, 200, 170), .3), (1.0, _click(400), .6), (1.5, _click(420), .6), (2.0, _drip(440), .5), (2.6, _drip(400), .5)])


def beamsweep():
    """A beam runs over the sea and stops."""
    return _seq(3.8, [(.0, _hum(((0, 87), (2.0, 117)), 2.4, .4), .4), (2.0, _click(480), .6), (2.2, _tone(((0, 330), (.4, 247)), .7, .05, .3), .22)])


def albumcorner():
    """One picture hangs by one corner."""
    return _seq(3.6, [(.0, _sheet(.6), .8), (.9, _click(420), .4), (1.2, _creak(.5, 240, 280), .3), (2.0, _sheet(.3), .5), (2.5, _gulp(), .4)])


def flatfishsun():
    """A gigantic fish in front of the sun."""
    return _seq(3.6, [(.0, _swish(1.4, 90, 420), .6), (.8, _creak(.9, 130, 160), .4), (2.0, _creak(.6, 160, 130), .4), (2.8, _hit(.08, 110, 520, 28), .4)])


def scissorrail():
    """A reader on rails; scissors; a drawer."""
    return _seq(3.8, [(.0, _motor(1.5, 52, 60), .3), *[(1.4 + .2 * i, _click(500 + 20 * (i % 2)), .5) for i in range(5)], (2.6, _wood(260, 26), .7), (2.9, _pop49(240), .4)])


def copydesk():
    """A satellite copies from its neighbour."""
    return _seq(3.6, [(.0, _pen(.6), .5), (.8, _pen(.5), .5), (1.6, _sheet(.3), .6), (2.2, _hit(.12, 85, 460, 20), .7)])


def presslever():
    """Every push of the lever: a wet copy."""
    return _seq(3.8, [*[(.0 + .58 * i, _creak(.2, 180, 150), .4) for i in range(6)], *[(.22 + .58 * i, _hit(.1, 90, 480, 22), .6) for i in range(6)], *[(.4 + .58 * i, _sheet(.3), .4) for i in range(6)]])


def globechase():
    """Round and round the paper Earth."""
    return _seq(3.8, [*[(.0 + .16 * i, _hit(.05, 150, 620, 36), .4) for i in range(16)], (.7, _sheet(.3), .5), (1.6, _sheet(.3), .5), (2.5, _sheet(.3), .5)])


def easelrow():
    """Each chart draws the next."""
    return _seq(3.8, [*[(.0 + .32 * i, _pen(.25), .45) for i in range(10)], (3.2, _click(440), .4)])


def dominomaps():
    """One breath; a row of maps falls."""
    return _seq(3.8, [(.0, _swish(.4, 180, 700), .4), *[(.5 + .11 * i, _hit(.05, 150 + 5 * i, 640, 36), .45) for i in range(22)], (3.1, _hit(.14, 80, 440, 18), .7)])


def blotmarch():
    """A blot with a suitcase strides over the hills."""
    return _seq(3.8, [*[(.0 + .32 * i, _plop(210 - 9 * i), .4) for i in range(10)], (3.0, _tone(((0, 196), (.6, 147)), .8, .1, .3), .3)])


def coffeedrop():
    """One drop falls; a copying machine."""
    return _seq(3.8, [(.0, _tone(((0, 440), (.8, 262)), .9, .1, .1), .2), (.9, _drip(380), .8), (1.6, _creak(.4, 160, 200), .5), (2.1, _motor(1.4, 46, 58), .4)])


def stamparch():
    """Under the stamp: a coast, a flag, a palm."""
    return _seq(3.8, [*[(.0 + .7 * i, _hit(.14, 76, 440, 18), .8) for i in range(5)], *[(.3 + .7 * i, _pop49(200 + 35 * i), .45) for i in range(5)]])


def popuphotel():
    """A hotel folds out of a sheet."""
    return _seq(3.8, [(.0, _sheet(.6), .8), *[(.5 + .22 * i, _pop49(180 + 25 * i), .45) for i in range(8)], (2.6, _slosh(.9), .3), (3.0, _bell(659, .7), .25)])


def scannereats():
    """A scanner eats a long paper map."""
    return _seq(3.8, [(.0, _motor(3.4, 50, 56), .35), (.2, _swish(1.6, 220, 900), .5), *[(1.8 + .2 * i, _click(360 + 25 * i), .3) for i in range(8)]])


def turnstilehop():
    """A blot jumps over the turnstile."""
    return _seq(3.6, [*[(.0 + .45 * i, _wood(320, 28), .5) for i in range(4)], (1.9, _tone(((0, 196), (.3, 440)), .4, .03, .1), .3), (2.4, _plop(170), .6), (2.9, _click(480), .4)])


def maprain():
    """It rains paper maps."""
    return _seq(3.8, [*[(.0 + .28 * i, _sheet(.4), .45) for i in range(11)], (1.6, _ooh(247, .6), .25)])


def threemast():
    """An old ship comes out of the mist."""
    return _seq(4.4, [(.0, _sea(4.2), .5), (.2, _creak(1.0, 90, 120), .55), (1.6, _creak(1.0, 120, 90), .5), (2.8, _bell(392, 1.0), .4)])


def deckpocket():
    """A hand held out; an empty pocket."""
    return _seq(3.6, [(.0, _creak(.6, 130, 150), .4), (.9, _hit(.05, 180, 700, 38), .4), (1.6, _swish(.3, 280, 900), .4), (2.3, _tone(((0, 247), (.3, 196)), .5, .05, .2), .25)])


def yeardrums():
    """Four drums spin back and slam."""
    return _seq(4.0, [*[(.0 + .10 * i, _click(340 + 12 * (i % 4)), .4) for i in range(22)], *[(2.3 + .28 * i, _hit(.16, 70, 440, 16), .8) for i in range(4)]])


def corkancestor():
    """A screw, a cork and a spoon under glass."""
    return _seq(3.4, [(.0, _ice(620, .5), .5), (.8, _click(400), .4), (1.4, _tin(300), .4), (2.1, _tone(((0, 262), (.4, 294)), .7, .1, .3), .2)])


def breakersahead():
    """White breakers and yellow backs."""
    return _seq(4.0, [(.0, _slosh(1.5), .6), (.8, _creak(.7, 110, 140), .4), (1.7, _slosh(1.5), .6), (2.8, _creak(.7, 140, 110), .4)])


def chairdrill():
    """Sailors unfold their chairs on command."""
    return _seq(3.8, [(.0, _tarr(), .5), *[(1.0 + .22 * i, _wood(290 + 10 * i, 24), .5) for i in range(6)], (2.6, _slosh(1.2), .8)])


def quilldot():
    """A quill, a line, a full stop."""
    return _seq(3.8, [(.0, _pen(1.6), .5), (1.9, _drip(340), .5), (2.6, _hit(.16, 72, 440, 16), .9)])


def letterlever():
    """Along one line with a lever."""
    return _seq(3.6, [*[(.0 + .16 * i, _click(300), .25) for i in range(9)], (1.7, _creak(.7, 160, 220), .45), (2.6, _wood(240, 24), .6)])


def candlerows():
    """One candle after another; a blow."""
    return _seq(4.0, [*[(.0 + .11 * i, _pop49(260 + 8 * i), .25) for i in range(20)], (2.5, _swish(1.2, 160, 900), .7)])


def hundredmouths():
    """A question in a canyon of maps."""
    return _seq(3.8, [(.0, _ooh(196, .5), .35), (.7, _ooh(196, .5), .2), (1.2, _ooh(196, .5), .1), *[(1.7 + .18 * i, _sheet(.3), .4) for i in range(8)]])


def lensletters():
    """Two letters bow under a lens."""
    return _seq(3.6, [(.0, _creak(1.0, 210, 250), .35), (1.2, _pop49(300), .5), (1.5, _pop49(340), .5), (2.3, _tone(((0, 294), (.3, 262), (.6, 294)), .8, .05, .2), .2)])


def collarspies():
    """Turned-up collars under a lamp."""
    return _seq(3.6, [(.0, _hum(((0, 87), (2.8, 82)), 3.0, .4), .3), *[(.3 + .55 * i, _hit(.05, 150, 520, 32), .35) for i in range(5)], (3.0, _click(420), .5)])


def flickerpalm():
    """An island flickers like a bad lamp."""
    return _seq(3.6, [(.0, _sheet(.5), .6), *[(.7 + .27 * i, _click(360 + 40 * (i % 2)), .4) for i in range(8)], (3.0, _tone(((0, 262), (.4, 175)), .5, .03, .2), .25)])


def finelinestairs():
    """Paper, metre after metre, down the stairs."""
    return _seq(3.8, [*[(.0 + .24 * i, _swish(.22, 240, 900), .4) for i in range(8)], *[(.12 + .24 * i, _hit(.05, 150, 600, 34), .35) for i in range(8)], (2.6, _peep(480), .15), (3.0, _pen(.4), .4)])


def threeplanes():
    """Three paper planes in a line."""
    return _seq(3.8, [(.0, _prop(3.2), .4), (1.6, _tone(((0, 392), (.6, 220)), .7, .05, .1), .2), (2.4, _plop(180), .7)])


def curtainend():
    """The end? Two feet still show."""
    return _seq(3.6, [(.0, _swish(.9, 180, 800), .6), (1.0, _clap(.8, 10), .4), (2.1, _wood(280, 24), .6), (2.6, _creak(.3, 260, 300), .3)])


def rubberroller():
    """A road roller of rubber takes an island away."""
    return _seq(3.8, [(.0, _motor(3.2, 40, 44), .4), (.2, _grit(2.6, 40, 400, 1400), .35), (3.0, _sheet(.3), .4)])


def cuphideout():
    """Under the cup it blinks."""
    return _seq(3.4, [(.0, _wood(330, 26), .5), (.7, _pop49(320), .5), (1.4, _swish(.3, 280, 900), .4), (2.0, _tone(((0, 392), (.3, 440), (.6, 392)), .8, .05, .2), .18)])


def kickeddoor():
    """A door is kicked open; ink tips over."""
    return _seq(3.8, [(.0, _hit(.2, 66, 460, 14), 1.), (.3, _creak(.6, 150, 190), .4), (1.3, _click(420), .4), (1.6, _pour(.8, 260, 900), .4)])


def townpen():
    """Each touch of the pen: a town."""
    return _seq(3.8, [*[(.0 + .5 * i, _pen(.25), .5) for i in range(6)], *[(.25 + .5 * i, _pop49(220 + 20 * i), .45) for i in range(6)], (3.2, _wood(320, 28), .5)])


def headthrough():
    """A head tears through the paper sea."""
    return _seq(3.4, [(.0, _swish(.3, 300, 1100), .6), (.2, _hit(.12, 85, 480, 20), .7), (1.0, _slosh(1.0), .3), (2.0, _creak(.3, 240, 280), .3)])


def trapfinger():
    """A finger, pulled back just in time."""
    return _seq(3.8, [(.0, _creak(1.0, 140, 200), .5), (1.4, _spr(170, .5), .5), (2.0, _hit(.18, 70, 460, 15), .9), (2.6, _bell(523, .8), .3)])


def cheesesearch():
    """Under every roof: no cheese."""
    return _seq(3.6, [*[(.0 + .5 * i, _wood(300 + 12 * i, 28), .4) for i in range(4)], (2.1, _swish(.25, 300, 900), .3), (2.4, _swish(.25, 300, 900), .3), (2.9, _creak(.3, 260, 230), .3)])


def towntwins():
    """The same town rings: caught!"""
    return _seq(3.6, [(.0, _sheet(.4), .6), (.8, _click(420), .4), *[(1.2 + .24 * i, _bell(587, .4), .45) for i in range(7)]])


def crayontown():
    """A fat crayon; a neighbour copies."""
    return _seq(3.6, [(.0, _pen(.6), .6), (.8, _pen(.6), .6), (1.7, _creak(.3, 280, 320), .3), (2.2, _pen(.5), .4), (2.9, _pop49(260), .4)])


def signplanted():
    """A tiny sign at an empty crossing."""
    return _seq(3.8, [(.0, _swish(.9, 140, 600), .5), (1.1, _hit(.1, 100, 520, 24), .8), (1.5, _swish(.9, 140, 600), .4), (2.6, _cric(.8), .5)])


def cornwait():
    """Popped corn before an empty screen."""
    return _seq(3.6, [*[(.0 + .17 * i, _pop49(240 + 30 * (i % 4)), .35) for i in range(11)], (2.0, _click(440), .5), (2.3, _click(440), .5), (2.9, _hum(((0, 110), (.6, 131)), .7, .4), .3)])


def shopunfolds():
    """A pull on a string: a whole shop."""
    return _seq(3.8, [(.0, _motor(.8, 60, 40), .3), (.9, _sheet(.4), .5), *[(1.6 + .17 * i, _wood(230 + 22 * i, 26), .5) for i in range(7)], (3.0, _bell(698, .5), .35)])


def halfpencil():
    """One half real, one half pencil."""
    return _seq(3.6, [(.0, _pen(.8), .5), (1.0, _pop49(280), .5), (1.6, _pen(.8), .5), (2.6, _bell(659, .5), .3)])


def signhoist():
    """Crooked, straight, bang."""
    return _seq(3.8, [(.0, _creak(1.2, 140, 190), .5), (1.4, _hit(.16, 76, 460, 16), .8), *[(1.8 + .15 * i, _click(400 + 15 * i), .4) for i in range(7)], (2.9, _clap(.7, 10), .4)])


def shopscales():
    """Both pans at the same height."""
    return _seq(3.6, [(.0, _creak(.6, 150, 180), .45), (.8, _tin(280), .4), (1.4, _creak(.6, 180, 150), .4), (2.2, _needle(4), .5)])


def fenceyesno():
    """Yes! No! Yes! says the fence."""
    return _seq(3.6, [*[(.0 + .5 * i, _tone(((0, (262, 220)[i % 2]), (.2, (330, 175)[i % 2])), .32, .04, .1), .28) for i in range(6)], *[(.35 + .5 * i, _click(380), .3) for i in range(6)]])


def headspin():
    """A head turns round and round."""
    return _seq(3.6, [*[(.0 + .18 * i, _creak(.15, 220 + 8 * i, 260 + 8 * i), .35) for i in range(13)], (2.8, _bell(784, .7), .45)])


def breadproof():
    """A bite is missing."""
    return _seq(3.6, [(.0, _click(420), .5), (.4, _crunch(), .5), (.9, _crunch(), .5), (1.7, _gulp(), .7), (2.4, _sheet(.3), .5)])


def baitisland():
    """Tiptoe over the spring; a gull lands."""
    return _seq(4.0, [*[(.0 + .5 * i, _hit(.05, 160, 560, 34), .4) for i in range(4)], (2.0, _swish(.4, 160, 600), .4), (2.4, _spr(150, .6), .5), (2.6, _hit(.22, 62, 460, 13), 1.)])


def rockwatch():
    """A ship feels its way between rocks."""
    return _seq(4.0, [(.0, _horn50(98, 1.2), .5), (1.5, _creak(.7, 100, 120), .35), (2.3, _tock(440), .4), (2.8, _tock(440), .4), (3.3, _tock(440), .4)])


def tailposter():
    """A tail as wide as a house."""
    return _seq(4.0, [(.0, _slosh(1.6), .8), (1.0, _pour(1.2, 260, 900), .4), (2.2, _sheet(.3), .5), (2.8, _tone(((0, 294), (.3, 392)), .5, .04, .2), .22)])


def bellwink():
    """An eye winks past the round window."""
    return _seq(4.0, [(.0, _whale50(1.8), .5), (1.9, _click(360), .3), (2.3, _bub(), .4), (2.9, _whale50(1.0, 1.2), .3)])


def hollowhill():
    """They knock on the ground: hollow."""
    return _seq(3.6, [*[(.0 + .3 * i, _hit(.05, 140, 520, 32), .35) for i in range(4)], *[(1.4 + .26 * i, _boom(72, .5, 3.), .45) for i in range(3)], (2.5, _wood(300, 24), .5)])


def lecterncrank():
    """A paper whale out of an old book."""
    return _seq(3.8, [(.0, _creak(.7, 120, 160), .5), (.7, _sheet(.6), .7), *[(1.4 + .2 * i, _click(330 + 20 * (i % 2)), .35) for i in range(8)]])


def soupontail():
    """The soup tilts; the hill opens an eye."""
    return _seq(4.0, [(.0, _pour(.8, 240, 800), .35), (1.0, _tin(250), .5), (1.3, _boom(48, 1.6, 2.), .7), (2.4, _whale50(1.4, .9), .5)])


def centurypages():
    """Pages turn like the vanes of a mill."""
    return _seq(3.8, [*[(.0 + .42 * i, _sheet(.4), .6) for i in range(8)], (.2, _creak(3.0, 110, 120), .25)])


def whaledoor():
    """A knock; a jet of water in the face."""
    return _seq(3.6, [*[(.0 + .3 * i, _wood(300, 26), .7) for i in range(3)], (1.4, _creak(.5, 180, 230), .4), (2.1, _pour(.9, 350, 1300), .6), (3.0, _drip(420), .4)])


def citylonger():
    """The city goes on out of the door."""
    return _seq(3.8, [*[(.0 + .15 * i, _hit(.04, 170, 700, 40), .35) for i in range(20)], (3.1, _creak(.4, 200, 240), .4)])


def bigtear():
    """A tear as large as a balloon."""
    return _seq(3.8, [(.0, _whale50(1.4, .8), .4), (1.5, _tone(((0, 330), (.6, 196)), .7, .05, .1), .22), (2.2, _plop(140), .9), (2.4, _slosh(.9), .4)])


def icespot():
    """A spot light swings and stops on his face."""
    return _seq(3.8, [(.0, _click(400), .6), (.1, _hum(((0, 98), (2.2, 104)), 2.4, .4), .3), (2.4, _hit(.14, 78, 440, 18), .7), (2.7, _gulp(), .6)])


def eyescrew():
    """An eye is screwed in: click."""
    return _seq(3.6, [(.0, _creak(.3, 300, 340), .35), (.4, _creak(.3, 300, 340), .35), *[(1.0 + .16 * i, _creak(.13, 240 + 15 * i, 270 + 15 * i), .4) for i in range(7)], (2.3, _click(520), .8)])


def goldpeaks():
    """Mountains rise behind the ice."""
    return _seq(4.4, [(.0, _swish(1.8, 120, 500), .4), (.5, _glow(3.2), .5), (3.0, _paws(6), .3)])


def mirageonrope():
    """A mountain on a rope slips away like smoke."""
    return _seq(3.8, [(.0, _creak(1.2, 160, 210), .45), (1.4, _bell(698, .5), .25), (2.0, _swish(1.4, 200, 800), .5), (3.0, _tone(((0, 262), (.4, 196)), .6, .05, .2), .22)])


def breathpeaks():
    """A breath makes the same mountains."""
    return _seq(3.8, [(.0, _swish(1.2, 180, 700), .5), *[(.9 + .16 * i, _pop49(260 + 25 * i), .3) for i in range(5)], (2.2, _swish(.4, 250, 900), .5)])


def earflaps():
    """Ear flaps down; a shrug; two sips."""
    return _seq(3.8, [(.0, _hit(.05, 180, 600, 36), .5), (.3, _swish(.3, 300, 900), .4), *[(.8 + .22 * i, _grit(.12, 30, 500, 1600), .4) for i in range(7)], (2.7, _gulp(), .5), (3.1, _gulp(), .5)])


def fiveflags():
    """Five days, five flags."""
    return _seq(4.4, [*[(.3 + .78 * i, _hit(.08, 120, 560, 28), .6) for i in range(5)], *[(.0 + .2 * i, _grit(.12, 30, 500, 1500), .25) for i in range(20)]])


def frostcurtain():
    """Five fingers fold; the frost is pulled away."""
    return _seq(3.6, [*[(.1 + .24 * i, _click(400 + 30 * i), .5) for i in range(5)], (1.5, _ice(560, .6), .4), (1.6, _swish(.6, 260, 1000), .6), (2.6, _creak(.3, 330, 360), .3)])


def miragetorn():
    """The mountains tear, thin out, and are gone."""
    return _seq(4.4, [(.0, _swish(2.2, 200, 700), .5), (.4, _tone(((0, 330), (2.2, 165)), 2.4, .2, .8), .25), (2.6, _sheet(.4), .5), (3.2, _swish(1.0, 120, 400), .4)])


def threesponges():
    """Wet sponge: gone, gone, gone."""
    return _seq(3.8, [*[(.2 + .75 * i, _swish(.25, 260, 900), .5) for i in range(3)], *[(.42 + .75 * i, _plop(180), .8) for i in range(3)], (2.9, _creak(.4, 220, 250), .3)])


def lumpeyes():
    """Under his wheel two eyes open."""
    return _seq(3.6, [(.0, _sea(3.2), .3), (.3, _tone(((0, 294), (1.2, 147)), 1.4, .1, .3), .25), (1.9, _click(360), .5), (2.1, _click(380), .5), (2.6, _pop49(240), .4)])


def corkjump():
    """Pushed under, it shoots up onto his hat."""
    return _seq(4.0, [*[(.0 + .2 * i, _boom(90, .25, 3.), .5) for i in range(4)], (1.4, _slosh(.7), .5), (2.1, _plop(150), .9), (2.3, _swish(.8, 220, 1000), .5), (3.2, _hit(.12, 90, 480, 20), .8)])


def seavolcano():
    """A mountain boils under the sea."""
    return _seq(4.6, [(.0, _boom(42, 2.6, 2.), .8), (.3, _roll(3.4, 60), .4), *[(.4 + .3 * i, _pop49(170 + 20 * (i % 5)), .35) for i in range(13)]])


def tankjump():
    """A whistle; one floats, one sinks."""
    return _seq(4.0, [(.0, _peep(560), .4), (.6, _plop(210), .7), (.8, _slosh(1.0), .6), (1.5, _tone(((0, 262), (1.2, 110)), 1.4, .05, .3), .25), (2.8, _boom(60, .7, 2.2), .5)])


def bubblesshut():
    """Cold runs round; the door shuts."""
    return _seq(4.0, [*[(.0 + .12 * i, _pop49(230 + 25 * (i % 6)), .3) for i in range(12)], (1.5, _swish(.9, 160, 700), .6), (2.4, _hit(.18, 70, 440, 15), .8), *[(2.7 + .2 * i, _hit(.04, 170, 700, 40), .35) for i in range(5)]])


def strawstone():
    """A straw in a stone; it whistles."""
    return _seq(3.8, [*[(.0 + .14 * i, _pop49(300 + 20 * (i % 3)), .2) for i in range(6)], (1.0, _tone(((0, 330), (.6, 440), (1.2, 392)), 1.3, .1, .3), .22), (1.1, _tone(((0, 262), (.6, 330), (1.2, 294)), 1.3, .1, .3), .18), (2.8, _gulp(), .5)])


def millionstones():
    """From all sides, shoulder to shoulder."""
    return _seq(4.0, [(.0, _roll(3.6, 90), .5), (.0, _sea(3.8), .35), (1.0, _grit(2.6, 46, 400, 1400), .35)])


def stonethrone():
    """A stone with a chair and a parasol rides."""
    return _seq(4.2, [(.0, _slosh(1.4), .7), (1.0, _creak(.5, 180, 210), .35), (1.8, _slosh(1.4), .7), (2.9, _creak(.5, 160, 190), .35)])


def tapeline():
    """A tape along an endless carpet."""
    return _seq(4.2, [(.0, _swish(1.6, 180, 800), .5), *[(.2 + .14 * i, _click(400 + 8 * i), .3) for i in range(18)], (2.9, _hit(.16, 74, 440, 16), .7)])


def barriercrab():
    """A barrier up for a single crab."""
    return _seq(3.8, [(.0, _paws(8), .5), (1.2, _creak(.6, 170, 230), .5), (2.0, _paws(6), .5), (2.9, _creak(.5, 230, 170), .5), (3.4, _wood(260, 26), .5)])


def broompalm():
    """A palm that is a broom."""
    return _seq(3.8, [(.0, _sea(3.4), .4), (.8, _wing(), .3), (1.2, _wing(), .3), (1.8, _plop(200), .3), (2.5, _swish(.6, 220, 900), .5), (3.1, _pop49(300), .4)])


def edgewave():
    """A wave empties itself over him."""
    return _seq(4.2, [(.0, _slosh(1.6), .6), (1.2, _pour(1.6, 220, 1100), .8), (1.7, _hit(.2, 66, 420, 14), .5), *[(2.9 + .3 * i, _drip(460 + 30 * i), .45) for i in range(4)]])


def stonetrain():
    """Little stones march across the map."""
    return _seq(3.8, [*[(.0 + .13 * i, _hit(.035, 190 + 10 * (i % 4), 760, 42), .32) for i in range(24)], (3.2, _click(440), .4)])


def threeflashes():
    """Flash! left; flash! right; flash!"""
    return _seq(3.8, [*[(.7 + .85 * i, _hit(.1, 110, 620, 22), .7) for i in range(3)], *[(.8 + .85 * i, _tone(((0, 440), (.5, 660)), .6, .01, .4), .12) for i in range(3)], (.0, _tin(260), .4)])


def lanternfog():
    """Lanterns before a shape in the mist."""
    return _seq(4.4, [(.0, _creak(1.0, 90, 115), .5), (1.0, _bell(330, 1.2), .4), (2.0, _hum(((0, 73), (2.0, 69)), 2.2, .4), .35), (3.0, _swish(1.2, 130, 450), .4)])


def medalstone():
    """First place, and it topples over."""
    return _seq(3.8, [(.0, _tarr(), .5), (1.0, _tin(320), .4), (1.8, _creak(.4, 200, 150), .4), (2.3, _boom(80, .5, 3.), .7), (2.5, _clap(1.1, 14), .4)])


def lastjigsaw():
    """The last piece fits: nearly."""
    return _seq(3.8, [(.0, _swish(.6, 200, 700), .3), (1.2, _wood(280, 26), .8), (1.7, _creak(.5, 260, 280), .3), (2.4, _glow(1.4), .35)])


def ticketpunch():
    """A punch, and all eyes are gone."""
    return _seq(3.8, [*[(.0 + .32 * i, _click(500), .6) for i in range(4)], *[(1.4 + .10 * i, _pop49(320 - 15 * i), .4) for i in range(6)], (2.4, _tone(((0, 392), (.3, 349), (.6, 392)), .8, .05, .2), .16)])


def dollhousestone():
    """A stone like a doll's house."""
    return _seq(3.8, [(.0, _creak(.9, 120, 170), .55), (1.1, _pour(.5, 300, 1000), .25), *[(1.5 + .3 * i, _pop49(260 + 30 * i), .35) for i in range(5)], (3.1, _bell(784, .5), .2)])


def rentqueue():
    """Stamp, next! Stamp, next!"""
    return _seq(3.8, [*[(.0 + .6 * i, _hit(.09, 100, 540, 24), .7) for i in range(6)], *[(.25 + .6 * i, _click(420 + 15 * i), .4) for i in range(6)], (.0, _paws(20, .16), .35)])


def seastations():
    """Four stations, one little train."""
    return _seq(4.2, [(.0, _tarr(), .35), *[(.8 + .14 * i, _hit(.04, 160 + 30 * (i % 2), 640, 38), .35) for i in range(18)], (1.6, _bell(659, .6), .35), (3.0, _bell(587, .6), .35)])


def noengine():
    """A knock under water: no engine."""
    return _seq(3.8, [(.0, _plop(160), .8), *[(.8 + .3 * i, _tin(270), .6) for i in range(4)], *[(2.1 + .2 * i, _pop49(280 + 30 * i), .35) for i in range(6)]])


def eightmoons():
    """Eight moons, one after another."""
    return _seq(4.6, [*[(.1 + .52 * i, _bell(330 + 24 * i, .9), .22) for i in range(8)], (.0, _sea(4.4), .35), (.0, _creak(4.2, 90, 95), .15)])


def leafchutes():
    """Home, with a suitcase and a parachute."""
    return _seq(4.4, [(.0, _glow(3.6), .45), *[(.8 + .5 * i, _pop49(220 + 30 * i), .4) for i in range(5)], (3.0, _paws(10), .4)])


def bigrubber():
    """A rubber as big as a sofa; a pin."""
    return _seq(4.2, [*[(.0 + .22 * i, _swish(.2, 240 + 40 * (i % 2), 800), .5) for i in range(10)], (2.7, _sheet(.4), .5), (3.2, _click(400), .6)])


def lastdots():
    """Dot by dot it goes; one is left."""
    return _seq(4.4, [(.0, _sea(4.2), .4), *[(.5 + .15 * i, _tone(((0, 660 - 18 * i), (.1, 640 - 18 * i)), .16, .01, .1), .12) for i in range(18)], (3.5, _pour(.5, 300, 1000), .35)])


def wheelpaint():
    """He paints the sea with his own wheel."""
    return _seq(3.8, [(.0, _swish(1.0, 180, 700), .5), (.9, _swish(1.0, 180, 700), .5), (1.8, _swish(.8, 180, 700), .5), (2.8, _plop(200), .5), (3.2, _swish(.5, 120, 500), .3)])


def fourlids():
    """Four lids open; twelve stay shut."""
    return _seq(4.0, [*[(.2 + .28 * i, _creak(.22, 170 + 20 * i, 220 + 20 * i), .5) for i in range(4)], *[(1.8 + .25 * i, _wood(230, 22), .6) for i in range(3)], (2.9, _creak(.4, 140, 180), .4), (3.4, _pop49(260), .4)])


def shypeaks():
    """A lamp goes over peaks nobody knows."""
    return _seq(4.0, [(.0, _hum(((0, 65), (3.4, 78)), 3.6, .4), .4), (.8, _sonar(330), .3), (2.2, _sonar(392), .3)])


def submarinego():
    """A little submarine in a canyon."""
    return _seq(4.2, [(.0, _prop(3.8), .35), (.3, _sonar(440), .35), (1.8, _bub(), .4), (2.6, _boom(46, 1.4, 2.), .5)])


def ownisland():
    """He dances on his own island."""
    return _seq(4.0, [*[(.0 + .37 * i, _hit(.07, 120 + 25 * (i % 2), 560, 30), .5) for i in range(7)], *[(.15 + .37 * i, _slosh(.3), .25) for i in range(7)], (3.0, _pop49(320), .5)])


def driftoff():
    """The gap grows; a wheel spins on the spot."""
    return _seq(4.0, [(.0, _sea(3.8), .5), (1.4, _tone(((0, 330), (.5, 247)), .7, .05, .2), .22), *[(2.0 + .13 * i, _grit(.1, 30, 450, 1500), .4) for i in range(12)]])


def longtooth():
    """Pull, pull: plop!"""
    return _seq(3.8, [(.0, _creak(1.1, 150, 260), .5), (1.4, _tone(((0, 147), (.12, 440)), .22, .01, .06), .5), (1.5, _roll(.8, 12), .4), (2.6, _boom(44, 1.2, 2.), .5)])


def bonesail():
    """Bone after bone; dust; and again."""
    return _seq(4.8, [(.0, _hum(((0, 58), (4.2, 62)), 4.4, .4), .4), *[(.4 + .09 * i, _wood(180 + 8 * i, 26), .35) for i in range(12)], (1.6, _grit(.9, 44, 350, 1200), .45), *[(2.6 + .09 * i, _wood(200 + 8 * i, 26), .35) for i in range(12)], (3.9, _grit(.8, 44, 350, 1200), .45)])


def gramophoneisle():
    """The island turns like a record; a sail goes round."""
    return _seq(4.8, [(.0, _sea(4.6), .5), (.6, _slosh(1.4), .4), (1.8, _boom(46, 1.4, 2.), .4), (3.0, _slosh(1.4), .4)])


NEW = {f.__name__: f for f in (
    bowbell, spyglassturn, dashedcoast, fishyawn, deedflap, chairpopshut, sellerrun, inkcompass, wheeldrip, soundrings, hydrophoneno, reliefgrows, sonarchair, chartsquarrel, lampstools,
    throughcoast, laddertoe, plumbdown, rollhall, globeorange, screenwipe, towersfold, mapchoir, timetunnel, seabell, redthread, paperhill, starcourt, glasseye, beamsweep, albumcorner,
    flatfishsun, scissorrail, copydesk, presslever, globechase, easelrow, dominomaps, blotmarch, coffeedrop, stamparch, popuphotel, scannereats, turnstilehop, maprain, threemast, deckpocket,
    yeardrums, corkancestor, breakersahead, chairdrill, quilldot, letterlever, candlerows, hundredmouths, lensletters, collarspies, flickerpalm, finelinestairs, threeplanes, curtainend,
    rubberroller, cuphideout, kickeddoor, townpen, headthrough, trapfinger, cheesesearch, towntwins, crayontown, signplanted, cornwait, shopunfolds, halfpencil, signhoist, shopscales, fenceyesno,
    headspin, breadproof, baitisland, rockwatch, tailposter, bellwink, hollowhill, lecterncrank, soupontail, centurypages, whaledoor, citylonger, bigtear, icespot, eyescrew, goldpeaks,
    mirageonrope, breathpeaks, earflaps, fiveflags, frostcurtain, miragetorn, threesponges, lumpeyes, corkjump, seavolcano, tankjump, bubblesshut, strawstone, millionstones, stonethrone, tapeline,
    barriercrab, broompalm, edgewave, stonetrain, threeflashes, lanternfog, medalstone, lastjigsaw, ticketpunch, dollhousestone, rentqueue, seastations, noengine, eightmoons, leafchutes,
    bigrubber, lastdots, wheelpaint, fourlids, shypeaks, submarinego, ownisland, driftoff, longtooth, bonesail, gramophoneisle)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def y01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("bowbell", .05, 0), ("spyglassturn", w(1) - .15, 0), ("dashedcoast", w(2) - .15, 0), ("fishyawn", w(3) - .15, 0), ("deedflap", w(4) - .15, 0),
             ("chairpopshut", w(5) - .15, 0), ("sellerrun", w(6) - .15, 0), ("inkcompass", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("wheeldrip", w(8) - .15, 0)])


def y02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("soundrings", .05, 0), ("hydrophoneno", w(1) - .15, 0), ("reliefgrows", w(2) - .15, 0), ("sonarchair", w(3) - .15, 0), ("chartsquarrel", w(4) - .15, 0),
             ("lampstools", w(5) - .15, 0), ("throughcoast", w(6) - .15, 0), ("laddertoe", w(7) - .15, 0), ("plumbdown", w(8) - .15, 0)])


def y03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("rollhall", .05, 0), ("globeorange", w(1) - .15, 0), ("screenwipe", w(2) - .15, 0), ("towersfold", w(3) - .15, 0), ("mapchoir", w(4) - .15, 0),
             ("timetunnel", w(5) - .15, 0), ("seabell", w(6) - .15, 0), ("redthread", w(7) - .15, 0), ("paperhill", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def y04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("starcourt", .05, 0), ("glasseye", w(1) - .15, 0), ("beamsweep", w(2) - .15, 0), ("albumcorner", w(3) - .15, 0), ("flatfishsun", w(4) - .15, 0),
             ("scissorrail", w(5) - .15, 0), ("copydesk", w(6) - .15, 0), ("presslever", w(7) - .15, 0), ("globechase", w(8) - .15, 0)])


def y05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("easelrow", .05, 0), ("dominomaps", w(1) - .15, 0), ("blotmarch", w(2) - .15, 0), ("coffeedrop", w(3) - .15, 0), ("stamparch", w(4) - .15, 0),
             ("popuphotel", w(5) - .15, 0), ("scannereats", w(6) - .15, 0), ("turnstilehop", w(7) - .15, 0), ("maprain", w(8) - .15, 0)])


def y06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("threemast", .05, 0), ("deckpocket", w(1) - .15, 0), ("yeardrums", w(2) - .15, 0), ("corkancestor", w(3) - .15, 0), ("breakersahead", w(4) - .15, 0),
             ("chairdrill", w(5) - .15, 0), ("quilldot", w(6) - .15, 0), ("letterlever", w(7) - .15, 0), ("candlerows", w(8) - .15, 0)])


def y07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("hundredmouths", .05, 0), ("lensletters", w(1) - .15, 0), ("collarspies", w(2) - .15, 0), ("flickerpalm", w(3) - .15, 0), ("finelinestairs", w(4) - .15, 0),
             ("threeplanes", w(5) - .15, 0), ("curtainend", w(6) - .15, 0), ("rubberroller", w(7) - .15, 0), ("cuphideout", w(8) - .15, 0)])


def y08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("kickeddoor", .05, 0), ("townpen", w(1) - .15, 0), ("headthrough", w(2) - .15, 0), ("trapfinger", w(3) - .15, 0), ("cheesesearch", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("towntwins", w(5) - .15, 0), ("crayontown", w(6) - .15, 0), ("signplanted", w(7) - .15, 0), ("cornwait", w(8) - .15, 0)])


def y09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("shopunfolds", .05, 0), ("halfpencil", w(1) - .15, 0), ("signhoist", w(2) - .15, 0), ("shopscales", w(3) - .15, 0), ("fenceyesno", w(4) - .15, 0),
             ("headspin", w(5) - .15, 0), ("breadproof", w(6) - .15, 0), ("baitisland", w(7) - .15, 0), ("rockwatch", w(8) - .15, 0)])


def y10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("tailposter", .05, 0), ("bellwink", w(1) - .15, 0), ("hollowhill", w(2) - .15, 0), ("lecterncrank", w(3) - .15, 0), ("soupontail", w(4) - .15, 0),
             ("centurypages", w(5) - .15, 0), ("whaledoor", w(6) - .15, 0), ("citylonger", w(7) - .15, 0), ("bigtear", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def y11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("icespot", .05, 0), ("eyescrew", w(1) - .15, 0), ("goldpeaks", w(2) - .15, 0), ("mirageonrope", w(3) - .15, 0), ("breathpeaks", w(4) - .15, 0),
             ("earflaps", w(5) - .15, 0), ("fiveflags", w(6) - .15, 0), ("sting", w(6, -1), -10), ("frostcurtain", w(7) - .15, 0), ("miragetorn", w(8) - .15, 0)])


def y12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("threesponges", .05, 0), ("lumpeyes", w(1) - .15, 0), ("corkjump", w(2) - .15, 0), ("seavolcano", w(3) - .15, 0), ("tankjump", w(4) - .15, 0),
             ("bubblesshut", w(5) - .15, 0), ("strawstone", w(6) - .15, 0), ("millionstones", w(7) - .15, 0), ("stonethrone", w(8) - .15, 0)])


def y13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("tapeline", .05, 0), ("barriercrab", w(1) - .15, 0), ("broompalm", w(2) - .15, 0), ("edgewave", w(3) - .15, 0), ("stonetrain", w(4) - .15, 0),
             ("threeflashes", w(5) - .15, 0), ("lanternfog", w(6) - .15, 0), ("medalstone", w(7) - .15, 0), ("lastjigsaw", w(8) - .15, 0)])


def y14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("ticketpunch", .05, 0), ("dollhousestone", w(1) - .15, 0), ("rentqueue", w(2) - .15, 0), ("sting", w(2, -1), -10), ("seastations", w(3) - .15, 0),
             ("noengine", w(4) - .15, 0), ("eightmoons", w(5) - .15, 0), ("leafchutes", w(6) - .15, 0), ("bigrubber", w(7) - .15, 0), ("lastdots", w(8) - .15, 0)])


def y15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("wheelpaint", .05, 0), ("fourlids", w(1) - .15, 0), ("shypeaks", w(2) - .15, 0), ("submarinego", w(3) - .15, 0), ("ownisland", w(4) - .15, 0),
             ("driftoff", w(5) - .15, 0), ("longtooth", w(6) - .15, 0), ("bonesail", w(7) - .15, 0), ("gramophoneisle", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"y{i:02d}": globals()[f"y{i:02d}"] for i in range(1, 16)}
