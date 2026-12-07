# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #4 - "Did 'Saved by the Bell' Come from People Buried Alive? Phrase Origins Put to the Test"
(1920x1080, 30 fps). Same engine and look as films #1-#3 (film_animal_sayings.py); this file supplies the script,
scenes, props and texts. Shared props come from film_body_sayings.py and film_weather_sayings.py.

Each saying comes with a popular origin story; Kiki checks whether the STORY is real (REAL / FAKE).
Facts used (kept conservative):
 1 Saved by the bell: 19th-century "safety coffins" with bells were really patented, but there is no record of anyone
   being saved by one; the phrase comes from boxing (the bell ends the round), late 1800s.                -> FAKE
 2 Steal someone's thunder: John Dennis devised a new stage-thunder effect for his play Appius and Virginia
   (Drury Lane, 1709); it flopped, the effect was then used in Macbeth, and he complained they "steal my thunder".
                                                                                                          -> REAL
 3 Barking up the wrong tree: from raccoon hunting with dogs in America; in print by 1832.                -> REAL
 4 Spill the beans: the "ancient Greeks voted with beans" story has no evidence; the phrase is American, early
   1900s.                                                                                                 -> FAKE
 5 A wild goose chase: originally a horse race in which riders had to follow the leader like geese in formation;
   used by Shakespeare in Romeo and Juliet (1590s).                                                       -> FAKE
 6 Turn a blind eye: Nelson at Copenhagen (1801) put his telescope to his blind eye and said he could not see the
   signal (told by an officer who was there); he lost the sight of that eye in 1794 and never wore a patch. But the
   phrase is older: the Oxford English Dictionary records it in 1698. Nelson made it famous, he didn't start it. -> FAKE
 7 OK: Boston Morning Post, 1839, "o.k." = "oll korrect", part of a jokey abbreviation fad; spread by the 1840
   "Old Kinderhook" O.K. clubs of Martin Van Buren's campaign.                                            -> REAL
 8 Pass the buck: 19th-century American poker; the "buck" marked the dealer (possibly a buckhorn-handled knife);
   Harry Truman's desk sign "The buck stops here!".                                                       -> REAL
 9 The whole nine yards: earliest examples are small-town American newspapers of the 1900s-1910s, some saying
   "the whole six yards"; the kilt, sail, cement-truck and other stories have no evidence.                -> FAKE

  python film_phrase_origins.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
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
from film_body_sayings import ell, panel, label, arrow, win
from film_weather_sayings import cloud, bolt, snowflake

SLUG = "IdiomZoo_Phrase_Origins_Put_to_the_Test"

