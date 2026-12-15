# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Mar 24 2027) - "Is the Grass Really Greener on the Other Side? Garden Sayings Put to the Test"
(1920x1080, 30 fps). Spring: Bruno, in a straw hat, has planted one seed and plans to grow the biggest garden in the
world; Kiki tests nine sayings and beliefs about gardens while he waits for it to sprout. It ends with the seed
finally poking out: a late bloomer.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.
Checked against all earlier IZ films (no repeats) and the IZ daily shorts ("green thumb" is a short, so not here).

Facts used (kept conservative; checked Dec 2026):
 1 The grass really looks greener on the other side: looking down at your own lawn you see soil between the blades;
   a lawn further away is seen at a low angle, so the blades overlap and hide the soil, and it looks thicker and
   greener. A trick of the viewing angle, not better grass.                                                -> MOSTLY TRUE
 2 Sunflowers follow the Sun: young sunflower plants turn from east to west during the day and swing back at night
   (an inner clock); once the flowers open they stop and face east, which warms them in the morning and brings
   about five times more bee visits (Atamian et al., Science, 2016).                                        -> MOSTLY TRUE
 3 Cut an earthworm in half and you get two worms: at most the front part, with the head, can heal and sometimes
   regrow a short tail; the back part usually dies (Natural History Museum; Smithsonian).                   -> MYTH
 4 Talking to plants helps them grow: there is no solid evidence; one small 2009 trial by the Royal Horticultural
   Society found tomato plants played recordings of voices grew slightly taller, but it was never confirmed; plants
   do sense vibrations (Appel & Cocroft, 2014). People who chat to plants often look after them better.   -> MOSTLY MYTH
 5 A tomato is a fruit: to a botanist, a fruit is the part that grows from the flower and holds the seeds, so tomatoes,
   cucumbers, peppers and pumpkins are fruits; in 1893 the US Supreme Court (Nix v. Hedden) called the tomato a
   vegetable for tax purposes, because of how it is eaten.                                                    -> TRUE
 6 Roses have thorns: botanists call the sharp points on roses prickles; they grow from the outer skin of the stem and
   snap off easily; true thorns are short, sharp branches, as on hawthorn and lemon trees.                    -> MYTH
 7 Bamboo can grow almost a metre in a day: some bamboo species can grow up to about 91 cm in 24 hours (Guinness
   World Records); bamboo is a giant grass.                                                                   -> TRUE
 8 Mushrooms are plants: mushrooms are fungi, a separate kingdom; they can't make food from sunlight, their cell walls
   contain chitin (as in insect shells), and DNA shows fungi are closer relatives of animals than of plants.  -> MYTH
 9 Some flowers only open at night: moonflowers, evening primroses and the "queen of the night" cactus open in the
   evening and are pollinated by moths and bats.                                                              -> TRUE
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_garden_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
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

