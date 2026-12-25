"""Story sounds of film 51, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A lost property office on a rainy night: paper that rustles, forms and stamps, bones that knock like wood, sand under boots, water of an old river, a motorbike, a fire at the end.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 50."""
import numpy as np
import sfx as FX
import f50_sound                                                   # registers the sounds of films 5 to 50 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f46_sound import _swish, _ping, _clap, _drum, _ooh, _paws, _tarr, _heart, _spr
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

from f48_sound import _glow, _needle, _tin, _caw



from f50_sound import _pop49, _slosh, _sonar, _whale50

SR = FX.SR
R = np.random.default_rng(51000)
sin, pi = np.sin, np.pi


def rainbell():
    """Rain on glass; the shop bell; a paper snout."""
    return _seq(4.2, [(.0, _pour(3.8, 220, 1100), .3), (1.2, _bell(587, .7), .5), (1.6, _creak(.7, 150, 210), .4), (2.4, _sheet(.5), .6)])


def ladderglide():
    """A ladder rolls along a brass rail."""
    return _seq(3.8, [(.0, _motor(2.2, 60, 66), .25), (.3, _creak(.9, 210, 260), .3), (2.3, _wood(260, 24), .5), (2.8, _bell(523, .5), .3)])


def umbrellas():
    """One umbrella after the other snaps open."""
    return _seq(3.6, [*[(.1 + .62 * i, _hit(.07, 140, 620, 28), .6) for i in range(5)], *[(.16 + .62 * i, _swish(.25, 240, 900), .4) for i in range(5)]])


def papertap():
    """A paper claw taps on a paper breast."""
    return _seq(3.6, [*[(.2 + .30 * i, _sheet(.12), .7) for i in range(4)], (1.8, _drip(420), .5), (2.4, _sheet(.4), .4)])


def shelfdive():
    """Things fly out of a shelf."""
    return _seq(3.8, [(.0, _wood(220, 20), .5), (.5, _pop49(260), .5), (1.0, _brass(147, .3), .3), (1.6, _hit(.08, 120, 520, 26), .5), (2.2, _pop49(330), .5), (2.8, _swish(.4, 220, 900), .5)])


def oarpen():
    """A pen as long as an oar."""
    return _seq(3.8, [(.0, _pen(1.0), .6), (1.2, _pen(.8), .6), (2.2, _pen(.4), .6), (2.8, _swish(.3, 260, 1000), .5), (3.2, _wood(240, 24), .4)])


def emptybelly():
    """A flap in a paper belly; an echo."""
    return _seq(3.8, [(.0, _sheet(.5), .7), (.8, _wing(), .4), (1.1, _wing(), .3), (1.7, _ooh(196, .5), .4), (2.4, _ooh(196, .5), .2), (3.0, _ooh(196, .4), .1)])


def popuphouse():
    """A dune and a house of paper unfold."""
    return _seq(3.6, [(.0, _sheet(.5), .7), (.7, _sheet(.5), .7), (1.5, _swish(.9, 160, 700), .4), (2.4, _click(420), .5)])


def hatfall():
    """A stool tips; it rains hats."""
    return _seq(3.8, [(.0, _creak(.4, 200, 140), .5), (.5, _hit(.14, 80, 440, 18), .7), *[(1.0 + .27 * i, _hit(.05, 130, 520, 34), .4) for i in range(9)]])


def bigtypewriter():
    """A typewriter like a piano."""
    return _seq(3.8, [*[(.0 + .16 * i, _click(330 + 30 * (i % 4)), .45) for i in range(16)], (2.7, _bell(659, .4), .4), (3.0, _creak(.5, 180, 240), .4)])


def thornpops():
    """Thorn after thorn on a small back."""
    return _seq(3.4, [*[(.1 + .24 * i, _pop49(280 + 24 * i), .45) for i in range(9)], (2.6, _peep(420), .3)])


def tapeaisles():
    """A tape runs through three aisles."""
    return _seq(4.0, [(.0, _motor(2.8, 70, 82), .25), *[(.2 + .32 * i, _click(400), .3) for i in range(9)], (3.2, _wood(270, 24), .5)])


def busbrake():
    """A bus stops; a ruler rings."""
    return _seq(4.0, [(.0, _motor(1.4, 56, 44), .4), (1.3, _steam(.5), .4), (2.0, _swish(.9, 200, 900), .5), (3.1, _bell(587, .7), .5)])


def blanketsea():
    """A sea of blankets, a fan."""
    return _seq(3.8, [(.0, _sea(3.4), .4), (.4, _prop(1.6), .25), (2.2, _sheet(.5), .5), (2.8, _sheet(.4), .4)])


def markheight():
    """A hand too short; a jump; a box."""
    return _seq(3.6, [(.2, _swish(.4, 260, 900), .4), (1.0, _hit(.08, 110, 500, 26), .5), (1.7, _wood(230, 20), .6), (2.4, _hit(.08, 110, 500, 26), .5), (3.0, _tone(((0, 262), (.4, 208)), .6, .05, .2), .22)])


def cardtie():
    """Cards with a tie, with glasses."""
    return _seq(3.4, [*[(.2 + .8 * i, _sheet(.25), .6) for i in range(4)], (2.6, _creak(.4, 200, 170), .3)])


def twonoses():
    """Two noses; a hat is lifted."""
    return _seq(3.8, [(.0, _slosh(1.2), .5), (1.4, _hit(.05, 120, 420, 34), .5), (2.0, _swish(.4, 220, 800), .4), (2.6, _slosh(1.0), .4)])


def drawnblink():
    """A drawing blinks."""
    return _seq(3.6, [(.0, _pen(1.0), .6), (1.2, _pen(.6), .5), (2.0, _click(440), .5), (2.3, _click(460), .5), (2.9, _sheet(.3), .4)])


def yearsstorm():
    """A thousand leaves of a calendar."""
    return _seq(4.2, [(.0, _swish(3.0, 160, 900), .5), *[(.1 + .15 * i, _sheet(.18), .4) for i in range(18)], (3.2, _boom(56, .8, 2.), .4)])


def marshdoor():
    """A door in a marsh; a foot shakes the bell."""
    return _seq(3.8, [(.2, _wood(280, 24), .5), (.6, _wood(300, 24), .5), (1.5, _boom(48, .8, 2.), .6), (1.7, _bell(587, .4), .4), (2.7, _boom(48, .8, 2.), .4)])


