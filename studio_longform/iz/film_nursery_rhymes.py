# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #5 - "Is 'Ring Around the Rosie' Really About the Plague? Nursery Rhyme Secrets Put to the Test"
(1920x1080, 30 fps). Same engine and look as films #1-#4 (film_animal_sayings.py); this file supplies the script, a new
storybook-village set ("town", sets.py) + its night version, the scenes, props and texts.

Each rhyme comes with a famous "secret story"; Kiki checks whether the STORY is real (REAL / FAKE).
Facts used (kept conservative, checked against the Opies' Oxford Dictionary of Nursery Rhymes as summarised by Wikipedia,
Britannica, the Library of Congress and the Smithsonian):
 1 Ring a ring o' roses: first written down in the 1800s; the plague reading appears only after the Second World War;
   sneezing/"ashes" are missing from many early versions and the "fall" was often a curtsy.                  -> FAKE
 2 London Bridge: first bridge Roman (c. AD 50); a bridge burned in 1136; the stone bridge with houses was finished in
   1209; in 1282 winter ice broke five of its arches (Britannica).                                             -> REAL
 3 Jack and Jill = Louis XVI and Marie Antoinette (executed 1793): the rhyme was printed c. 1765.             -> FAKE
   (crown = head; "vinegar and brown paper" = an old home cure for bruises)
 4 Mary had a little lamb: Mary Sawyer of Sterling, Massachusetts raised a rejected lamb that followed her to school;
   the poem was published in 1830; Edison's 1877 phonograph test played back "Mary had a little lamb" (LoC). -> REAL
 5 Humpty Dumpty = a cannon at the 1648 siege of Colchester: no evidence, the story appears from 1996; the rhyme (printed
   1797) began as a riddle whose answer is an egg; it never says he is an egg.                              -> FAKE
 6 Oranges and Lemons: "the bells of Old Bailey" = St Sepulchre-without-Newgate, opposite Newgate prison; its execution
   hand bell (1605) was rung at midnight outside the condemned cell and is kept in the church; the "chopper" lines
   are missing from the c. 1744 print and were collected in the 1840s.                                       -> REAL
 7 Twinkle Twinkle: tune printed in France 1761 ("Ah! vous dirai-je, maman"), Mozart born 1756 wrote 12 variations in
   the early 1780s, Jane Taylor's words 1806; same tune as the alphabet song and Baa Baa Black Sheep.       -> FAKE
 8 Pop Goes the Weasel: "up and down the City Road, in and out the Eagle": the Eagle on City Road was a music hall in
   the 1800s, rebuilt as a pub in 1901, the verse is on a plaque on its wall; "pop" = 1850s slang for pawn.  -> REAL
 9 Baa Baa Black Sheep = the 1275 wool custom: printed c. 1744, no evidence of any link; black wool needs no dye. -> FAKE

  python film_nursery_rhymes.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                        # shared props (also wires itself in; overridden below)
import film_weather_sayings as W2                     # weather props + snowy set (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, win, plaster, heart
from film_weather_sayings import cloud, bucket

SLUG = "IdiomZoo_Nursery_Rhyme_Secrets"