SLUG = "IdiomZoo_Garden_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: does a cat really have nine lives?"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
DGREEN = (0.18, 0.52, 0.24)
LGREEN = (0.55, 0.85, 0.45)
BLUE = (0.30, 0.52, 0.92)
PINK = (0.98, 0.62, 0.72)
WOOD = (0.62, 0.42, 0.24)
SOIL = (0.45, 0.30, 0.18)
STRAW = (0.95, 0.82, 0.45)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
TOMATO = (0.92, 0.25, 0.20)
WORM = (0.90, 0.55, 0.55)
PURPLE = (0.62, 0.45, 0.85)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you wearing a straw hat and cheering at a flower pot?", "sly", pad=0.2),
        B("I'm growing the biggest garden in the world, Kiki! I've planted one seed. Now I'm cheering it on.", "excited",
          act="pot", pad=0.2),
        K("And what's in the watering can?", "happy", pad=0.1),
        B("Lemonade. Plants deserve a treat too.", "wise", act="can", pad=0.3),
        K("Let's stick to water. And while we wait, let's test nine garden sayings.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="grass", set="meadow", music="Life_of_Riley", n=1, chapter="1. Greener grass",
         saying="THE GRASS REALLY LOOKS GREENER ON THE OTHER SIDE", verdict="MOSTLY_TRUE",
         board="The grass looks greener on the other side", beats=[
        A("in", 0.8),
        K("Saying number one. The grass is always greener on the other side of the fence. Does it really look greener?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Look over there. Their grass is greener than mine. Even my seed is jealous.", "sad", act="peek", pad=0.2),
        K("Here's the trick. When you look down at the grass by your feet, you see the brown soil between the blades.",
          "wise", act="down", chip="UP CLOSE: YOU SEE SOIL"),
        K("But when you look at grass far away, you see it from the side. The blades overlap, and they hide the soil.",
          "happy", act="far", chip="FAR AWAY: BLADES OVERLAP"),
        K("So the grass over there really can look thicker and greener. It's not better grass. It's just the angle.",
          "sly", chip="SAME GRASS, DIFFERENT ANGLE"),
        B("So my grass is just as green. It's just shy.", "happy", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if someone says the grass is always greener on the other side, they mean other people's lives often look better than our own.",
          "wise", act="idiom", idiom=("the grass is always greener", "other lives look better than ours")),
        A("out", 0.9),
    ]),
    dict(key="sunflower", set="day", music="Investigations", n=2, chapter="2. Sunflowers",
         saying="SUNFLOWERS FOLLOW THE SUN", verdict="MOSTLY_TRUE", board="Sunflowers follow the Sun", beats=[
        A("in", 0.8),
        K("Saying number two. Sunflowers turn their faces to follow the Sun across the sky. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I tried it too. Now I've got a sore neck.", "happy", act="neck", pad=0.2),
        K("Young sunflowers really do it. Each day they turn from east to west, following the Sun.", "wise",
          act="track", chip="YOUNG PLANTS: EAST TO WEST"),
        K("And at night they swing all the way back to face east again, ready for sunrise. They have a kind of inner clock.",
          "happy", act="night", chip="AT NIGHT: BACK TO EAST"),
        K("But once the big flowers open, they stop moving, and stay facing east.", "wise", act="east",
          chip="GROWN-UP FLOWERS: FACE EAST"),
        K("Scientists found that east-facing flowers warm up in the morning sun, and get about five times more visits from bees.",
          "sly", chip="5 TIMES MORE BEES"),
        B("Then I'll face east too. I like visitors.", "excited", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if you find your place in the sun, you find a happy, successful spot in life.", "wise", act="idiom",
          idiom=("a place in the sun", "a happy, successful spot")),
        A("out", 0.9),
    ]),
    dict(key="worm", set="forest", music="Wallpaper", n=3, chapter="3. Two worms?",
         saying="CUT A WORM IN HALF AND YOU GET TWO WORMS", verdict="MYTH", board="Cut a worm in half, get two worms",
         beats=[
        A("in", 0.8),
        K("Saying number three. If an earthworm gets cut in half, you get two worms. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Then I'd have two best friends instead of one. Please don't cut anyone, though.", "shock",
          act="wormhi", pad=0.2),
        K("A worm's important parts are near the front: its brain, its mouth, and its five little hearts.", "wise",
          act="parts", chip="BRAIN + 5 HEARTS: AT THE FRONT"),
        K("If a worm loses its back end, the front part can sometimes heal and grow a short new tail.", "happy",
          act="regrow", chip="THE FRONT CAN HEAL"),
        K("But the back part has no head and no mouth, so it usually dies. You don't get two worms.", "wise",
          chip="THE BACK USUALLY DIES"),
        K("Worms are great for gardens, though. They dig tunnels that let air and water reach the roots.", "happy",
          chip="WORM TUNNELS = AIR + WATER"),
        B("Then we'll be very careful with our worm friends.", "sad", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you open a can of worms, you start something that turns into a big, messy problem.", "wise",
          act="idiom", idiom=("open a can of worms", "start a messy problem")),
        A("out", 0.9),
    ]),
    dict(key="talk", set="room", music="Sneaky_Snitch", n=4, chapter="4. Talking to plants",
         saying="TALKING TO PLANTS HELPS THEM GROW", verdict="MOSTLY_MYTH", board="Talking to plants helps them grow",
         beats=[
        A("in", 0.8),
        K("Saying number four. Talking to your plants helps them grow. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I tell my seed a joke every morning. It hasn't laughed yet.", "happy", act="joke", pad=0.2),
        K("In two thousand and nine, a big gardening society in Britain played recordings of voices to tomato plants for a month.",
          "wise", act="study", chip="2009: VOICES FOR TOMATOES"),
        K("The plants that heard voices grew a tiny bit taller. But it was one small test, and nobody has shown it works for sure.",
          "sly", act="small", chip="ONE SMALL TEST"),
        K("Plants can feel vibrations, though. And people who chat to their plants often remember to water them too.",
          "happy", chip="TALKERS WATER MORE"),
        B("So my jokes aren't helping. It's the water.", "sad", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if it's like talking to a brick wall, nobody is listening to you.", "wise", act="idiom",
          idiom=("like talking to a brick wall", "nobody is listening")),
        A("out", 0.9),
    ]),
    dict(key="tomato", set="kitchen", music="Quirky_Dog", n=5, chapter="5. Tomatoes",
         saying="A TOMATO IS A FRUIT", verdict="TRUE", board="A tomato is a fruit", beats=[
        A("in", 0.8),
        K("Saying number five. A tomato is a fruit. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Fruit goes in a fruit salad. Tomatoes go on pizza.", "happy", act="pizza", pad=0.2),
        K("To a scientist, a fruit is the part of a plant that grows from the flower and holds the seeds.", "wise",
          act="flower", chip="FRUIT = FROM THE FLOWER, HOLDS SEEDS"),
        K("Cut a tomato open, and there are the seeds. So it's a fruit. So are cucumbers, peppers, and pumpkins.", "happy",
          act="seeds", chip="CUCUMBERS AND PUMPKINS TOO"),
        K("In eighteen ninety three, a court in America called the tomato a vegetable for taxes, because we cook it like one.",
          "sly", act="court", chip="1893: A COURT SAID VEGETABLE"),
        B("So it's a fruit that's pretending to be a vegetable. Clever tomato.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if your hard work bears fruit, it finally brings good results.", "wise", act="idiom",
          idiom=("bear fruit", "finally bring good results")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="rose", set="town", music="Fluffing_a_Duck", n=6, chapter="6. Rose thorns",
         saying="ROSES HAVE THORNS", verdict="MYTH", board="Roses have thorns", beats=[
        A("in", 0.8),
        K("Saying number six. Roses have thorns. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! A rose poked me once. I said sorry to it anyway.", "sad", act="ouch", pad=0.2),
        K("This one's sneaky. To a plant scientist, those sharp points on a rose aren't thorns. They're called prickles.",
          "wise", act="prickle", chip="ON ROSES: PRICKLES"),
        K("Prickles grow from the outer skin of the stem, so you can snap them off with your thumb.", "happy",
          chip="PRICKLES SNAP OFF"),
        K("Real thorns are tiny sharp branches, growing from deep inside the plant. Hawthorn and lemon trees have them.",
          "sly", act="thorn", chip="THORNS = SHARP BRANCHES"),
        K("And a cactus has a third kind. Its spines are leaves that changed shape, long ago, to save water.", "wise",
          chip="CACTUS SPINES = CHANGED LEAVES"),
        B("So the rose didn't thorn me. It prickled me. That feels better.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if life isn't a bed of roses, it isn't always easy and comfortable.", "wise", act="idiom",
          idiom=("a bed of roses", "an easy, comfortable life")),
        A("out", 0.9),
    ]),
    dict(key="bamboo", set="river", music="Monkeys_Spinning_Monkeys", n=7, chapter="7. Bamboo",
         saying="BAMBOO CAN GROW ALMOST A METRE IN A DAY", verdict="TRUE", board="Bamboo can grow almost a metre a day",
         beats=[
        A("in", 0.8),
        K("Saying number seven. Some bamboo can grow almost a metre in a single day. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nothing grows that fast. Except my appetite.", "happy", act="tummy", pad=0.2),
        K("It's true. Some kinds of bamboo can grow about ninety centimetres in twenty four hours. That's the world record for plants.",
          "wise", act="grow", chip="UP TO ABOUT 90 CM A DAY"),
        K("That's about four centimetres every hour. If you sat very still, you could almost watch it.", "happy",
          act="hour", chip="ABOUT 4 CM AN HOUR"),
        K("And here's a surprise. Bamboo isn't a tree. It's a giant kind of grass.", "sly", chip="BAMBOO IS A GRASS"),
        K("Some bamboo flowers only about once in a hundred years. And all the plants of that kind flower at the same time.",
          "wise", chip="FLOWERS ABOUT ONCE IN 100 YEARS"),
        B("A hundred years? My seed had better hurry up.", "shock", pad=0.2),
        B("Then I'll plant bamboo next to my seed. To show it how it's done.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if something grows like a weed, it grows very quickly.", "wise", act="idiom",
          idiom=("grow like a weed", "grow very quickly")),
        A("out", 0.9),
    ]),
    dict(key="mushroom", set="tundra", music="Carefree", n=8, chapter="8. Mushrooms",
         saying="MUSHROOMS ARE PLANTS", verdict="MYTH", board="Mushrooms are plants", beats=[
        A("in", 0.8),
        K("Saying number eight. Mushrooms are plants. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! They grow in the ground, and they don't walk. So they're plants.", "wise", act="poke", pad=0.2),
        K("Mushrooms aren't plants at all. They're fungi, a whole different group of living things.", "wise",
          act="kingdom", chip="FUNGI: A DIFFERENT GROUP"),
        K("Plants make their own food from sunlight. Mushrooms can't. They feed on dead leaves and wood instead.", "happy",
          act="food", chip="NO FOOD FROM SUNLIGHT"),
        K("And scientists who compared their DNA found that fungi are closer cousins of animals than of plants. Including us.",
          "sly", act="cousins", chip="CLOSER TO ANIMALS!"),
        K("Most of a fungus hides underground, as long thin threads. In Oregon, one honey fungus spreads under about ten square kilometres of forest.",
          "wise", chip="ONE FUNGUS: ABOUT 10 SQUARE KM"),
        B("So a mushroom is my cousin. Hello, cousin.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if things spring up like mushrooms, lots of them appear very quickly.", "wise", act="idiom",
          idiom=("spring up like mushrooms", "appear quickly, in large numbers")),
        A("out", 0.9),
    ]),
    dict(key="night", set="dusk", music="Wallpaper", n=9, chapter="9. Night flowers",
         saying="SOME FLOWERS ONLY OPEN AT NIGHT", verdict="TRUE", board="Some flowers only open at night", beats=[
        A("in", 0.8),
        K("And saying number nine. Some flowers only open at night. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Flowers go to bed when I do. Very early.", "happy", act="yawn", pad=0.2),
        K("It's true. Flowers like the moonflower and the evening primrose stay closed in the day, and open as it gets dark.",
          "wise", act="open", chip="MOONFLOWER, EVENING PRIMROSE"),
        K("They're often big and white, so they shine in the moonlight, and many smell sweetest at night.", "happy",
          chip="WHITE + SWEET-SMELLING"),
        K("That's because their visitors come at night: moths, and in some places, bats.", "sly", act="moth",
          chip="NIGHT VISITORS: MOTHS AND BATS"),
        K("One cactus, the queen of the night, opens its flower for just one night. By morning, it's closed for good.",
          "wise", chip="ONE NIGHT ONLY"),
        B("A flower that stays up late. I like it.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So a late bloomer is someone who does well later than other people.", "wise", act="idiom",
          idiom=("a late bloomer", "does well later than others")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, two mostly true, one mostly myth, and three myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got one of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, look! My seed! It's finally poking out!", "excited", act="sprout"),
        K("After all that waiting. A real late bloomer.", "happy", pad=0.1),
        B("Just like me. And I'm giving it lemonade.", "happy", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "pot": [("sparkle", 0.2, 0.5)], "can": [("plop", 0.3, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "peek": [("boing", 0.2, 0.4)], "down": [("swish", 0.3, None)], "far": [("whoosh", 0.3, 0.35)],
    "neck": [("boing", 0.2, 0.4)], "track": [("whoosh", 0.4, 0.4)], "night": [("swish", 0.3, None)],
    "east": [("ding", 0.3, None)], "wormhi": [("boing", 0.2, 0.4)], "parts": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)],
    "regrow": [("sparkle", 0.3, 0.5)], "joke": [("boing", 0.2, 0.4)], "study": [("ding", 0.3, None)],
    "small": [("dundun", 0.2, None)], "pizza": [("plop", 0.3, None)], "flower": [("sparkle", 0.3, 0.5)],
    "seeds": [("tick2", 0.2 + 0.3 * i, None) for i in range(3)], "court": [("tock", 0.3, None), ("tock", 0.6, None)],
    "follow": [("sparkle", 0.2, 0.5)], "ouch": [("boing", 0.2, 0.4)], "prickle": [("ding", 0.3, None)],
    "thorn": [("swish", 0.3, None)], "tummy": [("boing", 0.3, 0.4)], "grow": [("whoosh", 0.3, 0.6)],
    "hour": [("tick2", 0.2 + 0.3 * i, None) for i in range(4)], "poke": [("boing", 0.2, 0.4)],
    "kingdom": [("ding", 0.3, None)], "food": [("swish", 0.3, None)], "cousins": [("dundun", 0.2, None)],
    "yawn": [("swish", 0.3, None)], "moth": [("sparkle", 0.3, 0.5)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "sprout": [("sparkle", 0.2, 0.6)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}
CUES["open"] = [("chirp", 0.3, None)]


# ================================================================== props (world space unless noted)
def straw_hat(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 120, 26); c.set_source_rgba(*STRAW, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(-62, -4); c.curve_to(-60, -80, 60, -80, 62, -4); c.close_path()
    c.set_source_rgba(*STRAW, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.rectangle(-60, -26, 120, 16); c.set_source_rgba(*RED, a); c.fill()
    c.restore()

def hat_on(c, s, bob, x=BX):
    straw_hat(c, x + 2, GY - 330 + bob, 0.8)

def flower_pot(c, x, y, s=1.0, a=1.0, sprout=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -100); c.line_to(60, -100); c.line_to(44, 0); c.line_to(-44, 0); c.close_path()
    c.set_source_rgba(0.82, 0.45, 0.28, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -70, -116, 140, 26, 8); c.set_source_rgba(0.88, 0.52, 0.32, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    ell(c, 0, -104, 54, 8); c.set_source_rgba(*SOIL, a); c.fill()
    if sprout > 0:
        h = 70 * sprout
        c.move_to(0, -104); c.line_to(0, -104 - h); c.set_source_rgba(*DGREEN, a); c.set_line_width(6); c.stroke()
        for sd in (-1, 1):
            c.save(); c.translate(0, -104 - h); c.rotate(sd * 0.7); c.scale(sprout, sprout)
            ell(c, sd * 22, 0, 22, 10); c.set_source_rgba(*LGREEN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
            c.restore()
    c.restore()

def watering_can(c, x, y, s=1.0, a=1.0, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    rrect(c, -60, -80, 120, 80, 14); c.set_source_rgba(0.40, 0.70, 0.85, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(55, -40); c.line_to(120, -90); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(0.40, 0.70, 0.85, a); c.set_line_width(6); c.stroke()
    c.arc(-10, -90, 36, math.pi, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.restore()

def grass_tufts(c, x0, x1, y, a=1.0, h=30, col=GREEN, dense=1.0):
    n = int((x1 - x0) / (14 / dense))
    rnd = random.Random(int(x0))
    for k in range(n):
        x = x0 + k * (x1 - x0) / n
        hh = h * rnd.uniform(0.7, 1.2)
        c.move_to(x - 4, y); c.line_to(x + rnd.uniform(-6, 6), y - hh); c.line_to(x + 4, y); c.close_path()
        c.set_source_rgba(*col, a); c.fill()

def fence(c, x0, x1, y, a=1.0, h=150):
    for x in range(int(x0), int(x1), 60):
        c.move_to(x, y); c.line_to(x, y - h); c.line_to(x + 20, y - h - 20); c.line_to(x + 40, y - h); c.line_to(x + 40, y); c.close_path()
        c.set_source_rgba(0.96, 0.94, 0.88, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for yy in (y - h * 0.3, y - h * 0.75):
        rrect(c, x0 - 10, yy - 8, x1 - x0 + 20, 16, 4); c.set_source_rgba(0.96, 0.94, 0.88, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def sunflower(c, x, y, s=1.0, a=1.0, face=0.0, h=300):
    """face: -1 east (left), +1 west (right)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.curve_to(10, -h * 0.4, -10, -h * 0.7, 0, -h); c.set_source_rgba(*DGREEN, a); c.set_line_width(12); c.stroke()
    for sd in (-1, 1):
        c.save(); c.translate(0, -h * 0.45); c.rotate(sd * 0.6); ell(c, sd * 40, 0, 40, 16)
        c.set_source_rgba(*GREEN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke(); c.restore()
    c.translate(0, -h); c.scale(1 - 0.45 * abs(face), 1.0)
    for k in range(14):
        c.save(); c.rotate(k * 2 * math.pi / 14); ell(c, 0, -58, 16, 30)
        c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(2.5); c.stroke(); c.restore()
    c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(0.42, 0.26, 0.12, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def earthworm(c, x, y, s=1.0, a=1.0, T=0.0, cut=0.0, face=-1):
    c.save(); c.translate(x, y); c.scale(s * face * -1, s)
    pts = [(-120 + 20 * k, -10 * math.sin(T * 4 + k * 0.7)) for k in range(13)]
    c.set_line_cap(1)
    for k in range(len(pts) - 1):
        if cut > 0 and k == 6: continue
        x0, y0 = pts[k]; x1, y1 = pts[k + 1]
        dx = 18 * cut if k > 6 else 0
        c.move_to(x0 + dx, y0); c.line_to(x1 + dx, y1)
        c.set_source_rgba(*WORM, a); c.set_line_width(26); c.stroke()
    c.arc(pts[0][0], pts[0][1] - 2, 3.5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    rrect(c, -60, pts[3][1] - 14, 26, 28, 8); c.set_source_rgba(0.85, 0.40, 0.45, a); c.fill()   # the saddle
    c.restore()

def tomato(c, x, y, r=40, a=1.0, cut=False):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*TOMATO, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    if cut:
        c.arc(x, y, r * 0.8, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.55, 0.45, a); c.fill()
        for k in range(6):
            ang = k * math.pi / 3
            c.arc(x + r * 0.45 * math.cos(ang), y + r * 0.45 * math.sin(ang), r * 0.08, 0, 2 * math.pi)
            c.set_source_rgba(0.98, 0.92, 0.60, a); c.fill()
    else:
        for k in range(5):
            c.save(); c.translate(x, y - r + 2); c.rotate(k * 2 * math.pi / 5); ell(c, 0, -8, 5, 12)
            c.set_source_rgba(*DGREEN, a); c.fill(); c.restore()

def rose_stem(c, x, y, s=1.0, a=1.0, prickles=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, -260); c.set_source_rgba(*DGREEN, a); c.set_line_width(10); c.stroke()
    if prickles:
        for k, yy in enumerate((-60, -120, -180)):
            sd = 1 if k % 2 == 0 else -1
            c.move_to(0, yy); c.line_to(sd * 26, yy - 14); c.line_to(0, yy - 22); c.close_path()
            c.set_source_rgba(0.55, 0.20, 0.18, a); c.fill()
    for k in range(5):
        c.save(); c.translate(0, -280); c.rotate(k * 2 * math.pi / 5); ell(c, 0, -22, 26, 30)
        c.set_source_rgba(0.90, 0.20, 0.30, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke(); c.restore()
    c.arc(0, -280, 16, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.12, 0.22, a); c.fill()
    c.restore()

def bamboo(c, x, y, h, a=1.0, w=36):
    seg = 70
    n = max(1, int(h // seg) + 1)
    for k in range(n):
        top = y - min(h, (k + 1) * seg); bot = y - k * seg
        if bot <= y - h: break
        rrect(c, x - w / 2, top, w, bot - top, 8); c.set_source_rgba(0.55, 0.78, 0.35, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    ell(c, x + 30, y - h + 20, 30, 9); c.set_source_rgba(*GREEN, a); c.fill()

def mushroom(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -20, -70, 40, 70, 12); c.set_source_rgba(0.97, 0.94, 0.86, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(-70, -60); c.curve_to(-70, -140, 70, -140, 70, -60); c.close_path()
    c.set_source_rgba(0.85, 0.30, 0.25, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    for (dx, dy) in ((-30, -95), (15, -110), (40, -78)):
        c.arc(dx, dy, 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()

def moonflower(c, x, y, s=1.0, a=1.0, opn=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, -180); c.set_source_rgba(*DGREEN, a); c.set_line_width(8); c.stroke()
    c.translate(0, -200)
    r = 20 + 50 * opn
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(0.98, 0.98, 0.94, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    for k in range(5):
        ang = k * 2 * math.pi / 5
        c.move_to(0, 0); c.line_to(r * math.cos(ang), r * math.sin(ang)); c.set_source_rgba(0.85, 0.88, 0.75, a); c.set_line_width(2); c.stroke()
    c.arc(0, 0, 8, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.85, 0.40, a); c.fill()
    c.restore()

def moth(c, x, y, s=1.0, a=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    f = 0.6 + 0.4 * abs(math.sin(T * 14))
    for sd in (-1, 1):
        c.save(); c.scale(sd * f, 1); ell(c, 24, -6, 26, 18); c.set_source_rgba(0.80, 0.72, 0.60, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(2.5); c.stroke(); c.restore()
    ell(c, 0, 0, 6, 18); c.set_source_rgba(0.45, 0.38, 0.30, a); c.fill()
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

# ---------- intro (day)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t
    pt, cn = B_(s, "pot"), B_(s, "can")
    bob = dog_bob(s, mouth(s, "bruno"))
    flower_pot(c, BX + 260, GY + 10, 0.9)
    bruno(c, s, BX, look=(1, 0) if during(s, "pot") else (-1, 0), pose="both_up" if during(s, "pot") else None,
          jump=bounce(s, "pot"))
    hat_on(c, s, bob + bounce(s, "pot"))
    if t >= cn["t0"]:
        watering_can(c, BX + 150, GY - 140 + bob, 0.8, a=pop(s, "can"), tilt=-0.2)
    kiki(c, s, KX, look=(1, 0))

def montage_garden(c, who, T):
    if who == "grass":
        grass_tufts(c, 0, W, 900, h=120, col=GREEN, dense=0.6); fence(c, W / 2 - 400, W / 2 + 400, 900, h=260)
    elif who == "sunflower":
        sunflower(c, W / 2, 980, 1.6, face=math.sin(T * 1.5))
    elif who == "worm":
        earthworm(c, W / 2, 760, 2.4, T=T)
    elif who == "tomato":
        tomato(c, W / 2, 680, 170)
    elif who == "mushroom":
        mushroom(c, W / 2, 920, 3.2)
    else:
        moonflower(c, W / 2, 1000, 2.2, opn=0.5 + 0.5 * math.sin(T * 2))

# ---------- 1 grass (meadow)
def _w_grass(c, s):
    t = s.t
    pk = B_(s, "peek")
    bob = dog_bob(s, mouth(s, "bruno"))
    grass_tufts(c, BX - 260, BX + 200, GY + 14, h=26, col=(0.45, 0.66, 0.30), dense=0.5)
    fence(c, BX + 200, BX + 560, GY + 14, h=150)
    grass_tufts(c, BX + 560, BX + 900, GY + 14, h=40, col=GREEN, dense=1.6)
    peek = during(s, "peek")
    bruno(c, s, BX + (60 if peek else 0), look=(1, 0) if peek else (-1, 0), pose="point" if peek else None,
          mood="sad" if peek else None, jump=-30 if peek else 0)
    hat_on(c, s, bob + (-30 if peek else 0), x=BX + (60 if peek else 0))
    kiki(c, s, KX, look=(1, 0))

def grass_overlay(c, s):
    t = s.t
    dn, fr = B_(s, "down"), B_(s, "far")
    if not (dn["t0"] <= t < fr["t1"] + 4.0): return
    a = win(s, "down", "far", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "WHY IT LOOKS GREENER", GREEN)
    c.save(); rrect(c, x0 + 20, y0 + 60, w - 40, h - 80, 20); c.clip()
    if t < fr["t0"]:
        q = ease(prog(t, dn["t0"] + 0.2, dn["t0"] + 0.8))
        c.rectangle(x0, y0, w, h); c.set_source_rgba(*SOIL, a * q); c.fill()          # looking straight down
        rnd = random.Random(3)
        for k in range(60):
            xx = x0 + 40 + rnd.uniform(0, w - 80); yy = y0 + 80 + rnd.uniform(0, h - 140)
            c.move_to(xx, yy); c.line_to(xx + rnd.uniform(-8, 8), yy + 18); c.set_source_rgba(*GREEN, a * q); c.set_line_width(6); c.stroke()
        label(c, "LOOKING DOWN: SOIL SHOWS", x0 + w / 2, y0 + 400, 34, a=a * q, col=(1, 1, 1))
    else:
        q = ease(prog(t, fr["t0"] + 0.2, fr["t0"] + 0.8))
        c.rectangle(x0, y0, w, h); c.set_source_rgba(0.75, 0.88, 0.98, a); c.fill()
        for row in range(8):                                      # rows of blades, overlapping more with distance
            yy = y0 + 160 + row * 28
            grass_tufts(c, x0, x0 + w, yy, a=a * q, h=40 - 3 * row, col=(0.20 + 0.02 * row, 0.60 + 0.02 * row, 0.28), dense=1.0 + 0.4 * (7 - row))
        label(c, "FROM THE SIDE: ALL GREEN", x0 + w / 2, y0 + 120, 34, a=a * q, col=DGREEN)
    c.restore()

# ---------- 2 sunflower (day)
def _w_sunflower(c, s):
    t = s.t; T = s.T
    nk = B_(s, "neck")
    bob = dog_bob(s, mouth(s, "bruno"))
    sunflower(c, BX + 300, GY + 10, 0.9, face=0.6 * math.sin(T * 0.6))
    tilt = 0.25 * math.sin(T * 3) if during(s, "neck") else 0
    bruno(c, s, BX, look=(1, -0.5) if during(s, "neck") else (-1, 0), rot=tilt)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def sunflower_overlay(c, s):
    t = s.t; T = s.T
    tr, nt, ea = B_(s, "track"), B_(s, "night"), B_(s, "east")
    if not (tr["t0"] <= t < ea["t1"] + 4.0): return
    a = win(s, "track", "east", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "SUNFLOWERS AND THE SUN", GOLD)
    label(c, "EAST", x0 + 70, y0 + 400, 28, a=a); label(c, "WEST", x0 + w - 70, y0 + 400, 28, a=a)
    if t < nt["t0"]:
        f = prog(t, tr["t0"] + 0.3, tr["t1"])
        sx = lerp(x0 + 90, x0 + w - 90, f); sy = y0 + 150 - 60 * math.sin(math.pi * f)
        c.arc(sx, sy, 34, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.25, a); c.fill()
        sunflower(c, x0 + w / 2, y0 + 380, 0.55, a=a, face=lerp(-1, 1, f) * 0.8, h=260)
        label(c, "DAY: EAST TO WEST", x0 + w / 2, y0 + 110, 30, a=a)
    elif t < ea["t0"]:
        f = prog(t, nt["t0"] + 0.3, nt["t0"] + 2.5)
        c.save(); rrect(c, x0 + 20, y0 + 60, w - 40, h - 80, 20); c.clip()
        c.rectangle(x0, y0, w, h); c.set_source_rgba(0.12, 0.15, 0.32, a); c.fill(); c.restore()
        c.arc(x0 + w - 120, y0 + 140, 26, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.95, 0.85, a); c.fill()
        sunflower(c, x0 + w / 2, y0 + 380, 0.55, a=a, face=lerp(0.8, -0.8, ease(f)), h=260)
        label(c, "NIGHT: BACK TO EAST", x0 + w / 2, y0 + 110, 30, a=a, col=(1, 1, 1))
    else:
        q = ease(prog(t, ea["t0"] + 0.2, ea["t0"] + 0.8))
        for k in range(3):
            sunflower(c, x0 + 170 + 160 * k, y0 + 390, 0.5, a=a, face=-0.8, h=240)
        c.arc(x0 + 70, y0 + 140, 34, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.25, a * q); c.fill()
        for k in range(5):
            bx = x0 + 160 + 80 * k + 10 * math.sin(T * 3 + k); by = y0 + 130 + 20 * math.cos(T * 4 + k)
            ell(c, bx, by, 12, 8); c.set_source_rgba(1.0, 0.80, 0.20, a * q); c.fill()
        label(c, "OPEN FLOWERS FACE EAST", x0 + w / 2, y0 + 110, 30, a=a * q)

# ---------- 3 worm (forest)
def _w_worm(c, s):
    t = s.t; T = s.T
    wh = B_(s, "wormhi")
    bob = dog_bob(s, mouth(s, "bruno"))
    earthworm(c, BX + 260, GY + 4, 0.8, T=T)
    bruno(c, s, BX, look=(1, 0.3) if during(s, "wormhi") else (-1, 0), pose="wave" if during(s, "wormhi") else None,
          mood="shock" if during(s, "wormhi") else None)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def worm_overlay(c, s):
    t = s.t; T = s.T
    pa, rg = B_(s, "parts"), B_(s, "regrow")
    if not (pa["t0"] <= t < rg["t1"] + 4.0): return
    a = win(s, "parts", "regrow", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "INSIDE A WORM", WORM)
    if t < rg["t0"]:
        q = ease(prog(t, pa["t0"] + 0.2, pa["t0"] + 0.8))
        earthworm(c, x0 + w / 2 + 30, y0 + 260, 2.0, a=a * q, T=0)
        for k in range(5):
            heart(c, x0 + w / 2 - 170 + 34 * k, y0 + 175, 12, a=a * q)
        label(c, "BRAIN, MOUTH, 5 HEARTS", x0 + w / 2 - 120, y0 + 130, 30, a=a * q, col=RED)
        arrow(c, x0 + w / 2 - 120, y0 + 330, x0 + w / 2 - 190, y0 + 280, a=a * q)
        label(c, "THE FRONT", x0 + w / 2 - 80, y0 + 380, 30, a=a * q)
    else:
        q = ease(prog(t, rg["t0"] + 0.2, rg["t0"] + 1.4))
        earthworm(c, x0 + w / 2 + 30, y0 + 230, 2.0, a=a, T=0, cut=q)
        label(c, "FRONT: CAN HEAL", x0 + 190, y0 + 360, 30, a=a * q, col=DGREEN)
        label(c, "BACK: USUALLY DIES", x0 + 480, y0 + 360, 30, a=a * q, col=RED)

# ---------- 4 talking to plants (room)
def _w_talk(c, s):
    t = s.t
    jk = B_(s, "joke")
    bob = dog_bob(s, mouth(s, "bruno"))
    flower_pot(c, BX + 260, GY + 10, 0.9)
    bruno(c, s, BX + (40 if during(s, "joke") else 0), look=(1, 0.3) if during(s, "joke") else (-1, 0),
          pose="present" if during(s, "joke") else None)
    hat_on(c, s, bob, x=BX + (40 if during(s, "joke") else 0))
    kiki(c, s, KX, look=(1, 0))

def talk_overlay(c, s):
    t = s.t
    st, sm = B_(s, "study"), B_(s, "small")
    if not (st["t0"] <= t < sm["t1"] + 4.0): return
    a = win(s, "study", "small", e1=4.0)
    x0, y0, w, h = overlay_box(c, a, "THE TOMATO TEST (2009)", RED)
    q = ease(prog(t, st["t0"] + 0.2, st["t0"] + 0.8))
    for k, (lab, hh) in enumerate((("NO VOICES", 170), ("VOICES", 190))):
        bx = x0 + 200 + 260 * k; base = y0 + 360
        c.move_to(bx, base); c.line_to(bx, base - hh * q); c.set_source_rgba(*DGREEN, a); c.set_line_width(10); c.stroke()
        tomato(c, bx + 30, base - hh * q * 0.7, 22, a=a * q)
        ell(c, bx - 26, base - hh * q * 0.5, 24, 10); c.set_source_rgba(*GREEN, a * q); c.fill()
        label(c, lab, bx, base + 46, 30, a=a * q)
    if t >= sm["t0"]:
        q2 = ease(prog(t, sm["t0"] + 0.2, sm["t0"] + 0.8))
        label(c, "A TINY BIT TALLER?", x0 + w / 2, y0 + 110, 36, a=a * q2, col=RED)
        label(c, "ONE SMALL TEST", x0 + w / 2, y0 + 150, 28, a=a * q2)

# ---------- 5 tomato (kitchen)
def _w_tomato(c, s):
    t = s.t
    pz = B_(s, "pizza")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if during(s, "pizza") else None)
    hat_on(c, s, bob)
    if t >= pz["t0"]:
        q = pop(s, "pizza")
        c.save(); c.translate(BX + 170, GY - 170 + bob); c.scale(q, q)
        c.move_to(0, 0); c.line_to(-60, -110); c.curve_to(-20, -130, 20, -130, 60, -110); c.close_path()
        c.set_source_rgba(0.98, 0.80, 0.45, 1); c.fill_preserve(); c.set_source_rgba(*INK, 1); c.set_line_width(4); c.stroke()
        for (dx, dy) in ((-20, -90), (18, -86), (0, -55)):
            c.arc(dx, dy, 11, 0, 2 * math.pi); c.set_source_rgba(*TOMATO, 1); c.fill()
        c.restore()
    kiki(c, s, KX, look=(1, 0))

def tomato_overlay(c, s):
    t = s.t
    fl, sd, ct = B_(s, "flower"), B_(s, "seeds"), B_(s, "court")
    if not (fl["t0"] <= t < ct["t1"] + 2.0): return
    a = win(s, "flower", "court", e1=2.0)
    x0, y0, w, h = overlay_box(c, a, "WHAT IS A FRUIT?", TOMATO)
    if t < sd["t0"]:
        q = ease(prog(t, fl["t0"] + 0.2, fl["t0"] + 1.6))
        for k in range(5):                                           # a yellow tomato flower turning into a tomato
            c.save(); c.translate(x0 + 200, y0 + 220); c.rotate(k * 2 * math.pi / 5); ell(c, 0, -30, 12, 26)
            c.set_source_rgba(1.0, 0.86, 0.30, a * (1 - q)); c.fill(); c.restore()
        tomato(c, x0 + 200, y0 + 230, 10 + 60 * q, a=a)
        arrow(c, x0 + 320, y0 + 230, x0 + 420, y0 + 230, a=a)
        tomato(c, x0 + 510, y0 + 230, 70, a=a, cut=True)
        label(c, "FLOWER  >  FRUIT WITH SEEDS", x0 + w / 2, y0 + 400, 30, a=a)
    elif t < ct["t0"]:
        q = ease(prog(t, sd["t0"] + 0.2, sd["t0"] + 0.8))
        items = (("CUCUMBER", (0.35, 0.65, 0.30)), ("PEPPER", (0.95, 0.30, 0.25)), ("PUMPKIN", (0.98, 0.60, 0.20)))
        for k, (lab, col) in enumerate(items):
            bx = x0 + 140 + 190 * k
            ell(c, bx, y0 + 230, 60 if k == 2 else 34, 50 if k == 2 else 70 if k == 0 else 48)
            c.set_source_rgba(*col, a * q); c.fill_preserve(); c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
            label(c, lab, bx, y0 + 350, 28, a=a * q)
        label(c, "ALL FRUITS!", x0 + w / 2, y0 + 130, 40, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, ct["t0"] + 0.2, ct["t0"] + 0.8))
        c.set_source_rgba(*WOOD, a * q); c.set_line_width(16); c.set_line_cap(1)
        c.move_to(x0 + 160, y0 + 260); c.line_to(x0 + 260, y0 + 160); c.stroke()             # a judge's gavel
        rrect(c, x0 + 220, y0 + 110, 110, 60, 10); c.set_source_rgba(*WOOD, a * q); c.fill()
        label(c, "1893, USA:", x0 + 460, y0 + 190, 38, a=a * q)
        label(c, "'A VEGETABLE'", x0 + 460, y0 + 250, 38, a=a * q, col=RED)
        label(c, "(for taxes)", x0 + 460, y0 + 300, 28, a=a * q)

# ---------- 6 rose (town)
def _w_rose(c, s):
    t = s.t
    oc = B_(s, "ouch")
    bob = dog_bob(s, mouth(s, "bruno"))
    rose_stem(c, BX + 260, GY + 10, 1.0)
    bruno(c, s, BX, look=(1, 0) if during(s, "ouch") else (-1, 0), pose="point" if during(s, "ouch") else None,
          mood="sad" if during(s, "ouch") else None)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def rose_overlay(c, s):
    t = s.t
    pr, th = B_(s, "prickle"), B_(s, "thorn")
    if not (pr["t0"] <= t < th["t1"] + 3.0): return
    a = win(s, "prickle", "thorn", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "PRICKLE OR THORN?", RED)
    q = ease(prog(t, pr["t0"] + 0.2, pr["t0"] + 0.8))
    # left: a rose stem in cross-section, prickle sitting on the skin
    cx = x0 + 180
    rrect(c, cx - 40, y0 + 90, 80, 300, 30); c.set_source_rgba(*GREEN, a * q); c.fill_preserve(); c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
    c.move_to(cx + 40, y0 + 240); c.line_to(cx + 100, y0 + 220); c.line_to(cx + 40, y0 + 200); c.close_path()
    c.set_source_rgba(0.55, 0.20, 0.18, a * q); c.fill()
    label(c, "ROSE: PRICKLE", cx + 20, y0 + 430, 30, a=a * q, col=RED)
    if t >= th["t0"]:
        q2 = ease(prog(t, th["t0"] + 0.2, th["t0"] + 0.8))
        bx = x0 + 470
        rrect(c, bx - 40, y0 + 90, 80, 300, 30); c.set_source_rgba(0.55, 0.40, 0.25, a * q2); c.fill_preserve(); c.set_source_rgba(*INK, a * q2); c.set_line_width(4); c.stroke()
        c.move_to(bx, y0 + 240); c.line_to(bx + 120, y0 + 180); c.set_source_rgba(0.55, 0.40, 0.25, a * q2); c.set_line_width(14); c.set_line_cap(1); c.stroke()
        c.move_to(bx - 10, y0 + 240); c.line_to(bx + 10, y0 + 240); c.stroke()
        label(c, "HAWTHORN: THORN", bx + 20, y0 + 430, 30, a=a * q2, col=WOOD)
        label(c, "A SHARP BRANCH", bx + 20, y0 + 130, 26, a=a * q2)

# ---------- 7 bamboo (river)
def _w_bamboo(c, s):
    t = s.t
    tm = B_(s, "tummy")
    bob = dog_bob(s, mouth(s, "bruno"))
    grow = ease(prog(t, B_(s, "grow")["t0"], B_(s, "grow")["t0"] + 6.0))
    bamboo(c, BX + 300, GY + 10, 200 + 360 * grow)
    bamboo(c, BX + 360, GY + 10, 160 + 300 * grow, w=28)
    bruno(c, s, BX, look=(-1, 0), pose="present" if during(s, "tummy") else None)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def bamboo_overlay(c, s):
    t = s.t
    gr, hr = B_(s, "grow"), B_(s, "hour")
    if not (gr["t0"] <= t < hr["t1"] + 3.0): return
    a = win(s, "grow", "hour", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "ONE DAY OF BAMBOO", GREEN)
    base = y0 + 390
    q = ease(prog(t, gr["t0"] + 0.3, gr["t0"] + 3.0))
    bamboo(c, x0 + 200, base, 40 + 270 * q, a=a)
    c.move_to(x0 + 290, base); c.line_to(x0 + 290, base - 270); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in range(4):
        yy = base - 90 * k
        c.move_to(x0 + 280, yy); c.line_to(x0 + 300, yy); c.stroke()
    label(c, "ABOUT 90 CM", x0 + 470, base - 260, 40, a=a * q, col=DGREEN)
    label(c, "IN 24 HOURS", x0 + 470, base - 210, 32, a=a * q)
    if t >= hr["t0"]:
        q2 = ease(prog(t, hr["t0"] + 0.2, hr["t0"] + 0.8))
        label(c, "ABOUT 4 CM", x0 + 470, base - 100, 40, a=a * q2, col=GOLD)
        label(c, "EVERY HOUR", x0 + 470, base - 50, 32, a=a * q2)

# ---------- 8 mushroom (tundra)
def _w_mushroom(c, s):
    t = s.t
    pk = B_(s, "poke")
    bob = dog_bob(s, mouth(s, "bruno"))
    for k, (dx, sc_) in enumerate(((240, 0.9), (330, 0.6), (390, 0.8))):
        mushroom(c, BX + dx, GY + 10, sc_)
    bruno(c, s, BX + (50 if during(s, "poke") else 0), look=(1, 0.3) if during(s, "poke") else (-1, 0),
          pose="point" if during(s, "poke") else None)
    hat_on(c, s, bob, x=BX + (50 if during(s, "poke") else 0))
    kiki(c, s, KX, look=(1, 0))

def mushroom_overlay(c, s):
    t = s.t
    kd, fd, cs = B_(s, "kingdom"), B_(s, "food"), B_(s, "cousins")
    if not (kd["t0"] <= t < cs["t1"] + 2.5): return
    a = win(s, "kingdom", "cousins", e1=2.5)
    x0, y0, w, h = overlay_box(c, a, "WHAT IS A MUSHROOM?", PURPLE)
    if t < fd["t0"]:
        q = ease(prog(t, kd["t0"] + 0.2, kd["t0"] + 0.8))
        for k, (lab, col) in enumerate((("PLANTS", GREEN), ("FUNGI", PURPLE), ("ANIMALS", GOLD))):
            bx = x0 + 130 + 200 * k
            c.arc(bx, y0 + 230, 80, 0, 2 * math.pi); c.set_source_rgba(*col, 0.35 * a * q); c.fill_preserve()
            c.set_source_rgba(*col, a * q); c.set_line_width(5); c.stroke()
            label(c, lab, bx, y0 + 360, 30, a=a * q)
        mushroom(c, x0 + 330, y0 + 280, 0.7, a=a * q)
    elif t < cs["t0"]:
        q = ease(prog(t, fd["t0"] + 0.2, fd["t0"] + 0.8))
        c.arc(x0 + 160, y0 + 160, 50, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.25, a * q); c.fill()
        c.move_to(x0 + 110, y0 + 110); c.line_to(x0 + 210, y0 + 210); c.set_source_rgba(*RED, a * q); c.set_line_width(10); c.stroke()
        mushroom(c, x0 + 160, y0 + 380, 0.8, a=a * q)
        label(c, "FEEDS ON", x0 + 450, y0 + 200, 38, a=a * q)
        label(c, "DEAD LEAVES + WOOD", x0 + 450, y0 + 250, 32, a=a * q, col=WOOD)
    else:
        q = ease(prog(t, cs["t0"] + 0.2, cs["t0"] + 0.8))
        for k, (lab, col, xx) in enumerate((("PLANTS", GREEN, 120), ("FUNGI", PURPLE, 400), ("ANIMALS", GOLD, 560))):
            c.arc(x0 + xx, y0 + 260, 50, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
            label(c, lab, x0 + xx, y0 + 350, 28, a=a)
        c.move_to(x0 + 400, y0 + 200); c.curve_to(x0 + 440, y0 + 150, x0 + 520, y0 + 150, x0 + 560, y0 + 200)
        c.set_source_rgba(*RED, a * q); c.set_line_width(6); c.stroke()
        label(c, "CLOSE COUSINS", x0 + 480, y0 + 135, 32, a=a * q, col=RED)

# ---------- 9 night flowers (dusk)
def _w_night(c, s):
    t = s.t; T = s.T
    yw, op = B_(s, "yawn"), B_(s, "open")
    bob = dog_bob(s, mouth(s, "bruno"))
    moonflower(c, BX + 300, GY + 10, 0.9, opn=ease(prog(t, op["t0"], op["t0"] + 3.0)))
    if t >= B_(s, "moth")["t0"]:
        moth(c, BX + 300 + 60 * math.sin(T * 1.3), GY - 300 + 30 * math.cos(T * 1.7), 1.0, T=T)
    bruno(c, s, BX, look=(-1, 0), mood="sad" if during(s, "yawn") else None)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def night_overlay(c, s):
    t = s.t; T = s.T
    op, mt = B_(s, "open"), B_(s, "moth")
    if not (op["t0"] <= t < mt["t1"] + 2.5): return
    a = win(s, "open", "moth", e1=2.5)
    x0, y0, w, h = overlay_box(c, a, "FLOWERS OF THE NIGHT", PURPLE)
    c.save(); rrect(c, x0 + 20, y0 + 60, w - 40, h - 80, 20); c.clip()
    c.rectangle(x0, y0, w, h); c.set_source_rgba(0.12, 0.14, 0.30, a); c.fill(); c.restore()
    c.arc(x0 + w - 100, y0 + 130, 28, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.95, 0.85, a); c.fill()
    q = ease(prog(t, op["t0"] + 0.3, op["t0"] + 2.0))
    moonflower(c, x0 + 200, y0 + 420, 0.9, a=a, opn=q)
    label(c, "MOONFLOWER", x0 + 200, y0 + 110, 30, a=a, col=(1, 1, 1))
    if t >= mt["t0"]:
        q2 = ease(prog(t, mt["t0"] + 0.2, mt["t0"] + 0.8))
        moth(c, x0 + 430 + 30 * math.sin(T * 2), y0 + 230, 1.6, a=a * q2, T=T)
        label(c, "MOTHS + BATS", x0 + 450, y0 + 360, 34, a=a * q2, col=GOLD)

# ---------- outro (day)
def _w_outro(c, s):
    t = s.t
    sp, ch = B_(s, "sprout"), B_(s, "cheer")
    bob = dog_bob(s, mouth(s, "bruno"))
    flower_pot(c, BX + 260, GY + 10, 0.9, sprout=ease(prog(t, sp["t0"], sp["t0"] + 1.2)) if t >= sp["t0"] else 0.0)
    bruno(c, s, BX, look=(1, 0.2) if t >= sp["t0"] else (-1, 0), pose="both_up" if t >= sp["t0"] else None,
          jump=bounce(s, "sprout", 50, 0.5) + bounce(s, "cheer", 40, 0.5))
    hat_on(c, s, bob + bounce(s, "sprout", 50, 0.5) + bounce(s, "cheer", 40, 0.5))
    if t >= ch["t0"]:
        watering_can(c, BX + 160, GY - 180 + bob, 0.7, a=pop(s, "cheer"), tilt=0.5)
    kiki(c, s, KX, look=(1, 0), pose="both_up" if t >= sp["t0"] + 0.6 else None)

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

WORLD = {"intro": w_intro, "grass": simple_world(_w_grass), "sunflower": simple_world(_w_sunflower),
         "worm": simple_world(_w_worm), "talk": simple_world(_w_talk), "tomato": simple_world(_w_tomato),
         "rose": simple_world(_w_rose), "bamboo": simple_world(_w_bamboo), "mushroom": simple_world(_w_mushroom),
         "night": simple_world(_w_night), "outro": simple_world(_w_outro)}

def garden_overlays(c, s):
    f = {"grass": grass_overlay, "sunflower": sunflower_overlay, "worm": worm_overlay, "talk": talk_overlay,
         "tomato": tomato_overlay, "rose": rose_overlay, "bamboo": bamboo_overlay, "mushroom": mushroom_overlay,
         "night": night_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno peeking over a fence at a much greener lawn: GREENER?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "meadow", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1150
    grass_tufts(c, bx - 300, bx + 230, GY + 14, h=30, col=(0.62, 0.62, 0.30), dense=0.4)
    grass_tufts(c, bx + 330, bx + 900, GY + 14, h=70, col=(0.20, 0.80, 0.30), dense=2.0)
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="excited", look=(1, -0.1), pose="point")
    straw_hat(c, bx + 2, GY - 330, 0.8)
    fence(c, bx + 230, bx + 340, GY + 14, h=180)
    c.restore()
    E.paint_layer(c, "meadow", "front", camx, zoom)
    big_text(c, "REALLY", 460, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "GREENER?!", 500, 470, 170, fill=(0.45, 0.90, 0.45), sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 GARDEN SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("GREENER GRASS?", "grass"), ("SUNFLOWERS?", "sunflower"), ("TWO WORMS?", "worm"),
             ("TOMATO: A FRUIT?", "tomato"), ("MUSHROOM: A PLANT?", "mushroom"), ("NIGHT FLOWERS?", "night")]
E.MONTAGE_ART = montage_garden
E.TITLE_SUB = "Garden sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = garden_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "pot", "can", "montage", "title", "card", "guess", "peek", "down", "far", "stamp", "idiom",
             "neck", "track", "night", "east", "wormhi", "parts", "regrow", "joke", "study", "small", "pizza",
             "flower", "seeds", "court", "follow", "ouch", "prickle", "thorn", "tummy", "grow", "hour", "poke",
             "kingdom", "food", "cousins", "yawn", "open", "moth", "board_fill", "sprout", "cheer", "end")
E.TEXTS = dict(
    title="Is the Grass Really Greener on the Other Side? Garden Sayings Put to the Test 🌷",
    hook=("Is the grass really greener on the other side? Do sunflowers follow the Sun? Is a tomato a fruit? Kiki and "
          "Bruno put nine garden sayings to the test, while Bruno waits for his one seed to sprout. Guess along and "
          "keep score: how many will you get right?"),
    facts=("Every fact is checked: why distant grass looks greener (viewing angle), how young sunflowers track the Sun "
           "and why open flowers face east (Atamian et al., Science, 2016), what happens to a cut earthworm (Natural "
           "History Museum), the 2009 Royal Horticultural Society voice trial, fruits in botany and the 1893 US Supreme "
           "Court tomato case, rose prickles and real thorns, bamboo growing up to about 90 cm a day (Guinness World "
           "Records), why mushrooms are fungi and not plants, and flowers that open at night."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #spring",
    tags=["idiom zoo", "garden sayings", "idioms", "english idioms", "learn english", "grass is always greener",
          "sunflowers", "earthworms", "talking to plants", "is a tomato a fruit", "rose thorns", "bamboo",
          "mushrooms", "late bloomer", "spring", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