def pouredriver():
    """A river out of a watering can."""
    return _seq(4.0, [(.0, _pour(2.2, 260, 1000), .4), (1.4, _swish(1.2, 160, 900), .5), *[(2.0 + .2 * i, _pop49(220 + 30 * i), .35) for i in range(6)]])


def eyesdeep():
    """Eyes open in the deep."""
    return _seq(3.8, [(.0, _whale50(1.6, .8), .4), *[(1.2 + .34 * i, _pop49(300 - 28 * i), .4) for i in range(6)], (3.2, _slosh(.6), .3)])


def sawswims():
    """A saw swims through; a plank falls in two."""
    return _seq(3.8, [(.0, _swish(1.4, 120, 560), .6), (1.2, _creak(.8, 260, 200), .4), (2.1, _wood(210, 18), .7), (2.5, _plop(220), .5)])


def bootcatch():
    """A rod bends; a boot."""
    return _seq(3.6, [(.0, _creak(1.0, 170, 250), .4), (1.2, _slosh(.8), .6), (1.9, _spr(200, .4), .4), (2.6, _hit(.08, 110, 480, 26), .5)])


def mudblankets():
    """Layer over layer, softly."""
    return _seq(4.4, [(.0, _hum(((0, 73), (3.0, 65)), 3.6, .4), .4), *[(.3 + .7 * i, _swish(.6, 110, 420), .4) for i in range(5)]])


def agestrain():
    """The ages go by like a train."""
    return _seq(4.0, [*[(.0 + .22 * i, _hit(.05, 90, 380, 30), .35) for i in range(15)], (.8, _brass(110, .4), .2), (2.4, _creak(.4, 160, 200), .3), (3.2, _ooh(147, .5), .25)])


def crackeye():
    """A hammer tap; a crack runs down."""
    return _seq(4.0, [(.2, _wood(330, 28), .7), (.9, _wood(330, 28), .7), (1.3, _creak(1.3, 140, 90), .5), (2.8, _click(420), .5), (3.0, _boom(52, .8, 2.), .4)])


def bladesrise():
    """A fence of blades rises."""
    return _seq(4.0, [(.0, _swish(.5, 260, 900), .4), *[(.6 + .30 * i, _creak(.35, 110 + 12 * i, 170 + 14 * i), .45) for i in range(8)], (3.2, _swish(.4, 240, 900), .4)])


def stampcushion():
    """A stamp falls into a cushion."""
    return _seq(3.6, [(.0, _swish(.8, 160, 900), .6), (1.0, _hit(.16, 70, 320, 14), .8), *[(1.5 + .3 * i, _wing(), .2) for i in range(4)]])


def maptrain():
    """A small engine over paper hills."""
    return _seq(4.0, [*[(.0 + .24 * i, _steam(.14), .3) for i in range(12)], (.6, _brass(262, .4), .2), (3.0, _creak(.4, 220, 180), .3)])


def crowbarlid():
    """A lid gives way; straw."""
    return _seq(3.8, [(.0, _creak(.9, 130, 210), .5), (1.0, _wood(200, 16), .7), (1.4, _tone(((0, 262), (.6, 330)), .9, .1, .4), .25), (2.4, _swish(.6, 260, 900), .4)])


def teethtune():
    """A row of teeth like a xylophone."""
    return _seq(4.0, [*[(.0 + .22 * i, _wood((294, 330, 370, 440, 494)[i % 5], 26), .5) for i in range(10)], (2.6, _swish(.4, 200, 900), .5), (3.0, _hit(.12, 90, 460, 20), .5)])


def chalkgiraffe():
    """Chalk draws; hooves are embarrassed."""
    return _seq(3.6, [(.0, _pen(.9), .5), (1.1, _pen(.6), .5), (2.0, _hit(.05, 150, 560, 34), .4), (2.3, _hit(.05, 150, 560, 34), .4), (2.8, _ooh(233, .4), .3)])


def bookwind():
    """A book turns its own pages."""
    return _seq(3.8, [*[(.0 + .20 * i, _sheet(.18), .5) for i in range(11)], (2.6, _pen(.8), .6)])


def pumpkinpole():
    """A head on a pole; two table legs."""
    return _seq(3.8, [(.2, _creak(.5, 160, 200), .4), (1.0, _hit(.12, 90, 420, 18), .6), (1.8, _wood(240, 22), .6), (2.2, _wood(230, 22), .6), (2.9, _spr(170, .5), .4)])


def headparade():
    """Heads try themselves on like hats."""
    return _seq(4.0, [(.0, _ooh(165, .8), .25), *[(.5 + .62 * i, _pop49(240 + 20 * i), .5) for i in range(5)], (3.4, _click(400), .6)])


def easelwhirl():
    """A cloth whirls off an easel."""
    return _seq(3.6, [(.0, _swish(.9, 160, 900), .7), (1.0, _creak(.4, 180, 220), .3), (1.6, _tone(((0, 294), (.4, 220)), .6, .05, .3), .22), (2.4, _hit(.1, 100, 460, 22), .5)])


def hopcopy():
    """A hop, and a copy of the hop."""
    return _seq(3.8, [(.0, _spr(180, .4), .4), (.5, _boom(60, .4, 2.), .4), (1.5, _spr(210, .4), .4), (2.0, _sheet(.3), .6), (2.8, _pen(.6), .4)])


def shelfquake():
    """He jumps; umbrellas rain."""
    return _seq(3.8, [(.2, _spr(170, .5), .5), (.9, _boom(50, .8, 2.), .7), *[(1.2 + .22 * i, _wood(200 + 20 * (i % 4), 22), .4) for i in range(8)], (3.2, _sheet(.3), .4)])


def headscrew():
    """A head is screwed on, squeak, squeak."""
    return _seq(3.6, [*[(.1 + .55 * i, _creak(.4, 330 - 20 * i, 420 - 20 * i), .3) for i in range(4)], (2.5, _click(380), .6), (2.9, _brass(131, .3), .25)])


def pigeonforms():
    """Forms fly into a hundred holes."""
    return _seq(3.8, [*[(.0 + .17 * i, _sheet(.14), .45) for i in range(16)], (2.8, _tone(((0, 294), (.12, 262), (.3, 294)), .5, .05, .2), .25), (3.3, _wood(260, 24), .5)])


