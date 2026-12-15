# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Mar 17 2027) - "Is a Four-Leaf Clover Really Lucky? Luck Sayings Put to the Test"
(1920x1080, 30 fps). St Patrick's Day: Bruno has collected every lucky charm he can find; Kiki tests nine sayings and
beliefs about luck. It ends with Bruno deciding the luckiest thing he has is a friend who checks the facts.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.
Checked against earlier IZ films: the rainbow "pot of gold" (Weather, Dec 23) and "the whole nine yards" (Phrase
Origins, Dec 30) are already used, so they are not here.

Facts used (kept conservative; checked Dec 2026):
 1 Four-leaf clovers are rare: white clover normally has three leaflets; estimates put four-leaf clovers at about
   1 in 5,000 (a large count found about 1 in 5,000); the extra leaflet comes from genes and growing conditions.
   Guinness record: a 63-leaf clover grown in Japan (2024).                                                  -> TRUE
 2 Breaking a mirror brings seven years of bad luck: a superstition with no evidence; old glass mirrors were very
   expensive, so breaking one really was bad news for your money. Nobody knows for sure where "seven years" came
   from. The real danger is the sharp glass.                                                                -> MYTH
 3 "Knock on wood" comes from knocking on trees to wake helpful spirits: a popular story with no old writing behind
   it; the phrase is recorded from the 1800s, and the British "touch wood" may come from a children's chasing game
   in which touching wood kept you safe (Phrase Finder; Merriam-Webster).                                  -> MOSTLY MYTH
 4 Black cats are bad luck everywhere: in Britain a black cat crossing your path is often lucky, and in Japan black
   cats are good-luck charms; sailors' families kept them for luck.                                         -> MYTH
 5 Friday the 13th is more dangerous: a 2008 study by Dutch insurers (Centre for Insurance Statistics) found fewer
   accidents and fewer fire and theft reports on Friday the 13th than on an average Friday; maybe people are
   more careful, or stay home.                                                                              -> MYTH
 6 Seven is the world's favourite number: an online survey of about 44,000 people by mathematician Alex Bellos
   (2014) found 7 the most popular favourite number, ahead of 3.                                            -> TRUE
 7 You can make your own luck: psychologist Richard Wiseman's studies; in one, volunteers counted the photographs in
   a newspaper; page two carried a big message "Stop counting. There are 43 photographs in this newspaper";
   people who called themselves lucky tended to spot it, unlucky people tended to miss it. Noticing chances helps,
   it isn't magic (Scientific American; Wiseman 2003).                                                     -> MOSTLY TRUE
 8 In Germany, pigs mean luck: "Schwein haben" (to have a pig) means to be lucky; little marzipan pigs are given
   for luck at New Year.                                                                                     -> TRUE
 9 A shooting star is a star falling: shooting stars are meteors, specks of space dust and rock, most no bigger
   than a grain of sand, burning up about 100 km above us at up to about 70 km/s (NASA; American Meteor Society).
                                                                                                            -> MYTH
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_luck_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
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