SEGMENTS = [
    dict(key="intro", set="day", music="Monkeys_Spinning_Monkeys", chapter="Real or fake?", beats=[
        A("open", 0.6),
        B("Help! Kiki! I've been buried alive!", "panic", act="ring", pad=0.2),
        K("Bruno, you buried yourself. I watched you do it.", "sly", pad=0.3),
        B("I'm testing a saying! They say 'saved by the bell' comes from people who were buried alive, and rang a bell to be rescued!",
          "excited", pad=0.1),
        K("That's one of the most famous word stories in the world. But is it true? Today, we're testing the stories behind nine famous sayings.",
          "wise", pad=0.1),
        A("montage", 4.4),
        K("Some stories are real. Some are totally made up. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="bell", set="day", music="Investigations", n=1, chapter="1. Saved by the bell",
         saying="'SAVED BY THE BELL' CAME FROM PEOPLE BURIED ALIVE", board="Saved by the bell: people buried alive",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. 'Saved by the bell' comes from people who were buried alive, and rang a bell to be rescued. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Listen to my bell. Somebody save me!", "excited", act="ring2", pad=0.2),
        K("Long ago, some people really were afraid of being buried by mistake. And inventors did design coffins with a bell on top, just in case.",
          "wise", act="patent", chip="SAFETY COFFINS WERE REAL INVENTIONS"),
        K("But nobody has ever found a record of anyone being saved by one.", "sly", act="norecord",
          chip="NO ONE WAS EVER SAVED BY ONE"),
        B("Then where does the saying come from?", "shock", act="popout", pad=0.2),
        K("Boxing! When a boxer is about to be knocked out, the bell rings, the round ends, and the boxer is saved.", "happy",
          act="boxing", chip="IT COMES FROM BOXING"),
        K("The spooky coffin story was stuck onto it much later. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when you're saved by the bell, something rescues you from trouble at the very last moment.", "wise", act="idiom",
          idiom=("saved by the bell", "rescued from trouble at the last moment")),
        A("out", 0.9),
    ]),
    dict(key="thunder", set="dusk", music="Sneaky_Snitch", n=2, chapter="2. Steal someone's thunder",
         saying="'STEAL SOMEONE'S THUNDER' CAME FROM A REAL THEFT OF THUNDER", board="Steal someone's thunder: a real theft",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. 'Steal someone's thunder' comes from somebody who really stole thunder. Real, or fake?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Nobody can steal thunder. It would never fit in a bag.", "happy", act="bag", pad=0.2),
        K("Believe it or not, it really happened. In seventeen-oh-nine, a London playwright called John Dennis invented a new way to make the sound of thunder on stage.",
          "wise", act="stage", chip="LONDON, 1709"),
        A("rumble", 1.5),
        K("But his play was a flop, and it closed after just a few nights.", "wise", act="flop", chip="HIS PLAY FLOPPED"),
        K("Soon after, he went to see another play, Macbeth, and heard his very own thunder!", "happy", act="macbeth",
          chip="THEN HE HEARD HIS THUNDER IN MACBETH"),
        B("They stole his thunder!", "shock", pad=0.2),
        K("That's exactly what he complained: they won't let my play run, but they steal my thunder! Real!", "happy",
          act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone steals your thunder, they take the attention that should have been yours.", "wise", act="idiom",
          idiom=("steal someone's thunder", "take the attention that should be yours")),
        A("out", 0.9),
    ]),
    dict(key="tree", set="meadow", music="Quirky_Dog", n=3, chapter="3. Barking up the wrong tree",
         saying="'BARKING UP THE WRONG TREE' CAME FROM REAL HUNTING DOGS", board="Barking up the wrong tree: hunting dogs",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. 'Barking up the wrong tree' comes from real hunting dogs. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! I'm a dog, so I'm the expert. There's a raccoon up this tree. I can smell it!", "excited", act="sniff", pad=0.1),
        A("bark", 1.6),
        K("Bruno. It's in the other tree.", "sly", act="other", pad=0.3),
        K("About two hundred years ago in America, hunters used dogs to chase raccoons at night.", "wise", act="night",
          chip="AMERICA, EARLY 1800s"),
        K("A raccoon would climb a tree, and the dog would bark at the bottom until the hunter came.", "wise", act="climb"),
        K("But raccoons are clever. Sometimes they crept across the branches into another tree, and the dog kept barking at the wrong one!",
          "happy", act="sneak", chip="THE RACCOON SNEAKS AWAY"),
        B("Now I know exactly how those dogs felt.", "sad", pad=0.2),
        K("The saying was already in print in eighteen thirty-two. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when you're barking up the wrong tree, you're looking for the answer in the wrong place.", "wise", act="idiom",
          idiom=("barking up the wrong tree", "looking in the wrong place")),
        A("out", 0.9),
    ]),
    dict(key="beans", set="room", music="Fluffing_a_Duck", n=4, chapter="4. Spill the beans",
         saying="'SPILL THE BEANS' CAME FROM ANCIENT GREEK BEAN VOTES", board="Spill the beans: ancient Greek votes",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. 'Spill the beans' comes from ancient Greece, where people voted with beans. Real, or fake?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! And spilling beans is easy. Watch this!", "excited", act="grab", pad=0.1),
        A("spill", 1.4),
        B("Oops. And Kiki, your surprise party is on Saturday.", "happy", act="oops", pad=0.2),
        K("Bruno! That was a secret!", "panic", act="secret", pad=0.2),
        K("Well, you just spilled the beans, twice. But the ancient Greek story? Nobody has found the saying in ancient Greece.",
          "sly", act="greek", chip="NOT FOUND IN ANCIENT GREECE"),
        K("It first shows up in American newspapers, only about a hundred years ago.", "wise", act="news",
          chip="FIRST SEEN: AMERICA, EARLY 1900s"),
        K("Why beans? Nobody knows for sure. The voting story was made up to fit. Fake!", "happy", act="stamp", verdict="MYTH",
          pad=0.9),
        K("So when you spill the beans, you tell a secret that was supposed to stay hidden.", "wise", act="idiom",
          idiom=("spill the beans", "tell a secret")),
        B("Speaking of secrets. There's cake, too.", "happy", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="goose", set="river", music="Carefree", n=5, chapter="5. A wild goose chase",
         saying="'A WILD GOOSE CHASE' CAME FROM CHASING WILD GEESE", board="A wild goose chase: chasing geese",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number five. 'A wild goose chase' started with people chasing wild geese. Real, or fake?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("Real! I've chased geese all morning, and I haven't caught a single one!", "excited", act="chase", pad=0.1),
        A("run", 2.2),
        K("The very first wild goose chase wasn't about catching geese at all. It was a horse race!", "happy", act="race",
          chip="IT WAS A HORSE RACE"),
        K("One rider took the lead, and the others had to follow exactly behind, like wild geese flying in a V.", "wise",
          act="vee", chip="FOLLOW THE LEADER, LIKE GEESE"),
        K("Shakespeare used it in Romeo and Juliet, more than four hundred years ago.", "wise", act="romeo",
          chip="ROMEO AND JULIET, 1590s"),
        B("So nobody was chasing any geese?", "shock", pad=0.2),
        K("Not in the race! Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("Today, a wild goose chase means a long, hopeless search for something you'll never find.", "wise", act="idiom",
          idiom=("a wild goose chase", "a long, hopeless search")),
        A("out", 0.9),
    ]),
    dict(key="blindeye", set="dusk", music="Life_of_Riley", n=6, chapter="6. Turn a blind eye",
         saying="'TURN A BLIND EYE' CAME FROM AN ADMIRAL'S TELESCOPE", board="Turn a blind eye: an admiral's telescope",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. 'Turn a blind eye' comes from a famous admiral, who held a telescope to his blind eye. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Look, I'm an admiral now. I see nothing!", "excited", act="patch", pad=0.1),
        K("In eighteen-oh-one, the British admiral Horatio Nelson was in a huge sea battle at Copenhagen.", "wise", act="battle",
          chip="COPENHAGEN, 1801"),
        K("His commander raised a flag signal, telling him to stop fighting.", "wise", act="signal", chip="THE SIGNAL: STOP!"),
        K("Nelson had lost the sight in one eye years before. So he lifted his telescope to his blind eye, and said: I really do not see the signal!",
          "happy", act="scope", chip="TELESCOPE TO HIS BLIND EYE"),
        B("He pretended not to see it! Clever.", "excited", pad=0.2),
        K("And a bonus fact: Nelson never wore an eye patch. His eye looked normal. It just couldn't see.", "sly", act="nopatch",
          chip="NO EYE PATCH!"),
        B("So the saying really comes from him!", "excited", pad=0.2),
        K("Here's the twist. The saying is older than the battle. It was already in print in sixteen ninety-eight, more than a hundred years before.",
          "sly", act="older", chip="IN PRINT BY 1698!"),
        K("Nelson didn't invent it. He just made it famous. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when you turn a blind eye, you pretend not to notice something.", "wise", act="idiom",
          idiom=("turn a blind eye", "pretend not to notice")),
        A("out", 0.9),
    ]),
    dict(key="ok", set="room", music="Wallpaper", n=7, chapter="7. OK",
         saying="'OK' STARTED AS A JOKE SPELLING", board="OK: a joke spelling", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. 'OK' started out as a joke spelling mistake. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Everybody knows OK stands for... Only Kibble!", "happy", act="kibble", pad=0.2),
        K("Not quite. In eighteen thirty-nine, newspaper writers in Boston had a silly fashion: short forms of words, spelled wrong on purpose.",
          "wise", act="paper", chip="BOSTON, 1839"),
        K("O.K. was short for 'all correct', spelled the silly way, with an O and a K.", "happy", act="spell",
          chip="O.K. = 'OLL KORRECT'"),
        B("That's terrible spelling!", "shock", pad=0.2),
        K("Most of those jokes disappeared. But a year later, a presidential campaign used O.K. in its slogans, and it spread everywhere.",
          "wise", act="spread", chip="1840: O.K. SPREADS"),
        K("Now it's one of the most used words on the planet. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when something is OK, it's all right, or good enough.", "wise", act="idiom",
          idiom=("OK", "all right, good enough", "WORD")),
        B("So my spelling isn't wrong. It's just early.", "happy", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="buck", set="meadow", music="Sneaky_Snitch", n=8, chapter="8. Pass the buck",
         saying="'PASS THE BUCK' CAME FROM AN OLD CARD GAME", board="Pass the buck: an old card game", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. 'Pass the buck' comes from an old card game. Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! A buck is a dollar. Here, Kiki. I'm passing you the buck.", "happy", act="dollar", pad=0.2),
        K("Thanks. But this saying is older than that. In the eighteen hundreds, card players in America used a little marker to show whose turn it was to deal.",
          "wise", act="cards", chip="A MARKER IN CARD GAMES"),
        K("It was called the buck. One idea is that it was often a pocket knife with a buckhorn handle, made from a deer's antler.",
          "wise", act="horn", chip="BUCKHORN = DEER ANTLER"),
        K("If a player didn't want to deal, they could pass the buck to the next player.", "happy", act="pass",
          chip="PASS IT ON"),
        K("Much later, an American president, Harry Truman, kept a sign on his desk that said: the buck stops here.", "wise",
          act="sign", chip="PRESIDENT TRUMAN'S DESK"),
        K("Meaning, no passing the blame. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone passes the buck, they make someone else take the blame.", "wise", act="idiom",
          idiom=("pass the buck", "make someone else take the blame")),
        A("out", 0.9),
    ]),
    dict(key="yards", set="snow", music="Carefree", n=9, chapter="9. The whole nine yards",
         saying="'THE WHOLE NINE YARDS' CAME FROM THE CLOTH IN A KILT", board="The whole nine yards: cloth in a kilt",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("And saying number nine. 'The whole nine yards' comes from the nine yards of cloth in a Scottish kilt. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Nine yards of warm cloth. Perfect for the snow. Wrap me up!", "excited", act="wrap", pad=0.1),
        A("spin", 1.8),
        B("Kiki, I can't move my legs.", "sad", act="stuck", pad=0.2),
        K("Nobody knows where the saying comes from. People have guessed kilts, ship sails, cement trucks, and lots more.", "wise",
          act="guesses", chip="KILTS? SAILS? CEMENT TRUCKS?"),
        K("But the oldest examples are from small American newspapers in the early nineteen hundreds.", "wise", act="old",
          chip="FIRST PRINTED: EARLY 1900s"),
        K("And some of them said, the whole six yards!", "happy", act="six", chip="SOMETIMES IT WAS SIX YARDS!"),
        B("Six? Then why am I wearing nine?", "shock", pad=0.2),
        K("Exactly. If it were really about a kilt, the number wouldn't keep changing. Every story so far is made up. Fake!",
          "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when you go the whole nine yards, you give it everything you've got.", "wise", act="idiom",
          idiom=("the whole nine yards", "everything, all the way")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's four real and five fake. How many did you guess right? Tell us in the comments!", "happy",
          act="cta", pad=0.3),
        B("I got all nine right!", "excited"),
        K("Bruno. You got one.", "sly", pad=0.3),
        B("One? Then I'm ringing my bell anyway.", "happy", act="last", pad=0.2),
        A("bell_end", 1.6),
        A("end", 3.4),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("swish", 0.1, None)], "ring": [("bell", 0.0, None), ("bell", 0.55, None), ("bell", 1.1, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "ring2": [("bell", 0.0, None), ("bell", 0.5, None)], "patent": [("pop", 0.3, 0.3)], "popout": [("whoosh", 0.0, 0.4), ("boing", 0.15, 0.5)],
    "boxing": [("bell", 0.7, None)],
    "bag": [("swish", -0.2, None)], "stage": [("pop", 0.3, 0.3)], "rumble": [("thunder", 0.05, None)], "macbeth": [("thunder", 1.0, None)],
    "sniff": [("whoosh", -0.2, 0.4)], "bark": [("pop", 0.1 + 0.45 * i, 0.25) for i in range(3)], "other": [("pop", 0.3, 0.3)],
    "night": [("pop", 0.3, 0.3)], "sneak": [("swish", 1.0, None)],
    "grab": [("pop", -0.2, 0.3)], "spill": [("whoosh", 0.0, 0.4)] + [("plop", 0.3 + 0.12 * i, None) for i in range(6)],
    "greek": [("pop", 0.3, 0.3)], "news": [("rustle", 0.2, None)],
    "chase": [("whoosh", -0.3, 0.4)], "run": [("gallop", 0.0, 2.0), ("flutter", 0.3, None)], "race": [("gallop", 0.4, 1.6)],
    "romeo": [("rustle", 0.3, None)],
    "patch": [("pop", -0.2, 0.3)], "battle": [("thunder", 0.4, None)], "signal": [("pop", 0.5, 0.3)], "scope": [("swish", 2.0, None)],
    "nopatch": [("boing", 0.3, 0.4)],
    "kibble": [("crunch", 1.4, None)], "paper": [("rustle", 0.2, None)], "spell": [("ding", 0.8, None), ("ding", 1.8, None)],
    "spread": [("pop", 0.4 + 0.3 * i, 0.2) for i in range(8)],
    "dollar": [("swish", 0.0, None)], "cards": [("rustle", 0.3, None)], "pass": [("swish", 0.4 + 0.9 * i, None) for i in range(3)],
    "sign": [("ding", 0.4, None)],
    "wrap": [("whoosh", -0.2, 0.4)], "spin": [("whoosh", 0.0, 1.6)], "stuck": [("boing", 0.1, 0.4)],
    "guesses": [("pop", 0.5 + 0.6 * i, 0.25) for i in range(3)], "old": [("rustle", 0.2, None)], "six": [("ding", 0.5, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "bell_end": [("bell", 0.1, None), ("bell", 0.6, None)], "end": [("ding", 0.2, None)],
}

# ================================================================== props
SAND, SAND_D = (0.95, 0.82, 0.56), (0.83, 0.67, 0.40)

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]

def grouped(c, a, fn):
    """Draw fn() into a group and paint it with alpha a (for multi-part props inside fading panels)."""
    if a <= 0: return
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(min(1.0, a))

def sand_mound(c, x, top=GY - 175, w=210):
    c.move_to(x - w - 60, GY + 6); c.curve_to(x - w, GY - 40, x - w * 0.7, top, x, top)
    c.curve_to(x + w * 0.7, top, x + w, GY - 40, x + w + 60, GY + 6); c.close_path(); fill_stroke(c, SAND, lw=7)
    for i in range(14):
        R = random.Random(i + 31); px = x + R.uniform(-w, w); py = GY - R.uniform(10, (GY - top) * 0.8 * (1 - abs(px - x) / (w + 60)))
        c.arc(px, py, R.uniform(3, 6), 0, 2 * math.pi); c.set_source_rgba(*SAND_D, 0.8); c.fill()

def buried_bruno(c, s, bx, **kw):
    """Bruno sunk to his chin: nothing of him shows below the sand line."""
    c.save(); c.rectangle(-5000, -5000, 12000, 5000 + GY + 4); c.clip()
    bruno(c, s, bx, y=GY + 60, pose="rest", shadow=False, **kw)
    c.restore()

def bell_post(c, x, ring, string_to=None):
    """A little wooden frame stuck in the sand with a bell hanging from it (and a string down to Bruno)."""
    C.limb(c, [(x, GY - 40), (x, GY - 360)], (0.55, 0.36, 0.22), 16)
    C.limb(c, [(x, GY - 360), (x + 95, GY - 360)], (0.55, 0.36, 0.22), 14)
    E.hand_bell(c, x + 95, GY - 312, ring)
    if string_to:
        c.move_to(x + 95, GY - 232); c.curve_to(x + 60, GY - 190, string_to[0] + 60, string_to[1] - 20, *string_to)
        c.set_source_rgba(*INK, 0.85); c.set_line_width(3); c.stroke()

def ring_k(s, act, rate=2.0):
    b = B_(s, act)
    if not (b["t0"] <= s.t < b["t1"] + 0.6): return 0.0
    return ((s.t - b["t0"]) * rate) % 1

def raccoon(c, x, y, s=1.0, flip=False, a=1.0, wave=0.0):
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    for i in range(5):                                                  # ringed tail
        ell(c, -78 - 20 * i, 26 - 12 * i, 24, 17)
        fill_stroke(c, (0.42, 0.42, 0.46) if i % 2 else (0.78, 0.78, 0.80), lw=4, alpha=a)
    ell(c, 0, 26, 74, 50); fill_stroke(c, (0.62, 0.62, 0.66), lw=6, alpha=a)
    for ex in (16, 64):                                                 # ears
        c.move_to(ex - 18, -50); c.line_to(ex - 4, -86); c.line_to(ex + 12, -50); c.close_path()
        fill_stroke(c, (0.55, 0.55, 0.60), lw=5, alpha=a)
    ell(c, 42, -28, 52, 42); fill_stroke(c, (0.75, 0.75, 0.78), lw=6, alpha=a)
    ell(c, 44, -34, 44, 14); c.set_source_rgba(0.18, 0.18, 0.22, a); c.fill()           # the mask
    for ex in (28, 60):
        c.arc(ex, -34, 8, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(ex + 2, -34, 4, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(90, -20, 8, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    if wave > 0:                                                        # a cheeky little wave
        c.save(); c.translate(70, 10); c.rotate(-0.9 - 0.5 * math.sin(wave * 14))
        C.limb(c, [(0, 0), (0, -60)], (0.62, 0.62, 0.66), 16); c.restore()
    c.restore()

def goose(c, x, y, s=1.0, flap=0.0, flip=False, a=1.0):
    """A flying Canada goose (side view), wings flapping with flap (radians)."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    wy = -60 * math.sin(flap)
    c.move_to(-10, -5); c.line_to(-40, wy - 20); c.line_to(30, -5); c.close_path(); fill_stroke(c, (0.48, 0.40, 0.33), lw=4, alpha=a)
    ell(c, 0, 0, 46, 18); fill_stroke(c, (0.62, 0.54, 0.45), lw=5, alpha=a)
    C.limb(c, [(36, -4), (70, -14)], INK, 10)                           # black neck
    ell(c, 78, -16, 14, 10); c.set_source_rgba(*INK, a); c.fill()
    ell(c, 76, -14, 7, 4); c.set_source_rgba(1, 1, 1, a); c.fill()   # white chin strap
    c.move_to(-44, 0); c.line_to(-60, -6); c.line_to(-58, 8); c.close_path(); c.set_source_rgba(*INK, a); c.fill()
    c.move_to(-6, 4); c.line_to(-26, wy * 0.6 + 26); c.line_to(26, 4); c.close_path(); fill_stroke(c, (0.42, 0.35, 0.29), lw=4, alpha=a)
    c.restore()

def horse(c, x, y, s=1.0, t=0.0, col=(0.55, 0.36, 0.22), rider=(0.86, 0.20, 0.20), a=1.0):
    """A little galloping horse with a rider, facing right."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, lx in enumerate((-34, -20, 22, 36)):
        sw = 16 * math.sin(t * 14 + i * 1.7)
        c.move_to(lx, 10); c.line_to(lx + sw, 52); c.set_source_rgba(*INK, a); c.set_line_width(7); c.stroke()
    ell(c, 0, 0, 50, 22); fill_stroke(c, col, lw=5, alpha=a)
    c.move_to(36, -8); c.line_to(58, -40); c.line_to(76, -34); c.line_to(52, -2); c.close_path(); fill_stroke(c, col, lw=5, alpha=a)
    c.move_to(-48, -6); c.curve_to(-70, -10, -74, 10, -66, 22); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    ell(c, -2, -36, 13, 18); fill_stroke(c, rider, lw=4, alpha=a)                       # rider
    c.arc(4, -62, 11, 0, 2 * math.pi); fill_stroke(c, (0.96, 0.80, 0.62), lw=4, alpha=a)
    c.restore()

def ship(c, x, y, s=1.0, flag=None, a=1.0, sway=0.0):
    c.save(); c.translate(x, y + 6 * math.sin(sway)); c.rotate(0.03 * math.sin(sway * 0.7)); c.scale(s, s)
    c.move_to(-150, -20); c.line_to(150, -20); c.line_to(118, 34); c.line_to(-124, 34); c.close_path()
    fill_stroke(c, (0.42, 0.26, 0.16), lw=6, alpha=a)
    c.rectangle(-140, -12, 280, 10); c.set_source_rgba(0.95, 0.85, 0.40, a); c.fill()
    for mx, mh in ((-80, 150), (0, 190), (80, 140)):
        c.move_to(mx, -20); c.line_to(mx, -20 - mh); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        for k in range(2):
            yy = -40 - mh * (0.30 + 0.38 * k); ww = 70 - 14 * k
            c.move_to(mx - ww / 2, yy - 34); c.curve_to(mx - ww / 2 + 8, yy, mx + ww / 2 + 8, yy, mx + ww / 2, yy - 34)
            c.line_to(mx - ww / 2, yy - 34); c.close_path(); fill_stroke(c, (0.98, 0.96, 0.90), lw=4, alpha=a)
    if flag:
        c.rectangle(8, -210, 50, 30); c.set_source_rgba(*flag, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()

def tartan(c, x0, y0, w, h, a=1.0):
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    c.rectangle(x0, y0, w, h); c.set_source_rgba(0.78, 0.12, 0.14, a); c.fill()
    for k in range(-2, int(w / 40) + 3):
        c.rectangle(x0 + 40 * k, y0, 14, h); c.set_source_rgba(0.08, 0.25, 0.14, 0.6 * a); c.fill()
    for k in range(-2, int(h / 40) + 3):
        c.rectangle(x0, y0 + 40 * k, w, 14); c.set_source_rgba(0.08, 0.25, 0.14, 0.6 * a); c.fill()
        c.rectangle(x0, y0 + 40 * k + 22, w, 3); c.set_source_rgba(1.0, 0.85, 0.35, 0.8 * a); c.fill()
    c.restore()

def newspaper(c, x, y, w, h, head, a=1.0, lines=6, hi=None, rot=-0.03):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 8); fill_stroke(c, (0.97, 0.95, 0.88), lw=5, alpha=a)
    c.select_font_face("Anton"); c.set_font_size(h * 0.12); ext = c.text_extents(head)
    c.move_to(-ext.x_advance / 2, -h / 2 + h * 0.16); c.set_source_rgba(*INK, a); show(c, head)
    c.rectangle(-w / 2 + 16, -h / 2 + h * 0.21, w - 32, 4); c.fill()
    for i in range(lines):
        yy = -h / 2 + h * 0.30 + i * h * 0.1
        for col in range(2):
            xx = -w / 2 + 20 + col * (w / 2 - 10)
            c.rectangle(xx, yy, w / 2 - 40, 7); c.set_source_rgba(0.55, 0.55, 0.55, a); c.fill()
    if hi:
        c.select_font_face("Anton"); c.set_font_size(h * 0.16); ext = c.text_extents(hi)
        rrect(c, -ext.x_advance / 2 - 14, h * 0.08, ext.x_advance + 28, h * 0.22, 10)
        c.set_source_rgba(1.0, 0.86, 0.30, a); c.fill()
        c.move_to(-ext.x_advance / 2, h * 0.08 + h * 0.17); c.set_source_rgba(*INK, a); show(c, hi)
    c.restore()

def bean(c, x, y, rot=0.0, a=1.0, col=(0.62, 0.30, 0.20)):
    c.save(); c.translate(x, y); c.rotate(rot); ell(c, 0, 0, 13, 8); fill_stroke(c, col, lw=3, alpha=a); c.restore()

def jar(c, x, y, tilt=0.0, full=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    rrect(c, -48, -120, 96, 120, 18); c.set_source_rgba(0.80, 0.92, 0.98, 0.55 * a); c.fill()
    if full > 0:
        c.save(); rrect(c, -48, -120, 96, 120, 18); c.clip()
        c.rectangle(-48, -120 * full, 96, 120 * full); c.set_source_rgba(0.62, 0.30, 0.20, a); c.fill()
        for i in range(10):
            R = random.Random(i); bean(c, R.uniform(-36, 36), -R.uniform(8, 112 * full), R.uniform(0, 3), a, (0.70, 0.36, 0.24))
        c.restore()
    rrect(c, -48, -120, 96, 120, 18); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    rrect(c, -40, -138, 80, 22, 6); fill_stroke(c, (0.85, 0.30, 0.25), lw=5, alpha=a)
    c.restore()

def dollar(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -70, -32, 140, 64, 8); fill_stroke(c, (0.62, 0.82, 0.56), ink=(0.15, 0.35, 0.18), lw=5, alpha=a)
    c.arc(0, 0, 20, 0, 2 * math.pi); c.set_source_rgba(0.40, 0.62, 0.40, a); c.fill()
    label(c, "$1", 0, 12, 30, a=a, col=(0.12, 0.30, 0.15))
    c.restore()

def pocket_knife(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -46, -11, 70, 22, 10); fill_stroke(c, (0.80, 0.66, 0.46), lw=4, alpha=a)                # buckhorn handle
    for k in range(3):
        c.arc(-30 + 18 * k, 0, 3, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.42, 0.28, a); c.fill()
    c.move_to(24, -8); c.line_to(70, -4); c.line_to(24, 8); c.close_path(); fill_stroke(c, (0.82, 0.85, 0.90), lw=4, alpha=a)
    c.restore()

def telescope(c, x, y, ang, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for x0, w, r in ((0, 60, 13), (54, 60, 16), (108, 70, 20)):
        rrect(c, x0, -r, w, 2 * r, 5); fill_stroke(c, (0.86, 0.66, 0.26), lw=4, alpha=a)
    c.restore()

def eye_patch(c, x, y, a=1.0):
    c.move_to(x - 90, y - 50); c.line_to(x + 80, y - 10); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, x, y - 2, 26, 20); c.set_source_rgba(*INK, a); c.fill()

def question(c, x, y, size=70, a=1.0, col=(1.0, 0.86, 0.3)):
    big_text(c, "?", x, y, size, a=a, fill=col, sw=8)

def red_x(c, x, y, r=60, a=1.0):
    for sgn in (1, -1):
        c.move_to(x - r, y - sgn * r); c.line_to(x + r, y + sgn * r)
        c.set_source_rgba(0.86, 0.12, 0.16, a); c.set_line_width(16); c.set_line_cap(1); c.stroke()

def word_pop(c, txt, x, y, p, size=70, col=(1, 1, 1), rot=-0.12):
    if p <= 0 or p >= 1: return
    k = back(prog(p, 0, 0.35)); a = 1 - ease(prog(p, 0.7, 1.0))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); big_text(c, txt, 0, 0, size, a=a, fill=col, sw=10); c.restore()

# panel frame used by every explanation card
PX, PY, PW, PH = 1180, 272, 660, 440
def card_panel(c, s, a0, a1, tag, draw, dark=False):
    a = win(s, a0, a1)
    if a <= 0: return
    panel(c, PX, PY, PW, PH, a, tag=tag, dark=dark)
    c.save(); rrect(c, PX + 8, PY + 8, PW - 16, PH - 16, 24); c.clip()
    grouped(c, a, lambda: draw(c, s))
    c.restore()

# ================================================================== scenes
# ---------- intro (day): Bruno buried up to his chin, ringing a bell on a post
def w_intro(c, s):
    camx, zoom = cam_base(s, 40, 1.08 - 0.05 * ease(prog(s.t, 0, 3)))
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    bx = BX + 40
    kiki(c, s, KX, look=(1, 0))
    buried_bruno(c, s, bx, look=(-1, -0.2))
    sand_mound(c, bx)
    bell_post(c, bx + 170, ring_k(s, "ring"), string_to=(bx + 30, GY - 150))

def montage_phrases(c, who, T):
    if who == "bell":
        sand_mound(c, W / 2, top=GY - 120, w=300); E.hand_bell(c, W / 2 + 40, 520, (T * 2) % 1)
    elif who == "thunder":
        cloud(c, W / 2, 470, 2.0, col=(0.42, 0.44, 0.55)); bolt(c, W / 2 + 40, 520, W / 2 - 60, 880, 5, w=16)
    elif who == "tree":
        E.tree(c, W / 2 + 120, 640, W / 2 - 80, W / 2 + 260); raccoon(c, W / 2 + 60, 520, 1.1, wave=T)
    elif who == "beans":
        jar(c, W / 2 - 120, 820, tilt=1.1, full=0.5)
        for i in range(16):
            R = random.Random(i); bean(c, W / 2 - 40 + R.uniform(0, 360), 860 + R.uniform(-30, 40), R.uniform(0, 3))
    elif who == "scope":
        ship(c, W / 2, 800, 1.6, sway=T * 2); telescope(c, W / 2 - 330, 560, -0.25, 1.6)
    else:
        tartan(c, W / 2 - 260, 520, 520, 360)
        big_text(c, "9 YARDS?", W / 2, 760, 120, fill=(1, 1, 1), sw=12)

# ---------- 1 saved by the bell (day)
def w_bell(c, s):
    t = s.t; po = B_(s, "popout")
    camx, zoom = cam_base(s, 40 * (1 - ease(prog(t, po["t0"], po["t0"] + 0.8))), 1.0)
    return camx, zoom, lambda: _w_bell(c, s)

def _w_bell(c, s):
    t = s.t; po = B_(s, "popout"); bx = BX + 40
    kiki(c, s, KX, look=(1, 0))
    out = t >= po["t0"]
    if not out:
        buried_bruno(c, s, bx, look=(-1, -0.2))
        sand_mound(c, bx)
    else:
        q = prog(t, po["t0"], po["t0"] + 0.7)
        jump = -260 * math.sin(math.pi * q) if q < 1 else 0
        y0 = GY + 60 * (1 - ease(prog(t, po["t0"], po["t0"] + 0.25)))
        sink = 1 - ease(prog(t, po["t0"], po["t0"] + 0.5))
        sand_mound(c, bx, top=GY - 175 * sink - 25 * (1 - sink), w=210 * (0.4 + 0.6 * sink))
        if q < 0.5 and jump > -60:                                        # still coming out: hide what's under the sand
            c.save(); c.rectangle(-5000, -5000, 12000, 5000 + GY + 4); c.clip()
            bruno(c, s, bx, y=y0, look=(-1, 0), jump=jump, mood="shock"); c.restore()
        else:
            bruno(c, s, bx, y=y0, look=(-1, 0), jump=jump, mood="shock" if q < 1 else None)
        if q < 1: burst(c, bx, GY - 60, t, po["t0"], po["t0"] + 0.35, 91, rate=60, col=SAND, life=0.8)
    bell_post(c, bx + 170, ring_k(s, "ring2"), string_to=None if out else (bx + 30, GY - 150))

def draw_patent(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, 170); c.set_source_rgb(0.62, 0.84, 0.98); c.fill()
    c.rectangle(x0, y0 + 170, PW, PH - 170); c.set_source_rgb(0.52, 0.36, 0.22); c.fill()
    c.rectangle(x0, y0 + 160, PW, 18); c.set_source_rgb(0.40, 0.68, 0.32); c.fill()
    rrect(c, x0 + 170, y0 + 300, 330, 90, 14); fill_stroke(c, (0.36, 0.22, 0.12), lw=6)                 # the coffin
    c.rectangle(x0 + 318, y0 + 120, 22, 180); fill_stroke(c, (0.55, 0.55, 0.58), lw=5)                   # the pipe
    C.limb(c, [(x0 + 300, y0 + 150), (x0 + 300, y0 + 60), (x0 + 380, y0 + 60)], (0.55, 0.36, 0.22), 10)
    E.hand_bell(c, x0 + 380, y0 + 86, ((s.t - B_(s, "patent")["t0"]) * 1.5) % 1)
    label(c, "PATENT", x0 + 560, y0 + 70, 40, col=(0.86, 0.12, 0.16))
    label(c, "1800s", x0 + 560, y0 + 112, 34, col=INK)
    if s.t >= B_(s, "norecord")["t0"]:
        q = prog(s.t, B_(s, "norecord")["t0"] + 0.3, B_(s, "norecord")["t0"] + 0.6)
        if q > 0: red_x(c, x0 + 335, y0 + 340, 70 * back(q))

def draw_boxing(c, s):
    x0, y0 = PX, PY; t = s.t - B_(s, "boxing")["t0"]
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.14, 0.16, 0.26); c.fill()
    c.rectangle(x0, y0 + 300, PW, 140); c.set_source_rgb(0.30, 0.55, 0.85); c.fill()
    for px in (x0 + 70, x0 + PW - 70):
        c.rectangle(px - 12, y0 + 110, 24, 200); fill_stroke(c, (0.85, 0.85, 0.88), lw=4)
    for k in range(3):
        c.move_to(x0 + 70, y0 + 150 + 45 * k); c.line_to(x0 + PW - 70, y0 + 150 + 45 * k)
        c.set_source_rgb(0.90, 0.20, 0.22); c.set_line_width(9); c.stroke()
    sway = math.sin(t * 6)                                               # two gloves trading punches
    for gx, sgn in ((x0 + 260 + 30 * sway, 1), (x0 + 400 - 30 * sway, -1)):
        ell(c, gx, y0 + 250, 46, 38); fill_stroke(c, (0.86, 0.14, 0.18) if sgn > 0 else (0.20, 0.40, 0.86), lw=6)
    E.hand_bell(c, x0 + 120, y0 + 60, ((t - 0.7) * 2) % 1 if t > 0.7 else 0)
    if t > 0.7: word_pop(c, "DING!", x0 + 210, y0 + 80, prog(t, 0.7, 2.2), 54, col=(1.0, 0.86, 0.3))

# ---------- 2 steal someone's thunder (dusk)
def w_thunder(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_thunder(c, s)

def sack(c, x, y, s=1.0, open_=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 0); c.curve_to(-80, -90, -40, -130, -50 * open_ - 10, -150); c.line_to(50 * open_ + 10, -150)
    c.curve_to(40, -130, 80, -90, 60, 0); c.close_path(); fill_stroke(c, (0.80, 0.66, 0.42), lw=6)
    ell(c, 0, -150, 50 * open_ + 10, 14 * open_ + 3); fill_stroke(c, (0.45, 0.33, 0.18), lw=5)
    c.restore()

def _w_thunder(c, s):
    t = s.t; bg = B_(s, "bag")
    kiki(c, s, KX, look=(1, 0))
    holding = bg["t0"] <= t < B_(s, "stage")["t1"]
    bruno(c, s, BX, look=(0.3, -1) if holding else (-1, 0), pose="both_up" if holding else None)
    if holding:
        sack(c, BX + 20, GY - 380 + dog_bob(s, mouth(s, "bruno")), 0.9)
        if t < bg["t1"]: cloud(c, BX + 40, 160, 1.0, col=(0.45, 0.47, 0.58))

def stage_box(c, x0, y0, shake=0.0, poster=None):
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.22, 0.10, 0.12); c.fill()
    c.rectangle(x0, y0 + 330, PW, 110); c.set_source_rgb(0.62, 0.42, 0.24); c.fill()
    for k in range(9):
        c.rectangle(x0, y0 + 334 + 12 * k, PW, 2); c.set_source_rgba(0.45, 0.28, 0.14, 0.6); c.fill()
    for side in (0, 1):                                                  # red curtains
        cx = x0 if side == 0 else x0 + PW
        sg = 1 if side == 0 else -1
        c.move_to(cx, y0); c.line_to(cx + sg * 150, y0); c.curve_to(cx + sg * 90, y0 + 150, cx + sg * 130, y0 + 260, cx + sg * 70, y0 + 330)
        c.line_to(cx, y0 + 330); c.close_path(); fill_stroke(c, (0.80, 0.12, 0.16), lw=5)
    c.rectangle(x0, y0, PW, 40); c.set_source_rgb(0.70, 0.10, 0.14); c.fill()
    c.save(); c.translate(x0 + PW / 2 + 8 * math.sin(shake * 40) * (shake > 0), y0 + 70)                # the thunder machine
    c.rectangle(-12, 0, 24, 30); c.set_source_rgb(*INK); c.fill()
    c.rectangle(-110, 30, 220, 200); fill_stroke(c, (0.68, 0.70, 0.74), lw=6)
    for k in range(4):
        c.move_to(-90, 60 + 44 * k); c.curve_to(-30, 50 + 44 * k + 12 * math.sin(shake * 30 + k), 30, 70 + 44 * k, 90, 60 + 44 * k)
        c.set_source_rgba(0.45, 0.47, 0.52, 1); c.set_line_width(4); c.stroke()
    c.restore()
    if poster:
        rrect(c, x0 + PW / 2 - 130, y0 + 300, 260, 60, 10); fill_stroke(c, (1.0, 0.92, 0.70), lw=5)
        label(c, poster, x0 + PW / 2, y0 + 345, 40, col=(0.55, 0.08, 0.10))

def draw_stage(c, s):
    t = s.t; rb = B_(s, "rumble")
    shake = prog(t, rb["t0"], rb["t1"]) if rb["t0"] <= t < rb["t1"] + 0.2 else 0.0
    stage_box(c, PX, PY, shake)
    if shake > 0:
        word_pop(c, "RUMBLE!", PX + PW / 2, PY + 200, prog(t, rb["t0"], rb["t1"] + 0.2), 70, col=(1.0, 0.86, 0.3))
    fl = B_(s, "flop")
    if t >= fl["t0"]:
        q = prog(t, fl["t0"] + 0.2, fl["t0"] + 0.5)
        c.save(); c.translate(PX + PW / 2, PY + 330); c.rotate(-0.1); c.scale(back(q), back(q))
        rrect(c, -170, -50, 340, 90, 12); c.set_source_rgb(0.86, 0.12, 0.16); c.fill()
        label(c, "CLOSED!", 0, 22, 60, col=(1, 1, 1)); c.restore()

def draw_macbeth(c, s):
    t = s.t - B_(s, "macbeth")["t0"]
    stage_box(c, PX, PY, clamp((t - 1.0) / 1.5) if 1.0 < t < 2.6 else 0.0, poster="MACBETH")
    for k in range(6):                                                   # the audience, one of them leaping up
        hx = PX + 70 + 104 * k; jump = 40 * ease(prog(t, 2.0, 2.4)) if k == 4 else 0
        c.arc(hx, PY + PH - 30 - jump, 34, math.pi, 2 * math.pi); c.set_source_rgb(0.08, 0.06, 0.10); c.fill()
        c.arc(hx, PY + PH - 78 - jump, 22, 0, 2 * math.pi); c.fill()
    if t > 2.1: word_pop(c, "MY THUNDER!", PX + 480, PY + 120, prog(t, 2.1, 4.2), 50, col=(1.0, 0.86, 0.3))

# ---------- 3 barking up the wrong tree (meadow)
T1X, T2X = 1330, 1720
def w_tree(c, s):
    t = s.t; nt = B_(s, "night")
    camx, zoom = cam_base(s, 80 * ease(prog(t, B_(s, "sniff")["t0"], B_(s, "sniff")["t0"] + 1.0)) * (1 - ease(prog(t, nt["t0"], nt["t0"] + 0.8))), 1.0)
    return camx, zoom, lambda: _w_tree(c, s)

def _w_tree(c, s):
    t = s.t; T = s.T; sn, bk, ot = B_(s, "sniff"), B_(s, "bark"), B_(s, "other")
    E.tree(c, T1X, GY - 470, T1X - 150, T1X + 120)
    E.tree(c, T2X, GY - 430, T2X - 120, T2X + 140)
    peek = ease(prog(t, ot["t0"], ot["t0"] + 0.5))
    if peek > 0: raccoon(c, T2X + 30, GY - 470 - 40 * peek, 0.75, flip=True, wave=T if during(s, "other") else 0.0)
    kiki(c, s, KX, look=(1, 0))
    walk = ease(prog(t, sn["t0"], sn["t0"] + 1.2)) * (1 - ease(prog(t, B_(s, "night")["t0"], B_(s, "night")["t0"] + 1.0)))
    bx = lerp(BX, T1X - 170, walk)
    barking = bk["t0"] <= t < bk["t1"]
    bruno(c, s, bx, look=(0.6, -1) if barking or sn["t0"] + 1.2 <= t < ot["t1"] else (-1, 0),
          pose="both_up" if barking else None, jump=-30 * abs(math.sin(t * 9)) if barking else 0.0)
    for i in range(3):
        word_pop(c, "WOOF!", bx + 90 + 60 * i, GY - 420 - 50 * i, prog(t, bk["t0"] + 0.1 + 0.45 * i, bk["t0"] + 0.9 + 0.45 * i), 64)

def draw_night(c, s):
    t = s.t; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.08, 0.10, 0.22); c.fill()
    c.arc(x0 + PW - 90, y0 + 80, 40, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.95, 0.80); c.fill()
    for i in range(18):
        R = random.Random(i + 7); c.arc(x0 + R.uniform(20, PW - 20), y0 + R.uniform(20, 180), R.uniform(1.5, 3), 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.rectangle(x0, y0 + 380, PW, 60); c.set_source_rgb(0.10, 0.22, 0.14); c.fill()
    for tx in (x0 + 190, x0 + 470):                                      # two tree silhouettes
        c.rectangle(tx - 14, y0 + 220, 28, 170); c.set_source_rgb(0.05, 0.12, 0.08); c.fill()
        for dx, dy, r in ((-60, 200, 70), (40, 180, 80), (0, 140, 70)):
            c.arc(tx + dx, y0 + dy, r, 0, 2 * math.pi); c.fill()
    cl, sk = B_(s, "climb"), B_(s, "sneak")
    q = ease(prog(t, sk["t0"] + 0.8, sk["t0"] + 2.6))
    rx = lerp(x0 + 200, x0 + 470, q); ry = y0 + 170 - 40 * math.sin(math.pi * q)
    c.arc(rx - 10, ry, 7, 0, 2 * math.pi); c.arc(rx + 12, ry, 7, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.95, 0.5); c.fill()     # glowing eyes
    dx = x0 + 150                                                        # the hound, still at the first tree
    c.save(); c.translate(dx, y0 + 372)
    ell(c, 0, 0, 52, 22); c.set_source_rgb(0.62, 0.45, 0.28); c.fill()
    c.move_to(34, -10); c.line_to(54, -52); c.line_to(80, -40); c.line_to(52, -2); c.close_path(); c.fill()
    for lx in (-34, -16, 22, 38): c.rectangle(lx, 10, 8, 26); c.fill()
    c.restore()
    for i in range(2):
        word_pop(c, "WOOF!", dx + 110, y0 + 270 - 30 * i, prog(t, cl["t0"] + 0.5 + 1.2 * i + (sk["t0"] - cl["t0"] if i else 0), cl["t0"] + 1.7 + 1.2 * i + (sk["t0"] - cl["t0"] if i else 0)), 40)

# ---------- 4 spill the beans (room)
def w_beans(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_beans(c, s)

def _w_beans(c, s):
    t = s.t; gb, sp = B_(s, "grab"), B_(s, "spill")
    kiki(c, s, KX, look=(1, 0), pose="both_up" if during(s, "secret") else None)
    bruno(c, s, BX, look=(-1, 0), pose="present" if gb["t0"] <= t < sp["t1"] else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    tilt = 1.9 * ease(prog(t, sp["t0"], sp["t0"] + 0.5))
    if gb["t0"] <= t < B_(s, "news")["t1"]:
        jar(c, BX + 120, GY - 150 + bob, tilt=tilt, full=1 - 0.6 * ease(prog(t, sp["t0"] + 0.3, sp["t0"] + 1.0)))
    n = int(30 * ease(prog(t, sp["t0"] + 0.3, sp["t0"] + 1.2)))
    for i in range(n):                                                   # beans bounce across the floor and stay
        R = random.Random(i + 300); tx = BX + 170 + R.uniform(-40, 380); t0 = sp["t0"] + 0.3 + i * 0.03
        q = clamp((t - t0) / 0.6); y = lerp(GY - 220, GY - 6, q * q) - 30 * math.sin(math.pi * clamp((t - t0 - 0.6) / 0.3)) * (t > t0 + 0.6)
        bean(c, lerp(BX + 200, tx, q), y, R.uniform(0, 3))

def draw_greek(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.93, 0.80); c.fill()
    for k in range(4):                                                   # a little temple
        c.rectangle(x0 + 150 + 100 * k, y0 + 170, 40, 200); fill_stroke(c, (0.96, 0.96, 0.94), lw=5)
    c.move_to(x0 + 120, y0 + 170); c.line_to(x0 + 330, y0 + 80); c.line_to(x0 + 540, y0 + 170); c.close_path()
    fill_stroke(c, (0.96, 0.96, 0.94), lw=5)
    c.rectangle(x0 + 120, y0 + 370, 420, 26); fill_stroke(c, (0.90, 0.90, 0.88), lw=5)
    for i in range(7): bean(c, x0 + 230 + 32 * i, y0 + 415, 0.3 * i)
    q = prog(s.t, B_(s, "greek")["t0"] + 2.2, B_(s, "greek")["t0"] + 2.6)
    question(c, x0 + 330, y0 + 150, 120)
    if q > 0: red_x(c, x0 + 330, y0 + 260, 120 * back(q))

def draw_news(c, s):
    newspaper(c, PX + PW / 2, PY + PH / 2 + 38, 460, 330, "THE DAILY NEWS", hi="SPILLS THE BEANS!")
    label(c, "AMERICA, EARLY 1900s", PX + PW / 2, PY + 66, 36, col=INK)

# ---------- 5 a wild goose chase (river)
def w_goose(c, s):
    t = s.t; rn = B_(s, "run")
    camx, zoom = cam_base(s, 200 * ease(prog(t, rn["t0"], rn["t1"])) * (1 - ease(prog(t, B_(s, "race")["t0"], B_(s, "race")["t0"] + 1.0))), 1.0)
    return camx, zoom, lambda: _w_goose(c, s)

def _w_goose(c, s):
    t = s.t; T = s.T; ch, rn, ra = B_(s, "chase"), B_(s, "run"), B_(s, "race")
    gq = ease(prog(t, rn["t0"] + 0.2, rn["t1"] + 0.6))
    for i, (dx, dy) in enumerate(((0, 0), (-90, 50), (-90, -50), (-180, 100))):
        gx = lerp(1450, 2400, gq) + dx; gy = lerp(GY - 120, 240, gq) + dy * gq
        if gx < W + 200: goose(c, gx, gy, 0.9, flap=T * 9 + i)
    kiki(c, s, KX, look=(1, 0))
    run = ch["t0"] <= t < ra["t0"] + 0.6
    bx = BX + 380 * ease(prog(t, rn["t0"], rn["t1"])) * (1 - ease(prog(t, ra["t0"], ra["t0"] + 0.8)))
    bruno(c, s, bx, look=(1, -0.4) if run else (-1, 0), pose="both_up" if during(s, "run") else None,
          jump=-40 * abs(math.sin(t * 10)) if during(s, "run") else 0.0, flip=False)

def draw_race(c, s):
    t = s.t; x0, y0 = PX, PY; vq = ease(prog(t, B_(s, "vee")["t0"] + 0.3, B_(s, "vee")["t0"] + 1.2))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.62, 0.84, 0.98); c.fill()
    c.rectangle(x0, y0 + 250, PW, 190); c.set_source_rgb(0.46, 0.74, 0.36); c.fill()
    lead = (x0 + 470, y0 + 330)
    for i, (dx, dy) in enumerate(((0, 0), (-110, -46), (-110, 46), (-220, -92), (-220, 92))):
        hx = lead[0] + dx * (0.35 + 0.65 * vq) + 6 * math.sin(t * 3 + i); hy = lead[1] + dy * 0.75
        horse(c, hx, hy, 0.7, t=t + i * 0.3, rider=((0.86, 0.20, 0.20), (0.20, 0.40, 0.86), (0.98, 0.70, 0.20), (0.40, 0.70, 0.40), (0.60, 0.35, 0.75))[i])
    if vq > 0:                                                           # the geese flying in the same V overhead
        for i, (dx, dy) in enumerate(((0, 0), (-70, -28), (-70, 28), (-140, -56), (-140, 56))):
            goose(c, x0 + 440 + dx, y0 + 120 + dy * 0.8, 0.5, flap=s.T * 9 + i, a=vq)

def draw_romeo(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.94, 0.84); c.fill()
    rrect(c, x0 + 140, y0 + 70, 380, 300, 16); fill_stroke(c, (0.55, 0.18, 0.20), lw=6)                 # a book
    c.rectangle(x0 + 160, y0 + 90, 340, 260); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    label(c, "ROMEO", x0 + 330, y0 + 170, 56, col=(0.55, 0.18, 0.20))
    label(c, "AND", x0 + 330, y0 + 215, 32, col=INK)
    label(c, "JULIET", x0 + 330, y0 + 280, 56, col=(0.55, 0.18, 0.20))
    label(c, "W. SHAKESPEARE", x0 + 330, y0 + 330, 26, col=INK, font="Montserrat")
    c.save(); c.translate(x0 + 540, y0 + 250); c.rotate(0.5)                                          # a quill
    c.move_to(0, -120); c.curve_to(40, -60, 30, 40, 0, 100); c.curve_to(-20, 40, -30, -60, 0, -120); c.close_path()
    fill_stroke(c, (0.98, 0.98, 0.98), lw=5); c.restore()

# ---------- 6 turn a blind eye (dusk)
def w_blindeye(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_blindeye(c, s)

def _w_blindeye(c, s):
    t = s.t; pt, npatch = B_(s, "patch"), B_(s, "nopatch")
    kiki(c, s, KX, look=(1, 0))
    bob = dog_bob(s, mouth(s, "bruno"))
    on = pt["t0"] <= t
    bruno(c, s, BX, look=(1, -0.2) if on else (-1, 0), pose="rest" if on else None)
    if on:
        ex, ey = BX + 34, GY - 268 + bob                                 # his right eye (screen right, facing right)
        lift = ease(prog(t, npatch["t0"] + 0.2, npatch["t0"] + 0.6))
        if lift < 1: eye_patch(c, ex, ey - 160 * lift, a=1 - lift)
        sc_in = ease(prog(t, pt["t0"], pt["t0"] + 0.4))
        telescope(c, ex + 14, ey + 4, -0.18, 1.0 * sc_in)

def draw_battle(c, s):
    t = s.t; x0, y0 = PX, PY; sg, sc = B_(s, "signal"), B_(s, "scope")
    g = cairo.LinearGradient(0, y0, 0, y0 + PH); g.add_color_stop_rgb(0, 0.98, 0.70, 0.45); g.add_color_stop_rgb(1, 0.95, 0.85, 0.70)
    c.rectangle(x0, y0, PW, PH); c.set_source(g); c.fill()
    c.rectangle(x0, y0 + 300, PW, 140); c.set_source_rgb(0.20, 0.42, 0.62); c.fill()
    for i in range(4):                                                   # cannon smoke
        R = random.Random(i + 70); px = x0 + R.uniform(150, 520); py = y0 + R.uniform(200, 280)
        r = 30 + 10 * math.sin(s.T * 2 + i); c.arc(px, py, r, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.95, 0.95, 0.55); c.fill()
    flag = (0.98, 0.80, 0.10) if t >= sg["t0"] + 0.4 else None
    ship(c, x0 + 470, y0 + 300, 0.75, flag=flag, sway=s.T * 1.5)
    if flag and sg["t0"] + 0.4 <= t < sc["t0"]:
        c.arc(x0 + 495, y0 + 145, 46, 0, 2 * math.pi); c.set_source_rgba(1, 0.2, 0.2, 0.9); c.set_line_width(6); c.stroke()
        label(c, "STOP!", x0 + 495, y0 + 80, 44, col=(0.86, 0.12, 0.16))
    ship(c, x0 + 160, y0 + 330, 0.55, sway=s.T * 1.3 + 1)
    if t >= sc["t0"]:                                                    # Nelson, telescope to his blind eye
        q = ease(prog(t, sc["t0"], sc["t0"] + 0.5))
        c.save(); c.translate(x0 + 150, y0 + 300 - 60 * q)
        ell(c, 0, -50, 40, 60); c.set_source_rgb(0.12, 0.14, 0.30); c.fill()
        c.arc(0, -130, 30, 0, 2 * math.pi); c.set_source_rgb(0.96, 0.80, 0.62); c.fill()
        c.move_to(-60, -150); c.curve_to(-20, -200, 20, -200, 60, -150); c.close_path(); c.set_source_rgb(*INK); c.fill()    # bicorne
        telescope(c, 22, -134, -0.22, 0.75)
        c.restore()

def draw_book(c, s):
    """An old printed book open at a page dated 1698, the phrase highlighted."""
    t = s.t - B_(s, "older")["t0"]; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.93, 0.89, 0.80); c.fill()
    cx, cy = x0 + PW / 2, y0 + PH / 2 + 22
    rrect(c, cx - 290, cy - 165, 580, 340, 18); fill_stroke(c, (0.52, 0.28, 0.16), lw=6)
    for side in (-1, 1):
        px = cx if side > 0 else cx - 268
        c.rectangle(px, cy - 150, 268, 310); fill_stroke(c, (0.99, 0.95, 0.83), lw=4)
    c.move_to(cx, cy - 150); c.line_to(cx, cy + 160); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    q = back(prog(t, 0.3, 0.8))
    c.save(); c.translate(cx - 134, cy + 10); c.scale(max(1e-3, q), max(1e-3, q)); label(c, "1698", 0, 30, 96, col=(0.55, 0.20, 0.12)); c.restore()
    for i in range(8):
        if i == 4: continue
        c.rectangle(cx + 26, cy - 118 + i * 34, 218 - 40 * (i % 3 == 2), 7); c.set_source_rgb(0.55, 0.52, 0.48); c.fill()
    h = ease(prog(t, 1.2, 1.8))
    if h > 0:
        c.select_font_face("Anton"); c.set_font_size(34); ext = c.text_extents("A BLIND EYE")
        rrect(c, cx + 134 - ext.x_advance / 2 - 10, cy + 2, (ext.x_advance + 20) * h, 44, 8); c.set_source_rgb(1.0, 0.86, 0.30); c.fill()
        label(c, "A BLIND EYE", cx + 134, cy + 37, 34, col=INK)

# ---------- 7 OK (room)
def w_ok(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_ok(c, s)

def _w_ok(c, s):
    t = s.t; kb = B_(s, "kibble")
    kiki(c, s, KX, look=(1, 0))
    bruno(c, s, BX, look=(-1, 0))
    if kb["t0"] <= t < B_(s, "paper")["t1"]:
        a = ease(prog(t, kb["t0"], kb["t0"] + 0.3))
        x, y = BX + 190, GY - 10
        c.move_to(x - 90, y - 70); c.line_to(x + 90, y - 70); c.line_to(x + 70, y); c.line_to(x - 70, y); c.close_path()
        fill_stroke(c, (0.20, 0.55, 0.85), lw=6, alpha=a)
        for i in range(9):
            R = random.Random(i + 40); c.arc(x - 60 + R.uniform(0, 120), y - 78 - R.uniform(0, 18), 12, 0, 2 * math.pi)
            fill_stroke(c, (0.62, 0.38, 0.18), lw=3, alpha=a)
        label(c, "O.K.", x, y - 20, 40, a=a, col=(1, 1, 1))

def draw_paper(c, s):
    newspaper(c, PX + PW / 2, PY + PH / 2 + 10, 460, 360, "BOSTON MORNING POST", hi="o.k.", rot=0.02)

def draw_spell(c, s):
    t = s.t - B_(s, "spell")["t0"]; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    c.select_font_face("Anton"); c.set_font_size(78)
    def word(txt, y, hl):
        ext = c.text_extents(txt); x = x0 + PW / 2 - ext.x_advance / 2
        for i, ch in enumerate(txt):
            e2 = c.text_extents(ch); c.move_to(x, y); c.set_source_rgb(*((0.86, 0.12, 0.16) if i in hl else INK)); show(c, ch); x += e2.x_advance
    word("ALL CORRECT", y0 + 120, ())
    if t > 0.8: word("OLL KORRECT", y0 + 240, (0, 4))
    if t > 1.8:
        q = back(prog(t, 1.8, 2.2)); c.save(); c.translate(x0 + PW / 2, y0 + 360); c.scale(q, q)
        big_text(c, "O.K.", 0, 0, 110, fill=(1.0, 0.86, 0.3), sw=12); c.restore()
    if 0.8 < t:
        arrow(c, x0 + PW / 2, y0 + 140, x0 + PW / 2, y0 + 168, col=INK, lw=6)

def draw_spread(c, s):
    t = s.t - B_(s, "spread")["t0"]; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.20, 0.30, 0.55); c.fill()
    label(c, "1840", x0 + PW / 2, y0 + 80, 60, col=(1.0, 0.86, 0.3))
    for i in range(int(clamp((t - 0.4) / 2.6) * 14)):
        R = random.Random(i + 90); bx, by = x0 + R.uniform(80, PW - 80), y0 + R.uniform(140, PH - 60)
        c.arc(bx, by, 44, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.98, 0.98), lw=5)
        label(c, "O.K.", bx, by + 12, 32, col=(0.86, 0.12, 0.16))

# ---------- 8 pass the buck (meadow)
def w_buck(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_buck(c, s)

def _w_buck(c, s):
    t = s.t; dl, cd = B_(s, "dollar"), B_(s, "cards")
    kiki(c, s, KX, look=(1, 0), pose="present" if cd["t0"] <= t < cd["t0"] + 1.5 else None)
    bruno(c, s, BX, look=(-1, 0), pose="present" if during(s, "dollar") else None)
    if dl["t0"] <= t < cd["t0"] + 1.5:
        q = ease(prog(t, dl["t0"] + 1.5, dl["t1"]))
        dollar(c, lerp(BX - 130, KX + 120, q), GY - 210 - 40 * math.sin(math.pi * q), 1.0, rot=-0.2 + 0.4 * q)

def draw_cards(c, s):
    t = s.t; x0, y0 = PX, PY; ps = B_(s, "pass")
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.30, 0.20, 0.14); c.fill()
    ell(c, x0 + PW / 2, y0 + 240, 270, 160); fill_stroke(c, (0.16, 0.50, 0.30), lw=8)
    seats = [(x0 + PW / 2, y0 + 110), (x0 + PW / 2 + 220, y0 + 240), (x0 + PW / 2, y0 + 370), (x0 + PW / 2 - 220, y0 + 240)]
    for i, (sx, sy) in enumerate(seats):
        for k in range(3):
            c.save(); c.translate(sx, sy); c.rotate(-0.3 + 0.3 * k)
            rrect(c, -22, -32, 44, 64, 6); fill_stroke(c, (0.98, 0.98, 0.98), lw=3); c.restore()
    hop = clamp((t - ps["t0"] - 0.4) / 0.9) if t >= ps["t0"] else 0
    n = int(hop) if t < ps["t0"] else min(3, int((t - ps["t0"] - 0.4) / 0.9)) if t >= ps["t0"] + 0.4 else 0
    f = ((t - ps["t0"] - 0.4) / 0.9) % 1 if ps["t0"] + 0.4 <= t < ps["t0"] + 0.4 + 2.7 else 0.0
    a_, b_ = seats[n % 4], seats[(n + 1) % 4]
    mx = lerp(a_[0], b_[0], ease(f)); my = lerp(a_[1], b_[1], ease(f)) - 60 * math.sin(math.pi * f)
    sc = 1.0 + 0.6 * ease(prog(t, B_(s, "horn")["t0"], B_(s, "horn")["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "horn")["t1"] - 0.3, B_(s, "horn")["t1"])))
    pocket_knife(c, mx + 40, my + 60, 0.9 * sc, rot=0.2)
    label(c, "THE BUCK", mx + 40, my + 115, 30, col=(1.0, 0.86, 0.3))

def draw_sign(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.90, 0.96); c.fill()
    c.rectangle(x0, y0 + 300, PW, 140); c.set_source_rgb(0.45, 0.28, 0.16); c.fill()
    c.move_to(x0 + 120, y0 + 300); c.line_to(x0 + 170, y0 + 170); c.line_to(x0 + 490, y0 + 170); c.line_to(x0 + 540, y0 + 300); c.close_path()
    fill_stroke(c, (0.36, 0.24, 0.14), lw=6)
    rrect(c, x0 + 165, y0 + 185, 330, 100, 10); c.set_source_rgb(0.96, 0.94, 0.86); c.fill()
    label(c, "THE BUCK", x0 + 330, y0 + 228, 44, col=INK)
    label(c, "STOPS HERE!", x0 + 330, y0 + 274, 44, col=INK)

# ---------- 9 the whole nine yards (snow)
def w_yards(c, s):
    t = s.t; sp = B_(s, "spin")
    camx, zoom = cam_base(s, 0, 1.0 + 0.05 * ease(prog(t, sp["t0"], sp["t1"])) * (1 - ease(prog(t, B_(s, "guesses")["t0"], B_(s, "guesses")["t0"] + 0.8))))
    return camx, zoom, lambda: _w_yards(c, s)

def _w_yards(c, s):
    t = s.t; sp = B_(s, "spin")
    kiki(c, s, KX, look=(1, 0))
    k = ease(prog(t, sp["t0"], sp["t1"]))
    wob = 0.08 * math.sin(t * 14) * (1 - k) if during(s, "spin") else 0.0
    bruno(c, s, BX, look=(-1, 0), pose="rest" if k > 0 else None, rot=wob)
    if k > 0:
        bob = dog_bob(s, mouth(s, "bruno"))
        top = GY - 20 - 175 * k
        c.save(); c.translate(BX, 0); c.rotate(wob)
        rrect(c, -125, top + bob, 250, GY + 6 - top - bob, 40); c.save(); c.clip(); tartan(c, -125, top + bob - 20, 250, GY - top + 40); c.restore()
        rrect(c, -125, top + bob, 250, GY + 6 - top - bob, 40); c.set_source_rgba(*INK, 1); c.set_line_width(7); c.stroke()
        for i in range(4):                                               # the wraps
            yy = top + bob + 30 + i * 40
            if yy < GY - 10:
                c.move_to(-120, yy); c.curve_to(-40, yy + 24, 40, yy + 24, 120, yy - 6); c.set_source_rgba(*INK, 0.5); c.set_line_width(4); c.stroke()
        c.restore()

def draw_guesses(c, s):
    t = s.t - B_(s, "guesses")["t0"]; x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    for i, cx in enumerate((x0 + 120, x0 + 330, x0 + 540)):
        q = back(prog(t, 0.5 + 0.6 * i, 0.9 + 0.6 * i))
        if q <= 0: continue
        c.save(); c.translate(cx, y0 + 230); c.scale(q, q)
        if i == 0:                                                       # a kilt
            c.move_to(-70, -80); c.line_to(70, -80); c.line_to(90, 80); c.line_to(-90, 80); c.close_path()
            c.save(); c.clip(); tartan(c, -100, -90, 200, 180); c.restore()
            c.move_to(-70, -80); c.line_to(70, -80); c.line_to(90, 80); c.line_to(-90, 80); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        elif i == 1:                                                     # a sail
            c.move_to(0, -100); c.line_to(0, 90); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
            c.move_to(6, -96); c.line_to(90, 70); c.line_to(6, 70); c.close_path(); fill_stroke(c, (0.98, 0.98, 0.98), lw=5)
            c.move_to(-90, 90); c.line_to(90, 90); c.line_to(60, 120); c.line_to(-60, 120); c.close_path(); fill_stroke(c, (0.55, 0.36, 0.22), lw=5)
        else:                                                            # a cement truck
            rrect(c, -90, -10, 120, 70, 10); fill_stroke(c, (0.98, 0.70, 0.20), lw=5)
            c.rectangle(30, 10, 60, 50); fill_stroke(c, (0.30, 0.50, 0.85), lw=5)
            ell(c, -30, -10, 70, 48); fill_stroke(c, (0.85, 0.85, 0.88), lw=5)
            for wx in (-60, 60): c.arc(wx, 66, 18, 0, 2 * math.pi); fill_stroke(c, INK, lw=3)
        c.restore()
        question(c, cx, y0 + 410, 60)

def draw_old(c, s):
    t = s.t; sx = B_(s, "six")
    newspaper(c, PX + PW / 2, PY + PH / 2 + 38, 460, 330, "SMALL TOWN GAZETTE", hi="THE WHOLE SIX YARDS" if t >= sx["t0"] + 0.3 else "THE WHOLE NINE YARDS")
    label(c, "EARLY 1900s", PX + PW / 2, PY + 66, 38, col=INK)

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    kiki(c, s, KX, look=(1, 0))
    bruno(c, s, BX, look=(1, -0.3) if s.t >= B_(s, "last")["t0"] else (-1, 0))
    bell_post(c, BX + 200, ring_k(s, "bell_end", 2.5))

WORLD = {"intro": w_intro, "bell": w_bell, "thunder": w_thunder, "tree": w_tree, "beans": w_beans, "goose": w_goose,
         "blindeye": w_blindeye, "ok": w_ok, "buck": w_buck, "yards": w_yards, "outro": w_outro}

def phrase_overlays(c, s):
    k = s.seg["key"]
    if k == "bell":
        card_panel(c, s, "patent", "norecord", "AN 1800s INVENTION", draw_patent)
        card_panel(c, s, "boxing", None, "THE BOXING RING", draw_boxing)
    elif k == "thunder":
        card_panel(c, s, "stage", "flop", "A LONDON THEATRE, 1709", draw_stage)
        card_panel(c, s, "macbeth", None, "A FEW WEEKS LATER", draw_macbeth)
    elif k == "tree":
        card_panel(c, s, "night", "sneak", "AMERICA, EARLY 1800s", draw_night, dark=True)
    elif k == "beans":
        card_panel(c, s, "greek", None, "ANCIENT GREECE?", draw_greek)
        card_panel(c, s, "news", None, "WHERE IT REALLY SHOWS UP", draw_news)
    elif k == "goose":
        card_panel(c, s, "race", "vee", "A HORSE RACE, 1500s", draw_race)
        card_panel(c, s, "romeo", None, "SHAKESPEARE", draw_romeo)
    elif k == "blindeye":
        card_panel(c, s, "battle", "scope", "COPENHAGEN, 1801", draw_battle)
        card_panel(c, s, "older", None, "IN PRINT, 1698", draw_book)
    elif k == "ok":
        card_panel(c, s, "paper", None, "BOSTON, 1839", draw_paper)
        card_panel(c, s, "spell", None, "THE JOKE", draw_spell)
        card_panel(c, s, "spread", None, "O.K. GOES EVERYWHERE", draw_spread)
    elif k == "buck":
        card_panel(c, s, "cards", "pass", "A CARD GAME, 1800s", draw_cards)
        card_panel(c, s, "sign", None, "PRESIDENT TRUMAN'S DESK", draw_sign)
    elif k == "yards":
        card_panel(c, s, "guesses", None, "GUESSES", draw_guesses)
        card_panel(c, s, "old", "six", "THE OLDEST EXAMPLES", draw_old)

def phrase_filter(surf, c, s):
    if s.seg["key"] == "yards":                                          # falling snow
        for i in range(60):
            R = random.Random(i + 500); x0 = R.uniform(0, W); sp = R.uniform(60, 140); ph = R.uniform(0, 1)
            y = ((s.T * sp / H + ph) % 1) * (H + 40) - 20; x = x0 + 30 * math.sin(s.T * 1.3 + i)
            c.arc(x, y, R.uniform(4, 9), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno buried up to his chin, ringing a bell: BURIED ALIVE?!"""
    s = E.make_state(5.0, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 60.0, 1.6
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "day", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1250
    buried_bruno(c, s, bx, look=(-0.6, -0.6), mood="panic")
    sand_mound(c, bx)
    bell_post(c, bx + 170, 0.3, string_to=(bx + 30, GY - 150))
    c.restore()
    E.paint_layer(c, "day", "front", camx, zoom)
    big_text(c, "BURIED", 560, 300, 190, fill=(1, 1, 1), sw=20)
    big_text(c, "ALIVE?!", 560, 500, 210, fill=(1, 0.86, 0.3), sw=22)
    c.save(); c.translate(560, 615); c.rotate(math.radians(-4))
    big_text(c, "9 PHRASE ORIGINS: REAL OR FAKE?", 0, 0, 52, fill=(0.55, 0.85, 1.0), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.VERDICT.update({"MYTH": (("FAKE!",), (0.86, 0.12, 0.16)), "TRUE": (("REAL!",), (0.10, 0.62, 0.30))})
E.VERDICT_SHORT.update({"MYTH": "FAKE", "TRUE": "REAL"})
E.CARD_LABELS = ("REAL", "FAKE")
E.TITLE_TEXT = "REAL OR FAKE?"
E.END_SUB = "Which story surprised you most?"
E.plate = W2.snow_plate
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = W2.sfx
E.WORLD = WORLD
E.MONTAGE = [("BURIED ALIVE?", "bell"), ("STOLEN THUNDER?", "thunder"), ("THE WRONG TREE?", "tree"),
             ("SPILLED BEANS?", "beans"), ("A BLIND EYE?", "scope"), ("NINE YARDS OF WHAT?", "yards")]
E.MONTAGE_ART = montage_phrases
E.TITLE_SUB = "The real stories behind famous sayings"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = phrase_overlays
E.FRAME_FILTER = phrase_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "ring", "montage", "title", "card", "guess", "ring2", "patent", "norecord", "popout", "boxing", "stamp", "idiom",
             "bag", "stage", "rumble", "flop", "macbeth", "sniff", "bark", "other", "night", "climb", "sneak",
             "grab", "spill", "oops", "secret", "greek", "news", "chase", "run", "race", "vee", "romeo",
             "patch", "battle", "signal", "scope", "nopatch", "older", "kibble", "paper", "spell", "spread",
             "dollar", "cards", "horn", "pass", "sign", "wrap", "spin", "stuck", "guesses", "old", "six",
             "board_fill", "last", "bell_end", "end")
E.TEXTS = dict(
    title="Did \"Saved by the Bell\" Come from People Buried Alive? Phrase Origins Put to the Test 🔔",
    hook=("Did \"saved by the bell\" really come from people buried alive? Did someone really steal thunder? Where does OK "
          "come from? Kiki and Bruno test the stories behind nine famous sayings: real, or made up? "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every story is checked: safety coffins and the boxing bell, John Dennis and his stage thunder (Appius and Virginia, "
           "Drury Lane, 1709), raccoon hunting and \"barking up the wrong tree\" (in print by 1832), the early-1900s American "
           "origin of \"spill the beans\", the wild-goose-chase horse race in Romeo and Juliet, Nelson at Copenhagen (1801) and the 1698 printing of \"turn a blind eye\", "
           "\"oll korrect\" in the Boston Morning Post (1839) and the 1840 O.K. clubs, the poker buck and Harry Truman's desk sign, "
           "and the early newspaper examples of \"the whole nine yards\" (and \"six yards\")."),
    hashtags="#IdiomZoo #idioms #wordorigins #learnenglish #mythbusting #funfacts",
    tags=["idiom zoo", "phrase origins", "word origins", "etymology", "idioms", "english idioms", "learn english",
          "saved by the bell", "steal my thunder", "barking up the wrong tree", "spill the beans", "wild goose chase",
          "turn a blind eye", "origin of ok", "pass the buck", "the whole nine yards", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