def toothcat():
    """A shadow grows out of a tooth."""
    return _seq(3.8, [(.0, _creak(.9, 180, 140), .3), (1.0, _swish(1.0, 140, 600), .4), (2.2, _tone(((0, 330), (.3, 415), (.7, 294)), .8, .06, .2), .25)])


def claycat():
    """A clay cat rolls off the table."""
    return _seq(3.6, [(.0, _motor(1.2, 52, 58), .25), (1.3, _tone(((0, 311), (.25, 392), (.6, 277)), .7, .06, .2), .25), (2.2, _hit(.12, 80, 380, 16), .6), (2.6, _hit(.08, 90, 380, 20), .4)])


def hallhooks():
    """Bones hang themselves on brass hooks."""
    return _seq(3.8, [*[(.1 + .30 * i, _click(360 + 14 * i), .5) for i in range(8)], (2.7, _creak(.4, 200, 230), .3), (3.1, _bell(440, .7), .2)])


def nosetonose():
    """A wheel hangs over the counter."""
    return _seq(3.6, [(.0, _creak(.7, 170, 210), .4), (1.0, _pour(2.2, 200, 800), .2), (2.4, _tone(((0, 196), (.6, 185)), 1.0, .1, .4), .22)])


def candlebend():
    """One candle in a big hall."""
    return _seq(4.2, [(.0, _hum(((0, 65), (3.0, 62)), 3.6, .3), .35), (1.6, _swish(1.4, 90, 380), .4), (3.0, _creak(.5, 110, 90), .25)])


def torchjump():
    """A beam jumps from bone to bone."""
    return _seq(3.6, [*[(.1 + .45 * i, _click(400 + 12 * i), .4) for i in range(6)], (2.9, _sheet(.4), .5)])


def letterdoves():
    """Letters fly off and fall behind a door."""
    return _seq(4.0, [(.0, _pen(.6), .5), *[(.6 + .22 * i, _wing(), .35) for i in range(9)], *[(2.6 + .24 * i, _sheet(.2), .4) for i in range(5)]])


def emptycrates():
    """Lid after lid; nobody inside."""
    return _seq(3.8, [*[(.1 + .7 * i, _creak(.35, 170, 220), .4) for i in range(4)], *[(.55 + .7 * i, _wood(210, 20), .45) for i in range(4)], (3.2, _ooh(175, .4), .25)])


def blindsdown():
    """Words fall as blots; blinds clack."""
    return _seq(3.8, [(.0, _brass(165, .5), .25), *[(.7 + .26 * i, _plop(240), .35) for i in range(5)], *[(2.1 + .28 * i, _wood(260, 26), .55) for i in range(5)]])


def towerstops():
    """Great wheels slow down and stop."""
    return _seq(4.6, [*[(.0 + .30 * i * (1 + .09 * i), _wood(300 - 8 * i, 24), .5) for i in range(9)], (4.0, _boom(46, .5, 2.), .2)])


def hilllight():
    """Far away, softly, one low tone."""
    return _seq(5.0, [(.0, _hum(((0, 55), (4.0, 52)), 4.6, .3), .4), (.8, _tone(((0, 147), (2.6, 139)), 3.2, .6, 1.0), .16)])


def sootfall():
    """An empty wall; a hand on plaster."""
    return _seq(4.2, [(.2, _swish(1.6, 120, 420), .3), (2.0, _tone(((0, 131), (1.4, 124)), 1.8, .3, .6), .18), (3.2, _sheet(.3), .3)])


def onesheet():
    """One sheet comes down and unfolds."""
    return _seq(4.4, [(.0, _swish(1.4, 200, 700), .3), (1.6, _sheet(.4), .6), (2.2, _sheet(.4), .6), (2.8, _sheet(.4), .6), (3.3, _tone(((0, 262), (.4, 330), (.8, 392)), 1.0, .1, .5), .24)])


def foldpocket():
    """Fold, fold, into a pocket; out again."""
    return _seq(3.8, [*[(.0 + .28 * i, _sheet(.2), .6) for i in range(6)], (1.9, _swish(.3, 240, 900), .4), (2.4, _hit(.05, 130, 480, 32), .4), (2.9, _pop49(300), .6)])


def papercarpet():
    """A flock of papers under us."""
    return _seq(4.0, [(.0, _swish(3.2, 140, 700), .5), *[(.2 + .3 * i, _sheet(.2), .35) for i in range(11)]])


def drawerpiano():
    """Drawers in and out like keys."""
    return _seq(3.8, [*[(.0 + .26 * i, _wood((262, 294, 330, 392, 440)[(2 * i) % 5], 22), .55) for i in range(11)], (1.4, _brass(196, .3), .25), (3.0, _ooh(147, .5), .25)])


def photodust():
    """Old dust is blown off a photograph."""
    return _seq(3.8, [(.0, _creak(.6, 150, 190), .3), (.8, _swish(.7, 260, 1000), .5), (1.8, _tone(((0, 330), (.5, 392)), 1.0, .1, .5), .24), (2.8, _click(420), .5)])


def sockline():
    """Lonely socks on a line."""
    return _seq(3.6, [*[(.1 + .42 * i, _click(380), .35) for i in range(7)], (.0, _creak(1.0, 220, 260), .2), (3.0, _ooh(262, .4), .25)])


def bigbookboy():
    """A page turns; a boy grows."""
    return _seq(4.0, [*[(.0 + .55 * i, _sheet(.35), .55) for i in range(6)], (.3, _tone(((0, 196), (3.0, 262)), 3.2, .4, .5), .16)])


def moonstring():
    """A ride through a night of paper."""
    return _seq(4.0, [*[(.0 + .36 * i, _hit(.05, 140, 520, 32), .4) for i in range(9)], (.4, _bell(784, .6), .15), (1.8, _bell(880, .6), .15), (3.0, _wing(), .4)])


def ridgewalk():
    """Steps on a ridge; a hand is shaken."""
    return _seq(3.8, [*[(.0 + .36 * i, _grit(.2, 22, 400, 1300), .45) for i in range(7)], (2.8, _hit(.06, 120, 460, 28), .5), (3.2, _creak(.3, 200, 230), .25)])


def earfunnel():
    """A whisper; a sail unfolds; shelves fall."""
    return _seq(3.8, [(.0, _swish(.6, 300, 1000), .25), (.9, _flap(), .6), *[(1.6 + .26 * i, _wood(230 - 12 * i, 18), .6) for i in range(6)]])


