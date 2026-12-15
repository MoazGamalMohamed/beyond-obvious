# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Mar 31 2027) - "Does a Cat Really Have Nine Lives? Number Sayings Put to the Test"
(1920x1080, 30 fps). It's Bruno's first birthday ("that's seven in dog years!"); Kiki tests nine sayings with numbers
in them while the party gets ready. It ends with a plate of thirteen cupcakes: a baker's dozen.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.
Checked against all earlier IZ films and the IZ daily shorts: no "cloud nine" (Feb 28 short), no "whole nine yards"
(Dec 30 film), no "seventh heaven", no "once in a blue moon", no "cats always land on their feet" saying.

Facts used (kept conservative; checked Dec 2026):
 1 A cat really has nine lives: a cat has one life; cats survive some falls well (they twist to land feet first and
   are light for their size). The number differs by language: in Spanish- and German-speaking countries, and in
   Arabic, cats have seven lives. Nobody knows for sure why nine.                                             -> MYTH
 2 One dog year equals seven human years: the American Veterinary Medical Association's rough guide: a dog's first
   year is about 15 human years, the second adds about 9, then about 4-5 a year; big dogs age faster than small ones.
                                                                                                             -> MYTH
 3 A baker's dozen is 13: yes; the usual story is that medieval bakers added a 13th loaf so they were never caught
   selling short weight under strict bread laws (the Assize of Bread and Ale, 13th-century England).         -> TRUE
 4 Humans have five senses: the five are Aristotle's list; we also sense balance, body position (proprioception),
   temperature, pain and more; scientists count at least nine, some over twenty.                             -> MYTH
 5 Two heads are better than one: Francis Galton, 1906, Plymouth livestock fair: about 800 guesses of an ox's weight;
   the middle guess was 1,207 lb, the real weight 1,198 lb (Nature, 1907). Groups often guess better than
   individuals ("wisdom of crowds").                                                                         -> TRUE
 6 Counting sheep helps you fall asleep: in a 2002 University of Oxford study (Harvey & Payne), people who pictured
   a calm, relaxing scene fell asleep about 20 minutes sooner than people told to count sheep, who did no better
   than those given no instructions.                                                                       -> MOSTLY MYTH
 7 "At sixes and sevens" comes from a dice game: most likely; Chaucer (1380s) wrote of setting the world "on six and
   seven", a risky throw in an old dice game; later it came to mean confusion.                          -> MOSTLY TRUE
 8 "The eleventh hour" comes from the end of World War One: no; it is centuries older, from a Bible parable of
   workers hired at the eleventh hour (late in the day). The 1918 armistice at 11 o'clock on 11 November made it
   famous.                                                                                                     -> MYTH
 9 "Dressed to the nines" comes from a suit made with nine yards of cloth: no evidence; nobody knows the origin;
   "to the nine(s)" meaning "to perfection" appears in 18th-century Scottish writing (Robert Burns, 1787).   -> MYTH
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_number_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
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

SLUG = "IdiomZoo_Number_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: a brand new film. See you there!"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
DGREEN = (0.18, 0.52, 0.24)
BLUE = (0.30, 0.52, 0.92)
PINK = (0.98, 0.62, 0.72)
WOOD = (0.62, 0.42, 0.24)
BREAD = (0.88, 0.62, 0.32)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
PURPLE = (0.62, 0.45, 0.85)
WOOL = (0.97, 0.96, 0.92)
NAVY = (0.16, 0.20, 0.38)

