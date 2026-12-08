# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #7 - "Is the 5-Second Rule Real? Kitchen Sayings Put to the Test" (1920x1080, 30 fps).
Same engine and look as films #1-#6 (film_animal_sayings.py); this file supplies the script, a new Blender set
("kitchen": window over the sink, teal cabinets, stove + pot, mint fridge, shelves with jars, a chequered floor, sets.py),
the scenes, props and texts.

Nine things people say in the kitchen, each checked against the research:
 1 The five-second rule                                   MYTH   Rutgers (Miranda & Schaffner, Applied and Environmental
   Microbiology, 2016): 4 surfaces (steel, tile, wood, carpet) x 4 foods (watermelon, bread, buttered bread, gummy candy)
   x 4 times (<1, 5, 30, 300 s). Bacteria can transfer in under 1 s; longer contact = more; watermelon picked up the most,
   gummy candy the least.
 2 Cutting onions makes you cry                           TRUE   cutting breaks cells; alliinase + lachrymatory-factor
   synthase make syn-propanethial-S-oxide, a gas that irritates the eye; tears flush it. Chilling / a sharp knife = less.
 3 A watched pot never boils                              MYTH   (literally) water boils at about 100 C at sea level
   whatever you do; watching the clock makes waiting feel longer.
 4 Salt makes water boil faster                           MYTH   salt RAISES the boiling point (a tablespoon in 4 L:
   less than 0.1 C); the fizz when salt goes in = bubbles nucleating on the grains.
 5 Honey never goes bad                                   MOSTLY TRUE   very low water + acidic + glucose oxidase ->
   hydrogen peroxide; pots of honey found in ancient Egyptian tombs, thousands of years old, still preserved; crystallised
   honey is not spoiled (warm it); if water gets in it can ferment.
 6 One bad apple spoils the bunch                         TRUE   ripening/rotting fruit gives off ethylene, which speeds
   the ripening of fruit nearby; mould spreads by contact. Banana + hard avocado in a paper bag ripens it faster.
 7 Spinach makes you super strong                         MYTH   nutritious, but no instant muscles; its iron is poorly
   absorbed (oxalate, non-haem iron).
 8 Milk cools spicy food better than water                TRUE   capsaicin does not dissolve in water; casein (and fat)
   in milk carry it away (Penn State sensory study, Physiology & Behavior 2019). Yogurt works too.
 9 Bread crusts give you curly hair                       MYTH   curl comes from the follicle's shape (round -> straight,
   flat/curved -> curly), mostly genetic.
Score: 3 true, 1 mostly true, 5 myths.

  python film_kitchen_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                        # shared props (wires itself in; overridden below)
import film_weather_sayings as W2                     # sfx chain + thermometer (wires itself in; overridden below)
import film_phrase_origins as PO                      # question mark / red x (wires itself in; overridden below)
import film_nursery_rhymes as NR                      # plate chain (wires itself in; overridden below)
import film_world_sayings as WS                       # card_panel, clock, speech, stars (wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth,
                                 kiki, bruno, burst, dust, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, INK, fill_stroke)
from film_body_sayings import ell, label, arrow
from film_world_sayings import card_panel, text, clock_face, speech, stars_over, IZ_star, grouped, PX, PY, PW, PH

SLUG = "IdiomZoo_Kitchen_Sayings_Put_to_the_Test"