def marketrug():
    """A market; a lid, another lid."""
    return _seq(4.0, [(.0, _tin(300), .4), (.4, _tin(340), .3), (.9, _sheet(.3), .4), (1.7, _sheet(.25), .7), (2.3, _sheet(.25), .7), (3.0, _ooh(208, .4), .25)])


def sweetfall():
    """A waterfall of sweets; pop."""
    return _seq(3.8, [*[(.0 + .13 * i, _pop49(260 + 35 * (i % 5)), .3) for i in range(16)], (2.4, _pop49(200), .7), (2.9, _hit(.08, 110, 460, 24), .4)])


def stonesroll():
    """Stones roll out into the sun."""
    return _seq(3.8, [*[(.0 + .24 * i, _hit(.05, 130, 520, 30), .5) for i in range(6)], (1.7, _grit(.5, 30, 400, 1300), .4), (2.4, _tone(((0, 392), (.6, 494)), 1.0, .1, .5), .2)])


def stonebite():
    """A bite; a spring flies out."""
    return _seq(3.6, [(.2, _click(320), .5), (.7, _crunch(), .5), (1.0, _spr(210, .7), .6), (2.4, _bell(523, .4), .3), (2.9, _gulp(), .5)])


def whitestreet():
    """A white line lights up."""
    return _seq(4.0, [(.0, _hum(((0, 82), (2.4, 110)), 2.8, .4), .35), *[(.8 + .26 * i, _click(400 + 25 * i), .35) for i in range(9)]])


def boneposes():
    """Upside down, sideways, as a hat."""
    return _seq(3.6, [*[(.1 + .58 * i, _swish(.3, 240, 900), .45) for i in range(5)], *[(.38 + .58 * i, _pop49(230 + 25 * i), .4) for i in range(5)]])


def jarshelf():
    """A lid, a label, the last free place."""
    return _seq(3.8, [(.2, _click(440), .5), (.8, _creak(.5, 240, 290), .3), (1.6, _sheet(.2), .5), (2.3, _wood(280, 24), .5), (2.7, _tone(((0, 294), (.4, 370)), .8, .08, .4), .22)])


def questionslips():
    """Questions land like slips."""
    return _seq(3.8, [*[(.0 + .18 * i, _click(360 + 24 * (i % 4)), .35) for i in range(9)], *[(.2 + .30 * i, _sheet(.14), .5) for i in range(10)]])


def memoryfades():
    """Ink runs; a moustache twitches."""
    return _seq(3.8, [(.0, _pour(1.8, 220, 700), .25), (2.0, _spr(230, .3), .4), (2.4, _spr(250, .3), .4), (3.0, _wood(260, 24), .6)])


def threewheels():
    """A small van on a carpet road."""
    return _seq(4.0, [(.0, _motor(3.4, 70, 78), .35), *[(.4 + .5 * i, _tin(280 + 20 * (i % 2)), .25) for i in range(6)], (3.2, _brass(294, .2), .25)])


def pizzawheel():
    """A pizza as big as a cart wheel."""
    return _seq(3.8, [(.0, _swish(1.2, 160, 800), .5), (1.3, _swish(1.2, 160, 800), .5), (2.4, _click(400), .4), (2.7, _creak(.4, 200, 170), .3), (3.2, _gulp(), .4)])


def cellarlamps():
    """Lamp after lamp in a cellar."""
    return _seq(3.8, [*[(.2 + .7 * i, _click(420), .6) for i in range(3)], *[(.25 + .7 * i, _hum(((0, 98), (.4, 98)), .6, .3), .25) for i in range(3)], (2.6, _boom(52, .9, 2.), .4)])


def spinekiss():
    """It fits; a dry paper sob."""
    return _seq(3.8, [(.0, _creak(.5, 210, 260), .3), (1.0, _sheet(.4), .6), (1.7, _click(400), .6), (2.4, _ooh(247, .3), .25), (2.8, _ooh(233, .3), .22), (3.3, _pop49(360), .4)])


def cavebone():
    """A white line wakes in a cave of bone."""
    return _seq(4.0, [(.0, _hum(((0, 65), (2.6, 98)), 3.2, .4), .4), *[(1.0 + .2 * i, _click(300 + 30 * (i % 4)), .25) for i in range(9)], (3.0, _tone(((0, 330), (.4, 440)), .9, .08, .5), .24)])


def halvesclick():
    """Two halves meet: click."""
    return _seq(4.0, [(.0, _swish(1.1, 160, 900), .6), (1.35, _hit(.12, 110, 600, 22), .8), (1.4, _bell(523, 1.0), .4), *[(1.9 + .10 * i, _click(420 + 12 * i), .25) for i in range(14)]])


def globeflags():
    """A globe turns; flags ask."""
    return _seq(3.8, [(.0, _creak(1.0, 150, 200), .35), *[(1.1 + .5 * i, _pop49(260 + 40 * i), .5) for i in range(5)]])


def tashpaint():
    """A bulb; a moustache on everything."""
    return _seq(3.8, [(.0, _bell(698, .5), .4), *[(.6 + .48 * i, _swish(.3, 260, 1000), .5) for i in range(6)], (3.4, _pop49(280), .5)])


def moustachedoors():
    """Out of every door a moustache."""
    return _seq(4.2, [*[(.0 + .17 * i, _wood(210 + 24 * (i % 5), 22), .4) for i in range(18)], (3.0, _swish(1.0, 140, 700), .5)])


def posterglue():
    """Glue, a brush, a goat that eats."""
    return _seq(3.8, [(.0, _swish(.6, 200, 700), .5), (.8, _swish(.6, 200, 700), .5), (1.6, _plop(240), .4), (2.2, _sheet(.4), .6), (2.8, _crunch(), .4)])


def sunball():
    """The sun bounces: day, night, day."""
    return _seq(4.0, [*[(.0 + .75 * i, _tone(((0, 196), (.3, 330), (.65, 196)), .7, .08, .1), .2) for i in range(5)], *[(.1 + .34 * i, _grit(.18, 18, 400, 1200), .35) for i in range(11)]])


def doorparade():
    """Door after door opens."""
    return _seq(3.8, [*[(.0 + .62 * i, _creak(.3, 180 + 20 * i, 230 + 20 * i), .4) for i in range(5)], *[(.4 + .62 * i, _wood(250, 24), .5) for i in range(5)], (3.3, _hit(.1, 100, 460, 20), .5)])


