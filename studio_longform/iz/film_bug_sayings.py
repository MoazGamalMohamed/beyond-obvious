# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Apr 28 2027) - "Do Bees Really Die When They Sting? Bug Sayings Put to the Test"
(1920x1080, 30 fps). A tiny spider drops down on a thread and Bruno leaps onto a rock: bugs are scary, and everyone knows
the stories. Kiki tests nine things people say about bugs. It ends with Bruno letting the spider stay.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); props shared with film_body_sayings.py,
film_mom_sayings.py, film_night_sayings.py, film_learning_sayings.py and film_kitchen_sayings.py (bee). Checked against
all earlier IZ films, IZ daily shorts, ultras and songs through Mar 31 2027, the April IZ daily slate (which keeps out
bees, ants, mosquitoes and "snug as a bug" for this film) and all brands' used topics. "Busy as a bee" was IZ-069, so
it stays out; ants belong to WL and mosquitoes to the WL Apr 18 film. Idioms at the end of each saying are new to
Idiom Zoo.

Facts used (kept conservative; checked Dec 2026):
 1 Bees die when they sting: only honeybee WORKERS die, and only after stinging thick, elastic skin (mammals, birds):
   the barbed stinger catches and tears away with the venom sac, which keeps pumping, so scrape it out fast (Visscher,
   Vetter & Camazine, Lancet 1996: speed matters more than method). Honeybee queens, bumblebees and most of the
   ~20,000 bee species, and wasps, can sting more than once; a worker stinging another insect usually survives.
                                                                                                  -> MOSTLY MYTH
 2 Daddy longlegs are the most venomous spiders, but their fangs are too short to bite you: the name covers harvestmen
   (Opiliones: not spiders, no venom glands at all), cellar spiders (Pholcidae: weak venom, harmless to people; on
   MythBusters 2004 one bit a host and caused only a brief mild sting), and in the UK crane flies. No evidence of
   strong venom in any of them.                                                                            -> MYTH
 3 Earwigs crawl into your ears: the name is Old English "eare-wicga" (ear beetle); there is no evidence they seek out
   ears. Any small insect can very rarely wander into an ear; earwigs are not special. They hide in damp cracks and eat
   plants and small insects.                                                                               -> MYTH
 4 You swallow spiders in your sleep (often "eight a year"): no study has ever found this. A sleeping person breathes,
   snores and has a heartbeat: vibrations that warn spiders off (arachnologists, e.g. Bill Shear, Scientific American
   2014).                                                                                                  -> MYTH
 5 A fly only lives for one day: house flies live about 2-4 weeks as adults. The one-day story comes from mayflies:
   adults live from a few minutes to about a day or two, but before that they spend up to a year or more (some
   species two years) as nymphs under water.                                                               -> MYTH
 6 Cockroaches could survive a nuclear war: Wharton & Wharton 1959: the German cockroach survives several times the
   radiation dose that kills a person (lethal dose roughly 10x a human's); MythBusters 2008: after 1,000 rads about
   half the cockroaches lived 30 days; after 10,000 rads about 1 in 10; at 100,000 rads none (flour beetles did
   better). The blast and heat would still kill them near it. A headless cockroach can live about a week (it
   breathes through holes along its body, and dies of thirst).                                       -> MOSTLY TRUE
 7 Bumblebees shouldn't be able to fly: from a 1934 French book (Magnan) whose sums treated a bee's wing like a fixed
   aeroplane wing. Bees flap ~200 times a second and twist their wings, making little whirlwinds of air
   (leading-edge vortices) that give extra lift (Dickinson et al., Science 1999; Altshuler et al., PNAS 2005).
                                                                                                           -> MYTH
 8 You can tell the temperature from a cricket's chirps: TRUE. Dolbear, "The cricket as a thermometer" (American
   Naturalist 1897): crickets chirp faster when warm. For the snowy tree cricket, chirps in 14 seconds + 40
   ~ the temperature in Fahrenheit (or chirps in 25 s / 3 + 4 ~ Celsius). Works best for that species; others differ.
                                                                                                           -> TRUE
 9 Spider silk is stronger than steel: dragline silk has a breaking strength of about 1-1.5 gigapascals, similar to
   high-grade steel, and is about five times stronger for its weight; it is also much tougher (stretches before it
   breaks). Not every silk; a thick steel cable still beats a thread.                              -> MOSTLY TRUE
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_bug_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
import film_mom_sayings as MS                        # shared props (also wires itself in; overridden below)
import film_night_sayings as NS                      # shared props (also wires itself in; overridden below)
import film_kitchen_sayings as KS                    # bee (also wires itself in; overridden below)
import film_learning_sayings as LS                   # tick_cross, calendar (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, win, RED, ball
from film_mom_sayings import (book, person, bars, during, bounce, pop, overlay_box, simple_world, _bruno)
from film_night_sayings import zz, bed, moon
from film_learning_sayings import tick_cross

SLUG = "IdiomZoo_Bug_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: a brand new film, starting the month of May!"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
DGREEN = (0.18, 0.52, 0.24)
BLUE = (0.30, 0.52, 0.92)
PINK = (0.98, 0.62, 0.72)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
PURPLE = (0.62, 0.45, 0.85)
NAVY = (0.16, 0.20, 0.38)
TEAL = (0.20, 0.62, 0.66)
ORANGE = (0.95, 0.55, 0.15)
BROWN = (0.48, 0.30, 0.18)
DKBROWN = (0.30, 0.18, 0.10)
SILK = (0.86, 0.90, 0.96)
STEEL = (0.55, 0.60, 0.68)
SKIN = (1.0, 0.82, 0.70)