SEGMENTS = [
    dict(key="intro", set="kitchen", music="Monkeys_Spinning_Monkeys", chapter="Is it true?", beats=[
        A("open", 0.4),
        B("Oops! My cookie! Five-second rule! One, two...", "panic", act="drop", pad=0.0),
        A("grab", 1.4),
        B("Phew. Got it in time. Totally germ-free.", "happy", act="phew", pad=0.2),
        K("Bruno. Do you really think germs wait five seconds before they jump on?", "sly", pad=0.1),
        B("Of course! It's a rule. Everybody knows it.", "excited", act="explain", pad=0.2),
        K("Today, we're putting nine famous kitchen sayings to the test.", "wise", act="travel", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="fivesec", set="kitchen", music="Investigations", n=1, chapter="1. The five-second rule",
         saying="DROPPED FOOD IS SAFE IF YOU GRAB IT WITHIN 5 SECONDS", board="The five-second rule", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. The five-second rule. If you drop food and pick it up within five seconds, it's safe to eat. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Watch this. I'll drop a slice of watermelon, and grab it super fast.", "excited", act="drop2", pad=0.0),
        A("race", 2.4),
        B("One second! A new record!", "happy", act="record", pad=0.2),
        K("Let's take a closer look, Bruno.", "sly", act="zoom", pad=0.4),
        K("Scientists in America tested this. They dropped different foods on different floors, and counted the germs.",
          "wise", act="lab", chip="SCIENTISTS TESTED IT"),
        K("Germs jumped on in less than one second. And the longer the food sat there, the more germs it picked up.",
          "wise", act="timer", chip="GERMS JUMP ON IN UNDER 1 SECOND"),
        K("Wet foods, like watermelon, picked up the most. Gummy sweets picked up the least.", "happy", act="foods",
          chip="WET FOOD PICKS UP THE MOST"),
        B("So my watermelon was a germ magnet?", "shock", act="magnet", pad=0.2),
        K("I'm afraid so. There's no magic five seconds. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, when food hits the floor, germs get on right away.", "wise", act="idiom",
          idiom=("the five-second rule", "germs can jump on in under a second", "REMEMBER")),
        A("out", 0.9),
    ]),
    dict(key="onion", set="kitchen", music="Carefree", n=2, chapter="2. Onions make you cry",
         saying="CUTTING ONIONS MAKES YOU CRY", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. Cutting onions makes you cry. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I'm a tough dog. No onion can make me cry.", "happy", act="tough", pad=0.0),
        A("chop", 2.8),
        B("Why is my face leaking?", "panic", act="leak", pad=0.2),
        K("When you cut an onion, you break open its tiny cells. Chemicals inside mix together and make a stinging gas.",
          "wise", act="cells", chip="CUT CELLS MAKE A STINGING GAS"),
        K("The gas floats up into your eyes, and your eyes make tears to wash it away.", "wise", act="tears",
          chip="TEARS WASH IT AWAY"),
        K("Here's a tip. Chill the onion in the fridge first, and use a sharp knife. You'll cry less.", "happy", act="tip",
          chip="TIP: CHILL IT, USE A SHARP KNIFE"),
        K("Scientists have even bred special onions that hardly make you cry at all.", "sly", act="tearless",
          chip="TEARLESS ONIONS EXIST"),
        B("So I'm not sad. My eyes are just washing themselves!", "happy", act="wash", pad=0.2),
        K("Exactly. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="pot", set="kitchen", music="Sneaky_Snitch", n=3, chapter="3. A watched pot never boils",
         saying="A WATCHED POT NEVER BOILS", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number three. A watched pot never boils. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Watch. As long as I keep my eyes on this pot, it will never boil.", "excited", act="stare", pad=0.0),
        A("wait", 3.0),
        B("See? It's been ages, and nothing. I told you, Kiki.", "happy", act="told", pad=0.1),
        K("Bruno. You looked away.", "sly", act="behind", pad=0.3),
        B("It waited until I stopped watching! Sneaky pot!", "panic", act="sneaky", pad=0.2),
        K("The pot boils either way. Water boils when it gets hot enough, about one hundred degrees Celsius, whether anyone is watching or not.",
          "wise", act="boil", chip="WATER BOILS AT ABOUT 100 °C"),
        K("Fun fact: high up on a mountain, water boils at a lower temperature, so pasta takes longer to cook.", "happy",
          act="mountain", chip="HIGH UP, WATER BOILS COOLER"),
        K("But waiting makes time feel slower. When you keep checking the clock, a few minutes can feel like forever.",
          "wise", act="slow", chip="WAITING MAKES TIME FEEL SLOWER"),
        B("So the pot wasn't slow. I was just bored!", "happy", act="bored", pad=0.2),
        K("Exactly. Watched or not, it boils. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, a watched pot never boils means: when you wait for something, it seems to take forever.", "wise", act="idiom",
          idiom=("a watched pot never boils", "when you wait for something, it seems to take forever")),
        A("out", 0.9),
    ]),
    dict(key="salt", set="kitchen", music="Wallpaper", n=4, chapter="4. Salt makes water boil faster",
         saying="ADDING SALT MAKES WATER BOIL FASTER", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. Adding salt makes water boil faster. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Time for turbo mode. Lots and lots of salt!", "excited", act="turbo", pad=0.0),
        A("pour", 2.4),
        B("Look at it bubble! Salt really works!", "excited", act="works", pad=0.2),
        K("Those bubbles aren't boiling. The salt grains give the hot water lots of tiny spots where bubbles can start.",
          "wise", act="grains", chip="BUBBLES START ON THE GRAINS"),
        K("And salt actually makes water boil at a slightly higher temperature, not a lower one.", "wise", act="higher",
          chip="SALT RAISES THE BOILING POINT"),
        K("But a spoonful in a big pot changes it by less than one degree. Cooks add salt for flavour, not for speed.", "happy",
          act="flavour", chip="SALT IS FOR FLAVOUR"),
        B("So my turbo salt just made really salty water?", "sad", act="salty", pad=0.2),
        K("Really, really salty. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="honey", set="kitchen", music="Life_of_Riley", n=5, chapter="5. Honey never goes bad",
         saying="HONEY NEVER GOES BAD", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Honey never goes bad. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! This jar is from last year, and look, it's gone all hard and crunchy. Into the bin!", "happy", act="find",
          pad=0.0),
        K("Wait! It's not spoiled. It's crystallised. Stand the jar in warm water, and it turns runny again.", "wise",
          act="warm", chip="CRUNCHY HONEY ISN'T SPOILED"),
        B("Ooh, it's all golden again!", "excited", act="golden", pad=0.2),
        K("Honey has very little water in it, and it's a bit acidic. Germs that land in it dry out, and can't grow.",
          "wise", act="dry", chip="TOO DRY FOR GERMS"),
        K("Bees even add an enzyme that makes a tiny bit of hydrogen peroxide, a germ fighter.", "wise", act="bees",
          chip="BEES ADD A GERM FIGHTER"),
        K("Archaeologists have found pots of honey in ancient Egyptian tombs, thousands of years old, and still preserved.",
          "happy", act="tomb", chip="THOUSANDS OF YEARS OLD"),
        B("So honey is basically a time machine!", "excited", act="machine", pad=0.2),
        K("Just keep the lid on. If water gets in, honey can ferment and go off.", "wise", act="lid", chip="KEEP THE LID ON"),
        K("So it keeps for ages, as long as it stays sealed. Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="apple", set="meadow", music="Quirky_Dog", n=6, chapter="6. One bad apple spoils the bunch",
         saying="ONE BAD APPLE SPOILS THE BUNCH", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number six. One bad apple spoils the bunch. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It's just one bad apple. The others are fine. I'll check on them next week.", "happy", act="keep", pad=0.0),
        A("days", 3.0),
        B("Kiki! The bad apple turned them all bad!", "panic", act="allbad", pad=0.2),
        K("Ripe and rotting fruit gives off a gas called ethylene. It tells the fruit around it to ripen faster, and then go soft.",
          "wise", act="gas", chip="RIPE FRUIT GIVES OFF ETHYLENE"),
        K("And mould from a rotten apple can spread to the apples touching it.", "wise", act="mould", chip="MOULD SPREADS TOO"),
        K("You can try it! Put a hard avocado in a paper bag with a banana. The banana's gas helps it ripen faster.", "happy",
          act="tryit", chip="TRY IT: AVOCADO + BANANA IN A BAG"),
        B("So, take the bad apple out, and fast!", "happy", act="takeout", pad=0.3),
        K("Exactly. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("That's why, when one person causes trouble for a whole group, we say one bad apple spoils the bunch.", "wise",
          act="idiom", idiom=("one bad apple spoils the bunch", "one troublemaker can spoil things for everyone")),
        A("out", 0.9),
    ]),
    dict(key="spinach", set="day", music="Fluffing_a_Duck", n=7, chapter="7. Spinach makes you super strong",
         saying="SPINACH MAKES YOU SUPER STRONG", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number seven. Spinach makes you super strong. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! One bowl of spinach, and I'll be the strongest dog in the world!", "excited", act="bowl", pad=0.0),
        A("lift", 3.4),
        B("Is it broken? Where are my big muscles?", "shock", act="where", pad=0.2),
        K("Spinach is really good for you. It's full of vitamins and minerals.", "wise", act="vits", chip="FULL OF VITAMINS"),
        K("But no food gives you instant muscles. Muscles grow slowly, from exercise, good food, and rest.", "wise",
          act="slowly", chip="MUSCLES GROW SLOWLY"),
        K("And spinach isn't an iron superfood either. It has some iron, but your body only takes in a little of it.",
          "sly", act="iron", chip="ITS IRON IS HARD TO ABSORB"),
        K("Tip: your body takes in more of it if you eat spinach with something rich in vitamin C, like orange or red pepper.",
          "happy", act="vitc", chip="TIP: ADD VITAMIN C"),
        B("So I'll eat my spinach, and then go and play!", "happy", act="play", pad=0.2),
        K("Exactly. Good for you, but no instant muscles. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="milk", set="kitchen", music="Investigations", n=8, chapter="8. Milk beats water for spicy food",
         saying="MILK COOLS SPICY FOOD BETTER THAN WATER", board="Milk cools spicy food best", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. Milk cools down spicy food better than water. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Water puts out fires. And this tiny pepper can't be that hot anyway.", "happy", act="pepper", pad=0.0),
        A("fire", 2.8),
        B("Water made it worse! Hot! Hot! Hot!", "panic", act="worse", pad=0.0),
        A("milk", 1.8),
        K("The heat comes from a chemical in chilli peppers called capsaicin. It doesn't mix with water, so water just spreads it around.",
          "wise", act="caps", chip="CAPSAICIN DOESN'T MIX WITH WATER"),
        K("Milk has a protein called casein. It grabs the capsaicin, and washes it away.", "wise", act="casein",
          chip="CASEIN GRABS IT"),
        K("Yogurt works too. That's why lots of spicy dishes come with a cool yogurt sauce.", "happy", act="yogurt",
          chip="YOGURT WORKS TOO"),
        B("Milk, my hero!", "happy", act="hero", pad=0.3),
        K("Milk beats water. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="crusts", set="kitchen", music="Carefree", n=9, chapter="9. Crusts give you curly hair",
         saying="EATING BREAD CRUSTS GIVES YOU CURLY HAIR", board="Crusts give you curly hair", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number nine. Eating your bread crusts gives you curly hair. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'll eat all these crusts, and get the curliest fur in town!", "excited", act="munch", pad=0.0),
        A("mirror", 3.0),
        B("Nothing! Not one single curl.", "sad", act="nocurl", pad=0.2),
        K("Whether hair is straight or curly depends on the tiny tubes it grows out of, called follicles.", "wise",
          act="follicle", chip="HAIR GROWS FROM FOLLICLES"),
        K("Round follicles grow straight hair. Flatter, curved follicles grow curly hair. And that shape mostly comes from your genes, not your sandwich.",
          "wise", act="shape", chip="FOLLICLE SHAPE MAKES CURLS"),
        K("Grown-ups probably said it to get kids to eat their crusts. They're still good bread, though!", "happy",
          act="trick", chip="A TRICK TO EAT YOUR CRUSTS"),
        B("Then I'll eat them anyway. They're crunchy!", "happy", act="crunchy", pad=0.2),
        K("Crusts won't curl your hair. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="outro", set="kitchen", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, one mostly true, and five myths. Which one surprised you most? And what kitchen saying does your family swear by? Tell us in the comments, and we might test it next time!",
          "happy", act="cta", pad=0.3),
        B("I got them all right! Time for a victory cookie.", "excited", act="last", pad=0.0),
        A("drop_end", 1.6),
        B("Five-second rule! No, wait. Germs are fast. I'll get a fresh one.", "shock", act="fresh", pad=0.3),
        A("end", 3.8),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("swish", 0.1, None)], "drop": [("plop", 0.5, None), ("pop", 0.75, 0.2), ("pop", 0.95, 0.2), ("pop", 1.15, 0.2)],
    "grab": [("whoosh", 0.05, 0.5), ("chomp", 0.6, None), ("swish", 0.9, None)], "phew": [("ding", 0.3, None)],
    "explain": [("pop", 0.2, 0.3)], "travel": [("whoosh", 0.4, 0.6)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "drop2": [("pop", 0.3, 0.2)],
    "race": [("plop", 0.35, None)] + [("pop", 0.42 + 0.06 * i, 0.15) for i in range(6)] + [("whoosh", 0.5, 0.5), ("swish", 1.3, None)],
    "record": [("ding", 0.2, None)], "zoom": [("swish", 0.1, None)], "lab": [("pop", 0.4, 0.3)],
    "timer": [("tick2", 0.3 + 0.5 * i, None) for i in range(4)], "foods": [("pop", 0.4, 0.3), ("pop", 1.6, 0.3)],
    "magnet": [("boing", 0.3, 0.4)],
    "tough": [("swish", 0.5, None)], "chop": [("crunch", 0.12 + 0.28 * i, None) for i in range(5)] + [("boing", 1.6, 0.5),
                                                                                                    ("splash", 2.1, None)],
    "leak": [("splash", 0.2, None)], "cells": [("pop", 0.4, 0.3)], "tears": [("plop", 1.0, None)], "tip": [("sparkle", 0.4, None)], "tearless": [("sparkle", 0.6, None)],
    "wash": [("sparkle", 0.3, None)],
    "stare": [("pop", 0.3, 0.2)], "wait": [("crickets", 0.1, 2.8)] + [("tick2", 0.25 * i, None) for i in range(11)],
    "told": [("tick2", 1.0, None), ("tick2", 1.4, None)], "behind": [("boing", 0.3, 0.5), ("fizz", 0.4, 1.4)],
    "sneaky": [("fizz", 0.1, 1.2)], "boil": [("pop", 0.4, 0.3)], "mountain": [("whoosh", 0.3, 0.5)], "slow": [("tick2", 0.4 + 0.9 * i, None) for i in range(3)],
    "bored": [("pop", 0.3, 0.2)],
    "turbo": [("pop", 0.4, 0.2)], "pour": [("rustle", 0.2, 0.9), ("fizz", 0.9, 1.4), ("boing", 1.2, 0.4)],
    "works": [("fizz", 0.1, 0.9)], "grains": [("pop", 0.4, 0.3)], "higher": [("pop", 0.4, 0.3)], "flavour": [("pop", 0.4, 0.3)],
    "salty": [("boing", 0.4, 0.4)],
    "find": [("pop", 0.3, 0.2), ("swish", 3.6, None)], "warm": [("splash", 0.9, None), ("sparkle", 3.2, None)],
    "golden": [("sparkle", 0.1, None)], "dry": [("pop", 0.4, 0.3)], "bees": [("flutter", 0.3, 1.2)],
    "tomb": [("whoosh", 0.3, 0.6)], "machine": [("sparkle", 0.2, None)], "lid": [("pop", 0.4, 0.3)],
    "keep": [("pop", 0.4, 0.2)], "days": [("whoosh", 0.1, 0.4)] + [("tick2", 0.4 + 0.42 * i, None) for i in range(6)] + [("dundun", 2.4, None)],
    "allbad": [("boing", 0.2, 0.4)], "gas": [("pop", 0.4, 0.3)], "mould": [("pop", 0.4, 0.3)], "tryit": [("rustle", 0.4, None)],
    "takeout": [("swish", 0.5, None), ("bump", 1.3, None)],
    "bowl": [("pop", 0.3, 0.2)], "lift": [("crunch", 0.2 + 0.25 * i, None) for i in range(3)] + [("pop", 1.0, 0.3),
             ("snort", 2.0, 0.8), ("bump", 2.95, None), ("boing", 3.0, 0.4)],
    "where": [("pop", 0.3, 0.2)], "vits": [("sparkle", 0.4, None)], "slowly": [("tick2", 0.4 + 0.6 * i, None) for i in range(4)],
    "iron": [("pop", 0.4, 0.3)], "vitc": [("pop", 0.4, 0.3), ("pop", 2.2, 0.3)], "play": [("boing", 0.4, 0.4)],
    "pepper": [("pop", 0.3, 0.2)], "fire": [("crunch", 0.15, None), ("zap", 0.7, None), ("whoosh", 1.0, 0.6), ("gulp", 1.6, None),
                                            ("gulp", 1.8, None), ("whoosh", 2.1, 0.7)],
    "worse": [("whoosh", 0.2, 0.6)], "milk": [("swish", 0.1, None), ("gulp", 0.7, None), ("gulp", 0.95, None), ("splash", 1.25, None),
                                             ("ding", 1.5, None)],
    "caps": [("pop", 0.4, 0.3)], "casein": [("chomp", 1.0, None), ("chomp", 1.8, None)], "yogurt": [("pop", 0.4, 0.3)],
    "hero": [("sparkle", 0.2, None)],
    "munch": [("crunch", 2.2, None), ("crunch", 2.6, None)], "mirror": [("crunch", 0.2, None), ("crunch", 0.5, None),
                                                                      ("swish", 0.9, None), ("boing", 1.5, 0.4), ("boing", 2.2, 0.6)],
    "nocurl": [("pop", 0.2, 0.2)], "follicle": [("pop", 0.4, 0.3)], "shape": [("pop", 0.4, 0.3), ("pop", 3.0, 0.3)],
    "trick": [("pop", 0.4, 0.3)], "crunchy": [("crunch", 1.0, None), ("crunch", 1.3, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "drop_end": [("plop", 0.35, None), ("pop", 0.6, 0.2), ("pop", 0.8, 0.2), ("pop", 1.0, 0.2)], "end": [("ding", 0.2, None)],
}
sfx = W2.sfx

# ================================================================== props
RED = (0.88, 0.20, 0.16)
LEAF = (0.30, 0.62, 0.26)
GOLD = (1.0, 0.86, 0.30)
HONEY = (0.98, 0.68, 0.14)
CAB, CAB_HI, WOODTOP = (0.30, 0.58, 0.68), (0.40, 0.68, 0.78), (0.82, 0.60, 0.38)
POTRED, POTRED_D = (0.86, 0.26, 0.22), (0.66, 0.16, 0.14)
GERM_COLS = [(0.46, 0.80, 0.32), (0.66, 0.46, 0.86), (0.32, 0.66, 0.90), (0.98, 0.62, 0.28)]
ISX, ISW, ISH = 1450, 400, 200           # the kitchen island (cast depth): centre x, width, height
TOP = GY - ISH                           # its worktop
BK = 1100                                # Bruno's spot next to the island
FLY = GY + 40                            # floor spot in front of the island (closer to camera)
ARM = {"present": (188, -130), "up": (152, -206), "both_up": (162, -210), "point": (176, -162), "wave": (168, -222),
       "rest": (118, -98)}

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]
def t_of(s, act): return B_(s, act)["t0"]
def P(s, act, a=0.0, b=1.0):
    t0 = t_of(s, act); return prog(s.t, t0 + a, t0 + b)
def after(s, act, a=0.0): return s.t >= t_of(s, act) + a

def bob(s): return 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * mouth(s, "bruno")

def paw(s, x, pose="present", side=1, jump=0.0):
    """Screen position of Bruno's paw (right side by default) for a given arm pose."""
    dx, dy = ARM[pose]
    wig = 6 * math.sin(s.T * 6 + 92 * side) if pose in ("up", "both_up", "wave") else 0
    return x + side * dx, GY + jump + dy + wig + bob(s)

def mouth_pt(s, x, jump=0.0): return x, GY + jump - 176 + bob(s)

def island(c, x=ISX):
    x0 = x - ISW / 2
    E.LT.shadow(c, x, GY + 2, ISW * 0.62, 20)
    rrect(c, x0, TOP + 18, ISW, ISH - 18, 10); fill_stroke(c, CAB, lw=6)
    for k in range(2):
        rrect(c, x0 + 20 + k * (ISW / 2 - 4), TOP + 42, ISW / 2 - 36, ISH - 62, 8); fill_stroke(c, CAB_HI, lw=4)
        c.arc(x0 + ISW / 2 + (-26 if k == 0 else 26), TOP + 100, 7, 0, 2 * math.pi); fill_stroke(c, GOLD, lw=3)
    rrect(c, x0 - 16, TOP, ISW + 32, 28, 8); fill_stroke(c, WOODTOP, lw=6)

def hob(c, x):
    ell(c, x, TOP + 4, 84, 13); fill_stroke(c, (0.20, 0.20, 0.24), lw=4)
    ell(c, x, TOP + 3, 60, 8); c.set_source_rgba(0.86, 0.30, 0.22, 0.7); c.set_line_width(4); c.stroke()

def germ(c, x, y, r=18, k=0, T=0.0, a=1.0, wave=False, sad=False):
    if r <= 0.5 or a <= 0.01: return
    col = GERM_COLS[k % 4]
    c.save(); c.translate(x, y)
    for i in range(8):                                                    # wriggling cilia
        ang = i * math.pi / 4 + 0.25 * math.sin(T * 7 + i + k)
        c.move_to(r * 0.9 * math.cos(ang), r * 0.85 * math.sin(ang)); c.line_to(r * 1.38 * math.cos(ang), r * 1.3 * math.sin(ang))
    c.set_source_rgba(*INK, a); c.set_line_width(max(2, r / 7)); c.set_line_cap(1); c.stroke()
    for i in range(13):
        ang = 2 * math.pi * i / 12
        rr = r * (1 + 0.08 * math.sin(3 * ang + T * 5 + k))
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(ang), rr * 0.92 * math.sin(ang))
    c.close_path(); fill_stroke(c, col, lw=max(2, r / 6), alpha=a)
    for sgn in (-1, 1):
        c.arc(sgn * r * 0.33, -r * 0.2, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(sgn * r * 0.33 + r * 0.06, -r * 0.17, r * 0.12, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.new_path()
    if sad: c.arc_negative(0, r * 0.62, r * 0.3, -0.5, -math.pi + 0.5)
    else: c.arc(0, r * 0.14, r * 0.34, 0.3, math.pi - 0.3)
    c.set_source_rgba(*INK, a); c.set_line_width(max(2, r / 8)); c.stroke()
    if wave:
        hy = -r * 0.9 + r * 0.35 * math.sin(T * 11 + k)
        c.move_to(r * 0.85, -r * 0.1); c.line_to(r * 1.55, hy); c.set_source_rgba(*INK, a); c.set_line_width(max(2, r / 6)); c.stroke()
        c.arc(r * 1.6, hy, r * 0.2, 0, 2 * math.pi); fill_stroke(c, col, lw=max(1.5, r / 10), alpha=a)
    c.restore()

def germs_on(c, s, pts, t0, r=15, rate=0.08, src=None, wave_k=-1):
    """Germs leap onto target points pts[i] one after another from t0; src = where they jump from (else pop in)."""
    for i, (px, py) in enumerate(pts):
        q = prog(s.t, t0 + rate * i, t0 + rate * i + 0.32)
        if q <= 0: continue
        if src is None:
            germ(c, px, py, r * back(q), k=i, T=s.T + i, wave=(i == wave_k))
        else:
            sx, sy = src[i % len(src)]
            x = lerp(sx, px, q); y = lerp(sy, py, q) - 90 * math.sin(math.pi * q)
            germ(c, x, y, r, k=i, T=s.T + i, wave=(i == wave_k and q >= 1))

def cookie(c, x, y, r=30, a=1.0, rot=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, (0.88, 0.64, 0.34), lw=max(3, r / 8), alpha=a)
    R = random.Random(5)
    for i in range(6):
        ang = R.uniform(0, 2 * math.pi); rr = r * R.uniform(0.15, 0.65)
        ell(c, rr * math.cos(ang), rr * math.sin(ang), r * 0.14, r * 0.11); c.set_source_rgba(0.36, 0.20, 0.12, a); c.fill()
    c.restore()

def cookie_plate(c, x, y, n=4):
    ell(c, x, y - 6, 80, 16); fill_stroke(c, (0.96, 0.97, 1.0), lw=5)
    for i in range(n):
        cookie(c, x - 40 + 26 * i, y - 18 - 6 * (i % 2), 26, rot=i)

def melon(c, x, y, s=1.0, rot=0.0, a=1.0):
    """Watermelon slice, tip up, rind at the bottom; (x, y) = middle of the rind."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, -100); c.arc(0, -100, 100, math.pi / 2 - 0.62, math.pi / 2 + 0.62); c.close_path()
    fill_stroke(c, (0.30, 0.62, 0.28), lw=5, alpha=a)
    c.move_to(0, -100); c.arc(0, -100, 86, math.pi / 2 - 0.60, math.pi / 2 + 0.60); c.close_path()
    c.set_source_rgba(0.96, 0.34, 0.38, a); c.fill()
    for (sx, sy) in ((-18, -30), (14, -34), (0, -56), (-26, -12), (26, -14)):
        ell(c, sx, sy, 4, 7); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def gummy(c, x, y, s=1.0, col=(0.95, 0.30, 0.36), a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for (ex, ey) in ((-20, -60), (20, -60)): c.arc(ex, ey, 12, 0, 2 * math.pi); fill_stroke(c, col, lw=4, alpha=a)
    c.arc(0, -42, 24, 0, 2 * math.pi); fill_stroke(c, col, lw=4, alpha=a)
    ell(c, 0, 0, 30, 34); fill_stroke(c, col, lw=4, alpha=a)
    for sgn in (-1, 1):
        c.arc(sgn * 30, -6, 10, 0, 2 * math.pi); fill_stroke(c, col, lw=3, alpha=a)
        c.arc(sgn * 18, 30, 11, 0, 2 * math.pi); fill_stroke(c, col, lw=3, alpha=a)
    c.restore()

def bread_slice(c, x, y, s=1.0, butter=False, crust_only=False, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def path(k):
        c.move_to(-48 * k, 40 * k); c.line_to(-48 * k, -20 * k); c.curve_to(-70 * k, -70 * k, 70 * k, -70 * k, 48 * k, -20 * k)
        c.line_to(48 * k, 40 * k); c.close_path()
    path(1.0); fill_stroke(c, (0.74, 0.46, 0.22), lw=5, alpha=a)
    if not crust_only:
        path(0.82); c.set_source_rgba(0.99, 0.90, 0.66, a); c.fill()
        if butter: rrect(c, -22, -16, 44, 26, 6); c.set_source_rgba(1.0, 0.92, 0.45, a); c.fill()
    else:
        path(0.82); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.restore()

def stopwatch(c, x, y, r, secs, a=1.0, lab=None):
    if a <= 0: return
    rrect(c, x - 14, y - r - 26, 28, 20, 5); fill_stroke(c, (0.80, 0.82, 0.86), lw=4, alpha=a)
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw=max(5, r / 10), alpha=a)
    c.arc(x, y, r * 0.82, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(1.0, secs / 5.0)); c.line_to(x, y); c.close_path()
    c.set_source_rgba(0.96, 0.70, 0.30, 0.55 * a); c.fill()
    ang = 2 * math.pi * secs / 5.0
    c.move_to(x, y); c.line_to(x + 0.78 * r * math.sin(ang), y - 0.78 * r * math.cos(ang))
    c.set_source_rgba(0.86, 0.12, 0.16, a); c.set_line_width(max(4, r / 14)); c.set_line_cap(1); c.stroke()
    if lab: big_text(c, lab, x, y + r + 62, max(40, r * 0.5), a=a, fill=(1, 1, 1), sw=10)

def magnifier(c, x, y, r, inner, a=1.0, rot=0.5):
    if a <= 0: return
    c.save(); c.translate(x, y)
    c.save(); c.rotate(rot); rrect(c, r * 0.95, -14, r * 1.1, 28, 12); fill_stroke(c, (0.45, 0.30, 0.20), lw=6, alpha=a); c.restore()
    c.push_group()
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(0.92, 0.97, 1.0); c.fill()
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip(); inner(c); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(12); c.stroke()
    c.arc(0, 0, r - 8, 0, 2 * math.pi); c.set_source_rgba(0.78, 0.80, 0.86, a); c.set_line_width(6); c.stroke()
    c.restore()

def onion(c, x, y, s=1.0, cut=0.0, a=1.0):
    """A brown onion sitting on y; cut 0..1 = halved and sliced into rings."""
    c.save(); c.translate(x, y); c.scale(s, s)
    SK, IN_ = (0.82, 0.55, 0.30), (0.97, 0.92, 0.88)
    if cut <= 0:
        c.move_to(0, -112); c.curve_to(-8, -96, -4, -88, 0, -84); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        c.move_to(0, -88); c.curve_to(-60, -80, -64, 0, 0, 0); c.curve_to(64, 0, 60, -80, 0, -88); c.close_path()
        fill_stroke(c, SK, lw=6, alpha=a)
        for dx in (-26, 0, 26):
            c.move_to(dx * 0.3, -84); c.curve_to(dx * 1.3, -60, dx * 1.3, -24, dx * 0.4, -2)
        c.set_source_rgba(0.60, 0.36, 0.18, a); c.set_line_width(3); c.stroke()
    else:
        sp = 40 * ease(cut)
        c.save(); c.translate(-sp, 0)                                   # left half, cut face showing rings
        c.move_to(0, -88); c.curve_to(-60, -80, -64, 0, 0, 0); c.close_path(); fill_stroke(c, SK, lw=6, alpha=a)
        ell(c, 0, -44, 10, 44); c.set_source_rgba(*IN_, a); c.fill()
        c.restore()
        R = random.Random(9)
        for i in range(int(6 * cut)):                                   # ring slices
            px = 20 + i * 18 + sp * 0.5; c.save(); c.translate(px, -6 - (i % 2) * 6); c.rotate(R.uniform(-0.3, 0.3))
            ell(c, 0, -28, 8, 30); fill_stroke(c, IN_, lw=3, alpha=a); ell(c, 0, -28, 3, 20); c.set_source_rgba(0.82, 0.72, 0.80, a)
            c.set_line_width(2); c.stroke(); c.restore()
    c.restore()

def knife(c, x, y, rot=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -30, -12, 56, 24, 8); fill_stroke(c, (0.36, 0.24, 0.16), lw=5)
    c.move_to(26, -12); c.line_to(150, -12); c.curve_to(150, 6, 120, 16, 26, 14); c.close_path(); fill_stroke(c, (0.86, 0.88, 0.92), lw=5)
    c.move_to(40, -6); c.line_to(130, -6); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(3); c.stroke()
    c.restore()

def board(c, x, y, w=200):
    rrect(c, x - w / 2, y - 18, w, 18, 6); fill_stroke(c, (0.78, 0.56, 0.34), lw=5)

def wisps(c, x0, y0, x1, y1, T, k, col=(0.86, 0.94, 0.56), n=7, r=16):
    """A drifting, wiggly trail of gas puffs from (x0, y0) towards (x1, y1)."""
    if k <= 0: return
    for i in range(n):
        q = (T * 0.45 + i / n) % 1
        px = lerp(x0, x1, q) + 22 * math.sin(T * 3 + i * 1.7); py = lerp(y0, y1, q) + 16 * math.cos(T * 2.4 + i)
        c.arc(px, py, r * (0.6 + 0.8 * q), 0, 2 * math.pi)
        c.set_source_rgba(*col, 0.55 * k * math.sin(math.pi * q)); c.fill()

def tears(c, s, x, k, jump=0.0):
    """Two cartoon tear fountains from Bruno's eyes (k 0..1 = strength)."""
    if k <= 0: return
    for sgn in (-1, 1):
        ex, ey = x + sgn * 34, GY + jump - 236 + bob(s)
        for i in range(9):
            q = (s.T * 1.6 + i / 9) % 1
            px = ex + sgn * (20 + 230 * q) * k; py = ey - 70 * k * q + 360 * q * q * k
            if py > GY: continue
            C.tear_drop(c, px, py, 0.5 + 0.5 * k, a=min(1, 2 * (1 - q)))

def pot(c, x, y, lid=0.0, rattle=0.0, boil=0.0, T=0.0, open_=False, s=1.0):
    """Red pot standing on y. lid 0..1 = lid blown off; rattle = lid jiggle; boil 0..1 = bubbles + steam; open_ = no lid."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sgn in (-1, 1):
        rrect(c, sgn * 84 - 18, -92, 36, 18, 7); fill_stroke(c, POTRED_D, lw=5)
    rrect(c, -82, -118, 164, 118, 16); fill_stroke(c, POTRED, lw=6)
    c.move_to(-56, -96); c.line_to(-56, -24); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(10); c.set_line_cap(1); c.stroke()
    ell(c, 0, -118, 86, 14); fill_stroke(c, POTRED_D, lw=5)
    if open_ or lid > 0:
        ell(c, 0, -118, 76, 10); c.set_source_rgb(0.62, 0.84, 0.94); c.fill()
    if boil > 0:
        R = random.Random(3)
        for i in range(int(10 * boil) + 1):                              # bubbles rising off the surface
            q = (T * 1.4 + R.random()) % 1
            bx = R.uniform(-62, 62); by = -120 - 60 * q * boil
            c.arc(bx, by, 6 + 8 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * (1 - q)); c.fill_preserve()
            c.set_source_rgba(0.45, 0.70, 0.86, 0.9 * (1 - q)); c.set_line_width(2.5); c.stroke()
    if not open_:
        jx = rattle * 4 * math.sin(T * 47); jy = -rattle * 8 * abs(math.sin(T * 23))
        lx, ly, lr = jx + 160 * ease(lid), jy - 230 * math.sin(math.pi * lid) + 112 * lid, 1.2 * math.sin(math.pi * lid)
        c.save(); c.translate(lx, -124 + ly); c.rotate(lr)
        ell(c, 0, 0, 84, 16); fill_stroke(c, POTRED, lw=5)
        c.arc(0, -18, 12, 0, 2 * math.pi); fill_stroke(c, (0.22, 0.22, 0.26), lw=4)
        c.restore()
    c.restore()

def steam(c, x, y, T, k, n=6, spread=60, h=220):
    if k <= 0: return
    for i in range(n):
        q = (T * 0.55 + i / n) % 1
        px = x + spread * math.sin(i * 2.3) * 0.6 + 26 * math.sin(T * 2 + i); py = y - h * q
        c.arc(px, py, 18 + 34 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55 * k * (1 - q) * min(1, q * 5)); c.fill()

def fizz(c, x, y, w, T, k, n=24, h=150):
    """A burst of bubbles rising from a surface (x +/- w, y)."""
    if k <= 0: return
    R = random.Random(11)
    for i in range(int(n * k)):
        q = (T * 1.8 + R.random()) % 1
        bx = x + R.uniform(-w, w) + 8 * math.sin(T * 9 + i); by = y - h * q
        c.arc(bx, by, 4 + 6 * R.random(), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.95 * (1 - q)); c.fill_preserve()
        c.set_source_rgba(0.45, 0.70, 0.86, 0.9 * (1 - q)); c.set_line_width(2); c.stroke()

def salt_box(c, x, y, rot=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -40, -110, 80, 110, 10); fill_stroke(c, (0.24, 0.46, 0.80), lw=5)
    rrect(c, -34, -78, 68, 40, 6); c.set_source_rgb(1, 1, 1); c.fill()
    label(c, "SALT", 0, -48, 26, col=(0.24, 0.46, 0.80))
    rrect(c, -40, -122, 80, 16, 5); fill_stroke(c, (0.92, 0.92, 0.96), lw=4)
    c.restore()

def honey_jar(c, x, y, s=1.0, crys=0.0, a=1.0, lid=True, shine=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    col = tuple(lerp(h_, p_, crys) for h_, p_ in zip(HONEY, (0.98, 0.90, 0.66)))
    rrect(c, -56, -128, 112, 128, 26); fill_stroke(c, col, lw=6, alpha=a)
    if crys > 0:
        R = random.Random(4)
        for i in range(40):
            ell(c, R.uniform(-44, 44), R.uniform(-118, -10), R.uniform(2, 5), R.uniform(2, 4)); c.set_source_rgba(1, 1, 1, 0.8 * crys * a); c.fill()
    c.move_to(-36, -108); c.line_to(-36, -40); c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    rrect(c, -40, -86, 80, 42, 8); c.set_source_rgba(0.99, 0.96, 0.86, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    label(c, "HONEY", 0, -54, 24, a=a, col=(0.62, 0.36, 0.06))
    if lid:
        rrect(c, -62, -150, 124, 28, 9); fill_stroke(c, (0.86, 0.30, 0.26), lw=5, alpha=a)
        for i in range(6): c.rectangle(-58 + 20 * i, -146, 10, 20); c.set_source_rgba(1, 1, 1, 0.55 * a); c.fill()
    if shine > 0:
        for k in range(4):
            ang = s_ang = k * math.pi / 2 + shine * 3
            IZ_star(c, 80 * math.cos(ang), -64 + 80 * math.sin(ang), 14, a=a * math.sin(math.pi * clamp(shine)))
    c.restore()

def warm_bowl(c, x, y, T, a=1.0):
    if a <= 0: return
    c.move_to(x - 110, y - 70); c.curve_to(x - 100, y + 4, x + 100, y + 4, x + 110, y - 70); c.close_path()
    fill_stroke(c, (0.96, 0.97, 1.0), lw=6, alpha=a)
    ell(c, x, y - 70, 110, 16); fill_stroke(c, (0.62, 0.84, 0.94), lw=5, alpha=a)

def bee(c, x, y, s=1.0, T=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sgn in (-1, 1):
        c.save(); c.rotate(sgn * (0.3 + 0.4 * math.sin(T * 40))); ell(c, sgn * 10, -24, 14, 22)
        c.set_source_rgba(0.90, 0.96, 1.0, 0.85 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke(); c.restore()
    ell(c, 0, 0, 30, 20); fill_stroke(c, (1.0, 0.80, 0.20), lw=4, alpha=a)
    for dx in (-8, 8): c.rectangle(dx - 4, -19, 8, 38); c.set_source_rgba(*INK, a); c.fill()
    c.arc(-30, -2, 12, 0, 2 * math.pi); fill_stroke(c, (0.20, 0.18, 0.20), lw=3, alpha=a)
    c.arc(-33, -5, 3.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()

def apple(c, x, y, r=30, bad=0.0, rot=0.0, a=1.0, seed=0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot)
    col = tuple(lerp(g, b_, clamp(bad)) for g, b_ in zip(RED, (0.52, 0.36, 0.22)))
    c.move_to(0, -r * 0.82); c.curve_to(-r * 1.3, -r * 1.3, -r * 1.25, r * 0.95, 0, r * 0.92)
    c.curve_to(r * 1.25, r * 0.95, r * 1.3, -r * 1.3, 0, -r * 0.82); c.close_path(); fill_stroke(c, col, lw=max(3, r / 8), alpha=a)
    if bad > 0.25:
        R = random.Random(seed)
        for i in range(4):
            ell(c, R.uniform(-r * 0.5, r * 0.5), R.uniform(-r * 0.4, r * 0.5), r * 0.16 * bad, r * 0.13 * bad)
            c.set_source_rgba(0.30, 0.20, 0.12, a * clamp(bad * 1.4 - 0.3)); c.fill()
    else:
        ell(c, -r * 0.4, -r * 0.3, r * 0.16, r * 0.1); c.set_source_rgba(1, 1, 1, 0.5 * a); c.fill()
    c.move_to(0, -r * 0.8); c.line_to(r * 0.12, -r * 1.25); c.set_source_rgba(*INK, a); c.set_line_width(max(3, r / 10)); c.stroke()
    c.save(); c.translate(r * 0.15, -r * 1.12); c.rotate(-0.5); ell(c, r * 0.3, 0, r * 0.32, r * 0.14)
    fill_stroke(c, tuple(lerp(l_, b_, clamp(bad)) for l_, b_ in zip(LEAF, (0.50, 0.40, 0.22))), lw=2.5, alpha=a); c.restore()
    c.restore()

def banana(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-80, -20); c.curve_to(-40, 40, 40, 40, 80, -20); c.curve_to(40, 14, -40, 14, -80, -20); c.close_path()
    fill_stroke(c, (1.0, 0.86, 0.26), lw=5)
    c.move_to(80, -20); c.line_to(90, -30); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()

def avocado(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -60); c.curve_to(-30, -60, -46, 10, -40, 30); c.curve_to(-30, 60, 30, 60, 40, 30); c.curve_to(46, 10, 30, -60, 0, -60)
    c.close_path(); fill_stroke(c, (0.24, 0.40, 0.18), lw=5)
    c.restore()

def paper_bag(c, x, y, w, h, a=1.0):
    c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2 - 10, y - h); c.line_to(x - w / 2 + 10, y - h); c.close_path()
    fill_stroke(c, (0.82, 0.66, 0.44), lw=5, alpha=a)
    for k in range(4):
        c.move_to(x - w / 2 + 14 + k * 10, y - h); c.line_to(x - w / 2 + 20 + k * 10, y - h + 20)
    c.set_source_rgba(0.62, 0.46, 0.28, a); c.set_line_width(3); c.stroke()

def basket(c, x, y, s=1.0, front=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if not front:
        c.move_to(-130, -110); c.curve_to(-130, -250, 130, -250, 130, -110); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        c.move_to(-130, -110); c.curve_to(-130, -250, 130, -250, 130, -110); c.set_source_rgb(0.80, 0.58, 0.32); c.set_line_width(10); c.stroke()
        ell(c, 0, -110, 140, 24); fill_stroke(c, (0.52, 0.34, 0.18), lw=5)
    else:
        c.move_to(-140, -110); c.line_to(140, -110); c.line_to(110, 0); c.line_to(-110, 0); c.close_path(); fill_stroke(c, (0.80, 0.58, 0.32), lw=6)
        for k in range(4):
            yy = -90 + 24 * k; c.move_to(-134 + 7 * k, yy); c.line_to(134 - 7 * k, yy)
        c.set_source_rgba(0.56, 0.38, 0.20, 1); c.set_line_width(4); c.stroke()
    c.restore()

def leafy(c, x, y, r=22, rot=0.0, col=(0.24, 0.58, 0.26)):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.move_to(0, r); c.curve_to(-r * 1.2, r * 0.2, -r * 0.9, -r * 1.2, 0, -r * 1.3); c.curve_to(r * 0.9, -r * 1.2, r * 1.2, r * 0.2, 0, r)
    c.close_path(); fill_stroke(c, col, lw=4)
    c.move_to(0, r); c.line_to(0, -r); c.set_source_rgba(0.85, 0.95, 0.75, 0.8); c.set_line_width(3); c.stroke()
    c.restore()

def spinach_bowl(c, x, y, full=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    R = random.Random(2)
    for i in range(int(7 * full)):
        leafy(c, R.uniform(-50, 50), -30 - R.uniform(0, 30), 22, R.uniform(-0.8, 0.8))
    c.move_to(-74, -30); c.curve_to(-70, 30, 70, 30, 74, -30); c.close_path(); fill_stroke(c, (0.96, 0.96, 0.98), lw=5)
    c.restore()

def dumbbell(c, x, y, lift=0.0, shake=0.0):
    c.save(); c.translate(x + shake, y - lift)
    rrect(c, -150, -38, 300, 18, 8); fill_stroke(c, (0.66, 0.68, 0.74), lw=5)
    for sgn in (-1, 1):
        for k, (w_, h_) in enumerate(((44, 150), (34, 120))):
            xx = sgn * (150 - 22 - k * 40)
            rrect(c, xx - w_ / 2, -29 - h_ / 2, w_, h_, 10); fill_stroke(c, (0.22, 0.22, 0.26) if k == 0 else (0.86, 0.22, 0.20), lw=5)
    c.restore()

def chili(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-50, -10); c.curve_to(-20, -26, 30, -18, 60, 18); c.curve_to(20, 6, -20, 14, -50, 10); c.close_path()
    fill_stroke(c, (0.88, 0.14, 0.12), lw=5, alpha=a)
    c.move_to(-50, 0); c.curve_to(-62, -4, -70, -14, -66, -26); c.set_source_rgba(0.24, 0.56, 0.22, a); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    c.restore()

def flames(c, x, y, k, T, dirx=1):
    if k <= 0: return
    for i in range(7):
        q = (T * 2.2 + i / 7) % 1
        L = 40 + 260 * k * q; px = x + dirx * L; py = y + 18 * math.sin(T * 12 + i) - 30 * q * k
        r = (12 + 40 * q) * (0.4 + 0.6 * k)
        c.save(); c.translate(px, py)
        c.move_to(0, -r * 1.3); c.curve_to(r, -r * 0.2, r * 0.8, r, 0, r); c.curve_to(-r * 0.8, r, -r, -r * 0.2, 0, -r * 1.3)
        c.close_path(); c.set_source_rgba(1.0, 0.46, 0.10, 0.9 * (1 - q)); c.fill()
        ell(c, 0, r * 0.2, r * 0.5, r * 0.6); c.set_source_rgba(1.0, 0.86, 0.30, 0.9 * (1 - q)); c.fill()
        c.restore()

def glass(c, x, y, s=1.0, fill=1.0, col=(0.62, 0.84, 0.96), rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-34, -110); c.line_to(34, -110); c.line_to(26, 0); c.line_to(-26, 0); c.close_path()
    c.set_source_rgba(0.94, 0.98, 1.0, 0.55 * a); c.fill()
    if fill > 0:
        top = -100 * fill
        c.move_to(-26 - 8 * fill, top); c.line_to(26 + 8 * fill, top); c.line_to(26, 0); c.line_to(-26, 0); c.close_path()
        c.set_source_rgba(*col, a); c.fill()
    c.move_to(-34, -110); c.line_to(34, -110); c.line_to(26, 0); c.line_to(-26, 0); c.close_path()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.restore()

MILK = (0.99, 0.99, 0.97)

def crust(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    # a strip cut off a slice: golden-brown crust on top, a cream ribbon of bread underneath (reads as bread, not a worm)
    def strip():
        c.move_to(-52, -6); c.curve_to(-20, -16, 20, -16, 52, -6); c.line_to(50, 12); c.curve_to(20, 4, -20, 4, -50, 12); c.close_path()
    strip(); c.set_source_rgb(0.98, 0.92, 0.76); c.fill()
    c.save(); strip(); c.clip()
    c.move_to(-60, -20); c.line_to(60, -20); c.line_to(60, -1); c.curve_to(20, -9, -20, -9, -60, -1); c.close_path()
    c.set_source_rgb(0.72, 0.44, 0.20); c.fill(); c.restore()
    strip(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.set_line_join(1); c.stroke()
    c.restore()

def hand_mirror(c, x, y, rot=0.0, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -12, 0, 24, 90, 10); fill_stroke(c, (0.86, 0.40, 0.52), lw=5, alpha=a)
    ell(c, 0, -60, 56, 66); fill_stroke(c, (0.86, 0.40, 0.52), lw=6, alpha=a)
    ell(c, 0, -60, 44, 54); c.set_source_rgba(0.80, 0.92, 0.98, a); c.fill()
    c.move_to(-20, -86); c.line_to(6, -104); c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(6); c.stroke()
    c.restore()

def curl(c, x, y, k, col=(0.62, 0.40, 0.22), droop=0.0):
    """A springy curl growing from (x, y): k 0..1 grows it, droop 0..1 lets it go limp."""
    if k <= 0: return
    pts = []
    for i in range(41):
        q = i / 40 * k
        ang = q * 3.2 * math.pi * (1 - droop)
        r = 26 * (1 - 0.5 * q)
        pts.append((x + r * math.sin(ang) + 30 * droop * q, y - 120 * q * (1 - droop) + 40 * droop * q - r * (1 - math.cos(ang)) * 0.5))
    for lw, col_ in ((14, INK), (8, col)):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgb(*col_); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.stroke()

def word_pop(c, txt, x, y, p, size=70, col=(1, 1, 1), rot=-0.12):
    PO.word_pop(c, txt, x, y, p, size=size, col=col, rot=rot)

# ================================================================== scenes
# ---------- intro (kitchen): Bruno drops a cookie and dives for it
def w_intro(c, s):
    t = s.t; gr = B_(s, "grab")
    zoom = 1.06 - 0.04 * ease(prog(t, 0, 2.5)) + 0.06 * ease(prog(t, gr["t0"], gr["t0"] + 0.3)) * (1 - ease(prog(t, gr["t1"], gr["t1"] + 0.6)))
    camx, zoom = cam_base(s, 40, zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; dr, gr, tr = B_(s, "drop"), B_(s, "grab"), B_(s, "travel")
    island(c); cookie_plate(c, ISX - 40, TOP)
    kiki(c, s, KX, look=(1, 0))
    cx_floor = BK + 240
    if t < dr["t0"]:
        bruno(c, s, BK, look=(1, 0.2), pose="present"); px, py = paw(s, BK); cookie(c, px, py - 10, 30); return
    if t < gr["t0"]:
        q = P(s, "drop", 0.1, 0.5)
        px, py = paw(s, BK, "both_up", side=1)
        bruno(c, s, BK, look=(1, 0.6), pose="both_up")
        x = lerp(paw(s, BK)[0], cx_floor, q); y = lerp(paw(s, BK)[1] - 10, FLY - 22, q * q) - 40 * math.sin(math.pi * q)
        y -= 26 * math.sin(math.pi * prog(s.t, t_of(s, "drop") + 0.5, t_of(s, "drop") + 0.75))
        cookie(c, x, y, 30, rot=q * 4)
        germs_on(c, s, [(cx_floor - 18, FLY - 44), (cx_floor + 16, FLY - 50), (cx_floor - 2, FLY - 66), (cx_floor + 30, FLY - 30)],
                 t_of(s, "drop") + 0.75, r=13, rate=0.2, src=[(cx_floor - 90, FLY - 4), (cx_floor + 100, FLY - 2)])
        return
    if t < gr["t1"]:
        q = P(s, "grab", 0.0, 0.6); back_q = P(s, "grab", 0.75, 1.4)
        x = lerp(BK, cx_floor - 40, ease(q)) if back_q <= 0 else lerp(cx_floor - 40, BK, ease(back_q))
        rot = 0.55 * math.sin(math.pi * min(1, q)) if back_q <= 0 else 0.0
        if q < 1:
            cookie(c, cx_floor, FLY - 22, 30)
            for i, (gx, gy) in enumerate([(-18, -44), (16, -50), (-2, -66), (30, -30)]):
                germ(c, cx_floor + gx, FLY + gy, 13, k=i, T=s.T)
        bruno(c, s, x, look=(1, 0.5), rot=rot, jump=-30 * math.sin(math.pi * q) if back_q <= 0 else -20 * math.sin(math.pi * back_q),
              mood="excited")
        if back_q > 0:
            nx, ny = x + 6, GY - 224 + bob(s)
            germ(c, nx, ny, 11, k=2, T=s.T)
        return
    bruno(c, s, BK, look=(1, 0) if t < tr["t0"] else (-1, 0))
    nx, ny = BK + 6, GY - 224 + bob(s)                              # one germ rode along on Bruno's nose
    off = ease(P(s, "travel", 0.2, 1.4))
    if off < 1:
        gx = lerp(nx, 2100, off); gy = ny + (FLY - 20 - ny) * min(1, off * 3) - 60 * math.sin(math.pi * min(1, off * 3))
        germ(c, gx, gy, 11 if off == 0 else 13, k=2, T=s.T, wave=s.t < tr["t0"])

def montage_kitchen(c, who, T):
    if who == "fivesec":
        cookie(c, W / 2 - 60, 760, 110, rot=T)
        for i, (gx, gy) in enumerate([(-120, -60), (30, -110), (60, 30), (-50, 70), (-150, 40)]):
            germ(c, W / 2 - 60 + gx, 760 + gy, 34, k=i, T=T + i, wave=i == 1)
        stopwatch(c, W / 2 + 260, 700, 110, (T * 2) % 5)
    elif who == "onion":
        onion(c, W / 2, 900, 2.4)
        wisps(c, W / 2, 700, W / 2 - 200, 420, T, 1.0, n=9, r=30)
    elif who == "honey":
        honey_jar(c, W / 2, 920, 2.2, shine=(T % 1.2) / 1.2)
        bee(c, W / 2 + 230 + 40 * math.sin(T * 2), 560 + 30 * math.sin(T * 3), 1.6, T)
    elif who == "spinach":
        dumbbell(c, W / 2, 900, lift=40 * abs(math.sin(T * 3)))
        spinach_bowl(c, W / 2, 700, 1.0)
    elif who == "milk":
        glass(c, W / 2 - 120, 900, 2.0, 0.85, MILK)
        chili(c, W / 2 + 200, 760, 2.2, rot=0.3 * math.sin(T * 3))
        flames(c, W / 2 + 300, 780, 0.6, T, dirx=1)
    else:
        bread_slice(c, W / 2, 800, 3.0)
        for k in range(3): curl(c, W / 2 - 80 + 80 * k, 640, 1.0)

# ---------- 1 the five-second rule (kitchen)
MX = BK + 230                                                          # where the melon lands
def w_fivesec(c, s):
    t = s.t; rc = B_(s, "race")
    zoom = 1.0 + 0.07 * ease(prog(t, rc["t0"], rc["t0"] + 0.4)) * (1 - ease(prog(t, rc["t1"], rc["t1"] + 0.8)))
    camx, zoom = cam_base(s, 40, zoom)
    return camx, zoom, lambda: _w_fivesec(c, s)

GPTS = [(-30, -40), (14, -62), (34, -26), (-8, -84), (-36, -14), (20, -6)]

def _w_fivesec(c, s):
    t = s.t; rc = B_(s, "race")
    island(c)
    kiki(c, s, KX, look=(1, 0))
    if t < rc["t0"]:
        bruno(c, s, BX, look=(1, -0.2), pose="present"); px, py = paw(s, BX); melon(c, px + 10, py + 10, 0.7); return
    q_fall = P(s, "race", 0.0, 0.35); q_dive = P(s, "race", 0.5, 1.2); q_back = P(s, "race", 1.3, 2.0)
    if q_back <= 0:
        x = lerp(BX, MX - 120, ease(q_dive)); rot = 0.5 * math.sin(math.pi * min(1, q_dive * 0.9))
        bruno(c, s, x, look=(1, 0.6), rot=rot, mood="excited", pose="present" if q_dive > 0 else "both_up",
              jump=-26 * math.sin(math.pi * q_dive))
        if q_dive < 1:
            px, py = paw(s, BX)
            mx = lerp(px + 10, MX, q_fall); my = lerp(py + 10, FLY - 6, q_fall * q_fall)
            melon(c, mx, my, 0.7, rot=q_fall * 1.2 if q_fall < 1 else 0.0)
            germs_on(c, s, [(MX + gx * 0.7, FLY - 6 + gy * 0.7) for gx, gy in GPTS], rc["t0"] + 0.4, r=11, rate=0.06,
                     src=[(MX - 160, FLY - 2), (MX + 170, FLY - 4), (MX + 60, FLY + 6)])
        else:
            pass
        if q_dive >= 1:                                                  # snatched: melon (with riders) in Bruno's paw
            px, py = paw(s, x, "present", jump=0)
            melon(c, px + 10, py + 10, 0.7)
            for i, (gx, gy) in enumerate(GPTS): germ(c, px + 10 + gx * 0.7, py + 10 + gy * 0.7, 11, k=i, T=s.T + i)
    else:
        x = lerp(MX - 120, BX, ease(q_back))
        held(c, s, x)
    sw_a = ease(P(s, "race", 0.3, 0.5)) * (1 - ease(prog(t, B_(s, "record")["t1"] - 0.3, B_(s, "record")["t1"])))
    if sw_a > 0:                                                         # the stopwatch (screen-fixed would fight the camera)
        secs = min(1.0, max(0.0, t - rc["t0"] - 0.35))
        stopwatch(c, 420, 330, 90, secs, a=sw_a, lab="%.1f s" % secs)

def held(c, s, x):
    """Bruno back at his spot holding up the watermelon with the germs riding on it."""
    t = s.t
    pose = "up"
    mood = "shock" if during(s, "magnet") else None
    bruno(c, s, x, look=(1, -0.4) if (during(s, "magnet") or during(s, "zoom")) else (-1, 0), pose=pose, mood=mood)
    px, py = paw(s, x, pose)
    melon(c, px + 10, py + 6, 0.7)
    for i, (gx, gy) in enumerate(GPTS):
        germ(c, px + 10 + gx * 0.7, py + 6 + gy * 0.7, 11, k=i, T=s.T + i, wave=(i == 1 and during(s, "magnet")))
    za = ease(P(s, "zoom", 0.1, 0.5)) * (1 - ease(prog(t, B_(s, "zoom")["t1"] - 0.3, B_(s, "zoom")["t1"] + 0.1)))
    if za > 0:
        def inner(cc):
            melon(cc, 0, 120, 2.2)
            for i, (gx, gy) in enumerate(GPTS): germ(cc, gx * 2.2, 120 + gy * 2.2, 30, k=i, T=s.T + i, wave=i % 2 == 0)
        magnifier(c, px + 150, py - 150, 125, inner, a=za, rot=2.4)

def floor_swatch(c, x, y, w, h, kind):
    c.save(); rrect(c, x, y, w, h, 10); c.clip()
    if kind == "steel":
        c.rectangle(x, y, w, h); c.set_source_rgb(0.78, 0.80, 0.84); c.fill()
        for k in range(6): c.move_to(x + k * 30 - 20, y + h); c.line_to(x + k * 30 + 30, y); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4); c.stroke()
    elif kind == "tile":
        c.rectangle(x, y, w, h); c.set_source_rgb(0.97, 0.97, 0.95); c.fill()
        for k in range(1, 3):
            c.move_to(x + w * k / 3, y); c.line_to(x + w * k / 3, y + h); c.move_to(x, y + h * k / 3); c.line_to(x + w, y + h * k / 3)
        c.set_source_rgb(0.62, 0.68, 0.74); c.set_line_width(3); c.stroke()
    elif kind == "wood":
        for k in range(4):
            c.rectangle(x, y + h * k / 4, w, h / 4); c.set_source_rgb(*((0.78, 0.56, 0.34) if k % 2 else (0.70, 0.48, 0.28))); c.fill()
    else:
        c.rectangle(x, y, w, h); c.set_source_rgb(0.62, 0.36, 0.40); c.fill()
        R = random.Random(1)
        for k in range(60): c.arc(x + R.uniform(0, w), y + R.uniform(0, h), 3, 0, 2 * math.pi); c.set_source_rgba(0.78, 0.50, 0.54, 1); c.fill()
    c.restore()
    rrect(c, x, y, w, h, 10); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

def draw_lab(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    for i, (kind, lab) in enumerate((("steel", "STEEL"), ("tile", "TILE"), ("wood", "WOOD"), ("carpet", "CARPET"))):
        a = ease(P(s, "lab", 0.3 + 0.2 * i, 0.6 + 0.2 * i))
        xx = x0 + 40 + 150 * i
        grouped(c, a, lambda xx=xx, kind=kind, lab=lab: (floor_swatch(c, xx, y0 + 70, 130, 90, kind), label(c, lab, xx + 65, y0 + 200, 26)))
    foods = (lambda xx: melon(c, xx + 65, y0 + 360, 0.6), lambda xx: bread_slice(c, xx + 65, y0 + 320, 0.9),
             lambda xx: bread_slice(c, xx + 65, y0 + 320, 0.9, butter=True), lambda xx: gummy(c, xx + 65, y0 + 330, 0.9))
    for i, (fn, lab) in enumerate(zip(foods, ("WATERMELON", "BREAD", "BUTTERED", "GUMMY"))):
        a = ease(P(s, "lab", 1.2 + 0.2 * i, 1.5 + 0.2 * i))
        xx = x0 + 40 + 150 * i
        grouped(c, a, lambda fn=fn, xx=xx, lab=lab: (fn(xx), label(c, lab, xx + 65, y0 + 410, 22)))

def draw_timer(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.97, 1.0); c.fill()
    stopwatch(c, x0 + 140, y0 + 190, 90, 0.9)
    label(c, "UNDER 1 SECOND", x0 + 140, y0 + 335, 30, col=(0.86, 0.12, 0.16))
    base = y0 + 360
    for i, (lab, hh) in enumerate((("<1 s", 50), ("5 s", 90), ("30 s", 140), ("5 MIN", 210))):
        q = ease(P(s, "timer", 0.4 + 0.45 * i, 0.9 + 0.45 * i))
        bx = x0 + 300 + 85 * i
        rrect(c, bx, base - hh * q, 60, hh * q + 1, 8); fill_stroke(c, GERM_COLS[i], lw=4)
        if q > 0.5: germ(c, bx + 30, base - hh * q - 26, 16, k=i, T=s.T + i)
        label(c, lab, bx + 30, base + 40, 26)
    label(c, "LONGER = MORE GERMS", x0 + 450, y0 + 60, 30, col=INK)

def draw_foods(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    melon(c, x0 + 180, y0 + 300, 1.3)
    for i in range(8):
        R = random.Random(i); germ(c, x0 + 180 + R.uniform(-60, 60), y0 + 300 - R.uniform(20, 110), 16, k=i, T=s.T + i)
    label(c, "MOST", x0 + 180, y0 + 370, 44, col=(0.86, 0.12, 0.16))
    a = ease(P(s, "foods", 1.4, 1.9))
    grouped(c, a, lambda: (gummy(c, x0 + 480, y0 + 260, 1.6, col=(0.30, 0.70, 0.40)), germ(c, x0 + 540, y0 + 150, 16, k=1, T=s.T, sad=True),
                           label(c, "LEAST", x0 + 480, y0 + 370, 44, col=(0.10, 0.62, 0.30))))

# ---------- 2 onions make you cry (kitchen)
BDX = ISX - 70                                                          # chopping board on the island
def w_onion(c, s):
    t = s.t; ch = B_(s, "chop")
    zoom = 1.0 + 0.06 * ease(prog(t, ch["t0"] + 1.4, ch["t0"] + 2.0)) * (1 - ease(prog(t, B_(s, "leak")["t1"], B_(s, "leak")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_onion(c, s)

def _w_onion(c, s):
    t = s.t; ch = B_(s, "chop")
    island(c); board(c, BDX, TOP)
    kiki(c, s, KX, look=(1, 0))
    cut = ease(P(s, "chop", 0.1, 1.4))
    onion(c, BDX + 10, TOP - 16, 0.9, cut=cut)
    chopping = during(s, "chop") and s.t < ch["t0"] + 1.45
    gas = ease(P(s, "chop", 0.3, 1.0)) * (1 - ease(P(s, "tears", 0.0, 3.0)))
    wisps(c, BDX, TOP - 40, BK + 10, GY - 270, s.T, gas)
    tk = ease(P(s, "chop", 1.5, 2.6)) * (1 - ease(P(s, "tears", 0.5, 3.5)))
    mood = "panic" if (during(s, "chop") and t > ch["t0"] + 1.5) or during(s, "leak") else ("sad" if tk > 0.1 else None)
    look = (1, 0.3) if t < B_(s, "leak")["t1"] else (-1, 0)
    bruno(c, s, BK, look=look, pose="up", mood=mood)
    px, py = paw(s, BK, "up")
    rot = (-0.6 + 0.6 * abs(math.sin((t - ch["t0"]) * 11))) if chopping else -0.15
    if t < B_(s, "cells")["t0"]: knife(c, px, py - 6, rot, 0.8)
    tears(c, s, BK, tk)
    if tk > 0.3:                                                        # a puddle grows at his feet
        ell(c, BK, GY + 6, 140 * tk, 16 * tk); c.set_source_rgba(0.55, 0.80, 0.96, 0.7); c.fill()

def cells_grid(c, x0, y0, cols, rows, r, broken=()):
    for j in range(rows):
        for i in range(cols):
            cx = x0 + i * r * 1.75 + (r * 0.87 if j % 2 else 0); cy = y0 + j * r * 1.5
            for k in range(7):
                ang = math.pi / 6 + k * math.pi / 3
                (c.move_to if k == 0 else c.line_to)(cx + r * math.cos(ang), cy + r * math.sin(ang))
            c.close_path(); fill_stroke(c, (0.96, 0.90, 0.96) if (i, j) not in broken else (0.90, 0.80, 0.90), lw=3)

def draw_cells(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.92); c.fill()
    q = ease(P(s, "cells", 0.6, 1.6))
    broken = {(i, j) for i in range(8) for j in range(4) if abs(j - 1.5) < 1 and q > 0}
    cells_grid(c, x0 + 70, y0 + 90, 7, 4, 40, broken)
    if q > 0:                                                            # the knife cut
        c.move_to(x0 + 40, y0 + 160); c.line_to(x0 + 40 + 560 * q, y0 + 160); c.set_source_rgb(0.86, 0.12, 0.16); c.set_line_width(7); c.stroke()
    m = ease(P(s, "cells", 2.2, 3.2))
    R = random.Random(2)
    for i in range(14):                                                  # two chemicals spill out and mix
        px = x0 + 80 + R.uniform(0, 480); py = y0 + 160 + R.uniform(-20, 20) - 40 * m
        c.arc(px + 20 * m * math.sin(i), py, 7, 0, 2 * math.pi)
        c.set_source_rgba(*((0.95, 0.55, 0.20) if i % 2 else (0.40, 0.60, 0.95)), q); c.fill()
    g = ease(P(s, "cells", 3.6, 4.6))
    wisps(c, x0 + 330, y0 + 150, x0 + 330, y0 + 40, s.T, g, n=6, r=22)
    label(c, "TINY CELLS", x0 + 160, y0 + 400, 34, a=1.0)
    label(c, "+ A STINGING GAS", x0 + 450, y0 + 400, 34, a=g, col=(0.62, 0.50, 0.06))

def draw_tears(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.97, 1.0); c.fill()
    wisps(c, x0 + 120, y0 + 330, x0 + 330, y0 + 200, s.T, 1.0, n=7, r=24)
    BS.eye_icon(c, x0 + 420, y0 + 190, 70, look=(-0.6, 0.3))
    for i in range(4):
        q = (s.T * 0.9 + i / 4) % 1
        C.tear_drop(c, x0 + 470 + 10 * i, y0 + 250 + 120 * q, 1.0, a=1 - q)
    label(c, "TEARS WASH IT AWAY", x0 + PW / 2, y0 + 410, 38, col=(0.20, 0.46, 0.80))

def draw_tip(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.92, 0.97, 1.0); c.fill()
    rrect(c, x0 + 60, y0 + 60, 220, 300, 20); fill_stroke(c, (0.62, 0.86, 0.78), lw=6)        # the fridge
    c.move_to(x0 + 60, y0 + 160); c.line_to(x0 + 280, y0 + 160); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    onion(c, x0 + 170, y0 + 320, 0.9)
    W2.snowflake(c, x0 + 230, y0 + 110, 30)
    label(c, "CHILL IT", x0 + 170, y0 + 410, 38)
    a = ease(P(s, "tip", 2.4, 2.9))
    grouped(c, a, lambda: (knife(c, x0 + 400, y0 + 220, -0.3, 1.4), IZ_star(c, x0 + 580, y0 + 140, 18),
                           label(c, "SHARP KNIFE", x0 + 480, y0 + 410, 38)))

# ---------- 3 a watched pot never boils (kitchen)
POTX = ISX - 10
def w_pot(c, s):
    t = s.t; bh = B_(s, "behind")
    zoom = 1.0 + 0.06 * ease(prog(t, bh["t0"], bh["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "sneaky")["t1"], B_(s, "sneaky")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_pot(c, s)

def pot_state(s):
    """(rattle, lid_off, boil) for the watched-pot scene."""
    t = s.t; td, bh = B_(s, "told"), B_(s, "behind")
    rattle = ease(prog(t, td["t0"] + 0.6, td["t1"])) if t < bh["t0"] + 0.3 else 0.0
    lid = ease(prog(t, bh["t0"] + 0.3, bh["t0"] + 1.1))
    boil = max(0.25 * rattle, ease(prog(t, bh["t0"] + 0.3, bh["t0"] + 0.8)))
    return rattle, lid, boil

def _w_pot(c, s):
    t = s.t; wt, td, bh = B_(s, "wait"), B_(s, "told"), B_(s, "behind")
    island(c); hob(c, POTX)
    rattle, lid, boil = pot_state(s)
    steam(c, POTX, TOP - 130, s.T, max(0.3 * rattle, boil), n=7)
    pot(c, POTX, TOP + 4, lid=lid, rattle=rattle, boil=boil, T=s.T)
    if lid >= 1 and t < B_(s, "boil")["t0"]:                            # the lid rolls on the island top
        pass
    kiki(c, s, KX, look=(1, 0), pose="chin" if during(s, "wait") else None)
    watching = t < td["t0"] + 0.3 or t >= bh["t0"] + 0.5
    look = (1, -0.3) if watching else (-1, 0)
    mood = "shock" if bh["t0"] + 0.5 <= t < bh["t1"] else None
    bruno(c, s, BK, look=look, mood=mood)
    if during(s, "wait"):                                               # wide-eyed stare: little effort lines
        for k in range(3):
            ang = -0.5 + 0.3 * k
            c.move_to(BK + 110 + 20 * math.cos(ang), GY - 300 + 20 * math.sin(ang)); c.line_to(BK + 140 + 40 * math.cos(ang), GY - 300 + 40 * math.sin(ang))
        c.set_source_rgba(*INK, 0.8); c.set_line_width(5); c.set_line_cap(1); c.stroke()
    ca = ease(P(s, "wait", 0.0, 0.3)) * (1 - ease(prog(t, td["t1"] - 0.3, td["t1"])))
    if ca > 0:                                                           # a wall clock races while he stares
        hrs = 3 + 6 * ease(prog(t, wt["t0"], wt["t1"])) + 0.4 * prog(t, wt["t1"], td["t1"])
        clock_face(c, 330, 330, 100, hrs, a=ca)
        big_text(c, "LATER...", 330, 500, 56, a=ca * ease(P(s, "wait", 1.0, 1.4)), fill=(1, 0.86, 0.3), sw=10)
    if bh["t0"] + 0.4 <= t < bh["t0"] + 1.6:
        word_pop(c, "BOIL!", POTX + 40, TOP - 260, prog(t, bh["t0"] + 0.4, bh["t0"] + 1.6), size=90, col=(1, 0.86, 0.3))

def draw_boil(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.97, 1.0); c.fill()
    q = ease(P(s, "boil", 0.4, 2.6))
    W2.thermometer(c, x0 + 130, y0 + 300, q, "100 °C" if q > 0.95 else "%d °C" % int(20 + 80 * q), (0.86, 0.20, 0.16))
    pot(c, x0 + 400, y0 + 300, open_=True, boil=1.0 if q > 0.95 else 0.0, T=s.T, s=1.0)
    steam(c, x0 + 400, y0 + 160, s.T, 1.0 if q > 0.95 else 0.0, h=120)
    a = ease(P(s, "boil", 4.0, 4.6))
    grouped(c, a, lambda: (BS.eye_icon(c, x0 + 330, y0 + 380, 26), BS.eye_icon(c, x0 + 470, y0 + 380, 26, look=(1, 0)),
                           PO.red_x(c, x0 + 470, y0 + 380, 32), label(c, "WATCHED OR NOT", x0 + 400, y0 + 60, 36)))

def draw_mountain(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.80, 0.92, 1.0); c.fill()
    c.move_to(x0 + 40, y0 + PH); c.line_to(x0 + 300, y0 + 120); c.line_to(x0 + 560, y0 + PH); c.close_path(); fill_stroke(c, (0.52, 0.56, 0.66), lw=6)
    c.move_to(x0 + 240, y0 + 200); c.line_to(x0 + 300, y0 + 120); c.line_to(x0 + 360, y0 + 200)
    for k in range(4): c.line_to(x0 + 345 - 30 * k, y0 + 186 + 12 * (k % 2))
    c.close_path(); fill_stroke(c, (1, 1, 1), lw=4)
    pot(c, x0 + 300, y0 + 150, open_=True, boil=1.0, T=s.T, s=0.45)
    steam(c, x0 + 300, y0 + 80, s.T, 0.8, h=70, spread=20)
    a = ease(P(s, "mountain", 1.6, 2.2))
    W2.thermometer(c, x0 + 560, y0 + 300, 0.68, "", (0.86, 0.20, 0.16), a=a)
    label(c, "UNDER 100 °C", x0 + 540, y0 + 80, 34, a=a, col=(0.86, 0.12, 0.16))
    label(c, "PASTA COOKS SLOWER", x0 + 300, y0 + 420, 32, a=ease(P(s, "mountain", 3.6, 4.2)), col=(1, 1, 1))

def snail_clock(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-120, 0); c.curve_to(-120, -40, 80, -30, 110, -10); c.line_to(110, 0); c.close_path(); fill_stroke(c, (0.80, 0.86, 0.50), lw=5)
    c.move_to(80, -20); c.line_to(100, -80); c.move_to(100, -20); c.line_to(124, -76); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for (ex, ey) in ((100, -80), (124, -76)): c.arc(ex, ey, 8, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw=3)
    clock_face(c, -10, -100, 90, 4 + T * 0.05)
    c.restore()

def draw_slow(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    q = P(s, "slow", 0.0, 7.0)
    snail_clock(c, x0 + 200 + 260 * q, y0 + 320, 1.0, s.T)
    c.move_to(x0 + 40, y0 + 322); c.line_to(x0 + PW - 40, y0 + 322); c.set_source_rgba(*INK, 0.3); c.set_line_width(4); c.stroke()
    label(c, "WAITING = TIME FEELS SLOW", x0 + PW / 2, y0 + 400, 36)

# ---------- 4 salt makes water boil faster (kitchen)
SBX = BK + 80                                                          # Bruno steps up to the pot
def w_salt(c, s):
    t = s.t; pr = B_(s, "pour")
    zoom = 1.0 + 0.06 * ease(prog(t, pr["t0"] + 0.6, pr["t0"] + 1.1)) * (1 - ease(prog(t, B_(s, "works")["t1"], B_(s, "works")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_salt(c, s)

def _w_salt(c, s):
    t = s.t; pr = B_(s, "pour")
    island(c); hob(c, POTX)
    fz = ease(P(s, "pour", 0.9, 1.3)) * (1 - ease(P(s, "grains", 0.5, 2.5)))
    gentle = 0.25 + 0.0 * t
    steam(c, POTX, TOP - 130, s.T, 0.35 + 0.5 * fz, n=6)
    pot(c, POTX, TOP + 4, open_=True, boil=gentle, T=s.T)
    fizz(c, POTX, TOP - 112, 66, s.T, fz, n=30, h=170)
    kiki(c, s, KX, look=(1, 0))
    x = lerp(BK, SBX, ease(P(s, "turbo", 0.3, 1.0))) if t < B_(s, "grains")["t0"] else lerp(SBX, BK, ease(P(s, "grains", 0.0, 0.8)))
    pouring = pr["t0"] <= t < pr["t0"] + 1.6
    pose = "up"
    mood = "sad" if during(s, "salty") else None
    bruno(c, s, x, look=(1, 0.3) if t < B_(s, "grains")["t0"] else (-1, 0), pose=pose, mood=mood)
    px, py = paw(s, x, pose)
    tilt = -2.0 * ease(P(s, "pour", 0.0, 0.4)) * (1 - ease(P(s, "pour", 1.4, 1.8)))
    if t < B_(s, "flavour")["t0"]:
        salt_box(c, px + 40, py + 20, tilt, 0.9)
    if pouring and tilt < -1.0:                                          # a stream of salt grains into the pot
        R = random.Random(7)
        for i in range(30):
            q = (s.T * 2.5 + R.random()) % 1
            gx = lerp(px + 110, POTX - 10, q) + R.uniform(-8, 8); gy = lerp(py - 30, TOP - 112, q)
            c.rectangle(gx, gy, 6, 6); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgba(*INK, 0.6); c.set_line_width(1); c.stroke()
    if pr["t0"] + 1.0 <= t < pr["t0"] + 2.3:
        word_pop(c, "FIZZ!", POTX + 60, TOP - 300, prog(t, pr["t0"] + 1.0, pr["t0"] + 2.3), size=90, col=(0.70, 0.90, 1.0))

def salt_cube(c, x, y, r):
    c.move_to(x - r, y - r * 0.4); c.line_to(x, y - r); c.line_to(x + r, y - r * 0.4); c.line_to(x + r, y + r * 0.6); c.line_to(x, y + r)
    c.line_to(x - r, y + r * 0.6); c.close_path(); fill_stroke(c, (1, 1, 1), lw=4)
    c.move_to(x - r, y - r * 0.4); c.line_to(x, y + 0.2 * r); c.line_to(x + r, y - r * 0.4); c.move_to(x, y + 0.2 * r); c.line_to(x, y + r)
    c.set_source_rgba(*INK, 0.5); c.set_line_width(2.5); c.stroke()

def draw_grains(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.62, 0.84, 0.94); c.fill()
    for i, (gx, gy) in enumerate(((160, 330), (330, 360), (500, 320))):
        salt_cube(c, x0 + gx, y0 + gy, 46)
        for k in range(5):                                               # bubbles start on the grain and rise
            q = (s.T * 0.8 + k / 5 + i * 0.3) % 1
            bx = x0 + gx + 30 * math.sin(k * 2.1 + i); by = y0 + gy - 50 - 230 * q
            c.arc(bx, by, 8 + 10 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * (1 - q * 0.6)); c.fill_preserve()
            c.set_source_rgba(*INK, 0.6 * (1 - q * 0.6)); c.set_line_width(3); c.stroke()
    label(c, "SALT GRAINS", x0 + PW / 2, y0 + 420, 34)

def draw_higher(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.97, 1.0); c.fill()
    W2.thermometer(c, x0 + 190, y0 + 300, 0.86, "WATER", (0.86, 0.20, 0.16))
    a = ease(P(s, "higher", 1.2, 1.8))
    grouped(c, a, lambda: W2.thermometer(c, x0 + 470, y0 + 300, 0.9, "SALTY WATER", (0.86, 0.20, 0.16)))
    label(c, "100 °C", x0 + 190, y0 + 80, 32)
    label(c, "A TINY BIT HIGHER", x0 + 470, y0 + 80, 30, a=a, col=(0.86, 0.12, 0.16))

def draw_flavour(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    pot(c, x0 + 220, y0 + 330, open_=True, boil=0.4, T=s.T)
    c.save(); c.translate(x0 + 330, y0 + 150); c.rotate(0.5)                # a spoonful of salt
    rrect(c, 0, -8, 150, 16, 8); fill_stroke(c, (0.80, 0.82, 0.86), lw=4); ell(c, -10, 0, 34, 22); fill_stroke(c, (0.80, 0.82, 0.86), lw=4)
    for k in range(5): c.rectangle(-26 + 9 * k, -10 - 4 * (k % 2), 7, 7); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    label(c, "LESS THAN 1 °C", x0 + 480, y0 + 300, 34, col=(0.86, 0.12, 0.16))
    label(c, "FOR FLAVOUR, NOT SPEED", x0 + PW / 2, y0 + 410, 36)

# ---------- 5 honey never goes bad (kitchen)
BOWLX = ISX + 40
def w_honey(c, s):
    camx, zoom = cam_base(s, 60, 1.0 + 0.05 * ease(P(s, "warm", 0.6, 1.2)) * (1 - ease(P(s, "dry", 0.0, 0.6))))
    return camx, zoom, lambda: _w_honey(c, s)

def _w_honey(c, s):
    t = s.t; fd, wm = B_(s, "find"), B_(s, "warm")
    island(c)
    kiki(c, s, KX, look=(1, 0), pose="point" if during(s, "warm") and t < wm["t0"] + 1.0 else None)
    bowl_a = ease(P(s, "warm", 0.0, 0.5))
    if bowl_a > 0:
        steam(c, BOWLX, TOP - 80, s.T, 0.6 * bowl_a, n=5, h=140)
    move = ease(P(s, "warm", 0.3, 1.0))
    crys = 1.0 - ease(P(s, "warm", 1.2, 3.4))
    shine = P(s, "golden", 0.0, 1.4)
    if move <= 0:
        windup = ease(P(s, "find", fd["t1"] - fd["t0"] - 1.2, fd["t1"] - fd["t0"] - 0.2))
        pose = "wave" if windup > 0.5 else "up"
        bruno(c, s, BK, look=(1, -0.4), pose=pose)
        px, py = paw(s, BK, pose)
        honey_jar(c, px + 10, py + 52, 0.8, crys=crys)
    else:
        bruno(c, s, BK, look=(1, 0.2), pose="rest", mood="happy")
        px, py = paw(s, BK, "up")
        jx = lerp(px + 10, BOWLX, move); jy = lerp(py + 52, TOP - 40, move) - 90 * math.sin(math.pi * move)
        honey_jar(c, jx, jy, lerp(0.8, 0.62, move), crys=crys, shine=shine)
    if bowl_a > 0:
        c.save(); c.push_group(); warm_bowl(c, BOWLX, TOP + 2, s.T); c.pop_group_to_source(); c.paint_with_alpha(bowl_a); c.restore()
    if during(s, "machine"):
        for k in range(3):
            ang = s.T * 3 + k * 2.1
            IZ_star(c, BOWLX + 120 * math.cos(ang), TOP - 140 + 40 * math.sin(ang), 16)

def draw_dry(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.99, 0.94, 0.78); c.fill()
    c.rectangle(x0, y0 + 230, PW, PH - 230); c.set_source_rgb(*HONEY); c.fill()
    c.move_to(x0, y0 + 230)
    for k in range(9): c.curve_to(x0 + 40 + 80 * k, y0 + 210, x0 + 50 + 80 * k, y0 + 250, x0 + 80 + 80 * k, y0 + 230)
    c.set_source_rgba(*INK, 0.6); c.set_line_width(4); c.stroke()
    q = ease(P(s, "dry", 1.4, 3.6))
    germ(c, x0 + 330, y0 + 250 + 10 * q, 46 * (1 - 0.45 * q), k=0, T=s.T * (1 - q), sad=q > 0.3)
    label(c, "VERY LITTLE WATER", x0 + PW / 2, y0 + 80, 36)
    label(c, "A BIT ACIDIC", x0 + PW / 2, y0 + 136, 32, col=(0.62, 0.36, 0.06))
    label(c, "GERMS DRY OUT", x0 + PW / 2, y0 + 410, 36, a=q, col=(1, 1, 1))

def draw_bees(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.92, 0.97, 0.88); c.fill()
    bee(c, x0 + 160 + 20 * math.sin(s.T * 2), y0 + 200 + 16 * math.sin(s.T * 3), 2.0, s.T)
    arrow(c, x0 + 250, y0 + 200, x0 + 360, y0 + 200)
    rrect(c, x0 + 370, y0 + 120, 240, 70, 30); fill_stroke(c, (1, 1, 1), lw=5); label(c, "ENZYME", x0 + 490, y0 + 172, 38, col=(0.62, 0.36, 0.06))
    a = ease(P(s, "bees", 2.2, 2.8))
    grouped(c, a, lambda: (arrow(c, x0 + 490, y0 + 200, x0 + 490, y0 + 260), label(c, "HYDROGEN PEROXIDE", x0 + 440, y0 + 310, 34),
                           label(c, "= A GERM FIGHTER", x0 + 440, y0 + 360, 30, col=(0.10, 0.62, 0.30))))

def pyramid(c, x, y, w, h, a=1.0):
    c.move_to(x - w / 2, y); c.line_to(x, y - h); c.line_to(x + w / 2, y); c.close_path(); fill_stroke(c, (0.92, 0.76, 0.46), lw=6, alpha=a)
    c.move_to(x, y - h); c.line_to(x + w * 0.12, y); c.set_source_rgba(0.76, 0.58, 0.32, a); c.set_line_width(4); c.stroke()
    for k in range(1, 5):
        yy = y - h * k / 5; hw = w / 2 * (1 - k / 5)
        c.move_to(x - hw, yy); c.line_to(x + hw, yy)
    c.set_source_rgba(0.76, 0.58, 0.32, a); c.set_line_width(3); c.stroke()

def clay_pot(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-20, -100); c.line_to(20, -100); c.curve_to(70, -70, 60, 0, 0, 0); c.curve_to(-60, 0, -70, -70, -20, -100); c.close_path()
    fill_stroke(c, (0.74, 0.40, 0.24), lw=5)
    c.move_to(-46, -50); c.line_to(46, -50); c.set_source_rgba(0.95, 0.85, 0.60, 0.8); c.set_line_width(5); c.stroke()
    c.restore()

def draw_tomb(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.86, 0.60); c.fill()
    c.arc(x0 + 560, y0 + 90, 46, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.84, 0.30), lw=5)
    c.rectangle(x0, y0 + 330, PW, PH - 330); c.set_source_rgb(0.90, 0.72, 0.44); c.fill()
    pyramid(c, x0 + 240, y0 + 340, 400, 260)
    q = ease(P(s, "tomb", 1.4, 2.4))
    if q > 0:
        rrect(c, x0 + 190, y0 + 250, 110 * q + 1, 80, 8); c.set_source_rgba(0.30, 0.18, 0.10, q); c.fill()
        c.save(); rrect(c, x0 + 190, y0 + 250, 110 * q + 1, 80, 8); c.clip()
        clay_pot(c, x0 + 222, y0 + 326, 0.55); clay_pot(c, x0 + 270, y0 + 326, 0.45); c.restore()
        IZ_star(c, x0 + 300, y0 + 250, 14, a=q)
    a = ease(P(s, "tomb", 3.0, 3.6))
    label(c, "ANCIENT EGYPT", x0 + 240, y0 + 400, 36)
    label(c, "THOUSANDS", x0 + 520, y0 + 260, 40, a=a, col=(0.62, 0.20, 0.10))
    label(c, "OF YEARS OLD", x0 + 520, y0 + 306, 34, a=a, col=(0.62, 0.20, 0.10))

def draw_lid(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    honey_jar(c, x0 + 180, y0 + 320, 1.3)
    c.arc(x0 + 280, y0 + 100, 34, 0, 2 * math.pi); fill_stroke(c, (0.10, 0.62, 0.30), lw=5)
    c.move_to(x0 + 264, y0 + 100); c.line_to(x0 + 276, y0 + 114); c.line_to(x0 + 298, y0 + 86); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    a = ease(P(s, "lid", 1.6, 2.2))
    def rhs():
        honey_jar(c, x0 + 480, y0 + 320, 1.3, lid=False)
        for k in range(3):
            q = (s.T * 0.9 + k / 3) % 1
            C.tear_drop(c, x0 + 440 + 40 * k, y0 + 60 + 90 * q, 1.0, a=1 - q)
        PO.red_x(c, x0 + 590, y0 + 100, 30)
    grouped(c, a, rhs)
    label(c, "SEALED: KEEPS", x0 + 180, y0 + 410, 32, col=(0.10, 0.62, 0.30))
    label(c, "WATER IN: GOES OFF", x0 + 480, y0 + 410, 32, a=a, col=(0.86, 0.12, 0.16))

# ---------- 6 one bad apple spoils the bunch (meadow)
BAX = 1330                                                             # the basket
APPLES = [(-80, -128), (-26, -132), (28, -130), (82, -126), (-54, -160), (2, -166), (56, -158), (-24, -194), (30, -192)]
BAD0 = 5                                                               # the bad apple (top middle)
def w_apple(c, s):
    camx, zoom = cam_base(s, 40, 1.0 + 0.05 * ease(P(s, "days", 2.4, 3.0)) * (1 - ease(P(s, "gas", 0.0, 0.6))))
    return camx, zoom, lambda: _w_apple(c, s)

def apple_bad(s, i):
    d = math.hypot(APPLES[i][0] - APPLES[BAD0][0], APPLES[i][1] - APPLES[BAD0][1])
    if i == BAD0: return 1.0
    return ease(P(s, "days", 0.4 + d / 110 * 0.9, 1.2 + d / 110 * 0.9))

def _w_apple(c, s):
    t = s.t; dy, to = B_(s, "days"), B_(s, "takeout")
    kiki(c, s, KX, look=(1, 0))
    basket(c, BAX, GY)
    gone = P(s, "takeout", 0.5, 1.4)
    for i, (ax, ay) in enumerate(APPLES):
        bad = apple_bad(s, i)
        if i == BAD0 and gone > 0:
            if gone >= 1: continue
            ax2 = lerp(ax, 700, gone); ay2 = ay - 380 * math.sin(math.pi * gone) + 260 * gone * gone
            apple(c, BAX + ax2, GY + ay2, 30, bad=bad, rot=gone * 6, seed=i); continue
        apple(c, BAX + ax, GY + ay, 30, bad=bad, seed=i, rot=0.1 * math.sin(i))
    basket(c, BAX, GY, front=True)
    if after(s, "days", 2.0) and t < B_(s, "gas")["t0"] + 1:              # fruit flies buzz over the bad bunch
        for k in range(4):
            ang = s.T * 4 + k * 1.6
            fx, fy = BAX + 90 * math.cos(ang), GY - 250 + 30 * math.sin(ang * 1.3)
            c.arc(fx, fy, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
            ell(c, fx - 3, fy - 6, 5, 3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    pose = "up" if during(s, "takeout") and t < to["t0"] + 0.6 else None
    look = (1, 0.3) if t < B_(s, "allbad")["t1"] else (-1, 0)
    bruno(c, s, BX, look=look, pose=pose, mood="sad" if during(s, "days") and t > dy["t0"] + 2.2 else None)
    da = ease(P(s, "days", 0.0, 0.3)) * (1 - ease(prog(t, B_(s, "allbad")["t1"] - 0.3, B_(s, "allbad")["t1"])))
    if da > 0:                                                           # a day counter with a sun/moon dial
        day = 1 + int(6 * prog(t, dy["t0"] + 0.3, dy["t1"] - 0.2))
        ph = (t - dy["t0"]) * 2.3
        rrect(c, 170, 250, 260, 200, 30); c.set_source_rgba(1, 1, 1, 0.95 * da); c.fill_preserve(); c.set_source_rgba(*INK, da)
        c.set_line_width(7); c.stroke()
        day_phase = (ph % (2 * math.pi)) < math.pi
        c.save(); rrect(c, 182, 262, 236, 96, 20); c.clip()
        c.rectangle(182, 262, 236, 96); c.set_source_rgba(*((0.55, 0.80, 0.98) if day_phase else (0.16, 0.20, 0.42)), da); c.fill()
        sx, sy = 300 + 80 * math.cos(math.pi + (ph % math.pi)), 352 + 70 * math.sin(math.pi + (ph % math.pi))
        c.arc(sx, sy, 22, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.84, 0.30) if day_phase else (0.96, 0.95, 0.84), lw=4, alpha=da)
        c.restore()
        label(c, "DAY %d" % day, 300, 430, 60, a=da, col=INK)

def draw_gas(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.94, 0.98, 0.90); c.fill()
    apple(c, x0 + 150, y0 + 260, 70, bad=0.7, seed=3)
    q = ease(P(s, "gas", 1.4, 4.0))
    for k in range(3):                                                   # wavy ethylene lines
        yy = y0 + 220 + 40 * k
        c.move_to(x0 + 240, yy)
        for i in range(6): c.curve_to(x0 + 260 + 30 * i, yy - 14, x0 + 270 + 30 * i, yy + 14, x0 + 280 + 30 * i, yy)
        c.set_source_rgba(0.62, 0.70, 0.20, 0.9); c.set_line_width(5); c.stroke()
    for i, (ax, ay) in enumerate(((480, 210), (560, 300))):
        apple(c, x0 + ax, y0 + ay, 46, bad=0.6 * q, seed=i)
        if q < 0.3:
            c.save(); ell(c, x0 + ax, y0 + ay, 50, 50); c.set_source_rgba(0.55, 0.80, 0.30, 0.6 * (1 - q / 0.3)); c.fill(); c.restore()
    label(c, "ETHYLENE GAS", x0 + 370, y0 + 80, 36, col=(0.40, 0.50, 0.10))
    label(c, "RIPEN FASTER, THEN GO SOFT", x0 + PW / 2, y0 + 410, 32, a=q)

def draw_mould(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.96, 0.96, 0.92); c.fill()
    q = ease(P(s, "mould", 0.6, 3.2))
    apple(c, x0 + 250, y0 + 250, 90, bad=1.0, seed=2)
    apple(c, x0 + 420, y0 + 260, 90, bad=0.8 * q, seed=5)
    R = random.Random(8)
    for i in range(int(30 * (0.4 + 0.6 * q))):                           # fuzzy mould spots spreading across the touch point
        px = x0 + 280 + R.uniform(-60, 60 + 120 * q); py = y0 + 240 + R.uniform(-60, 60)
        c.arc(px, py, R.uniform(5, 11), 0, 2 * math.pi); c.set_source_rgba(0.88, 0.92, 0.86, 0.85); c.fill()
    label(c, "MOULD SPREADS BY TOUCH", x0 + PW / 2, y0 + 410, 34)

def draw_tryit(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    q = ease(P(s, "tryit", 1.8, 3.4))
    avocado(c, lerp(x0 + 160, x0 + 300, q), y0 + 260, 1.3)
    banana(c, lerp(x0 + 520, x0 + 370, q), y0 + 290, 1.2, rot=-0.3)
    paper_bag(c, x0 + 330, y0 + 340, 300 * q + 1, 260, a=0.9 * q)
    if q >= 1: wisps(c, x0 + 360, y0 + 220, x0 + 300, y0 + 180, s.T, 1.0, n=5, r=14)
    label(c, "AVOCADO + BANANA", x0 + PW / 2, y0 + 80, 36)
    label(c, "RIPENS FASTER", x0 + PW / 2, y0 + 410, 36, a=ease(P(s, "tryit", 4.0, 4.6)), col=(0.10, 0.62, 0.30))

# ---------- 7 spinach makes you super strong (day)
DBX = 1430
def w_spinach(c, s):
    t = s.t; lf = B_(s, "lift")
    zoom = 1.0 + 0.06 * ease(prog(t, lf["t0"] + 1.5, lf["t0"] + 2.0)) * (1 - ease(prog(t, B_(s, "where")["t1"], B_(s, "where")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_spinach(c, s)

def _w_spinach(c, s):
    t = s.t; lf = B_(s, "lift")
    kiki(c, s, KX, look=(1, 0))
    q_eat = P(s, "lift", 0.0, 0.8); q_flex = P(s, "lift", 0.8, 1.5); q_walk = P(s, "lift", 1.5, 2.0)
    q_strain = P(s, "lift", 2.0, 2.9); q_fall = P(s, "lift", 2.9, 3.3)
    back_q = ease(P(s, "where", 0.0, 0.8))
    shake = 4 * math.sin(s.T * 50) * (q_strain > 0 and q_strain < 1)
    dumbbell(c, DBX, GY, lift=10 * math.sin(math.pi * q_strain) if q_strain < 1 else 0, shake=shake)
    if t < lf["t0"]:
        bruno(c, s, BX, look=(1, -0.2), pose="present"); px, py = paw(s, BX); spinach_bowl(c, px + 62, py + 34); return
    if t < lf["t0"] + 1.5:
        pose = "up" if q_eat < 1 else "both_up"
        bruno(c, s, BX, look=(0, -0.5) if q_eat < 1 else (1, 0), pose=pose, mood="excited")
        if q_eat < 1:
            px, py = paw(s, BX, "up"); spinach_bowl(c, px + 60 - 90 * q_eat, py + 10 + 52 * q_eat, full=1 - q_eat, rot=-0.9 * q_eat)
        else:                                                            # a hopeful flex: tiny bumps pop up and that's it
            for side in (-1, 1):
                ax, ay = paw(s, BX, "both_up", side=side)
                c.arc(ax - side * 50, ay + 40, 6 + 10 * math.sin(math.pi * q_flex), 0, 2 * math.pi); fill_stroke(c, IZ.TAN, lw=4)
        return
    if t < lf["t1"]:
        x = lerp(BX, DBX - 230, ease(q_walk))
        rot = -0.9 * ease(q_fall)
        mood = "panic" if q_strain > 0 else "excited"
        bruno(c, s, x, look=(1, 0.4), pose="present" if q_strain > 0 else None, rot=rot + 0.05 * math.sin(s.T * 40) * (0 < q_strain < 1),
              mood=mood, jump=-20 * math.sin(math.pi * q_fall))
        if 0 < q_strain < 1:
            for k in range(3):
                q = (s.T * 2 + k / 3) % 1
                C.tear_drop(c, x + 100 + 20 * k, GY - 320 + 60 * q, 0.6, a=1 - q)
        if q_fall > 0: stars_over(c, x, GY - 360, t, lf["t0"] + 3.0)
        return
    x = lerp(DBX - 230, BX, back_q)
    bruno(c, s, x, look=(-1, 0) if t >= B_(s, "vits")["t0"] else (1, 0.2), pose="both_up" if during(s, "play") else None)

def draw_vits(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.93, 0.98, 0.90); c.fill()
    for i, (lx, ly, r, rot) in enumerate(((200, 260, 90, -0.4), (320, 230, 110, 0.1), (450, 270, 90, 0.5))):
        leafy(c, x0 + lx, y0 + ly, r, rot)
    for i, (lab, bx) in enumerate((("VITAMINS", 190), ("MINERALS", 470))):
        a = ease(P(s, "vits", 0.8 + 1.2 * i, 1.3 + 1.2 * i))
        rrect(c, x0 + bx - 120, y0 + 360, 240, 64, 30); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a)
        c.set_line_width(5); c.stroke(); label(c, lab, x0 + bx, y0 + 408, 38, a=a, col=(0.10, 0.50, 0.24))

def arm_icon(c, x, y, k):
    c.save(); c.translate(x, y)
    c.move_to(-90, 40); c.line_to(-10, 40); c.curve_to(10, -10 - 40 * k, 50, -10 - 40 * k, 50, -70)
    c.set_source_rgb(*INK); c.set_line_width(56); c.set_line_cap(1); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*IZ.TAN); c.set_line_width(42); c.stroke()
    c.arc(10, -6 - 26 * k, 18 + 26 * k, math.pi, 2 * math.pi); fill_stroke(c, IZ.TAN_HI, lw=5)
    c.restore()

def draw_slowly(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    q = ease(P(s, "slowly", 0.6, 5.0))
    for i, lab in enumerate(("EXERCISE", "GOOD FOOD", "REST")):
        a = ease(P(s, "slowly", 2.4 + 0.7 * i, 2.8 + 0.7 * i))
        label(c, lab, x0 + 140, y0 + 150 + 70 * i, 36, a=a, col=(0.20, 0.46, 0.80))
    arm_icon(c, x0 + 450, y0 + 250, q)
    label(c, "WEEK %d" % (1 + int(11 * q)), x0 + 450, y0 + 380, 34)

def draw_iron(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.97, 1.0); c.fill()
    leafy(c, x0 + 140, y0 + 230, 110, -0.2)
    q = P(s, "iron", 1.0, 4.4)
    rrect(c, x0 + 360, y0 + 120, 220, 220, 40); fill_stroke(c, (1.0, 0.86, 0.84), lw=5)
    label(c, "YOUR BODY", x0 + 470, y0 + 100, 30)
    for i in range(10):                                                  # iron dots: only a couple get in
        qi = clamp(q * 1.6 - i * 0.06)
        inside = i in (2, 6)
        ex = x0 + 400 + 30 * (i % 5) if inside else x0 + 630
        px = lerp(x0 + 140 + 20 * math.sin(i), ex, qi); py = lerp(y0 + 220 + 8 * i, y0 + 200 + 12 * i, qi)
        if not inside and qi >= 1: continue
        c.arc(px, py, 12, 0, 2 * math.pi); fill_stroke(c, (0.50, 0.52, 0.58), lw=3)
    label(c, "IRON", x0 + 140, y0 + 380, 36)
    label(c, "ONLY A LITTLE GETS IN", x0 + 470, y0 + 390, 30, a=ease(P(s, "iron", 3.0, 3.6)), col=(0.86, 0.12, 0.16))

def orange_slice(c, x, y, r):
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.62, 0.12), lw=5)
    c.arc(x, y, r * 0.84, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.80, 0.36); c.fill()
    for k in range(8):
        ang = k * math.pi / 4; c.move_to(x, y); c.line_to(x + r * 0.84 * math.cos(ang), y + r * 0.84 * math.sin(ang))
    c.set_source_rgb(1.0, 0.94, 0.80); c.set_line_width(4); c.stroke()

def draw_vitc(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    leafy(c, x0 + 170, y0 + 230, 100, -0.2)
    label(c, "+", x0 + 330, y0 + 260, 90)
    a = ease(P(s, "vitc", 2.0, 2.6))
    grouped(c, a, lambda: (orange_slice(c, x0 + 480, y0 + 230, 90), label(c, "VITAMIN C", x0 + 480, y0 + 380, 38, col=(0.86, 0.46, 0.06))))
    label(c, "SPINACH", x0 + 170, y0 + 380, 38, col=(0.10, 0.50, 0.24))
    label(c, "MORE IRON GETS IN", x0 + PW / 2, y0 + 70, 34, a=ease(P(s, "vitc", 4.0, 4.6)), col=(0.10, 0.62, 0.30))

# ---------- 8 milk beats water for spicy food (kitchen)
GLX = ISX + 80                                                         # water glass on the island
def w_milk(c, s):
    t = s.t; fi = B_(s, "fire")
    zoom = 1.0 + 0.07 * ease(prog(t, fi["t0"] + 0.9, fi["t0"] + 1.3)) * (1 - ease(prog(t, B_(s, "milk")["t1"], B_(s, "milk")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_milk(c, s)

def _w_milk(c, s):
    t = s.t; fi, wo, mk = B_(s, "fire"), B_(s, "worse"), B_(s, "milk")
    island(c)
    kiki(c, s, KX, look=(1, 0), pose="present" if during(s, "milk") and t < mk["t0"] + 0.4 else None)
    flame = 0.0
    if t >= fi["t0"]:
        flame = 0.45 * ease(P(s, "fire", 0.9, 1.3))
        flame = max(flame, ease(P(s, "fire", 2.0, 2.6)))
        flame *= (1 - ease(P(s, "milk", 0.9, 1.3)))
    red = (ease(P(s, "fire", 0.5, 0.9)) if t >= fi["t0"] else 0.0) * (1 - ease(P(s, "milk", 1.0, 1.6)))
    water_q = P(s, "fire", 1.4, 2.0)
    milk_fly = P(s, "milk", 0.0, 0.6); milk_drink = P(s, "milk", 0.6, 1.2)
    if water_q <= 0: glass(c, GLX, TOP + 2, 0.9, 0.85)
    pose = "up" if (0 < water_q < 1 or 0 < milk_drink < 1) else ("both_up" if flame > 0.3 else "present")
    mood = "panic" if flame > 0.3 else ("happy" if after(s, "milk", 1.3) else None)
    jump = -24 * abs(math.sin(s.T * 9)) if during(s, "worse") else 0.0
    bruno(c, s, BK, look=(1, 0) if t < fi["t0"] else (0, -0.3), pose=pose, mood=mood, jump=jump)
    if red > 0:                                                          # face turns red, steam from the ears
        hy = GY + jump - 232 + bob(s)
        c.save(); c.arc(BK, hy, 88, 0, 2 * math.pi); c.clip()
        lvl = hy + 92 - 190 * red
        g = cairo.LinearGradient(0, lvl - 30, 0, lvl + 40); g.add_color_stop_rgba(0, 0.95, 0.20, 0.15, 0.0); g.add_color_stop_rgba(1, 0.95, 0.20, 0.15, 0.42)
        c.rectangle(BK - 100, lvl - 30, 200, 300); c.set_source(g); c.fill(); c.restore()
        for sgn in (-1, 1): steam(c, BK + sgn * 100, GY + jump - 300, s.T, red, n=3, spread=10, h=90)
    mx, my = mouth_pt(s, BK, jump)
    flames(c, mx + 30, my, flame, s.T)
    px, py = paw(s, BK, "present")
    if t < fi["t0"] + 0.2:
        q = P(s, "fire", 0.0, 0.2)
        chili(c, lerp(px, mx + 10, q), lerp(py - 6, my, q), 0.8, rot=-0.4)
    if 0 < water_q < 1:
        gx, gy = paw(s, BK, "up")
        glass(c, gx - 40 * water_q, gy - 20, 0.9, 0.85 * (1 - water_q), rot=-1.4 * ease(water_q))
    if milk_fly > 0 and milk_drink < 1:
        if milk_fly < 1:
            gx = lerp(KX + 120, BK + 150, ease(milk_fly)); gy = lerp(GY - 160, GY - 230, milk_fly) - 140 * math.sin(math.pi * milk_fly)
            glass(c, gx, gy, 0.9, 0.85, MILK, rot=milk_fly * 2 * math.pi)
        else:
            gx, gy = paw(s, BK, "up")
            glass(c, gx - 40 * milk_drink, gy - 20, 0.9, 0.85 * (1 - milk_drink), MILK, rot=-1.4 * ease(milk_drink))
    if mk["t0"] + 1.2 <= t < mk["t0"] + 2.2:
        dust(c, mx + 60, my + 10, t, mk["t0"] + 1.2, mk["t0"] + 1.5, 7, col=(0.96, 0.96, 0.96))
    if after(s, "milk", 1.2):
        c.save(); ell(c, mx, my - 12, 36, 9); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()      # milk moustache

def draw_caps(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.62, 0.84, 0.94); c.fill()
    chili(c, x0 + 130, y0 + 120, 1.4, rot=0.3)
    R = random.Random(4)
    q = P(s, "caps", 2.4, 6.0)
    for i in range(9):                                                   # orange oily drops that won't mix, just drift about
        px = x0 + 260 + R.uniform(0, 320) + 40 * math.sin(s.T * 1.5 + i) * q; py = y0 + 160 + R.uniform(0, 200) + 30 * math.cos(s.T + i) * q
        c.arc(px, py, R.uniform(14, 24), 0, 2 * math.pi); fill_stroke(c, (0.98, 0.56, 0.16), lw=4)
    label(c, "CAPSAICIN", x0 + 420, y0 + 110, 40, col=(0.86, 0.30, 0.06))
    label(c, "+ WATER = DOESN'T MIX", x0 + PW / 2, y0 + 410, 36, col=(1, 1, 1))

def casein_blob(c, x, y, r, open_, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    m = 0.6 * open_
    c.move_to(0, 0); c.arc(0, 0, r, m, 2 * math.pi - m); c.close_path(); fill_stroke(c, (0.99, 0.99, 0.96), lw=5)
    c.arc(r * 0.1, -r * 0.5, r * 0.14, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()

def draw_casein(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.96, 0.95, 0.90); c.fill()
    for i in range(3):
        q = ease(P(s, "casein", 0.6 + 0.8 * i, 1.4 + 0.8 * i))
        cx, cy = x0 + 130 + 190 * i, y0 + 230
        if q < 1:
            c.arc(cx + 80 - 60 * q, cy, 18, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.56, 0.16), lw=4)
        casein_blob(c, cx, cy, 50, abs(math.sin(math.pi * q * 2)) if q < 1 else 0.15)
    label(c, "CASEIN", x0 + PW / 2, y0 + 90, 44, col=(0.20, 0.46, 0.80))
    label(c, "GRABS THE CAPSAICIN", x0 + PW / 2, y0 + 400, 36)

def draw_yogurt(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    for (bx, col) in ((200, (0.88, 0.48, 0.16)), (460, (0.99, 0.99, 0.96))):
        c.move_to(x0 + bx - 120, y0 + 250); c.curve_to(x0 + bx - 110, y0 + 340, x0 + bx + 110, y0 + 340, x0 + bx + 120, y0 + 250); c.close_path()
        fill_stroke(c, (0.36, 0.56, 0.84), lw=6)
        ell(c, x0 + bx, y0 + 250, 120, 24); fill_stroke(c, col, lw=5)
    chili(c, x0 + 200, y0 + 230, 0.8, rot=0.2)
    for k in range(3): ell(c, x0 + 430 + 30 * k, y0 + 246, 14, 6); fill_stroke(c, (0.60, 0.84, 0.40), lw=2)
    label(c, "SPICY DISH", x0 + 200, y0 + 400, 34, col=(0.86, 0.30, 0.06))
    label(c, "COOL YOGURT", x0 + 460, y0 + 400, 34, col=(0.20, 0.46, 0.80))

# ---------- 9 crusts give you curly hair (kitchen)
def w_crusts(c, s):
    t = s.t; mr = B_(s, "mirror")
    zoom = 1.0 + 0.06 * ease(prog(t, mr["t0"] + 0.9, mr["t0"] + 1.4)) * (1 - ease(prog(t, B_(s, "nocurl")["t1"], B_(s, "nocurl")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_crusts(c, s)

def _w_crusts(c, s):
    t = s.t; mu, mr = B_(s, "munch"), B_(s, "mirror")
    island(c)
    eaten = ease(P(s, "munch", 2.0, 2.8)) * 0.5 + ease(P(s, "mirror", 0.0, 0.7)) * 0.5
    ell(c, ISX - 20, TOP - 6, 110, 18); fill_stroke(c, (0.96, 0.97, 1.0), lw=5)
    n = int(round(7 * (1 - eaten)))
    for i in range(n): crust(c, ISX - 60 + 24 * (i % 4), TOP - 24 - 16 * (i // 4), 0.8, rot=0.3 * math.sin(i))
    kiki(c, s, KX, look=(1, 0))
    mir = ease(P(s, "mirror", 0.8, 1.1)) * (1 - ease(P(s, "follicle", 0.0, 0.4)))
    pose = "up" if (mir > 0) or (during(s, "munch") and t > mu["t0"] + 2.0) else None
    mood = "sad" if during(s, "nocurl") else None
    bruno(c, s, BK, look=(1, -0.3) if mir > 0 else (-1, 0), pose=pose, mood=mood)
    hx, hy = BK + 30, GY - 318 + bob(s)
    cq = ease(P(s, "mirror", 1.5, 1.8)); droop = ease(P(s, "mirror", 2.2, 2.7))
    if t < B_(s, "follicle")["t0"]: curl(c, hx, hy, cq, droop=droop)
    if during(s, "crunchy"):
        px, py = paw(s, BK, "up"); crust(c, px - 30, py - 20, 0.7, rot=0.4)
    if mir > 0:
        px, py = paw(s, BK, "up")
        hand_mirror(c, px + 40, py + 10, rot=-0.25, s=0.9, a=mir)

def draw_follicle(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.90, 0.84); c.fill()
    c.rectangle(x0, y0 + 120, PW, 30); c.set_source_rgb(0.96, 0.78, 0.70); c.fill()
    c.move_to(x0, y0 + 120); c.line_to(x0 + PW, y0 + 120); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    q = ease(P(s, "follicle", 1.0, 2.6))
    c.move_to(x0 + 300, y0 + 120); c.curve_to(x0 + 290, y0 + 220, x0 + 280, y0 + 300, x0 + 300, y0 + 360)
    c.curve_to(x0 + 320, y0 + 390, x0 + 360, y0 + 390, x0 + 380, y0 + 360); c.curve_to(x0 + 400, y0 + 300, x0 + 390, y0 + 220, x0 + 380, y0 + 120)
    fill_stroke(c, (0.98, 0.80, 0.72), lw=5)
    c.arc(x0 + 340, y0 + 360, 26, 0, 2 * math.pi); fill_stroke(c, (0.90, 0.56, 0.50), lw=4)
    c.move_to(x0 + 340, y0 + 340); c.line_to(x0 + 340, y0 + 120 - 90 * q); c.set_source_rgb(0.36, 0.22, 0.12); c.set_line_width(12); c.set_line_cap(1); c.stroke()
    label(c, "FOLLICLE", x0 + 520, y0 + 300, 40, col=(0.62, 0.20, 0.10))
    arrow(c, x0 + 450, y0 + 290, x0 + 395, y0 + 290, col=(0.62, 0.20, 0.10))
    label(c, "SKIN", x0 + 90, y0 + 175, 30)

def draw_shape(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    c.arc(x0 + 170, y0 + 320, 46, 0, 2 * math.pi); fill_stroke(c, (0.36, 0.22, 0.12), lw=5)
    c.move_to(x0 + 170, y0 + 260); c.line_to(x0 + 170, y0 + 80); c.set_source_rgb(0.36, 0.22, 0.12); c.set_line_width(14); c.set_line_cap(1); c.stroke()
    label(c, "ROUND = STRAIGHT", x0 + 170, y0 + 410, 32)
    a = ease(P(s, "shape", 2.6, 3.2))
    def rhs():
        ell(c, x0 + 480, y0 + 320, 66, 30); fill_stroke(c, (0.36, 0.22, 0.12), lw=5)
        curl(c, x0 + 480, y0 + 260, 1.0, col=(0.36, 0.22, 0.12))
        label(c, "FLAT = CURLY", x0 + 480, y0 + 410, 32)
    grouped(c, a, rhs)
    a2 = ease(P(s, "shape", 5.6, 6.2))
    grouped(c, a2, lambda: (rrect(c, x0 + PW / 2 - 170, y0 + 24, 340, 60, 28), fill_stroke(c, (0.36, 0.60, 0.92), lw=5),
                            label(c, "MOSTLY YOUR GENES", x0 + PW / 2, y0 + 68, 32, col=(1, 1, 1))))

def draw_trick(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.96, 0.97, 1.0); c.fill()
    ell(c, x0 + 330, y0 + 330, 200, 34); fill_stroke(c, (0.96, 0.97, 1.0), lw=5)
    for i in range(5): crust(c, x0 + 220 + 55 * i, y0 + 310 - 12 * (i % 2), 1.0, rot=0.3 * math.sin(i))
    speech(c, x0 + PW / 2, y0 + 140, 460, 120, "EAT YOUR CRUSTS!", size=50, col=(0.62, 0.20, 0.10), tail=(0, 1))
    label(c, "STILL GOOD BREAD", x0 + PW / 2, y0 + 420, 34, a=ease(P(s, "trick", 3.4, 4.0)), col=(0.10, 0.62, 0.30))

# ---------- outro (kitchen)
def w_outro(c, s):
    camx, zoom = cam_base(s, 40, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; la, de, fr = B_(s, "last"), B_(s, "drop_end"), B_(s, "fresh")
    island(c); cookie_plate(c, ISX - 40, TOP, n=3 if t < fr["t0"] + 1.8 else 2)
    kiki(c, s, KX, look=(1, 0))
    cx_floor = BK + 240
    if t < la["t0"]:
        bruno(c, s, BK, look=(-1, 0)); return
    if t < de["t0"]:
        bruno(c, s, BK, look=(1, 0.2), pose="present"); px, py = paw(s, BK); cookie(c, px, py - 10, 30); return
    q = P(s, "drop_end", 0.0, 0.4)
    look = (1, 0.6) if t < fr["t0"] + 1.6 else (1, -0.2)
    pose = "both_up" if t < fr["t0"] + 1.8 else "up"
    bruno(c, s, BK, look=look, pose=pose, mood="shock" if t < fr["t0"] + 1.0 else None)
    px, py = paw(s, BK)
    cookie(c, lerp(px, cx_floor, q), lerp(py - 10, FLY - 22, q * q) - 30 * math.sin(math.pi * q), 30, rot=q * 3)
    germs_on(c, s, [(cx_floor - 18, FLY - 44), (cx_floor + 16, FLY - 50), (cx_floor - 2, FLY - 66)], de["t0"] + 0.55, r=13,
             rate=0.2, src=[(cx_floor - 100, FLY - 4), (cx_floor + 110, FLY - 2)], wave_k=1)
    if t >= fr["t0"] + 1.8:                                              # a fresh cookie from the plate
        q2 = ease(prog(t, fr["t0"] + 1.8, fr["t0"] + 2.4))
        ux, uy = paw(s, BK, "up")
        cookie(c, lerp(ISX - 40 + 52, ux, q2), lerp(TOP - 24, uy - 10, q2), 26)

WORLD = {"intro": w_intro, "fivesec": w_fivesec, "onion": w_onion, "pot": w_pot, "salt": w_salt, "honey": w_honey,
         "apple": w_apple, "spinach": w_spinach, "milk": w_milk, "crusts": w_crusts, "outro": w_outro}

def kitchen_overlays(c, s):
    k = s.seg["key"]
    if k == "fivesec":
        card_panel(c, s, "lab", None, "THE TEST", draw_lab)
        card_panel(c, s, "timer", None, "THE RESULT", draw_timer)
        card_panel(c, s, "foods", None, "WHICH FOOD?", draw_foods)
    elif k == "onion":
        card_panel(c, s, "cells", None, "INSIDE AN ONION", draw_cells)
        card_panel(c, s, "tears", None, "WHY YOU CRY", draw_tears)
        card_panel(c, s, "tip", None, "TIP", draw_tip)
    elif k == "pot":
        card_panel(c, s, "boil", None, "THE WATER", draw_boil)
        card_panel(c, s, "mountain", None, "UP A MOUNTAIN", draw_mountain)
        card_panel(c, s, "slow", None, "YOUR BRAIN", draw_slow)
    elif k == "salt":
        card_panel(c, s, "grains", None, "ZOOM IN", draw_grains)
        card_panel(c, s, "higher", None, "BOILING POINT", draw_higher)
        card_panel(c, s, "flavour", None, "WHY COOKS ADD IT", draw_flavour)
    elif k == "honey":
        card_panel(c, s, "dry", None, "WHY GERMS CAN'T GROW", draw_dry)
        card_panel(c, s, "bees", None, "BEE POWER", draw_bees)
        card_panel(c, s, "tomb", "machine", "ANCIENT EGYPT", draw_tomb)
        card_panel(c, s, "lid", None, "THE CATCH", draw_lid)
    elif k == "apple":
        card_panel(c, s, "gas", None, "THE GAS", draw_gas)
        card_panel(c, s, "mould", None, "MOULD", draw_mould)
        card_panel(c, s, "tryit", None, "TRY IT", draw_tryit)
    elif k == "spinach":
        card_panel(c, s, "vits", None, "SPINACH", draw_vits)
        card_panel(c, s, "slowly", None, "HOW MUSCLES GROW", draw_slowly)
        card_panel(c, s, "iron", None, "THE IRON", draw_iron)
        card_panel(c, s, "vitc", None, "TIP", draw_vitc)
    elif k == "milk":
        card_panel(c, s, "caps", None, "THE HEAT", draw_caps)
        card_panel(c, s, "casein", None, "MILK", draw_casein)
        card_panel(c, s, "yogurt", None, "YOGURT TOO", draw_yogurt)
    elif k == "crusts":
        card_panel(c, s, "follicle", None, "UNDER YOUR SKIN", draw_follicle)
        card_panel(c, s, "shape", None, "THE SHAPE", draw_shape)
        card_panel(c, s, "trick", None, "WHY PEOPLE SAY IT", draw_trick)

def kitchen_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno diving for a germ-covered cookie on the chequered kitchen floor: THE 5-SECOND RULE?!"""
    s = E.make_state(30.0, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 80.0, 1.45
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "kitchen", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1180
    bruno(c, s, bx, look=(1, 0.6), mood="panic", pose="both_up", rot=0.35, jump=-40)
    cx = bx + 270
    cookie(c, cx, GY - 26, 34)
    for i, (gx, gy) in enumerate([(-22, -50), (20, -58), (-2, -78), (36, -34)]):
        germ(c, cx + gx, GY + gy, 15, k=i, T=1.0 + i, wave=i == 1)
    c.restore()
    E.paint_layer(c, "kitchen", "front", camx, zoom)
    big_text(c, "THE 5-SECOND", 540, 250, 140, fill=(1, 0.86, 0.3), sw=18)
    big_text(c, "RULE?!", 540, 420, 160, fill=(1, 1, 1), sw=18)
    c.save(); c.translate(1000, 150); c.rotate(math.radians(10))                # a stopwatch sticker
    rrect(c, -100, -100, 200, 200, 30); fill_stroke(c, (1, 1, 1), lw=8); stopwatch(c, 0, 10, 70, 5.0); c.restore()
    c.save(); c.translate(560, 585); c.rotate(math.radians(-4))
    rrect(c, -410, -58, 820, 104, 52); fill_stroke(c, INK, lw=6)
    big_text(c, "KITCHEN SAYINGS: TRUE OR MYTH?", 0, 22, 54, fill=(1, 0.86, 0.3), sw=0); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.VERDICT.update({"MYTH": (("MYTH", "BUSTED!"), (0.86, 0.12, 0.16)), "TRUE": (("TRUE!",), (0.10, 0.62, 0.30)),
                  "MOSTLY_TRUE": (("MOSTLY", "TRUE"), (0.86, 0.55, 0.05)), "MOSTLY_MYTH": (("MOSTLY", "MYTH"), (0.90, 0.38, 0.08))})
E.VERDICT_SHORT.update({"MYTH": "MYTH", "TRUE": "TRUE", "MOSTLY_TRUE": "MOSTLY TRUE", "MOSTLY_MYTH": "MOSTLY MYTH"})
E.CARD_LABELS = ("TRUE", "MYTH")
E.ITEM_WORD = "SAYING"
E.TITLE_TEXT = "IS IT TRUE?"
E.END_SUB = "What kitchen saying does your family swear by?"
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("THE 5-SECOND RULE?", "fivesec"), ("ONIONS MAKE YOU CRY?", "onion"), ("HONEY NEVER GOES BAD?", "honey"),
             ("SPINACH = SUPER STRONG?", "spinach"), ("MILK BEATS WATER?", "milk"), ("CRUSTS = CURLY HAIR?", "crusts")]
E.MONTAGE_ART = montage_kitchen
E.TITLE_SUB = "Kitchen sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = kitchen_overlays
E.FRAME_FILTER = kitchen_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "drop", "grab", "phew", "explain", "travel", "montage", "title", "card", "guess", "drop2", "race", "record",
             "zoom", "lab", "timer", "foods", "magnet", "stamp", "idiom", "tough", "chop", "leak", "cells", "tears", "tip", "tearless", "wash",
             "stare", "wait", "told", "behind", "sneaky", "boil", "mountain", "slow", "bored", "turbo", "pour", "works", "grains", "higher",
             "flavour", "salty", "find", "warm", "golden", "dry", "bees", "tomb", "machine", "lid", "keep", "days", "allbad",
             "gas", "mould", "tryit", "takeout", "bowl", "lift", "where", "vits", "slowly", "iron", "vitc", "play", "pepper", "fire",
             "worse", "milk", "caps", "casein", "yogurt", "hero", "munch", "mirror", "nocurl", "follicle", "shape", "trick",
             "crunchy", "board", "board_fill", "cta", "last", "drop_end", "fresh", "end")
E.TEXTS = dict(
    title="Is the 5-Second Rule Real? Kitchen Sayings Put to the Test 🍪",
    hook=("Is the five-second rule real? Do onions really make you cry, and does honey really never go bad? Can one bad "
          "apple spoil the bunch, and will bread crusts make your hair curly? Kiki and Bruno put nine famous kitchen sayings "
          "to the test: true, or myth? Guess along and keep score!"),
    facts=("Facts checked against the research: the Rutgers five-second-rule study (Miranda & Schaffner, Applied and "
           "Environmental Microbiology, 2016); the onion's tear gas (syn-propanethial-S-oxide); boiling-point elevation by "
           "salt; why honey keeps (low water, acidity, glucose oxidase) and the honey found in ancient Egyptian tombs; "
           "ethylene and fruit ripening; iron absorption from spinach; capsaicin and milk's casein (Penn State, Physiology & "
           "Behavior, 2019); and how hair-follicle shape makes curls."),
    hashtags="#IdiomZoo #kitchen #sciencefacts #funfacts #learnenglish #mythbusting",
    tags=["idiom zoo", "kitchen myths", "five second rule", "5 second rule", "onions make you cry", "a watched pot never boils",
          "salt boiling water", "honey never spoils", "one bad apple", "spinach strong", "milk spicy food", "bread crusts curly hair",
          "true or myth", "food science for kids", "learn english", "fun facts"])

if __name__ == "__main__":
    E.main(sys.argv)