def teathread():
    """Tea from high, high above."""
    return _seq(4.0, [(.0, _pour(2.8, 380, 1300), .4), (3.0, _click(460), .4), (3.3, _bee(.6, 196, .25), .4)])


def hopleaves():
    """Hope takes a suitcase and leaves."""
    return _seq(3.8, [(.0, _peep(560), .4), (.5, _click(420), .5), *[(1.0 + .2 * i, _hit(.04, 180, 640, 36), .35) for i in range(7)], (2.6, _swish(.5, 260, 900), .5), (3.2, _bell(587, .4), .3)])


def robepasses():
    """A robe goes by; glasses tremble."""
    return _seq(4.0, [*[(.0 + .55 * i, _swish(.45, 110, 420), .45) for i in range(6)], *[(.3 + .55 * i, _click(480), .2) for i in range(6)]])


def throughglass():
    """The world in a tea glass."""
    return _seq(3.8, [(.0, _tone(((0, 392), (1.2, 370)), 1.8, .3, .6), .16), (1.8, _click(470), .5), (2.4, _pop49(260), .5), (2.8, _pop49(340), .4)])


def tablejump():
    """He leaps on the table; the lane stops."""
    return _seq(4.0, [(.1, _wood(210, 16), .8), (.3, _click(450), .4), (.9, _boom(50, 1.0, 2.), .5), (1.6, _tone(((0, 262), (.5, 392)), 1.4, .1, .6), .26), (3.2, _creak(.4, 180, 150), .3)])


def lanehunt():
    """Chairs fall; hens; a goat."""
    return _seq(4.2, [*[(.0 + .17 * i, _hit(.05, 140, 560, 32), .45) for i in range(20)], (.4, _wood(200, 16), .6), (.9, _caw(.4, 300), .35), (1.8, _caw(.4, 330), .35), (2.7, _tin(280), .4)])


def foldedarms():
    """A hen; he turns away."""
    return _seq(3.8, [(.3, _caw(.4, 280), .4), (1.2, _swish(.5, 130, 480), .5), (2.0, _tone(((0, 208), (.4, 175)), .7, .05, .2), .24), (2.9, _swish(.5, 130, 480), .5)])


def silverdome():
    """A silver dome is lifted."""
    return _seq(3.8, [(.0, _motor(1.0, 80, 88), .2), (1.2, _bell(587, 1.0), .5), (1.4, _tone(((0, 330), (.4, 415), (.8, 494)), 1.2, .08, .5), .24), (2.9, _spr(220, .4), .4)])


def firestory():
    """A fire of thorns tells a story."""
    return _seq(4.4, [*[(.0 + .26 * i, _click(260 + 40 * (i % 4)), .22) for i in range(16)], (.4, _swish(2.2, 90, 360), .35), (2.8, _swish(1.0, 120, 500), .4), (3.6, _wood(230, 20), .5)])


def hillrope():
    """An old car; a rope; up."""
    return _seq(4.0, [(.0, _motor(1.0, 58, 50), .4), (.9, _tin(260), .4), *[(1.2 + .28 * i, _grit(.2, 24, 400, 1300), .45) for i in range(9)], (2.2, _creak(.5, 170, 220), .3)])


def matcurtain():
    """A mat is drawn away; gold."""
    return _seq(4.2, [(.2, _swish(1.2, 180, 800), .6), (1.5, _tone(((0, 196), (.8, 294)), 1.8, .2, .8), .28), (1.6, _tone(((0, 247), (.8, 370)), 1.8, .2, .8), .20), (3.4, _hit(.05, 110, 420, 30), .3)])


def doorplate():
    """A stone clicks in; a door plate, a pot."""
    return _seq(3.8, [(.4, _hit(.1, 120, 560, 24), .7), (1.4, _tin(320), .5), (2.0, _swish(.3, 160, 600), .4), (2.5, _hit(.09, 110, 480, 22), .5), (3.0, _bell(587, .7), .5)])


def digorchestra():
    """Picks and brushes in time."""
    return _seq(4.2, [*[(.0 + .40 * i, _wood(300, 26), .5) for i in range(9)], *[(.2 + .40 * i, _grit(.16, 20, 500, 1500), .4) for i in range(9)], (.9, _tone(((0, 262), (.3, 330)), .6, .05, .3), .2), (2.3, _tone(((0, 294), (.3, 370)), .6, .05, .3), .2)])


def legswap():
    """Old legs off, new legs in."""
    return _seq(3.8, [*[(.1 + .24 * i, _creak(.2, 260, 320), .3) for i in range(4)], (1.2, _pop49(240), .7), (1.7, _hit(.12, 90, 460, 20), .6), *[(2.0 + .15 * i, _hit(.04, 170, 640, 38), .35) for i in range(10)]])


def hopfarewell():
    """Hop, hop; a hand; hop, hop."""
    return _seq(4.0, [(.0, _spr(180, .3), .35), (.45, _boom(60, .4, 2.), .35), (.8, _spr(180, .3), .35), (1.25, _boom(60, .4, 2.), .35), (2.6, _spr(200, .3), .35), (3.0, _boom(60, .4, 2.), .3), (3.5, _boom(60, .4, 2.), .2)])


def nosedown():
    """A nose falls; books; he hangs on."""
    return _seq(3.8, [(.4, _creak(.4, 220, 150), .4), (.8, _hit(.16, 70, 380, 16), .8), *[(1.2 + .10 * i, _hit(.05, 120, 480, 28), .45) for i in range(5)], (2.4, _hit(.16, 70, 380, 16), .7), (3.0, _creak(.6, 160, 200), .4)])


def tailmarch():
    """Tail bones march onto a cloth."""
    return _seq(4.2, [*[(.0 + .11 * i, _wood(330 - 4 * i, 30), .32) for i in range(32)], (3.7, _ooh(233, .4), .25)])


def rowtail():
    """Rowing with a tail."""
    return _seq(4.0, [*[(.0 + .62 * i, _slosh(.6), .55) for i in range(5)], (1.2, _caw(.3, 240), .3), (1.9, _caw(.3, 260), .3), (3.2, _wood(280, 24), .3)])


def flumemotor():
    """A motor over a glass channel."""
    return _seq(4.2, [(.3, _click(420), .5), (.5, _motor(3.2, 46, 58), .4), *[(1.0 + .45 * i, _slosh(.5), .3) for i in range(6)]])