SEGMENTS = [
    dict(key="intro", set="town", music="Monkeys_Spinning_Monkeys", chapter="Real or fake?", beats=[
        A("open", 0.5),
        B("Ring around the rosie, a pocket full of posies. Ashes, ashes, we all fall down!", "excited", act="dance", pad=0.0),
        A("flop", 0.9),
        B("Kiki! Did you know this rhyme is secretly about the plague? The ashes, the falling down. Everybody dies!",
          "shock", act="spooky", pad=0.1),
        K("That's the most famous dark secret in the whole world of nursery rhymes. But is it true?", "sly", pad=0.1),
        K("Today, we're testing the dark secrets behind nine nursery rhymes.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some secrets are real. Some are totally made up. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="rosie", set="town", music="Investigations", n=1, chapter="1. Ring around the rosie",
         saying="'RING AROUND THE ROSIE' IS ABOUT THE PLAGUE", board="Ring around the rosie: the plague",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Rhyme number one. 'Ring around the rosie' is secretly about the plague. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! The rosie is a rash, the posies hide the smell, and then: ashes, ashes, we all fall down!", "excited",
          act="actout", pad=0.0),
        A("thud", 1.0),
        K("That's the story. The Great Plague hit London in sixteen sixty-five.", "wise", act="plague", chip="LONDON, 1665"),
        K("But nobody wrote this rhyme down until the eighteen hundreds, around two hundred years later.", "wise",
          act="printed", chip="FIRST WRITTEN DOWN: 1800s"),
        K("And nobody linked it to the plague until after World War Two.", "sly", act="story",
          chip="THE PLAGUE STORY: AFTER 1945"),
        B("So who made up the scary part?", "shock", pad=0.2),
        K("Nobody knows. But lots of the oldest versions don't even have the ashes. And at the end, everyone curtsied, like a little bow.",
          "happy", act="curtsy", chip="OLDER VERSIONS: A CURTSY, NOT A FALL"),
        K("It was a dancing game. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So 'ring around the rosie' is a dancing game, not a plague song.", "wise", act="idiom",
          idiom=("Ring around the rosie", "a dancing game, not a plague song", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="bridge", set="river", music="Carefree", n=2, chapter="2. London Bridge is falling down",
         saying="'LONDON BRIDGE IS FALLING DOWN' IS ABOUT A BRIDGE THAT REALLY FELL",
         board="London Bridge: a bridge that really fell", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Rhyme number two. 'London Bridge is falling down' is about a real bridge, that really fell down. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Bridges don't just fall down. Look, I built one. It's perfectly safe.", "happy", act="build", pad=0.1),
        A("collapse", 2.2),
        B("Okay. Maybe they do.", "sad", act="rubble", pad=0.3),
        K("The first bridge here was built by the Romans, almost two thousand years ago. And London's bridges kept getting wrecked.",
          "wise", act="romans", chip="FIRST BUILT BY THE ROMANS"),
        K("In eleven thirty-six, one burned down.", "wise", act="fire", chip="1136: BURNED DOWN"),
        K("Then a huge stone bridge was built, with houses and shops right on top of it.", "happy", act="stone",
          chip="1209: A STONE BRIDGE WITH HOUSES"),
        K("And in the winter of twelve eighty-two, ice smashed five of its arches!", "happy", act="ice",
          chip="1282: ICE BREAKS FIVE ARCHES"),
        B("So London Bridge really was falling down!", "excited", pad=0.2),
        K("Again and again. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So 'London Bridge is falling down' is about a real bridge, that really kept falling.", "wise", act="idiom",
          idiom=("London Bridge is falling down", "a real bridge that really fell, again and again", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="jack", set="meadow", music="Sneaky_Snitch", n=3, chapter="3. Jack and Jill",
         saying="'JACK AND JILL' IS ABOUT A KING AND QUEEN WHO LOST THEIR HEADS",
         board="Jack and Jill: a king and queen", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Rhyme number three. 'Jack and Jill' is secretly about a king and queen who lost their heads. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Jack fell down and broke his crown. A crown! He must be a king!", "excited", act="climb", pad=0.0),
        A("tumble", 2.1),
        K("The story says Jack is King Louis the Sixteenth of France, and Jill is Queen Marie Antoinette. Both lost their heads in seventeen ninety-three.",
          "wise", act="france", chip="FRANCE, 1793"),
        K("But Jack and Jill was already printed in a book in London, around seventeen sixty-five.", "sly", act="book",
          chip="PRINTED c. 1765"),
        B("Wait. That's before the king lost his head!", "shock", pad=0.2),
        K("Almost thirty years before! A rhyme can't be about something that hasn't happened yet. Fake!", "happy",
          act="stamp", verdict="MYTH", pad=0.9),
        K("And Jack's crown is just his head. In the rhyme, he fixes it with vinegar and brown paper, an old cure for bumps.",
          "wise", act="paper", chip="CROWN = HEAD"),
        K("So 'Jack and Jill' is a silly rhyme about a bumped head, older than the story about the king.", "wise", act="idiom",
          idiom=("Jack and Jill went up the hill", "a silly rhyme, older than the story", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="lamb", set="meadow", music="Fluffing_a_Duck", n=4, chapter="4. Mary had a little lamb",
         saying="'MARY HAD A LITTLE LAMB' REALLY HAPPENED", board="Mary had a little lamb: it really happened",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Rhyme number four. 'Mary had a little lamb' really happened. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Lambs don't follow people around. Watch, I'll prove it.", "happy", act="walk", pad=0.0),
        A("follow", 2.4),
        B("Kiki. Why is there a lamb behind me?", "shock", act="notice", pad=0.2),
        K("Because it's true! About two hundred years ago, in Sterling, Massachusetts, a girl named Mary Sawyer saved a tiny lamb that its mother didn't want.",
          "wise", act="farm", chip="STERLING, MASSACHUSETTS"),
        K("It followed her everywhere. One day, it even followed her to school, and the teacher sent it outside!", "happy",
          act="school", chip="IT FOLLOWED HER TO SCHOOL"),
        K("The poem was printed in eighteen thirty.", "wise", act="poem", chip="PRINTED IN 1830"),
        K("And in eighteen seventy-seven, when Thomas Edison tested his brand new phonograph, the words it played back were: Mary had a little lamb!",
          "happy", act="edison", chip="EDISON'S PHONOGRAPH TEST, 1877"),
        K("A real girl, and a real lamb. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So 'Mary had a little lamb' is a true story from a farm in Massachusetts.", "wise", act="idiom",
          idiom=("Mary had a little lamb", "a true story from a farm in Massachusetts", "THE TRUTH")),
        B("Can I keep him?", "happy", act="keep", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="humpty", set="town", music="Quirky_Dog", n=5, chapter="5. Humpty Dumpty",
         saying="HUMPTY DUMPTY WAS REALLY A GIANT CANNON", board="Humpty Dumpty: a giant cannon",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Rhyme number five. Humpty Dumpty was really a giant cannon. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! I'm Humpty Dumpty, the mighty cannon. Nothing can knock me off this wall!", "excited", act="perch", pad=0.0),
        A("wobble", 1.9),
        K("The story says Humpty was a big cannon on a town wall, during a war in sixteen forty-eight. The wall was hit, and down it fell.",
          "wise", act="cannon", chip="THE STORY: A CANNON, 1648"),
        K("But nobody has found that story in any old book. It first shows up in the nineteen nineties.", "sly",
          act="nineties", chip="FIRST TOLD: 1990s"),
        K("Here's the real secret. Humpty Dumpty started as a riddle. Look closely. The rhyme never says what Humpty is!",
          "happy", act="riddle", chip="IT WAS A RIDDLE"),
        K("Something that sits up high, has a great fall, and can never be put back together. What is it?", "sly",
          act="think", pad=0.5),
        B("An egg!", "excited", act="egg", pad=0.3),
        K("Exactly! The answer was always an egg. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So 'Humpty Dumpty' is a riddle, and the answer is an egg.", "wise", act="idiom",
          idiom=("Humpty Dumpty sat on a wall", "a riddle, and the answer is an egg", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="bells", set="townnight", music="Investigations", n=6, chapter="6. Oranges and Lemons",
         saying="ONE BELL IN 'ORANGES AND LEMONS' REALLY RANG FOR EXECUTIONS",
         board="Oranges and Lemons: an execution bell", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Rhyme number six. 'Oranges and Lemons' is all about London's church bells. And one of them really rang for executions. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Bells are for happy things. Like dinner time!", "happy", act="dinner", pad=0.2),
        K("In the rhyme, every church bell says something. Oranges and lemons, say the bells of Saint Clement's.", "happy",
          act="chimes", chip="EVERY BELL SAYS SOMETHING"),
        K("Then: when will you pay me, say the bells of Old Bailey. That's the church of Saint Sepulchre, right across the street from London's old Newgate prison.",
          "wise", act="map", chip="ST SEPULCHRE'S, OPPOSITE NEWGATE PRISON"),
        K("In sixteen-oh-five, the church was given a hand bell. At midnight before an execution, a bellman rang it outside the prisoner's cell.",
          "sly", act="handbell", chip="1605: THE EXECUTION BELL"),
        B("That's spooky!", "shock", act="spook", pad=0.2),
        K("The scary chopper lines at the end were added later, about a hundred years after the rhyme was first printed.",
          "wise", act="later", chip="THE CHOPPER LINES CAME LATER"),
        K("But the bell is real. It's still in the church today, in a glass case. Real!", "happy", act="stamp",
          verdict="TRUE", pad=0.9),
        K("So 'Oranges and Lemons' is a song about London's real church bells, and one of them was grim.", "wise", act="idiom",
          idiom=("Oranges and lemons, say the bells", "a song about London's real church bells", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="twinkle", set="dusk", music="Wallpaper", n=7, chapter="7. Twinkle, Twinkle, Little Star",
         saying="MOZART WROTE 'TWINKLE, TWINKLE, LITTLE STAR'", board="Twinkle, Twinkle: written by Mozart",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Rhyme number seven. The great composer Mozart wrote 'Twinkle, twinkle, little star'. Real, or fake?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Only a genius could write a tune this beautiful. Listen.", "excited", act="piano", pad=0.0),
        A("plink", 3.3),
        K("Lovely. But the tune is French! It was printed in France in seventeen sixty-one, when Mozart was only five years old.",
          "happy", act="france", chip="FRANCE, 1761"),
        K("Years later, Mozart wrote twelve fancy variations on this old tune. That's where the story comes from.", "wise",
          act="mozart", chip="MOZART: 12 VARIATIONS ON IT"),
        K("And the words? An English poet, Jane Taylor, wrote them in eighteen-oh-six, years after Mozart died.", "wise",
          act="taylor", chip="THE WORDS: JANE TAYLOR, 1806"),
        B("Wait. Isn't that also the tune of the ABC song?", "shock", act="abc", pad=0.2),
        K("It is! And Baa, Baa, Black Sheep, too. One French tune, three famous songs.", "happy", act="three",
          chip="ONE TUNE, THREE SONGS"),
        K("But Mozart didn't write it. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So 'Twinkle, twinkle' is an old French tune with English words.", "wise", act="idiom",
          idiom=("Twinkle, twinkle, little star", "an old French tune with English words", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="weasel", set="town", music="Life_of_Riley", n=8, chapter="8. Pop Goes the Weasel",
         saying="THE EAGLE IN 'POP GOES THE WEASEL' IS A REAL LONDON PUB", board="Pop Goes the Weasel: a real pub",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Rhyme number eight. One verse goes: up and down the City Road, in and out the Eagle. And the Eagle is a real place in London. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! An eagle is a bird. You can't go in and out of a bird.", "happy", act="crank", pad=0.0),
        A("pop", 1.7),
        K("The Eagle was a real tavern on City Road, in London. In the eighteen hundreds, it was a famous music hall.", "wise",
          act="eagle", chip="THE EAGLE, CITY ROAD, LONDON"),
        K("And pop was old slang for pawning: swapping your things at a pawn shop for a little cash.", "wise", act="pawn",
          chip="POP = PAWN IT FOR CASH"),
        K("Many people think the song is about spending all your money, then pawning something to get more. Nobody knows for sure what the weasel was.",
          "sly", act="money", chip="THAT'S THE WAY THE MONEY GOES"),
        K("And the Eagle is still there today, with the rhyme on its wall! Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So 'Pop Goes the Weasel' is a song about a real place in London.", "wise", act="idiom",
          idiom=("Pop goes the weasel", "a song about a real London pub", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="baa", set="meadow", music="Carefree", n=9, chapter="9. Baa, Baa, Black Sheep",
         saying="'BAA, BAA, BLACK SHEEP' IS ABOUT A CRUEL OLD WOOL TAX", board="Baa, Baa, Black Sheep: a wool tax",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("And rhyme number nine. 'Baa, baa, black sheep' is secretly about a cruel wool tax, hundreds of years ago. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! One bag for the master, one for the dame, and one for the little boy. That's a lot of tax!", "excited",
          act="bags", pad=0.0),
        A("drop", 1.4),
        K("In twelve seventy-five, England really did start a big tax on wool.", "wise", act="tax",
          chip="ENGLAND, 1275: A WOOL TAX"),
        K("But the rhyme first shows up in a little song book in seventeen forty-four, almost five hundred years later. And nobody has found any link between them.",
          "sly", act="gap", chip="FIRST PRINTED: 1744"),
        B("Then why is the sheep black?", "shock", act="why", pad=0.2),
        K("Black wool was handy! You could make dark cloth without dyeing it.", "happy", act="cloth",
          chip="DARK CLOTH, NO DYE NEEDED"),
        K("It's just a farm rhyme. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So 'Baa, baa, black sheep' is a simple farm rhyme, sung to the same tune as Twinkle, Twinkle.", "wise", act="idiom",
          idiom=("Baa, baa, black sheep", "a simple farm rhyme", "THE TRUTH")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="town", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's four real and five fake. How many did you guess right? Tell us in the comments!", "happy", act="cta", pad=0.3),
        B("I got all nine right!", "excited"),
        K("Bruno. You got two.", "sly", pad=0.3),
        B("Two? Then let's dance it off!", "happy", act="last", pad=0.1),
        A("ring_end", 2.6),
        A("end", 3.4),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

NOTES = [0, 0, 7, 7, 9, 9, 7]                    # the 1761 French tune: C C G G A A G
NOTE_T = [0.15 + 0.38 * i + (0.25 if i == 6 else 0) for i in range(7)]

CUES = {
    "open": [("swish", 0.1, None)], "dance": [("whoosh", 0.2 + 1.2 * i, 0.4) for i in range(3)],
    "flop": [("bump", 0.0, None), ("boing", 0.12, 0.4)], "spooky": [("pop", 0.3, 0.3)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "actout": [("swish", 0.4, None)], "thud": [("bump", 0.05, None)], "plague": [("rustle", 0.3, None)],
    "printed": [("pop", 0.5, 0.3)], "story": [("pop", 0.5, 0.3)], "curtsy": [("swish", 1.6, None)],
    "build": [("pop", 0.2 + 0.25 * i, 0.2) for i in range(4)], "collapse": [("bump", 1.0, None), ("bump", 1.25, None),
                                                                            ("splash", 1.35, None), ("boing", 1.5, 0.4)],
    "romans": [("pop", 0.4, 0.3)], "fire": [("whoosh", 0.3, 0.6)], "stone": [("pop", 0.4, 0.3)],
    "ice": [("crunch", 1.6, None), ("bump", 1.9, None), ("splash", 2.1, None)],
    "climb": [("swish", 0.2, None)], "tumble": [("bump", 0.35 + 0.42 * i, None) for i in range(4)] + [("splash", 1.9, None)],
    "france": [("pop", 0.4, 0.3)], "book": [("rustle", 0.3, None)], "paper": [("rustle", 1.4, None)],
    "walk": [("pop", 0.6, 0.2)], "follow": [("boing", 1.2, 0.4)], "notice": [("pop", 0.0, 0.3)],
    "farm": [("pop", 0.4, 0.3)], "school": [("ding", 0.6, None)], "poem": [("rustle", 0.2, None)],
    "edison": [("scratch", 0.5, 0.8)], "keep": [("sparkle", 0.3, None)],
    "perch": [("swish", 0.0, None)], "wobble": [("whoosh", 0.7, 0.4), ("bump", 1.05, None), ("boing", 1.15, 0.4)],
    "cannon": [("thunder", 1.2, 1.4)], "nineties": [("pop", 0.4, 0.3)], "riddle": [("pop", 0.6, 0.3)],
    "egg": [("ding", 0.0, None)],
    "dinner": [("bell", 0.0, None), ("bell", 0.5, None)], "chimes": [("bell", 0.3 + 0.6 * i, None) for i in range(4)],
    "map": [("pop", 0.6, 0.3)], "handbell": [("bell", 1.2, None), ("bell", 2.0, None), ("bell", 2.8, None)],
    "spook": [("boing", 0.0, 0.4)], "later": [("rustle", 0.3, None)],
    "piano": [("pop", 0.3, 0.2)], "plink": [("note%d" % n, NOTE_T[i], None) for i, n in enumerate(NOTES)],
    "mozart": [("note0", 0.5, None), ("note4", 0.62, None), ("note7", 0.74, None), ("note12", 0.86, None)],
    "taylor": [("rustle", 0.3, None)], "abc": [("pop", 0.0, 0.3)],
    "three": [("ding", 0.4 + 0.5 * i, None) for i in range(3)],
    "crank": [("tick2", 0.3 + 0.16 * i, None) for i in range(18)], "pop": [("boing", 0.15, 0.5), ("pop", 0.15, 0.3)],
    "eagle": [("pop", 0.4, 0.3)], "pawn": [("ding", 0.6, None)], "money": [("plop", 0.6 + 0.18 * i, None) for i in range(6)],
    "bags": [("swish", 0.6 + 0.9 * i, None) for i in range(3)], "drop": [("plop", 0.2, None), ("plop", 0.35, None),
                                                                        ("plop", 0.5, None), ("bump", 0.55, None)],
    "tax": [("ding", 0.6, None)], "gap": [("rustle", 0.3, None)], "why": [("pop", 0.0, 0.3)], "cloth": [("sparkle", 0.6, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "ring_end": [("whoosh", 0.2, 0.6), ("whoosh", 1.0, 0.6), ("bump", 1.95, None)], "end": [("ding", 0.2, None)],
}

def sfx(kind, dur=None):
    """Adds a soft toy-piano note ("noteN" = N semitones above middle C) to the shared SFX set."""
    if kind.startswith("note"):
        SR = E.SR; n = int(SR * 0.9); t = np.arange(n) / SR
        f = 261.63 * 2 ** (int(kind[4:]) / 12.0)
        env = np.minimum(1, t / 0.006) * np.exp(-t * 5.5)
        x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) +
             0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6)) * env * 0.42
        return x.astype(np.float32)
    return W2.sfx(kind, dur)

# ================================================================== props
GRASS, GRASS_D = (0.50, 0.78, 0.32), (0.38, 0.64, 0.24)
STONE, STONE_D = (0.80, 0.78, 0.74), (0.62, 0.60, 0.58)
BRICK = (0.80, 0.40, 0.30)

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]
def t_of(s, act): return B_(s, act)["t0"]

def grouped(c, a, fn):
    if a <= 0: return
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(min(1.0, a))

def posy(c, x, y, s=1.0, rot=0.0, a=1.0):
    """A little bunch of flowers (the 'pocket full of posies')."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for dx in (-10, 0, 10):
        c.move_to(0, 60); c.line_to(dx * 1.6, 0); c.set_source_rgba(0.25, 0.55, 0.22, a); c.set_line_width(5); c.stroke()
    for i, (fx, fy, col) in enumerate(((-18, -6, (0.98, 0.45, 0.55)), (16, -10, (0.98, 0.82, 0.25)), (0, -26, (0.70, 0.50, 0.95)),
                                       (-4, 4, (1.0, 0.62, 0.30)))):
        for k in range(5):
            ang = k * 2 * math.pi / 5 + i
            c.arc(fx + 9 * math.cos(ang), fy + 9 * math.sin(ang), 8, 0, 2 * math.pi)
            c.set_source_rgba(*col, a); c.fill()
        c.arc(fx, fy, 5, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.6, a); c.fill()
    c.restore()

def wool_body(c, rx, ry, col, lw=5, a=1.0):
    pts = 12
    c.new_path()
    for k in range(pts):
        ang = k * 2 * math.pi / pts
        c.arc(rx * 0.78 * math.cos(ang), ry * 0.72 * math.sin(ang), rx * 0.34, 0, 2 * math.pi); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(lw); c.stroke()
    ell(c, 0, 0, rx * 0.86, ry * 0.78); c.set_source_rgba(*col, a); c.fill()

def lamb(c, x, y, s=1.0, t=0.0, walk=0.0, flip=False, look=(1, 0), blink=False, black=False, a=1.0, happy=1.0):
    """A fluffy lamb/sheep standing on (x, y), facing right (flip -> left). walk = phase in cycles (legs swing)."""
    wool = (0.26, 0.25, 0.30) if black else (0.99, 0.98, 0.95)
    face = (0.14, 0.13, 0.17) if black else (0.30, 0.24, 0.24)
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    bob = 4 * abs(math.sin(walk * math.pi * 2)) if walk else 2 * math.sin(t * 2.2)
    for i, lx in enumerate((-48, -22, 22, 48)):                        # legs
        sw = 0.35 * math.sin(walk * 2 * math.pi + (0 if i % 2 else math.pi)) if walk else 0
        C.limb(c, [(lx, -58 - bob), (lx + 40 * sw, 0)], face, 15)
    c.save(); c.translate(0, -100 - bob)
    wool_body(c, 92, 62, wool, a=a)
    c.restore()
    hx, hy = 78, -132 - bob                                            # head
    c.save(); c.translate(hx, hy); c.rotate(0.08 * math.sin(t * 1.7))
    for sg in (-1, 1):                                                 # ears
        c.save(); c.translate(-6 + sg * 4, -18); c.rotate(sg * 0.9 + 0.2)
        ell(c, 0, -26, 12, 24); fill_stroke(c, face, lw=4, alpha=a); c.restore()
    ell(c, 10, 6, 40, 34); fill_stroke(c, face, lw=5, alpha=a)
    c.save(); c.translate(-8, -26); wool_body(c, 30, 18, wool, lw=4, a=a); c.restore()
    for ex in (0, 26):
        C.eye(c, ex, 0, 10, look=look, blink=blink, s=1.0)
    c.move_to(20, 24); c.curve_to(26, 30 + 4 * happy, 34, 30 + 4 * happy, 38, 22)
    c.set_source_rgba(0.95, 0.75, 0.75, a); c.set_line_width(4); c.stroke()
    c.restore()
    c.restore()

def brick_wall(c, x0, x1, top, y1=GY + 4):
    c.rectangle(x0, top, x1 - x0, y1 - top); c.set_source_rgb(*BRICK); c.fill()
    rows = int((y1 - top) / 44) + 1
    c.set_source_rgb(0.62, 0.28, 0.22); c.set_line_width(4)
    for r in range(rows):
        y = top + r * 44
        c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        off = 0 if r % 2 else 50
        for bx in np.arange(x0 + off, x1, 100):
            c.move_to(bx, y); c.line_to(bx, min(y + 44, y1)); c.stroke()
    rrect(c, x0 - 14, top - 24, x1 - x0 + 28, 30, 8); fill_stroke(c, STONE, lw=5)
    c.rectangle(x0, top, x1 - x0, y1 - top); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def hill(c, x, top, w):
    c.move_to(x - w - 120, GY + 8); c.curve_to(x - w * 0.55, GY - 30, x - w * 0.55, top, x, top)
    c.curve_to(x + w * 0.55, top, x + w * 0.55, GY - 30, x + w + 120, GY + 8); c.close_path()
    fill_stroke(c, GRASS, lw=7)
    for i in range(10):
        R = random.Random(i + 70); px = x + R.uniform(-w * 0.8, w * 0.8)
        py = top + 30 + R.uniform(0, 1) * (GY - top - 60) * (abs(px - x) / w) ** 1.5 + 20
        c.move_to(px - 12, py); c.line_to(px - 4, py - 16); c.line_to(px + 2, py); c.line_to(px + 8, py - 14); c.line_to(px + 14, py)
        c.set_source_rgb(*GRASS_D); c.set_line_width(4); c.stroke()

def hill_y(x, cx, top, w):
    """Approximate height of the hill surface at x (for walking up/down it)."""
    d = abs(x - cx) / (w + 60)
    return GY - (GY - top) * max(0.0, 1 - d * d) ** 1.4

def well(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sg in (-1, 1): C.limb(c, [(sg * 70, -20), (sg * 70, -200)], (0.55, 0.36, 0.22), 14)
    c.move_to(-110, -190); c.line_to(0, -260); c.line_to(110, -190); c.close_path(); fill_stroke(c, (0.80, 0.34, 0.24), lw=6)
    c.move_to(0, -190); c.line_to(0, -120); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    bucket(c, 0, -80, 0.5)
    rrect(c, -95, -70, 190, 70, 14); fill_stroke(c, STONE, lw=6)
    for i in range(3):
        c.move_to(-95 + 63 * (i + 0.5), -70); c.line_to(-95 + 63 * (i + 0.5), 0); c.set_source_rgb(*STONE_D); c.set_line_width(3); c.stroke()
    c.restore()

def block(c, x, y, w, h, rot=0.0, col=(0.95, 0.70, 0.30)):
    c.save(); c.translate(x, y); c.rotate(rot); rrect(c, -w / 2, -h / 2, w, h, 6); fill_stroke(c, col, lw=5); c.restore()

BLOCK_COLS = [(0.95, 0.45, 0.40), (0.40, 0.65, 0.95), (0.98, 0.78, 0.30), (0.45, 0.80, 0.50)]

def toy_bridge(c, s, x0, x1, collapse=None):
    """Two towers of toy blocks with a plank across; collapse = progress 0..1 (or None)."""
    blocks = []
    for k, tx in enumerate((x0, x1)):
        for j in range(4):
            blocks.append((tx, GY - 35 - 70 * j, 90, 70, BLOCK_COLS[(j + k) % 4], k * 4 + j))
    blocks.append(((x0 + x1) / 2, GY - 35 - 70 * 3 - 52, x1 - x0 + 120, 34, (0.70, 0.48, 0.30), 99))
    for (bx, by, bw, bh, col, i) in blocks:
        if collapse is None or collapse <= 0:
            block(c, bx, by, bw, bh, 0, col); continue
        R = random.Random(i); q = collapse
        fall_x = bx + R.uniform(-50, 150) * q
        land = GY - bh / 2 - (R.uniform(0, 40) if i != 99 else 0)
        y = by + (land - by) * min(1, q * q * 1.6)
        block(c, fall_x, min(y, land), bw, bh, R.uniform(-1.4, 1.4) * min(1, q * 1.3) if i != 99 else 0.25 * q, col)

def toy_piano(c, x, y, s=1.0, key=-1):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-120, 120): C.limb(c, [(lx, -110), (lx, 0)], (0.55, 0.20, 0.20), 18)
    rrect(c, -170, -230, 340, 130, 22); fill_stroke(c, (0.90, 0.24, 0.26), lw=7)
    keys = 8
    for i in range(keys):
        kx = -150 + i * 300 / keys
        down = 6 if i == key else 0
        c.rectangle(kx, -135 + down, 300 / keys - 4, 40); fill_stroke(c, (1, 1, 1) if i != key else (1.0, 0.90, 0.5), lw=3)
    for i in (0, 1, 3, 4, 5):
        kx = -150 + (i + 1) * 300 / keys - 10
        c.rectangle(kx, -135, 18, 24); c.set_source_rgb(*INK); c.fill()
    c.restore()

def note_glyph(c, x, y, sz=1.0, a=1.0, col=(1.0, 0.86, 0.3)):
    c.save(); c.translate(x, y); c.scale(sz, sz)
    ell(c, 0, 0, 16, 12); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(14, -2); c.line_to(14, -58); c.line_to(34, -46); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.restore()

def star(c, x, y, r, a=1.0, col=(1.0, 0.92, 0.55), rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45; ang = -math.pi / 2 + k * math.pi / 5
        c.line_to(rr * math.cos(ang), rr * math.sin(ang))
    c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a * 0.8); c.set_line_width(3); c.stroke()
    c.restore()

def jack_box(c, x, y, s=1.0, crank=0.0, pop=0.0, T=0.0):
    """Jack-in-the-box with a weasel inside. pop 0..1 = lid open + spring out."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if pop > 0:
        ext = 230 * back(min(1, pop)) ; wob = 0.18 * math.sin(T * 14) * (1 - min(1, pop))
        c.save(); c.translate(0, -160); c.rotate(wob)
        for k in range(7):                                                 # spring
            yy = -k * ext / 7
            ell(c, 0, yy, 34, 9); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        weasel_head(c, 0, -ext - 10, 1.0)
        c.restore()
    rrect(c, -110, -160, 220, 160, 14); fill_stroke(c, (0.98, 0.78, 0.25), lw=7)
    for i, col in enumerate(((0.90, 0.30, 0.30), (0.35, 0.60, 0.90))):
        c.rectangle(-110 + 18, -140 + 70 * i, 184, 40); c.set_source_rgb(*col); c.fill()
    star(c, 0, -80, 34, col=(1, 1, 1))
    c.save(); c.translate(-110, -160)
    c.rotate(-2.0 * min(1, pop * 3)); rrect(c, 0, -14, 220, 18, 6); fill_stroke(c, (0.90, 0.30, 0.30), lw=6); c.restore()
    c.save(); c.translate(115, -80); c.rotate(crank * 2 * math.pi)                # crank handle
    C.limb(c, [(0, 0), (0, -46)], (0.55, 0.55, 0.60), 10); c.arc(0, -52, 12, 0, 2 * math.pi); fill_stroke(c, (0.90, 0.30, 0.30), lw=4)
    c.restore()
    c.restore()

def weasel_head(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sg in (-1, 1):
        c.arc(sg * 34, -46, 16, 0, 2 * math.pi); fill_stroke(c, (0.62, 0.40, 0.24), lw=5)
    ell(c, 0, -10, 56, 48); fill_stroke(c, (0.68, 0.45, 0.27), lw=6)
    ell(c, 0, 14, 34, 24); c.set_source_rgb(0.98, 0.92, 0.82); c.fill()
    for ex in (-20, 20): C.eye(c, ex, -18, 11, look=(0, 0.2))
    c.arc(0, 4, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-14, 18); c.curve_to(-6, 28, 6, 28, 14, 18); c.set_line_width(4); c.stroke()
    c.restore()

def bowl_food(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(6):
        c.arc(-34 + 14 * i, -30 - 6 * math.sin(i * 1.3), 12, 0, 2 * math.pi); fill_stroke(c, (0.66, 0.42, 0.22), lw=3)
    c.move_to(-60, -30); c.curve_to(-55, 10, 55, 10, 60, -30); c.close_path(); fill_stroke(c, (0.35, 0.60, 0.90), lw=6)
    c.restore()

def wool_bag(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-48, 0); c.curve_to(-62, -70, -36, -96, -20, -104); c.line_to(20, -104); c.curve_to(36, -96, 62, -70, 48, 0)
    c.close_path(); fill_stroke(c, (0.82, 0.68, 0.44), lw=5)
    c.save(); c.translate(0, -108); wool_body(c, 34, 18, (0.99, 0.98, 0.95), lw=4); c.restore()
    c.restore()

def church_icon(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-90, -120, 120, 120); fill_stroke(c, STONE, lw=5)
    c.rectangle(30, -230, 70, 230); fill_stroke(c, STONE, lw=5)
    c.move_to(22, -230); c.line_to(65, -320); c.line_to(108, -230); c.close_path(); fill_stroke(c, (0.42, 0.46, 0.58), lw=5)
    c.move_to(-100, -120); c.line_to(-30, -175); c.line_to(40, -120); c.close_path(); fill_stroke(c, (0.42, 0.46, 0.58), lw=5)
    for wx in (-60, -20):
        rrect(c, wx - 10, -95, 20, 46, 8); c.set_source_rgb(0.99, 0.88, 0.5); c.fill()
    E.hand_bell(c, 65, -205, 0.0)
    c.restore()

def prison_icon(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-120, -180, 240, 180); fill_stroke(c, (0.55, 0.55, 0.60), lw=5)
    for i in range(5):
        c.move_to(-120, -180 + 36 * i); c.line_to(120, -180 + 36 * i); c.set_source_rgb(0.45, 0.45, 0.50); c.set_line_width(3); c.stroke()
    for wx in (-70, 0, 70):
        c.rectangle(wx - 18, -140, 36, 44); c.set_source_rgb(*INK); c.fill()
        for bx in (-9, 0, 9):
            c.move_to(wx + bx, -140); c.line_to(wx + bx, -96); c.set_source_rgb(0.75, 0.75, 0.78); c.set_line_width(3); c.stroke()
    rrect(c, -30, -70, 60, 70, 10); fill_stroke(c, (0.35, 0.30, 0.30), lw=4)
    c.restore()

def book_cover(c, x, y, w, h, title, sub, col=(0.55, 0.18, 0.20), rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 12); fill_stroke(c, col, lw=6, alpha=a)
    c.rectangle(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32); c.set_source_rgba(0.98, 0.95, 0.86, a); c.fill()
    sz = 44
    c.select_font_face("Anton"); c.set_font_size(sz)
    while c.text_extents(title).x_advance > w - 60 and sz > 18: sz -= 2; c.set_font_size(sz)
    label(c, title, 0, -10, sz, a=a, col=col)
    label(c, sub, 0, 44, 30, a=a, col=INK, font="Montserrat")
    c.restore()

def timeline(c, x0, y, w, y_from, y_to, events, a=1.0):
    """events: list of (year, label, alpha, colour). Years mapped linearly onto [x0, x0+w]."""
    c.move_to(x0, y); c.line_to(x0 + w, y); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    for ev in events:
        yr, lab, al, col = ev[:4]; below = len(ev) > 4 and ev[4] == "below"
        if al <= 0: continue
        x = x0 + w * (yr - y_from) / (y_to - y_from); k = back(min(1, al))
        c.arc(x, y, 16 * k, 0, 2 * math.pi); c.set_source_rgba(*col, al * a); c.fill_preserve()
        c.set_source_rgba(*INK, al * a); c.set_line_width(4); c.stroke()
        lines = lab.split("\n")
        for j, ln in enumerate(lines):
            ly = (y + 70 + 40 * j) if below else (y - 44 - 44 * (len(lines) - 1 - j))
            label(c, ln, x, ly, 44 if j == 0 else 30, a=al * a, col=col if j == 0 else INK,
                  font="Anton" if j == 0 else "Montserrat")

def coin(c, x, y, r=24, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.25, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(x, y, r * 0.62, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.62, 0.15, a); c.set_line_width(3); c.stroke()

def word_pop(c, txt, x, y, p, size=70, col=(1, 1, 1), rot=-0.12):
    if p <= 0 or p >= 1: return
    k = back(prog(p, 0, 0.35)); a = 1 - ease(prog(p, 0.7, 1.0))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); big_text(c, txt, 0, 0, size, a=a, fill=col, sw=10); c.restore()

PX, PY, PW, PH = 1180, 272, 660, 440
def card_panel(c, s, a0, a1, tag, draw, dark=False):
    a = win(s, a0, a1)
    if a <= 0: return
    panel(c, PX, PY, PW, PH, a, tag=tag, dark=dark)
    c.save(); rrect(c, PX + 8, PY + 8, PW - 16, PH - 16, 24); c.clip()
    grouped(c, a, lambda: draw(c, s))
    c.restore()

# ================================================================== night town plates (from the day town plates)
_plate0 = W2.snow_plate
def rhyme_plate(setname, layer):
    """'townnight' = the town plates at night: deep blue grade, warm lit windows, a night sky with stars and a moon."""
    if setname != "townnight": return _plate0(setname, layer)
    key = ("townnight", layer)
    if key not in E._SURF:
        src = _plate0("town", layer)
        w, h = src.get_width(), src.get_height()
        dst = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        cc = cairo.Context(dst)
        if layer == "sky":
            g = cairo.LinearGradient(0, 0, 0, h)
            g.add_color_stop_rgb(0, 0.05, 0.06, 0.18); g.add_color_stop_rgb(0.55, 0.14, 0.16, 0.36); g.add_color_stop_rgb(1, 0.30, 0.26, 0.45)
            cc.set_source(g); cc.paint()
            R = random.Random(9)
            for i in range(260):
                x, y = R.uniform(0, w), R.uniform(0, h * 0.55); r = R.uniform(1.5, 4.5)
                cc.arc(x, y, r, 0, 2 * math.pi); cc.set_source_rgba(1, 1, 0.92, R.uniform(0.5, 1.0)); cc.fill()
            mx, my = w * 0.66, h * 0.16
            cc.arc(mx, my, 70, 0, 2 * math.pi); cc.set_source_rgb(1.0, 0.97, 0.85); cc.fill()
            cc.arc(mx + 26, my - 14, 62, 0, 2 * math.pi); cc.set_source_rgb(0.08, 0.09, 0.22); cc.fill()
        else:
            cc.set_source_surface(src, 0, 0); cc.paint(); dst.flush()
            arr = np.ndarray((h, dst.get_stride() // 4, 4), np.uint8, buffer=dst.get_data())
            al = arr[..., 3:4].astype(np.float32) / 255.0
            rgb = arr[..., 2::-1].astype(np.float32) / np.maximum(al, 1e-3)
            win_mask = ((rgb[..., 0] > 240) & (rgb[..., 1] > 225) & (rgb[..., 2] > 165) & (rgb[..., 2] < 208))[..., None].astype(np.float32)
            night = rgb * np.array([0.30, 0.36, 0.62], np.float32) + np.array([6, 8, 22], np.float32)
            glow = np.array([255, 214, 120], np.float32)
            out = night * (1 - win_mask) + glow * win_mask
            arr[..., 2::-1] = np.clip(np.clip(out, 0, 255) * al, 0, 255).astype(np.uint8); dst.mark_dirty()
        E._SURF[key] = dst
    return E._SURF[key]

# ================================================================== scenes
def bruno_fall(c, s, x, t0, dur=0.55, mood="happy", look=(1, -0.2), lie=None, right=False):
    """Bruno tips over onto his back at t0 (squash on landing). right=True: he falls away from Kiki (head to the right)."""
    q = prog(s.t, t0, t0 + dur)
    if q <= 0: return False
    sg = 1 if right else -1
    rot = sg * 1.45 * ease(q); sq = 1.0 if q < 1 else 1 - 0.12 * math.exp(-(s.t - t0 - dur) * 8)
    bruno(c, s, x + sg * 60 * ease(q), y=GY - 10 * (1 - q), rot=rot, sq=sq, mood=mood, look=look, pose="both_up")
    return True

# ---------- intro (town)
def w_intro(c, s):
    camx, zoom = cam_base(s, 40, 1.08 - 0.05 * ease(prog(s.t, 0, 3)))
    return camx, zoom, lambda: _w_intro(c, s)

def dance_x(s, act, x0, r=90):
    b = B_(s, act); q = prog(s.t, b["t0"], b["talk1"])
    return x0 + r * math.sin(q * 2 * math.pi * 1.5), q

def _w_intro(c, s):
    t = s.t; dn, fl, sp = B_(s, "dance"), B_(s, "flop"), B_(s, "spooky")
    kiki(c, s, KX, look=(1, 0))
    bx = BX + 160
    if t < fl["t0"]:
        x, q = dance_x(s, "dance", bx)
        flipme = math.cos(q * 2 * math.pi * 1.5) < 0
        bruno(c, s, x, look=(1, -0.3), jump=-26 * abs(math.sin(t * 7)), flip=flipme, pose="up")
        posy(c, x + (-70 if flipme else 70), GY - 250 - 26 * abs(math.sin(t * 7)), 1.1, rot=0.2 * math.sin(t * 5))
    elif t < sp["t0"]:
        bruno_fall(c, s, bx, fl["t0"], mood="happy", right=True)
        posy(c, KX + 195, GY - 10, 0.9, rot=-1.2)
    else:
        q = ease(prog(t, sp["t0"], sp["t0"] + 0.5))
        bruno(c, s, bx + 60 * (1 - q), look=(-1, 0), rot=1.45 * (1 - q), jump=-40 * math.sin(math.pi * q))
        posy(c, KX + 195, GY - 10, 0.9, rot=-1.2)

def montage_rhymes(c, who, T):
    y0 = 880
    if who == "rosie":
        for i in range(6):
            ang = T * 1.2 + i * math.pi / 3
            posy(c, W / 2 + 330 * math.cos(ang), 600 + 120 * math.sin(ang), 1.5, rot=0.3 * math.sin(T * 3 + i))
        big_text(c, "1665", W / 2, 660, 170, fill=(1, 1, 1), sw=14)
    elif who == "bridge":
        draw_old_bridge(c, W / 2 - 520, 560, 1040, 1.2, broken=(T * 0.6) % 1, T=T)
    elif who == "crown":
        hill(c, W / 2, 520, 420); bucket(c, W / 2 + 80, 760, 1.3, rot=0.6 + T * 2)
        crown(c, W / 2 - 100, 560 + 30 * math.sin(T * 4), 1.6, rot=-0.3 + 0.4 * math.sin(T * 3))
    elif who == "lamb":
        lamb(c, W / 2 + 40, y0, 1.6, T, walk=T * 1.6)
    elif who == "cannon":
        brick_wall(c, W / 2 - 420, W / 2 + 420, 640, 1100); cannon(c, W / 2, 640, 1.5, rot=-0.15)
    else:
        church_icon(c, W / 2 - 40, 900, 2.0); E.hand_bell(c, W / 2 + 330, 520, (T * 1.5) % 1)

# ---------- 1 ring around the rosie (town)
def w_rosie(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_rosie(c, s)

def _w_rosie(c, s):
    t = s.t; ao, th, cu = B_(s, "actout"), B_(s, "thud"), B_(s, "curtsy")
    kiki(c, s, KX, look=(1, 0))
    bx = BX + 160
    if ao["t0"] <= t < th["t0"]:
        q = prog(t, ao["t0"], ao["talk1"])
        x = bx + 70 * math.sin(q * 2 * math.pi)
        sniff = 0.25 < q < 0.55
        bruno(c, s, x, look=(-1, -0.2) if sniff else (1, -0.3), jump=0 if sniff else -22 * abs(math.sin(t * 7)),
              pose="present" if sniff else "up")
        posy(c, x + (-36 if sniff else 70), GY - (250 if sniff else 260), 1.1, rot=0.2 * math.sin(t * 5))
    elif th["t0"] <= t < B_(s, "plague")["t1"]:
        bruno_fall(c, s, bx, th["t0"] - 0.3, mood="happy", right=True)
        posy(c, KX + 195, GY - 10, 0.9, rot=-1.2)
    elif t < B_(s, "plague")["t1"] + 0.8:                                  # gets up and walks back beside Kiki
        pt = B_(s, "plague")["t1"]; up = ease(prog(t, pt, pt + 0.4)); wk = ease(prog(t, pt + 0.2, pt + 0.8))
        bruno(c, s, lerp(bx + 60, BX, wk), look=(-1, 0), rot=1.45 * (1 - up), jump=-30 * math.sin(math.pi * up))
        posy(c, KX + 195, GY - 10, 0.9, rot=-1.2)
    elif cu["t0"] <= t < cu["t1"] + 0.6:
        q = prog(t, cu["t0"] + cu["talk1"] - cu["t0"] - 2.4, cu["talk1"] - 0.6)
        bow = math.sin(math.pi * clamp(q)) * 0.42
        bruno(c, s, BX, look=(-1, 0.4), rot=-bow, mood="happy", pose="present")
    else:
        bruno(c, s, BX if t >= th["t0"] else bx, look=(-1, 0))
    if t >= B_(s, "plague")["t1"] + 0.8:
        posy(c, KX + 195, GY - 10, 0.9, rot=-1.2)

def draw_plague_tl(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    pr, st = t_of(s, "printed"), t_of(s, "story")
    ev = [(1665, "1665\nThe plague", ease(prog(t, t_of(s, "plague") + 0.2, t_of(s, "plague") + 0.8)), (0.75, 0.25, 0.30)),
          (1855, "1800s\nWritten down", ease(prog(t, pr + 0.3, pr + 0.9)), (0.20, 0.50, 0.80)),
          (1950, "AFTER 1945\nPlague story", ease(prog(t, st + 0.3, st + 0.9)), (0.86, 0.12, 0.16), "below")]
    timeline(c, x0 + 70, y0 + 300, PW - 140, 1640, 1980, ev)
    q = ease(prog(t, pr + 0.4, pr + 1.2))
    if q > 0:
        c.save(); c.translate(x0 + 70 + (PW - 140) * (1665 - 1640) / 340, y0 + 360)
        w = (PW - 140) * (1855 - 1665) / 340 * q
        c.move_to(0, 0); c.line_to(w, 0); c.set_source_rgb(0.20, 0.50, 0.80); c.set_line_width(5); c.set_dash([12, 8]); c.stroke(); c.set_dash([])
        if q > 0.9: label(c, "~200 YEARS", w / 2, 44, 34, col=(0.20, 0.50, 0.80))
        c.restore()

def draw_curtsy(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.94, 0.88); c.fill()
    for i in range(6):                                                   # a ring of dancers (posies) that dips together
        ang = t * 0.9 + i * math.pi / 3
        dip = 0.5 + 0.5 * math.sin(t * 2.2)
        px = x0 + PW / 2 + 220 * math.cos(ang); py = y0 + 190 + 60 * math.sin(ang) + 30 * dip
        posy(c, px, py, 1.1, rot=0.5 * dip * (1 if math.cos(ang) > 0 else -1))
    label(c, "A DANCING GAME", x0 + PW / 2, y0 + 405, 46, col=IZ.TEAL)

# ---------- 2 London Bridge (river)
def w_bridge(c, s):
    t = s.t; co = B_(s, "collapse")
    camx, zoom = cam_base(s, 30, 1.0 + 0.05 * ease(prog(t, co["t0"], co["t0"] + 1.0)) * (1 - ease(prog(t, B_(s, "romans")["t0"], B_(s, "romans")["t0"] + 1.0))))
    return camx, zoom, lambda: _w_bridge(c, s)

TBX0, TBX1 = 900, 1180
def _w_bridge(c, s):
    t = s.t; bu, co, ru = B_(s, "build"), B_(s, "collapse"), B_(s, "rubble")
    kiki(c, s, KX, look=(1, 0))
    if t < bu["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    built = ease(prog(t, bu["t0"], bu["t0"] + 1.2))
    cq = prog(t, co["t0"] + 1.0, co["t0"] + 1.6)
    if cq <= 0:
        c.save(); c.translate(0, 300 * (1 - built)); toy_bridge(c, s, TBX0, TBX1); c.restore()
    else:
        toy_bridge(c, s, TBX0, TBX1, collapse=cq)
    deck = GY - 35 - 70 * 3 - 52 - 17
    side = BX + 230 * ease(prog(t, bu["t0"], bu["t0"] + 0.8))
    if t < co["t0"]:
        bruno(c, s, side, look=(-1, -0.1), pose="present" if s.cur["who"] == "bruno" else None)
    elif t < co["t0"] + 1.0:                                                # hop up onto the deck
        q = prog(t, co["t0"], co["t0"] + 0.8)
        x = lerp(side, (TBX0 + TBX1) / 2, ease(q)); y = lerp(GY, deck, ease(q)) - 160 * math.sin(math.pi * q)
        bruno(c, s, x, y=y, look=(1, -0.2), shadow=False, mood="excited", pose="up")
    elif t < co["t0"] + 1.6:
        q = prog(t, co["t0"] + 1.0, co["t0"] + 1.5)
        bruno(c, s, (TBX0 + TBX1) / 2, y=lerp(deck, GY, q * q), look=(0, -1), mood="shock", pose="both_up", shadow=False)
    else:
        sq = 1 - 0.15 * math.exp(-(t - co["t0"] - 1.6) * 7)
        bruno(c, s, (TBX0 + TBX1) / 2, look=(-1, 0), sq=sq, mood="sad" if t < ru["t1"] else None)
        if t < ru["t1"] + 2.0:
            block(c, (TBX0 + TBX1) / 2 + 10, GY - 330 * sq, 90, 70, 0.18, BLOCK_COLS[2])
    if co["t0"] + 1.0 <= t < co["t0"] + 2.4:
        burst(c, (TBX0 + TBX1) / 2, GY - 30, t, co["t0"] + 1.4, co["t0"] + 1.8, 17, rate=50, col=(0.85, 0.80, 0.70), life=0.9)

def draw_old_bridge(c, x0, y0, w, sc=1.0, broken=0.0, T=0.0, fire=0.0, wood=False):
    """Old London Bridge in profile: 8 arches on starlings, houses on top. broken: arches 2-6 fall (ice floes)."""
    h = 120 * sc; deck = y0; water = y0 + h
    c.rectangle(x0 - 40, water, w + 80, 400); c.set_source_rgb(0.36, 0.62, 0.82); c.fill()
    n = 8; aw = w / n
    for i in range(n):
        ax = x0 + i * aw
        gone = 1 <= i <= 5 and broken > 0
        if gone:
            q = clamp((broken - 0.12 * (i - 1)) * 2.2)
            for k in range(3):
                R = random.Random(i * 7 + k)
                bxx = ax + aw * (0.2 + 0.3 * k) + R.uniform(-10, 10) * q; byy = deck + 20 + (water - deck + 30) * q * q
                block(c, bxx, byy, aw * 0.28, h * 0.25, R.uniform(-2, 2) * q, STONE)
        else:
            c.move_to(ax, deck); c.line_to(ax + aw, deck); c.line_to(ax + aw, water)
            c.line_to(ax + aw * 0.84, water); c.curve_to(ax + aw * 0.84, deck + h * 0.25, ax + aw * 0.16, deck + h * 0.25, ax + aw * 0.16, water)
            c.line_to(ax, water); c.close_path(); fill_stroke(c, (0.55, 0.42, 0.30) if wood else STONE, lw=5)
    if not wood:
        for i in range(n):                                                  # houses on the bridge
            if 1 <= i <= 5 and broken > 0.05: continue
            hx = x0 + i * aw + aw * 0.1; hw = aw * 0.8; hh = h * (0.8 + 0.25 * (i % 3))
            c.rectangle(hx, deck - hh, hw, hh); fill_stroke(c, ((0.98, 0.90, 0.75), (0.95, 0.82, 0.70), (0.90, 0.88, 0.80))[i % 3], lw=4)
            c.move_to(hx - 6, deck - hh); c.line_to(hx + hw / 2, deck - hh - h * 0.4); c.line_to(hx + hw + 6, deck - hh); c.close_path()
            fill_stroke(c, (0.78, 0.36, 0.26), lw=4)
            c.rectangle(hx + hw * 0.3, deck - hh * 0.65, hw * 0.4, hh * 0.3); c.set_source_rgb(0.99, 0.86, 0.5); c.fill()
    if broken > 0:                                                          # ice floes
        for k in range(9):
            R = random.Random(40 + k); fx = x0 + R.uniform(0, w); fy = water + 14 + R.uniform(0, 40)
            fx += 40 * math.sin(T * 0.8 + k)
            c.move_to(fx - 50, fy); c.line_to(fx - 20, fy - 14); c.line_to(fx + 40, fy - 10); c.line_to(fx + 56, fy + 4)
            c.line_to(fx - 30, fy + 10); c.close_path(); fill_stroke(c, (0.94, 0.98, 1.0), lw=3)
    if fire > 0:
        for k in range(10):
            fx = x0 + w * (k + 0.5) / 10; ph = T * 6 + k
            fh = (60 + 30 * math.sin(ph)) * fire * sc
            c.move_to(fx - 26, deck); c.curve_to(fx - 30, deck - fh * 0.6, fx - 6, deck - fh * 0.8, fx, deck - fh)
            c.curve_to(fx + 6, deck - fh * 0.8, fx + 30, deck - fh * 0.6, fx + 26, deck); c.close_path()
            c.set_source_rgba(1.0, 0.55, 0.15, 0.95); c.fill()
            c.move_to(fx - 12, deck); c.curve_to(fx - 14, deck - fh * 0.4, fx - 2, deck - fh * 0.5, fx, deck - fh * 0.6)
            c.curve_to(fx + 2, deck - fh * 0.5, fx + 14, deck - fh * 0.4, fx + 12, deck); c.close_path()
            c.set_source_rgba(1.0, 0.90, 0.35, 0.95); c.fill()

def draw_romans(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.80, 0.90, 0.98); c.fill()
    draw_old_bridge(c, x0 + 60, y0 + 250, PW - 120, 1.0, wood=True, T=s.T)
    label(c, "ABOUT AD 50", x0 + PW / 2, y0 + 120, 56, col=(0.55, 0.18, 0.20))

def draw_fire(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.84, 0.70); c.fill()
    draw_old_bridge(c, x0 + 60, y0 + 270, PW - 120, 1.0, wood=True, T=s.T, fire=ease(prog(s.t, t_of(s, "fire") + 0.2, t_of(s, "fire") + 1.0)))
    label(c, "1136", x0 + PW / 2, y0 + 110, 70, col=(0.80, 0.25, 0.15))

def draw_stone(c, s):
    t = s.t; x0, y0 = PX, PY; ic = t_of(s, "ice")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.92, 0.98) if t < ic else c.set_source_rgb(0.90, 0.95, 1.0); c.fill()
    br = ease(prog(t, ic + 1.3, ic + 2.9))
    draw_old_bridge(c, x0 + 50, y0 + 270, PW - 100, 1.0, broken=br, T=s.T)
    label(c, "1282" if t >= ic else "1209", x0 + PW / 2, y0 + 100, 66, col=(0.25, 0.40, 0.70) if t >= ic else (0.55, 0.18, 0.20))
    if t >= ic:
        for k in range(18):                                                 # snowfall in the winter scene
            R = random.Random(k); fx = x0 + R.uniform(0, PW); fy = y0 + ((s.T * R.uniform(40, 80) + R.uniform(0, PH)) % PH)
            c.arc(fx, fy, R.uniform(3, 6), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

# ---------- 3 Jack and Jill (meadow)
HCX, HTOP, HW = 1420, GY - 300, 360
def w_jack(c, s):
    camx, zoom = cam_base(s, 60, 1.0)
    return camx, zoom, lambda: _w_jack(c, s)

def crown(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-50, 20); c.line_to(-56, -30); c.line_to(-28, -6); c.line_to(0, -42); c.line_to(28, -6); c.line_to(56, -30)
    c.line_to(50, 20); c.close_path(); fill_stroke(c, (1.0, 0.80, 0.25), lw=5, alpha=a)
    for gx, col in ((-28, (0.86, 0.20, 0.25)), (0, (0.25, 0.55, 0.90)), (28, (0.86, 0.20, 0.25))):
        c.arc(gx, 6, 7, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.restore()

def _w_jack(c, s):
    t = s.t; cl, tu, pa = B_(s, "climb"), B_(s, "tumble"), B_(s, "paper")
    hill(c, HCX, HTOP, HW)
    well(c, HCX + 40, HTOP + 8, 0.8)
    kiki(c, s, KX, look=(1, 0))
    if t < cl["t0"]:
        bruno(c, s, BX, look=(1, -0.3)); bucket(c, BX + 90, GY - 150, 0.7); return
    if t < tu["t0"]:                                                        # walk up the hill
        q = ease(prog(t, cl["t0"] + 0.2, cl["t1"]))
        x = lerp(BX, HCX - 70, q); y = hill_y(x, HCX, HTOP, HW)
        bruno(c, s, x, y=y, look=(1, -0.4), jump=-10 * abs(math.sin(t * 8)), shadow=False, pose="up")
        bucket(c, x + 80, y - 160, 0.7, rot=0.2 * math.sin(t * 8))
        return
    if t < tu["t0"] + 1.5:                                                  # tumble down, rolling
        q = prog(t, tu["t0"], tu["t0"] + 1.5)
        x = lerp(HCX - 70, 1100, q); y = hill_y(x, HCX, HTOP, HW)
        c.save(); c.translate(x, y - 150); c.rotate(-q * 4 * math.pi); c.translate(-x, -(y - 150))
        bruno(c, s, x, y=y, look=(0, 0), mood="shock", pose="both_up", shadow=False); c.restore()
        bucket(c, lerp(HCX - 20, BX + 260, q), hill_y(lerp(HCX - 20, BX + 260, q), HCX, HTOP, HW) - 40 - 120 * math.sin(math.pi * q), 0.7, rot=q * 9)
        if q > 0.15: E.stars_ring(c, x, y - 300, s.T, a=0.0)
        return
    bx = 1100
    if t < tu["t1"]:
        bruno(c, s, bx, rot=-1.45, look=(1, -0.4), mood="shock")
        E.stars_ring(c, bx - 230, GY - 120, s.T)
    else:
        gx = lerp(bx, BX, ease(prog(t, tu["t1"], tu["t1"] + 0.6)))
        up = ease(prog(t, tu["t1"], tu["t1"] + 0.35))
        bruno(c, s, gx, rot=-1.45 * (1 - up), look=(-1, 0))
        bx = gx
        q = ease(prog(t, pa["t0"] + 2.0, pa["t0"] + 2.6))
        if q > 0:
            c.save(); c.translate(bx - 10, GY - 330 - 120 * (1 - q)); c.rotate(-0.2)
            rrect(c, -60, -22, 120, 44, 6); fill_stroke(c, (0.72, 0.56, 0.36), lw=4, alpha=q); c.restore()
    bucket(c, BX + 260, GY, 0.7, rot=1.5)

def draw_france(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.93, 0.93, 0.99); c.fill()
    for i, (lab, col) in enumerate((("LOUIS XVI", (0.20, 0.40, 0.80)), ("MARIE ANTOINETTE", (0.86, 0.30, 0.45)))):
        cx = x0 + 180 + 300 * i
        c.arc(cx, y0 + 230, 90, 0, 2 * math.pi); fill_stroke(c, col, lw=6)
        crown(c, cx, y0 + 140 + 6 * math.sin(s.T * 3 + i), 1.2, rot=0.1 * math.sin(s.T * 2 + i))
        label(c, lab, cx, y0 + 370, 32, col=INK)
    label(c, "1793", x0 + PW / 2, y0 + 80, 56, col=(0.55, 0.18, 0.20))

def draw_jack_tl(c, s):
    t = s.t; x0, y0 = PX, PY; bk = t_of(s, "book")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    book_cover(c, x0 + 150, y0 + 125, 200, 160, "JACK & JILL", "c. 1765", rot=-0.06)
    crown(c, x0 + 500, y0 + 125, 1.3)
    ev = [(1765, "c. 1765\nPrinted", ease(prog(t, bk + 0.4, bk + 1.0)), (0.20, 0.50, 0.80)),
          (1793, "1793\nThe king", ease(prog(t, bk + 0.9, bk + 1.5)), (0.86, 0.12, 0.16))]
    timeline(c, x0 + 90, y0 + 375, PW - 180, 1755, 1800, ev)

def draw_paper(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    crown(c, x0 + 150, y0 + 150, 1.4); label(c, "=", x0 + 300, y0 + 175, 90)
    c.arc(x0 + 470, y0 + 160, 90, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.84, 0.62), lw=6)
    for ex in (-30, 30): C.eye(c, x0 + 470 + ex, y0 + 160, 14)
    c.save(); c.translate(x0 + 470, y0 + 85); c.rotate(-0.2); rrect(c, -50, -18, 100, 36, 6); fill_stroke(c, (0.72, 0.56, 0.36), lw=4); c.restore()
    label(c, "VINEGAR + BROWN PAPER", x0 + PW / 2, y0 + 330, 40, col=(0.55, 0.36, 0.18))
    label(c, "an old cure for bumps", x0 + PW / 2, y0 + 380, 30, col=INK, font="Montserrat")

# ---------- 4 Mary had a little lamb (meadow)
def lamb_track(s):
    """Bruno walks right twice; the lamb trails him (and freezes when he turns round)."""
    t = s.t; wk, fo = B_(s, "walk"), B_(s, "follow")
    w1 = ease(prog(t, wk["t0"] + 0.5, wk["t1"])); w2 = ease(prog(t, fo["t0"] + 1.3, fo["t1"]))
    x_b = BX + 180 * w1 + 120 * w2
    lamb_in = ease(prog(t, wk["t0"] + 0.9, wk["t1"] + 0.3))
    x_l = lerp(-300, x_b - 300, lamb_in)
    moving_b = (wk["t0"] + 0.5 <= t < wk["t1"]) or (fo["t0"] + 1.3 <= t < fo["t1"])
    moving_l = (0 < lamb_in < 1) or (fo["t0"] + 1.3 <= t < fo["t1"] + 0.2)
    return x_b, x_l, moving_b, moving_l

def w_lamb(c, s):
    t = s.t; wk, fo = B_(s, "walk"), B_(s, "follow")
    camx, zoom = cam_base(s, 300 * ease(prog(t, wk["t0"] + 0.5, fo["t1"])), 1.0)
    return camx, zoom, lambda: _w_lamb(c, s)

def _w_lamb(c, s):
    t = s.t; wk, fo, no, ke = B_(s, "walk"), B_(s, "follow"), B_(s, "notice"), B_(s, "keep")
    kiki(c, s, KX, look=(1, 0))
    if t < wk["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    x_b, x_l, mb, ml = lamb_track(s)
    turned = fo["t0"] + 0.3 <= t < fo["t0"] + 1.3 or t >= no["t0"]
    lamb(c, x_l, GY, 1.0, s.T, walk=(t * 1.8) if ml else 0.0, look=(1, -0.1) if not turned else (1, 0.2),
         blink=turned and fo["t0"] + 0.5 <= t < fo["t0"] + 0.62)
    bruno(c, s, x_b, look=(-1, 0) if turned else (1, -0.2), jump=-12 * abs(math.sin(t * 8)) if mb else 0,
          pose="up" if mb else None, mood="shock" if during(s, "notice") else None)
    if t >= ke["t0"]:
        q = ease(prog(t, ke["t0"], ke["t0"] + 0.6))
        heart(c, (x_b + x_l) / 2, GY - 440 - 40 * q, 60 * q + 0.01)

def barn(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-120, -170, 240, 170); fill_stroke(c, (0.80, 0.24, 0.22), lw=5)
    c.move_to(-140, -170); c.line_to(0, -270); c.line_to(140, -170); c.close_path(); fill_stroke(c, (0.55, 0.20, 0.18), lw=5)
    c.rectangle(-50, -110, 100, 110); fill_stroke(c, (0.98, 0.95, 0.88), lw=4)
    c.move_to(-50, -110); c.line_to(50, 0); c.move_to(50, -110); c.line_to(-50, 0); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def schoolhouse(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-130, -160, 260, 160); fill_stroke(c, (0.82, 0.30, 0.26), lw=5)
    c.move_to(-150, -160); c.line_to(0, -250); c.line_to(150, -160); c.close_path(); fill_stroke(c, (0.40, 0.36, 0.40), lw=5)
    c.rectangle(-22, -300, 44, 60); fill_stroke(c, (0.98, 0.95, 0.88), lw=4)
    c.move_to(-32, -300); c.line_to(0, -330); c.line_to(32, -300); c.close_path(); fill_stroke(c, (0.40, 0.36, 0.40), lw=4)
    E.hand_bell(c, 0, -292, (T * 1.2) % 1)
    rrect(c, -30, -100, 60, 100, 6); fill_stroke(c, (0.55, 0.36, 0.22), lw=4)
    for wx in (-90, 90):
        c.rectangle(wx - 26, -120, 52, 50); fill_stroke(c, (0.80, 0.92, 1.0), lw=4)
    c.restore()

def draw_farm(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.80, 0.92, 0.98); c.fill()
    c.rectangle(x0, y0 + 300, PW, 140); c.set_source_rgb(*GRASS); c.fill()
    barn(c, x0 + 180, y0 + 330, 1.1)
    lamb(c, x0 + 430, y0 + 380, 0.95, s.T, look=(-1, 0))
    heart(c, x0 + 430, y0 + 215 - 8 * math.sin(s.T * 3), 44)                 # saved and loved

def draw_school(c, s):
    t = s.t; x0, y0 = PX, PY; sc_ = t_of(s, "school")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.80, 0.92, 0.98); c.fill()
    c.rectangle(x0, y0 + 320, PW, 120); c.set_source_rgb(*GRASS); c.fill()
    schoolhouse(c, x0 + 250, y0 + 350, 0.95, T=s.T)
    q = ease(prog(t, sc_ + 1.5, sc_ + 2.6)); back_out = ease(prog(t, sc_ + 3.4, sc_ + 4.4))
    lx = lerp(x0 + 560, x0 + 280, q) + 260 * back_out
    lamb(c, lx, y0 + 380, 0.6, s.T, walk=(s.T * 1.6) if (0 < q < 1 or 0 < back_out < 1) else 0, flip=(q >= 1 or back_out > 0) and back_out == 0)
    if back_out > 0.6: word_pop(c, "OUTSIDE!", x0 + 470, y0 + 190, prog(t, sc_ + 4.0, sc_ + 6.0), size=56, col=(1, 0.86, 0.3))

def draw_poem(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    book_cover(c, x0 + PW / 2, y0 + 220, 340, 260, "MARY'S LAMB", "1830", col=(0.25, 0.45, 0.70), rot=-0.04)
    lamb(c, x0 + 540, y0 + 410, 0.45, s.T)

def phonograph(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -60, 300, 60, 10); fill_stroke(c, (0.55, 0.36, 0.22), lw=5)
    c.rectangle(-110, -130, 220, 70); fill_stroke(c, (0.80, 0.80, 0.84), lw=5)
    for k in range(9):
        c.move_to(-100 + 25 * k, -128); c.line_to(-100 + 25 * k, -62); c.set_source_rgb(0.62, 0.62, 0.68); c.set_line_width(3); c.stroke()
    c.save(); c.translate(150, -95); c.rotate(T * 3)
    C.limb(c, [(0, 0), (0, -50)], (0.45, 0.45, 0.50), 10); c.restore()
    c.move_to(-20, -130); c.line_to(-60, -230); c.line_to(-220, -330); c.line_to(-150, -200); c.close_path()
    fill_stroke(c, (0.95, 0.75, 0.30), lw=5)
    for k in range(3):                                                    # sound waves out of the horn
        r = 40 + ((T * 90 + k * 50) % 150)
        c.arc(-200, -290, r, math.radians(200), math.radians(260)); c.set_source_rgba(*INK, max(0, 1 - r / 190)); c.set_line_width(5); c.stroke()
    c.restore()

def draw_edison(c, s):
    t = s.t; x0, y0 = PX, PY; ed = B_(s, "edison")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.96, 0.92, 0.84); c.fill()
    phonograph(c, x0 + 420, y0 + 380, 1.0, T=s.T)
    label(c, "1877", x0 + 140, y0 + 110, 64, col=(0.55, 0.18, 0.20))
    q = ease(prog(t, ed["talk1"] - 2.4, ed["talk1"] - 1.4))
    if q > 0:
        c.save(); c.translate(x0 + 170, y0 + 230); c.rotate(-0.05); c.scale(q, q)
        rrect(c, -150, -46, 300, 92, 22); fill_stroke(c, (1, 1, 1), lw=5)
        label(c, "\"MARY HAD A", 0, -6, 32, col=INK); label(c, "LITTLE LAMB...\"", 0, 30, 32, col=INK)
        c.restore()

# ---------- 5 Humpty Dumpty (town)
WALL_X0, WALL_X1, WALL_TOP = 1200, 1480, GY - 280
def w_humpty(c, s):
    t = s.t; wb = B_(s, "wobble")
    camx, zoom = cam_base(s, 40, 1.0 + 0.06 * ease(prog(t, B_(s, "perch")["t0"], wb["t0"] + 0.5)) * (1 - ease(prog(t, wb["t1"], wb["t1"] + 0.8))))
    return camx, zoom, lambda: _w_humpty(c, s)

def cannon(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.translate(0, -60); c.rotate(rot)
    rrect(c, -40, -36, 230, 72, 30); fill_stroke(c, (0.30, 0.30, 0.36), lw=6)
    c.arc(190, 0, 34, 0, 2 * math.pi); fill_stroke(c, (0.24, 0.24, 0.30), lw=5)
    c.arc(190, 0, 16, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()
    for wx in (-10, 80):
        c.arc(wx, -20, 40, 0, 2 * math.pi); fill_stroke(c, (0.55, 0.36, 0.22), lw=5)
        c.arc(wx, -20, 8, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()

def egg_shape(c, x, y, s=1.0, crack=0.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, -80); c.curve_to(52, -80, 62, 10, 50, 40); c.curve_to(38, 78, -38, 78, -50, 40); c.curve_to(-62, 10, -52, -80, 0, -80)
    c.close_path(); fill_stroke(c, (0.99, 0.97, 0.92), lw=5)
    if crack > 0:
        c.move_to(-48, 0); c.line_to(-26, -18 * crack); c.line_to(-8, 10 * crack); c.line_to(12, -20 * crack); c.line_to(30, 6 * crack); c.line_to(50, -8 * crack)
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def _w_humpty(c, s):
    t = s.t; pe, wb, egg = B_(s, "perch"), B_(s, "wobble"), B_(s, "egg")
    brick_wall(c, WALL_X0, WALL_X1, WALL_TOP)
    kiki(c, s, KX, look=(1, 0))
    mid = (WALL_X0 + WALL_X1) / 2
    if t < pe["t0"]:
        bruno(c, s, BX - 80, look=(1, -0.3)); return
    if t < wb["t0"] + 0.7:                                               # hop onto the wall, sit proudly, wobble
        q = prog(t, pe["t0"], pe["t0"] + 0.7)
        x = lerp(BX - 80, mid, ease(q)); y = lerp(GY, WALL_TOP - 8, ease(q)) - 180 * math.sin(math.pi * q)
        wob = 0.0 if t < wb["t0"] else 0.35 * math.sin((t - wb["t0"]) * 16) * prog(t, wb["t0"], wb["t0"] + 0.7)
        bruno(c, s, x, y=y, look=(1, -0.3) if t < wb["t0"] else (0, 0.6), shadow=False, rot=wob,
              mood="shock" if t >= wb["t0"] else None, pose="both_up" if t >= wb["t0"] else None)
        return
    if t < wb["t0"] + 1.05:                                              # the great fall
        q = prog(t, wb["t0"] + 0.7, wb["t0"] + 1.05)
        bruno(c, s, mid - 70 * q, y=lerp(WALL_TOP - 8, GY, q * q), rot=-1.2 * q, mood="shock", pose="both_up", shadow=False)
        return
    bx = mid - 70
    lying = t < B_(s, "cannon")["t1"]
    sq = 1 - 0.14 * math.exp(-(t - wb["t0"] - 1.05) * 7)
    if lying:
        bruno(c, s, bx, rot=-1.3, sq=sq, look=(1, -0.3), mood="sad")
        E.stars_ring(c, bx - 220, GY - 110, s.T)
    else:
        holding = t >= egg["t0"]
        up = ease(prog(t, B_(s, "cannon")["t1"], B_(s, "cannon")["t1"] + 0.35))
        bx = lerp(bx, BX, ease(prog(t, B_(s, "cannon")["t1"], B_(s, "cannon")["t1"] + 0.8)))
        bruno(c, s, bx, rot=-1.3 * (1 - up), look=(1, -0.3) if holding else (-1, 0), pose="up" if holding else None)
        if holding:
            q = ease(prog(t, egg["t0"], egg["t0"] + 0.4))
            egg_shape(c, bx + 90, GY - 330 - 40 * q, 0.8 * q + 0.01)

def draw_cannon(c, s):
    t = s.t; x0, y0 = PX, PY; cn = B_(s, "cannon")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.90, 0.98); c.fill()
    hit = prog(t, cn["t0"] + 1.3, cn["t0"] + 2.2)
    c.save(); c.rectangle(x0, y0, PW, PH); c.clip()
    brick_wall(c, x0 + 120, x0 + 540, y0 + 230, y0 + PH)
    if hit > 0: burst(c, x0 + 330, y0 + 230, t, cn["t0"] + 1.3, cn["t0"] + 1.6, 5, rate=40, col=(0.80, 0.40, 0.30), life=0.9)
    cannon(c, x0 + 300 - 120 * ease(hit), y0 + 230 + 260 * hit * hit, 1.0, rot=-0.15 - 1.4 * hit)
    c.restore()
    label(c, "1648?", x0 + PW / 2, y0 + 110, 64, col=(0.55, 0.18, 0.20))

def draw_nineties(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    book_cover(c, x0 + 170, y0 + 190, 210, 240, "OLD BOOKS", "1797-1990", col=(0.45, 0.30, 0.20), rot=-0.05)
    label(c, "NO CANNON", x0 + 170, y0 + 375, 40, col=(0.86, 0.12, 0.16))
    rrect(c, x0 + 380, y0 + 100, 220, 180, 14); fill_stroke(c, (0.30, 0.32, 0.40), lw=6)        # a 1990s computer screen
    c.rectangle(x0 + 400, y0 + 120, 180, 120); c.set_source_rgb(0.20, 0.50, 0.80); c.fill()
    label(c, "1996", x0 + 490, y0 + 200, 46, col=(1, 1, 1))
    c.rectangle(x0 + 450, y0 + 280, 80, 30); fill_stroke(c, (0.30, 0.32, 0.40), lw=5)
    label(c, "CANNON STORY", x0 + 490, y0 + 375, 40, col=(0.55, 0.18, 0.20))

def draw_riddle(c, s):
    t = s.t; x0, y0 = PX, PY; th = t_of(s, "think")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    lines = ["Humpty Dumpty sat on a wall,", "Humpty Dumpty had a great fall.", "All the king's horses",
             "and all the king's men", "couldn't put Humpty together again."]
    for i, ln in enumerate(lines):
        label(c, ln, x0 + PW / 2, y0 + 80 + 46 * i, 30, col=INK, font="Montserrat")
    if t >= th:
        q = back(prog(t, th + 0.3, th + 0.9))
        c.save(); c.translate(x0 + PW / 2, y0 + 350); c.scale(q, q)
        big_text(c, "WHAT IS IT?", 0, 22, 64, fill=(1, 0.86, 0.3), sw=8); c.restore()
    else:
        label(c, "FIRST PRINTED: 1797", x0 + PW / 2, y0 + 360, 38, col=(0.55, 0.18, 0.20))

def draw_egg(c, s):
    t = s.t; x0, y0 = PX, PY; eg = t_of(s, "egg")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.92, 0.78); c.fill()
    brick_wall(c, x0 + 160, x0 + 500, y0 + 260, y0 + PH)
    fall = prog(t, eg + 0.4, eg + 1.0)
    egg_shape(c, x0 + 330 - 160 * fall, y0 + 200 + 190 * fall * fall, 1.0, crack=1.0 if fall >= 1 else 0.0, rot=-1.0 * fall)
    label(c, "AN EGG!", x0 + PW / 2, y0 + 90, 64, col=(0.86, 0.50, 0.10))

# ---------- 6 Oranges and Lemons (town at night)
def w_bells(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_bells(c, s)

def _w_bells(c, s):
    t = s.t; dn, sp = B_(s, "dinner"), B_(s, "spook")
    kiki(c, s, KX, look=(1, 0))
    bx = BX + 40
    if dn["t0"] <= t < dn["t1"] + 0.4:
        bruno(c, s, bx, look=(1, -0.3), pose="up")
        E.hand_bell(c, bx + 110, GY - 330, prog(t, dn["t0"], dn["t0"] + 1.0))
        bowl_food(c, bx - 120, GY - 4, 0.9)
    elif sp["t0"] <= t < sp["t1"] + 0.3:
        q = prog(t, sp["t0"], sp["t0"] + 0.5)
        bruno(c, s, bx, look=(-1, 0), mood="shock", pose="both_up", jump=-90 * math.sin(math.pi * q))
    else:
        bruno(c, s, bx, look=(-1, 0))
        if t >= dn["t1"]: bowl_food(c, bx - 120, GY - 4, 0.9)

def draw_chimes(c, s):
    t = s.t; x0, y0 = PX, PY; ch = t_of(s, "chimes")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.16, 0.18, 0.34); c.fill()
    names = [("ST CLEMENT'S", "Oranges and lemons"), ("ST MARTIN'S", "You owe me five farthings"),
             ("OLD BAILEY", "When will you pay me?"), ("SHOREDITCH", "When I grow rich")]
    for i, (nm, said) in enumerate(names):                              # one row per church: bell, name, what it says
        q = ease(prog(t, ch + 0.3 + 0.6 * i, ch + 0.7 + 0.6 * i))
        if q <= 0: continue
        ry = y0 + 75 + 100 * i
        c.save(); c.translate(x0 + 55, ry - 22); c.scale(0.55 * q, 0.55 * q)
        E.hand_bell(c, 0, 0, ((t - ch - 0.3 - 0.6 * i) * 1.5) % 1 if q >= 1 else 0); c.restore()
        label(c, nm, x0 + 180, ry, 28, a=q, col=(1, 0.86, 0.3))
        label(c, "\"" + said + "\"", x0 + 462, ry, 23, a=q, col=(1, 1, 1), font="Montserrat")

def draw_map(c, s):
    t = s.t; x0, y0 = PX, PY; mp = t_of(s, "map")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.16, 0.18, 0.34); c.fill()
    c.rectangle(x0, y0 + 300, PW, 30); c.set_source_rgb(0.50, 0.48, 0.46); c.fill()
    church_icon(c, x0 + 170, y0 + 300, 0.95)
    q = ease(prog(t, mp + 2.6, mp + 3.4))
    c.save(); c.translate(x0 + 480, y0 + 300); grouped(c, q, lambda: prison_icon(c, 0, 0, 0.9)); c.restore()
    label(c, "ST SEPULCHRE'S", x0 + 170, y0 + 380, 32, col=(1, 0.86, 0.3))
    if q > 0: label(c, "NEWGATE PRISON", x0 + 480, y0 + 380, 32, a=q, col=(1, 1, 1))
    if q > 0.5: arrow(c, x0 + 300, y0 + 180, x0 + 380, y0 + 180, a=q, col=(1, 0.86, 0.3))

def draw_handbell(c, s):
    t = s.t; x0, y0 = PX, PY; hb = B_(s, "handbell")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.08, 0.09, 0.18); c.fill()
    c.save(); c.translate(x0 + 420, y0 + 120)                              # a barred cell window
    c.rectangle(0, 0, 160, 180); c.set_source_rgb(0.30, 0.30, 0.36); c.fill()
    for k in range(5):
        c.move_to(16 + 32 * k, 0); c.line_to(16 + 32 * k, 180); c.set_source_rgb(0.62, 0.62, 0.66); c.set_line_width(6); c.stroke()
    c.restore()
    c.arc(x0 + 150, y0 + 100, 44, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.97, 0.85); c.fill()         # the midnight moon
    label(c, "MIDNIGHT", x0 + 150, y0 + 190, 40, col=(1, 0.86, 0.3))
    ring = ((t - hb["t0"] - 1.2) * 1.25) % 1 if t >= hb["t0"] + 1.2 else 0.0
    E.hand_bell(c, x0 + 260, y0 + 260, ring)
    if ring:
        for k in range(3):
            r = 40 + 26 * k + 30 * ring
            c.arc(x0 + 260, y0 + 300, r, math.radians(-40), math.radians(40)); c.set_source_rgba(1, 1, 1, 0.7 * (1 - ring)); c.set_line_width(4); c.stroke()
    label(c, "1605", x0 + 140, y0 + 400, 50, col=(1, 1, 1))

def draw_later(c, s):
    t = s.t; x0, y0 = PX, PY; la = t_of(s, "later")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    ev = [(1744, "c. 1744\nFirst printed", ease(prog(t, la + 0.4, la + 1.0)), (0.20, 0.50, 0.80)),
          (1845, "1840s\nChopper lines", ease(prog(t, la + 1.2, la + 1.8)), (0.86, 0.12, 0.16))]
    timeline(c, x0 + 90, y0 + 280, PW - 180, 1730, 1860, ev)
    label(c, "~100 YEARS LATER", x0 + PW / 2, y0 + 370, 40, a=ease(prog(t, la + 2.0, la + 2.6)), col=(0.55, 0.18, 0.20))

def draw_case(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.90, 0.86, 0.80); c.fill()
    c.rectangle(x0 + 230, y0 + 340, 200, 100); fill_stroke(c, (0.55, 0.36, 0.22), lw=5)
    rrect(c, x0 + 230, y0 + 110, 200, 230, 8); c.set_source_rgba(0.80, 0.92, 1.0, 0.45); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    E.hand_bell(c, x0 + 330, y0 + 200, 0.0)
    c.move_to(x0 + 260, y0 + 140); c.line_to(x0 + 300, y0 + 120); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.stroke()
    label(c, "STILL THERE TODAY", x0 + PW / 2, y0 + 80, 44, col=(0.55, 0.18, 0.20))

# ---------- 7 Twinkle, Twinkle (dusk)
def w_twinkle(c, s):
    t = s.t; pl = B_(s, "plink")
    camx, zoom = cam_base(s, 0, 1.0 + 0.06 * ease(prog(t, pl["t0"], pl["t0"] + 1.0)) * (1 - ease(prog(t, pl["t1"], pl["t1"] + 0.8))))
    return camx, zoom, lambda: _w_twinkle(c, s)

def _w_twinkle(c, s):
    t = s.t; pi_, pl = B_(s, "piano"), B_(s, "plink")
    for i in range(12):                                                    # twinkling stars in the dusk sky
        R = random.Random(i + 3); sx, sy = R.uniform(150, 1800), R.uniform(80, 360)
        tw = 0.55 + 0.45 * math.sin(s.T * R.uniform(1.5, 3.5) + i)
        star(c, sx, sy, R.uniform(10, 18) * (0.8 + 0.3 * tw), a=tw)
    kiki(c, s, KX, look=(1, 0))
    px = BX + 330
    if t < pi_["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    key = -1
    if pl["t0"] <= t < pl["t1"]:
        for i, nt in enumerate(NOTE_T):
            if 0 <= t - pl["t0"] - nt < 0.25: key = {0: 0, 7: 4, 9: 5}[NOTES[i]]
    away = ease(prog(t, B_(s, "france")["t0"], B_(s, "france")["t0"] + 0.9))
    if away < 1: toy_piano(c, px + 700 * away, GY, 1.0, key=key)
    bruno(c, s, lerp(px - 230, BX, away), look=(1, 0.3) if pl["t0"] <= t < pl["t1"] else (-1, 0), pose="up" if key >= 0 else None)
    for i, nt in enumerate(NOTE_T):                                       # notes float up
        q = prog(t, pl["t0"] + nt, pl["t0"] + nt + 1.6)
        if 0 < q < 1:
            note_glyph(c, px - 120 + 50 * i + 30 * math.sin(q * 6), GY - 300 - 300 * q, 1.6, a=1 - q * q)

def draw_sheet(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.99, 0.97, 0.90); c.fill()
    label(c, "AH! VOUS DIRAI-JE, MAMAN", x0 + PW / 2, y0 + 80, 36, col=(0.25, 0.30, 0.60))
    for k in range(5):
        c.move_to(x0 + 50, y0 + 180 + 18 * k); c.line_to(x0 + PW - 50, y0 + 180 + 18 * k); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    for i, nt in enumerate([0, 0, 4, 4, 5, 5, 4]):
        nx = x0 + 110 + 70 * i; ny = y0 + 252 - 9 * nt
        ell(c, nx, ny, 14, 10); c.set_source_rgb(*INK); c.fill()
        c.move_to(nx + 13, ny); c.line_to(nx + 13, ny - 60); c.set_line_width(4); c.stroke()
    label(c, "FRANCE, 1761", x0 + PW / 2, y0 + 360, 48, col=(0.55, 0.18, 0.20))
    label(c, "Mozart was 5", x0 + PW / 2, y0 + 405, 30, col=INK, font="Montserrat")

def draw_mozart(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.94, 0.90, 0.98); c.fill()
    c.save(); c.translate(x0 + 300, y0 + 320)                                # a grand piano
    c.move_to(-200, -80); c.curve_to(-200, -180, 60, -200, 200, -120); c.line_to(200, -80); c.close_path(); fill_stroke(c, (0.15, 0.15, 0.20), lw=5)
    c.rectangle(-200, -80, 400, 40); fill_stroke(c, (0.15, 0.15, 0.20), lw=5)
    for k in range(16):
        c.rectangle(-190 + 24 * k, -76, 20, 30); c.set_source_rgb(1, 1, 1); c.fill()
    for lx in (-170, 170): C.limb(c, [(lx, -40), (lx, 60)], (0.15, 0.15, 0.20), 14)
    c.restore()
    for i in range(12):
        q = (s.T * 0.4 + i / 12) % 1
        note_glyph(c, x0 + 80 + 42 * i, y0 + 200 - 120 * q, 0.6, a=math.sin(math.pi * q), col=((1, 0.86, 0.3), (0.55, 0.85, 1.0))[i % 2])
    label(c, "12 VARIATIONS", x0 + PW / 2, y0 + 410, 44, col=(0.40, 0.25, 0.60))

def draw_taylor(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    book_cover(c, x0 + 220, y0 + 230, 280, 300, "THE STAR", "1806", col=(0.20, 0.30, 0.60), rot=-0.05)
    star(c, x0 + 500, y0 + 170, 70); star(c, x0 + 560, y0 + 320, 40)
    label(c, "JANE TAYLOR", x0 + 490, y0 + 410, 38, col=(0.20, 0.30, 0.60))

def draw_three(c, s):
    t = s.t; x0, y0 = PX, PY; th = t_of(s, "three")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.94, 0.98); c.fill()
    for i, (nm, col) in enumerate((("TWINKLE,\nTWINKLE", (0.98, 0.78, 0.25)), ("THE ABC\nSONG", (0.40, 0.70, 0.95)),
                                   ("BAA, BAA,\nBLACK SHEEP", (0.45, 0.80, 0.50)))):
        q = back(prog(t, th + 0.4 + 0.5 * i, th + 0.8 + 0.5 * i))
        if q <= 0: continue
        cx = x0 + 120 + 210 * i
        c.save(); c.translate(cx, y0 + 230); c.scale(q, q); c.rotate((i - 1) * 0.06)
        rrect(c, -95, -110, 190, 220, 18); fill_stroke(c, col, lw=6)
        for j, ln in enumerate(nm.split("\n")): label(c, ln, 0, -10 + 40 * j, 30, col=INK)
        note_glyph(c, -20, -60, 0.7, col=(1, 1, 1))
        c.restore()
    label(c, "ONE TUNE", x0 + PW / 2, y0 + 410, 44, a=ease(prog(t, th + 1.8, th + 2.3)), col=(0.55, 0.18, 0.20))

# ---------- 8 Pop Goes the Weasel (town)
def w_weasel(c, s):
    camx, zoom = cam_base(s, 30, 1.0)
    return camx, zoom, lambda: _w_weasel(c, s)

def _w_weasel(c, s):
    t = s.t; cr, po = B_(s, "crank"), B_(s, "pop")
    kiki(c, s, KX, look=(1, 0))
    jx = BX + 300
    crank = (t - cr["t0"]) * 1.4 if cr["t0"] <= t < po["t0"] + 0.15 else 0.0
    pop = prog(t, po["t0"] + 0.1, po["t0"] + 0.6) if t >= po["t0"] else 0.0
    pop *= 1 - prog(t, B_(s, "eagle")["t0"], B_(s, "eagle")["t0"] + 0.35)
    if t >= cr["t0"]:
        jack_box(c, jx, GY, 1.1, crank=crank, pop=pop, T=s.T)
    if t < cr["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    if t < po["t0"] + 0.15:
        bruno(c, s, jx - 190, look=(1, 0.2), pose="present")
    else:
        q = prog(t, po["t0"] + 0.15, po["t0"] + 0.75)
        bruno(c, s, jx - 190 - 150 * ease(q), look=(1, -0.4), mood="shock" if t < po["t1"] + 0.6 else None,
              pose="both_up" if t < po["t1"] else None, jump=-120 * math.sin(math.pi * q))

def pub(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-180, -260, 360, 260); fill_stroke(c, (0.98, 0.92, 0.80), lw=5)
    c.rectangle(-180, -260, 360, 40); fill_stroke(c, (0.20, 0.35, 0.28), lw=5)
    label(c, "THE EAGLE", 0, -228, 30, col=(1, 0.86, 0.3))
    for wx in (-110, 110):
        c.rectangle(wx - 40, -190, 80, 80); fill_stroke(c, (0.99, 0.86, 0.5), lw=4)
    rrect(c, -36, -110, 72, 110, 6); fill_stroke(c, (0.20, 0.35, 0.28), lw=4)
    c.save(); c.translate(150, -120); c.rotate(0.06 * math.sin(T * 2))          # hanging sign with an eagle
    C.limb(c, [(0, 0), (0, 20)], INK, 4)
    rrect(c, -46, 20, 92, 80, 8); fill_stroke(c, (0.20, 0.35, 0.28), lw=4)
    c.move_to(-34, 66); c.curve_to(-14, 40, -6, 46, 0, 56); c.curve_to(6, 46, 14, 40, 34, 66); c.curve_to(10, 56, -10, 56, -34, 66)
    c.set_source_rgb(1, 0.86, 0.3); c.fill()
    c.restore()
    c.restore()

def draw_eagle(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.92, 0.98); c.fill()
    c.rectangle(x0, y0 + 360, PW, 80); c.set_source_rgb(0.55, 0.53, 0.50); c.fill()
    pub(c, x0 + 300, y0 + 360, 1.0, T=s.T)
    rrect(c, x0 + 40, y0 + 40, 220, 56, 12); fill_stroke(c, (0.98, 0.98, 1.0), lw=4)
    label(c, "CITY ROAD", x0 + 150, y0 + 80, 30, col=INK)

def draw_pawn(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    C.limb(c, [(x0 + 200, y0 + 80), (x0 + 200, y0 + 120)], INK, 6)
    c.move_to(x0 + 120, y0 + 120); c.line_to(x0 + 280, y0 + 120); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    sw = 0.08 * math.sin(s.T * 2)
    for (bx, by) in ((x0 + 140, y0 + 230), (x0 + 260, y0 + 230), (x0 + 200, y0 + 330)):
        c.move_to(x0 + 200, y0 + 120); c.line_to(bx + 60 * sw, by - 44); c.set_line_width(4); c.set_source_rgb(*INK); c.stroke()
        c.arc(bx + 60 * sw, by, 44, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.80, 0.25), lw=5)
    label(c, "PAWN SHOP", x0 + 200, y0 + 420, 36, col=(0.55, 0.18, 0.20))
    label(c, "POP =", x0 + 470, y0 + 200, 64, col=INK)
    label(c, "PAWN", x0 + 470, y0 + 280, 64, col=(0.86, 0.50, 0.10))

def draw_money(c, s):
    t = s.t; x0, y0 = PX, PY; mo = t_of(s, "money")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.94, 0.98, 0.90); c.fill()
    c.move_to(x0 + 200, y0 + 300); c.curve_to(x0 + 150, y0 + 200, x0 + 250, y0 + 160, x0 + 260, y0 + 150)
    c.line_to(x0 + 330, y0 + 150); c.curve_to(x0 + 340, y0 + 160, x0 + 440, y0 + 200, x0 + 390, y0 + 300); c.close_path()
    fill_stroke(c, (0.78, 0.60, 0.36), lw=6)                                # a money bag, emptying
    c.move_to(x0 + 262, y0 + 162); c.line_to(x0 + 328, y0 + 162); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    label(c, "£", x0 + 295, y0 + 270, 80, col=(0.45, 0.30, 0.12))
    for i in range(6):
        q = prog(t, mo + 0.6 + 0.18 * i, mo + 1.6 + 0.18 * i)
        if 0 < q < 1:
            coin(c, x0 + 300 + 260 * q * (1 if i % 2 else -1) * 0.8, y0 + 150 - 200 * math.sin(math.pi * q) + 240 * q * q, 22, a=1 - q * q)
    label(c, "UP AND DOWN THE CITY ROAD...", x0 + PW / 2, y0 + 390, 30, col=INK, font="Montserrat")

# ---------- 9 Baa, Baa, Black Sheep (meadow)
def w_baa(c, s):
    camx, zoom = cam_base(s, 30, 1.0)
    return camx, zoom, lambda: _w_baa(c, s)

def _w_baa(c, s):
    t = s.t; bg, dr, wh = B_(s, "bags"), B_(s, "drop"), B_(s, "why")
    lamb(c, BX + 430, GY, 1.2, s.T, black=True, look=(-1, 0), flip=True)
    kiki(c, s, KX, look=(1, 0))
    if t < bg["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    if t < dr["t0"] + 0.2:                                                 # juggling three wool bags
        bruno(c, s, BX, look=(0, -1), pose="both_up", jump=-8 * abs(math.sin(t * 6)))
        n = min(3, 1 + int((t - bg["t0"] - 0.6) / 0.9)) if t > bg["t0"] + 0.6 else 1
        for i in range(n):
            ph = s.T * 3.2 + i * 2 * math.pi / 3
            wool_bag(c, BX + 120 * math.cos(ph), GY - 470 + 90 * math.sin(ph), 0.55, rot=0.4 * math.sin(ph))
        return
    q = prog(t, dr["t0"] + 0.2, dr["t0"] + 0.6)
    bruno(c, s, BX, look=(0, 0.6) if t < wh["t0"] else (1, -0.3), mood="shock" if t < dr["t1"] + 0.5 else None)
    for i, dx in enumerate((-150, 120, 20)):
        y = lerp(GY - 470, GY, q * q) if q < 1 else GY
        wool_bag(c, BX + dx, y, 0.55, rot=(0.3, -0.4, 0.15)[i] * q)
    if t < dr["t1"] + 0.4:
        burst(c, BX, GY - 30, t, dr["t0"] + 0.5, dr["t0"] + 0.8, 23, rate=40, col=(0.99, 0.98, 0.95), life=0.9)

def draw_tax(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    wool_bag(c, x0 + 200, y0 + 380, 1.4)
    for i in range(5):
        coin(c, x0 + 430 + 26 * (i % 2), y0 + 360 - 30 * i, 34)
    label(c, "1275", x0 + PW / 2, y0 + 90, 64, col=(0.55, 0.18, 0.20))
    label(c, "A TAX ON WOOL", x0 + PW / 2, y0 + 150, 36, col=INK)

def draw_gap(c, s):
    t = s.t; x0, y0 = PX, PY; gp = t_of(s, "gap")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    ev = [(1275, "1275\nWool tax", 1.0, (0.86, 0.50, 0.10)),
          (1744, "c. 1744\nFirst printed", ease(prog(t, gp + 1.4, gp + 2.0)), (0.20, 0.50, 0.80))]
    timeline(c, x0 + 80, y0 + 260, PW - 160, 1240, 1780, ev)
    q = ease(prog(t, gp + 2.2, gp + 3.0))
    if q > 0:
        label(c, "~470 YEARS APART", x0 + PW / 2, y0 + 340, 40, a=q, col=(0.55, 0.18, 0.20))
        label(c, "no link found", x0 + PW / 2, y0 + 390, 30, a=q, col=INK, font="Montserrat")

def draw_cloth(c, s):
    t = s.t; x0, y0 = PX, PY; cl = t_of(s, "cloth")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.90, 0.94, 0.98); c.fill()
    lamb(c, x0 + 190, y0 + 360, 0.8, s.T, black=True)
    arrow(c, x0 + 320, y0 + 240, x0 + 410, y0 + 240)
    q = ease(prog(t, cl + 0.6, cl + 1.4))
    c.save(); c.translate(x0 + 520, y0 + 240); c.scale(q + 0.01, 1)                 # a dark woollen scarf
    for k in range(6):
        c.rectangle(-70, -120 + 40 * k, 140, 40); c.set_source_rgb(*((0.22, 0.22, 0.28) if k % 2 else (0.30, 0.30, 0.36))); c.fill()
    c.rectangle(-70, -120, 140, 240); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    label(c, "NO DYE NEEDED", x0 + PW / 2, y0 + 410, 40, a=q, col=(0.55, 0.18, 0.20))

# ---------- outro (town)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; rg = B_(s, "ring_end")
    if t < rg["t0"]:
        kiki(c, s, KX, look=(1, 0))
        bruno(c, s, BX, look=(1, -0.3) if s.t >= B_(s, "last")["t0"] else (-1, 0))
        return
    q = t - rg["t0"]                                                      # a little spin-and-hop dance, then "all fall down"
    fall = prog(t, rg["t0"] + 1.8, rg["t0"] + 2.1)
    hop = -30 * abs(math.sin(q * 7)) * (1 - fall)
    flip = int(q / 0.3) % 2 == 1 and fall == 0
    kiki(c, s, KX + 60, look=(1, 0), jump=hop, flip=flip, pose="wave", mood="happy")
    bruno(c, s, BX - 20, rot=1.4 * ease(fall), look=(-1, -0.2), jump=hop, flip=flip and fall == 0, pose="both_up")
    posy(c, (KX + BX) / 2 + 20, GY - 360 - 20 * math.sin(t * 6), 1.1, rot=0.3 * math.sin(t * 4))

WORLD = {"intro": w_intro, "rosie": w_rosie, "bridge": w_bridge, "jack": w_jack, "lamb": w_lamb, "humpty": w_humpty,
         "bells": w_bells, "twinkle": w_twinkle, "weasel": w_weasel, "baa": w_baa, "outro": w_outro}

def rhyme_overlays(c, s):
    k = s.seg["key"]
    if k == "rosie":
        card_panel(c, s, "plague", "story", "THE TIMELINE", draw_plague_tl)
        card_panel(c, s, "curtsy", None, "THE OLDEST VERSIONS", draw_curtsy)
    elif k == "bridge":
        card_panel(c, s, "romans", None, "THE FIRST BRIDGE", draw_romans)
        card_panel(c, s, "fire", None, "LONDON, 1136", draw_fire)
        card_panel(c, s, "stone", "ice", "OLD LONDON BRIDGE", draw_stone)
    elif k == "jack":
        card_panel(c, s, "france", None, "FRANCE", draw_france)
        card_panel(c, s, "book", None, "THE DATES", draw_jack_tl)
        card_panel(c, s, "paper", None, "IN THE RHYME", draw_paper)
    elif k == "lamb":
        card_panel(c, s, "farm", None, "A REAL FARM", draw_farm)
        card_panel(c, s, "school", None, "THE SCHOOL", draw_school)
        card_panel(c, s, "poem", None, "THE POEM", draw_poem)
        card_panel(c, s, "edison", None, "THOMAS EDISON", draw_edison)
    elif k == "humpty":
        card_panel(c, s, "cannon", None, "THE STORY", draw_cannon)
        card_panel(c, s, "nineties", None, "THE EVIDENCE", draw_nineties)
        card_panel(c, s, "riddle", "think", "THE RHYME", draw_riddle)
        card_panel(c, s, "egg", None, "THE ANSWER", draw_egg)
    elif k == "bells":
        card_panel(c, s, "chimes", None, "THE RHYME", draw_chimes, dark=True)
        card_panel(c, s, "map", None, "LONDON", draw_map, dark=True)
        card_panel(c, s, "handbell", None, "THE EXECUTION BELL", draw_handbell, dark=True)
        card_panel(c, s, "later", None, "A TWIST", draw_later)
        card_panel(c, s, "stamp", None, "ST SEPULCHRE'S CHURCH", draw_case)
    elif k == "twinkle":
        card_panel(c, s, "france", None, "THE TUNE", draw_sheet)
        card_panel(c, s, "mozart", None, "MOZART", draw_mozart)
        card_panel(c, s, "taylor", None, "THE WORDS", draw_taylor)
        card_panel(c, s, "three", None, "SAME TUNE", draw_three)
    elif k == "weasel":
        card_panel(c, s, "eagle", None, "LONDON", draw_eagle)
        card_panel(c, s, "pawn", None, "1850s SLANG", draw_pawn)
        card_panel(c, s, "money", None, "THE SONG", draw_money)
    elif k == "baa":
        card_panel(c, s, "tax", None, "ENGLAND", draw_tax)
        card_panel(c, s, "gap", None, "THE DATES", draw_gap)
        card_panel(c, s, "cloth", None, "BLACK WOOL", draw_cloth)

def rhyme_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno mid-fall with his posies, petals flying: THE PLAGUE?!"""
    s = E.make_state(5.0, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 60.0, 1.5
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "town", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1300
    bruno(c, s, bx, y=GY - 30, rot=-0.6, mood="panic", look=(-0.6, -0.6), pose="both_up", shadow=True)
    for i in range(5):
        posy(c, bx - 260 + 140 * i, GY - 520 + 90 * math.sin(i * 1.7), 1.2, rot=0.5 * i)
    c.restore()
    E.paint_layer(c, "town", "front", camx, zoom)
    big_text(c, "THE", 520, 250, 150, fill=(1, 1, 1), sw=18)
    big_text(c, "PLAGUE?!", 560, 450, 220, fill=(1, 0.86, 0.3), sw=22)
    c.save(); c.translate(560, 575); c.rotate(math.radians(-4))
    big_text(c, "NURSERY RHYMES: REAL OR FAKE?", 0, 0, 54, fill=(0.55, 0.85, 1.0), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.VERDICT.update({"MYTH": (("FAKE!",), (0.86, 0.12, 0.16)), "TRUE": (("REAL!",), (0.10, 0.62, 0.30))})
E.VERDICT_SHORT.update({"MYTH": "FAKE", "TRUE": "REAL"})
E.CARD_LABELS = ("REAL", "FAKE")
E.ITEM_WORD = "RHYME"
E.TITLE_TEXT = "REAL OR FAKE?"
E.END_SUB = "Which secret surprised you most?"
E.plate = rhyme_plate
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("THE PLAGUE?", "rosie"), ("A FALLING BRIDGE?", "bridge"), ("A KING'S CROWN?", "crown"),
             ("A REAL LAMB?", "lamb"), ("A GIANT CANNON?", "cannon"), ("AN EXECUTION BELL?", "bell")]
E.MONTAGE_ART = montage_rhymes
E.TITLE_SUB = "The dark secrets of nursery rhymes"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = rhyme_overlays
E.FRAME_FILTER = rhyme_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "dance", "flop", "spooky", "montage", "title", "card", "guess", "actout", "thud", "plague", "printed",
             "story", "curtsy", "stamp", "idiom", "build", "collapse", "rubble", "romans", "fire", "stone", "ice",
             "climb", "tumble", "france", "book", "paper", "walk", "follow", "notice", "farm", "school", "poem", "edison",
             "keep", "perch", "wobble", "cannon", "nineties", "riddle", "think", "egg", "dinner", "chimes", "map", "handbell",
             "spook", "later", "piano", "plink", "mozart", "taylor", "abc", "three", "crank", "pop", "eagle", "pawn",
             "money", "bags", "drop", "tax", "gap", "why", "cloth", "board_fill", "last", "ring_end", "end")
E.TEXTS = dict(
    title="Is \"Ring Around the Rosie\" Really About the Plague? Nursery Rhyme Secrets Put to the Test 🌹",
    hook=("Is \"Ring Around the Rosie\" secretly about the plague? Did London Bridge really fall down? Was Humpty Dumpty a "
          "cannon? Did Mozart write \"Twinkle, Twinkle\"? Kiki and Bruno test the dark secrets behind nine nursery rhymes: "
          "real, or made up? Guess along and keep score: how many will you get right?"),
    facts=("Every story is checked: when \"Ring a Ring o' Roses\" was first written down (1800s) and when the plague story "
           "appeared (after World War Two); London Bridge burning in 1136 and losing five arches to ice in 1282; \"Jack and "
           "Jill\" in print around 1765, decades before 1793; Mary Sawyer's lamb in Sterling, Massachusetts, the 1830 poem and "
           "Edison's 1877 phonograph test; the riddle behind \"Humpty Dumpty\" (printed 1797) and the 1990s cannon story; "
           "St Sepulchre's execution bell (1605) and the later \"chopper\" lines; the French tune of \"Twinkle, Twinkle\" "
           "(1761), Mozart's variations and Jane Taylor's 1806 words; the Eagle on City Road; and the 1275 wool tax "
           "versus \"Baa, Baa, Black Sheep\" (printed around 1744)."),
    hashtags="#IdiomZoo #nurseryrhymes #mythbusting #funfacts #history #learnenglish",
    tags=["idiom zoo", "nursery rhymes", "nursery rhyme origins", "dark nursery rhymes", "ring around the rosie",
          "ring around the rosie plague", "london bridge is falling down", "jack and jill", "mary had a little lamb",
          "humpty dumpty", "oranges and lemons", "twinkle twinkle little star mozart", "pop goes the weasel",
          "baa baa black sheep", "myth busting", "real or fake", "history facts"])

if __name__ == "__main__":
    E.main(sys.argv)