SEGMENTS = [
    dict(key="intro", set="meadow", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, look. A tiny spider, saying hello.", "happy", act="spider", pad=0.2),
        B("A spider! Bugs are scary. Everyone knows the stories about bugs.", "panic", act="leap", pad=0.2),
        K("Everyone knows? People say lots of things about bugs.", "sly", act="hmm", pad=0.1),
        B("Wait. You mean some of the stories aren't true?", "shock", act="worry", pad=0.2),
        K("Let's find out. Today we test nine things people say about bugs, and spiders too.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="sting", set="meadow", music="Life_of_Riley", n=1, chapter="1. Bees and stings",
         saying="BEES DIE WHEN THEY STING", verdict="MOSTLY_MYTH", board="Bees die when they sting", beats=[
        A("in", 0.8),
        K("Saying number one. When a bee stings you, the bee dies. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! So bees only get one sting. Which is still one too many.", "worry", act="flee", pad=0.2),
        K("It's true for one bee. When a honeybee worker stings a person, its stinger has tiny hooks that get stuck in our skin.",
          "wise", act="barbs", chip="HONEYBEE STINGERS HAVE HOOKS"),
        K("As the bee pulls away, the stinger tears off, and the bee dies. The stinger keeps pumping, so scrape it out fast.",
          "happy", act="tear", chip="SCRAPE IT OUT FAST"),
        K("But there are about twenty thousand kinds of bees. Bumblebees, honeybee queens and wasps have smooth stingers. They can sting again and again.",
          "sly", act="kinds", chip="MOST CAN STING AGAIN"),
        K("So the bee that dies is the exception, not the rule.", "wise", chip="ONE BEE, NOT ALL BEES"),
        B("So most bees have more stings in stock. I'm keeping my distance.", "panic", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if something is the bee's knees, it's absolutely excellent.", "wise", act="idiom",
          idiom=("the bee's knees", "absolutely excellent")),
        A("out", 0.9),
    ]),
    dict(key="daddy", set="room", music="Wallpaper", n=2, chapter="2. Daddy longlegs",
         saying="DADDY LONGLEGS ARE THE MOST VENOMOUS SPIDERS", verdict="MYTH",
         board="Daddy longlegs: most venomous spiders", beats=[
        A("in", 0.8),
        K("Saying number two. Daddy longlegs are the most venomous spiders in the world, but their fangs are too short to bite you. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Lucky for us, they have tiny teeth.", "worry", act="corner", pad=0.2),
        K("First problem. Daddy longlegs is a name for two different animals. In some countries, it's even a long-legged fly.",
          "wise", act="two", chip="ONE NAME, DIFFERENT ANIMALS"),
        K("One kind lives outside. It looks like a spider, but it isn't one, and it has no venom at all.",
          "happy", act="harvest", chip="NOT A SPIDER, NO VENOM"),
        K("The other kind is a spider that lives in corners of houses. Its venom is weak. When one bit a TV presenter to test the story, he felt only a mild sting.",
          "sly", act="cellar", chip="WEAK VENOM, HARMLESS TO US"),
        K("So no record-breaking venom anywhere. Just very long legs.", "wise", chip="JUST LONG LEGS"),
        B("So that spider in my room is just a long-legged roommate.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're a fly on the wall, you secretly watch what happens without being noticed.", "wise",
          act="idiom", idiom=("a fly on the wall", "secretly watching")),
        A("out", 0.9),
    ]),
    dict(key="earwig", set="forest", music="Sneaky_Snitch", n=3, chapter="3. Earwigs",
         saying="EARWIGS CRAWL INTO YOUR EARS", verdict="MYTH", board="Earwigs crawl into your ears", beats=[
        A("in", 0.8),
        K("Saying number three. Earwigs crawl into people's ears while they sleep. True, or myth?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("True! It's right there in the name. Ear wig. I'm sleeping with earmuffs.", "panic", act="muffs", pad=0.2),
        K("The name is more than a thousand years old. In Old English, it meant ear beetle, because of this very story.",
          "wise", act="name", chip="AN OLD NAME, AN OLD STORY"),
        K("But scientists have found no sign that earwigs look for ears. They like dark, damp cracks, like under bark and stones.",
          "happy", act="crack", chip="THEY LIKE DAMP CRACKS"),
        K("Any small bug can very rarely wander into an ear by accident. Earwigs aren't special. And those pincers are mostly for defence and fighting other earwigs.",
          "sly", act="pincers", chip="PINCERS: MOSTLY FOR DEFENCE"),
        K("So a famous name, but a false story.", "wise", chip="FAMOUS NAME, FALSE STORY"),
        B("So I can take the earmuffs off? They were getting very sweaty.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're all ears, you're listening very carefully.", "wise", act="idiom",
          idiom=("all ears", "listening very carefully")),
        A("out", 0.9),
    ]),
    dict(key="swallow", set="dusk", music="Investigations", n=4, chapter="4. Spiders in your sleep",
         saying="YOU SWALLOW SPIDERS IN YOUR SLEEP", verdict="MYTH", board="You swallow spiders in your sleep",
         beats=[
        A("in", 0.8),
        K("Saying number four. Every year, you swallow spiders in your sleep. Some say eight! True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! That explains why I wake up hungry. And why I snore.", "shock", act="yawn", pad=0.2),
        K("No scientist has ever found this happening. Not one study. The number eight was just passed around.",
          "wise", act="nostudy", chip="NO STUDY EVER FOUND IT"),
        K("To a spider, a sleeping person is a scary giant. You breathe, your heart beats, and you might snore. Spiders feel those shakes, and stay away.",
          "happy", act="shakes", chip="SPIDERS FEEL THE SHAKES"),
        K("Your mouth is also warm, wet, and windy. That's the last place a spider wants to go.", "sly",
          act="wind", chip="NOT A SPIDER'S HOME"),
        K("So you can sleep easy. The spiders are busy elsewhere.", "wise", chip="SLEEP EASY"),
        B("My snoring protects me? I knew it was a superpower.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're snug as a bug in a rug, you're warm and cosy.", "wise", act="idiom",
          idiom=("snug as a bug in a rug", "warm and cosy")),
        A("out", 0.9),
    ]),
    dict(key="flies", set="river", music="Monkeys_Spinning_Monkeys", n=5, chapter="5. One-day flies",
         saying="A FLY ONLY LIVES FOR ONE DAY", verdict="MYTH", board="A fly only lives for one day", beats=[
        A("in", 0.8),
        K("Saying number five. A fly only lives for one day. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! So that fly buzzing round my sandwich has one day to eat it. I'm eating faster.", "wise",
          act="sandwich", pad=0.2),
        K("A house fly lives much longer than that. As an adult, it lives for about two to four weeks.", "wise",
          act="weeks", chip="HOUSE FLY: 2 TO 4 WEEKS"),
        K("The story comes from a different insect, the mayfly. Grown-up mayflies live from a few minutes to about a day.",
          "happy", act="mayfly", chip="MAYFLY ADULTS: ABOUT A DAY"),
        K("But first, a mayfly lives under water as a young nymph, for up to a year or more. The flying part is just the grand finale.",
          "sly", act="nymph", chip="FIRST, A YEAR UNDER WATER"),
        K("So even the one-day fly has a long life. Most of it is just hidden.", "wise", chip="A LONG, HIDDEN LIFE"),
        B("So the fly can wait for my sandwich. Mayflies, I salute you.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone wouldn't hurt a fly, they're very gentle and kind.", "wise", act="idiom",
          idiom=("wouldn't hurt a fly", "very gentle and kind")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy",
          act="follow", chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="roach", set="kitchen", music="Quirky_Dog", n=6, chapter="6. Tough cockroaches",
         saying="COCKROACHES COULD SURVIVE A NUCLEAR WAR", verdict="MOSTLY_TRUE",
         board="Cockroaches could survive a nuclear war", beats=[
        A("in", 0.8),
        K("Saying number six. Cockroaches are so tough, they could survive a nuclear war. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nothing is that tough. Except my granny's fruitcake.", "wise", act="cake", pad=0.2),
        K("Cockroaches really are tough. A cockroach can live for about a week without its head! It breathes through tiny holes along its body.",
          "wise", act="headless", chip="ABOUT A WEEK WITHOUT A HEAD"),
        K("Scientists found they can survive about ten times more radiation than a person can.", "happy",
          act="rays", chip="~10x MORE RADIATION THAN US"),
        K("On one TV test, after a huge dose that would kill a person many times over, about one in ten cockroaches lived. But some flour beetles did even better.",
          "sly", act="test", chip="1 IN 10 LIVED. BEETLES: MORE"),
        K("Near the blast, the heat would still kill them. Far away, they'd likely outlast us.", "wise",
          chip="NOT THE BLAST, BUT THE REST"),
        B("So cockroaches are tough, but beetles are tougher. Noted.", "shock", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if something is as tough as old boots, it's really strong and hard to damage.", "wise",
          act="idiom", idiom=("as tough as old boots", "really strong, hard to damage")),
        A("out", 0.9),
    ]),
    dict(key="bumble", set="day", music="Fluffing_a_Duck", n=7, chapter="7. Bumblebee flight",
         saying="BUMBLEBEES SHOULDN'T BE ABLE TO FLY", verdict="MYTH", board="Bumblebees shouldn't be able to fly",
         beats=[
        A("in", 0.8),
        K("Saying number seven. Science says bumblebees shouldn't be able to fly. Their wings are too small. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! And yet they fly anyway. Just like me after a big lunch. Wait, I don't fly.", "excited",
          act="flap", pad=0.2),
        K("The story goes back to a French book from nineteen thirty four. Its sums treated a bee's wing like a stiff aeroplane wing.",
          "wise", act="book", chip="1934: THE WRONG SUM"),
        K("But a bee's wing isn't stiff, and it doesn't stay still. It flaps about two hundred times a second, and twists each time.",
          "happy", act="flaps", chip="~200 FLAPS A SECOND"),
        K("Each twist makes a tiny whirlwind of air over the wing. Scientists using robot wings showed those whirlwinds give extra lift.",
          "sly", act="swirl", chip="TINY WHIRLWINDS = EXTRA LIFT"),
        K("So science doesn't say bees can't fly. It explains exactly how they do.", "wise",
          chip="SCIENCE EXPLAINS HOW"),
        B("Then I just need to flap two hundred times a second. Starting now.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you make a beeline for something, you go straight to it, as fast as you can.", "wise",
          act="idiom", idiom=("make a beeline", "go straight to it, fast")),
        A("out", 0.9),
    ]),
    dict(key="cricket", set="town", music="Life_of_Riley", n=8, chapter="8. Cricket thermometers",
         saying="CRICKETS CAN TELL YOU THE TEMPERATURE", verdict="TRUE", board="Crickets can tell you the temperature",
         beats=[
        A("in", 0.8),
        K("Saying number eight. Count a cricket's chirps, and you can tell the temperature. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Crickets don't know the weather. They don't even have phones.", "wise", act="phone", pad=0.2),
        K("Crickets are cold-blooded. When it's warm, their muscles work faster, so they chirp faster.", "wise",
          act="warm", chip="WARMER = FASTER CHIRPS"),
        K("In eighteen ninety seven, a scientist named Dolbear wrote a rule for it. It's still called Dolbear's law.",
          "happy", act="dolbear", chip="1897: DOLBEAR'S LAW"),
        K("For one kind, the snowy tree cricket, count the chirps in fourteen seconds and add forty. That's the temperature in Fahrenheit.",
          "sly", act="count", chip="CHIRPS IN 14 s + 40 = °F"),
        K("It works best for that cricket. Other kinds chirp at their own speed. But a cricket really is a little thermometer.",
          "wise", chip="A LITTLE THERMOMETER"),
        B("So on a hot night, the crickets sing faster. Party crickets.", "happy", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if someone is knee-high to a grasshopper, they're very young and small.", "wise", act="idiom",
          idiom=("knee-high to a grasshopper", "very young and small")),
        A("out", 0.9),
    ]),
    dict(key="silk", set="tundra", music="Carefree", n=9, chapter="9. Spider silk",
         saying="SPIDER SILK IS STRONGER THAN STEEL", verdict="MOSTLY_TRUE", board="Spider silk is stronger than steel",
         beats=[
        A("in", 0.8),
        K("And saying number nine. Spider silk is stronger than steel. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I walk through spider webs all the time. They just stick to my nose.", "sad", act="web", pad=0.2),
        K("Scientists pulled on threads of a spider's strongest silk until they snapped. It held about as much as strong steel of the same thickness.",
          "wise", act="pull", chip="AS STRONG AS STRONG STEEL"),
        K("And silk is much lighter. Weight for weight, it's about five times stronger than steel.", "happy",
          act="weigh", chip="~5x STRONGER FOR ITS WEIGHT"),
        K("It also stretches before it breaks, so it can catch a flying insect without snapping.", "sly",
          act="stretch", chip="IT STRETCHES, THEN HOLDS"),
        K("Not every silk is that strong, and a thread is very thin. That's why you can walk through a web.", "wise",
          chip="VERY STRONG, VERY THIN"),
        B("So my nose is stronger than a web, but only because the web is thin. I'll take it.", "excited", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if something is a tangled web, it's a situation that's very complicated and confusing.", "wise",
          act="idiom", idiom=("a tangled web", "a complicated, confusing mess")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="meadow", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's one true, two mostly true, one mostly myth, and five myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got them all wrong. But I'm much less scared of bugs now.", "excited"),
        K("Bruno, look. The tiny spider is back.", "sly", pad=0.3),
        A("last", 0.6),
        K("Will you let it stay this time?", "happy", act="again", pad=0.2),
        B("Stay, little spider! Make yourself at home. You're very welcome here!", "excited", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "spider": [("boing", 0.4, 0.3)], "leap": [("boing", 0.1, 0.4), ("swish", 0.5, None)],
    "hmm": [("dundun", 0.2, None)], "worry": [("swish", 0.2, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "flee": [("swish", 0.3, None)], "barbs": [("ding", 0.4, None)], "tear": [("swish", 0.5, None)],
    "kinds": [("tick2", 0.2 + 0.12 * i, None) for i in range(8)],
    "corner": [("dundun", 0.2, None)], "two": [("swish", 0.3, None), ("swish", 0.9, None)],
    "harvest": [("pop", 0.4, None)], "cellar": [("ding", 0.4, None)],
    "muffs": [("pop", 0.3, None)], "name": [("rustle", 0.3, None)], "crack": [("swish", 0.4, None)],
    "pincers": [("click", 0.4, None), ("click", 0.8, None)],
    "yawn": [("crickets", 0.3, None)], "nostudy": [("dundun", 0.2, None)],
    "shakes": [("tick2", 0.3 + 0.3 * i, None) for i in range(5)], "wind": [("whoosh", 0.4, 0.4)],
    "sandwich": [("chomp", 0.4, None)], "weeks": [("tick2", 0.2 + 0.1 * i, None) for i in range(8)],
    "mayfly": [("sparkle", 0.3, 0.5)], "nymph": [("swish", 0.4, None)], "follow": [("sparkle", 0.2, 0.5)],
    "cake": [("pop", 0.3, None)], "headless": [("boing", 0.4, 0.4)], "rays": [("fizz", 0.3, None)],
    "test": [("tick2", 0.2 + 0.1 * i, None) for i in range(10)],
    "flap": [("swish", 0.2 + 0.25 * i, None) for i in range(3)], "book": [("rustle", 0.3, None)],
    "flaps": [("fizz", 0.3, None)], "swirl": [("whoosh", 0.4, 0.4)],
    "phone": [("click", 0.3, None)], "warm": [("ding", 0.4, None)], "dolbear": [("rustle", 0.3, None)],
    "count": [("tick", 0.3 + 0.35 * i, None) for i in range(6)],
    "web": [("boing", 0.3, 0.4)], "pull": [("swish", 0.4, None), ("ding", 1.6, None)], "weigh": [("ding", 0.5, None)],
    "stretch": [("boing", 0.4, 0.4)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "again": [("pop", 0.3, None)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props
def spider(c, x, y, s=1.0, a=1.0, T=0.0, col=(0.22, 0.20, 0.26), legs=1.0, smile=True):
    """A small cartoon spider (body + head, 8 bent legs, two big eyes). legs = leg length factor."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(6); c.set_line_cap(1)
    for sd in (-1, 1):
        for k in range(4):
            wig = 6 * math.sin(T * 8 + k + (sd > 0) * 1.3)
            ang = math.radians(-50 + 30 * k)
            kx, ky = sd * (34 + 26 * legs) * math.cos(ang * 0.6), -20 * legs + 26 * k * 0.6 + wig
            c.move_to(sd * 14, -4 + 6 * k); c.line_to(kx, ky); c.line_to(kx + sd * 20 * legs, ky + 40 * legs); c.stroke()
    ell(c, 0, 8, 30, 26); c.set_source_rgba(*col, a); c.fill()
    c.arc(0, -22, 18, 0, 2 * math.pi); c.fill()
    for sd in (-1, 1):
        c.arc(sd * 8, -26, 8, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(sd * 8 + 1, -25, 4, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    if smile:
        c.arc(0, -16, 7, 0.15 * math.pi, 0.85 * math.pi); c.set_source_rgba(1, 1, 1, a); c.set_line_width(3); c.stroke()
    c.restore()

def thread(c, x, y0, y1, a=1.0):
    c.move_to(x, y0); c.line_to(x, y1); c.set_source_rgba(*SILK, 0.9 * a); c.set_line_width(2.5); c.stroke()

def harvestman(c, x, y, s=1.0, a=1.0, T=0.0):
    """Harvestman: one round body, eight very long thin legs."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*BROWN, a); c.set_line_width(4); c.set_line_cap(1)
    for sd in (-1, 1):
        for k in range(4):
            kx = sd * (60 + 26 * k); wig = 5 * math.sin(T * 6 + k)
            c.move_to(0, 0); c.curve_to(sd * 30, -90 - 10 * k + wig, kx, -110 + wig, kx + sd * 30, 70); c.stroke()
    ell(c, 0, 0, 26, 20); c.set_source_rgba(*BROWN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def earwig(c, x, y, s=1.0, a=1.0, T=0.0, rot=0.0):
    """An earwig, side-on, pincers at the back (right)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*DKBROWN, a); c.set_line_width(4); c.set_line_cap(1)
    for k in range(3):
        lx = -30 + 26 * k; wig = 4 * math.sin(T * 10 + k)
        c.move_to(lx, 8); c.line_to(lx - 8 + wig, 30); c.stroke()
    rrect(c, -60, -12, 130, 26, 12); c.set_source_rgba(*BROWN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.arc(-70, 0, 14, 0, 2 * math.pi); c.set_source_rgba(*DKBROWN, a); c.fill()
    c.move_to(-80, -6); c.line_to(-110, -26); c.move_to(-80, 2); c.line_to(-112, -8)
    for sd in (-1, 1):
        c.move_to(68, sd * 4); c.curve_to(100, sd * 6, 110, sd * 22, 96, sd * 30)
    c.set_source_rgba(*DKBROWN, a); c.set_line_width(5); c.stroke()
    c.restore()

def housefly(c, x, y, s=1.0, a=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        c.save(); c.rotate(sd * (0.4 + 0.35 * math.sin(T * 40))); ell(c, sd * 18, -22, 22, 12)
        c.set_source_rgba(0.88, 0.94, 1.0, 0.8 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(2.5); c.stroke(); c.restore()
    ell(c, 0, 0, 26, 18); c.set_source_rgba(0.25, 0.26, 0.30, a); c.fill()
    for sd in (-1, 1):
        c.arc(-22, sd * 8, 9, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.15, 0.12, a); c.fill()
    c.restore()

def mayfly(c, x, y, s=1.0, a=1.0, T=0.0):
    """A mayfly: slim body, upright wings, three long tail threads."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-6, -6); c.curve_to(-20, -70, 20, -90, 26, -10); c.close_path()
    c.set_source_rgba(0.90, 0.96, 1.0, 0.85 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    rrect(c, -44, -6, 90, 14, 7); c.set_source_rgba(0.92, 0.78, 0.40, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    for k in (-1, 0, 1):
        c.move_to(46, 2); c.curve_to(80, 2 + 10 * k, 110, 8 + 16 * k + 4 * math.sin(T * 3), 140, 4 + 26 * k)
    c.set_source_rgba(*INK, a); c.set_line_width(2); c.stroke()
    c.restore()

def nymph(c, x, y, s=1.0, a=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -40, -10, 80, 20, 10); c.set_source_rgba(0.45, 0.40, 0.25, a); c.fill()
    for k in range(4):
        c.arc(-20 + 14 * k, -12, 5 + math.sin(T * 5 + k), 0, 2 * math.pi); c.set_source_rgba(0.80, 0.85, 0.80, 0.8 * a); c.fill()
    for k in (-1, 0, 1):
        c.move_to(40, 0); c.line_to(70, 10 * k); c.set_source_rgba(0.45, 0.40, 0.25, a); c.set_line_width(2); c.stroke()
    c.restore()

def roach(c, x, y, s=1.0, a=1.0, T=0.0, head=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*DKBROWN, a); c.set_line_width(5); c.set_line_cap(1)
    for sd in (-1, 1):
        for k in range(3):
            wig = 6 * math.sin(T * 10 + k * 2 + sd)
            c.move_to(-20 + 22 * k, sd * 12); c.line_to(-30 + 24 * k + wig, sd * 44); c.stroke()
    ell(c, 10, 0, 60, 30); c.set_source_rgba(0.58, 0.34, 0.16, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.move_to(10, -28); c.line_to(10, 28); c.set_source_rgba(*INK, 0.5 * a); c.set_line_width(2); c.stroke()
    if head:
        c.arc(-54, 0, 16, 0, 2 * math.pi); c.set_source_rgba(*DKBROWN, a); c.fill()
        c.move_to(-64, -8); c.curve_to(-110, -40, -130, -30, -150, -60)
        c.move_to(-64, 8); c.curve_to(-110, 40, -130, 30, -150, 60); c.set_source_rgba(*DKBROWN, a); c.set_line_width(3); c.stroke()
    c.restore()

def cricket(c, x, y, s=1.0, a=1.0, T=0.0, chirp=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.40, 0.58, 0.22, a); c.set_line_width(6); c.set_line_cap(1)
    c.move_to(20, 10); c.line_to(60, -40); c.line_to(90, 30); c.stroke()            # big jumping leg
    c.move_to(-10, 12); c.line_to(-20, 40); c.move_to(-34, 10); c.line_to(-46, 38); c.stroke()
    ell(c, 0, 0, 60, 22); c.set_source_rgba(0.48, 0.70, 0.28, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.save(); c.translate(10, -14); c.rotate(-0.08 - 0.12 * chirp * math.sin(T * 30))
    ell(c, 0, 0, 50, 12); c.set_source_rgba(0.36, 0.52, 0.18, a); c.fill(); c.restore()
    c.arc(-62, -4, 16, 0, 2 * math.pi); c.set_source_rgba(0.48, 0.70, 0.28, a); c.fill()
    c.arc(-68, -8, 5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.move_to(-74, -14); c.curve_to(-110, -80, -60, -100, -20, -110); c.set_source_rgba(*INK, a); c.set_line_width(2); c.stroke()
    c.restore()
    if chirp > 0:
        for k in range(3):
            r = 30 + 22 * k + 10 * ((T * 3) % 1)
            c.arc(x + 20 * s, y - 30 * s, r * s, -1.2, -0.3); c.set_source_rgba(*GOLD, a * chirp * (0.9 - 0.25 * k))
            c.set_line_width(4); c.stroke()

def web(c, x, y, r, a=1.0, frost=0.0, spokes=12, rings=6):
    col = tuple(lerp(v, 1.0, frost) for v in SILK)
    c.set_source_rgba(*col, a); c.set_line_width(2.5 + 1.5 * frost)
    for k in range(spokes):
        an = 2 * math.pi * k / spokes
        c.move_to(x, y); c.line_to(x + r * math.cos(an), y + r * math.sin(an))
    c.stroke()
    for j in range(1, rings + 1):
        rr = r * j / rings
        for k in range(spokes + 1):
            an = 2 * math.pi * k / spokes
            px, py = x + rr * math.cos(an), y + rr * math.sin(an)
            (c.move_to if k == 0 else c.line_to)(px, py)
        c.stroke()
    if frost > 0:
        rng = random.Random(9)
        for _ in range(40):
            an = rng.random() * 2 * math.pi; rr = rng.random() * r
            c.arc(x + rr * math.cos(an), y + rr * math.sin(an), 3, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, a * frost); c.fill()

def ear(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-10, 80); c.curve_to(-70, 70, -80, -60, -10, -90); c.curve_to(60, -110, 80, 0, 30, 40)
    c.curve_to(10, 60, 20, 80, -10, 80); c.close_path()
    c.set_source_rgba(*SKIN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.move_to(-20, 40); c.curve_to(-40, 0, -20, -50, 10, -50); c.curve_to(40, -50, 30, -10, 10, 0)
    c.set_line_width(5); c.stroke()
    c.restore()

def thermo(c, x, y, h, frac, a=1.0, col=RED):
    rrect(c, x - 18, y - h, 36, h, 18); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(x, y + 10, 30, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    rrect(c, x - 9, y - (h - 20) * frac, 18, (h - 20) * frac + 10, 9); c.set_source_rgba(*col, a); c.fill()

def rad_sign(c, x, y, r, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k in range(3):
        a0 = -math.pi / 2 + k * 2 * math.pi / 3 - 0.5
        c.move_to(x, y); c.arc(x, y, r * 0.8, a0, a0 + 1.0); c.close_path(); c.set_source_rgba(*INK, a); c.fill()
    c.arc(x, y, r * 0.16, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(x, y, r * 0.1, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()

def flying_bee(c, x, y, s, T, a=1.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-1 if flip else 1, 1); KS.bee(c, 0, 0, s, T, a); c.restore()

def bumble(c, x, y, s=1.0, a=1.0, T=0.0):
    """A round fuzzy bumblebee."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        c.save(); c.rotate(sd * (0.4 + 0.5 * math.sin(T * 50))); ell(c, sd * 12, -34, 16, 26)
        c.set_source_rgba(0.90, 0.96, 1.0, 0.85 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke(); c.restore()
    c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.20, a); c.fill()
    for dy in (-12, 14):
        c.save(); c.arc(0, 0, 40, 0, 2 * math.pi); c.clip(); c.rectangle(-40, dy - 6, 80, 12); c.set_source_rgba(*INK, a); c.fill(); c.restore()
    c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(-38, -6, 14, 0, 2 * math.pi); c.set_source_rgba(0.20, 0.18, 0.20, a); c.fill()
    c.arc(-42, -10, 4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()

def swirl(c, x, y, r, a=1.0, T=0.0, col=BLUE):
    c.set_source_rgba(*col, a); c.set_line_width(4)
    N = 40
    for i in range(N):
        u = i / N; an = T * 6 + u * 4 * math.pi; rr = r * (1 - u)
        (c.move_to if i == 0 else c.line_to)(x + rr * math.cos(an), y + rr * 0.6 * math.sin(an))
    c.stroke()

# ---------- intro (meadow)
SPX = BX + 230                                            # where the spider dangles, right of Bruno

def spider_drop(s, act="spider"):
    b = B_(s, act)
    return ease(prog(s.t, b["t0"], b["t0"] + 1.0))

def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    sp, lp = B_(s, "spider"), B_(s, "leap")
    if s.t >= sp["t0"] and s.t < B_(s, "montage")["t0"]:
        yy = lerp(GY - 760, GY - 420, spider_drop(s)) + 8 * math.sin(s.T * 2)
        thread(c, SPX, 0, yy - 20); spider(c, SPX, yy, 0.9, T=s.T)
    rock_on = s.t >= lp["t0"]
    if rock_on:
        ell(c, BX - 30, GY + 10, 150, 46); c.set_source_rgba(0.62, 0.62, 0.66, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(6); c.stroke()
    jump = bounce(s, "leap", 90, 0.6) - (60 if rock_on else 0)
    wr = during(s, "worry")
    _bruno(c, s, look=(1, -0.4) if during(s, "leap") else (-1, 0), pose="both_up" if during(s, "leap") else ("chin" if wr else None),
           mood="panic" if during(s, "leap") else None, jump=jump, x=BX - 30)
    kiki(c, s, KX, look=(1, 0), pose="point" if during(s, "spider") or during(s, "hmm") else None)

def montage_bugs(c, who, T):
    if who == "sting":
        flying_bee(c, W / 2, 660, 5.0, T)
    elif who == "daddy":
        harvestman(c, W / 2, 720, 3.0, T=T)
    elif who == "earwig":
        earwig(c, W / 2 - 40, 680, 4.0, T=T)
    elif who == "swallow":
        spider(c, W / 2, 700, 4.6, T=T)
    elif who == "flies":
        housefly(c, W / 2, 680 + 20 * math.sin(T * 5), 5.6, T=T)
    else:
        roach(c, W / 2 + 80, 700, 3.6, T=T)

# ---------- 1 sting (meadow)
def _w_sting(c, s):
    fl = during(s, "flee")
    if fl:
        flying_bee(c, BX + 220 + 40 * math.sin(s.T * 3), GY - 360 + 20 * math.sin(s.T * 5), 1.2, s.T, a=pop(s, "flee"))
    _bruno(c, s, look=(1, -0.3) if fl else (-1, 0), pose="chin" if fl else None, mood="panic" if fl else None)
    kiki(c, s, KX, look=(1, 0))

def stinger(c, x, y, s=1.0, a=1.0, barbed=True, col=INK):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-120, -12); c.line_to(120, 0); c.line_to(-120, 12); c.close_path(); c.set_source_rgba(*col, a); c.fill()
    if barbed:
        for k in range(6):
            bx = -90 + 34 * k; hw = 12 * (1 - (bx + 120) / 240)
            c.move_to(bx, -hw); c.line_to(bx - 18, -hw - 14); c.line_to(bx - 8, -hw)
            c.move_to(bx, hw); c.line_to(bx - 18, hw + 14); c.line_to(bx - 8, hw)
        c.set_source_rgba(*col, a); c.fill()
    c.restore()

def sting_overlay(c, s):
    t = s.t; T = s.T
    bb, tr, kd = B_(s, "barbs"), B_(s, "tear"), B_(s, "kinds")
    if not (bb["t0"] <= t < kd["t1"] + 3.0): return
    a = win(s, "barbs", "kinds", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DO BEES DIE WHEN THEY STING?", (0.86, 0.55, 0.05))
    if t < tr["t0"]:
        q = ease(prog(t, bb["t0"] + 0.4, bb["t0"] + 1.4))
        stinger(c, x0 + w / 2, y0 + 180, 1.5, a=a)
        c.arc(x0 + w / 2 - 80, y0 + 180, 70, 0, 2 * math.pi); c.set_source_rgba(*RED, a * q); c.set_line_width(5); c.stroke()
        label(c, "TINY HOOKS (BARBS)", x0 + w / 2 - 80, y0 + 290, 30, a=a * q, col=RED)
        label(c, "HONEYBEE WORKER STINGER", x0 + w / 2, y0 + 380, 34, a=a)
        label(c, "(DRAWING, ENLARGED)", x0 + w / 2, y0 + 425, 26, a=a, col=GREY)
    elif t < kd["t0"]:
        q = ease(prog(t, tr["t0"] + 0.3, tr["t0"] + 1.6))
        rrect(c, x0 + 60, y0 + 230, 240, 120, 20); c.set_source_rgba(*SKIN, a); c.fill()
        label(c, "SKIN", x0 + 180, y0 + 330, 26, a=a, col=BROWN)
        stinger(c, x0 + 240, y0 + 230, 0.5, a=a)
        flying_bee(c, lerp(x0 + 380, x0 + 520, q), lerp(y0 + 210, y0 + 130, q), 1.4, T, a=a, flip=True)
        label(c, "THE STINGER TEARS OFF", x0 + w / 2, y0 + 395, 32, a=a * q)
        label(c, "SCRAPE IT OUT FAST", x0 + w / 2, y0 + 432, 28, a=a * ease(prog(t, tr["t0"] + 2.0, tr["t0"] + 2.6)), col=RED)
    else:
        q = clamp(prog(t, kd["t0"] + 0.2, kd["t0"] + 2.0))
        n = 20
        for k in range(n):
            on = k < int(n * q)
            cx = x0 + 90 + (k % 10) * 54; cy = y0 + 120 + (k // 10) * 90
            KS.bee(c, cx, cy, 0.6, T + k, a=a * (1 if on else 0.25))
        tick_cross(c, x0 + 90, y0 + 120, 16, False, a=a * clamp(q * 3))
        label(c, "~20,000 KINDS OF BEES", x0 + w / 2, y0 + 330, 38, a=a)
        label(c, "MOST CAN STING AGAIN", x0 + w / 2, y0 + 382, 32, a=a * ease(prog(t, kd["t0"] + 2.0, kd["t0"] + 2.6)), col=DGREEN)
        label(c, "+ BUMBLEBEES, QUEENS AND WASPS", x0 + w / 2, y0 + 425, 26, a=a * ease(prog(t, kd["t0"] + 2.6, kd["t0"] + 3.2)), col=GREY)

# ---------- 2 daddy (room)
def _w_daddy(c, s):
    cn = during(s, "corner")
    if cn:
        harvestman(c, BX + 260, GY - 40, 0.8, a=pop(s, "corner"), T=s.T)
    _bruno(c, s, look=(1, 0.4) if cn else (-1, 0), pose="chin" if cn else None, mood="panic" if cn else None)
    kiki(c, s, KX, look=(1, 0))

def craneflies(c, x, y, s=1.0, a=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        c.save(); c.rotate(sd * (0.3 + 0.3 * math.sin(T * 30))); ell(c, sd * 30, -10, 34, 9)
        c.set_source_rgba(0.88, 0.94, 1.0, 0.8 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(2); c.stroke(); c.restore()
    rrect(c, -50, -6, 100, 12, 6); c.set_source_rgba(*BROWN, a); c.fill()
    for k in range(3):
        for sd in (-1, 1):
            c.move_to(-10 + 12 * k, 0); c.line_to(-30 + 30 * k + sd * 20, 90)
    c.set_source_rgba(*BROWN, a); c.set_line_width(2.5); c.stroke()
    c.restore()

def cellar_spider(c, x, y, s=1.0, a=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*GREY, a); c.set_line_width(3)
    for sd in (-1, 1):
        for k in range(4):
            kx = sd * (70 + 24 * k)
            c.move_to(0, 0); c.line_to(kx * 0.6, -60 - 12 * k + 4 * math.sin(T * 5 + k)); c.line_to(kx, 80); c.stroke()
    ell(c, 0, 4, 12, 22); c.set_source_rgba(0.70, 0.66, 0.60, a); c.fill()
    c.arc(0, -18, 8, 0, 2 * math.pi); c.fill()
    c.restore()

def daddy_overlay(c, s):
    t = s.t; T = s.T
    tw, hv, ce = B_(s, "two"), B_(s, "harvest"), B_(s, "cellar")
    if not (tw["t0"] <= t < ce["t1"] + 3.0): return
    a = win(s, "two", "cellar", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DADDY LONGLEGS?", BROWN)
    if t < hv["t0"]:
        q1 = ease(prog(t, tw["t0"] + 0.3, tw["t0"] + 1.0)); q2 = ease(prog(t, tw["t0"] + 1.0, tw["t0"] + 1.7))
        q3 = ease(prog(t, tw["t0"] + 1.7, tw["t0"] + 2.4))
        harvestman(c, x0 + 130, y0 + 230, 0.7, a=a * q1, T=T)
        cellar_spider(c, x0 + 330, y0 + 210, 0.8, a=a * q2, T=T)
        craneflies(c, x0 + 530, y0 + 180, 1.0, a=a * q3, T=T)
        label(c, "OUTDOORS", x0 + 130, y0 + 340, 28, a=a * q1, col=BROWN)
        label(c, "INDOORS", x0 + 330, y0 + 340, 28, a=a * q2, col=GREY)
        label(c, "A FLY (UK)", x0 + 530, y0 + 340, 28, a=a * q3, col=TEAL)
        label(c, "ONE NAME, DIFFERENT ANIMALS", x0 + w / 2, y0 + 415, 32, a=a)
    elif t < ce["t0"]:
        q = ease(prog(t, hv["t0"] + 0.4, hv["t0"] + 1.4))
        harvestman(c, x0 + 170, y0 + 250, 0.8, a=a, T=T)
        label(c, "1 BODY PART", x0 + 490, y0 + 160, 32, a=a, col=BROWN)
        label(c, "NOT A SPIDER", x0 + 490, y0 + 220, 36, a=a * q, col=RED)
        label(c, "NO VENOM AT ALL", x0 + 490, y0 + 280, 36, a=a * q, col=DGREEN)
        label(c, "HARVESTMAN", x0 + w / 2, y0 + 410, 34, a=a)
    else:
        q = ease(prog(t, ce["t0"] + 0.4, ce["t0"] + 1.6))
        cellar_spider(c, x0 + 190, y0 + 200, 1.3, a=a, T=T)
        bars(c, x0 + 330, y0 + 320, w - 380, (("TO US", 0.08, DGREEN, "WEAK"),), a=a, hmax=200, q=q, size=26)
        label(c, "CELLAR SPIDER", x0 + 190, y0 + 360, 30, a=a, col=GREY)
        label(c, "A TEST BITE: A MILD STING", x0 + w / 2, y0 + 420, 30, a=a * q, col=DGREEN)

# ---------- 3 earwig (forest)
def _w_earwig(c, s):
    mf = during(s, "muffs") or s.t >= B_(s, "muffs")["t0"] and s.t < B_(s, "stamp")["t0"]
    _bruno(c, s, look=(-1, 0), pose="chin" if during(s, "muffs") else None, mood="panic" if during(s, "muffs") else None)
    if mf:
        for sd in (-1, 1):
            c.arc(BX + sd * 92, GY - 330 + dog_bob(s), 34, 0, 2 * math.pi); c.set_source_rgba(*PINK, 1); c.fill_preserve()
            c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
        c.arc(BX, GY - 330 + dog_bob(s), 92, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(*INK, 1); c.set_line_width(10); c.stroke()
    kiki(c, s, KX, look=(1, 0))

def earwig_overlay(c, s):
    t = s.t; T = s.T
    nm, cr, pc = B_(s, "name"), B_(s, "crack"), B_(s, "pincers")
    if not (nm["t0"] <= t < pc["t1"] + 3.0): return
    a = win(s, "name", "pincers", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "EARWIGS IN YOUR EARS?", BROWN)
    if t < cr["t0"]:
        q = ease(prog(t, nm["t0"] + 0.4, nm["t0"] + 1.4))
        rrect(c, x0 + 90, y0 + 80, w - 180, 170, 20); c.set_source_rgba(*PAPER, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        label(c, "EARE  +  WICGA", x0 + w / 2, y0 + 165, 56, a=a, col=BROWN)
        label(c, "EAR  +  BEETLE", x0 + w / 2, y0 + 225, 36, a=a * q, col=INK)
        label(c, "OLD ENGLISH, OVER 1,000 YEARS AGO", x0 + w / 2, y0 + 320, 28, a=a, col=GREY)
        earwig(c, x0 + w / 2, y0 + 395, 0.8, a=a, T=T)
    elif t < pc["t0"]:
        q = ease(prog(t, cr["t0"] + 0.4, cr["t0"] + 1.6))
        rrect(c, x0 + 60, y0 + 140, w - 120, 180, 20); c.set_source_rgba(0.50, 0.38, 0.26, a); c.fill()
        c.move_to(x0 + 80, y0 + 230); c.curve_to(x0 + 250, y0 + 200, x0 + 400, y0 + 260, x0 + w - 80, y0 + 225)
        c.set_source_rgba(0.20, 0.12, 0.06, a); c.set_line_width(26); c.stroke()
        earwig(c, lerp(x0 + 140, x0 + 380, q), y0 + 226, 0.7, a=a, T=T)
        label(c, "UNDER BARK AND STONES", x0 + w / 2, y0 + 110, 30, a=a)
        label(c, "THEY LIKE DARK, DAMP CRACKS", x0 + w / 2, y0 + 400, 32, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, pc["t0"] + 0.4, pc["t0"] + 1.4))
        earwig(c, x0 + 230, y0 + 220, 1.8, a=a, T=T)
        c.arc(x0 + 410, y0 + 220, 62, 0, 2 * math.pi); c.set_source_rgba(*RED, a * q); c.set_line_width(5); c.stroke()
        label(c, "PINCERS", x0 + 410, y0 + 320, 32, a=a * q, col=RED)
        label(c, "MOSTLY FOR DEFENCE AND FIGHTS", x0 + w / 2, y0 + 410, 30, a=a)

# ---------- 4 swallow (dusk)
def _w_swallow(c, s):
    yw = during(s, "yawn")
    if yw:
        zz(c, BX + 120, GY - 300, a=pop(s, "yawn"), T=s.T)
    _bruno(c, s, look=(-1, 0), pose="chin" if yw else None, mood="shock" if yw else None)
    kiki(c, s, KX, look=(1, 0))

def swallow_overlay(c, s):
    t = s.t; T = s.T
    ns, sk, wd = B_(s, "nostudy"), B_(s, "shakes"), B_(s, "wind")
    if not (ns["t0"] <= t < wd["t1"] + 3.0): return
    a = win(s, "nostudy", "wind", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "SPIDERS IN YOUR SLEEP?", NAVY)
    if t < sk["t0"]:
        q = ease(prog(t, ns["t0"] + 0.4, ns["t0"] + 1.4))
        label(c, "8", x0 + 200, y0 + 260, 200, a=a, col=PURPLE)
        c.move_to(x0 + 120, y0 + 120); c.line_to(x0 + 280, y0 + 280); c.set_source_rgba(*RED, a * q); c.set_line_width(14); c.stroke()
        book(c, x0 + 470, y0 + 230, 0.9, a=a, col=GREY)
        tick_cross(c, x0 + 470, y0 + 140, 34, False, a=a * q)
        label(c, "SPIDERS A YEAR?", x0 + 200, y0 + 330, 30, a=a, col=PURPLE)
        label(c, "NO STUDY", x0 + 470, y0 + 330, 30, a=a * q, col=RED)
        label(c, "THE NUMBER WAS JUST PASSED AROUND", x0 + w / 2, y0 + 415, 28, a=a * q)
    elif t < wd["t0"]:
        q = clamp(prog(t, sk["t0"] + 0.3, sk["t0"] + 2.0))
        bed(c, x0 + 230, y0 + 300, 0.8, a=a)
        for k in range(4):
            r = 40 + 50 * ((T * 0.8 + k * 0.25) % 1)
            c.arc(x0 + 230, y0 + 230, r * 1.6, -0.6, 0.6); c.set_source_rgba(*GOLD, a * (1 - ((T * 0.8 + k * 0.25) % 1)))
            c.set_line_width(4); c.stroke()
        spider(c, lerp(x0 + 470, x0 + 560, q), y0 + 230, 0.8, a=a, T=T)
        arrow(c, x0 + 470, y0 + 300, x0 + 580, y0 + 300, a=a * q, lw=5)
        label(c, "BREATHING, HEARTBEAT, SNORING", x0 + w / 2, y0 + 380, 28, a=a)
        label(c, "SPIDERS FEEL IT AND STAY AWAY", x0 + w / 2, y0 + 425, 30, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, wd["t0"] + 0.4, wd["t0"] + 1.4))
        for k, (lab, col) in enumerate((("WARM", ORANGE), ("WET", BLUE), ("WINDY", TEAL))):
            qk = a * ease(prog(t, wd["t0"] + 0.2 + 0.4 * k, wd["t0"] + 0.6 + 0.4 * k))
            rrect(c, x0 + 90, y0 + 80 + 84 * k, w - 180, 64, 20); c.set_source_rgba(*col, 0.18 * qk); c.fill_preserve()
            c.set_source_rgba(*col, qk); c.set_line_width(4); c.stroke()
            label(c, lab, x0 + w / 2, y0 + 126 + 84 * k, 36, a=qk, col=col)
        label(c, "NOT A SPIDER'S HOME", x0 + w / 2, y0 + 420, 34, a=a * q, col=RED)

# ---------- 5 flies (river)
def _w_flies(c, s):
    sw = during(s, "sandwich")
    if sw:
        rrect(c, BX + 150, GY - 220, 150, 50, 14); c.set_source_rgba(0.95, 0.80, 0.50, pop(s, "sandwich")); c.fill()
        housefly(c, BX + 230 + 50 * math.sin(s.T * 4), GY - 300 + 20 * math.cos(s.T * 6), 0.8, a=pop(s, "sandwich"), T=s.T)
    _bruno(c, s, look=(1, 0.3) if sw else (-1, 0), pose="present" if sw else None, mood="wise" if sw else None)
    kiki(c, s, KX, look=(1, 0))

def flies_overlay(c, s):
    t = s.t; T = s.T
    wk, mf, ny = B_(s, "weeks"), B_(s, "mayfly"), B_(s, "nymph")
    if not (wk["t0"] <= t < ny["t1"] + 3.0): return
    a = win(s, "weeks", "nymph", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "ONE-DAY FLIES?", TEAL)
    if t < mf["t0"]:
        q = clamp(prog(t, wk["t0"] + 0.3, wk["t0"] + 2.2))
        housefly(c, x0 + w / 2, y0 + 120, 1.6, a=a, T=T)
        for k in range(28):
            cx = x0 + 105 + (k % 7) * 75; cy = y0 + 200 + (k // 7) * 40
            on = k < int(28 * q)
            rrect(c, cx - 30, cy - 16, 60, 32, 8); c.set_source_rgba(*((0.80, 0.94, 0.90) if on else (0.93, 0.93, 0.93)), a); c.fill_preserve()
            c.set_source_rgba(*INK, a * (1 if on else 0.2)); c.set_line_width(2.5); c.stroke()
        label(c, "HOUSE FLY: ABOUT 2 TO 4 WEEKS", x0 + w / 2, y0 + 410, 32, a=a, col=TEAL)
    elif t < ny["t0"]:
        q = ease(prog(t, mf["t0"] + 0.4, mf["t0"] + 1.4))
        mayfly(c, x0 + w / 2 - 40, y0 + 210, 2.0, a=a, T=T)
        label(c, "MAYFLY", x0 + w / 2, y0 + 320, 40, a=a, col=PURPLE)
        label(c, "ADULTS: MINUTES TO ABOUT A DAY", x0 + w / 2, y0 + 400, 30, a=a * q)
    else:
        q = clamp(prog(t, ny["t0"] + 0.3, ny["t0"] + 2.4))
        bx0, bx1, by = x0 + 70, x0 + w - 70, y0 + 230
        rrect(c, bx0, by - 30, (bx1 - bx0) * 0.94, 60, 16); c.set_source_rgba(*BLUE, a * 0.85); c.fill()
        rrect(c, bx0 + (bx1 - bx0) * 0.94, by - 30, (bx1 - bx0) * 0.06, 60, 8); c.set_source_rgba(*GOLD, a); c.fill()
        nymph(c, lerp(bx0 + 80, bx0 + (bx1 - bx0) * 0.80, q), by + 90, 1.6, a=a, T=T)
        mayfly(c, bx1 - 30, by - 100, 0.8, a=a * clamp(q * 2 - 1), T=T)
        label(c, "UNDER WATER: UP TO A YEAR OR MORE", x0 + w / 2, y0 + 380, 28, a=a, col=BLUE)
        label(c, "FLYING: THE GRAND FINALE", x0 + w / 2, y0 + 425, 30, a=a * clamp(q * 2 - 1), col=(0.80, 0.55, 0.05))

# ---------- 6 roach (kitchen)
def _w_roach(c, s):
    ck = during(s, "cake")
    if ck:
        rrect(c, BX + 170, GY - 240, 160, 90, 16); c.set_source_rgba(0.55, 0.32, 0.18, pop(s, "cake")); c.fill_preserve()
        c.set_source_rgba(*INK, pop(s, "cake")); c.set_line_width(5); c.stroke()
    _bruno(c, s, look=(1, 0.3) if ck else (-1, 0), pose="present" if ck else None, mood="wise" if ck else None)
    kiki(c, s, KX, look=(1, 0))

def roach_overlay(c, s):
    t = s.t; T = s.T
    hd, ry, ts = B_(s, "headless"), B_(s, "rays"), B_(s, "test")
    if not (hd["t0"] <= t < ts["t1"] + 3.0): return
    a = win(s, "headless", "test", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "TOUGH COCKROACHES?", BROWN)
    if t < ry["t0"]:
        q = clamp(prog(t, hd["t0"] + 0.3, hd["t0"] + 2.4))
        roach(c, x0 + 230, y0 + 200, 1.5, a=a, T=T, head=False)
        LS.calendar(c, x0 + w / 2, y0 + 340, 0.9, a=a, marks=tuple(k for k in range(7) if q * 7 > k))
        label(c, "ABOUT A WEEK", x0 + 500, y0 + 180, 36, a=a, col=BROWN)
        label(c, "WITHOUT A HEAD", x0 + 500, y0 + 225, 30, a=a)
        label(c, "IT BREATHES THROUGH HOLES IN ITS BODY", x0 + w / 2, y0 + 425, 26, a=a * q, col=GREY)
    elif t < ts["t0"]:
        q = ease(prog(t, ry["t0"] + 0.3, ry["t0"] + 1.6))
        rad_sign(c, x0 + 120, y0 + 140, 50, a=a)
        bars(c, x0 + 220, y0 + 330, w - 280, (("PERSON", 0.09, PINK, "1x"), ("COCKROACH", 0.9, BROWN, "~10x")),
             a=a, hmax=220, q=q, size=28)
        label(c, "RADIATION IT CAN SURVIVE", x0 + w / 2, y0 + 425, 30, a=a)
    else:
        q = clamp(prog(t, ts["t0"] + 0.3, ts["t0"] + 2.0))
        for k in range(10):
            cx = x0 + 100 + (k % 5) * 115; cy = y0 + 120 + (k // 5) * 100
            alive = k == 0
            roach(c, cx, cy, 0.5, a=a * (1 if alive or q < 0.5 else 0.25), T=T if alive else 0.0)
        label(c, "AFTER A HUGE DOSE: ~1 IN 10 LIVED", x0 + w / 2, y0 + 340, 30, a=a * clamp(q * 2 - 0.6))
        label(c, "SOME FLOUR BEETLES DID BETTER", x0 + w / 2, y0 + 395, 30, a=a * clamp(q * 2 - 1.2), col=DGREEN)
        label(c, "(TV TEST, 2008)", x0 + w / 2, y0 + 432, 24, a=a, col=GREY)

# ---------- 7 bumble (day)
def _w_bumble(c, s):
    fl = during(s, "flap")
    _bruno(c, s, look=(-1, 0), pose="both_up" if fl else None, mood="excited" if fl else None,
           jump=bounce(s, "flap", 40, 0.4))
    kiki(c, s, KX, look=(1, 0))
    if fl:
        bumble(c, BX + 240, GY - 420 + 20 * math.sin(s.T * 4), 1.0, a=pop(s, "flap"), T=s.T)

def bumble_overlay(c, s):
    t = s.t; T = s.T
    bk, fp, sw = B_(s, "book"), B_(s, "flaps"), B_(s, "swirl")
    if not (bk["t0"] <= t < sw["t1"] + 3.0): return
    a = win(s, "book", "swirl", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "BEES SHOULDN'T FLY?", (0.86, 0.55, 0.05))
    if t < fp["t0"]:
        q = ease(prog(t, bk["t0"] + 0.4, bk["t0"] + 1.4))
        book(c, x0 + 170, y0 + 240, 1.0, a=a, col=BLUE)
        label(c, "1934", x0 + 170, y0 + 120, 56, a=a, col=BLUE)
        c.move_to(x0 + 360, y0 + 200); c.line_to(x0 + 580, y0 + 180); c.line_to(x0 + 580, y0 + 200); c.line_to(x0 + 360, y0 + 220)
        c.close_path(); c.set_source_rgba(*STEEL, a); c.fill()
        label(c, "A STIFF PLANE WING?", x0 + 470, y0 + 280, 28, a=a, col=GREY)
        tick_cross(c, x0 + 470, y0 + 130, 30, False, a=a * q)
        label(c, "THE WRONG SUM", x0 + w / 2, y0 + 410, 34, a=a * q, col=RED)
    elif t < sw["t0"]:
        bumble(c, x0 + 200, y0 + 210, 2.0, a=a, T=T)
        label(c, "~200", x0 + 470, y0 + 200, 90, a=a, col=(0.86, 0.55, 0.05))
        label(c, "FLAPS A SECOND", x0 + 470, y0 + 250, 30, a=a)
        label(c, "AND THE WINGS TWIST", x0 + w / 2, y0 + 410, 32, a=a * ease(prog(t, fp["t0"] + 1.0, fp["t0"] + 1.6)), col=DGREEN)
    else:
        q = ease(prog(t, sw["t0"] + 0.4, sw["t0"] + 1.4))
        c.move_to(x0 + 140, y0 + 260); c.curve_to(x0 + 260, y0 + 200, x0 + 400, y0 + 200, x0 + 520, y0 + 250)
        c.set_source_rgba(0.88, 0.94, 1.0, a); c.set_line_width(22); c.stroke()
        swirl(c, x0 + 270, y0 + 170, 70 * q + 10, a=a, T=T)
        for k in range(3):
            arrow(c, x0 + 220 + 110 * k, y0 + 300, x0 + 220 + 110 * k, y0 + 200, a=a * q, col=DGREEN, lw=5)
        label(c, "A TINY WHIRLWIND OVER THE WING", x0 + w / 2, y0 + 370, 30, a=a)
        label(c, "= EXTRA LIFT (ROBOT WING TESTS)", x0 + w / 2, y0 + 420, 28, a=a * q, col=DGREEN)

# ---------- 8 cricket (town)
def _w_cricket(c, s):
    ph = during(s, "phone")
    if ph:
        cricket(c, BX + 240, GY - 30, 0.8, a=pop(s, "phone"), T=s.T, chirp=1.0)
    _bruno(c, s, look=(1, 0.4) if ph else (-1, 0), pose="present" if ph else None, mood="wise" if ph else None)
    kiki(c, s, KX, look=(1, 0))

def cricket_overlay(c, s):
    t = s.t; T = s.T
    wm, db, ct = B_(s, "warm"), B_(s, "dolbear"), B_(s, "count")
    if not (wm["t0"] <= t < ct["t1"] + 3.0): return
    a = win(s, "warm", "count", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "CRICKET THERMOMETER?", DGREEN)
    if t < db["t0"]:
        q = 0.5 + 0.5 * math.sin(T * 1.2)
        thermo(c, x0 + 110, y0 + 330, 230, 0.2 + 0.7 * q, a=a, col=(lerp(0.30, 0.95, q), 0.35, lerp(0.85, 0.20, q)))
        cricket(c, x0 + 380, y0 + 230, 1.3, a=a, T=T * (0.4 + 1.6 * q), chirp=1.0)
        label(c, "COLD: SLOW CHIRPS", x0 + 380, y0 + 360, 28, a=a * (1 - q) + 0.25 * a, col=BLUE)
        label(c, "WARM: FAST CHIRPS", x0 + 380, y0 + 400, 28, a=a * q + 0.25 * a, col=RED)
    elif t < ct["t0"]:
        book(c, x0 + 170, y0 + 240, 1.0, a=a, col=DGREEN)
        label(c, "1897", x0 + 170, y0 + 120, 56, a=a, col=DGREEN)
        label(c, "DOLBEAR'S", x0 + 450, y0 + 200, 48, a=a)
        label(c, "LAW", x0 + 450, y0 + 260, 48, a=a)
        label(c, "\"THE CRICKET AS A THERMOMETER\"", x0 + w / 2, y0 + 400, 28, a=a, col=GREY)
    else:
        n = min(30, int(prog(t, ct["t0"] + 0.3, ct["t0"] + 3.0) * 30))
        cricket(c, x0 + 150, y0 + 180, 0.9, a=a, T=T, chirp=1.0)
        label(c, "%d" % n, x0 + 420, y0 + 200, 110, a=a, col=DGREEN)
        label(c, "CHIRPS IN 14 SECONDS", x0 + 420, y0 + 250, 28, a=a)
        q = ease(prog(t, ct["t0"] + 3.0, ct["t0"] + 3.6))
        label(c, "%d + 40 = %d °F (~%d °C)" % (n, n + 40, round((n + 40 - 32) * 5 / 9)), x0 + w / 2, y0 + 345, 44, a=a * q, col=RED)
        label(c, "SNOWY TREE CRICKET", x0 + w / 2, y0 + 420, 28, a=a, col=GREY)

# ---------- 9 silk (tundra)
def _w_silk(c, s):
    wb = during(s, "web")
    if wb:
        web(c, BX + 250, GY - 380, 150, a=pop(s, "web"), frost=0.8)
    _bruno(c, s, look=(1, -0.3) if wb else (-1, 0), pose="present" if wb else None, mood="sad" if wb else None)
    kiki(c, s, KX, look=(1, 0))

def silk_overlay(c, s):
    t = s.t; T = s.T
    pl, wg, st = B_(s, "pull"), B_(s, "weigh"), B_(s, "stretch")
    if not (pl["t0"] <= t < st["t1"] + 3.0): return
    a = win(s, "pull", "stretch", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "STRONGER THAN STEEL?", PURPLE)
    if t < wg["t0"]:
        q = ease(prog(t, pl["t0"] + 0.4, pl["t0"] + 2.2))
        bars(c, x0 + 90, y0 + 320, w - 180, (("STRONG STEEL", 0.85, STEEL, ""), ("SPIDER SILK", 0.85, PURPLE, "")),
             a=a, hmax=200, q=q, size=28)
        label(c, "PULL UNTIL IT SNAPS (SAME THICKNESS)", x0 + w / 2, y0 + 80, 28, a=a)
        label(c, "ABOUT THE SAME", x0 + w / 2, y0 + 420, 34, a=a * ease(prog(t, pl["t0"] + 2.0, pl["t0"] + 2.6)), col=DGREEN)
    elif t < st["t0"]:
        q = ease(prog(t, wg["t0"] + 0.4, wg["t0"] + 2.0))
        bars(c, x0 + 90, y0 + 320, w - 180, (("STEEL", 0.18, STEEL, "1x"), ("SPIDER SILK", 0.9, PURPLE, "~5x")),
             a=a, hmax=200, q=q, size=28)
        label(c, "STRENGTH FOR ITS WEIGHT", x0 + w / 2, y0 + 80, 30, a=a)
    else:
        q = 0.5 + 0.5 * math.sin(T * 2.4)
        cx = x0 + w / 2
        sag = 70 * q
        c.move_to(x0 + 80, y0 + 140); c.curve_to(cx - 80, y0 + 140 + sag, cx + 80, y0 + 140 + sag, x0 + w - 80, y0 + 140)
        c.set_source_rgba(*PURPLE, a); c.set_line_width(5); c.stroke()
        housefly(c, cx, y0 + 140 + sag * 0.75 - 4, 0.9, a=a, T=T)
        label(c, "IT STRETCHES, THEN HOLDS", x0 + w / 2, y0 + 330, 34, a=a)
        label(c, "CATCHES A FLYING INSECT", x0 + w / 2, y0 + 385, 28, a=a, col=GREY)

# ---------- outro (meadow)
def _w_outro(c, s):
    t = s.t
    ag, ch, en = B_(s, "again"), B_(s, "cheer"), B_(s, "end")
    lt_ = B_(s, "last")
    if t >= lt_["t0"]:
        yy = lerp(GY - 760, GY - 430, ease(prog(t, lt_["t0"] - 1.2, lt_["t0"]))) + 8 * math.sin(s.T * 2)
        thread(c, SPX, 0, yy - 20); spider(c, SPX, yy, 0.9, T=s.T)
    ch_on = t >= ch["t0"]
    _bruno(c, s, look=(1, -0.5) if ch_on else (-1, 0), pose="both_up" if ch_on else None, mood="excited" if ch_on else None,
           jump=bounce(s, "cheer", 50, 0.5))
    kiki(c, s, KX, look=(1, 0), pose="point" if t >= ag["t0"] and not ch_on else ("both_up" if ch_on else None))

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

WORLD = {"intro": w_intro, "sting": simple_world(_w_sting), "daddy": simple_world(_w_daddy),
         "earwig": simple_world(_w_earwig), "swallow": simple_world(_w_swallow), "flies": simple_world(_w_flies),
         "roach": simple_world(_w_roach), "bumble": simple_world(_w_bumble), "cricket": simple_world(_w_cricket),
         "silk": simple_world(_w_silk), "outro": simple_world(_w_outro)}

def bug_overlays(c, s):
    f = {"sting": sting_overlay, "daddy": daddy_overlay, "earwig": earwig_overlay, "swallow": swallow_overlay,
         "flies": flies_overlay, "roach": roach_overlay, "bumble": bumble_overlay, "cricket": cricket_overlay,
         "silk": silk_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno on a rock, a big bee in his face: DOES THE BEE DIE?"""
    T = 0.35
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "meadow", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    IZ.dog(c, 1250, GY, s=1.0, t=1.0, mood="shock", look=(1, -0.6), pose="both_up")
    IZ.parrot(c, 1650, GY, s=0.95, t=1.0, mood="happy", look=(-1, 0), pose="point", flip=True)
    flying_bee(c, 1450, GY - 560, 2.6, T, flip=True)
    c.restore()
    E.paint_layer(c, "meadow", "front", camx, zoom)
    big_text(c, "ONE STING", 470, 290, 160, fill=(1, 1, 1), sw=20)
    big_text(c, "AND IT DIES?", 470, 470, 140, fill=(1.0, 0.82, 0.25), sw=20)
    c.save(); c.translate(480, 600); c.rotate(math.radians(-4))
    big_text(c, "9 BUG SAYINGS TESTED", 0, 0, 58, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("BEES DIE AFTER ONE STING?", "sting"), ("DEADLY DADDY LONGLEGS?", "daddy"),
             ("EARWIGS IN YOUR EARS?", "earwig"), ("SWALLOWING SPIDERS?", "swallow"), ("ONE-DAY FLIES?", "flies"),
             ("NUCLEAR COCKROACHES?", "roach")]
E.MONTAGE_ART = montage_bugs
E.TITLE_SUB = "Bug sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = bug_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "spider", "leap", "hmm", "worry", "montage", "title", "card", "guess", "stamp", "idiom",
             "flee", "barbs", "tear", "kinds", "corner", "two", "harvest", "cellar", "muffs", "name", "crack",
             "pincers", "yawn", "nostudy", "shakes", "wind", "sandwich", "weeks", "mayfly", "nymph", "follow",
             "cake", "headless", "rays", "test", "flap", "book", "flaps", "swirl", "phone", "warm", "dolbear",
             "count", "web", "pull", "weigh", "stretch", "board_fill", "again", "cheer", "end")
E.TEXTS = dict(
    title="Do Bees Really Die When They Sting? Bug Sayings Put to the Test 🐝",
    hook=("Do bees really die when they sting? Do we swallow spiders in our sleep? Could cockroaches survive a "
          "nuclear war? Kiki and Bruno put nine things people say about bugs to the test. Guess along and keep score!"),
    facts=("Every fact is checked: honeybee stingers and how to remove them (The Lancet 1996), harvestmen and cellar "
           "spiders, the Old English name of the earwig, what spider experts say about swallowing spiders, house fly "
           "and mayfly lifespans, cockroach radiation studies (1959) and the 2008 MythBusters test, the 1934 bumblebee "
           "story and the robot-wing studies (Science 1999, PNAS 2005), Dolbear's law (American Naturalist 1897), and "
           "the strength of spider dragline silk."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #bugs",
    tags=["idiom zoo", "bug sayings", "idioms", "english idioms", "learn english", "do bees die when they sting",
          "daddy longlegs venom", "earwigs", "swallow spiders in your sleep", "mayfly", "cockroach nuclear war",
          "bumblebee flight", "cricket thermometer", "spider silk stronger than steel", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