def glassnose():
    """A face at the glass; a wave."""
    return _seq(3.8, [(.2, _creak(.4, 340, 300), .25), *[(.5 + .22 * i, _drip(360 + 20 * (i % 4)), .25) for i in range(6)], (2.0, _slosh(1.3), .9), (3.2, _plop(260), .5)])


def eighttails():
    """Eight tails against one."""
    return _seq(4.4, [*[(.7 + .30 * i, _hit(.06, 120, 500, 28), .5) for i in range(8)], *[(.75 + .30 * i, _creak(.2, 150 + 10 * i, 165 + 10 * i), .25) for i in range(8)], (3.4, _bell(523, .9), .4)])


def swimglide():
    """He glides; the sail glitters."""
    return _seq(4.4, [(.0, _swish(2.0, 90, 420), .5), (1.8, _swish(2.0, 90, 420), .5), (.6, _whale50(1.6, 1.2), .3), *[(.4 + .4 * i, _drip(330 + 30 * (i % 3)), .18) for i in range(9)]])


def tugpull():
    """Pull! A rope creaks."""
    return _seq(4.0, [*[(.0 + .55 * i, _creak(.45, 130, 175), .45) for i in range(7)], *[(.2 + .55 * i, _grit(.2, 26, 400, 1200), .35) for i in range(7)], (1.4, _sheet(.4), .3)])


def padlock():
    """Chains; a lock; a spoon."""
    return _seq(3.8, [*[(.2 + .28 * i, _tin(300 + 20 * i), .5) for i in range(3)], (1.2, _click(360), .7), (2.5, _hit(.06, 160, 620, 30), .7), (2.7, _ooh(262, .3), .3)])


def bonesink():
    """One bone rises, two sink."""
    return _seq(4.2, [(.0, _swish(1.6, 200, 700), .25), (1.5, _boom(60, .6, 2.), .4), (2.0, _boom(50, .8, 2.), .55), (2.6, _swish(.9, 160, 900), .5), (3.6, _click(430), .4)])


def maskfit():
    """Goggles, a helmet, two windows."""
    return _seq(3.8, [(.2, _click(440), .5), (1.0, _pop49(280), .4), (1.2, _hit(.12, 120, 520, 16), .6), (2.0, _pop49(280), .4), (2.3, _spr(200, .3), .4), (2.6, _bell(494, .6), .3)])


def gustfall():
    """A gust fills the sail; plop."""
    return _seq(4.2, [(.0, _swish(2.0, 120, 700), .7), (1.9, _creak(.5, 170, 120), .4), (2.3, _slosh(1.4), .9), (3.4, _caw(.25, 240), .3), (3.7, _caw(.25, 260), .3)])


def tablefortwo():
    """A small dome, knife and fork."""
    return _seq(3.8, [(.4, _bell(659, .6), .3), (1.6, _click(470), .4), (1.9, _click(500), .35), (2.3, _click(470), .4), (2.6, _click(500), .35), (3.1, _slosh(.6), .25)])


def stillmorning():
    """Still water; a dragonfly."""
    return _seq(4.4, [(.0, _sea(4.0), .18), (.8, _bee(1.6, 131, .3), .35), (2.6, _click(420), .25), (3.2, _drip(380), .3)])


def fishbus():
    """A bus full of eyes."""
    return _seq(4.0, [(.0, _motor(1.2, 56, 44), .4), (1.1, _steam(.4), .4), *[(1.6 + .13 * i, _pop49(260 + 30 * i), .35) for i in range(5)], (2.6, _creak(.8, 260, 330), .25), (3.5, _click(430), .5)])


def jawstrike():
    """Zack: the water jumps."""
    return _seq(4.0, [(.0, _sea(1.6), .25), (1.55, _swish(.25, 200, 1100), .8), (1.75, _hit(.12, 110, 560, 20), .8), (1.8, _slosh(1.6), 1.), (3.2, _wing(), .4)])


def refereebell():
    """A ring; a microphone comes down."""
    return _seq(4.0, [(.0, _bell(494, 1.), .5), (.35, _bell(494, 1.), .5), (1.0, _creak(.5, 200, 170), .25), *[(1.6 + .32 * i, _hit(.07, 110, 460, 24), .4) for i in range(6)]])


def arguegrow():
    """Words water a plant."""
    return _seq(4.4, [*[(.0 + .34 * i, _pop49(230 + 30 * (i % 4)), .4) for i in range(9)], (.4, _pour(2.4, 380, 1200), .2), (1.4, _creak(1.8, 110, 260), .3), (3.4, _tone(((0, 294), (.5, 392)), 1., .1, .5), .24)])


def ovalframes():
    """Dust off a wall of frames."""
    return _seq(3.8, [*[(.2 + .4 * i, _swish(.3, 280, 1000), .4) for i in range(3)], *[(.4 + .4 * i, _wood(280, 26), .3) for i in range(3)], (2.9, _drip(420), .6), (3.3, _tin(300), .2)])


def duneedge():
    """A sword wanders along a dune."""
    return _seq(4.4, [(.0, _hum(((0, 65), (2.4, 87)), 2.8, .4), .45), (1.9, _swish(1.2, 120, 700), .5), (2.4, _hit(.1, 100, 440, 22), .5), (3.0, _grit(.8, 60, 400, 1400), .5)])


def tyretrail():
    """A glass as big as a wheel; a horn."""
    return _seq(4.0, [*[(.0 + .4 * i, _creak(.2, 210, 240), .25) for i in range(6)], (1.2, _hit(.04, 200, 680, 36), .3), (2.6, _motor(1.0, 74, 60), .35), (3.0, _brass(294, .3), .35), (3.2, _spr(230, .4), .4)])


def bikejump():
    """A motorbike flies over a dune."""
    return _seq(4.4, [(.0, _motor(1.8, 78, 96), .5), (1.0, _swish(.9, 180, 800), .5), (1.9, _hit(.14, 80, 440, 18), .7), (2.0, _grit(.7, 60, 400, 1400), .6), (3.0, _tone(((0, 392), (.25, 523), (.5, 392)), .7, .05, .2), .22)])


def goldcloths():
    """Two cloths fall; gold turns."""
    return _seq(4.0, [(.5, _swish(.6, 180, 800), .6), (.9, _brass(262, .3), .3), (1.6, _swish(.6, 180, 800), .6), (2.0, _brass(330, .3), .3), (2.4, _clap(1.2, 16), .4)])