SLUG = "IdiomZoo_Luck_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: is the grass really greener on the other side?"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
DGREEN = (0.18, 0.52, 0.24)
BLUE = (0.30, 0.52, 0.92)
PINK = (0.98, 0.62, 0.72)
WOOD = (0.62, 0.42, 0.24)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
GLASS = (0.78, 0.88, 0.95)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you wearing a horseshoe, three clovers and a sock on your head?", "sly", pad=0.2),
        B("It's Saint Patrick's Day, Kiki! I'm collecting every lucky charm in the world.", "excited",
          act="charms", pad=0.2),
        K("And the sock?", "happy", pad=0.1),
        B("I found it on a lucky day. So now it's a lucky sock.", "wise", act="sock", pad=0.3),
        K("Well, let's find out which lucky sayings are actually true. Nine of them.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="clover", set="meadow", music="Life_of_Riley", n=1, chapter="1. A four-leaf clover",
         saying="FOUR-LEAF CLOVERS ARE REALLY RARE", verdict="TRUE", board="Four-leaf clovers are really rare", beats=[
        A("in", 0.8),
        K("Saying number one. Four-leaf clovers are really rare. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I found three this morning. Look. One, two, three leaves each.", "happy", act="threeleaf", pad=0.2),
        K("Bruno, those are normal clovers. The usual kind has three little leaves on every stem.", "sly",
          chip="NORMAL CLOVER: 3 LEAVES"),
        K("Scientists who counted huge patches of clover found about one four-leaf clover in every five thousand.",
          "wise", act="count", chip="ABOUT 1 IN 5,000"),
        K("The extra leaf comes from the plant's genes, and a little from where and how it grows.", "happy",
          chip="GENES + GROWING CONDITIONS"),
        K("And the world record? A clover grown in Japan with sixty three leaves on one stem.", "wise",
          act="record", chip="RECORD: 63 LEAVES"),
        B("Sixty three? That's not a clover. That's a salad.", "shock", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if someone is in clover, they're living a happy, easy life, like a cow in a field full of clover.",
          "wise", act="idiom", idiom=("in clover", "living an easy, happy life")),
        A("out", 0.9),
    ]),
    dict(key="mirror", set="room", music="Investigations", n=2, chapter="2. A broken mirror",
         saying="A BROKEN MIRROR BRINGS SEVEN YEARS OF BAD LUCK", verdict="MYTH",
         board="A broken mirror brings 7 years of bad luck", beats=[
        A("in", 0.8),
        K("Saying number two. If you break a mirror, you get seven years of bad luck. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! That's why I never look in mirrors. I might break one with my good looks.", "sly", act="pose", pad=0.2),
        K("Hundreds of years ago, glass mirrors were rare and very, very expensive.", "wise", act="price",
          chip="OLD MIRRORS: VERY EXPENSIVE"),
        K("So breaking one really was bad news. For your money.", "happy", chip="BAD NEWS FOR YOUR MONEY"),
        K("Where the seven years came from, nobody knows for sure. And nobody has ever found that a broken mirror changes your luck.",
          "wise", act="seven", chip="7 YEARS? NO EVIDENCE"),
        K("The only real danger is the sharp glass. So sweep it up carefully, and get a grown-up to help.", "sly",
          act="sweep", chip="REAL DANGER: SHARP GLASS"),
        B("I'll still be careful. These good looks are very powerful.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if something is all smoke and mirrors, it's a clever trick to fool you.", "wise", act="idiom",
          idiom=("smoke and mirrors", "a trick to fool you")),
        A("out", 0.9),
    ]),
    dict(key="knock", set="forest", music="Wallpaper", n=3, chapter="3. Knock on wood",
         saying="'KNOCK ON WOOD' COMES FROM WAKING TREE SPIRITS", verdict="MOSTLY_MYTH",
         board="'Knock on wood' comes from waking tree spirits", beats=[
        A("in", 0.8),
        K("Saying number three. Knock on wood comes from knocking on trees to wake up helpful spirits. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Hello, tree spirits! It's me, Bruno! Please make me lucky!", "excited", act="knocktree", pad=0.2),
        K("That's the story you'll hear most often. But nobody has found any old writing that says so.", "wise",
          act="nobook", chip="NO OLD WRITING FOUND"),
        K("The saying only shows up in print about two hundred years ago.", "happy", act="print",
          chip="IN PRINT: 1800s"),
        K("In Britain, people say touch wood. It may come from a children's chasing game, where touching wood kept you safe.",
          "wise", act="tag", chip="A CHASING GAME: WOOD = SAFE"),
        K("Nobody can say for sure. But the tree spirits story is probably made up.", "sly",
          chip="SPIRITS: PROBABLY MADE UP"),
        B("Sorry for shouting, tree. You can go back to sleep.", "happy", act="pat", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So when people say knock on wood, they hope their good luck will last.", "wise", act="idiom",
          idiom=("knock on wood", "I hope my luck lasts")),
        A("out", 0.9),
    ]),
    dict(key="blackcat", set="town", music="Sneaky_Snitch", n=4, chapter="4. A black cat",
         saying="BLACK CATS ARE BAD LUCK EVERYWHERE", verdict="MYTH", board="Black cats are bad luck everywhere", beats=[
        A("in", 0.8),
        K("Saying number four. Black cats are bad luck, all over the world. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! A black cat just walked past me. I'm doomed!", "panic", act="catwalk", pad=0.2),
        K("In some places, people do say a black cat crossing your path is bad luck.", "wise",
          chip="SOME PLACES: BAD LUCK"),
        K("But in Britain, a black cat crossing your path is often good luck. Some people even put them on wedding cards.",
          "happy", act="britain", chip="BRITAIN: OFTEN GOOD LUCK"),
        K("In Japan, black cats are lucky charms. And sailors' families kept black cats at home, to keep their sailors safe at sea.",
          "wise", act="japan", chip="JAPAN AND SAILORS: LUCKY"),
        K("It all depends on where you live. The cat is just a cat.", "sly", chip="JUST A CAT"),
        B("Then I'm not doomed. Hello, lucky cat. You can walk past me again.", "happy", act="wave", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you let the cat out of the bag, you tell a secret by mistake.", "wise", act="idiom",
          idiom=("let the cat out of the bag", "tell a secret by mistake")),
        A("out", 0.9),
    ]),
    dict(key="friday", set="kitchen", music="Quirky_Dog", n=5, chapter="5. Friday the 13th",
         saying="FRIDAY THE 13TH IS MORE DANGEROUS", verdict="MYTH", board="Friday the 13th is more dangerous", beats=[
        A("in", 0.8),
        K("Saying number five. Friday the thirteenth is a more dangerous day. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! On Friday the thirteenth I stay in bed, with my lucky sock.", "panic", act="hide", pad=0.2),
        K("In two thousand and eight, insurance experts in the Netherlands checked their records.", "wise",
          act="records", chip="2008: THE DUTCH CHECKED"),
        K("On Friday the thirteenth, there were fewer accidents, and fewer reports of fires and theft, than on a normal Friday.",
          "happy", act="fewer", chip="FEWER ACCIDENTS, NOT MORE"),
        K("Maybe because people who worry about it are extra careful, or stay at home, like you.", "sly",
          chip="EXTRA CAREFUL?"),
        K("The fear of Friday the thirteenth even has a name. Paraskevidekatriaphobia.", "wise", act="word",
          chip="PARASKEVIDEKATRIAPHOBIA"),
        B("That word is scarier than the day.", "shock", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if something is your lucky day, everything goes right for you.", "wise", act="idiom",
          idiom=("your lucky day", "everything goes right")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="seven", set="day", music="Fluffing_a_Duck", n=6, chapter="6. Lucky number seven",
         saying="SEVEN IS THE WORLD'S FAVOURITE NUMBER", verdict="TRUE", board="Seven is the world's favourite number",
         beats=[
        A("in", 0.8),
        K("Saying number six. Seven is the world's favourite number. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! The world's favourite number is dinner time.", "happy", act="bowl", pad=0.2),
        K("A mathematician called Alex Bellos asked people online to share their favourite number. About forty four thousand answered.",
          "wise", act="survey", chip="ABOUT 44,000 PEOPLE ASKED"),
        K("The winner was seven. Second place went to three.", "happy", act="winner", chip="NUMBER 1: SEVEN"),
        K("Why seven? Lots of people said it just feels special. You can't split seven into equal groups, so it stands on its own.",
          "wise", chip="7 CAN'T BE SPLIT EVENLY"),
        B("I can split dinner into equal groups. One group. Mine.", "sly", pad=0.2),
        K("Seven is all around us. Seven days in a week, seven colours in a rainbow, and people call it lucky seven.",
          "wise", act="sevens", chip="7 DAYS, 7 COLOURS"),
        B("Then I'll have seven dinners. For luck.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you're in seventh heaven, you're as happy as can be.", "wise", act="idiom",
          idiom=("in seventh heaven", "as happy as can be")),
        A("out", 0.9),
    ]),
    dict(key="makeluck", set="river", music="Monkeys_Spinning_Monkeys", n=7, chapter="7. Make your own luck",
         saying="YOU CAN MAKE YOUR OWN LUCK", verdict="MOSTLY_TRUE", board="You can make your own luck", beats=[
        A("in", 0.8),
        K("Saying number seven. You can make your own luck. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm making it right now. With my lucky sock.", "excited", act="socktwirl", pad=0.2),
        K("A scientist called Richard Wiseman studied lucky and unlucky people. He gave them a newspaper and asked them to count the photos.",
          "wise", act="paper", chip="COUNT THE PHOTOS"),
        K("On page two, in big letters, he'd printed: stop counting, there are forty three photographs in this newspaper.",
          "sly", act="message", chip="'STOP COUNTING. THERE ARE 43'"),
        K("People who felt lucky often spotted it straight away. Unlucky people were so busy counting, they often missed it.",
          "happy", act="spot", chip="LUCKY PEOPLE NOTICED"),
        K("So part of luck is noticing chances. It isn't magic. But looking around really helps.", "wise",
          chip="NOTICE THE CHANCES"),
        B("I'm noticing a chance right now. You've got a cookie.", "sly", act="cookie", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if you try your luck, you try something, hoping it works out.", "wise", act="idiom",
          idiom=("try your luck", "try and hope it works")),
        A("out", 0.9),
    ]),
    dict(key="pig", set="tundra", music="Carefree", n=8, chapter="8. Lucky pigs",
         saying="IN GERMANY, PIGS MEAN GOOD LUCK", verdict="TRUE", board="In Germany, pigs mean good luck", beats=[
        A("in", 0.8),
        K("Saying number eight. In Germany, pigs mean good luck. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Pigs mean mud. And mud means bath time.", "happy", act="mud", pad=0.2),
        K("In German, if you're lucky, people say you had a pig. Schwein haben.", "wise", act="german",
          chip="'SCHWEIN HABEN' = HAVE A PIG"),
        K("At New Year, people give each other little pigs made of marzipan, a sweet almond paste, for luck.", "happy",
          act="marzipan", chip="MARZIPAN PIGS AT NEW YEAR"),
        K("Long ago, a family that owned a pig had food for the winter. So having a pig meant you were lucky.", "wise",
          chip="A PIG = FOOD FOR WINTER"),
        K("Some of those marzipan pigs even hold a little four-leaf clover. Two lucky charms in one sweet.", "happy",
          act="marzipan", chip="PIG + CLOVER = DOUBLE LUCK"),
        B("Kiki, can I have a lucky pig? Made of marzipan, please.", "excited", act="pigwant", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you buy a pig in a poke, you buy something without looking at it first.", "wise", act="idiom",
          idiom=("a pig in a poke", "buying without looking")),
        A("out", 0.9),
    ]),
    dict(key="star", set="dusk", music="Wallpaper", n=9, chapter="9. A shooting star",
         saying="A SHOOTING STAR IS A STAR FALLING", verdict="MYTH", board="A shooting star is a star falling", beats=[
        A("in", 0.8),
        K("And saying number nine. When you wish on a shooting star, you're wishing on a real star that's falling. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I wish for a lucky sock that never gets lost.", "excited", act="wish", pad=0.2),
        K("A real star is a giant ball of fire, far bigger than the Earth. If one fell on us, we'd be in real trouble.",
          "wise", act="bigstar", chip="A REAL STAR: HUGE"),
        K("A shooting star is a speck of space dust or rock. Most are smaller than a grain of sand.", "happy",
          act="grain", chip="REALLY: A SPECK OF DUST"),
        K("It hits our air at up to seventy kilometres a second, and burns up about a hundred kilometres above our heads.",
          "wise", act="burn", chip="BURNS UP 100 KM HIGH"),
        K("Scientists call them meteors. On a dark night, you can often see a few every hour.", "sly",
          chip="THEIR REAL NAME: METEORS"),
        B("So I wished on a grain of sand. I'll still keep my wish.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone is a rising star, they're quickly becoming successful.", "wise", act="idiom",
          idiom=("a rising star", "quickly becoming successful")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, one mostly true, one mostly myth, and four myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got two of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I've thought about all my charms. And I know which one is the luckiest.", "happy", act="decide"),
        K("The four-leaf clover?", "happy", pad=0.1),
        B("No. A best friend who checks the facts. That's real luck.", "excited", act="hug", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "charms": [("sparkle", 0.2, 0.5)], "sock": [("boing", 0.2, 0.4)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "threeleaf": [("ding", 0.2 + 0.3 * i, None) for i in range(3)], "count": [("tick2", 0.2 + 0.3 * i, None) for i in range(4)],
    "record": [("sparkle", 0.3, 0.6)], "pose": [("sparkle", 0.2, 0.5)], "price": [("ding", 0.3, None)],
    "seven": [("dundun", 0.2, None)], "sweep": [("swish", 0.2 + 0.4 * i, None) for i in range(2)],
    "knocktree": [("tock", 0.2 + 0.25 * i, None) for i in range(3)], "nobook": [("dundun", 0.2, None)],
    "print": [("ding", 0.3, None)], "tag": [("whoosh", 0.3, 0.35)], "pat": [("sparkle", 0.2, 0.5)],
    "catwalk": [("whoosh", 0.2, 0.35)], "britain": [("ding", 0.3, None)], "japan": [("sparkle", 0.3, 0.5)],
    "wave": [("boing", 0.2, 0.4)], "hide": [("whoosh", 0.2, 0.3)], "records": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "fewer": [("ding", 0.4, None)], "word": [("boing", 0.3, 0.5)], "follow": [("sparkle", 0.2, 0.5)],
    "bowl": [("boing", 0.2, 0.4)], "survey": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "winner": [("ding", 0.4, None)], "sevens": [("sparkle", 0.3, 0.5)], "socktwirl": [("whoosh", 0.2, 0.35)],
    "paper": [("swish", 0.3, None)], "message": [("ding", 0.4, None)], "spot": [("sparkle", 0.3, 0.5)],
    "cookie": [("boing", 0.3, 0.4)], "mud": [("plop", 0.3, None)], "german": [("ding", 0.3, None)],
    "marzipan": [("sparkle", 0.3, 0.5)], "pigwant": [("boing", 0.2, 0.4)], "wish": [("sparkle", 0.2, 0.6)],
    "bigstar": [("dundun", 0.2, None)], "grain": [("ding", 0.3, None)], "burn": [("whoosh", 0.3, 0.4)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "decide": [("sparkle", 0.2, 0.5)],
    "hug": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props (world space unless noted)
def clover(c, x, y, s=1.0, a=1.0, leaves=3, stem=True, col=GREEN):
    c.save(); c.translate(x, y); c.scale(s, s)
    if stem:
        c.move_to(0, 0); c.curve_to(6, 40, -6, 80, 4, 120); c.set_source_rgba(*DGREEN, a); c.set_line_width(7); c.stroke()
    for k in range(leaves):
        c.save(); c.rotate(-math.pi / 2 + k * 2 * math.pi / leaves)
        c.translate(30, 0)
        heart_leaf(c, col, a)
        c.restore()
    c.arc(0, 0, 7, 0, 2 * math.pi); c.set_source_rgba(*DGREEN, a); c.fill()
    c.restore()

def heart_leaf(c, col, a):
    """A heart-shaped leaflet pointing outward along +x from the stem joint."""
    c.save(); c.rotate(math.pi / 2)
    c.move_to(0, -24)
    c.curve_to(-32, -44, -40, 8, 0, 26); c.curve_to(40, 8, 32, -44, 0, -24); c.close_path()
    c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def horseshoe(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.arc(0, 0, 40, math.pi * 0.05, math.pi * 0.95); c.arc_negative(0, 0, 22, math.pi * 0.95, math.pi * 0.05); c.close_path()
    c.restore(); c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def sock(c, x, y, s=1.0, a=1.0, rot=0.0, col=(0.95, 0.40, 0.40)):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-18, -60); c.line_to(18, -60); c.line_to(18, 10); c.curve_to(18, 30, 30, 34, 50, 34)
    c.curve_to(64, 34, 64, 56, 50, 56); c.line_to(-4, 56); c.curve_to(-18, 56, -18, 40, -18, 30); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for yy in (-48, -36):
        c.rectangle(-18, yy, 36, 6); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()

def hand_mirror(c, x, y, s=1.0, a=1.0, crack=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -10, 60, 20, 80, 8); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    ell(c, 0, 0, 62, 70); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    ell(c, 0, 0, 50, 58); c.set_source_rgba(*GLASS, a); c.fill()
    if crack > 0:
        c.set_source_rgba(*INK, a * crack); c.set_line_width(2.5)
        for ang in (0.3, 1.4, 2.5, 3.6, 4.6, 5.6):
            c.move_to(6, -4); c.line_to(6 + 48 * math.cos(ang), -4 + 54 * math.sin(ang)); c.stroke()
    else:
        c.move_to(-26, -30); c.line_to(-6, -44); c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(6); c.stroke()
    c.restore()

def tree(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -30, -260, 60, 260, 14); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for (dx, dy, r) in ((-80, -300, 90), (60, -320, 100), (0, -400, 110)):
        c.arc(dx, dy, r, 0, 2 * math.pi); c.set_source_rgba(*GREEN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.restore()

def black_cat(c, x, y, s=1.0, T=0.0, pose="sit", look=(0, 0), a=1.0):
    old = (C.CAT, C.CAT_D, C.CAT_W)
    C.CAT, C.CAT_D, C.CAT_W = (0.16, 0.16, 0.20), (0.10, 0.10, 0.13), (0.30, 0.30, 0.36)
    try:
        C.cat(c, x, y, s=s, t=T, pose=pose, look=look)
    finally:
        C.CAT, C.CAT_D, C.CAT_W = old

def calendar_page(c, x, y, s=1.0, a=1.0, day="13", top="FRIDAY", col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -110, 180, 220, 16); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -90, -110, 180, 60, 16); c.set_source_rgba(*col, a); c.fill()
    label(c, top, 0, -66, 34, a=a, col=(1, 1, 1))
    label(c, day, 0, 70, 110, a=a)
    c.restore()

def star_shape(c, x, y, r, a=1.0, col=GOLD, n=5):
    c.new_path()
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * 0.45; ang = -math.pi / 2 + k * math.pi / n
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(2, r * 0.08)); c.stroke()

def meteor(c, x, y, ang, L, a=1.0):
    g = cairo.LinearGradient(x, y, x - L * math.cos(ang), y - L * math.sin(ang))
    g.add_color_stop_rgba(0, 1, 1, 0.9, a); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
    c.move_to(x, y); c.line_to(x - L * math.cos(ang), y - L * math.sin(ang)); c.set_source(g); c.set_line_width(6); c.stroke()
    c.arc(x, y, 7, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.9, a); c.fill()

def cookie(c, x, y, r=30, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.62, 0.35, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    for (dx, dy) in ((-10, -8), (9, 4), (-4, 12), (12, -12)):
        c.arc(x + dx * r / 30, y + dy * r / 30, r * 0.12, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.20, 0.12, a); c.fill()

def bowl_prop(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-70, -40); c.line_to(70, -40); c.curve_to(64, 0, 40, 10, 0, 10); c.curve_to(-40, 10, -64, 0, -70, -40); c.close_path()
    c.set_source_rgba(0.30, 0.52, 0.92, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()

def marzipan_pig(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 60, 42); c.set_source_rgba(*PINK, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    ell(c, -58, -6, 22, 18); c.set_source_rgba(*PINK, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    ell(c, -74, -4, 10, 8); c.set_source_rgba(0.90, 0.45, 0.55, a); c.fill()
    for dx in (-78, -70):
        c.arc(dx, -4, 2, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(-56, -14, 3.5, 0, 2 * math.pi); c.fill()
    c.move_to(-50, -24); c.line_to(-44, -42); c.line_to(-36, -24); c.close_path(); c.set_source_rgba(*PINK, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    for lx in (-30, 30):
        rrect(c, lx - 8, 30, 16, 22, 6); c.set_source_rgba(*PINK, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.move_to(60, -6); c.curve_to(80, -20, 70, 10, 86, 0); c.set_line_width(4); c.stroke()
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

def overlay_box(c, a, tag, tagcol=None):
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag=tag, tagcol=tagcol)
    return x0, y0, w, h

def charms_on(c, s, bob, x=BX, a=1.0, sockhat=True):
    """Bruno's charm collection: horseshoe pendant, clovers in his collar, sock on his head."""
    horseshoe(c, x + 2, GY - 100 + bob, 0.6, a=a)
    for k in range(3):
        clover(c, x - 34 + 32 * k, GY - 134 + bob, 0.35, a=a, stem=False)
    if sockhat:
        sock(c, x + 4, GY - 350 + bob, 0.9, a=a, rot=-0.3)

# ---------- intro (day)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t
    ch, sk = B_(s, "charms"), B_(s, "sock")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if ch["t0"] <= t < ch["t1"] else None, jump=bounce(s, "sock"))
    charms_on(c, s, bob + bounce(s, "sock"))
    kiki(c, s, KX, look=(1, 0))

def montage_luck(c, who, T):
    if who == "clover":
        clover(c, W / 2, 640, 3.0, leaves=4)
    elif who == "mirror":
        hand_mirror(c, W / 2, 640, 2.6, crack=1.0)
    elif who == "cat":
        black_cat(c, W / 2, 900, 1.8, T=T)
    elif who == "friday":
        calendar_page(c, W / 2, 680, 2.0)
    elif who == "seven":
        big_text(c, "7", W / 2, 840, 420, fill=GOLD, sw=24)
    else:
        meteor(c, W / 2 + 300, 520, math.radians(30), 700); star_shape(c, W / 2 - 300, 760, 60)

# ---------- 1 clover (meadow)
def w_clover(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_clover(c, s)

def _w_clover(c, s):
    t = s.t
    tl = B_(s, "threeleaf")
    bob = dog_bob(s, mouth(s, "bruno"))
    for k in range(9):                                       # a clover patch on the ground
        clover(c, BX + 160 + 60 * k, GY + 20 - 8 * (k % 2), 0.45, stem=False)
    bruno(c, s, BX, look=(-1, 0), pose="present" if tl["t0"] <= t < tl["t1"] + 0.6 else None)
    charms_on(c, s, bob, sockhat=False)
    if tl["t0"] <= t < tl["t1"] + 0.6:
        for k in range(3):
            q = ease(prog(t, tl["t0"] + 0.2 + 0.3 * k, tl["t0"] + 0.5 + 0.3 * k))
            clover(c, BX + 120 + 70 * k, GY - 300 + bob, 0.6 * q + 0.01)
    kiki(c, s, KX, look=(1, 0))

def clover_overlay(c, s):
    t = s.t
    ct, rc = B_(s, "count"), B_(s, "record")
    if not (ct["t0"] <= t < rc["t1"] + 1.5): return
    a = win(s, "count", "record", e1=1.5)
    x0, y0, w, h = overlay_box(c, a, "HOW RARE IS FOUR?", GREEN)
    if t < rc["t0"]:
        q = ease(prog(t, ct["t0"] + 0.2, ct["t0"] + 1.2))
        n = int(200 * q)
        for k in range(n):                                   # 200 shown, one with four leaves
            xx = x0 + 52 + (k % 20) * 29; yy = y0 + 70 + (k // 20) * 29
            four = (k == 137)
            c.arc(xx, yy, 11 if four else 8, 0, 2 * math.pi)
            c.set_source_rgba(*((1.0, 0.82, 0.25) if four else GREEN), a * (1.0 if four else 0.75)); c.fill()
        if q >= 1:
            label(c, "ABOUT 1 IN 5,000", x0 + w / 2, y0 + 400, 46, a=a, col=DGREEN)
    else:
        q = ease(prog(t, rc["t0"] + 0.2, rc["t0"] + 1.4))
        clover(c, x0 + w / 2, y0 + 190, 1.4 * q + 0.01, a=a, leaves=max(4, int(63 * q)), stem=False)
        label(c, "RECORD: 63 LEAVES", x0 + w / 2, y0 + 400, 46, a=a * q, col=DGREEN)

# ---------- 2 mirror (room)
def w_mirror(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_mirror(c, s)

def _w_mirror(c, s):
    t = s.t; T = s.T
    po, sw = B_(s, "pose"), B_(s, "sweep")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="chin" if po["t0"] <= t < po["t1"] + 0.4 else None)
    charms_on(c, s, bob)
    if t >= sw["t0"]:                                        # a broom sweeping (no glass shown near anyone)
        q = math.sin(T * 6) * 20
        c.save(); c.translate(BX + 200 + q, GY - 20); c.rotate(0.3)
        rrect(c, -6, -260, 12, 240, 6); c.set_source_rgba(*WOOD, 1); c.fill()
        c.move_to(-40, -20); c.line_to(40, -20); c.line_to(55, 20); c.line_to(-55, 20); c.close_path()
        c.set_source_rgba(0.92, 0.80, 0.45, 1); c.fill_preserve(); c.set_source_rgba(*INK, 1); c.set_line_width(4); c.stroke()
        c.restore()
    kiki(c, s, KX, look=(1, 0))

def mirror_overlay(c, s):
    t = s.t
    pr, sv, sw = B_(s, "price"), B_(s, "seven"), B_(s, "sweep")
    if not (pr["t0"] <= t < sw["t1"] + 1.0): return
    a = win(s, "price", "sweep", e1=1.0)
    x0, y0, w, h = overlay_box(c, a, "A BROKEN MIRROR", BLUE)
    if t < sv["t0"]:
        q = ease(prog(t, pr["t0"] + 0.2, pr["t0"] + 0.7))
        hand_mirror(c, x0 + 190, y0 + 210, 1.6, a=a * q)
        label(c, "LONG AGO:", x0 + 470, y0 + 170, 36, a=a * q)
        label(c, "VERY", x0 + 470, y0 + 240, 60, a=a * q, col=GOLD)
        label(c, "EXPENSIVE", x0 + 470, y0 + 310, 60, a=a * q, col=GOLD)
    elif t < sw["t0"]:
        q = ease(prog(t, sv["t0"] + 0.2, sv["t0"] + 0.7))
        hand_mirror(c, x0 + 190, y0 + 210, 1.6, a=a, crack=q)
        label(c, "7 YEARS?", x0 + 470, y0 + 200, 64, a=a * q, col=RED)
        label(c, "NO EVIDENCE", x0 + 470, y0 + 280, 44, a=a * q)
    else:
        q = ease(prog(t, sw["t0"] + 0.2, sw["t0"] + 0.7))
        hand_mirror(c, x0 + 190, y0 + 210, 1.6, a=a, crack=1.0)
        label(c, "REAL DANGER:", x0 + 470, y0 + 200, 44, a=a * q)
        label(c, "SHARP GLASS", x0 + 470, y0 + 270, 52, a=a * q, col=RED)

# ---------- 3 knock on wood (forest)
def w_knock(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_knock(c, s)

def _w_knock(c, s):
    t = s.t; T = s.T
    kt, pt = B_(s, "knocktree"), B_(s, "pat")
    bob = dog_bob(s, mouth(s, "bruno"))
    tree(c, BX + 260, GY + 10, 0.9)
    knocking = kt["t0"] <= t < kt["t1"]
    bruno(c, s, BX + (40 if knocking else 0), look=(1, 0) if knocking or pt["t0"] <= t < pt["t1"] else (-1, 0),
          pose="point" if knocking or pt["t0"] <= t < pt["t1"] else None)
    charms_on(c, s, bob, x=BX + (40 if knocking else 0))
    if knocking:
        for k in range(3):
            if kt["t0"] + 0.2 + 0.25 * k <= t < kt["t0"] + 0.45 + 0.25 * k:
                label(c, "KNOCK", BX + 260, GY - 330 - 40 * k, 40, col=WOOD)
    kiki(c, s, KX, look=(1, 0))

def knock_overlay(c, s):
    t = s.t
    nb, pr, tg = B_(s, "nobook"), B_(s, "print"), B_(s, "tag")
    if not (nb["t0"] <= t < tg["t1"] + 3.0): return
    a = win(s, "nobook", "tag", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "WHERE IT CAME FROM", WOOD)
    if t < pr["t0"]:
        q = ease(prog(t, nb["t0"] + 0.2, nb["t0"] + 0.7))
        rrect(c, x0 + 200, y0 + 90, 260, 220, 14); c.set_source_rgba(*PAPER, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        label(c, "?", x0 + 330, y0 + 250, 150, a=a * q, col=GREY)
        label(c, "TREE SPIRITS: NO OLD WRITING", x0 + w / 2, y0 + 380, 34, a=a * q)
    elif t < tg["t0"]:
        q = ease(prog(t, pr["t0"] + 0.2, pr["t0"] + 0.7))
        label(c, "1800s", x0 + w / 2, y0 + 220, 110, a=a * q, col=GOLD)
        label(c, "FIRST IN PRINT", x0 + w / 2, y0 + 300, 40, a=a * q)
    else:
        q = ease(prog(t, tg["t0"] + 0.2, tg["t0"] + 0.8))
        rrect(c, x0 + 60, y0 + 120, 160, 220, 10); c.set_source_rgba(*WOOD, a * q); c.fill()   # a wooden post
        for k in range(3):
            c.arc(x0 + 300 + 100 * k, y0 + 230, 22, 0, 2 * math.pi); c.set_source_rgba(*(GREEN if k == 0 else RED), a * q); c.fill()
        arrow(c, x0 + 290, y0 + 230, x0 + 230, y0 + 230, a=a * q)
        label(c, "TOUCH WOOD = SAFE", x0 + w / 2, y0 + 400, 40, a=a * q, col=DGREEN)

# ---------- 4 black cat (town)
def w_blackcat(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_blackcat(c, s)

def _w_blackcat(c, s):
    t = s.t; T = s.T
    cw, wv = B_(s, "catwalk"), B_(s, "wave")
    bob = dog_bob(s, mouth(s, "bruno"))
    if cw["t0"] <= t < cw["t1"] + 0.6:                      # the cat strolls past in front of Bruno
        q = prog(t, cw["t0"], cw["t1"] + 0.6)
        black_cat(c, lerp(BX + 500, BX - 300, q), GY + 10, 0.7, T=T, pose="walk", look=(-1, 0))
    if t >= wv["t0"]:
        q = prog(t, wv["t0"], wv["t1"] + 0.6)
        black_cat(c, lerp(BX - 300, BX + 500, clamp(q, 0, 1)), GY + 10, 0.7, T=T, pose="walk", look=(1, 0))
    panic = cw["t0"] <= t < cw["t1"]
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if panic else ("present" if during(s, "wave") else None),
          mood="panic" if panic else None)
    charms_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def blackcat_overlay(c, s):
    t = s.t; T = s.T
    br, jp = B_(s, "britain"), B_(s, "japan")
    if not (br["t0"] <= t < jp["t1"] + 2.0): return
    a = win(s, "britain", "japan", e1=2.0)
    x0, y0, w, h = overlay_box(c, a, "A BLACK CAT MEANS...", INK)
    black_cat(c, x0 + 150, y0 + 380, 0.75, T=T)
    q1 = ease(prog(t, br["t0"] + 0.3, br["t0"] + 0.8))
    label(c, "BRITAIN: OFTEN LUCKY", x0 + 420, y0 + 150, 36, a=a * q1, col=DGREEN)
    if t >= jp["t0"]:
        q2 = ease(prog(t, jp["t0"] + 0.3, jp["t0"] + 0.8))
        label(c, "JAPAN: A LUCKY CHARM", x0 + 420, y0 + 240, 36, a=a * q2, col=DGREEN)
        label(c, "SAILORS: LUCKY", x0 + 420, y0 + 330, 36, a=a * q2, col=DGREEN)

# ---------- 5 Friday the 13th (kitchen)
def w_friday(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_friday(c, s)

def _w_friday(c, s):
    t = s.t
    hd = B_(s, "hide")
    bob = dog_bob(s, mouth(s, "bruno"))
    calendar_page(c, BX + 330, GY - 420, 0.8)
    hiding = hd["t0"] <= t < hd["t1"] + 0.6
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if hiding else None, mood="panic" if hiding else None)
    charms_on(c, s, bob)
    if hiding:                                               # a blanket pulled up to his chin
        q = ease(prog(t, hd["t0"] + 0.3, hd["t0"] + 0.8))
        rrect(c, BX - 120, GY - 190 * q, 240, 190 * q + 10, 30); c.set_source_rgba(0.45, 0.62, 0.92, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    kiki(c, s, KX, look=(1, 0))

def friday_overlay(c, s):
    t = s.t
    rc, fw, wd = B_(s, "records"), B_(s, "fewer"), B_(s, "word")
    if not (rc["t0"] <= t < wd["t1"] + 1.0): return
    a = win(s, "records", "word", e1=1.0)
    x0, y0, w, h = overlay_box(c, a, "THE DUTCH CHECKED (2008)", RED)
    if t < wd["t0"]:
        q = ease(prog(t, fw["t0"] + 0.2, fw["t0"] + 1.0)) if t >= fw["t0"] else 0.0
        base = y0 + 380
        for k, (lab, hgt, col) in enumerate((("A NORMAL FRIDAY", 220, GREY), ("FRIDAY THE 13TH", 220 - 50 * q, GREEN))):
            bx = x0 + 160 + 300 * k
            rrect(c, bx - 70, base - hgt, 140, hgt, 12); c.set_source_rgba(*col, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
            label(c, lab, bx, base + 40, 28, a=a)
        label(c, "ACCIDENTS REPORTED", x0 + w / 2, y0 + 110, 34, a=a)
        if q >= 1:
            label(c, "FEWER!", x0 + 460, base - 200, 44, a=a, col=DGREEN)
    else:
        q = ease(prog(t, wd["t0"] + 0.2, wd["t0"] + 0.7))
        label(c, "PARASKEVI", x0 + w / 2, y0 + 170, 54, a=a * q, col=RED)
        label(c, "DEKATRIA", x0 + w / 2, y0 + 240, 54, a=a * q, col=GOLD)
        label(c, "PHOBIA", x0 + w / 2, y0 + 310, 54, a=a * q, col=BLUE)
        label(c, "FRIDAY - THIRTEEN - FEAR", x0 + w / 2, y0 + 390, 28, a=a * q)

# ---------- 6 seven (day)
def w_seven(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_seven(c, s)

def _w_seven(c, s):
    t = s.t
    bw = B_(s, "bowl")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if bw["t0"] <= t < bw["t1"] + 0.6 else None, jump=bounce(s, "bowl"))
    charms_on(c, s, bob + bounce(s, "bowl"))
    if t >= bw["t0"]:
        bowl_prop(c, BX + 180, GY + 10, 0.9, a=pop(s, "bowl"))
    kiki(c, s, KX, look=(1, 0))

def seven_overlay(c, s):
    t = s.t
    sv, wn, ss = B_(s, "survey"), B_(s, "winner"), B_(s, "sevens")
    if not (sv["t0"] <= t < ss["t1"] + 1.0): return
    a = win(s, "survey", "sevens", e1=1.0)
    x0, y0, w, h = overlay_box(c, a, "FAVOURITE NUMBERS", GOLD)
    if t < ss["t0"]:
        q = ease(prog(t, sv["t0"] + 0.3, sv["t0"] + 1.3))
        bars = [("7", 1.0), ("3", 0.78), ("8", 0.67), ("4", 0.55), ("5", 0.53)]   # order of the top five, heights schematic
        for k, (num, hgt) in enumerate(bars):
            bx = x0 + 110 + 110 * k; base = y0 + 380
            hh = 240 * hgt * q
            win7 = (k == 0 and t >= wn["t0"])
            rrect(c, bx - 40, base - hh, 80, hh + 0.1, 10); c.set_source_rgba(*(GOLD if win7 else BLUE), a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
            label(c, num, bx, base + 46, 40, a=a)
        label(c, "TOP 5 (BELLOS, 2014)", x0 + w / 2, y0 + 100, 30, a=a)
    else:
        q = ease(prog(t, ss["t0"] + 0.2, ss["t0"] + 0.8))
        label(c, "7 DAYS", x0 + w / 2, y0 + 170, 56, a=a * q, col=BLUE)
        label(c, "7 COLOURS", x0 + w / 2, y0 + 260, 56, a=a * q, col=RED)
        label(c, "LUCKY 7", x0 + w / 2, y0 + 350, 56, a=a * q, col=GOLD)

# ---------- 7 make your own luck (river)
def w_makeluck(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_makeluck(c, s)

def _w_makeluck(c, s):
    t = s.t; T = s.T
    st, ck = B_(s, "socktwirl"), B_(s, "cookie")
    bob = dog_bob(s, mouth(s, "bruno"))
    twirl = st["t0"] <= t < st["t1"]
    bruno(c, s, BX, look=(-1, 0), pose="up" if twirl else ("point" if ck["t0"] <= t < ck["t1"] else None))
    charms_on(c, s, bob, sockhat=not twirl)
    if twirl:
        sock(c, BX + 120 + 40 * math.cos(T * 10), GY - 380 + 40 * math.sin(T * 10) + bob, 0.9, rot=T * 10)
    if t >= ck["t0"]:
        cookie(c, KX + 60, GY - 200, 26, a=pop(s, "cookie"))
    kiki(c, s, KX, look=(1, 0))

def makeluck_overlay(c, s):
    t = s.t
    pp, ms, sp = B_(s, "paper"), B_(s, "message"), B_(s, "spot")
    if not (pp["t0"] <= t < sp["t1"] + 2.5): return
    a = win(s, "paper", "spot", e1=2.5)
    x0, y0, w, h = overlay_box(c, a, "THE NEWSPAPER TEST", BLUE)
    hi = "STOP COUNTING: THERE ARE 43" if t >= ms["t0"] + 0.4 else None
    q = ease(prog(t, pp["t0"] + 0.2, pp["t0"] + 0.7))
    c.save(); c.translate(x0 + w / 2, y0 + 230)
    rrect(c, -230, -150, 460, 300, 8); c.set_source_rgba(0.97, 0.95, 0.88, a * q); c.fill_preserve()
    c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
    for k in range(6):                                       # photo boxes
        c.rectangle(-210 + (k % 3) * 145, -130 + (k // 3) * 80, 120, 64); c.set_source_rgba(0.70, 0.74, 0.80, a * q); c.fill()
    if hi:
        q2 = ease(prog(t, ms["t0"] + 0.4, ms["t0"] + 0.9))
        rrect(c, -220, 40, 440, 90, 12); c.set_source_rgba(1.0, 0.86, 0.30, a * q2); c.fill()
        label(c, "STOP COUNTING.", 0, 78, 34, a=a * q2)
        label(c, "THERE ARE 43 PHOTOS.", 0, 118, 30, a=a * q2)
    c.restore()
    if t >= sp["t0"]:
        q3 = ease(prog(t, sp["t0"] + 0.3, sp["t0"] + 0.8))
        label(c, "LUCKY PEOPLE SPOTTED IT", x0 + w / 2, y0 + 420, 32, a=a * q3, col=DGREEN)

# ---------- 8 pigs (tundra, winter)
def w_pig(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_pig(c, s)

def _w_pig(c, s):
    t = s.t; T = s.T
    md, pw = B_(s, "mud"), B_(s, "pigwant")
    bob = dog_bob(s, mouth(s, "bruno"))
    BS.pig(c, BX + 320, GY + 10, 0.8, t=T, look=(-1, 0.1))
    bruno(c, s, BX, look=(-1, 0) if not during(s, "mud") else (1, 0),
          pose="present" if md["t0"] <= t < md["t1"] + 0.4 or pw["t0"] <= t < pw["t1"] + 0.4 else None,
          jump=bounce(s, "pigwant"))
    charms_on(c, s, bob + bounce(s, "pigwant"))
    kiki(c, s, KX, look=(1, 0))

def pig_overlay(c, s):
    t = s.t
    gm, mz = B_(s, "german"), B_(s, "marzipan")
    if not (gm["t0"] <= t < mz["t1"] + 3.0): return
    a = win(s, "german", "marzipan", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "LUCKY PIGS", PINK)
    if t < mz["t0"]:
        q = ease(prog(t, gm["t0"] + 0.2, gm["t0"] + 0.7))
        label(c, "SCHWEIN HABEN", x0 + w / 2, y0 + 190, 60, a=a * q, col=(0.85, 0.35, 0.50))
        label(c, "'TO HAVE A PIG'", x0 + w / 2, y0 + 260, 38, a=a * q)
        label(c, "= TO BE LUCKY", x0 + w / 2, y0 + 330, 44, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, mz["t0"] + 0.2, mz["t0"] + 0.8))
        for k in range(3):
            marzipan_pig(c, x0 + 160 + 170 * k, y0 + 230, 1.0, a=a * q)
        clover(c, x0 + 160, y0 + 150, 0.5, a=a * q, leaves=4, stem=False)
        label(c, "MARZIPAN PIGS AT NEW YEAR", x0 + w / 2, y0 + 380, 34, a=a * q)

# ---------- 9 shooting star (dusk)
def w_star(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_star(c, s)

def _w_star(c, s):
    t = s.t; T = s.T
    ws = B_(s, "wish")
    bob = dog_bob(s, mouth(s, "bruno"))
    if ws["t0"] <= t < ws["t1"] + 1.0:                      # a meteor streaks across the dusk sky
        q = prog(t, ws["t0"], ws["t0"] + 1.4)
        if q < 1:
            meteor(c, lerp(BX - 200, BX + 700, q), lerp(GY - 820, GY - 600, q), math.radians(14), 260, a=1 - q * 0.5)
    bruno(c, s, BX, look=(1, -0.6) if during(s, "wish") else (-1, 0), pose="both_up" if during(s, "wish") else None)
    charms_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def star_overlay(c, s):
    t = s.t; T = s.T
    bs, gr, bn = B_(s, "bigstar"), B_(s, "grain"), B_(s, "burn")
    if not (bs["t0"] <= t < bn["t1"] + 2.5): return
    a = win(s, "bigstar", "burn", e1=2.5)
    x0, y0, w, h = overlay_box(c, a, "WHAT IS A SHOOTING STAR?", GOLD, )
    if t < gr["t0"]:
        q = ease(prog(t, bs["t0"] + 0.2, bs["t0"] + 0.8))
        c.arc(x0 + 260, y0 + 230, 150 * q + 1, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.30, a); c.fill()
        c.arc(x0 + 520, y0 + 300, 8, 0, 2 * math.pi); c.set_source_rgba(*BLUE, a * q); c.fill()
        label(c, "A STAR", x0 + 260, y0 + 410, 36, a=a * q)
        label(c, "EARTH", x0 + 520, y0 + 350, 28, a=a * q)
    elif t < bn["t0"]:
        q = ease(prog(t, gr["t0"] + 0.2, gr["t0"] + 0.8))
        c.arc(x0 + w / 2, y0 + 220, 18 * q + 1, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.48, 0.42, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        label(c, "A SPECK OF DUST OR ROCK", x0 + w / 2, y0 + 330, 36, a=a * q)
        label(c, "OFTEN SMALLER THAN A GRAIN OF SAND", x0 + w / 2, y0 + 380, 26, a=a * q)
    else:
        q = ease(prog(t, bn["t0"] + 0.2, bn["t0"] + 1.4))
        c.rectangle(x0 + 30, y0 + 320, w - 60, 90); c.set_source_rgba(0.55, 0.75, 0.95, 0.5 * a); c.fill()   # the air
        label(c, "AIR", x0 + 80, y0 + 380, 28, a=a)
        meteor(c, lerp(x0 + 120, x0 + 420, q), lerp(y0 + 120, y0 + 330, q), math.atan2(210, 300), 200 * q + 1, a=a)
        if q >= 1:
            label(c, "BURNS UP ABOUT 100 KM HIGH", x0 + w / 2, y0 + 110, 32, a=a, col=RED)
            label(c, "UP TO 70 KM A SECOND", x0 + w / 2, y0 + 160, 28, a=a)

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t
    hg = B_(s, "hug")
    bob = dog_bob(s, mouth(s, "bruno"))
    hugging = t >= hg["t0"] + 0.4
    bx = lerp(BX, BX - 120, ease(prog(t, hg["t0"] + 0.4, hg["t0"] + 1.0))) if hugging else BX
    bruno(c, s, bx, look=(-1, 0), pose="both_up" if hugging else None, jump=bounce(s, "hug", 40, 0.5))
    charms_on(c, s, bob + bounce(s, "hug", 40, 0.5), x=bx)
    kiki(c, s, KX, look=(1, 0), pose="both_up" if t >= hg["t0"] + 1.0 else None)
    if hugging:
        q = ease(prog(t, hg["t0"] + 0.8, hg["t0"] + 1.3))
        heart(c, (bx + KX) / 2, GY - 420, 40 * q + 0.1, a=q)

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

WORLD = {"intro": w_intro, "clover": w_clover, "mirror": w_mirror, "knock": w_knock, "blackcat": w_blackcat,
         "friday": w_friday, "seven": w_seven, "makeluck": w_makeluck, "pig": w_pig, "star": w_star, "outro": w_outro}

def luck_overlays(c, s):
    f = {"clover": clover_overlay, "mirror": mirror_overlay, "knock": knock_overlay, "blackcat": blackcat_overlay,
         "friday": friday_overlay, "seven": seven_overlay, "makeluck": makeluck_overlay, "pig": pig_overlay,
         "star": star_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno with his charms holding up a giant four-leaf clover: REALLY LUCKY?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "meadow", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="excited", look=(1, -0.2), pose="both_up")
    horseshoe(c, bx + 2, GY - 100, 0.6)
    for k in range(3):
        clover(c, bx - 34 + 32 * k, GY - 134, 0.35, stem=False)
    sock(c, bx + 4, GY - 350, 0.9, rot=-0.3)
    clover(c, bx + 300, GY - 460, 1.6, leaves=4)
    c.restore()
    E.paint_layer(c, "meadow", "front", camx, zoom)
    big_text(c, "4 LEAVES =", 480, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "LUCKY?!", 440, 470, 170, fill=(0.45, 0.90, 0.45), sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 LUCK SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("FOUR-LEAF CLOVER?", "clover"), ("BROKEN MIRROR?", "mirror"), ("BLACK CAT?", "cat"),
             ("FRIDAY THE 13TH?", "friday"), ("LUCKY SEVEN?", "seven"), ("SHOOTING STAR?", "star")]
E.MONTAGE_ART = montage_luck
E.TITLE_SUB = "Luck sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = luck_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "charms", "sock", "montage", "title", "card", "guess", "threeleaf", "count", "record", "stamp",
             "idiom", "pose", "price", "seven", "sweep", "knocktree", "nobook", "print", "tag", "pat", "catwalk",
             "britain", "japan", "wave", "hide", "records", "fewer", "word", "follow", "bowl", "survey", "winner",
             "sevens", "socktwirl", "paper", "message", "spot", "cookie", "mud", "german", "marzipan", "pigwant",
             "wish", "bigstar", "grain", "burn", "board_fill", "decide", "hug", "end")
E.TEXTS = dict(
    title="Is a Four-Leaf Clover Really Lucky? Luck Sayings Put to the Test 🍀",
    hook=("How rare is a four-leaf clover? Does a broken mirror bring seven years of bad luck? Is Friday the 13th "
          "really more dangerous? For Saint Patrick's Day, Kiki and Bruno put nine sayings about luck to the test, "
          "while Bruno wears every lucky charm he can find. Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: four-leaf clovers at about 1 in 5,000 and the 63-leaf Guinness record (2024), "
           "expensive old mirrors and the seven-years superstition, 'knock on wood' and 'touch wood' (Phrase Finder; "
           "Merriam-Webster), lucky black cats in Britain and Japan, the 2008 Dutch insurance study of Friday the 13th, "
           "Alex Bellos's 2014 favourite-number survey, Richard Wiseman's luck research and the newspaper test "
           "(Scientific American), 'Schwein haben' and marzipan pigs in Germany, and meteors (NASA)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #stpatricksday",
    tags=["idiom zoo", "luck sayings", "idioms", "english idioms", "learn english", "four leaf clover",
          "broken mirror", "knock on wood", "black cat", "friday the 13th", "lucky number seven",
          "make your own luck", "shooting star", "st patricks day", "superstitions", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
