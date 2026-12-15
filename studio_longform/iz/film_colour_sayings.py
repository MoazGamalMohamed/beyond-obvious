# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Mar 10 2027) - "Can You Really Turn Green With Envy? Colour Sayings Put to the Test"
(1920x1080, 30 fps). Bruno is painting the garden fence (and himself); Kiki tests nine sayings and stories about
colours. It ends with Bruno covered in green paint: "See? You CAN turn green."

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative; checked Dec 2026):
 1 Envy can really turn your skin green: no; the colour link is literary. Sappho (c. 600 BC) wrote of being
   "greener than grass" with strong feeling, and Shakespeare called jealousy "the green-eyed monster" (Othello, c. 1604).
   Feelings really do change face colour, but to red (blushing) or pale (fear) (Merriam-Webster; Britannica).   -> MYTH
 2 The colour red makes bulls angry: cattle are dichromats with no red-sensitive cones, so a red cape doesn't look
   red to a bull; it charges the moving cape (tested on TV's MythBusters, 2007). The muleta is red by tradition
   (Britannica; Jacobs et al. 1998 on cattle colour vision).                                                    -> MYTH
 3 Blue moons are real: in the calendar sense, a second full moon in one calendar month happens about every
   2-3 years (NASA); and after the 1883 Krakatoa eruption the Moon really looked blue in many places (NASA).   -> TRUE
 4 "Caught red-handed" comes from old Scottish law: "taken with red hand" (hands red with blood) appears in 1400s
   Scottish law; "red-handed" was popularised by Walter Scott in the 1800s (Merriam-Webster; Etymonline).      -> TRUE
 5 "Blue" has meant "sad" for more than 600 years: the sense "sad, low-spirited" is recorded from the late 1300s
   (Etymonline; Merriam-Webster); "the blue devils" for gloom followed in the 1700s.                          -> TRUE
 6 The flower called a pink is named after the colour: the reverse. The pink flower (Dianthus) has frilly,
   zigzag-edged petals, as if cut by pinking shears; the colour was named after the flower, about 300 years ago.
   "In the pink" (in good health) comes from "pink" meaning the best of something (Etymonline; Merriam-Webster). -> MYTH
 7 The fruit came before the colour: the word orange for the fruit reached English in the 1300s; orange as a colour
   name is recorded from the 1500s. Before that, Old English used "geoluread", yellow-red (Etymonline; OED).  -> TRUE
 8 A plane's black box is black: flight recorders are painted bright orange ("international orange") with
   reflective strips so they can be found, and carry an underwater locator beacon (NTSB; ICAO; FAA).           -> MYTH
 9 "Paint the town red" comes from the Marquess of Waterford painting a town red in 1837: the 1837 Melton Mowbray
   spree (toll-gate and doors painted red) is a real event, but the phrase is first recorded in the USA in the
   1880s, and no link has been shown (Merriam-Webster; Phrase Finder).                                       -> MOSTLY MYTH
No voiced grunts or interjections: every line is a real sentence; splats and whooshes are SFX.

  python film_colour_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, heart, win, RED

SLUG = "IdiomZoo_Colour_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: is a four-leaf clover really lucky?"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
BLUE = (0.30, 0.52, 0.92)
NAVY = (0.16, 0.24, 0.50)
PINK = (0.98, 0.52, 0.70)
ORANGE = (1.0, 0.56, 0.16)
WOOD = (0.62, 0.42, 0.24)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
PAINTS = [GREEN, RED, BLUE, PINK, ORANGE, GOLD]

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, what are you doing with all that paint?", "sly", pad=0.2),
        B("I'm painting the fence! Green, red, blue, pink and orange. Every colour at once.", "excited",
          act="brush", pad=0.2),
        K("And some of it on the fence, too.", "happy", pad=0.1),
        B("A great artist uses every surface, Kiki.", "wise", act="splat", pad=0.3),
        K("Bruno, you've painted your own tail.", "sly", pad=0.1),
        B("That's not my tail. That's my spare brush. It's very fluffy.", "happy", pad=0.2),
        K("Well, while you paint, let's test the sayings and stories about colours. Nine of them.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="green", set="room", music="Life_of_Riley", n=1, chapter="1. Green with envy",
         saying="ENVY CAN REALLY TURN YOUR SKIN GREEN", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. When you're very jealous, you can really turn green with envy. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm jealous of your feathers, Kiki. Am I green yet?", "sly", act="mirror", pad=0.2),
        K("Over two and a half thousand years ago, the Greek poet Sappho wrote that strong feelings made her greener than grass.",
          "wise", act="greek", chip="SAPPHO: 'GREENER THAN GRASS'"),
        K("And Shakespeare called jealousy the green-eyed monster, in his play Othello.", "wise",
          act="bard", chip="SHAKESPEARE: 'THE GREEN-EYED MONSTER'"),
        K("Feelings really can change the colour of your face. But only to red when you blush, or pale when you're scared. Never green.",
          "happy", act="blush", chip="RED OR PALE. NEVER GREEN"),
        B("So the only way I'm turning green is paint.", "happy", act="dab", pad=0.2),
        K("And with all that brown fur, you'd need an awful lot of envy.", "sly", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're green with envy, you really, really want what someone else has.", "wise", act="idiom",
          idiom=("green with envy", "very jealous")),
        A("out", 0.9),
    ]),
    dict(key="bull", set="meadow", music="Investigations", n=2, chapter="2. Red to a bull",
         saying="THE COLOUR RED MAKES BULLS ANGRY", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number two. The colour red makes bulls angry. That's why bullfighters wave a red cape. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Bulls hate red. I'm hiding my red paint, just in case.", "panic", act="hide", pad=0.2),
        K("Your eyes have three kinds of colour sensors. One of them is for red.", "wise",
          act="cones", chip="YOU: 3 COLOUR SENSORS"),
        K("Cattle only have two. They can't tell red from green. To a bull, a red cape looks dull and greyish.",
          "wise", chip="A BULL: ONLY 2"),
        K("When scientists and TV testers tried it, bulls charged at capes of any colour, as long as they were moving.",
          "happy", act="move", chip="IT'S THE MOVEMENT"),
        K("The cape is red because of tradition. Bulls can't even see it.", "sly", chip="RED IS FOR THE CROWD"),
        K("In fact, at the start of a bullfight, the bull chases a big pink and yellow cape, and charges it just the same.",
          "wise", chip="PINK AND YELLOW WORKS TOO"),
        B("So I can bring my red paint back out. Slowly.", "happy", act="unhide", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if something is a red rag to a bull, it's sure to make someone angry.", "wise", act="idiom",
          idiom=("a red rag to a bull", "sure to make someone angry")),
        A("out", 0.9),
    ]),
    dict(key="bluemoon", set="dusk", music="Wallpaper", n=3, chapter="3. Once in a blue moon",
         saying="BLUE MOONS ARE REAL", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. Blue moons are real. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! The Moon is white. Or grey. Or cheese.", "happy", act="look", pad=0.2),
        K("A full moon comes about every twenty nine and a half days. Most months get one.", "wise",
          act="calendar", chip="A FULL MOON: EVERY 29.5 DAYS"),
        K("But sometimes a month squeezes in two. The second one is called a blue moon. It happens about every two or three years.",
          "happy", act="second", chip="TWO IN ONE MONTH: A BLUE MOON"),
        K("And the Moon really has looked blue. After a giant volcano called Krakatoa erupted in eighteen eighty three, the ash in the sky made the Moon look blue around the world.",
          "wise", act="krakatoa", chip="1883: THE MOON TURNED BLUE"),
        B("I'm painting a blue moon on the fence, then. It's very rare.", "excited", act="paintmoon", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if something happens once in a blue moon, it happens very rarely.", "wise", act="idiom",
          idiom=("once in a blue moon", "very rarely")),
        A("out", 0.9),
    ]),
    dict(key="redhanded", set="town", music="Sneaky_Snitch", n=4, chapter="4. Red-handed",
         saying="'CAUGHT RED-HANDED' COMES FROM OLD SCOTTISH LAW", verdict="TRUE",
         board="'Caught red-handed' comes from old Scottish law", beats=[
        A("in", 0.8),
        K("Saying number four. Caught red-handed comes from old Scottish law. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It comes from painting. Look, my paws are red, and I didn't even do anything.", "happy",
          act="paws", pad=0.2),
        K("Six hundred years ago, Scottish laws talked about someone taken with red hand.", "wise",
          act="law", chip="1400s SCOTLAND: 'WITH RED HAND'"),
        K("It meant caught with blood still on their hands, so there was no doubt who did it.", "wise",
          chip="NO DOUBT WHO DID IT"),
        K("In the eighteen hundreds, the writer Walter Scott used red-handed in his stories, and it spread everywhere.",
          "happy", act="scott", chip="1800s: WALTER SCOTT'S STORIES"),
        K("Today we say it about anyone caught in the act, even with no blood at all. Just paint.", "sly",
          chip="NOW: CAUGHT IN THE ACT"),
        B("Kiki, I'd like to report that I am innocent. It's paint.", "panic", act="innocent", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you're caught red-handed, you're caught in the middle of doing something wrong.", "wise", act="idiom",
          idiom=("caught red-handed", "caught doing something wrong")),
        A("out", 0.9),
    ]),
    dict(key="blue", set="river", music="Quirky_Dog", n=5, chapter="5. Feeling blue",
         saying="'BLUE' HAS MEANT 'SAD' FOR OVER 600 YEARS", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Blue has meant sad for more than six hundred years. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Blue is happy. The sky is blue, and the sky is happy.", "happy", act="sky", pad=0.2),
        K("In the late thirteen hundreds, English writers were already using blue to mean sad and low.", "wise",
          act="old", chip="LATE 1300s: BLUE = SAD"),
        K("By the seventeen hundreds, people who felt gloomy said they had the blue devils.", "sly",
          act="devils", chip="1700s: 'THE BLUE DEVILS'"),
        K("And later, a whole kind of sad music got its name from that: the blues.", "happy",
          act="blues", chip="AND THEN: THE BLUES"),
        K("But blue isn't only sad. If someone is true blue, they're loyal, and they'll always stick by you.", "wise",
          chip="'TRUE BLUE' = LOYAL"),
        B("Now I'm a bit blue that blue is sad.", "sad", act="mope", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you're feeling blue, you're feeling sad.", "wise", act="idiom",
          idiom=("feeling blue", "feeling sad")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="pink", set="forest", music="Monkeys_Spinning_Monkeys", n=6, chapter="6. In the pink",
         saying="THE FLOWER CALLED A PINK IS NAMED AFTER THE COLOUR", verdict="MYTH",
         board="The pink flower is named after the colour", beats=[
        A("in", 0.8),
        K("Saying number six. There's a flower called a pink. It's named after the colour pink. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! It's pink, so they called it a pink. Easy.", "excited", act="sniff", pad=0.2),
        K("It's the other way round. Look at the edges of its petals. They're frilly and zigzagged.", "wise",
          act="flower", chip="ZIGZAG PETALS"),
        K("That zigzag cut was called pinking. Dressmakers still use pinking shears to cut cloth like that.", "wise",
          act="shears", chip="PINKING SHEARS"),
        K("The flower was named first. The colour got its name from the flower, only about three hundred years ago.",
          "happy", act="colour", chip="FLOWER FIRST, COLOUR LATER"),
        K("Pinks are sweet-smelling garden flowers, and gardeners have grown them for hundreds of years.", "wise",
          chip="A VERY OLD GARDEN FLOWER"),
        B("So the colour pink is named after a haircut. A flower haircut.", "happy", act="zig", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're in the pink, you're in very good health.", "wise", act="idiom",
          idiom=("in the pink", "in very good health")),
        A("out", 0.9),
    ]),
    dict(key="orange", set="kitchen", music="Fluffing_a_Duck", n=7, chapter="7. Orange",
         saying="THE FRUIT CAME BEFORE THE COLOUR", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. In English, orange the fruit got its name before orange the colour. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! The colour came first. Then someone said, that fruit is very orange.", "happy", act="hold", pad=0.2),
        K("A thousand years ago, English had no word for orange at all. People said yellow-red.", "wise",
          act="yellowred", chip="OLD ENGLISH: 'YELLOW-RED'"),
        K("Then oranges arrived from far away, and in the thirteen hundreds the fruit brought its name with it.",
          "wise", act="fruit", chip="1300s: THE FRUIT ARRIVES"),
        K("Only about two hundred years later did people start calling the colour orange, after the fruit.", "happy",
          act="colourname", chip="1500s: THE COLOUR GETS ITS NAME"),
        K("And it's not just English. In Spanish and French, the colour is named after the fruit too.", "wise",
          chip="SPANISH AND FRENCH TOO"),
        B("So before that, a carrot was yellow-red. And I'm a light brown-yellow-red.", "happy", act="carrot", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you compare apples and oranges, you compare two things that are too different to compare.", "wise",
          act="idiom", idiom=("apples and oranges", "too different to compare")),
        A("out", 0.9),
    ]),
    dict(key="blackbox", set="tundra", music="Life_of_Riley", n=8, chapter="8. The black box",
         saying="A PLANE'S 'BLACK BOX' IS BLACK", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight. A plane's black box, the flight recorder, is black. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! It says so in the name. Black box.", "excited", act="boxpose", pad=0.2),
        K("A flight recorder keeps track of what the plane and the pilots did, so experts can learn from any accident.",
          "wise", act="record", chip="IT RECORDS THE FLIGHT"),
        K("Big planes carry two of them. One records the voices in the cockpit, and one records speed, height and controls.",
          "wise", chip="TWO: VOICES AND FLIGHT DATA"),
        K("But it isn't black. It's painted bright orange, with shiny strips, so searchers can spot it easily.", "happy",
          act="orangebox", chip="REALLY: BRIGHT ORANGE"),
        K("If it lands in the sea, a little beacon on it pings under water, so divers can find it.", "wise",
          act="beacon", chip="AN UNDERWATER BEACON"),
        B("I'm painting my box orange too, so I can find my snacks.", "happy", act="snackbox", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So a black box is something that works, but you can't see how it works inside.", "wise", act="idiom",
          idiom=("a black box", "it works, but you can't see how")),
        A("out", 0.9),
    ]),
    dict(key="paint", set="day", music="Carefree", n=9, chapter="9. Paint the town red",
         saying="'PAINT THE TOWN RED' COMES FROM A LORD WHO PAINTED A TOWN", verdict="MOSTLY_MYTH",
         board="'Paint the town red' came from a lord's 1837 spree", beats=[
        A("in", 0.8),
        K("And saying number nine. Paint the town red comes from a lord who really painted a town red. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm doing it right now. Well, the fence.", "excited", act="paintred", pad=0.2),
        K("In eighteen thirty seven, a wild English lord and his friends really did paint a toll gate and doors red, in a town called Melton Mowbray.",
          "wise", act="lord", chip="1837: A LORD'S RED PAINT SPREE"),
        K("But the saying doesn't show up in print until about fifty years later, and in America, not England.", "sly",
          act="print", chip="THE SAYING: 1880s, IN AMERICA"),
        K("Nobody has found anything that joins the two. It's a good story, but probably not the real origin.", "wise",
          chip="A GOOD STORY. PROBABLY NOT THE ORIGIN"),
        B("Then I'll paint the town red properly. Starting with this fence.", "happy", act="stroke", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you paint the town red, you go out and celebrate in a big, noisy way.", "wise", act="idiom",
          idiom=("paint the town red", "go out and celebrate")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's four true, one mostly myth, and four myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got three of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I've finished the fence. And I've proved something.", "happy", act="decide"),
        K("That envy can't turn you green?", "happy", pad=0.1),
        B("That I can turn green. Look at me. Completely green!", "excited", act="green", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "brush": [("swish", 0.2 + 0.4 * i, None) for i in range(3)],
    "splat": [("plop", 0.3, None)], "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)],
    "title": [("ding", 0.1, None)], "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)],
    "stamp": [("stamp", 0.0, 0.6)], "mirror": [("sparkle", 0.2, 0.5)], "greek": [("ding", 0.3, None)],
    "bard": [("ding", 0.3, None)], "blush": [("sparkle", 0.3, 0.5)], "dab": [("plop", 0.3, None)],
    "hide": [("whoosh", 0.2, 0.3)], "cones": [("ding", 0.3, None)], "move": [("whoosh", 0.4, 0.35)],
    "unhide": [("sparkle", 0.2, 0.5)], "look": [("boing", 0.2, 0.4)], "calendar": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "second": [("ding", 0.4, None)], "krakatoa": [("dundun", 0.2, None)], "paintmoon": [("swish", 0.3, None)],
    "paws": [("boing", 0.2, 0.4)], "law": [("dundun", 0.2, None)], "scott": [("ding", 0.3, None)],
    "innocent": [("boing", 0.2, 0.4)], "sky": [("sparkle", 0.2, 0.5)], "old": [("ding", 0.3, None)],
    "devils": [("dundun", 0.2, None)], "blues": [("sparkle", 0.3, 0.5)], "mope": [("boing", 0.3, 0.4)],
    "sniff": [("sparkle", 0.2, 0.5)], "flower": [("ding", 0.3, None)], "shears": [("swish", 0.3 + 0.25 * i, None) for i in range(3)],
    "colour": [("ding", 0.3, None)], "zig": [("boing", 0.2, 0.4)], "hold": [("boing", 0.2, 0.4)],
    "yellowred": [("ding", 0.3, None)], "fruit": [("whoosh", 0.3, 0.35)], "colourname": [("ding", 0.3, None)],
    "carrot": [("plop", 0.3, None)], "boxpose": [("boing", 0.2, 0.4)], "record": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "orangebox": [("sparkle", 0.3, 0.5)], "beacon": [("tick", 0.3 + 0.6 * i, None) for i in range(3)],
    "snackbox": [("swish", 0.3, None)], "paintred": [("swish", 0.2 + 0.4 * i, None) for i in range(2)],
    "lord": [("plop", 0.3, None)], "print": [("ding", 0.3, None)], "stroke": [("swish", 0.3, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "decide": [("sparkle", 0.2, 0.5)],
    "green": [("plop", 0.3, None), ("boing", 0.8, 0.5)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props (world space unless noted)
def splat(c, x, y, r, col, a=1.0, seed=1):
    rnd = random.Random(seed)
    n = 14
    for i in range(n + 1):
        ang = 2 * math.pi * i / n; rr = r * (0.75 + 0.45 * rnd.random())
        (c.move_to if i == 0 else c.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    c.close_path(); c.set_source_rgba(*col, a); c.fill()
    for k in range(4):
        ang = rnd.random() * 2 * math.pi; d = r * (1.3 + 0.5 * rnd.random())
        c.arc(x + d * math.cos(ang), y + d * math.sin(ang), r * 0.16, 0, 2 * math.pi); c.fill()

def brush(c, x, y, s=1.0, a=1.0, col=GREEN, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -8, -120, 16, 110, 8); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    rrect(c, -18, -14, 36, 22, 4); c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.move_to(-18, 8); c.line_to(-16, 46); c.curve_to(-6, 56, 6, 56, 16, 46); c.line_to(18, 8); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.restore()

def bucket(c, x, y, s=1.0, a=1.0, col=GREEN):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -100); c.line_to(60, -100); c.line_to(50, 0); c.line_to(-50, 0); c.close_path()
    c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, 0, -100, 60, 14); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.move_to(-58, -98); c.curve_to(-58, -180, 58, -180, 58, -98); c.set_line_width(4); c.stroke()
    c.restore()

def fence(c, x0, x1, y, a=1.0, painted=1.0, cols=PAINTS):
    """A garden fence; painted 0..1 fills planks from the left with colours."""
    n = int((x1 - x0) / 70)
    for i in range(n):
        x = x0 + i * 70
        col = cols[i % len(cols)] if i < painted * n else (0.92, 0.88, 0.78)
        c.move_to(x, y); c.line_to(x, y - 230); c.line_to(x + 28, y - 260); c.line_to(x + 56, y - 230); c.line_to(x + 56, y); c.close_path()
        c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for yy in (y - 70, y - 180):
        rrect(c, x0 - 10, yy, (x1 - x0) + 10, 22, 6); c.set_source_rgba(0.80, 0.72, 0.58, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def bull(c, x, y, s=1.0, a=1.0, T=0.0, run=0.0):
    """Side view, facing left; (x, y) = ground under the middle."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 14 * math.sin(T * 10) * run
    for k, lx in enumerate((-90, -50, 60, 100)):
        c.move_to(lx, -70); c.line_to(lx + (sw if k % 2 else -sw), 0); c.set_source_rgba(0.20, 0.14, 0.10, a); c.set_line_width(18); c.stroke()
    ell(c, 0, -120, 150, 70); c.set_source_rgba(0.30, 0.20, 0.14, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, -160, -140, 55, 48); c.set_source_rgba(0.30, 0.20, 0.14, a); c.fill_preserve(); c.stroke()
    for sgn in (-1, 1):
        c.move_to(-150 + 20 * sgn, -180); c.curve_to(-140 + 50 * sgn, -210, -120 + 40 * sgn, -240, -130 + 60 * sgn, -250)
        c.set_source_rgba(0.95, 0.92, 0.85, a); c.set_line_width(10); c.stroke()
    c.arc(-180, -150, 7, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.arc(-182, -150, 3.5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    ell(c, -205, -120, 22, 16); c.set_source_rgba(0.55, 0.40, 0.35, a); c.fill()
    c.move_to(150, -140); c.curve_to(190, -120, 190, -80, 200, -60); c.set_source_rgba(0.30, 0.20, 0.14, a); c.set_line_width(6); c.stroke()
    c.restore()

def cape(c, x, y, s=1.0, a=1.0, col=RED, wave=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-80, 0); c.line_to(80, 0)
    c.curve_to(90 + 20 * wave, 60, 60 - 20 * wave, 120, 80, 170)
    c.curve_to(20, 160 + 10 * wave, -20, 180, -80, 170); c.curve_to(-90, 120, -70 + 15 * wave, 60, -80, 0); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(-90, 0); c.line_to(90, 0); c.set_source_rgba(*WOOD, a); c.set_line_width(8); c.stroke()
    c.restore()

def moon(c, x, y, r, a=1.0, col=(0.95, 0.95, 0.88)):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(2, r * 0.06)); c.stroke()
    for (dx, dy, rr) in ((-0.3, -0.2, 0.18), (0.25, 0.1, 0.14), (-0.05, 0.4, 0.1)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.12 * a); c.fill()

def handprint(c, x, y, s=1.0, a=1.0, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 34, 30); c.set_source_rgba(*col, a); c.fill()
    for k in range(4):
        ang = -2.2 + k * 0.45
        ell(c, 48 * math.cos(ang), 48 * math.sin(ang) - 6, 11, 13); c.fill()
    c.restore()

def pink_flower(c, x, y, s=1.0, a=1.0, col=PINK):
    """A dianthus: zigzag-edged petals."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 20); c.line_to(0, 140); c.set_source_rgba(*GREEN, a); c.set_line_width(8); c.stroke()
    for k in range(5):
        c.save(); c.rotate(k * 2 * math.pi / 5)
        c.move_to(0, 0); c.line_to(-26, -50)
        for j in range(7):
            c.line_to(-26 + 52 * (j + 0.5) / 7, -62 - (8 if j % 2 == 0 else 0)); c.line_to(-26 + 52 * (j + 1) / 7, -54)
        c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        c.restore()
    c.arc(0, 0, 12, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.20, 0.40, a); c.fill()
    c.restore()

def orange_fruit(c, x, y, r=40, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*ORANGE, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    ell(c, x + r * 0.35, y - r * 0.9, r * 0.35, r * 0.15); c.set_source_rgba(*GREEN, a); c.fill()

def flight_recorder(c, x, y, s=1.0, a=1.0, col=ORANGE):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -60, 180, 120, 14); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for yy in (-40, 28):
        c.rectangle(-90, yy, 180, 12); c.set_source_rgba(0.92, 0.92, 0.95, a); c.fill()
    rrect(c, 90, -30, 40, 60, 10); c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()

def tollgate(c, x, y, s=1.0, a=1.0, col=(0.92, 0.88, 0.78)):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-130, 130):
        rrect(c, px - 14, -200, 28, 200, 6); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in range(5):
        c.rectangle(-116, -170 + k * 32, 232, 14); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.move_to(-116, -170); c.line_to(116, -42); c.set_source_rgba(*WOOD, a); c.set_line_width(12); c.stroke()
    c.restore()

def during(s, act):
    b = B_(s, act)
    return b["t0"] <= s.t < b["t1"]

def bounce(s, act, h=50, d=0.5):
    b = B_(s, act)
    return -h * math.sin(math.pi * prog(s.t, b["t0"], b["t0"] + d)) if b["t0"] <= s.t < b["t0"] + d else 0.0

def pop(s, act, d=0.5):
    b = B_(s, act)
    return back(prog(s.t, b["t0"], b["t0"] + d)) if s.t >= b["t0"] else 0.0

def paint_spots(c, x, bob, cols, a=1.0, n=4, seed=3):
    """Paint splashes on Bruno (world space, follows his bob)."""
    rnd = random.Random(seed)
    for k in range(n):
        splat(c, x + rnd.uniform(-60, 70), GY - rnd.uniform(60, 300) + bob, rnd.uniform(10, 18), cols[k % len(cols)], a, seed=seed + k)

def bruno_brush(c, s, bob, col=GREEN, x=BX, a=1.0, ang=-0.4):
    brush(c, x + 130, GY - 200 + bob, 0.9, a=a, col=col, ang=ang)

def overlay_box(c, a, tag, tagcol=None):
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag=tag, tagcol=tagcol)
    return x0, y0, w, h

# ---------- intro (day)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    br, sp = B_(s, "brush"), B_(s, "splat")
    bob = dog_bob(s, mouth(s, "bruno"))
    fence(c, BX + 150, BX + 640, GY - 10, painted=0.2 + 0.5 * ease(prog(t, br["t0"], sp["t1"])))
    bucket(c, BX + 260, GY + 10, 0.8, col=GREEN)
    brushing = br["t0"] <= t < br["t1"]
    bruno(c, s, BX, look=(1, 0) if brushing else (-1, 0), pose="point" if brushing else None, jump=bounce(s, "splat"))
    bruno_brush(c, s, bob, ang=-0.4 + (0.5 * math.sin(T * 8) if brushing else 0))
    if t >= sp["t0"]:
        q = ease(prog(t, sp["t0"] + 0.2, sp["t0"] + 0.5))
        paint_spots(c, BX, bob, [GREEN, RED, BLUE], a=q, n=3)
    kiki(c, s, KX, look=(1, 0))

def montage_colour(c, who, T):
    if who == "green":
        splat(c, W / 2, 700, 150, GREEN, seed=2); big_text(c, "?", W / 2, 760, 200, fill=(1, 1, 1))
    elif who == "bull":
        bull(c, W / 2 + 160, 900, 1.4, T=T, run=1.0); cape(c, W / 2 - 360, 560, 1.4, wave=math.sin(T * 4))
    elif who == "moon":
        moon(c, W / 2, 680, 180, col=(0.55, 0.70, 1.0))
    elif who == "hand":
        handprint(c, W / 2, 700, 2.6)
    elif who == "pink":
        pink_flower(c, W / 2, 640, 2.2)
    else:
        flight_recorder(c, W / 2, 700, 2.0)

# ---------- 1 green with envy (room)
def w_green(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_green(c, s)

def _w_green(c, s):
    t = s.t; T = s.T
    mi, db = B_(s, "mirror"), B_(s, "dab")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="chin" if mi["t0"] <= t < mi["t1"] + 0.4 else None)
    if t >= db["t0"]:
        q = ease(prog(t, db["t0"] + 0.3, db["t0"] + 0.6))
        splat(c, BX - 30, GY - 300 + bob, 22 * q + 0.1, GREEN, seed=5)
    bruno_brush(c, s, bob, GREEN, ang=-0.4 - (0.8 if db["t0"] <= t < db["t0"] + 0.6 else 0))
    kiki(c, s, KX, look=(1, 0))

def face(c, x, y, r, col, a=1.0, mood="calm"):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for sgn in (-1, 1):
        c.arc(x + sgn * r * 0.35, y - r * 0.15, r * 0.09, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    if mood == "blush":
        for sgn in (-1, 1):
            ell(c, x + sgn * r * 0.5, y + r * 0.15, r * 0.18, r * 0.1); c.set_source_rgba(0.95, 0.35, 0.40, 0.8 * a); c.fill()
    c.move_to(x - r * 0.3, y + r * 0.35); c.curve_to(x - r * 0.1, y + (r * 0.5 if mood == "blush" else r * 0.25),
                                                   x + r * 0.1, y + (r * 0.5 if mood == "blush" else r * 0.25), x + r * 0.3, y + r * 0.35)
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()

def green_overlay(c, s):
    t = s.t
    gk, bd, bl = B_(s, "greek"), B_(s, "bard"), B_(s, "blush")
    if not (gk["t0"] <= t < bl["t1"] + 1.0): return
    a = win(s, "greek", "blush", e1=1.0)
    x0, y0, w, h = overlay_box(c, a, "WHERE 'GREEN' CAME FROM", GREEN)
    if t < bl["t0"]:
        q1 = ease(prog(t, gk["t0"] + 0.3, gk["t0"] + 0.8))
        rrect(c, x0 + 40, y0 + 70, w - 80, 150, 20); c.set_source_rgba(*PAPER, a * q1); c.fill_preserve()
        c.set_source_rgba(*INK, a * q1); c.set_line_width(3); c.stroke()
        label(c, "SAPPHO, ABOUT 600 BC", x0 + w / 2, y0 + 125, 30, a=a * q1)
        label(c, "'GREENER THAN GRASS'", x0 + w / 2, y0 + 185, 44, a=a * q1, col=GREEN)
        if t >= bd["t0"]:
            q2 = ease(prog(t, bd["t0"] + 0.3, bd["t0"] + 0.8))
            rrect(c, x0 + 40, y0 + 250, w - 80, 150, 20); c.set_source_rgba(*PAPER, a * q2); c.fill_preserve()
            c.set_source_rgba(*INK, a * q2); c.set_line_width(3); c.stroke()
            label(c, "SHAKESPEARE, ABOUT 1604", x0 + w / 2, y0 + 305, 30, a=a * q2)
            label(c, "'THE GREEN-EYED MONSTER'", x0 + w / 2, y0 + 365, 40, a=a * q2, col=GREEN)
    else:
        q = ease(prog(t, bl["t0"] + 0.2, bl["t0"] + 0.7))
        for k, (col, mood, txt, tc) in enumerate([((0.98, 0.80, 0.70), "blush", "BLUSH: RED", RED),
                                                  ((0.93, 0.92, 0.90), "calm", "FEAR: PALE", GREY),
                                                  ((0.55, 0.85, 0.50), "calm", "ENVY: NEVER", GREEN)]):
            fx = x0 + 120 + 210 * k
            face(c, fx, y0 + 200, 70, col, a=a * q, mood=mood)
            label(c, txt, fx, y0 + 330, 30, a=a * q, col=tc)
            if k == 2:
                c.move_to(fx - 80, y0 + 120); c.line_to(fx + 80, y0 + 280); c.set_source_rgba(*RED, a * q); c.set_line_width(10); c.stroke()

# ---------- 2 red rag to a bull (meadow)
def w_bull(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_bull(c, s)

def _w_bull(c, s):
    t = s.t
    hd, uh = B_(s, "hide"), B_(s, "unhide")
    bob = dog_bob(s, mouth(s, "bruno"))
    hiding = hd["t0"] + 0.4 <= t < uh["t0"] + 0.4
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if hd["t0"] <= t < hd["t1"] else None, mood="panic" if hd["t0"] <= t < hd["t1"] else None)
    if not hiding:
        bucket(c, BX + 170, GY + 10, 0.7, col=RED)
    else:
        bucket(c, BX + 170, GY + 10, 0.7, col=RED, a=0.0)
    kiki(c, s, KX, look=(1, 0))

def cone_row(c, x, y, cols, a):
    for k, col in enumerate(cols):
        c.move_to(x + 80 * k, y + 70); c.line_to(x + 80 * k + 32, y - 60); c.line_to(x + 80 * k + 64, y + 70); c.close_path()
        c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def bull_overlay(c, s):
    t = s.t; T = s.T
    co, mv = B_(s, "cones"), B_(s, "move")
    if not (co["t0"] <= t < mv["t1"] + 4.0): return
    a = win(s, "cones", "move", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "CAN A BULL SEE RED?", RED)
    if t < mv["t0"]:
        q = ease(prog(t, co["t0"] + 0.3, co["t0"] + 0.8))
        label(c, "YOU", x0 + 170, y0 + 110, 44, a=a * q)
        cone_row(c, x0 + 58, y0 + 200, [RED, GREEN, BLUE], a * q)
        q2 = ease(prog(t, co["t1"], co["t1"] + 0.6))
        label(c, "A BULL", x0 + 490, y0 + 110, 44, a=a * q2)
        cone_row(c, x0 + 418, y0 + 200, [(0.85, 0.80, 0.30), BLUE], a * q2)
        cape(c, x0 + 170, y0 + 300, 0.5, a=a * q2, col=RED)
        cape(c, x0 + 490, y0 + 300, 0.5, a=a * q2, col=(0.50, 0.48, 0.42))
    else:
        c.save(); rrect(c, x0, y0, w, h, 30); c.clip()
        q = ease(prog(t, mv["t0"] + 0.3, mv["t0"] + 2.5))
        wav = math.sin(T * 5)
        for k, col in enumerate([RED, BLUE, (0.95, 0.95, 0.90)]):
            cape(c, x0 + 140 + 190 * k, y0 + 110, 0.5, a=a, col=col, wave=wav if k == 1 else 0.2 * wav)
        bull(c, lerp(x0 + 760, x0 + 440, q), y0 + 420, 0.6, a=a, T=T, run=1.0)
        c.restore()
        label(c, "IT CHARGES THE ONE THAT MOVES", x0 + w / 2, y0 + 250, 32, a=a)

# ---------- 3 blue moon (dusk)
def w_bluemoon(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_bluemoon(c, s)

def _w_bluemoon(c, s):
    t = s.t; T = s.T
    lk, pm = B_(s, "look"), B_(s, "paintmoon")
    bob = dog_bob(s, mouth(s, "bruno"))
    fence(c, BX + 150, BX + 640, GY - 10, painted=1.0, cols=[NAVY])
    if t >= pm["t0"]:
        q = ease(prog(t, pm["t0"] + 0.3, pm["t0"] + 1.0))
        moon(c, BX + 400, GY - 150, 80 * q + 0.1, col=(0.55, 0.70, 1.0))
    bruno(c, s, BX, look=(0, -1) if lk["t0"] <= t < lk["t1"] else (-1, 0), pose="point" if lk["t0"] <= t < lk["t1"] else None)
    bruno_brush(c, s, bob, BLUE)
    kiki(c, s, KX, look=(1, 0))

def bluemoon_overlay(c, s):
    t = s.t
    ca, se, kr = B_(s, "calendar"), B_(s, "second"), B_(s, "krakatoa")
    if not (ca["t0"] <= t < kr["t1"] + 0.6): return
    a = win(s, "calendar", "krakatoa", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "BLUE MOONS", BLUE)
    if t < kr["t0"]:
        for d in range(31):                                   # one month, 31 days
            r, col_ = divmod(d, 7)
            x = x0 + 90 + col_ * 80; y = y0 + 100 + r * 56
            rrect(c, x - 32, y - 26, 64, 52, 8); c.set_source_rgba(*PAPER, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(2); c.stroke()
            if d == 0 and t >= ca["t0"] + 0.6:
                moon(c, x, y, 20)
            if d == 29 and t >= se["t0"] + 0.4:
                q = ease(prog(t, se["t0"] + 0.4, se["t0"] + 0.9))
                moon(c, x, y, 20 * q + 0.1, col=(0.55, 0.70, 1.0))
        if t >= se["t0"] + 0.8:
            label(c, "DAY 1 AND DAY 30", x0 + w / 2, y0 + h - 20, 32, a=a, col=BLUE)
    else:
        q = ease(prog(t, kr["t0"] + 0.2, kr["t0"] + 1.2))
        c.move_to(x0 + 60, y0 + 400); c.line_to(x0 + 200, y0 + 220); c.line_to(x0 + 260, y0 + 220); c.line_to(x0 + 400, y0 + 400); c.close_path()
        c.set_source_rgba(0.40, 0.32, 0.28, a); c.fill()
        for k in range(8):                                    # ash cloud
            c.arc(x0 + 230 + 50 * k * q, y0 + 200 - 25 * k * q, 30 + 6 * k, 0, 2 * math.pi)
            c.set_source_rgba(0.55, 0.55, 0.60, 0.7 * a * q); c.fill()
        moon(c, x0 + 530, y0 + 150, 60, a=a, col=(lerp(0.95, 0.55, q), lerp(0.95, 0.72, q), lerp(0.88, 1.0, q)))
        label(c, "KRAKATOA, 1883", x0 + 530, y0 + 270, 32, a=a)

# ---------- 4 red-handed (town)
def w_redhanded(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_redhanded(c, s)

def _w_redhanded(c, s):
    t = s.t
    pw, inn = B_(s, "paws"), B_(s, "innocent")
    bob = dog_bob(s, mouth(s, "bruno"))
    up = pw["t0"] <= t < pw["t1"] or inn["t0"] <= t < inn["t1"]
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if up else None, mood="panic" if inn["t0"] <= t < inn["t1"] else None)
    if t >= pw["t0"]:
        for sgn in (-1, 1):
            handprint(c, BX + 115 * sgn, GY - (330 if up else 150) + bob, 0.45, a=0.9)
    kiki(c, s, KX, look=(1, 0))

def redhanded_overlay(c, s):
    t = s.t
    lw, sc_ = B_(s, "law"), B_(s, "scott")
    if not (lw["t0"] <= t < sc_["t1"] + 0.6): return
    a = win(s, "law", "scott", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "OLD SCOTTISH LAW", RED)
    q = ease(prog(t, lw["t0"] + 0.3, lw["t0"] + 0.9))
    rrect(c, x0 + 60, y0 + 70, 300, 320, 16); c.set_source_rgba(*PAPER, a * q); c.fill_preserve()
    c.set_source_rgba(*INK, a * q); c.set_line_width(3); c.stroke()
    for k in range(7):
        c.move_to(x0 + 90, y0 + 120 + 36 * k); c.line_to(x0 + 330 - 30 * (k % 3), y0 + 120 + 36 * k)
        c.set_source_rgba(*INK, 0.35 * a * q); c.set_line_width(4); c.stroke()
    handprint(c, x0 + 210, y0 + 290, 0.9, a=a * q)
    label(c, "1400s", x0 + 210, y0 + 425, 30, a=a * q)
    label(c, "'WITH RED HAND'", x0 + 500, y0 + 200, 36, a=a * q, col=RED)
    if t >= sc_["t0"]:
        q2 = ease(prog(t, sc_["t0"] + 0.3, sc_["t0"] + 0.8))
        label(c, "1800s:", x0 + 500, y0 + 290, 32, a=a * q2)
        label(c, "WALTER SCOTT", x0 + 500, y0 + 335, 36, a=a * q2, col=NAVY)

# ---------- 5 feeling blue (river)
def w_blue(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_blue(c, s)

def _w_blue(c, s):
    t = s.t; T = s.T
    sk, mp = B_(s, "sky"), B_(s, "mope")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(0, -1) if sk["t0"] <= t < sk["t1"] else (-1, 0), pose="present" if sk["t0"] <= t < sk["t1"] else None,
          mood="sad" if mp["t0"] <= t < mp["t1"] + 0.6 else None)
    if mp["t0"] <= t < mp["t1"] + 0.6:                      # a little blue rain cloud over Bruno
        q = ease(prog(t, mp["t0"], mp["t0"] + 0.4))
        for k in range(3):
            c.arc(BX - 50 + 50 * k, GY - 480 + bob, 40, 0, 2 * math.pi); c.set_source_rgba(*BLUE, 0.85 * q); c.fill()
        for k in range(5):
            z = ((t - mp["t0"]) * 1.4 + k / 5) % 1
            c.move_to(BX - 70 + 35 * k, GY - 440 + bob + 120 * z); c.line_to(BX - 74 + 35 * k, GY - 420 + bob + 120 * z)
            c.set_source_rgba(*BLUE, q * (1 - z)); c.set_line_width(5); c.stroke()
    bruno_brush(c, s, bob, BLUE)
    kiki(c, s, KX, look=(1, 0))

def blue_overlay(c, s):
    t = s.t
    od, dv, bs = B_(s, "old"), B_(s, "devils"), B_(s, "blues")
    if not (od["t0"] <= t < bs["t1"] + 0.6): return
    a = win(s, "old", "blues", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "BLUE = SAD", BLUE)
    c.move_to(x0 + 60, y0 + 250); c.line_to(x0 + w - 60, y0 + 250); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k, (act, yr, txt) in enumerate([("old", "1300s", "BLUE = SAD"), ("devils", "1700s", "THE BLUE DEVILS"), ("blues", "LATER", "THE BLUES")]):
        b = B_(s, act)
        if t < b["t0"]: continue
        q = ease(prog(t, b["t0"] + 0.2, b["t0"] + 0.7))
        x = x0 + 130 + 200 * k
        c.arc(x, y0 + 250, 16, 0, 2 * math.pi); c.set_source_rgba(*BLUE, a * q); c.fill()
        label(c, yr, x, y0 + 200, 38, a=a * q)
        label(c, txt, x, y0 + 310, 26, a=a * q, col=BLUE)
        if act == "blues":                                   # three notes
            for j in range(3):
                nx, ny = x - 40 + 40 * j, y0 + 380 - 12 * j
                ell(c, nx, ny, 12, 9); c.set_source_rgba(*INK, a * q); c.fill()
                c.move_to(nx + 11, ny); c.line_to(nx + 11, ny - 45); c.set_line_width(3); c.stroke()

# ---------- 6 in the pink (forest)
def w_pink(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_pink(c, s)

def _w_pink(c, s):
    t = s.t
    sn, zg = B_(s, "sniff"), B_(s, "zig")
    bob = dog_bob(s, mouth(s, "bruno"))
    pink_flower(c, BX + 200, GY - 140, 0.9)
    bruno(c, s, BX, look=(1, 0.3) if sn["t0"] <= t < sn["t1"] else (-1, 0), jump=bounce(s, "zig"))
    kiki(c, s, KX, look=(1, 0))

def pink_overlay(c, s):
    t = s.t
    fl, sh, co = B_(s, "flower"), B_(s, "shears"), B_(s, "colour")
    if not (fl["t0"] <= t < co["t1"] + 0.6): return
    a = win(s, "flower", "colour", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "WHICH CAME FIRST?", PINK)
    q = ease(prog(t, fl["t0"] + 0.3, fl["t0"] + 0.8))
    pink_flower(c, x0 + 170, y0 + 200, 1.3, a=a * q)
    label(c, "THE FLOWER", x0 + 170, y0 + 400, 32, a=a * q)
    if t >= sh["t0"]:
        q2 = ease(prog(t, sh["t0"] + 0.3, sh["t0"] + 1.4))
        c.move_to(x0 + 360, y0 + 170)                       # a zigzag cut line
        n = int(12 * q2)
        for j in range(n):
            c.line_to(x0 + 360 + 20 * (j + 0.5), y0 + 150); c.line_to(x0 + 360 + 20 * (j + 1), y0 + 170)
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "'PINKING'", x0 + 480, y0 + 230, 36, a=a * q2)
    if t >= co["t0"]:
        q3 = ease(prog(t, co["t0"] + 0.3, co["t0"] + 0.8))
        rrect(c, x0 + 380, y0 + 280, 200, 80, 14); c.set_source_rgba(*PINK, a * q3); c.fill_preserve()
        c.set_source_rgba(*INK, a * q3); c.set_line_width(3); c.stroke()
        label(c, "THE COLOUR: LATER", x0 + 480, y0 + 400, 30, a=a * q3)

# ---------- 7 orange (kitchen)
def w_orange(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_orange(c, s)

def _w_orange(c, s):
    t = s.t
    hd, ca = B_(s, "hold"), B_(s, "carrot")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if hd["t0"] <= t < hd["t1"] + 0.4 else None)
    if hd["t0"] <= t < ca["t0"]:
        orange_fruit(c, BX + 130, GY - 230 + bob, 34 * pop(s, "hold") + 0.1)
    if t >= ca["t0"]:
        BS.carrot(c, BX + 120, GY - 230 + bob, 0.8 * pop(s, "carrot") + 0.01, rot=-0.6)
    kiki(c, s, KX, look=(1, 0))

def orange_overlay(c, s):
    t = s.t
    yr, fr, cn = B_(s, "yellowred"), B_(s, "fruit"), B_(s, "colourname")
    if not (yr["t0"] <= t < cn["t1"] + 0.6): return
    a = win(s, "yellowred", "colourname", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "THE WORD 'ORANGE'", ORANGE)
    rows = [("yellowred", "1,000 YEARS AGO", "'YELLOW-RED'"), ("fruit", "1300s", "THE FRUIT: ORANGE"), ("colourname", "1500s", "THE COLOUR: ORANGE")]
    for k, (act, when, txt) in enumerate(rows):
        b = B_(s, act)
        if t < b["t0"]: continue
        q = ease(prog(t, b["t0"] + 0.2, b["t0"] + 0.7))
        y = y0 + 110 + 115 * k
        if k == 0:
            rrect(c, x0 + 50, y - 40, 70, 70, 14); c.set_source_rgba(1.0, 0.70, 0.20, a * q); c.fill()
        elif k == 1:
            orange_fruit(c, x0 + 85, y - 5, 34, a=a * q)
        else:
            rrect(c, x0 + 50, y - 40, 70, 70, 14); c.set_source_rgba(*ORANGE, a * q); c.fill()
        label(c, when, x0 + 230, y + 8, 36, a=a * q)
        label(c, txt, x0 + 470, y + 8, 36, a=a * q, col=ORANGE if k else INK)

# ---------- 8 black box (tundra)
def w_blackbox(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_blackbox(c, s)

def _w_blackbox(c, s):
    t = s.t
    bp, sb = B_(s, "boxpose"), B_(s, "snackbox")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if bp["t0"] <= t < bp["t1"] + 0.4 else None)
    if bp["t0"] <= t:
        col = (0.12, 0.12, 0.14) if t < sb["t0"] + 0.6 else ORANGE
        rrect(c, BX + 150, GY - 110, 150, 100, 12); c.set_source_rgba(*col, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    bruno_brush(c, s, bob, ORANGE)
    kiki(c, s, KX, look=(1, 0))

def blackbox_overlay(c, s):
    t = s.t; T = s.T
    rc, ob, bc = B_(s, "record"), B_(s, "orangebox"), B_(s, "beacon")
    if not (rc["t0"] <= t < bc["t1"] + 0.6): return
    a = win(s, "record", "beacon", e1=0.6)
    x0, y0, w, h = overlay_box(c, a, "THE FLIGHT RECORDER", ORANGE)
    q = ease(prog(t, rc["t0"] + 0.3, rc["t0"] + 0.8))
    col = (0.12, 0.12, 0.14)
    if t >= ob["t0"]:
        k = ease(prog(t, ob["t0"] + 0.3, ob["t0"] + 1.0))
        col = (lerp(0.12, ORANGE[0], k), lerp(0.12, ORANGE[1], k), lerp(0.14, ORANGE[2], k))
    flight_recorder(c, x0 + 260, y0 + 220, 1.4, a=a * q, col=col)
    label(c, "BLACK?" if t < ob["t0"] + 0.6 else "BRIGHT ORANGE", x0 + 260, y0 + 380, 40, a=a * q, col=INK if t < ob["t0"] + 0.6 else ORANGE)
    if t >= bc["t0"]:
        q3 = ease(prog(t, bc["t0"] + 0.2, bc["t0"] + 0.6))
        for j in range(3):
            r = 30 + 40 * (((t - bc["t0"]) * 0.8 + j / 3) % 1)
            c.arc(x0 + 520, y0 + 220, r, -0.8, 0.8); c.set_source_rgba(*BLUE, a * q3 * (1 - (r - 30) / 40)); c.set_line_width(5); c.stroke()
        label(c, "PING", x0 + 540, y0 + 320, 34, a=a * q3, col=BLUE)

# ---------- 9 paint the town red (day)
def w_paint(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_paint(c, s)

def _w_paint(c, s):
    t = s.t; T = s.T
    pr, st = B_(s, "paintred"), B_(s, "stroke")
    bob = dog_bob(s, mouth(s, "bruno"))
    fence(c, BX + 150, BX + 640, GY - 10, painted=0.3 + 0.7 * ease(prog(t, pr["t0"], st["t1"])), cols=[RED])
    brushing = pr["t0"] <= t < pr["t1"] or st["t0"] <= t < st["t1"]
    bruno(c, s, BX, look=(1, 0) if brushing else (-1, 0), pose="point" if brushing else None)
    bruno_brush(c, s, bob, RED, ang=-0.4 + (0.5 * math.sin(T * 8) if brushing else 0))
    paint_spots(c, BX, bob, [RED], a=1.0, n=2, seed=9)
    kiki(c, s, KX, look=(1, 0))

def paint_overlay(c, s):
    t = s.t
    ld, pt = B_(s, "lord"), B_(s, "print")
    if not (ld["t0"] <= t < pt["t1"] + 4.0): return
    a = win(s, "lord", "print", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "MELTON MOWBRAY, 1837", RED)
    q = ease(prog(t, ld["t0"] + 0.6, ld["t0"] + 2.0))
    col = (lerp(0.92, RED[0], q), lerp(0.88, RED[1], q), lerp(0.78, RED[2], q))
    tollgate(c, x0 + 200, y0 + 380, 1.0, a=a, col=col)
    label(c, "A TOLL GATE, PAINTED RED", x0 + 200, y0 + 420, 26, a=a)
    if t >= pt["t0"]:
        q2 = ease(prog(t, pt["t0"] + 0.3, pt["t0"] + 0.8))
        rrect(c, x0 + 380, y0 + 100, 230, 260, 14); c.set_source_rgba(*PAPER, a * q2); c.fill_preserve()
        c.set_source_rgba(*INK, a * q2); c.set_line_width(3); c.stroke()
        label(c, "1880s", x0 + 495, y0 + 170, 40, a=a * q2)
        label(c, "THE SAYING", x0 + 495, y0 + 230, 30, a=a * q2)
        label(c, "IN AMERICA", x0 + 495, y0 + 275, 30, a=a * q2, col=RED)
        label(c, "NO LINK FOUND", x0 + 495, y0 + 332, 28, a=a * q2)

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    dc, gr = B_(s, "decide"), B_(s, "green")
    bob = dog_bob(s, mouth(s, "bruno"))
    fence(c, BX + 150, BX + 640, GY - 10, painted=1.0)
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if t >= gr["t0"] + 0.4 else None, jump=bounce(s, "green", 60, 0.6))
    if t >= gr["t0"] + 0.3:                                    # covered in green paint
        q = ease(prog(t, gr["t0"] + 0.3, gr["t0"] + 0.7))
        paint_spots(c, BX, bob + bounce(s, "green", 60, 0.6), [GREEN, (0.20, 0.62, 0.28)], a=q, n=18, seed=21)
    kiki(c, s, KX, look=(1, 0), pose="both_up" if t >= gr["t0"] + 1.2 else None)

def end_card(c, s):
    """D2 end card (Feb 2027+): follow chip, then the open-loop tease of next Wednesday's film."""
    bt = B_(s, "end")
    if s.t < bt["t0"]: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.6))
    c.set_source_rgba(*INK, 0.55 * a); c.paint()
    big_text(c, "IDIOM ZOO", W / 2, 330, 130, a=a, fill=(1, 1, 1), sw=12)
    fa = ease(prog(s.t, bt["t0"] + 0.3, bt["t0"] + 0.8))
    c.select_font_face("Anton"); c.set_font_size(52); txt = "FOLLOW: A NEW FILM EVERY WEDNESDAY"; ext = c.text_extents(txt)
    rrect(c, W / 2 - ext.x_advance / 2 - 40, 400, ext.x_advance + 80, 84, 30); c.set_source_rgba(*IZ.CREST, fa); c.fill_preserve()
    c.set_source_rgba(*INK, fa); c.set_line_width(7); c.stroke()
    c.move_to(W / 2 - ext.x_advance / 2, 460); c.set_source_rgba(1, 1, 1, fa); show(c, txt)
    sub_text(c, NEXT_TEASE, W / 2, 580, 54, a=ease(prog(s.t, bt["t0"] + 1.0, bt["t0"] + 1.5)), fill=GOLD)

WORLD = {"intro": w_intro, "green": w_green, "bull": w_bull, "bluemoon": w_bluemoon, "redhanded": w_redhanded,
         "blue": w_blue, "pink": w_pink, "orange": w_orange, "blackbox": w_blackbox, "paint": w_paint, "outro": w_outro}

def colour_overlays(c, s):
    f = {"green": green_overlay, "bull": bull_overlay, "bluemoon": bluemoon_overlay, "redhanded": redhanded_overlay,
         "blue": blue_overlay, "pink": pink_overlay, "orange": orange_overlay, "blackbox": blackbox_overlay,
         "paint": paint_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno splashed with green paint, brush up, next to a half-painted fence: TURN GREEN WITH ENVY?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "day", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    fence(c, bx + 160, bx + 700, GY - 10, painted=0.6)
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="excited", look=(1, -0.2), pose="both_up")
    paint_spots(c, bx, 0, [GREEN], n=8, seed=21)
    brush(c, bx + 200, GY - 380, 1.2, col=GREEN, ang=0.5)
    c.restore()
    E.paint_layer(c, "day", "front", camx, zoom)
    big_text(c, "TURN GREEN", 500, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "WITH ENVY?!", 520, 470, 170, fill=(0.45, 0.90, 0.45), sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 COLOUR SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("GREEN WITH ENVY?", "green"), ("RED TO A BULL?", "bull"), ("A BLUE MOON?", "moon"),
             ("RED-HANDED?", "hand"), ("IN THE PINK?", "pink"), ("A BLACK BOX?", "box")]
E.MONTAGE_ART = montage_colour
E.TITLE_SUB = "Colour sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = colour_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "brush", "splat", "montage", "title", "card", "guess", "mirror", "greek", "bard", "blush", "dab",
             "stamp", "idiom", "hide", "cones", "move", "unhide", "look", "calendar", "second", "krakatoa", "paintmoon",
             "paws", "law", "scott", "innocent", "sky", "old", "devils", "blues", "mope", "follow", "sniff", "flower",
             "shears", "colour", "zig", "hold", "yellowred", "fruit", "colourname", "carrot", "boxpose", "record",
             "orangebox", "beacon", "snackbox", "paintred", "lord", "print", "stroke", "board_fill", "decide", "green", "end")
E.TEXTS = dict(
    title="Can You Really Turn Green With Envy? Colour Sayings Put to the Test 🎨",
    hook=("Can envy really turn you green? Do bulls hate red? Is a plane's black box actually black? Kiki and Bruno "
          "put nine sayings and stories about colours to the test, while Bruno paints the fence (and himself). "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: Sappho's 'greener than grass' and Shakespeare's 'green-eyed monster' (Othello), "
           "blushing and going pale, cattle colour vision and the moving cape (Britannica; MythBusters), calendar blue "
           "moons and the blue Moon after Krakatoa in 1883 (NASA), 'with red hand' in 1400s Scottish law and Walter "
           "Scott (Merriam-Webster), 'blue' meaning sad since the late 1300s (Etymonline), the pink flower and pinking "
           "(Etymonline), the fruit before the colour orange (Etymonline), orange flight recorders and their underwater "
           "beacons (NTSB), and the 1837 Melton Mowbray spree versus the 1880s American phrase 'paint the town red'."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #colours",
    tags=["idiom zoo", "colour sayings", "color idioms", "idioms", "english idioms", "learn english",
          "green with envy", "red rag to a bull", "once in a blue moon", "caught red-handed", "feeling blue",
          "in the pink", "apples and oranges", "black box", "paint the town red", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