def swordcurve():
    """Two curves lie over each other."""
    return _seq(4.4, [(.3, _swish(.9, 260, 1000), .5), (1.6, _tone(((0, 440), (.6, 587)), 1.2, .08, .7), .2), (3.0, _swish(.25, 260, 1100), .7), (3.2, _hit(.08, 130, 560, 26), .6)])


def flashbanana():
    """Croissant, feather, banana; a flash."""
    return _seq(4.0, [(.6, _pop49(260), .5), (1.4, _pop49(300), .5), (2.1, _pop49(340), .5), (2.8, _hit(.10, 140, 640, 20), .7), (3.2, _sheet(.4), .5)])


def milestones():
    """Ten stones along a road."""
    return _seq(4.6, [*[(.1 + .42 * i, _wood(262 + 14 * i, 26), .4) for i in range(10)], (.0, _swish(4.0, 100, 420), .3)])


def engarde():
    """A toothpick against a sword."""
    return _seq(4.0, [(.6, _tone(((0, 262), (.4, 208)), .6, .05, .2), .2), *[(1.4 + .22 * i, _click(500 + 30 * (i % 2)), .5) for i in range(7)], (3.2, _plop(240), .6), (3.5, _slosh(.6), .4)])


def stamphalts():
    """A stamp stops an inch before the paper."""
    return _seq(3.8, [*[(.2 + .18 * i, _click(420 + 20 * i), .4) for i in range(6)], (1.9, _swish(.5, 160, 900), .7), (2.5, _creak(.5, 330, 350), .3), (3.1, _pop49(300), .3)])


def lampgaps():
    """A lamp along the missing bones."""
    return _seq(4.2, [*[(.0 + .42 * i, _hit(.05, 100, 380, 30), .3) for i in range(9)], *[(.5 + .5 * i, _tone(((0, 440 + 20 * i), (.2, 415 + 20 * i)), .5, .05, .3), .10) for i in range(6)]])


def sneezeskin():
    """Paper flakes; a sneeze."""
    return _seq(4.0, [*[(.0 + .24 * i, _sheet(.12), .4) for i in range(7)], (1.6, _tone(((0, 196), (.5, 330)), .55, .1, .05), .22), (2.2, _hit(.2, 110, 620, 12), .9), (2.25, _swish(1.2, 200, 900), .7), (3.4, _pop49(260), .5)])


def flipbook():
    """Pages turn; a bone falls in."""
    return _seq(4.2, [*[(.7 + .75 * i, _sheet(.4), .7) for i in range(4)], *[(.45 + .75 * i, _wood(300, 24), .5) for i in range(4)], (3.8, _tone(((0, 294), (.3, 392)), .6, .05, .3), .22)])


def belltail():
    """A bell on a tail; goodbye."""
    return _seq(4.4, [*[(.0 + .36 * i, _bell(659, .4), .3) for i in range(6)], (2.4, _swish(.6, 160, 600), .4), (2.8, _ooh(262, .5), .3), (3.5, _bell(659, .6), .25)])


def lostfloat():
    """Lost things float out."""
    return _seq(4.2, [*[(.2 + .35 * i, _tone(((0, 330 + 30 * i), (.4, 349 + 30 * i)), .8, .08, .4), .14) for i in range(6)], (2.4, _sheet(.3), .6), (3.2, _swish(.6, 200, 900), .4)])


def politeflame():
    """A flame hands in a form."""
    return _seq(4.2, [(.0, _swish(.8, 140, 700), .6), (.6, _click(420), .3), (1.2, _sheet(.3), .5), *[(1.5 + .10 * i, _click(280 + 30 * (i % 4)), .25) for i in range(10)], (3.0, _steam(.6), .4)])


def craterroar():
    """A crater full of fire, from its edge."""
    return _seq(4.8, [(.0, _swish(2.4, 70, 320), .6), (2.0, _swish(2.4, 70, 320), .6), (.0, _hum(((0, 55), (4.0, 60)), 4.4, .3), .4), *[(.2 + .33 * i, _click(240 + 30 * (i % 4)), .2) for i in range(13)]])


def lonelydrop():
    """One drop; psss; a rubber duck."""
    return _seq(4.4, [(.5, _creak(.4, 200, 260), .3), (1.1, _drip(480), .7), (1.5, _steam(.5), .5), *[(2.0 + .16 * i, _hit(.04, 160, 620, 36), .4) for i in range(8)], (3.7, _tone(((0, 440), (.08, 523), (.2, 415)), .3, .02, .08), .28)])


NEW = {f.__name__: f for f in (
    rainbell, ladderglide, umbrellas, papertap, shelfdive, oarpen, emptybelly, popuphouse, hatfall, bigtypewriter, thornpops, tapeaisles, busbrake, blanketsea, markheight, cardtie, twonoses,
    drawnblink, yearsstorm, marshdoor, pouredriver, eyesdeep, sawswims, bootcatch, mudblankets, agestrain, crackeye, bladesrise, stampcushion, maptrain, crowbarlid, teethtune, chalkgiraffe,
    bookwind, pumpkinpole, headparade, easelwhirl, hopcopy, shelfquake, headscrew, pigeonforms, toothcat, claycat, hallhooks, nosetonose, candlebend, torchjump, letterdoves, emptycrates,
    blindsdown, towerstops, hilllight, sootfall, onesheet, foldpocket, papercarpet, drawerpiano, photodust, sockline, bigbookboy, moonstring, ridgewalk, earfunnel, marketrug, sweetfall,
    stonesroll, stonebite, whitestreet, boneposes, jarshelf, questionslips, memoryfades, threewheels, pizzawheel, cellarlamps, spinekiss, cavebone, halvesclick, globeflags, tashpaint,
    moustachedoors, posterglue, sunball, doorparade, teathread, hopleaves, robepasses, throughglass, tablejump, lanehunt, foldedarms, silverdome, firestory, hillrope, matcurtain, doorplate,
    digorchestra, legswap, hopfarewell, nosedown, tailmarch, rowtail, flumemotor, glassnose, eighttails, swimglide, tugpull, padlock, bonesink, maskfit, gustfall, tablefortwo, stillmorning,
    fishbus, jawstrike, refereebell, arguegrow, ovalframes, duneedge, tyretrail, bikejump, goldcloths, swordcurve, flashbanana, milestones, engarde, stamphalts, lampgaps, sneezeskin, flipbook,
    belltail, lostfloat, politeflame, craterroar, lonelydrop)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def K01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("rainbell", .05, 0), ("ladderglide", w(1) - .15, 0), ("umbrellas", w(2) - .15, 0), ("papertap", w(3) - .15, 0), ("shelfdive", w(4) - .15, 0),
             ("oarpen", w(5) - .15, 0), ("emptybelly", w(6) - .15, 0), ("popuphouse", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("hatfall", w(8) - .15, 0)])