SEGMENTS = [
    dict(key="intro", set="room", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you wearing a party hat?", "sly", pad=0.2),
        B("It's my birthday, Kiki! I'm one year old today. That's seven in dog years!", "excited", act="hat", pad=0.2),
        K("Is it, though? Let's find out. While we get your party ready, let's test nine sayings with numbers in them.",
          "wise", act="balloon", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="cat", set="town", music="Life_of_Riley", n=1, chapter="1. Nine lives",
         saying="A CAT REALLY HAS NINE LIVES", verdict="MYTH", board="A cat has nine lives", beats=[
        A("in", 0.8),
        K("Saying number one. A cat has nine lives. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! That cat over there is on life number four. I can tell.", "wise", act="point", pad=0.2),
        K("Of course, a cat has just one life, like you and me.", "wise", act="one", chip="ONE LIFE, LIKE US"),
        K("But cats are amazing survivors. They're light for their size, and they can twist in the air to land on their feet.",
          "happy", chip="AMAZING SURVIVORS"),
        K("And here's a surprise. The number isn't nine everywhere. In Spain and Germany, and in Arabic, a cat has seven lives.",
          "sly", act="seven", chip="IN SPAIN: 7 LIVES"),
        K("Nobody knows for sure why English picked nine. It's an old saying, and the reason got lost.", "wise",
          chip="WHY NINE? NOBODY KNOWS"),
        K("Twisting to land on their feet isn't something kittens are born doing. They learn it by about seven weeks old.",
          "happy", chip="LEARNED BY 7 WEEKS"),
        B("So in Spain, cats lose two lives just by crossing the border.", "shock", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone has nine lives, they keep surviving dangers that should have stopped them.", "wise",
          act="idiom", idiom=("have nine lives", "keep surviving danger")),
        A("out", 0.9),
    ]),
    dict(key="dog", set="meadow", music="Quirky_Dog", n=2, chapter="2. Dog years",
         saying="ONE DOG YEAR EQUALS SEVEN HUMAN YEARS", verdict="MYTH", board="One dog year = seven human years",
         beats=[
        A("in", 0.8),
        K("Saying number two. Your birthday one. One dog year equals seven human years. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm seven today. I can feel it in my knees.", "wise", act="knees", pad=0.2),
        K("Vets say it's not that simple. A dog grows up very fast in its first year. One year old is like a fifteen year old human.",
          "wise", act="first", chip="YEAR 1 = ABOUT 15"),
        K("The second year adds about nine more. After that, it's about four or five human years for each dog year.",
          "happy", act="later", chip="THEN ABOUT 4 TO 5 A YEAR"),
        K("And size matters. Big dogs get old faster than small dogs.", "sly", act="size", chip="BIG DOGS AGE FASTER"),
        B("So I'm not seven. I'm fifteen. I'm a teenager!", "excited", act="teen", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you haven't seen someone for donkey's years, you haven't seen them for a very long time.", "wise",
          act="idiom", idiom=("for donkey's years", "for a very long time")),
        A("out", 0.9),
    ]),
    dict(key="baker", set="kitchen", music="Fluffing_a_Duck", n=3, chapter="3. A baker's dozen",
         saying="A BAKER'S DOZEN IS THIRTEEN", verdict="TRUE", board="A baker's dozen is thirteen", beats=[
        A("in", 0.8),
        K("Saying number three. A baker's dozen isn't twelve. It's thirteen. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! A dozen is twelve. Even bakers can count.", "wise", act="count", pad=0.2),
        K("It's true. And the usual story goes back over seven hundred years, to strict bread laws in England.", "wise",
          act="law", chip="OLD BREAD LAWS"),
        K("If a baker sold bread that weighed too little, they could be fined, or worse.", "sly", act="fine",
          chip="TOO LIGHT? A BIG FINE"),
        K("So to be safe, bakers threw in one extra loaf with every twelve. Twelve plus one: thirteen.", "happy",
          act="extra", chip="12 + 1 = 13"),
        K("And why count in twelves at all? Twelve splits evenly into halves, thirds and quarters. Very handy for sharing.",
          "wise", chip="12 SPLITS EVENLY"),
        B("I'd like a baker's dozen of cupcakes, please. For my birthday.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So a baker's dozen just means thirteen.", "wise", act="idiom", idiom=("a baker's dozen", "thirteen")),
        A("out", 0.9),
    ]),
    dict(key="senses", set="day", music="Investigations", n=4, chapter="4. Five senses",
         saying="HUMANS HAVE FIVE SENSES", verdict="MYTH", board="Humans have five senses", beats=[
        A("in", 0.8),
        K("Saying number four. People have five senses. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Seeing, hearing, smelling, tasting, and touching. And snacking.", "happy", act="five", pad=0.2),
        K("Those five come from a list made by the Greek thinker Aristotle, over two thousand years ago.", "wise",
          act="list", chip="ARISTOTLE'S LIST"),
        K("But you have more. Close your eyes and touch your nose. You can, because you sense where your body is.", "happy",
          act="nose", chip="WHERE YOUR BODY IS"),
        K("You also sense balance, heat and cold, and pain. Scientists count at least nine senses. Some say over twenty.",
          "sly", act="more", chip="AT LEAST 9 SENSES"),
        K("Some animals have senses we don't have at all. A shark can feel the tiny electric signals of a fish hiding in the sand.",
          "happy", chip="SHARKS SENSE ELECTRICITY"),
        B("Then my best sense is the one that knows when there's cake.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you have a sixth sense, you have a feeling about something you can't explain.", "wise",
          act="idiom", idiom=("a sixth sense", "a feeling you can't explain")),
        A("out", 0.9),
    ]),
    dict(key="heads", set="river", music="Monkeys_Spinning_Monkeys", n=5, chapter="5. Two heads",
         saying="TWO HEADS ARE BETTER THAN ONE", verdict="TRUE", board="Two heads are better than one", beats=[
        A("in", 0.8),
        K("Saying number five. Two heads are better than one. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I only have one head, and it's very good.", "wise", act="head", pad=0.2),
        K("In nineteen oh six, at a farm fair in England, about eight hundred people guessed how heavy an ox was.",
          "wise", act="ox", chip="1906: GUESS THE OX"),
        K("Most guesses were wrong. But when a scientist named Francis Galton took the middle guess, it was almost perfect.",
          "happy", act="middle", chip="THE MIDDLE GUESS"),
        K("It was off by just nine pounds, about four kilograms. Together, the crowd beat almost every expert.", "sly",
          act="nine", chip="OFF BY JUST 9 POUNDS"),
        K("There's one catch. It works best when people guess on their own first, without copying each other.",
          "wise", chip="GUESS ALONE FIRST"),
        B("Then let's ask eight hundred people how much cake I can eat.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So two heads are better than one means it helps to solve a problem together.", "wise", act="idiom",
          idiom=("two heads are better than one", "solving it together helps")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="sheep", set="dusk", music="Wallpaper", n=6, chapter="6. Counting sheep",
         saying="COUNTING SHEEP HELPS YOU FALL ASLEEP", verdict="MOSTLY_MYTH", board="Counting sheep helps you sleep",
         beats=[
        A("in", 0.8),
        K("Saying number six. Counting sheep helps you fall asleep. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! One sheep, two sheep, three. I'm wide awake. It's too exciting.", "excited", act="count", pad=0.2),
        K("In two thousand and two, scientists at Oxford University tested it on people who had trouble sleeping.",
          "wise", act="study", chip="OXFORD, 2002"),
        K("People who counted sheep fell asleep no faster than people who did nothing special.", "sly", act="nofast",
          chip="SHEEP: NO FASTER"),
        K("But people who pictured a calm place, like a beach or a waterfall, fell asleep about twenty minutes sooner.",
          "happy", act="calm", chip="A CALM PLACE: 20 MINUTES SOONER"),
        K("A cool, dark and quiet room helps too. Your body falls asleep more easily when it cools down a little.",
          "wise", chip="COOL, DARK, QUIET"),
        B("Then tonight I'll picture a beach. Made of cake.", "happy", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you sleep like a log, you sleep very deeply, without moving.", "wise", act="idiom",
          idiom=("sleep like a log", "sleep very deeply")),
        A("out", 0.9),
    ]),
    dict(key="sixes", set="forest", music="Sneaky_Snitch", n=7, chapter="7. Sixes and sevens",
         saying="'AT SIXES AND SEVENS' COMES FROM A DICE GAME", verdict="MOSTLY_TRUE",
         board="'At sixes and sevens' comes from dice", beats=[
        A("in", 0.8),
        K("Saying number seven. The phrase at sixes and sevens comes from a game of dice. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It comes from counting your fingers and getting it wrong.", "wise", act="fingers", pad=0.2),
        K("Over six hundred years ago, the English poet Geoffrey Chaucer wrote about setting the world on six and seven.",
          "wise", act="chaucer", chip="CHAUCER, 1380s"),
        K("It most likely meant a very risky throw in an old dice game. Betting everything on six and seven.", "happy",
          act="dice", chip="A RISKY THROW"),
        K("Over time, being at sixes and sevens came to mean being in a muddle.", "sly", chip="LATER: A MUDDLE"),
        B("My sock drawer is at sixes and sevens. And eights.", "happy", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if you're at sixes and sevens, you're confused, and everything's in a mess.", "wise", act="idiom",
          idiom=("at sixes and sevens", "confused, in a mess")),
        A("out", 0.9),
    ]),
    dict(key="eleven", set="town", music="Investigations", n=8, chapter="8. The eleventh hour",
         saying="'THE ELEVENTH HOUR' COMES FROM THE END OF WORLD WAR ONE", verdict="MYTH",
         board="'The eleventh hour' comes from 1918", beats=[
        A("in", 0.8),
        K("Saying number eight. The phrase the eleventh hour comes from the end of the First World War. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Everybody knows that. I think.", "wise", act="clock", pad=0.2),
        K("The war did stop at eleven o'clock, on the eleventh of November, nineteen eighteen. And that made the phrase famous.",
          "wise", act="armistice", chip="11 O'CLOCK, 11 NOVEMBER 1918"),
        K("But it's centuries older. It comes from an old story in the Bible, about workers hired at the eleventh hour, very late in the day.",
          "happy", act="bible", chip="MUCH OLDER: A BIBLE STORY"),
        K("Back then, the day was counted from sunrise. So the eleventh hour was close to the end of the working day.",
          "sly", act="day", chip="ALMOST THE END OF THE DAY"),
        K("And every year on that day, many countries still go quiet for two minutes at eleven o'clock, to remember.",
          "wise", chip="TWO MINUTES OF SILENCE"),
        B("Then I'll do all my chores at the eleventh hour. That's tradition.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if something happens at the eleventh hour, it happens at the last possible moment.", "wise",
          act="idiom", idiom=("at the eleventh hour", "at the last possible moment")),
        A("out", 0.9),
    ]),
    dict(key="nines", set="room", music="Fluffing_a_Duck", n=9, chapter="9. Dressed to the nines",
         saying="'DRESSED TO THE NINES' MEANS A SUIT MADE WITH NINE YARDS OF CLOTH", verdict="MYTH",
         board="'Dressed to the nines' = nine yards of cloth", beats=[
        A("in", 0.8),
        K("And saying number nine. Dressed to the nines comes from fancy suits, made with nine yards of cloth. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! My party suit needs at least nine yards. Mostly for the tail.", "excited", act="suit", pad=0.2),
        K("It's a fun story, but there's no proof of it at all. Nobody really knows where the phrase comes from.", "wise",
          act="noproof", chip="NO PROOF"),
        K("What we do know is that, about two hundred and fifty years ago, Scottish writers used to the nine to mean perfectly.",
          "happy", act="scots", chip="1700s: 'TO THE NINE' = PERFECTLY"),
        K("Like the poet Robert Burns, in seventeen eighty seven. So dressed to the nines just means dressed perfectly.",
          "sly", act="burns", chip="ROBERT BURNS, 1787"),
        B("Then I'm dressed to the nines. My hat is perfect.", "excited", act="pose", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're dressed to the nines, you're wearing your very fanciest clothes.", "wise", act="idiom",
          idiom=("dressed to the nines", "in your fanciest clothes")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="room", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's two true, one mostly true, one mostly myth, and five myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got one of them.", "sly", pad=0.3),
        A("last", 0.6),
        K("Happy birthday, Bruno! Here are your cupcakes. Count them.", "happy", act="cakes", pad=0.2),
        B("Eleven, twelve, thirteen. A baker's dozen! Best birthday ever.", "excited", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "hat": [("sparkle", 0.2, 0.5)], "balloon": [("plop", 0.3, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "point": [("boing", 0.2, 0.4)], "one": [("ding", 0.3, None)], "seven": [("swish", 0.3, None)],
    "knees": [("boing", 0.2, 0.4)], "first": [("whoosh", 0.3, 0.4)], "later": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "size": [("dundun", 0.2, None)], "teen": [("sparkle", 0.2, 0.5)],
    "count": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)], "law": [("tock", 0.3, None), ("tock", 0.6, None)],
    "fine": [("dundun", 0.2, None)], "extra": [("plop", 0.3, None)],
    "five": [("tick2", 0.2 + 0.25 * i, None) for i in range(5)], "list": [("swish", 0.3, None)],
    "nose": [("boing", 0.4, 0.4)], "more": [("sparkle", 0.3, 0.5)],
    "head": [("boing", 0.2, 0.4)], "ox": [("ding", 0.3, None)], "middle": [("whoosh", 0.3, 0.4)], "nine": [("ding", 0.4, None)],
    "follow": [("sparkle", 0.2, 0.5)], "study": [("ding", 0.3, None)], "nofast": [("dundun", 0.2, None)],
    "calm": [("sparkle", 0.3, 0.5)], "fingers": [("boing", 0.2, 0.4)], "chaucer": [("swish", 0.3, None)],
    "dice": [("plop", 0.3, None), ("plop", 0.55, None)], "clock": [("tock", 0.3, None)],
    "armistice": [("ding", 0.3, None)], "bible": [("swish", 0.3, None)], "day": [("whoosh", 0.3, 0.4)],
    "suit": [("boing", 0.2, 0.4)], "noproof": [("dundun", 0.2, None)], "scots": [("swish", 0.3, None)],
    "burns": [("ding", 0.3, None)], "pose": [("sparkle", 0.2, 0.5)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "cakes": [("sparkle", 0.2, 0.6)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props (world space unless noted)
def party_hat(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-46, 0); c.line_to(0, -120); c.line_to(46, 0); c.close_path()
    c.set_source_rgba(*PURPLE, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k, col in enumerate((GOLD, PINK)):
        c.move_to(-34 + 12 * k, -26 - 34 * k); c.line_to(34 - 12 * k, -26 - 34 * k)
        c.set_source_rgba(*col, a); c.set_line_width(10); c.stroke()
    c.arc(0, -124, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def hat_on(c, bob, x=BX, jump=0.0):
    party_hat(c, x + 6, GY - 330 + bob + jump, 0.8)

def balloon(c, x, y, s=1.0, a=1.0, col=PINK, txt=None, T=0.0):
    c.save(); c.translate(x, y + 6 * math.sin(T * 1.7 + x)); c.scale(s, s)
    c.move_to(0, 60); c.curve_to(10, 120, -10, 160, 0, 220); c.set_source_rgba(*INK, a * 0.7); c.set_line_width(2); c.stroke()
    ell(c, 0, 0, 52, 62); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    ell(c, -18, -22, 10, 16); c.set_source_rgba(1, 1, 1, 0.45 * a); c.fill()
    if txt: label(c, txt, 0, 22, 64, a=a, col=(1, 1, 1))
    c.restore()

def cupcake(c, x, y, s=1.0, a=1.0, col=PINK, candle=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-30, -40); c.line_to(30, -40); c.line_to(22, 0); c.line_to(-22, 0); c.close_path()
    c.set_source_rgba(0.95, 0.72, 0.45, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.move_to(-36, -40); c.curve_to(-36, -80, 36, -80, 36, -40); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.arc(0, -78, 8, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.15, 0.2, a); c.fill()
    if candle:
        c.rectangle(-4, -118, 8, 36); c.set_source_rgba(0.4, 0.7, 0.95, a); c.fill()
        ell(c, 0, -126, 6, 10); c.set_source_rgba(1.0, 0.75, 0.2, a); c.fill()
    c.restore()

def loaf(c, x, y, s=1.0, a=1.0, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, 0); c.curve_to(-56, -60, 56, -60, 50, 0); c.close_path()
    c.set_source_rgba(*BREAD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in (-1, 0, 1):
        c.move_to(k * 22 - 8, -38); c.line_to(k * 22 + 8, -22); c.set_source_rgba(0.70, 0.45, 0.20, a); c.set_line_width(4); c.stroke()
    if glow > 0:
        c.arc(0, -24, 70, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 0.25 * glow * a); c.fill()
    c.restore()

def sheep(c, x, y, s=1.0, a=1.0, T=0.0, jump=0.0):
    c.save(); c.translate(x, y - jump); c.scale(s, s)
    for (dx, dy, r) in ((-30, -50, 30), (0, -62, 34), (30, -50, 30), (-16, -30, 30), (18, -30, 30)):
        c.arc(dx, dy, r, 0, 2 * math.pi); c.set_source_rgba(*WOOL, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    ell(c, -60, -52, 20, 24); c.set_source_rgba(0.25, 0.22, 0.22, a); c.fill()
    c.arc(-66, -56, 3.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    for dx in (-24, 24):
        c.move_to(dx, -10); c.line_to(dx, 18); c.set_source_rgba(0.25, 0.22, 0.22, a); c.set_line_width(7); c.stroke()
    c.restore()

def die(c, x, y, s=1.0, a=1.0, n=6, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -40, -40, 80, 80, 14); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    for (px, py) in P[n]:
        c.arc(px * 20, py * 20, 7, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def clock(c, x, y, r=60, a=1.0, hour=11, minute=0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(3, r * 0.07)); c.stroke()
    for k in range(12):
        ang = k * math.pi / 6
        c.move_to(x + r * 0.80 * math.sin(ang), y - r * 0.80 * math.cos(ang)); c.line_to(x + r * 0.92 * math.sin(ang), y - r * 0.92 * math.cos(ang))
        c.set_line_width(max(2, r * 0.04)); c.stroke()
    ha = (hour % 12 + minute / 60.0) * math.pi / 6; ma = minute * math.pi / 30
    c.move_to(x, y); c.line_to(x + r * 0.5 * math.sin(ha), y - r * 0.5 * math.cos(ha)); c.set_line_width(max(4, r * 0.09)); c.stroke()
    c.move_to(x, y); c.line_to(x + r * 0.75 * math.sin(ma), y - r * 0.75 * math.cos(ma)); c.set_line_width(max(3, r * 0.06)); c.stroke()

def ox(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -150, 220, 110, 50); c.set_source_rgba(0.55, 0.38, 0.26, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for dx in (-80, -40, 50, 90):
        c.rectangle(dx - 10, -50, 20, 50); c.set_source_rgba(0.45, 0.30, 0.20, a); c.fill()
    rrect(c, -170, -170, 80, 80, 26); c.set_source_rgba(0.60, 0.42, 0.30, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.move_to(-160, -168); c.curve_to(-190, -200, -200, -170, -205, -200); c.move_to(-100, -168); c.curve_to(-70, -200, -60, -170, -55, -200)
    c.set_source_rgba(0.95, 0.92, 0.82, a); c.set_line_width(9); c.stroke()
    c.arc(-150, -140, 5, 0, 2 * math.pi); c.arc(-112, -140, 5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def scroll(c, x, y, w=260, h=160, a=1.0):
    rrect(c, x - w / 2, y - h / 2, w, h, 12); c.set_source_rgba(*PAPER, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in range(4):
        c.move_to(x - w / 2 + 30, y - h / 2 + 40 + 28 * k); c.line_to(x + w / 2 - 30 - 30 * (k % 2), y - h / 2 + 40 + 28 * k)
        c.set_source_rgba(0.55, 0.50, 0.42, a); c.set_line_width(4); c.stroke()

def bow_tie(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        c.move_to(0, 0); c.line_to(sd * 40, -22); c.line_to(sd * 40, 22); c.close_path()
        c.set_source_rgba(0.85, 0.15, 0.25, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.arc(0, 0, 10, 0, 2 * math.pi); c.set_source_rgba(0.70, 0.10, 0.20, a); c.fill()
    c.restore()

def sense_icon(c, x, y, k, r=40, a=1.0):
    """0 eye, 1 ear, 2 nose, 3 tongue, 4 hand, 5 balance, 6 heat, 7 body position, 8 pain."""
    c.save(); c.translate(x, y)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.set_source_rgba(*INK, a); c.set_line_width(3)
    if k == 0:
        ell(c, 0, 0, r * 0.6, r * 0.35); c.stroke(); c.arc(0, 0, r * 0.2, 0, 2 * math.pi); c.fill()
    elif k == 1:
        c.arc(0, -r * 0.1, r * 0.4, math.pi * 1.1, math.pi * 2.4); c.stroke()
    elif k == 2:
        c.move_to(-r * 0.1, -r * 0.5); c.line_to(r * 0.25, r * 0.3); c.line_to(-r * 0.2, r * 0.3); c.stroke()
    elif k == 3:
        ell(c, 0, r * 0.1, r * 0.3, r * 0.45); c.set_source_rgba(0.95, 0.45, 0.55, a); c.fill()
    elif k == 4:
        for f in range(4):
            c.rectangle(-r * 0.4 + f * r * 0.22, -r * 0.55, r * 0.14, r * 0.6); c.fill()
        c.rectangle(-r * 0.42, 0, r * 0.84, r * 0.4); c.fill()
    elif k == 5:
        c.move_to(-r * 0.6, r * 0.2); c.line_to(r * 0.6, -r * 0.2); c.stroke(); c.arc(0, 0, r * 0.12, 0, 2 * math.pi); c.fill()
    elif k == 6:
        rrect(c, -r * 0.12, -r * 0.6, r * 0.24, r * 0.9, r * 0.12); c.stroke(); c.arc(0, r * 0.4, r * 0.2, 0, 2 * math.pi)
        c.set_source_rgba(0.9, 0.3, 0.25, a); c.fill()
    elif k == 7:
        c.arc(0, -r * 0.45, r * 0.14, 0, 2 * math.pi); c.fill()
        c.move_to(0, -r * 0.3); c.line_to(0, r * 0.2); c.move_to(-r * 0.4, -r * 0.1); c.line_to(r * 0.4, -r * 0.25)
        c.move_to(0, r * 0.2); c.line_to(-r * 0.3, r * 0.6); c.move_to(0, r * 0.2); c.line_to(r * 0.3, r * 0.6); c.stroke()
    else:
        c.move_to(-r * 0.1, -r * 0.6); c.line_to(r * 0.2, -r * 0.05); c.line_to(-r * 0.15, r * 0.05); c.line_to(r * 0.1, r * 0.6)
        c.set_source_rgba(0.9, 0.3, 0.25, a); c.set_line_width(6); c.stroke()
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

def simple_world(draw):
    def w(c, s):
        camx, zoom = cam_base(s, 0, 1.0)
        return camx, zoom, lambda: draw(c, s)
    return w

def _bruno(c, s, look=(-1, 0), pose=None, mood=None, jump=0.0, x=BX):
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, x, look=look, pose=pose, mood=mood, jump=jump)
    hat_on(c, bob, x=x, jump=jump)

# ---------- intro (room)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    T = s.T
    hb = B_(s, "hat")
    for k, (dx, col, txt) in enumerate(((260, PINK, "1"), (380, BLUE, None), (500, GOLD, "7?"))):
        balloon(c, BX + dx, GY - 420 - 30 * (k % 2), 0.9, a=pop(s, "balloon") if k == 2 else 1.0, col=col, txt=txt, T=T)
    _bruno(c, s, look=(1, -0.2) if during(s, "hat") else (-1, 0), pose="both_up" if during(s, "hat") else None,
           jump=bounce(s, "hat"))
    kiki(c, s, KX, look=(1, 0))

def montage_numbers(c, who, T):
    if who == "cat":
        C.cat(c, W / 2, 900, 1.3, T, pose="sit")
        label(c, "x 9?", W / 2 + 300, 600, 110, col=(1, 1, 1))
    elif who == "dog":
        IZ.dog(c, W / 2, 940, s=1.1, t=T, mood="excited", pose="both_up")
        party_hat(c, W / 2 + 6, 940 - 362, 0.88)
    elif who == "baker":
        for k in range(13):
            loaf(c, W / 2 - 480 + (k % 7) * 160, 720 + (k // 7) * 130, 1.1)
    elif who == "senses":
        for k in range(5):
            sense_icon(c, W / 2 - 400 + 200 * k, 700, k, r=80)
    elif who == "sheep":
        for k in range(3):
            sheep(c, W / 2 - 300 + 300 * k, 900, 1.8, T=T, jump=60 * abs(math.sin(T * 3 + k)))
    else:
        clock(c, W / 2, 680, 220, hour=11, minute=0)

# ---------- 1 cat (town)
def _w_cat(c, s):
    T = s.T
    pt = during(s, "point")
    C.cat(c, BX + 330, GY, 0.62, T, pose="sit", look=(-1, 0.2))
    _bruno(c, s, look=(1, 0), pose="point" if pt else None)
    kiki(c, s, KX, look=(1, 0))

def cat_overlay(c, s):
    t = s.t
    on, sv = B_(s, "one"), B_(s, "seven")
    if not (on["t0"] <= t < sv["t1"] + 4.0): return
    a = win(s, "one", "seven", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "HOW MANY LIVES?", PURPLE)
    if t < sv["t0"]:
        q = ease(prog(t, on["t0"] + 0.3, on["t0"] + 1.6))
        for k in range(9):
            fade = 1.0 if k == 0 else (1 - q)
            heart(c, x0 + 110 + (k % 5) * 110, y0 + 170 + (k // 5) * 110, 34, a=a * fade)
        label(c, "9 LIVES?" if q < 0.5 else "JUST ONE", x0 + w / 2, y0 + 400, 40, a=a, col=RED if q >= 0.5 else INK)
    else:
        q = ease(prog(t, sv["t0"] + 0.2, sv["t0"] + 0.8))
        rows = (("ENGLISH", "9"), ("SPANISH", "7"), ("GERMAN", "7"), ("ARABIC", "7"))
        for k, (lang, n) in enumerate(rows):
            yy = y0 + 130 + 70 * k
            label(c, lang, x0 + 220, yy + 14, 36, a=a * q)
            label(c, n + " LIVES", x0 + 470, yy + 14, 38, a=a * q, col=RED if n == "9" else DGREEN)

# ---------- 2 dog years (meadow)
def _w_dog(c, s):
    kn, tn = during(s, "knees"), during(s, "teen")
    _bruno(c, s, look=(1, 0.3) if kn else (-1, 0), pose="chin" if kn else ("both_up" if tn else None),
           jump=bounce(s, "teen", 60, 0.5))
    kiki(c, s, KX, look=(1, 0))

def dog_overlay(c, s):
    t = s.t
    fi, la, sz = B_(s, "first"), B_(s, "later"), B_(s, "size")
    if not (fi["t0"] <= t < sz["t1"] + 3.0): return
    a = win(s, "first", "size", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DOG YEARS (ROUGH GUIDE)", BLUE)
    if t < sz["t0"]:
        pts = ((1, 15), (2, 24), (3, 28), (4, 32), (5, 36))
        n = 1 if t < la["t0"] else 1 + int(clamp(prog(t, la["t0"] + 0.3, la["t0"] + 2.0)) * 4.0 + 0.0001)
        for k, (dy, hy) in enumerate(pts[:n]):
            bx = x0 + 100 + 115 * k; bh = 6.5 * hy
            rrect(c, bx - 34, y0 + 380 - bh, 68, bh, 10); c.set_source_rgba(*BLUE, a); c.fill()
            label(c, str(hy), bx, y0 + 370 - bh, 34, a=a)
            label(c, "DOG %d" % dy, bx, y0 + 420, 26, a=a)
        label(c, "IN HUMAN YEARS", x0 + w / 2, y0 + 110, 30, a=a, col=BLUE)
    else:
        q = ease(prog(t, sz["t0"] + 0.2, sz["t0"] + 0.8))
        IZ.dog(c, x0 + 190, y0 + 380, s=0.35, t=s.T, mood="happy")
        IZ.dog(c, x0 + 470, y0 + 390, s=0.62, t=s.T, mood="happy")
        label(c, "SMALL: AGES SLOWER", x0 + 190, y0 + 130, 28, a=a * q, col=DGREEN)
        label(c, "BIG: AGES FASTER", x0 + 470, y0 + 130, 28, a=a * q, col=RED)

# ---------- 3 baker's dozen (kitchen)
def _w_baker(c, s):
    cn = during(s, "count")
    for k in range(3):
        loaf(c, BX + 270 + 90 * k, GY - 4, 0.8)
    _bruno(c, s, look=(1, 0.3) if cn else (-1, 0), pose="point" if cn else None)
    kiki(c, s, KX, look=(1, 0))

def baker_overlay(c, s):
    t = s.t
    lw, fn, ex = B_(s, "law"), B_(s, "fine"), B_(s, "extra")
    if not (lw["t0"] <= t < ex["t1"] + 3.0): return
    a = win(s, "law", "extra", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "THE BAKER'S DOZEN", WOOD)
    if t < fn["t0"]:
        q = ease(prog(t, lw["t0"] + 0.2, lw["t0"] + 0.8))
        scroll(c, x0 + w / 2, y0 + 230, 340, 200, a=a * q)
        label(c, "1200s ENGLAND: BREAD LAWS", x0 + w / 2, y0 + 400, 32, a=a * q)
    elif t < ex["t0"]:
        q = ease(prog(t, fn["t0"] + 0.2, fn["t0"] + 0.8))
        loaf(c, x0 + 220, y0 + 300, 1.4, a=a)
        c.set_source_rgba(*WOOD, a * q); c.set_line_width(14); c.set_line_cap(1)
        c.move_to(x0 + 400, y0 + 300); c.line_to(x0 + 480, y0 + 200); c.stroke()
        rrect(c, x0 + 440, y0 + 160, 100, 56, 10); c.set_source_rgba(*WOOD, a * q); c.fill()
        label(c, "TOO LIGHT = FINE", x0 + w / 2, y0 + 400, 34, a=a * q, col=RED)
    else:
        q = ease(prog(t, ex["t0"] + 0.2, ex["t0"] + 1.6))
        for k in range(12):
            loaf(c, x0 + 90 + (k % 6) * 96, y0 + 200 + (k // 6) * 90, 0.75, a=a)
        loaf(c, x0 + w / 2, y0 + 380 - 30 * (1 - q), 0.9, a=a * q, glow=q)
        label(c, "12 + 1 = 13", x0 + w / 2, y0 + 120, 40, a=a * q, col=WOOD)

# ---------- 4 senses (day)
def _w_senses(c, s):
    fv, ns = during(s, "five"), during(s, "nose")
    _bruno(c, s, look=(-1, 0) if not fv else (1, -0.2), pose="chin" if ns else ("both_up" if fv else None))
    kiki(c, s, KX, look=(1, 0), pose="point" if ns else None)

def senses_overlay(c, s):
    t = s.t
    ls, ns, mo = B_(s, "list"), B_(s, "nose"), B_(s, "more")
    if not (ls["t0"] <= t < mo["t1"] + 3.0): return
    a = win(s, "list", "more", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "HOW MANY SENSES?", BLUE)
    n = 5
    if t >= ns["t0"]: n = 7
    if t >= mo["t0"]: n = 5 + int(clamp(prog(t, mo["t0"] + 0.2, mo["t0"] + 1.6)) * 4)
    for k in range(n):
        q = 1.0 if k < 5 else ease(prog(t, (ns if k < 7 else mo)["t0"] + 0.2 + 0.25 * (k - 5), (ns if k < 7 else mo)["t0"] + 0.6 + 0.25 * (k - 5)))
        sense_icon(c, x0 + 110 + (k % 5) * 110, y0 + 170 + (k // 5) * 120, k if k < 5 else (7 if k == 5 else (5 if k == 6 else (6 if k == 7 else 8))), r=42, a=a * q)
    label(c, "ARISTOTLE: 5" if n == 5 else "AT LEAST %d" % n, x0 + w / 2, y0 + 420, 38, a=a, col=INK if n == 5 else DGREEN)

# ---------- 5 two heads (river)
def _w_heads(c, s):
    hd = during(s, "head")
    _bruno(c, s, look=(1, -0.3) if hd else (-1, 0), pose="chin" if hd else None)
    kiki(c, s, KX, look=(1, 0))

def heads_overlay(c, s):
    t = s.t
    ox_, md, nn = B_(s, "ox"), B_(s, "middle"), B_(s, "nine")
    if not (ox_["t0"] <= t < nn["t1"] + 3.0): return
    a = win(s, "ox", "nine", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "GUESS THE OX (1906)", DGREEN)
    if t < md["t0"]:
        q = ease(prog(t, ox_["t0"] + 0.2, ox_["t0"] + 0.8))
        ox(c, x0 + w / 2 + 40, y0 + 380, 1.2, a=a * q)
        label(c, "ABOUT 800 GUESSES", x0 + w / 2, y0 + 120, 36, a=a * q)
    else:
        rnd = random.Random(7)
        lo, hi = 800, 1600
        bx0, bx1 = x0 + 60, x0 + w - 60
        for k in range(60):
            v = rnd.gauss(1207, 160)
            xx = lerp(bx0, bx1, clamp((v - lo) / (hi - lo)))
            c.arc(xx, y0 + 200 + rnd.uniform(-50, 50), 7, 0, 2 * math.pi); c.set_source_rgba(*GREY, a); c.fill()
        xm = lerp(bx0, bx1, (1207 - lo) / (hi - lo))
        c.move_to(xm, y0 + 120); c.line_to(xm, y0 + 290); c.set_source_rgba(*BLUE, a); c.set_line_width(5); c.stroke()
        label(c, "MIDDLE GUESS: 1,207 LB", x0 + w / 2, y0 + 340, 34, a=a, col=BLUE)
        if t >= nn["t0"]:
            q = ease(prog(t, nn["t0"] + 0.2, nn["t0"] + 0.8))
            label(c, "REAL OX: 1,198 LB", x0 + w / 2, y0 + 395, 34, a=a * q, col=RED)

# ---------- 6 counting sheep (dusk)
def _w_sheep(c, s):
    T = s.T
    cn = during(s, "count")
    if cn:
        for k in range(3):
            ph = (T * 0.8 + k / 3) % 1
            sheep(c, BX + 260 + 320 * ph, GY, 0.7, T=T, jump=80 * math.sin(math.pi * ph), a=math.sin(math.pi * ph))
    _bruno(c, s, look=(1, -0.2) if cn else (-1, 0), mood="excited" if cn else None)
    kiki(c, s, KX, look=(1, 0))

def sheep_overlay(c, s):
    t = s.t; T = s.T
    st, nf, cl = B_(s, "study"), B_(s, "nofast"), B_(s, "calm")
    if not (st["t0"] <= t < cl["t1"] + 3.0): return
    a = win(s, "study", "calm", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "THE SLEEP TEST (OXFORD, 2002)", NAVY)
    if t < cl["t0"]:
        sheep(c, x0 + 200, y0 + 330, 1.2, a=a, T=T, jump=30 * abs(math.sin(T * 3)))
        label(c, "COUNTING SHEEP", x0 + 200, y0 + 400, 30, a=a)
        if t >= nf["t0"]:
            q = ease(prog(t, nf["t0"] + 0.2, nf["t0"] + 0.8))
            label(c, "= NO FASTER", x0 + 470, y0 + 260, 40, a=a * q, col=RED)
    else:
        q = ease(prog(t, cl["t0"] + 0.2, cl["t0"] + 0.8))
        c.save(); rrect(c, x0 + 20, y0 + 60, w - 40, h - 80, 20); c.clip()
        c.rectangle(x0, y0 + 60, w, 200); c.set_source_rgba(0.55, 0.80, 0.98, a * q); c.fill()
        c.rectangle(x0, y0 + 260, w, 80); c.set_source_rgba(0.25, 0.55, 0.85, a * q); c.fill()
        c.rectangle(x0, y0 + 340, w, 100); c.set_source_rgba(0.95, 0.85, 0.60, a * q); c.fill()
        c.arc(x0 + w - 130, y0 + 140, 40, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.85, 0.30, a * q); c.fill()
        c.restore()
        label(c, "A CALM BEACH: ABOUT 20 MIN SOONER", x0 + w / 2, y0 + 120, 30, a=a * q, col=NAVY)

# ---------- 7 sixes and sevens (forest)
def _w_sixes(c, s):
    T = s.T
    fg = during(s, "fingers")
    _bruno(c, s, look=(1, -0.3) if fg else (-1, 0), pose="both_up" if fg else None, mood="shock" if fg else None)
    kiki(c, s, KX, look=(1, 0))

def sixes_overlay(c, s):
    t = s.t; T = s.T
    ch, dc = B_(s, "chaucer"), B_(s, "dice")
    if not (ch["t0"] <= t < dc["t1"] + 4.0): return
    a = win(s, "chaucer", "dice", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "WHERE IT CAME FROM", PURPLE)
    if t < dc["t0"]:
        q = ease(prog(t, ch["t0"] + 0.2, ch["t0"] + 0.8))
        scroll(c, x0 + w / 2, y0 + 230, 380, 200, a=a * q)
        label(c, "'ON SIX AND SEVEN'", x0 + w / 2, y0 + 380, 38, a=a * q, col=PURPLE)
        label(c, "CHAUCER, 1380s", x0 + w / 2, y0 + 420, 28, a=a * q)
    else:
        q = ease(prog(t, dc["t0"] + 0.2, dc["t0"] + 1.0))
        die(c, x0 + 230, y0 + 250 - 60 * math.sin(math.pi * q), 1.5, a=a, n=6, rot=(1 - q) * 3.0)
        die(c, x0 + 430, y0 + 250 - 60 * math.sin(math.pi * q), 1.5, a=a, n=5, rot=-(1 - q) * 3.0)
        label(c, "A RISKY THROW", x0 + w / 2, y0 + 400, 38, a=a * q, col=RED)

# ---------- 8 eleventh hour (town)
def _w_eleven(c, s):
    ck = during(s, "clock")
    clock(c, BX + 330, GY - 380, 70)
    _bruno(c, s, look=(1, -0.5) if ck else (-1, 0), pose="point" if ck else None)
    kiki(c, s, KX, look=(1, 0))

def eleven_overlay(c, s):
    t = s.t
    am, bb, dy = B_(s, "armistice"), B_(s, "bible"), B_(s, "day")
    if not (am["t0"] <= t < dy["t1"] + 3.0): return
    a = win(s, "armistice", "day", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "THE ELEVENTH HOUR", RED)
    if t < bb["t0"]:
        q = ease(prog(t, am["t0"] + 0.2, am["t0"] + 0.8))
        clock(c, x0 + 200, y0 + 250, 110, a=a * q, hour=11)
        label(c, "11 NOV 1918", x0 + 470, y0 + 230, 40, a=a * q)
        label(c, "11 O'CLOCK", x0 + 470, y0 + 290, 40, a=a * q, col=RED)
    elif t < dy["t0"]:
        q = ease(prog(t, bb["t0"] + 0.2, bb["t0"] + 0.8))
        scroll(c, x0 + w / 2, y0 + 230, 380, 200, a=a * q)
        label(c, "MUCH OLDER: A BIBLE STORY", x0 + w / 2, y0 + 400, 34, a=a * q, col=RED)
    else:
        q = clamp(prog(t, dy["t0"] + 0.3, dy["t0"] + 3.5))
        x1, x2, yb = x0 + 70, x0 + w - 70, y0 + 300
        c.move_to(x1, yb); c.line_to(x2, yb); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for k in range(13):
            xx = lerp(x1, x2, k / 12.0)
            c.move_to(xx, yb - 10); c.line_to(xx, yb + 10); c.stroke()
        label(c, "SUNRISE", x1 + 40, yb + 50, 26, a=a); label(c, "SUNSET", x2 - 40, yb + 50, 26, a=a)
        xs = lerp(x1, x2, 11 / 12.0 * q)
        c.arc(xs, yb - 50, 26, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.25, a); c.fill()
        if q > 0.95:
            label(c, "HOUR 11", xs, yb - 100, 34, a=a, col=RED)

# ---------- 9 dressed to the nines (room)
def _w_nines(c, s):
    st, ps = during(s, "suit"), during(s, "pose")
    bob = dog_bob(s, mouth(s, "bruno"))
    _bruno(c, s, look=(1, -0.2) if (st or ps) else (-1, 0), pose="present" if ps else (None if not st else "both_up"),
           jump=bounce(s, "pose", 40, 0.5))
    bow_tie(c, BX + 2, GY - 140 + bob + bounce(s, "pose", 40, 0.5), 0.9)
    kiki(c, s, KX, look=(1, 0))

def nines_overlay(c, s):
    t = s.t
    npf, sc_, bu = B_(s, "noproof"), B_(s, "scots"), B_(s, "burns")
    if not (npf["t0"] <= t < bu["t1"] + 3.0): return
    a = win(s, "noproof", "burns", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "TO THE NINES", PURPLE)
    if t < sc_["t0"]:
        q = ease(prog(t, npf["t0"] + 0.2, npf["t0"] + 0.8))
        rrect(c, x0 + 160, y0 + 160, 340, 160, 20); c.set_source_rgba(0.35, 0.30, 0.55, a); c.fill()
        label(c, "9 YARDS OF CLOTH?", x0 + w / 2, y0 + 250, 40, a=a, col=(1, 1, 1))
        c.move_to(x0 + 140, y0 + 140); c.line_to(x0 + 520, y0 + 340); c.move_to(x0 + 520, y0 + 140); c.line_to(x0 + 140, y0 + 340)
        c.set_source_rgba(*RED, a * q); c.set_line_width(12); c.stroke()
        label(c, "NO PROOF", x0 + w / 2, y0 + 410, 38, a=a * q, col=RED)
    else:
        q = ease(prog(t, sc_["t0"] + 0.2, sc_["t0"] + 0.8))
        scroll(c, x0 + w / 2, y0 + 220, 380, 180, a=a * q)
        label(c, "'TO THE NINE' = PERFECTLY", x0 + w / 2, y0 + 370, 34, a=a * q, col=PURPLE)
        if t >= bu["t0"]:
            q2 = ease(prog(t, bu["t0"] + 0.2, bu["t0"] + 0.8))
            label(c, "ROBERT BURNS, 1787", x0 + w / 2, y0 + 415, 30, a=a * q2)

# ---------- outro (room)
def _w_outro(c, s):
    t = s.t; T = s.T
    ck, ch = B_(s, "cakes"), B_(s, "cheer")
    for k, (dx, col, txt) in enumerate(((260, PINK, "1"), (380, BLUE, None), (500, GOLD, "15"))):
        balloon(c, BX + dx, GY - 420 - 30 * (k % 2), 0.9, col=col, txt=txt, T=T)
    if t >= ck["t0"]:
        q = pop(s, "cakes")
        rrect(c, BX + 150, GY - 70, 420, 16, 8); c.set_source_rgba(*WOOD, q); c.fill()
        for k in range(13):
            row = 0 if k < 7 else 1
            cx = BX + 190 + (k if row == 0 else k - 7) * 55 + (27 if row else 0)
            cupcake(c, cx, GY - 70 - row * 70, 0.7, a=q, col=(PINK, BLUE, GOLD)[k % 3], candle=(k == 3))
    ch_on = t >= ch["t0"]
    _bruno(c, s, look=(1, 0.2) if t >= ck["t0"] else (-1, 0), pose="both_up" if ch_on else None,
           jump=bounce(s, "cheer", 50, 0.5))
    kiki(c, s, KX, look=(1, 0), pose="both_up" if ch_on else None)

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

WORLD = {"intro": w_intro, "cat": simple_world(_w_cat), "dog": simple_world(_w_dog), "baker": simple_world(_w_baker),
         "senses": simple_world(_w_senses), "heads": simple_world(_w_heads), "sheep": simple_world(_w_sheep),
         "sixes": simple_world(_w_sixes), "eleven": simple_world(_w_eleven), "nines": simple_world(_w_nines),
         "outro": simple_world(_w_outro)}

def number_overlays(c, s):
    f = {"cat": cat_overlay, "dog": dog_overlay, "baker": baker_overlay, "senses": senses_overlay,
         "heads": heads_overlay, "sheep": sheep_overlay, "sixes": sixes_overlay, "eleven": eleven_overlay,
         "nines": nines_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno in a party hat staring at a cat: NINE LIVES?!"""
    T = 1.0
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "town", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1150
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="shock", look=(1, -0.1), pose="point")
    party_hat(c, bx + 6, GY - 330, 0.8)
    C.cat(c, bx + 420, GY, 0.80, T, pose="sit", look=(-1, 0.2))
    c.restore()
    E.paint_layer(c, "town", "front", camx, zoom)
    big_text(c, "NINE", 400, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "LIVES?!", 440, 470, 170, fill=(1.0, 0.82, 0.25), sw=20)
    c.save(); c.translate(500, 600); c.rotate(math.radians(-4))
    big_text(c, "9 NUMBER SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("NINE LIVES?", "cat"), ("DOG YEARS?", "dog"), ("A BAKER'S DOZEN?", "baker"),
             ("FIVE SENSES?", "senses"), ("COUNTING SHEEP?", "sheep"), ("THE ELEVENTH HOUR?", "eleven")]
E.MONTAGE_ART = montage_numbers
E.TITLE_SUB = "Number sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = number_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "hat", "balloon", "montage", "title", "card", "guess", "stamp", "idiom", "point", "one", "seven",
             "knees", "first", "later", "size", "teen", "count", "law", "fine", "extra", "five", "list", "nose", "more",
             "head", "ox", "middle", "nine", "follow", "study", "nofast", "calm", "fingers", "chaucer", "dice",
             "clock", "armistice", "bible", "day", "suit", "noproof", "scots", "burns", "pose", "board_fill", "cakes",
             "cheer", "end")
E.TEXTS = dict(
    title="Does a Cat Really Have Nine Lives? Number Sayings Put to the Test 🔢",
    hook=("Does a cat really have nine lives? Is one dog year really seven human years? Why is a baker's dozen 13? "
          "Kiki and Bruno put nine sayings with numbers in them to the test, on Bruno's first birthday. Guess along and "
          "keep score: how many will you get right?"),
    facts=("Every fact is checked: how many lives a cat has in other languages, dog years (American Veterinary Medical "
           "Association), the baker's dozen and England's old bread laws, senses beyond Aristotle's five, Francis "
           "Galton's 1906 ox-weighing contest (Nature, 1907), the 2002 Oxford study on counting sheep (Harvey & Payne), "
           "Chaucer and 'six and seven', the Bible parable behind 'the eleventh hour' and the 1918 armistice, and "
           "'to the nine' in Robert Burns (1787)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #numbers",
    tags=["idiom zoo", "number sayings", "idioms", "english idioms", "learn english", "nine lives", "dog years",
          "baker's dozen", "five senses", "two heads are better than one", "counting sheep", "sixes and sevens",
          "eleventh hour", "dressed to the nines", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