def K02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("bigtypewriter", .05, 0), ("thornpops", w(1) - .15, 0), ("tapeaisles", w(2) - .15, 0), ("busbrake", w(3) - .15, 0), ("blanketsea", w(4) - .15, 0),
             ("markheight", w(5) - .15, 0), ("cardtie", w(6) - .15, 0), ("twonoses", w(7) - .15, 0), ("drawnblink", w(8) - .15, 0)])


def K03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("yearsstorm", .05, 0), ("marshdoor", w(1) - .15, 0), ("pouredriver", w(2) - .15, 0), ("eyesdeep", w(3) - .15, 0), ("sawswims", w(4) - .15, 0),
             ("bootcatch", w(5) - .15, 0), ("mudblankets", w(6) - .15, 0), ("agestrain", w(7) - .15, 0), ("crackeye", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def K04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("bladesrise", .05, 0), ("stampcushion", w(1) - .15, 0), ("maptrain", w(2) - .15, 0), ("crowbarlid", w(3) - .15, 0), ("teethtune", w(4) - .15, 0),
             ("chalkgiraffe", w(5) - .15, 0), ("bookwind", w(6) - .15, 0), ("pumpkinpole", w(7) - .15, 0), ("headparade", w(8) - .15, 0)])


def K05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("easelwhirl", .05, 0), ("hopcopy", w(1) - .15, 0), ("shelfquake", w(2) - .15, 0), ("headscrew", w(3) - .15, 0), ("pigeonforms", w(4) - .15, 0),
             ("toothcat", w(5) - .15, 0), ("claycat", w(6) - .15, 0), ("hallhooks", w(7) - .15, 0), ("nosetonose", w(8) - .15, 0)])


def K06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("candlebend", .05, 0), ("torchjump", w(1) - .15, 0), ("letterdoves", w(2) - .15, 0), ("emptycrates", w(3) - .15, 0), ("blindsdown", w(4) - .15, 0),
             ("towerstops", w(5) - .15, 0), ("hilllight", w(6) - .15, 0), ("sootfall", w(7) - .15, 0), ("onesheet", w(8) - .15, 0)])


def K07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("foldpocket", .05, 0), ("papercarpet", w(1) - .15, 0), ("drawerpiano", w(2) - .15, 0), ("photodust", w(3) - .15, 0), ("sockline", w(4) - .15, 0),
             ("bigbookboy", w(5) - .15, 0), ("moonstring", w(6) - .15, 0), ("ridgewalk", w(7) - .15, 0), ("earfunnel", w(8) - .15, 0)])


def K08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("marketrug", .05, 0), ("sweetfall", w(1) - .15, 0), ("stonesroll", w(2) - .15, 0), ("stonebite", w(3) - .15, 0), ("whitestreet", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("boneposes", w(5) - .15, 0), ("jarshelf", w(6) - .15, 0), ("questionslips", w(7) - .15, 0), ("memoryfades", w(8) - .15, 0)])


def K09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("threewheels", .05, 0), ("pizzawheel", w(1) - .15, 0), ("cellarlamps", w(2) - .15, 0), ("spinekiss", w(3) - .15, 0), ("cavebone", w(4) - .15, 0),
             ("halvesclick", w(5) - .15, 0), ("globeflags", w(6) - .15, 0), ("tashpaint", w(7) - .15, 0), ("moustachedoors", w(8) - .15, 0)])


def K10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("posterglue", .05, 0), ("sunball", w(1) - .15, 0), ("doorparade", w(2) - .15, 0), ("teathread", w(3) - .15, 0), ("hopleaves", w(4) - .15, 0),
             ("robepasses", w(5) - .15, 0), ("throughglass", w(6) - .15, 0), ("tablejump", w(7) - .15, 0), ("lanehunt", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def K11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("foldedarms", .05, 0), ("silverdome", w(1) - .15, 0), ("firestory", w(2) - .15, 0), ("hillrope", w(3) - .15, 0), ("matcurtain", w(4) - .15, 0),
             ("doorplate", w(5) - .15, 0), ("digorchestra", w(6) - .15, 0), ("sting", w(6, -1), -10), ("legswap", w(7) - .15, 0), ("hopfarewell", w(8) - .15, 0)])


def K12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("nosedown", .05, 0), ("tailmarch", w(1) - .15, 0), ("rowtail", w(2) - .15, 0), ("flumemotor", w(3) - .15, 0), ("glassnose", w(4) - .15, 0),
             ("eighttails", w(5) - .15, 0), ("swimglide", w(6) - .15, 0), ("tugpull", w(7) - .15, 0), ("padlock", w(8) - .15, 0)])


def K13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("bonesink", .05, 0), ("maskfit", w(1) - .15, 0), ("gustfall", w(2) - .15, 0), ("tablefortwo", w(3) - .15, 0), ("stillmorning", w(4) - .15, 0),
             ("fishbus", w(5) - .15, 0), ("jawstrike", w(6) - .15, 0), ("refereebell", w(7) - .15, 0), ("arguegrow", w(8) - .15, 0)])


def K14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("ovalframes", .05, 0), ("duneedge", w(1) - .15, 0), ("tyretrail", w(2) - .15, 0), ("sting", w(2, -1), -10), ("bikejump", w(3) - .15, 0),
             ("goldcloths", w(4) - .15, 0), ("swordcurve", w(5) - .15, 0), ("flashbanana", w(6) - .15, 0), ("milestones", w(7) - .15, 0), ("engarde", w(8) - .15, 0)])


def K15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("stamphalts", .05, 0), ("lampgaps", w(1) - .15, 0), ("sneezeskin", w(2) - .15, 0), ("flipbook", w(3) - .15, 0), ("belltail", w(4) - .15, 0),
             ("lostfloat", w(5) - .15, 0), ("politeflame", w(6) - .15, 0), ("craterroar", w(7) - .15, 0), ("lonelydrop", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"K{i:02d}": globals()[f"K{i:02d}"] for i in range(1, 16)}
