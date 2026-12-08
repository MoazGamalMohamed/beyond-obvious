# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #8 - "Did Disney Fake the Lemmings? Cartoon Animal Myths Put to the Test" (1920x1080, 30 fps).
Same engine and look as films #1-#7 (film_animal_sayings.py); this file supplies the script, two new Blender sets
("tundra": Arctic tundra with snowy spruces and pointed mountains; "forest": a woodland clearing with pines, oaks, ferns,
toadstools and a fallen log; sets.py), the animals, props, scenes and texts.

Nine animal "facts" that cartoons and films taught us, each checked against the research:
 1 Lemmings jump off cliffs together                       MYTH   The 1958 Disney nature film White Wilderness staged its
   "mass suicide" scene: lemmings were brought in from Manitoba, filmed in Alberta (Bow River near Canmore) and pushed
   off the edge into a river; exposed by a CBC investigation in the early 1980s (Alaska Dept. of Fish and Game, Wildlife
   News; Wikipedia). Real lemmings have population booms; in boom years they disperse, some drown crossing water.
   The film won the Academy Award for Best Documentary Feature.
 2 Elephants are scared of mice                            MOSTLY MYTH   no evidence of a special fear of mice; a sudden
   movement at their feet can startle them. What they flee is bees: King, Douglas-Hamilton & Vollrath, Current Biology
   2007 (Kenya): 16 of 17 resting families left within 80 s of hearing disturbed bees, half within 10 s; beehive fences
   (Save the Elephants) keep elephants out of farms.
 3 Mice love cheese more than anything                     MYTH   mice eat mostly seeds, grains and fruit and like sweet
   foods; strong-smelling cheese can put them off ("mice have evolved almost entirely without cheese", animal
   behaviourist David Holmes, Manchester Metropolitan University, 2006). Pest guides bait traps with peanut butter.
 4 Camels store water in their humps                       MYTH   the hump is fat (San Diego Zoo; Library of Congress
   Everyday Mysteries); it shrinks and flops when the camel goes hungry; water is held in the blood and body; a camel
   can drink up to 20 gallons (~75 L) at a time (Library of Congress).
 5 Opossums play dead when they're scared                  TRUE   thanatosis is involuntary; the opossum goes stiff,
   drools, may release a foul-smelling fluid; it can last four minutes to four hours (Missouri Dept. of Conservation).
 6 Turtles can climb out of their shells                   MYTH   the shell is part of the skeleton: backbone and ribs
   are fused to the carapace; many turtles can pull head and legs in, none can step out.
 7 Some skunks do a handstand before they spray            TRUE   spotted skunks stamp, do a handstand and raise the tail
   as a warning; spraying is a last resort (Virginia DWR); refilling the spray takes days.
 8 Bears raid beehives for the honey                       MOSTLY TRUE   they eat honey AND the brood (eggs, larvae,
   pupae), a protein source (Alaska Dept. of Fish and Game; North American Bear Center); electric fences protect hives
   in bear country (Maryland DNR).
 9 Sloths are so slow that plants grow on them             TRUE   green algae (mostly Trichophilus welckeri) grow in
   sloth hair (Suutari et al., BMC Evolutionary Biology 2010); moths and beetles live in the fur; the green tint may
   help camouflage.
Score: 3 true, 1 mostly true, 1 mostly myth, 4 myths.

  python film_cartoon_myths.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                        # shared props (wires itself in; overridden below)
import film_weather_sayings as W2                     # sfx chain + scarf (wires itself in; overridden below)
import film_phrase_origins as PO                      # word pop / question mark (wires itself in; overridden below)
import film_nursery_rhymes as NR                      # (wires itself in; overridden below)
import film_world_sayings as WS                       # card_panel, text, speech, stars (wires itself in; overridden below)
import film_kitchen_sayings as KS                     # bee, cookie, apple, glass (wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth,
                                 kiki, bruno, burst, dust, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, INK, fill_stroke, dog_bob)
from film_body_sayings import ell, label, arrow
from film_world_sayings import card_panel, text, clock_face, speech, stars_over, grouped, PX, PY, PW, PH
import look_test_ostriches as LT

SLUG = "IdiomZoo_Cartoon_Animal_Myths"

SEGMENTS = [
    dict(key="intro", set="tundra", music="Monkeys_Spinning_Monkeys", chapter="Is it true?", beats=[
        A("open", 0.5),
        B("Kiki! Look! A lemming! And it's heading straight for the cliff!", "panic", act="spot", pad=0.0),
        B("Everybody knows lemmings jump off cliffs! Somebody stop it!", "panic", act="stop", pad=0.0),
        A("turn", 3.4),
        B("Huh. It didn't jump. It's just having a snack.", "shock", act="snack", pad=0.2),
        K("Of course not, Bruno. Real lemmings don't jump off cliffs. But an old nature film made millions of people believe they do.",
          "wise", act="film", pad=0.1),
        B("Wait. A film tricked us?", "shock", act="tricked", pad=0.2),
        K("Today, we're putting nine famous animal myths from cartoons and films to the test.", "wise", act="travel", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="lemming", set="tundra", music="Investigations", n=1, chapter="1. Do lemmings jump off cliffs?",
         saying="LEMMINGS JUMP OFF CLIFFS TOGETHER", board="Lemmings jump off cliffs together", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. Lemmings jump off cliffs together. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I've seen it! Hundreds of lemmings, leaping into the sea, one after another!", "excited", act="reel", pad=0.0),
        A("reel2", 2.4),
        K("That's the film I meant. It was a Disney nature film from 1958, called White Wilderness. It even won an Oscar.",
          "wise", act="oscar", chip="A FAMOUS 1958 NATURE FILM"),
        K("But years later, a Canadian TV investigation found that the famous scene was staged.", "sly", act="staged",
          chip="THE SCENE WAS STAGED"),
        K("The lemmings were brought in from far away, and the filmmakers pushed them over the edge, into a river.",
          "wise", act="pushed", chip="PUSHED, NOT JUMPED"),
        B("That's awful! Poor little guys.", "sad", act="poor", pad=0.2),
        K("In real life, lemming numbers go up and down. In a boom year, there are so many that they spread out to find food.",
          "wise", act="boom", chip="BOOM YEARS: THEY SPREAD OUT"),
        K("Some try to swim across rivers and lakes, and sadly, some drown. But no lemming jumps on purpose.", "wise",
          act="swim", chip="NO LEMMING JUMPS ON PURPOSE"),
        B("So they're explorers, not jumpers!", "happy", act="explorers", pad=0.2),
        K("Exactly. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("But the film made the myth famous. Today, when people follow the crowd without thinking, we say they act like lemmings.",
          "wise", act="idiom", idiom=("like lemmings", "following the crowd without thinking")),
        A("out", 0.9),
    ]),
    dict(key="elephant", set="day", music="Carefree", n=2, chapter="2. Are elephants scared of mice?",
         saying="ELEPHANTS ARE SCARED OF MICE", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number two. Elephants are scared of mice. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Watch this. I brought my little friend, Squeak.", "excited", act="squeak", pad=0.0),
        A("meet", 3.4),
        B("He's not scared at all! They're best friends!", "shock", act="friends", pad=0.2),
        K("Elephants rely on their noses more than their eyes. A sudden scurry near their feet can make them jump, just like it would make you jump.",
          "wise", act="startle", chip="A SURPRISE CAN STARTLE THEM"),
        K("But there's nothing special about mice. What elephants really run from is bees!", "sly", act="bees",
          chip="ELEPHANTS RUN FROM BEES"),
        K("In Kenya, scientists played the sound of angry bees to elephant families resting under trees. Sixteen of the seventeen families got up and left, half of them within ten seconds.",
          "wise", act="study", chip="16 OF 17 FAMILIES LEFT"),
        K("Now farmers hang beehive fences around their fields, to keep hungry elephants away from their crops.", "happy",
          act="fence", chip="BEEHIVE FENCES"),
        B("So the giant's only fear is a tiny bee. Hey, me too!", "panic", act="buzz", pad=0.2),
        K("Not mice, but bees. Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="mouse", set="room", music="Sneaky_Snitch", n=3, chapter="3. Do mice love cheese?",
         saying="MICE LOVE CHEESE MORE THAN ANYTHING", board="Mice love cheese most", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number three. Mice love cheese more than anything. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Every cartoon mouse loves cheese. I've made Squeak a giant cheese feast!", "excited", act="feast", pad=0.0),
        A("choose", 3.6),
        B("He picked the seeds and the apple? But the cartoons said cheese!", "shock", act="chose", pad=0.2),
        K("In the wild, mice mostly eat seeds, grains and fruit. And they love sweet things.", "wise", act="diet",
          chip="SEEDS, GRAINS + SWEET THINGS"),
        K("As one animal expert put it, mice evolved almost entirely without cheese. Strong, smelly cheese can even put them off.",
          "wise", act="putoff", chip="STRONG CHEESE CAN PUT THEM OFF"),
        K("A hungry mouse will nibble almost anything, cheese included. But it's not their favourite.", "sly", act="hungry",
          chip="NOT THEIR FAVOURITE"),
        K("That's why pest experts often use peanut butter as bait, not cheese.", "happy", act="peanut",
          chip="PEANUT BUTTER BEATS CHEESE"),
        B("More cheese for me, then!", "happy", act="morecheese", pad=0.2),
        K("Cartoon mice got it wrong. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="camel", set="dusk", music="Life_of_Riley", n=4, chapter="4. Is there water in a camel's hump?",
         saying="CAMELS STORE WATER IN THEIR HUMPS", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. Camels store water in their humps. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! A camel's hump is a giant water bottle. Listen!", "excited", act="listen", pad=0.0),
        A("knock", 2.6),
        B("No slosh?", "shock", act="noslosh", pad=0.2),
        K("A camel's hump is full of fat, not water.", "wise", act="fat", chip="THE HUMP IS FAT"),
        K("When food is scarce, the camel uses that fat for energy. If it goes hungry for a long time, the hump shrinks, and flops over.",
          "wise", act="flop", chip="NO FOOD? THE HUMP SHRINKS"),
        K("Camels keep their water in their blood and body instead. A thirsty camel can drink up to seventy-five litres at a time.",
          "happy", act="drink", chip="UP TO 75 LITRES AT A TIME"),
        B("Seventy-five litres? That's more than two hundred cans of soda!", "excited", act="cans", pad=0.2),
        K("Fat in the hump, water in the body. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="possum", set="town", music="Quirky_Dog", n=5, chapter="5. Do opossums really play dead?",
         saying="OPOSSUMS PLAY DEAD WHEN THEY'RE SCARED", board="Opossums play dead", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Opossums play dead when they're scared. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nobody is that good an actor. Watch me try.", "happy", act="try", pad=0.0),
        A("flop", 2.6),
        B("Nope. I can't keep a straight face.", "happy", act="giggle", pad=0.2),
        K("Let's ask an expert. Hello there, little opossum!", "happy", act="hello", pad=0.0),
        A("sneeze", 2.6),
        B("Oh no! Did I break it?", "panic", act="broke", pad=0.2),
        K("It's okay! When an opossum gets a big fright, it faints, all by itself. It's not a choice, a bit like fainting from shock.",
          "wise", act="faint", chip="IT'S NOT A CHOICE"),
        K("It goes stiff, drools, and gives off a nasty smell, so a hungry predator thinks it's been dead for a while.",
          "wise", act="smell", chip="STIFF, DROOLY AND SMELLY"),
        K("Most predators lose interest and leave. Minutes later, or even hours later, the opossum wakes up, and wanders off.",
          "happy", act="wake", chip="4 MINUTES TO 4 HOURS"),
        A("wakeup", 2.6),
        B("Best. Actor. Ever!", "excited", act="actor", pad=0.2),
        K("Opossums really do play dead. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("That's why, when someone pretends to be asleep, we say they're playing possum.", "wise", act="idiom",
          idiom=("playing possum", "pretending to be asleep, or hurt")),
        A("out", 0.9),
    ]),
    dict(key="turtle", set="river", music="Wallpaper", n=6, chapter="6. Can turtles leave their shells?",
         saying="TURTLES CAN CLIMB OUT OF THEIR SHELLS", board="Turtles can leave their shells", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Turtles can climb out of their shells. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! In cartoons, turtles hop right out of their shells. Come on out, little buddy!", "excited", act="cartoon",
          pad=0.0),
        A("knock2", 3.0),
        B("He's shy. Maybe he's just not ready yet.", "sad", act="shy", pad=0.2),
        K("Bruno, the shell isn't a house. It's part of the turtle's skeleton.", "wise", act="skeleton",
          chip="THE SHELL IS PART OF ITS SKELETON"),
        K("Its backbone and ribs are joined to the inside of the shell. Taking it off would be like taking off your own ribs.",
          "wise", act="ribs", chip="BACKBONE + RIBS JOINED ON"),
        K("Many turtles can pull their head and legs in to hide. But no turtle can ever step out.", "happy", act="hide",
          chip="IT CAN HIDE, BUT NEVER LEAVE"),
        B("So the shell is his bones, not his backpack!", "happy", act="backpack", pad=0.2),
        K("Exactly. Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="skunk", set="meadow", music="Fluffing_a_Duck", n=7, chapter="7. Do skunks do handstands?",
         saying="SOME SKUNKS DO A HANDSTAND BEFORE THEY SPRAY", board="Skunks do handstands first", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. Some skunks do a handstand before they spray. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Skunks can't do gymnastics. Even I can't do a handstand!", "happy", act="tryhand", pad=0.0),
        A("topple", 2.2),
        A("skunk_in", 2.8),
        B("Whoa! A perfect ten! Wait... what's that smell?", "shock", act="perfect", pad=0.2),
        K("It's true! Spotted skunks really do handstands. When they feel threatened, they stamp their feet, stand on their front paws, and raise their tail.",
          "wise", act="warn", chip="A HANDSTAND WARNING"),
        K("It means: back off, or else! Most of the time the show is enough, and they don't need to spray at all.", "wise",
          act="enough", chip="THE SHOW IS USUALLY ENOUGH"),
        K("Making more spray takes days, so a skunk would rather not waste it.", "sly", act="refill",
          chip="SPRAY TAKES DAYS TO REFILL"),
        B("Message received. I'm backing off. Very. Slowly.", "happy", act="backoff", pad=0.2),
        K("Handstand first, spray later. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="bear", set="forest", music="Monkeys_Spinning_Monkeys", n=8, chapter="8. Do bears raid hives for honey?",
         saying="BEARS RAID BEEHIVES FOR THE HONEY", board="Bears raid hives for honey", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. Bears raid beehives for the honey. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Every cartoon bear loves honey. I'll get us some, bear style!", "excited", act="beartry", pad=0.0),
        A("poke", 2.8),
        B("Bees! Bees! How do bears do this?", "panic", act="how", pad=0.2),
        A("bear_in", 2.6),
        K("Bears do love honey. But they're also after something else in the hive: the baby bees!", "sly", act="larvae",
          chip="THEY EAT THE BABY BEES TOO"),
        K("Bee larvae are packed with protein. Bears put up with lots of stings to get them.", "wise", act="protein",
          chip="PACKED WITH PROTEIN"),
        K("That's why beekeepers in bear country put electric fences around their hives.", "wise", act="efence",
          chip="ELECTRIC FENCES KEEP BEARS OUT"),
        B("Baby bees? No thanks. I'll stick to honey on toast.", "happy", act="toast", pad=0.2),
        K("Honey, plus a crunchy surprise. Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="sloth", set="forest", music="Carefree", n=9, chapter="9. Do plants grow on sloths?",
         saying="SLOTHS ARE SO SLOW THAT PLANTS GROW ON THEM", board="Plants grow on sloths", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number nine. Sloths are so slow that plants grow on them. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nothing is that slow. Not even me on a Sunday morning.", "happy", act="lazy", pad=0.0),
        A("slowturn", 3.4),
        B("Kiki... why is that sloth green?", "shock", act="green", pad=0.2),
        K("It's true! Tiny green algae grow in sloth fur. That's why some sloths look a little green.", "wise",
          act="algae", chip="ALGAE GROWS IN THEIR FUR"),
        K("Sloths move so slowly, and hang so still, that their fur becomes a little garden, with moths and beetles living in it too.",
          "wise", act="garden", chip="A GARDEN ON THEIR BACK"),
        K("The green tint may even help them hide among the leaves.", "happy", act="camo", chip="GREEN CAMOUFLAGE?"),
        B("A garden on your back? I want one!", "excited", act="want", pad=0.2),
        K("Slow enough to grow a garden. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="outro", set="tundra", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, one mostly true, one mostly myth, and four myths. Which one surprised you most? And which animal myth should we test next? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got them all right! Come on, everybody. Follow me!", "excited", act="last", pad=0.0),
        A("follow", 2.6),
        B("Hey! Lemmings are supposed to follow!", "panic", act="hey", pad=0.1),
        K("Myth, remember?", "sly", act="remember", pad=0.4),
        A("end", 3.8),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("swish", 0.1, None)], "spot": [("pop", 0.3, 0.2)], "stop": [("whoosh", 0.2, 0.5)],
    "turn": [("squeak_toy", 1.7, None), ("pop", 2.0, 0.2), ("crunch", 3.0, None)], "snack": [("crunch", 0.5, None)],
    "film": [("click", 0.5, None)], "tricked": [("boing", 0.2, 0.4)], "travel": [("whoosh", 0.4, 0.6)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "reel": [("click", 0.6 + 0.2 * i, None) for i in range(4)], "reel2": [("click", 0.1 + 0.25 * i, None) for i in range(8)] + [("pop", 2.1, 0.3)],
    "oscar": [("sparkle", 0.4, None)], "staged": [("dundun", 0.3, None)], "pushed": [("pop", 0.4, 0.3)], "poor": [("pop", 0.2, 0.2)],
    "boom": [("pop", 0.4 + 0.25 * i, 0.2) for i in range(5)], "swim": [("splash", 0.6, None)], "explorers": [("sparkle", 0.3, None)],
    "squeak": [("squeak_toy", 0.6, None)], "meet": [("squeak_toy", 0.3, None), ("snort", 1.2, 0.8), ("squeak_toy", 2.2, None), ("ding", 2.9, None)],
    "friends": [("sparkle", 0.3, None)], "startle": [("boing", 0.6, 0.4)], "bees": [("flutter", 0.3, 1.6)],
    "study": [("flutter", 0.5, 1.2), ("whoosh", 2.5, 0.6)], "fence": [("pop", 0.4, 0.3)],
    "buzz": [("flutter", 0.0, 1.4), ("boing", 0.5, 0.4)],
    "feast": [("pop", 0.6, 0.2), ("ding", 1.4, None)], "choose": [("squeak_toy", 0.3, None), ("snort", 1.0, 0.5), ("boing", 1.6, 0.3),
                                                                ("squeak_toy", 2.4, None), ("crunch", 2.9, None), ("crunch", 3.2, None)],
    "chose": [("pop", 0.2, 0.2)], "diet": [("pop", 0.4, 0.3)], "putoff": [("fizz", 0.6, 0.8)], "hungry": [("crunch", 1.2, None)],
    "peanut": [("pop", 0.4, 0.3)], "morecheese": [("chomp", 0.6, None)],
    "listen": [("pop", 0.3, 0.2)], "knock": [("bump", 0.4, None), ("bump", 0.8, None), ("bump", 1.2, None), ("crickets", 1.5, 1.0)],
    "noslosh": [("pop", 0.2, 0.2)], "fat": [("pop", 0.4, 0.3)], "flop": [("boing", 2.0, 0.5)], "drink": [("gulp", 1.2 + 0.3 * i, None) for i in range(4)],
    "cans": [("pop", 0.6 + 0.12 * i, 0.15) for i in range(6)],
    "try": [("whoosh", 1.4, 0.4), ("bump", 1.8, None)], "flop": [("boing", 2.0, 0.5)],
    "giggle": [("pop", 0.3, 0.2)], "hello": [("pop", 0.4, 0.2)],
    "sneeze": [("snort", 0.3, 0.6), ("boing", 1.0, 0.5), ("bump", 1.4, None)], "broke": [("pop", 0.2, 0.2)],
    "faint": [("pop", 0.4, 0.3)], "smell": [("fizz", 0.8, 1.0)], "wake": [("tick2", 0.5 + 0.6 * i, None) for i in range(4)],
    "wakeup": [("squeak_toy", 0.6, None), ("swish", 1.4, None)], "actor": [("applause", 0.1, 1.6)],
    "cartoon": [("pop", 0.3, 0.2)], "knock2": [("bump", 0.3, None), ("bump", 0.6, None), ("pop", 1.0, 0.2), ("swish", 2.1, None)],
    "shy": [("pop", 0.2, 0.2)], "skeleton": [("zap", 0.4, None)], "ribs": [("pop", 0.4, 0.3)], "hide": [("swish", 0.8, None), ("swish", 2.6, None)],
    "backpack": [("sparkle", 0.3, None)],
    "tryhand": [("whoosh", 1.6, 0.4)], "topple": [("boing", 0.6, 0.4), ("bump", 1.2, None)],
    "skunk_in": [("pop", 0.4, 0.2), ("bump", 1.2, None), ("bump", 1.5, None), ("whoosh", 1.9, 0.4), ("ding", 2.4, None)],
    "perfect": [("applause", 0.1, 1.0), ("fizz", 1.6, 0.8)], "warn": [("bump", 1.2, None), ("bump", 1.5, None)],
    "enough": [("pop", 0.4, 0.3)], "refill": [("tick2", 0.4 + 0.5 * i, None) for i in range(4)], "backoff": [("tick2", 0.3 + 0.4 * i, None) for i in range(5)],
    "beartry": [("pop", 0.3, 0.2)], "poke": [("pop", 0.5, 0.2), ("flutter", 0.8, 2.0), ("whoosh", 1.2, 0.5), ("whoosh", 1.9, 0.5)],
    "how": [("flutter", 0.0, 1.2)], "bear_in": [("bump", 0.3, None), ("bump", 0.9, None), ("bump", 1.5, None), ("chomp", 2.2, None)],
    "larvae": [("chomp", 0.6, None)], "protein": [("pop", 0.4, 0.3)], "efence": [("zap", 1.0, None)], "toast": [("crunch", 1.2, None)],
    "lazy": [("pop", 0.3, 0.2)], "slowturn": [("crickets", 0.2, 3.0)], "green": [("boing", 0.2, 0.4)],
    "algae": [("pop", 0.4, 0.3)], "garden": [("flutter", 0.8, 1.0)], "camo": [("sparkle", 0.6, None)], "want": [("sparkle", 0.3, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "follow": [("tick2", 0.2 + 0.3 * i, None) for i in range(5)] + [("pop", 1.9, 0.2)], "hey": [("boing", 0.2, 0.4)],
    "end": [("ding", 0.2, None)],
}
sfx = W2.sfx

# ================================================================== palette + layout
RED = (0.88, 0.20, 0.16)
LEAF = (0.30, 0.62, 0.26)
GOLD = (1.0, 0.86, 0.30)
HONEY = (0.98, 0.68, 0.14)
SNOW = (0.97, 0.98, 1.0)
FUR_L, FUR_D, BELLY, PINK = (0.86, 0.62, 0.32), (0.34, 0.25, 0.20), (0.97, 0.88, 0.70), (0.98, 0.66, 0.70)
MOUSE, MOUSE_D = (0.70, 0.70, 0.74), (0.56, 0.56, 0.62)
CHEESE, CHEESE_D, CHEESE_H = (1.0, 0.86, 0.36), (0.98, 0.74, 0.22), (0.90, 0.62, 0.16)
CAMEL, CAMEL_D = (0.86, 0.66, 0.40), (0.72, 0.52, 0.30)
POSS, POSS_D = (0.80, 0.80, 0.82), (0.46, 0.46, 0.50)
SHELL, SHELL_D, SKIN = (0.36, 0.56, 0.30), (0.26, 0.42, 0.22), (0.62, 0.72, 0.42)
SKUNK = (0.16, 0.16, 0.20)
BEAR, BEAR_D, BEAR_M = (0.50, 0.33, 0.20), (0.38, 0.24, 0.15), (0.80, 0.62, 0.44)
SLOTH, SLOTH_D, SLOTH_G = (0.66, 0.58, 0.46), (0.44, 0.36, 0.28), (0.56, 0.66, 0.40)
ARM = {"present": (188, -130), "up": (152, -206), "both_up": (162, -210), "point": (176, -162), "wave": (168, -222),
       "rest": (118, -98)}

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]
def t_of(s, act): return B_(s, act)["t0"]
def P(s, act, a=0.0, b=1.0):
    t0 = t_of(s, act); return prog(s.t, t0 + a, t0 + b)
def after(s, act, a=0.0): return s.t >= t_of(s, act) + a
def bob(s): return dog_bob(s, mouth(s, "bruno"))

def paw(s, x, pose="present", side=1, jump=0.0):
    """Screen position of Bruno's paw (right side by default) for a given arm pose."""
    dx, dy = ARM[pose]
    wig = 6 * math.sin(s.T * 6 + 92 * side) if pose in ("up", "both_up", "wave") else 0
    return x + side * dx, GY + jump + dy + wig + bob(s)

def scarves(c, s, kx, bx, bjump=0.0, brot=0.0):
    """Winter scarves for the snow set (drawn after the characters, like the weather film)."""
    if abs(brot) < 0.05:
        W2.scarf(c, bx, GY - 152 + bob(s) + bjump, (0.90, 0.25, 0.30))
    W2.scarf(c, kx, GY - 150 + 5 * math.sin(s.T * 2 * math.pi * 0.8), (0.25, 0.45, 0.90))

def word_pop(c, txt, x, y, p, size=70, col=(1, 1, 1), rot=-0.12):
    PO.word_pop(c, txt, x, y, p, size=size, col=col, rot=rot)

def stink(c, x, y, T, k, n=5, h=160, col=(0.55, 0.78, 0.30)):
    """Wavy green smell lines rising from (x, y)."""
    if k <= 0: return
    for i in range(n):
        ph = (T * 0.9 + i / n) % 1.0
        xx = x + (i - (n - 1) / 2) * 26; yy = y - ph * h
        c.move_to(xx, yy)
        for j in range(1, 7):
            c.line_to(xx + 9 * math.sin(T * 5 + j * 1.3 + i), yy - j * 12)
        c.set_source_rgba(*col, k * (1 - ph) * 0.9); c.set_line_width(6); c.set_line_cap(1); c.stroke()

def flying_bee(c, x, y, s=1.0, T=0.0, dirx=-1, a=1.0):
    c.save(); c.translate(x, y); c.scale(-1 if dirx > 0 else 1, 1); KS.bee(c, 0, 0, s, T, a); c.restore()

def swarm(c, cx, cy, T, n=8, r=70, s=0.55, a=1.0, seed=0):
    for i in range(n):
        R = random.Random(seed * 31 + i)
        ph = R.uniform(0, 6.28); sp = R.uniform(2.5, 4.5) * (1 if i % 2 else -1)
        x = cx + r * R.uniform(0.5, 1.1) * math.cos(T * sp + ph); y = cy + r * 0.6 * R.uniform(0.5, 1.1) * math.sin(T * sp * 1.3 + ph)
        flying_bee(c, x, y, s, T + i, dirx=-math.sin(T * sp + ph) * sp, a=a)

# ================================================================== animals
def lemming(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0), a=1.0, chew=0.0, blink=False):
    """A Norway-lemming-style cartoon lemming in side view facing right: golden flanks, dark head and saddle."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    hop = 3 * abs(math.sin(walk * 2))
    for i, dx in enumerate((-24, 16)):
        ph = walk * 2 + (0 if i else math.pi); fx = dx + 7 * math.sin(ph)
        ell(c, fx, -5, 11, 6); fill_stroke(c, FUR_D, lw=3, alpha=a)
    c.translate(0, -hop)
    ell(c, -46, -24, 9, 5); fill_stroke(c, FUR_L, lw=3, alpha=a)                             # stubby tail
    ell(c, -4, -32, 46, 30); fill_stroke(c, FUR_L, lw=4, alpha=a)                              # body
    c.save(); ell(c, -4, -32, 46, 30); c.clip()
    ell(c, -8, -62, 50, 22); c.set_source_rgba(*FUR_D, a); c.fill()                           # dark saddle
    ell(c, 2, -6, 42, 13); c.set_source_rgba(*BELLY, a); c.fill()                             # pale belly
    c.restore()
    ell(c, -4, -32, 46, 30); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.save(); c.translate(36, -42 + 1.5 * math.sin(chew * 20))
    ell(c, 0, 0, 25, 22); fill_stroke(c, FUR_L, lw=4, alpha=a)
    c.save(); ell(c, 0, 0, 25, 22); c.clip(); ell(c, -6, -17, 28, 13); c.set_source_rgba(*FUR_D, a); c.fill(); c.restore()
    ell(c, 0, 0, 25, 22); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    ell(c, -10, -18, 8, 7); fill_stroke(c, FUR_D, lw=3, alpha=a)                              # ear
    if a > 0.5: C.eye(c, 8, -5, 7, look=look, blink=blink)
    c.arc(24, 3, 4.5, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()                  # nose
    for k in (-1, 1):
        c.move_to(20, 5); c.line_to(40, 2 + 6 * k); c.set_source_rgba(*INK, 0.6 * a); c.set_line_width(2); c.stroke()
    c.restore(); c.restore()

def mouse(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0), sniff=0.0, a=1.0, yuck=0.0, rear=0.0):
    """A grey cartoon house mouse in side view facing right, feet on y. rear 0..1 = sits up on its hind legs."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    c.move_to(-40, -16)                                                                        # long pink tail
    c.curve_to(-90, -4, -110, -50, -150, -30 + 6 * math.sin(T * 3))
    c.set_source_rgba(*INK, a); c.set_line_width(8); c.set_line_cap(1); c.stroke_preserve()
    c.set_source_rgba(*PINK, a); c.set_line_width(4); c.stroke()
    for i, dx in enumerate((-22, 18)):
        ph = walk * 2 + (0 if i else math.pi); fx = dx + 6 * math.sin(ph)
        ell(c, fx, -4, 10, 5); fill_stroke(c, PINK, lw=3, alpha=a)
    c.save(); c.translate(-20, -10); c.rotate(-0.55 * rear); c.translate(20, 10)
    ell(c, -4, -30, 42, 26); fill_stroke(c, MOUSE, lw=4, alpha=a)                              # body
    c.save(); ell(c, -4, -30, 42, 26); c.clip(); ell(c, 4, -6, 36, 12); c.set_source_rgba(0.88, 0.88, 0.90, a); c.fill(); c.restore()
    ell(c, -4, -30, 42, 26); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    hx, hy = 38, -40
    c.save(); c.translate(hx, hy); c.rotate(-0.1 * yuck)
    c.arc(-14, -24, 17, 0, 2 * math.pi); fill_stroke(c, MOUSE_D, lw=4, alpha=a)               # big round ear
    c.arc(-14, -24, 9, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()
    c.move_to(-20, -16); c.curve_to(-10, -22, 14, -14, 32, -2 + 2 * math.sin(sniff * 30))      # pointy head
    c.curve_to(16, 12, -10, 16, -22, 6); c.close_path(); fill_stroke(c, MOUSE, lw=4, alpha=a)
    if a > 0.5:
        if yuck > 0.5:
            c.move_to(-2, -8); c.line_to(8, -4); c.line_to(-2, 0); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        else:
            C.eye(c, 2, -5, 6.5, look=look)
    c.arc(33, -2 + 2 * math.sin(sniff * 30), 4.5, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()
    for k in (-1, 0, 1):
        c.move_to(28, 0); c.line_to(50, -2 + 7 * k + 2 * math.sin(sniff * 30)); c.set_source_rgba(*INK, 0.55 * a); c.set_line_width(2); c.stroke()
    c.restore(); c.restore(); c.restore()

def cheese(c, x, y, s=1.0, bite=0.0, a=1.0):
    """A big wedge of holey cartoon cheese sitting on y."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-90, 0); c.line_to(90, 0); c.line_to(90, -70); c.line_to(-90, -40); c.close_path()   # front face
    fill_stroke(c, CHEESE_D, lw=5, alpha=a)
    c.move_to(-90, -40); c.line_to(90, -70); c.line_to(40, -96); c.close_path(); fill_stroke(c, CHEESE, lw=5, alpha=a)
    for hx, hy, r in ((-50, -16, 9), (-10, -30, 12), (30, -20, 8), (62, -46, 10), (-62, -40, 5), (12, -60, 6)):
        if hy < -40 * (1 - (hx + 90) / 180) - 70 * ((hx + 90) / 180) + 4: continue
        ell(c, hx, hy, r, r * 0.8); c.set_source_rgba(*CHEESE_H, a); c.fill()
    if bite > 0:
        c.arc(90, -60, 26 * bite, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0); c.set_operator(cairo.OPERATOR_CLEAR)
        c.set_operator(cairo.OPERATOR_OVER)
    c.restore()

def seeds_plate(c, x, y, s=1.0, eaten=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -6, 70, 14); fill_stroke(c, (0.96, 0.96, 0.98), lw=4)
    R = random.Random(5)
    for i in range(int(16 * (1 - eaten))):
        sx, sy = R.uniform(-48, 18), R.uniform(-14, -4)
        ell(c, sx, sy, 6, 3.5); c.set_source_rgb(*((0.86, 0.72, 0.40) if i % 2 else (0.62, 0.46, 0.26))); c.fill()
    if eaten < 0.7:                                                       # an apple slice
        c.move_to(28, -10); c.arc_negative(44, -10, 22, math.pi, 0); c.close_path(); fill_stroke(c, (0.98, 0.94, 0.80), lw=4)
        c.move_to(22, -10); c.arc_negative(44, -10, 22 + 4, math.pi, 0); c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
    c.restore()

def camel(c, x, y, s=1.0, T=0.0, walk=0.0, look=(1, 0.2), chew=0.0, hump=1.0, flop=0.0, blink=False, lid=0.45, flip=False,
          drink=0.0):
    """A dromedary in side view facing RIGHT (flip=True faces left). hump 0..1 = size, flop 0..1 = droops to one side;
    drink 0..1 lowers the head to the ground."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    bob = 6 * abs(math.sin(walk))
    for i, dx in enumerate((110, 70, -100, -140)):                                              # legs
        ph = walk + (0 if i % 2 else math.pi); lx = dx + 22 * math.sin(ph)
        col = CAMEL_D if i in (1, 3) else CAMEL
        C.limb(c, [(dx, -250 - bob), (dx + 6, -130), (lx, 0)], col, 30)
        ell(c, lx + 6, -4, 22, 9); fill_stroke(c, CAMEL_D, lw=4)
        ell(c, dx + 6, -130, 17, 15); fill_stroke(c, col, lw=4)                                 # knobbly knee
    c.translate(0, -bob)
    c.move_to(-178, -292); c.curve_to(-200, -260, -196, -220, -186, -200)                      # tail
    c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*CAMEL_D); c.set_line_width(6); c.stroke()
    # hump: a soft bump that shrinks + flops sideways
    hh = 120 * (0.25 + 0.75 * hump); top = -330 - hh; tip_x = -10 + 70 * flop; tip_y = top + hh * 0.55 * flop
    c.move_to(-120, -318); c.curve_to(-110, top + 20, tip_x - 50, top, tip_x, tip_y)
    c.curve_to(tip_x + 40 + 30 * flop, top + 20 + 80 * flop, 70, top + 30, 100, -318); c.close_path()
    fill_stroke(c, CAMEL, lw=6)
    ell(c, -10, -290, 160, 72); fill_stroke(c, CAMEL, lw=6)                                     # body
    ell(c, -10, -290, 160, 72); c.set_source_rgb(*CAMEL); c.fill()                               # (hides the hump's base line)
    c.move_to(-170, -290); c.curve_to(-150, -360, 120, -360, 150, -290); c.set_source_rgb(*INK); c.set_line_width(0)
    c.new_path(); ell(c, -10, -290, 160, 72); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.save(); ell(c, -10, -290, 160, 72); c.clip(); ell(c, 0, -228, 140, 22); c.set_source_rgba(*CAMEL_D, 0.5); c.fill(); c.restore()
    # neck + head
    dk = ease(clamp(drink))
    hx, hy = lerp(250, 250, dk), lerp(-470, -60, dk)
    nk = [(120, -310), (200 + 40 * dk, lerp(-350, -200, dk)), (hx - 20, hy + 20)]
    C.limb(c, nk, CAMEL, 62)
    c.save(); c.translate(hx, hy); c.rotate(0.15 + 0.9 * dk)
    ell(c, 10, 0, 62, 34); fill_stroke(c, CAMEL, lw=6)                                          # head
    ell(c, 58, 10, 26, 22); fill_stroke(c, CAMEL, lw=5)                                         # muzzle
    ell(c, -30, -30, 12, 16); fill_stroke(c, CAMEL_D, lw=4)                                    # ear
    C.eye(c, 4, -10, 13, look=look, blink=blink, lid=lid)
    c.move_to(66, 2); c.line_to(76, 6); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()  # nostril
    mo = 4 * abs(math.sin(chew * 8))
    c.move_to(46, 24); c.curve_to(58, 30 + mo, 72, 30 + mo, 82, 22); c.set_line_width(4); c.stroke()
    c.restore()
    c.restore()

def hump_cut(c, x, y, s=1.0, a=1.0, fat=1.0, T=0.0):
    """Cutaway of a hump: yellow fat blobs inside (panel art)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-160, 0); c.curve_to(-140, -170, 140, -170, 160, 0); c.close_path(); fill_stroke(c, CAMEL, lw=6, alpha=a)
    c.save(); c.move_to(-120, 0); c.curve_to(-104, -126, 104, -126, 120, 0); c.close_path(); c.clip()
    c.rectangle(-140, -140, 280, 140); c.set_source_rgba(1.0, 0.94, 0.70, a); c.fill()
    R = random.Random(3)
    for i in range(int(22 * fat)):
        bx, by = R.uniform(-100, 100), R.uniform(-110, -10)
        c.arc(bx, by + 2 * math.sin(T * 2 + i), R.uniform(12, 22), 0, 2 * math.pi)
        fill_stroke(c, (1.0, 0.86, 0.40), ink=(0.86, 0.66, 0.20), lw=3, alpha=a)
    c.restore()
    c.move_to(-120, 0); c.curve_to(-104, -126, 104, -126, 120, 0); c.set_source_rgba(*INK, a); c.set_line_width(4); c.set_dash([10, 8]); c.stroke(); c.set_dash([])
    c.restore()

def opossum(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0), dead=0.0, twitch=0.0, a=1.0):
    """A Virginia opossum in side view facing right: grey body, white face, pink nose and naked tail, black ears.
    dead 0..1 rolls it onto its back, legs stiff in the air, tongue out (thanatosis)."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    d = ease(clamp(dead))
    c.translate(0, -34 * d); c.rotate(math.pi * 0.92 * d); c.translate(0, 34 * d * (1 - d) * 0.5)
    yo = -60 * d
    # tail
    c.move_to(-56, -26); c.curve_to(-110, -20, -130, 10 * (1 - d), -150, -14)
    c.set_source_rgba(*INK, a); c.set_line_width(13); c.set_line_cap(1); c.stroke_preserve()
    c.set_source_rgba(*PINK, a); c.set_line_width(8); c.stroke()
    for i, dx in enumerate((-36, -14, 22, 44)):                                                # legs (stiff when dead)
        ph = walk * 2 + (0 if i % 2 else math.pi); fx = dx + (7 * math.sin(ph) if d < 0.5 else 0)
        L = 20 + 18 * d
        c.move_to(dx, -18); c.line_to(fx, -18 + L)
        c.set_source_rgba(*INK, a); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgba(*POSS_D, a); c.set_line_width(8); c.stroke()
        ell(c, fx + 4, -16 + L, 8, 5); fill_stroke(c, PINK, lw=3, alpha=a)
    ell(c, -4, -38, 58, 32); fill_stroke(c, POSS, lw=5, alpha=a)                               # body
    c.save(); ell(c, -4, -38, 58, 32); c.clip()
    for i in range(14):
        R = random.Random(i); px, py = R.uniform(-50, 50), R.uniform(-66, -40)
        c.move_to(px, py); c.line_to(px + 6, py - 8); c.set_source_rgba(*POSS_D, 0.5 * a); c.set_line_width(3); c.stroke()
    c.restore()
    c.save(); c.translate(52, -44)                                                             # head
    ell(c, -10, -22, 11, 12); fill_stroke(c, SKUNK, lw=3, alpha=a)                            # black ear
    c.move_to(-26, -14); c.curve_to(-12, -30, 30, -18, 46, 4); c.curve_to(30, 18, -10, 22, -26, 8); c.close_path()
    fill_stroke(c, (0.97, 0.96, 0.94), lw=4, alpha=a)
    c.arc(46, 4, 6, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()
    if a > 0.5:
        if d > 0.5:
            c.move_to(-4, -8); c.line_to(10, -8); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()   # eyes shut
            c.move_to(30, 12); c.curve_to(34, 26 + 3 * twitch, 26, 30, 22, 22); fill_stroke(c, (0.96, 0.50, 0.58), lw=3, alpha=a)  # tongue
        else:
            c.arc(4, -6, 6, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()                # beady black eye
            c.arc(2, -8, 2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()
    c.restore()

def turtle(c, x, y, s=1.0, T=0.0, head=1.0, legs=1.0, look=(1, 0), xray=0.0, a=1.0, blink=False):
    """A box turtle in side view facing right. head/legs 0..1 = poked out; xray 0..1 shows the fused backbone + ribs."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-46, 40):                                                                        # legs
        L = 26 * legs
        ell(c, dx, -12 + 10 * (1 - legs), 18, 8 + 10 * legs); fill_stroke(c, SKIN, lw=4, alpha=a)
    hx = 70 + 46 * head
    c.save(); c.translate(hx, -44 + 10 * (1 - head))                                            # head + neck
    C.limb(c, [(-60, 6), (-20, 2), (0, 0)], SKIN, 30)
    ell(c, 6, -2, 28, 22); fill_stroke(c, SKIN, lw=4, alpha=a)
    if head > 0.4 and a > 0.5:
        C.eye(c, 10, -8, 8, look=look, blink=blink)
        c.move_to(16, 10); c.curve_to(24, 14, 30, 12, 34, 6); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()
    c.move_to(-100, -26); c.curve_to(-100, -120, 100, -120, 100, -26); c.close_path()          # shell dome
    fill_stroke(c, SHELL, lw=6, alpha=a)
    c.save(); c.move_to(-100, -26); c.curve_to(-100, -120, 100, -120, 100, -26); c.close_path(); c.clip()
    for hx_, hy_ in ((-50, -70), (0, -86), (50, -70), (-25, -40), (25, -40), (-75, -38), (75, -38)):
        c.save(); c.translate(hx_, hy_); c.scale(1.0, 0.75)
        for k in range(6):
            ang = k * math.pi / 3; (c.move_to if k == 0 else c.line_to)(24 * math.cos(ang), 24 * math.sin(ang))
        c.close_path(); c.restore(); c.set_source_rgba(*SHELL_D, a); c.set_line_width(4); c.stroke()
    if xray > 0:                                                                                # x-ray: backbone + ribs fused to the shell
        c.rectangle(-110, -130, 220, 110); c.set_source_rgba(0.10, 0.16, 0.30, 0.82 * xray * a); c.fill()
        BONEC = (0.94, 0.96, 1.0)
        for i in range(9):
            vx = -80 + i * 20; vy = -88 - 14 * math.sin(math.pi * (i + 0.5) / 9)
            ell(c, vx, vy, 8, 6); c.set_source_rgba(*BONEC, xray * a); c.fill()
        for i in range(1, 8):
            vx = -80 + i * 20; vy = -88 - 14 * math.sin(math.pi * (i + 0.5) / 9)
            c.move_to(vx, vy); c.curve_to(vx - 4, vy + 20, vx - 8 * (1 if vx < 0 else -1), -40, vx * 1.25, -30)
            c.set_source_rgba(*BONEC, 0.9 * xray * a); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    c.restore()
    c.move_to(-104, -26); c.line_to(104, -26); c.curve_to(96, -12, -96, -12, -104, -26); c.close_path()   # rim
    fill_stroke(c, (0.84, 0.74, 0.44), lw=5, alpha=a)
    c.restore()

def skunk(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0), stand=0.0, stamp=0.0, a=1.0):
    """A spotted skunk in side view facing right; stand 0..1 = handstand on the front paws, tail fanned overhead."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    st = ease(clamp(stand))
    c.translate(30, -6); c.rotate(1.25 * st); c.translate(-30, 6)                               # pivot on the front paws
    c.translate(0, -10 * abs(math.sin(stamp * math.pi * 2)) * (1 - st))
    for i, dx in enumerate((-40, -18, 22, 40)):
        ph = walk * 2 + (0 if i % 2 else math.pi); fx = dx + 6 * math.sin(ph)
        c.move_to(dx, -18); c.line_to(fx, -2)
        c.set_source_rgba(*INK, a); c.set_line_width(14); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgba(*SKUNK, a); c.set_line_width(8); c.stroke()
    fan = 0.4 + 0.6 * st
    c.save(); c.translate(-50, -40); c.rotate(-0.6 - 0.9 * fan)                                # bushy tail
    ell(c, 0, -50, 34 + 10 * fan, 58); fill_stroke(c, SKUNK, lw=5, alpha=a)
    ell(c, 0, -86, 20, 24); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()
    ell(c, -2, -36, 52, 28); fill_stroke(c, SKUNK, lw=5, alpha=a)                              # body + white spots/stripes
    c.save(); ell(c, -2, -36, 52, 28); c.clip()
    for (sx, sy, rx, ry) in ((-30, -52, 16, 5), (0, -58, 18, 5), (26, -52, 12, 4), (-18, -34, 10, 4), (12, -36, 9, 4), (-40, -30, 6, 6)):
        ell(c, sx, sy, rx, ry); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()
    c.save(); c.translate(48, -42)                                                              # head
    ell(c, 0, 0, 24, 20); fill_stroke(c, SKUNK, lw=4, alpha=a)
    ell(c, -6, -18, 7, 6); fill_stroke(c, SKUNK, lw=3, alpha=a)
    ell(c, 8, -12, 4, 9); c.set_source_rgba(1, 1, 1, a); c.fill()                              # white forehead spot
    if a > 0.5: C.eye(c, 6, -2, 6.5, look=look)
    c.arc(24, 4, 4, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()
    c.restore()
    c.restore()

def bear(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0), reach=0.0, chew=0.0, a=1.0, blink=False, happy=1.0):
    """A cartoon brown bear standing upright, facing RIGHT (3/4 view); reach 0..1 lifts the near paw overhead."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    bob = 5 * abs(math.sin(walk))
    for i, dx in enumerate((-46, 46)):                                                          # legs
        ph = walk + (0 if i else math.pi)
        C.limb(c, [(dx, -120), (dx + 8 * math.sin(ph), -30)], BEAR_D if i == 0 else BEAR, 58)
        ell(c, dx + 14 + 8 * math.sin(ph), -14, 36, 16); fill_stroke(c, BEAR_D, lw=5)
    c.translate(0, -bob)
    C.limb(c, [(-60, -330), (-104, -250), (-80, -180)], BEAR_D, 52)                            # far arm
    ell(c, 0, -230, 104, 130); fill_stroke(c, BEAR, lw=6, alpha=a)                              # body
    ell(c, 12, -200, 62, 80); c.set_source_rgba(*BEAR_M, a); c.fill()                           # belly
    rk = ease(clamp(reach))
    hand = (lerp(90, 120, rk), lerp(-190, -520, rk))
    C.limb(c, [(60, -320), (lerp(110, 120, rk), lerp(-260, -420, rk)), hand], BEAR, 52)        # near arm
    c.arc(hand[0], hand[1], 30, 0, 2 * math.pi); fill_stroke(c, BEAR, lw=5)
    c.save(); c.translate(20, -380)                                                             # head
    for ex in (-58, 52):
        c.arc(ex, -62, 26, 0, 2 * math.pi); fill_stroke(c, BEAR, lw=5); c.arc(ex, -62, 13, 0, 2 * math.pi); c.set_source_rgb(*BEAR_M); c.fill()
    ell(c, 0, 0, 84, 76); fill_stroke(c, BEAR, lw=6)
    ell(c, 30, 26, 44, 32); fill_stroke(c, BEAR_M, lw=5)                                        # muzzle
    ell(c, 44, 10, 15, 11); c.set_source_rgb(*INK); c.fill()                                     # nose
    if a > 0.5:
        C.eye(c, -12, -16, 12, look=look, blink=blink); C.eye(c, 36, -22, 11, look=look, blink=blink)
    mo = 6 * abs(math.sin(chew * 9))
    c.move_to(14, 40); c.curve_to(26, 50 + mo + 6 * happy, 46, 50 + mo + 6 * happy, 58, 40); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()
    c.restore()

def hive(c, x, y, s=1.0, sway=0.0, bite=0.0, a=1.0):
    """A wild beehive hanging from a branch at (x, y): teardrop with rings and a dark entrance."""
    c.save(); c.translate(x, y); c.rotate(sway); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, 20); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.move_to(0, 16); c.curve_to(90, 30, 80, 190, 0, 200); c.curve_to(-80, 190, -90, 30, 0, 16); c.close_path()
    fill_stroke(c, (0.98, 0.78, 0.30), lw=6, alpha=a)
    c.save(); c.move_to(0, 16); c.curve_to(90, 30, 80, 190, 0, 200); c.curve_to(-80, 190, -90, 30, 0, 16); c.close_path(); c.clip()
    for k in range(1, 6):
        yy = 16 + k * 32; c.move_to(-90, yy); c.curve_to(-40, yy + 10, 40, yy + 10, 90, yy)
        c.set_source_rgba(0.84, 0.58, 0.16, a); c.set_line_width(5); c.stroke()
    if bite > 0:
        ell(c, 50, 120, 50 * bite, 40 * bite); c.set_source_rgba(0.98, 0.70, 0.10, a); c.fill()
        for i in range(int(8 * bite)):                                                          # honeycomb cells
            hx, hy = 36 + (i % 3) * 16, 104 + (i // 3) * 14
            c.arc(hx, hy, 6, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.92, 0.60, a); c.fill()
    c.restore()
    ell(c, 0, 150, 18, 13); c.set_source_rgba(*INK, a); c.fill()                               # entrance
    c.restore()

def sloth(c, x, y, s=1.0, T=0.0, turn=0.0, green=1.0, smile=1.0, blink=False, a=1.0):
    """A three-toed sloth hanging under a branch at y (paws hooked on it), facing the camera; turn 0..1 swivels the
    head from the side to face us; green 0..1 = algae tint."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 0.04 * math.sin(T * 0.8)
    c.rotate(sw)
    fur = tuple(lerp(SLOTH[i], SLOTH_G[i], 0.6 * green) for i in range(3))
    for sgn in (-1, 1):                                                                         # arms up to the branch
        C.limb(c, [(sgn * 60, 160), (sgn * 70, 70), (sgn * 52, 4)], fur, 40)
        for k in range(3):
            c.move_to(sgn * 52 + (k - 1) * 10, 10); c.curve_to(sgn * 52 + (k - 1) * 10, -16, sgn * 52 + (k - 1) * 10 - sgn * 14, -18, sgn * 52 + (k - 1) * 10 - sgn * 16, -6)
            c.set_source_rgba(0.95, 0.92, 0.84, a); c.set_line_width(5); c.set_line_cap(1); c.stroke()
    for sgn in (-1, 1):                                                                         # legs dangling
        C.limb(c, [(sgn * 40, 300), (sgn * 66, 360), (sgn * 54, 410)], fur, 38)
    ell(c, 0, 250, 90, 116); fill_stroke(c, fur, lw=6, alpha=a)                                  # body
    c.save(); ell(c, 0, 250, 90, 116); c.clip()
    R = random.Random(9)
    for i in range(int(30 * green)):                                                            # algae flecks
        gx, gy = R.uniform(-80, 80), R.uniform(150, 360)
        c.arc(gx, gy, R.uniform(4, 9), 0, 2 * math.pi); c.set_source_rgba(0.36, 0.62, 0.30, 0.7 * a); c.fill()
    c.restore()
    hx = lerp(46, 0, ease(turn))
    c.save(); c.translate(hx, 150)
    ell(c, 0, 0, 62, 56); fill_stroke(c, fur, lw=5, alpha=a)                                     # head
    ell(c, 0, 6, 46, 38); c.set_source_rgba(0.94, 0.88, 0.74, a); c.fill()                       # pale face
    tw = ease(turn)
    for sgn in (-1, 1):                                                                         # dark eye stripes
        ex = sgn * 20 * (0.4 + 0.6 * tw) + (1 - tw) * 14
        c.save(); c.translate(ex, -2); c.rotate(sgn * 0.25); ell(c, 0, 0, 18, 9); c.set_source_rgba(*SLOTH_D, a); c.fill(); c.restore()
        if a > 0.5:
            if blink: c.move_to(ex - 5, -2); c.line_to(ex + 5, -2); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            else: c.arc(ex, -2, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    nx = (1 - tw) * 22
    ell(c, nx, 14, 9, 6); c.set_source_rgba(*INK, a); c.fill()
    c.move_to(nx - 14, 26); c.curve_to(nx - 6, 32 + 6 * smile, nx + 6, 32 + 6 * smile, nx + 14, 26)
    c.set_source_rgba(*INK, a); c.set_line_width(3.5); c.stroke()
    c.restore()
    c.restore()

def moth_bug(c, x, y, s=1.0, flap=0.0, a=1.0):
    C.moth(c, x, y, s, flap)

def tree_trunk(c, x, top, bot, w=80, col=(0.46, 0.31, 0.20)):
    c.rectangle(x - w / 2, top, w, bot - top); fill_stroke(c, col, lw=6)
    for k in range(5):
        yy = top + 40 + k * (bot - top - 80) / 5
        c.move_to(x - w * 0.25, yy); c.curve_to(x - w * 0.1, yy + 20, x + w * 0.1, yy + 10, x + w * 0.2, yy + 30)
        c.set_source_rgba(0.30, 0.20, 0.13, 0.6); c.set_line_width(3); c.stroke()

def leafy_branch(c, x0, x1, y, T=0.0, s=1.0, leaves=True):
    C.branch(c, x0, x1, y, s)
    if not leaves: return
    R = random.Random(11)
    for i in range(14):
        lx = lerp(x0, x1, R.uniform(0.05, 0.95)); ly = y + R.uniform(-30, 30)
        c.save(); c.translate(lx, ly); c.rotate(R.uniform(-1, 1) + 0.05 * math.sin(T * 1.5 + i))
        ell(c, 0, 0, 34 * s, 16 * s); fill_stroke(c, (0.28 + 0.1 * (i % 3) * 0.3, 0.60, 0.26), lw=3); c.restore()

def cliff_sign(c, x, y=GY, s=1.0, rot=0.0, txt="CLIFF", left=True):
    """A wooden signpost pointing to the cliff edge."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-10, -230, 20, 230); fill_stroke(c, (0.58, 0.40, 0.24), lw=5)
    d = -1 if left else 1
    c.move_to(-110 * (1 if left else -1) * -1 if False else 0, 0)
    c.new_path()
    xs = [(-120, -230), (100, -230), (100, -150), (-120, -150), (-160, -190)] if left else [(-100, -230), (120, -230), (160, -190), (120, -150), (-100, -150)]
    for i, (px, py) in enumerate(xs): (c.move_to if i == 0 else c.line_to)(px, py)
    c.close_path(); fill_stroke(c, (0.80, 0.58, 0.34), lw=5)
    c.select_font_face("Anton"); c.set_font_size(52); e = c.text_extents(txt)
    c.move_to(-10 - e.x_advance / 2 + (0 if left else 20), -170); c.set_source_rgb(*INK); show(c, txt)
    ell(c, -30, -236, 60, 10); c.set_source_rgb(*SNOW); c.fill()                                # snow on top
    c.restore()

def film_frame(c, x, y, w, h, T, draw, a=1.0, label_txt=None):
    """An old black-and-white film frame with sprocket holes, flicker and scratches; draw(c) paints the content."""
    c.save(); c.translate(x, y)
    c.rectangle(-w / 2 - 50, -h / 2 - 20, w + 100, h + 40); c.set_source_rgba(0.08, 0.08, 0.09, a); c.fill()
    for sgn in (-1, 1):
        for k in range(6):
            rrect(c, sgn * (w / 2 + 25) - 12, -h / 2 + k * h / 6 + 8 - (T * 120) % (h / 6), 24, 16, 4); c.set_source_rgba(0.85, 0.85, 0.80, a); c.fill()
    c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    fl = 0.86 + 0.14 * math.sin(T * 47) * math.sin(T * 13)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgba(0.78 * fl, 0.78 * fl, 0.76 * fl, a); c.fill()
    c.push_group(); draw(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    R = random.Random(int(T * 12))
    for k in range(3):
        sx = R.uniform(-w / 2, w / 2); c.move_to(sx, -h / 2); c.line_to(sx + R.uniform(-8, 8), h / 2)
        c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(1.5); c.stroke()
    for k in range(20):
        c.arc(R.uniform(-w / 2, w / 2), R.uniform(-h / 2, h / 2), R.uniform(0.8, 2.2), 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.1, 0.5 * a); c.fill()
    g = cairo.RadialGradient(0, 0, h * 0.3, 0, 0, w * 0.7); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55 * a)
    c.set_source(g); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    c.restore()
    if label_txt:
        c.select_font_face("Anton"); c.set_font_size(34); e = c.text_extents(label_txt)
        c.move_to(w / 2 - e.x_advance - 14, h / 2 - 14); c.set_source_rgba(1, 1, 1, 0.9 * a); show(c, label_txt)
    c.restore()

def bw_cliff_scene(c, w, h, T, k):
    """Film content: grey sea far below a cliff, lemmings sliding off the edge (in grey tones)."""
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(0.70, 0.70, 0.68); c.fill()               # sky
    c.rectangle(-w / 2, 20, w, h / 2); c.set_source_rgb(0.42, 0.42, 0.42); c.fill()                # sea
    for k2 in range(5):
        c.move_to(-w / 2, 40 + k2 * 22); c.line_to(w / 2, 40 + k2 * 22 + 6 * math.sin(T * 2 + k2)); c.set_source_rgba(0.6, 0.6, 0.6, 0.6); c.set_line_width(3); c.stroke()
    c.move_to(-w / 2, -30); c.line_to(30, -30); c.line_to(60, h / 2); c.line_to(-w / 2, h / 2); c.close_path()
    c.set_source_rgb(0.30, 0.30, 0.30); c.fill()                                                   # cliff
    c.rectangle(-w / 2, -40, w / 2 + 30, 12); c.set_source_rgb(0.92, 0.92, 0.92); c.fill()          # snow on the top
    for i in range(6):
        ph = (T * 0.55 + i / 6.0) % 1.0
        lx = -w / 2 + 40 + ph * (w / 2 + 40); ly = -46
        if lx > 30:
            q = (lx - 30) / 60.0; ly = -46 + 260 * q * q; lx = 30 + (lx - 30) * 0.7
        c.save(); c.translate(lx, ly); c.rotate(0.6 * clamp((lx - 30) / 40)); c.scale(0.45, 0.45)
        c.set_source_rgb(0.2, 0.2, 0.2); ell(c, 0, -26, 44, 26); c.fill(); ell(c, 34, -38, 22, 18); c.fill(); c.restore()

# ================================================================== scenes
SX, SY = 300, GY                                                         # the cliff signpost (tundra set)
KX2, BX2 = 1060, 680                                                     # tundra positions: Kiki right, Bruno middle

def lem_track(s, act, x0, x1, t0, t1):
    q = ease(prog(s.t, t_of(s, act) + t0, t_of(s, act) + t1)); return lerp(x0, x1, q), 0 < q < 1

# ---------- intro (snow): a lemming heads for the cliff sign, sniffs it, turns back for a snack
def w_intro(c, s):
    t = s.t
    zoom = 1.08 - 0.06 * ease(prog(t, 0, 2.5)) + 0.08 * ease(P(s, "turn", 1.4, 1.9)) * (1 - ease(P(s, "turn", 3.0, 3.6)))
    camx = -90 * ease(P(s, "spot", 0.0, 1.5)) * (1 - ease(P(s, "snack", 0.0, 1.2)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def intro_lemming(s):
    """Lemming x, walking?, facing-left?, chewing?"""
    t = s.t; sp, tu = B_(s, "spot"), B_(s, "turn")
    x0, xs = BX2 + 220, SX + 150
    if t < sp["t0"] + 0.4: return x0, False, True, False
    if t < tu["t0"] + 1.4:
        q = prog(t, sp["t0"] + 0.4, tu["t0"] + 1.4); return lerp(x0, xs, ease(q)), q < 1, True, False
    if t < tu["t0"] + 2.0: return xs, False, True, False                              # sniffs the sign
    q = prog(t, tu["t0"] + 2.0, tu["t0"] + 3.2)
    return lerp(xs, BX2 - 190, ease(q)), q < 1, q >= 1, q >= 1

def _w_intro(c, s):
    t = s.t
    cliff_sign(c, SX, GY, 1.0)
    lx, walking, left, chewing = intro_lemming(s)
    sniff = during(s, "turn") and P(s, "turn", 1.4, 2.0) > 0 and P(s, "turn", 1.4, 2.0) < 1
    kiki(c, s, KX2, look=(-1, 0))
    st = B_(s, "stop")
    bx = BX2; jump = 0.0
    lk = (-1, 0.4)
    bruno(c, s, bx, look=lk, pose="both_up" if (during(s, "spot") or during(s, "stop")) else None, jump=jump)
    scarves(c, s, KX2, bx)
    lemming(c, lx, GY + 30, 1.25, s.T, walk=s.T * 6 if walking else 0.0, flip=left, look=(1, 0.2),
            chew=s.T if chewing else 0.0)
    if chewing: KS.leafy(c, lx - 50, GY + 6, 11, rot=0.4)
    if sniff:
        word_pop(c, "SNIFF", lx - 60, GY - 120, P(s, "turn", 1.4, 1.7), size=46, col=(1, 1, 1))
    if after(s, "snack") and not after(s, "travel"):
        pass

# ---------- 1 lemmings (snow)
def w_lemming(c, s):
    t = s.t
    zoom = 1.0 + 0.05 * ease(P(s, "reel", 0.0, 0.6)) * (1 - ease(P(s, "reel2", 1.8, 2.4)))
    camx, zoom = cam_base(s, -40, zoom)
    return camx, zoom, lambda: _w_lemming(c, s)

def _w_lemming(c, s):
    t = s.t
    cliff_sign(c, SX, GY, 1.0)
    kiki(c, s, KX2, look=(-1, 0))
    mood = "sad" if during(s, "poor") else None
    bruno(c, s, BX2, look=(-1, 0.3) if not during(s, "reel") else (0.4, -1), mood=mood)
    scarves(c, s, KX2, BX2)
    # the lemming family: one snacking by Bruno; in the boom beat, lots of them wander off in all directions
    lemming(c, BX2 - 190, GY + 30, 1.25, s.T, look=(1, -0.2) if during(s, "explorers") else (1, 0.2), flip=True, chew=s.T)
    KS.leafy(c, BX2 - 240, GY + 6, 11, rot=0.4)
    if after(s, "boom") and not after(s, "stamp"):
        for i in range(7):
            R = random.Random(i)
            q = P(s, "boom", 0.6 + 0.25 * i, 4.0 + 0.25 * i)
            if q <= 0: continue
            x0 = BX2 + 220 + R.uniform(-40, 40); dirx = 1 if i % 2 else -1
            x = x0 + dirx * q * R.uniform(300, 560)
            lemming(c, x, GY + 40 + R.uniform(-10, 30), 1.0, s.T, walk=s.T * 7, flip=dirx < 0, look=(1, 0.1))
    # Bruno's memory of the film: a flickering black-and-white thought bubble
    bub = clamp(P(s, "reel", 0.4, 0.9)) * (1 - ease(P(s, "reel2", 1.9, 2.3)))
    if bub > 0:
        c.save(); c.translate(BX2 - 40, 360); c.scale(0.4 + 0.6 * back(bub), 0.4 + 0.6 * back(bub))
        for k, (dx, dy, r) in enumerate(((-150, 200, 16), (-120, 160, 24))):
            c.arc(dx + 120, dy + 20, r, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw=5)
        rrect(c, -330, -200, 660, 380, 60); fill_stroke(c, (1, 1, 1), lw=7)
        film_frame(c, 0, -10, 480, 270, s.T, lambda cc: bw_cliff_scene(cc, 480, 270, s.T, 1.0), a=1.0)
        c.restore()

# ---------- 2 elephants and mice (day)
EX, MX0, ESC = 250, 660, 0.8                                             # elephant (left, facing right), Bruno, elephant scale
KX3 = 1050
def w_elephant(c, s):
    t = s.t
    zoom = 1.0 + 0.06 * ease(P(s, "meet", 1.0, 1.6)) * (1 - ease(P(s, "friends", 0.6, 1.4)))
    camx, zoom = cam_base(s, -60, zoom)
    return camx, zoom, lambda: _w_elephant(c, s)

def ele_mouse(s):
    """Where Squeak is: in Bruno's paw, scurrying, on the trunk (x, y, on_trunk, scurry)."""
    t = s.t; sq, me = B_(s, "squeak"), B_(s, "meet")
    px, py = paw(s, MX0, "present", side=-1)
    if t < sq["t0"] + 0.6: return None
    if t < me["t0"]: return px, py, False, False
    q = prog(t, me["t0"], me["t0"] + 1.2)
    if q < 1: return lerp(px, EX + 215, ease(q)), lerp(py, GY + 20, min(1, q * 2)), False, True
    return None

def _w_elephant(c, s):
    t = s.t; T = s.T; me = B_(s, "meet")
    LT.shadow(c, EX, GY + 4, 240, 24)
    trunk = 0.0
    if me["t0"] + 1.2 <= t: trunk = 0.12 * math.sin(math.pi * prog(t, me["t0"] + 1.2, me["t0"] + 2.2) * 2)   # a sniff
    if me["t0"] + 2.2 <= t: trunk = lerp(0.0, -0.4, ease(prog(t, me["t0"] + 2.2, me["t0"] + 3.0)))
    C.elephant(c, EX, GY, ESC, T, trunk=trunk, look=(1, 0.5), flip=True, ear=1.0 if t > me["t0"] + 2.4 else 0.4,
               smile=1.0 if t > me["t0"] + 2.4 else 0.4, blink=(T % 4.1) < 0.12)
    m = ele_mouse(s)
    tx, ty = C_trunk_tip(EX, trunk, ESC)
    if m is not None:
        x, y, on, scur = m
        mouse(c, x, y, 1.0, T, walk=T * 9 if scur else 0.0, flip=True, look=(-1, 0))
    elif t >= me["t0"] + 1.2:
        mouse(c, tx + 6, ty + (40 if trunk >= 0 else 6), 1.0, T, flip=True, look=(-1, -0.3), rear=0.6 if t > me["t0"] + 2.6 else 0.0)
    pose = "present" if during(s, "squeak") else ("both_up" if during(s, "buzz") else None)
    bruno(c, s, MX0, look=(-1, 0.2), pose=pose, flip=False,
          jump=-30 * abs(math.sin(math.pi * P(s, "buzz", 0.3, 0.9))) if during(s, "buzz") else 0.0)
    kiki(c, s, KX3, look=(-1, 0))
    if during(s, "buzz"):
        q = P(s, "buzz", 0.0, 2.0); flying_bee(c, lerp(1250, 500, q), 520 + 60 * math.sin(T * 6), 0.8, T, dirx=-1)
    if after(s, "bees") and not after(s, "stamp"):
        flying_bee(c, EX + 120 + 40 * math.sin(T * 1.7), 380 + 30 * math.sin(T * 2.3), 0.6, T, dirx=math.cos(T * 1.7))

def C_trunk_tip(ex, trunk, sc=0.95):
    """Trunk tip of C.elephant drawn flipped (facing right) at ex (mirrors film_animal_sayings.trunk_tip)."""
    hx, hy = -190, -400
    k = trunk
    if k >= 0: p3 = (hx - 60 - 230 * k, hy + 340 - 30 * k)
    else: k = -k; p3 = (hx - 120 - 40 * k, hy - 140 - 160 * k)
    return ex - p3[0] * sc, GY + p3[1] * sc

# ---------- 3 mice and cheese (room)
CHX, PLX = 220, 440                                                      # cheese wedge, seeds plate
MBX, MKX = 690, 1060
def w_mouse(c, s):
    t = s.t
    zoom = 1.0 + 0.08 * ease(P(s, "choose", 0.6, 1.2)) * (1 - ease(P(s, "chose", 0.4, 1.2)))
    camx, zoom = cam_base(s, -120 * ease(P(s, "choose", 0.0, 1.0)) * (1 - ease(P(s, "chose", 0.4, 1.4))), zoom)
    return camx, zoom, lambda: _w_mouse(c, s)

def mouse_track(s):
    t = s.t; ch = B_(s, "choose")
    if t < ch["t0"]: return -120, False, False, False
    if t < ch["t0"] + 0.9: return lerp(-120, CHX - 10, ease(prog(t, ch["t0"], ch["t0"] + 0.9))), True, False, False
    if t < ch["t0"] + 1.9: return CHX - 10, False, True, t > ch["t0"] + 1.5          # sniffs: yuck
    if t < ch["t0"] + 2.6: return lerp(CHX - 10, PLX - 60, ease(prog(t, ch["t0"] + 1.9, ch["t0"] + 2.6))), True, False, False
    return PLX - 60, False, False, False

def _w_mouse(c, s):
    t = s.t; T = s.T; ch = B_(s, "choose")
    bite = after(s, "morecheese", 0.5)
    cheese(c, CHX, GY + 10, 1.3)
    eaten = ease(prog(t, ch["t0"] + 2.8, ch["t0"] + 3.6)) * 0.5 + (0.5 if after(s, "diet") else 0)
    seeds_plate(c, PLX, GY + 14, 1.3, eaten=min(0.6, eaten))
    mx, walking, sniffing, yuck = mouse_track(s)
    if t >= ch["t0"]:
        stink(c, CHX, GY - 120, T, ease(P(s, "choose", 1.0, 1.4)) * (1 - ease(P(s, "chose", 0.5, 1.0))), n=4, h=120)
        if not after(s, "putoff"):
            mouse(c, mx, GY + 30, 1.25, T, walk=T * 9 if walking else 0.0, look=(1, 0.2), sniff=T if sniffing else 0.0,
                  yuck=1.0 if yuck else 0.0, rear=0.5 if (t > ch["t0"] + 2.6) else 0.0)
            if yuck and t < ch["t0"] + 1.9: word_pop(c, "YUCK!", mx + 40, GY - 160, prog(t, ch["t0"] + 1.5, ch["t0"] + 1.7), size=56)
        else:
            mouse(c, PLX - 60, GY + 30, 1.25, T, look=(1, 0.2), rear=0.5)
    kiki(c, s, MKX, look=(-1, 0))
    pose = "present" if during(s, "feast") else None
    bruno(c, s, MBX, look=(-1, 0.4), pose=pose, mood="happy" if during(s, "morecheese") else None)
    if bite:                                                              # Bruno munching a chunk of the cheese
        px, py = paw(s, MBX, "rest", side=-1)
        c.save(); c.translate(px + 10, py - 4); c.scale(0.35, 0.35); cheese(c, 0, 0, 1.0); c.restore()

# ---------- 4 camel (dusk)
CX, CSC = 200, 0.85                                                      # camel (left, facing right), scale
CBX, CKX = 645, 990
def w_camel(c, s):
    t = s.t
    zoom = 1.0 + 0.06 * ease(P(s, "knock", 0.0, 0.5)) * (1 - ease(P(s, "noslosh", 0.6, 1.4)))
    camx, zoom = cam_base(s, -100, zoom)
    return camx, zoom, lambda: _w_camel(c, s)

def _w_camel(c, s):
    t = s.t; T = s.T
    hump = 1.0; flop = 0.0
    if during(s, "flop"):
        q = ease(P(s, "flop", 2.0, 3.4)); hump = 1 - 0.6 * q; flop = q
        if P(s, "flop", 5.0, 6.0) > 0: r = ease(P(s, "flop", 5.0, 6.0)); hump = lerp(hump, 1.0, r); flop = lerp(flop, 0.0, r)
    drink = 0.0
    look = (1, 0.6) if during(s, "knock") or during(s, "noslosh") else (1, 0.3)
    LT.shadow(c, CX, GY + 4, 200, 24)
    camel(c, CX, GY, CSC, T, look=look, chew=T, hump=hump, flop=flop, blink=(T % 3.7) < 0.12, drink=drink,
          lid=0.6 if during(s, "knock") else 0.45)
    jump = 0.0
    pose = None
    if during(s, "listen"): pose = "present"
    if during(s, "knock"):
        k = P(s, "knock", 0.3, 1.5)
        jump = -14 * abs(math.sin(k * math.pi * 3))
    if during(s, "listen") or during(s, "knock"):                         # knocks on the camel's side with the near paw
        bruno(c, s, CBX, look=(-1, -0.2), pose=None, jump=jump, mood="excited" if during(s, "listen") else None)
        px, py = paw(s, CBX, "up", side=-1, jump=jump)
        c.arc(px, py, 20, 0, 2 * math.pi); fill_stroke(c, (0.80, 0.62, 0.40), lw=4)
    else:
        bruno(c, s, CBX, look=(-1, -0.4) if during(s, "noslosh") else (-1, 0.1), pose=pose, jump=jump)
    if during(s, "knock"):
        for i, tt in enumerate((0.4, 0.8, 1.2)):
            word_pop(c, "THUD", CX + 40 + 40 * i, GY - 330 - 40 * i, P(s, "knock", tt, tt + 0.25), size=48, col=(1, 0.86, 0.3))
    kiki(c, s, CKX, look=(-1, 0))
    if during(s, "cans"):
        for i in range(6):
            q = P(s, "cans", 0.5 + 0.12 * i, 0.9 + 0.12 * i)
            if q <= 0: continue
            cx, cy = CBX - 70 + 70 * (i % 3), 520 - 80 * (i // 3) - 60 * back(q)
            rrect(c, cx - 22, cy - 40, 44, 80, 10); fill_stroke(c, ((0.86, 0.20, 0.20), (0.20, 0.50, 0.86), (0.96, 0.70, 0.20))[i % 3], lw=4)
            c.rectangle(cx - 22, cy - 6, 44, 12); c.set_source_rgb(1, 1, 1); c.fill()

# ---------- 5 opossum (town)
OX = 1420
def w_possum(c, s):
    t = s.t
    zoom = 1.0 + 0.07 * ease(P(s, "sneeze", 1.0, 1.4)) * (1 - ease(P(s, "broke", 0.6, 1.4)))
    camx, zoom = cam_base(s, 40, zoom)
    return camx, zoom, lambda: _w_possum(c, s)

def possum_state(s):
    """(x, dead, walking, visible)"""
    t = s.t; he, sn, wu = B_(s, "hello"), B_(s, "sneeze"), B_(s, "wakeup")
    if t < he["t0"]: return 2100, 0.0, False, False
    if t < he["t0"] + 1.6: return lerp(2100, OX, ease(prog(t, he["t0"], he["t0"] + 1.6))), 0.0, True, True
    if t < sn["t0"] + 1.0: return OX, 0.0, False, True
    if t < wu["t0"] + 0.6: return OX, ease(prog(t, sn["t0"] + 1.0, sn["t0"] + 1.3)), False, True
    if t < wu["t0"] + 1.2: return OX, 1 - ease(prog(t, wu["t0"] + 0.6, wu["t0"] + 1.1)), False, True
    return lerp(OX, 2200, ease(prog(t, wu["t0"] + 1.3, wu["t0"] + 2.6))), 0.0, True, True

def _w_possum(c, s):
    t = s.t; T = s.T; fl = B_(s, "flop")
    x, dead, walking, vis = possum_state(s)
    kiki(c, s, KX, look=(1, 0))
    lying = during(s, "flop") or (during(s, "try") and P(s, "try", 1.4, 1.8) > 0)
    if lying:
        q = ease(P(s, "try", 1.4, 1.8)) if during(s, "try") else 1.0
        bruno(c, s, BX, look=(0, -1), rot=-math.pi / 2 * 0.95 * q, jump=-20 * q, mood="happy", pose="both_up")
        if during(s, "flop"):
            k = P(s, "flop", 1.4, 2.0)
            if 0 < k < 1: word_pop(c, "HEE HEE", BX - 40, GY - 260, k, size=44)
    elif during(s, "giggle") and P(s, "giggle", 0.0, 0.6) < 1:
        q = 1 - ease(P(s, "giggle", 0.0, 0.6))
        bruno(c, s, BX, look=(-1, 0), rot=-math.pi / 2 * 0.95 * q, jump=-20 * q)
    else:
        sneezing = during(s, "sneeze") and P(s, "sneeze", 0.2, 1.1) > 0 and P(s, "sneeze", 0.2, 1.1) < 1
        bruno(c, s, BX, look=(1, 0.2), mood="shock" if sneezing else None, jump=-10 * math.sin(math.pi * P(s, "sneeze", 0.8, 1.1)) if sneezing else 0)
        if during(s, "sneeze"):
            word_pop(c, "ACHOO!", BX + 120, GY - 380, P(s, "sneeze", 0.8, 1.05), size=80, col=(1, 0.86, 0.3))
    if vis:
        opossum(c, x, GY + 30 - 100 * ease(clamp(dead)), 1.6, T, walk=T * 7 if walking else 0.0, flip=walking and x < 2000 and t > B_(s, "wakeup")["t0"],
                look=(-1, 0.1), dead=dead, twitch=math.sin(T * 6))
        if dead > 0.9:
            stink(c, x, GY - 100, T, ease(P(s, "smell", 0.5, 1.0)) if after(s, "smell") else 0.0, n=4, h=150)
            if during(s, "wakeup") and P(s, "wakeup", 0.0, 0.6) < 1:
                word_pop(c, "TWITCH", x + 40, GY - 200, P(s, "wakeup", 0.1, 0.4), size=44)

# ---------- 6 turtle (river)
TX = 1420
def w_turtle(c, s):
    t = s.t
    zoom = 1.0 + 0.08 * ease(P(s, "knock2", 0.0, 0.6)) * (1 - ease(P(s, "shy", 0.6, 1.4)))
    camx, zoom = cam_base(s, 60, zoom)
    return camx, zoom, lambda: _w_turtle(c, s)

def _w_turtle(c, s):
    t = s.t; T = s.T
    head = 1.0; legs = 1.0
    if during(s, "knock2"):
        head = 1 - ease(P(s, "knock2", 0.0, 0.25)) + ease(P(s, "knock2", 1.0, 1.4)) * (1 - ease(P(s, "knock2", 2.1, 2.4)))
        legs = 1 - ease(P(s, "knock2", 0.0, 0.25))
    if during(s, "shy"): head = 0.0; legs = 0.0
    if during(s, "skeleton") or during(s, "ribs"): head = ease(P(s, "skeleton", 0.5, 1.2)) if during(s, "skeleton") else 1.0; legs = head
    if during(s, "hide"):
        k = P(s, "hide", 0.8, 1.2); r = P(s, "hide", 2.6, 3.0)
        head = 1 - ease(k) + ease(r); legs = head
    turtle(c, TX, GY + 26, 1.15, T, head=clamp(head), legs=clamp(legs), look=(-1, 0.1), blink=(T % 3.3) < 0.12)
    kiki(c, s, KX, look=(1, 0))
    pose = "present" if during(s, "cartoon") else None
    bx = BX + 60
    if during(s, "knock2"):
        pose = "point"
        k = P(s, "knock2", 0.2, 0.8)
        if 0 < k < 1: word_pop(c, "KNOCK KNOCK", TX - 40, GY - 260, k, size=44)
    bruno(c, s, bx, look=(1, 0.3), pose=pose, mood="sad" if during(s, "shy") else None)

# ---------- 7 skunk (meadow)
SKX = 1420
def w_skunk(c, s):
    t = s.t
    zoom = 1.0 + 0.07 * ease(P(s, "skunk_in", 1.8, 2.3)) * (1 - ease(P(s, "perfect", 1.0, 1.8)))
    camx, zoom = cam_base(s, 40, zoom)
    return camx, zoom, lambda: _w_skunk(c, s)

def skunk_state(s):
    t = s.t; si, bo = B_(s, "skunk_in"), B_(s, "backoff")
    if t < si["t0"]: return None
    x = lerp(2150, SKX, ease(prog(t, si["t0"], si["t0"] + 1.0)))
    walking = t < si["t0"] + 1.0
    stamp = prog(t, si["t0"] + 1.1, si["t0"] + 1.7)
    stand = ease(prog(t, si["t0"] + 1.8, si["t0"] + 2.2))
    if t >= B_(s, "enough")["t0"] + 1.0: stand = 1 - ease(prog(t, B_(s, "enough")["t0"] + 1.0, B_(s, "enough")["t0"] + 1.5))
    if during(s, "warn"):
        k = P(s, "warn", 1.2, 2.0); stand = ease(P(s, "warn", 2.6, 3.1)) if k >= 1 else stand
    return x, walking, stand, stamp if 0 < stamp < 1 else 0.0

SKB, SKK = 1000, 540
def _w_skunk(c, s):
    t = s.t; T = s.T
    kiki(c, s, SKK, look=(1, 0))
    bx = SKB
    if during(s, "backoff"): bx = lerp(SKB, SKB - 160, ease(P(s, "backoff", 0.3, 2.3)))
    if during(s, "stamp") or after(s, "stamp"): bx = SKB - 160
    hs = 0.0
    if during(s, "tryhand"): hs = ease(P(s, "tryhand", 1.6, 2.1))
    if during(s, "topple"): hs = 1.0
    if hs > 0:
        wob = 0.18 * math.sin(T * 9) if during(s, "topple") else 0.0
        fall = ease(P(s, "topple", 0.6, 1.2)) if during(s, "topple") else 0.0
        bruno(c, s, bx + 120 * fall, look=(0, 1), rot=math.pi * hs * (1 - fall) + wob * (1 - fall) + (math.pi / 2) * fall,
              jump=-320 * hs * (1 - fall) - 150 * fall, pose="both_up", mood="panic" if fall > 0 else "excited", shadow=False)
    else:
        tiptoe = during(s, "backoff")
        bruno(c, s, bx, look=(1, 0.2), jump=-8 * abs(math.sin(T * 6)) if tiptoe else 0.0,
              mood="shock" if during(s, "perfect") else None)
    st = skunk_state(s)
    if st:
        x, walking, stand, stamp = st
        skunk(c, x, GY + 30, 1.45, T, walk=T * 8 if walking else 0.0, flip=True, look=(-1, 0), stand=stand, stamp=stamp)
        if after(s, "perfect", 1.4) and not after(s, "stamp"):
            stink(c, x + 20, GY - 260, T, 0.7, n=3, h=120)
        if during(s, "perfect"):
            q = P(s, "perfect", 0.2, 0.5)
            if q > 0:
                c.save(); c.translate(SKB - 160, GY - 470); c.rotate(-0.08)
                rrect(c, -70, -60, 140, 110, 16); fill_stroke(c, (1, 1, 1), lw=6)
                big_text(c, "10", 0, 34, 90, fill=(0.10, 0.62, 0.30), sw=0); c.restore()

# ---------- 8 bear + beehive (forest)
HVX, HVY = 380, 470                                                      # hive hanging from a branch (left)
BRX = 620; BKX = 975
def w_bear(c, s):
    t = s.t
    zoom = 1.0 + 0.06 * ease(P(s, "poke", 0.4, 0.9)) * (1 - ease(P(s, "how", 0.6, 1.4)))
    camx, zoom = cam_base(s, -80, zoom)
    return camx, zoom, lambda: _w_bear(c, s)

def _w_bear(c, s):
    t = s.t; T = s.T
    tree_trunk(c, 130, -300, GY + 10, w=110)
    leafy_branch(c, 100, HVX + 220, HVY - 30, T, 1.0)
    sway = 0.05 * math.sin(T * 1.3)
    poked = after(s, "poke", 0.5)
    if poked and not after(s, "bear_in"): sway += 0.12 * math.sin(T * 9) * (1 - prog(t, t_of(s, "poke") + 0.5, t_of(s, "poke") + 2.5))
    bite = ease(P(s, "bear_in", 2.0, 2.4)) if after(s, "bear_in") else 0.0
    hive(c, HVX, HVY - 20, 0.9, sway=sway, bite=bite)
    nb = 4 + (8 if poked and not after(s, "bear_in") else 0)
    swarm(c, HVX, HVY + 120, T, n=nb, r=110 if poked else 70, s=0.5, seed=3)
    # the bear walks in from the left behind the trunk, reaches up and scoops comb
    if after(s, "bear_in"):
        bx = lerp(-260, HVX - 130, ease(P(s, "bear_in", 0.0, 1.6)))
        reach = ease(P(s, "bear_in", 1.6, 2.1)) * (1 - ease(P(s, "larvae", 3.0, 3.6))) if not after(s, "protein") else 0.0
        if after(s, "protein"): reach = 0.0
        bear(c, bx, GY + 10, 0.85, T, walk=T * 5 if P(s, "bear_in", 0.0, 1.6) < 1 else 0.0, look=(1, -0.6) if reach > 0.3 else (1, 0.1),
             reach=reach, chew=T if after(s, "larvae") else 0.0, blink=(T % 4.3) < 0.12)
        swarm(c, bx + 40, GY - 420, T, n=4, r=70, s=0.45, seed=7)
    kiki(c, s, BKX, look=(-1, 0))
    bx = BRX; jump = 0.0; pose = None; look = (-1, -0.5)
    if during(s, "beartry"): pose = "present"
    if during(s, "poke"):
        q = P(s, "poke", 0.0, 0.5)
        bx = lerp(BRX, HVX + 150, ease(q)) if q < 1 else HVX + 150
        pose = "both_up"; jump = -70 * math.sin(math.pi * P(s, "poke", 0.4, 0.8))
        run = P(s, "poke", 1.0, 2.8)
        if run > 0:
            bx = lerp(HVX + 150, BRX + 40, ease(run)) + 40 * math.sin(run * 12); look = (1, -0.3); jump = 0.0
    if during(s, "how"): bx = BRX + 40; pose = "both_up"
    bruno(c, s, bx, look=look, pose=pose, jump=jump, mood="panic" if during(s, "poke") and P(s, "poke", 1.0, 1.1) > 0 else None)
    if during(s, "poke") and P(s, "poke", 1.0, 1.1) > 0 or during(s, "how"):
        swarm(c, bx, GY - 330, T, n=5, r=80, s=0.45, seed=5)

# ---------- 9 sloth (forest)
SLX, SLY = 360, 300                                                      # branch line + sloth
def w_sloth(c, s):
    t = s.t
    zoom = 1.0 + 0.10 * ease(P(s, "slowturn", 0.4, 1.6)) * (1 - ease(P(s, "green", 0.8, 1.6)))
    camx = -120 * ease(P(s, "slowturn", 0.0, 1.4)) * (1 - ease(P(s, "green", 0.8, 1.8)))
    camx, zoom = cam_base(s, camx - 40, zoom)
    return camx, zoom, lambda: _w_sloth(c, s)

def _w_sloth(c, s):
    t = s.t; T = s.T
    tree_trunk(c, 110, -300, GY + 10, w=100)
    leafy_branch(c, 60, 720, SLY, T, 1.1)
    turn = ease(P(s, "slowturn", 0.4, 3.0)) if after(s, "slowturn") else 0.0
    sloth(c, SLX, SLY + 6, 0.95, T, turn=turn, green=1.0, blink=(T % 5.1) < 0.2)
    if after(s, "garden") and not after(s, "stamp"):
        C.moth(c, SLX + 60 + 20 * math.sin(T * 2), SLY + 260 + 16 * math.cos(T * 3), 0.8, T * 9)
    kiki(c, s, 985, look=(-1, -0.3))
    pose = "point" if during(s, "green") else None
    bruno(c, s, 645, look=(-1, -0.7) if after(s, "slowturn") else (-1, 0), pose=pose,
          mood="excited" if during(s, "want") else None)

# ---------- outro (snow): Bruno marches off, the lemming wanders the other way
def w_outro(c, s):
    camx, zoom = cam_base(s, -40, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    cliff_sign(c, SX - 90, GY, 1.0)
    kiki(c, s, KX2, look=(-1, 0))
    bx = BX2; marching = False
    if after(s, "follow"):
        q = P(s, "follow", 0.0, 1.8); bx = lerp(BX2, BX2 - 110, ease(q)); marching = q < 1
    if after(s, "hey"): bx = BX2 - 110
    bruno(c, s, bx, look=(-1, 0) if not after(s, "follow", 1.9) else (1, 0.2), jump=-10 * abs(math.sin(T * 8)) if marching else 0.0,
          pose="wave" if during(s, "last") else None)
    scarves(c, s, KX2, bx)
    lx = BX2 + 160; walking = False; flip = True
    if after(s, "follow", 0.6):
        q = P(s, "follow", 0.6, 3.6); lx = lerp(BX2 + 160, BX2 + 900, ease(q)); walking = q < 1; flip = False
    lemming(c, lx, GY + 30, 1.25, T, walk=T * 6 if walking else 0.0, flip=flip, look=(1, 0.1))

WORLD = {"intro": w_intro, "lemming": w_lemming, "elephant": w_elephant, "mouse": w_mouse, "camel": w_camel,
         "possum": w_possum, "turtle": w_turtle, "skunk": w_skunk, "bear": w_bear, "sloth": w_sloth, "outro": w_outro}

def montage_myths(c, who, T):
    if who == "lemming":
        for i in range(3): lemming(c, W / 2 - 260 + 260 * i, 860 + 20 * (i % 2), 2.4, T, walk=T * 6, look=(1, 0.2))
    elif who == "elephant":
        C.elephant(c, W / 2 - 200, 900, 1.0, T, trunk=-1.0, flip=True, ear=1, smile=0.2)
        mouse(c, W / 2 + 380, 900, 2.2, T, look=(-1, 0), flip=True)
    elif who == "mouse":
        cheese(c, W / 2 + 120, 900, 2.4)
        mouse(c, W / 2 - 360, 900, 2.0, T, sniff=T, look=(1, 0))
    elif who == "camel":
        camel(c, W / 2 - 60, 980, 1.05, T, chew=T, look=(1, 0.3))
    elif who == "possum":
        opossum(c, W / 2, 800, 2.4, T, dead=1.0, twitch=math.sin(T * 6))
    else:
        leafy_branch(c, W / 2 - 600, W / 2 + 600, 300, T, 1.2)
        sloth(c, W / 2, 306, 1.2, T, turn=1.0)

# ================================================================== info panels
def panel_bg(c, col=(0.98, 0.96, 0.90)):
    c.rectangle(PX, PY, PW, PH); c.set_source_rgb(*col); c.fill()

def clapper(c, x, y, s=1.0, open_=0.0, txt="1958"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -60, 220, 150, 10); fill_stroke(c, (0.12, 0.12, 0.14), lw=5)
    c.save(); c.translate(-110, -60); c.rotate(-0.5 * open_)
    c.rectangle(0, -34, 220, 34); fill_stroke(c, (0.96, 0.96, 0.96), lw=5)
    for k in range(5):
        c.move_to(20 + k * 44, -34); c.line_to(44 + k * 44, 0); c.line_to(64 + k * 44, 0); c.line_to(40 + k * 44, -34); c.close_path()
        c.set_source_rgb(0.12, 0.12, 0.14); c.fill()
    c.restore()
    c.select_font_face("Anton"); c.set_font_size(64); e = c.text_extents(txt); c.move_to(-e.x_advance / 2, 50); c.set_source_rgb(1, 1, 1); show(c, txt)
    c.restore()

def draw_oscar(c, s):
    panel_bg(c, (0.16, 0.17, 0.24))
    film_frame(c, PX + PW / 2, PY + 200, 430, 240, s.T, lambda cc: bw_cliff_scene(cc, 430, 240, s.T, 1.0))
    a = ease(P(s, "oscar", 2.0, 2.5))
    grouped(c, a, lambda: (label(c, "WHITE WILDERNESS (1958)", PX + PW / 2, PY + 380, 40, col=(1, 0.86, 0.3)),
                           label(c, "WON AN OSCAR FOR BEST DOCUMENTARY", PX + PW / 2, PY + 420, 26, col=(1, 1, 1))))

def draw_staged(c, s):
    panel_bg(c)
    clapper(c, PX + 190, PY + 230, 1.1, open_=0.5 + 0.5 * math.sin(min(1, P(s, "staged", 0.3, 0.8)) * math.pi), txt="TAKE 2")
    a = ease(P(s, "staged", 0.8, 1.2))
    grouped(c, a, lambda: (label(c, "A CANADIAN TV", PX + 470, PY + 160, 40), label(c, "INVESTIGATION", PX + 470, PY + 205, 40),
                           label(c, "FOUND:", PX + 470, PY + 250, 40)))
    b = ease(P(s, "staged", 1.4, 1.8))
    c.save(); c.translate(PX + 470, PY + 340); c.rotate(-0.12); c.scale(0.7 + 0.3 * back(b), 0.7 + 0.3 * back(b))
    grouped(c, b, lambda: (rrect(c, -150, -50, 300, 90, 14), fill_stroke(c, (0.86, 0.12, 0.16), lw=6),
                           label(c, "STAGED", 0, 24, 64, col=(1, 1, 1))))
    c.restore()

def draw_pushed(c, s):
    panel_bg(c, (0.86, 0.92, 0.98))
    x0, y0 = PX, PY
    c.move_to(x0, y0 + 210); c.line_to(x0 + 330, y0 + 210); c.line_to(x0 + 360, y0 + PH); c.line_to(x0, y0 + PH); c.close_path()
    fill_stroke(c, (0.62, 0.62, 0.68), lw=5)
    c.rectangle(x0, y0 + 196, 336, 16); c.set_source_rgb(*SNOW); c.fill()
    c.rectangle(x0 + 360, y0 + 360, PW - 360, PH - 360); c.set_source_rgb(0.32, 0.56, 0.80); c.fill()   # the river
    for k in range(3):
        c.move_to(x0 + 380, y0 + 385 + k * 20); c.line_to(x0 + PW, y0 + 385 + k * 20 + 4 * math.sin(s.T * 2 + k))
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.stroke()
    # a lorry/crate icon: brought in from far away
    a = ease(P(s, "pushed", 0.2, 0.7))
    def crate():
        rrect(c, x0 + 40, y0 + 90, 150, 100, 10); fill_stroke(c, (0.80, 0.58, 0.34), lw=5)
        for k in range(3): lemming(c, x0 + 80 + 40 * k, y0 + 160, 0.45, s.T)
        label(c, "BROUGHT IN FROM FAR AWAY", x0 + 230, y0 + 66, 30)
    grouped(c, a, crate)
    b = P(s, "pushed", 2.2, 4.2)
    if b > 0:
        for i in range(3):
            q = clamp(b * 1.6 - i * 0.3)
            if q <= 0: continue
            lx = x0 + 250 + 90 * q; ly = y0 + 196 + (0 if q < 0.5 else 380 * (q - 0.5) ** 2 * 4)
            lemming(c, min(lx, x0 + 380), min(ly, y0 + 370), 0.55, s.T, flip=False, look=(1, 0.5))
        arrow(c, x0 + 150, y0 + 260, x0 + 300, y0 + 200, a=clamp(b * 3), col=(0.86, 0.12, 0.16))
        label(c, "PUSHED", x0 + 120, y0 + 300, 46, a=clamp(b * 3), col=(0.86, 0.12, 0.16))
    label(c, "INTO A RIVER", x0 + 500, y0 + 340, 34, a=ease(P(s, "pushed", 3.0, 3.4)))

def draw_boom(c, s):
    panel_bg(c)
    x0, y0 = PX + 70, PY + 360; w, h = PW - 140, 250
    c.move_to(x0, y0); c.line_to(x0 + w, y0); c.move_to(x0, y0); c.line_to(x0, y0 - h)
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    label(c, "YEARS", x0 + w / 2, y0 + 50, 32); label(c, "LEMMINGS", x0 + 10, y0 - h - 20, 28)
    q = ease(P(s, "boom", 0.2, 2.6)); n = 80
    c.move_to(x0, y0 - 30)
    for i in range(1, int(n * q) + 1):
        xx = x0 + w * i / n; ph = (i / n) * 3.0
        yy = y0 - 30 - 190 * max(0, math.sin(ph * math.pi * 2 / 2.0)) ** 3
        c.line_to(xx, yy)
    c.set_source_rgb(0.86, 0.40, 0.16); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    for i, (xx, lab) in enumerate(((x0 + w * 0.17, "BOOM"), (x0 + w * 0.83, "BOOM"))):
        a = ease(P(s, "boom", 1.0 + 1.2 * i, 1.4 + 1.2 * i))
        label(c, lab, xx, y0 - 240, 36, a=a, col=(0.86, 0.40, 0.16))
    label(c, "THEN THEY SPREAD OUT", PX + PW / 2, PY + 70, 34, a=ease(P(s, "boom", 3.0, 3.4)))

def draw_swim(c, s):
    panel_bg(c, (0.86, 0.92, 0.98))
    c.rectangle(PX, PY + 220, PW, PH - 220); c.set_source_rgb(0.40, 0.66, 0.88); c.fill()
    for k in range(4):
        c.move_to(PX, PY + 240 + k * 40); c.line_to(PX + PW, PY + 240 + k * 40 + 6 * math.sin(s.T * 2 + k))
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.stroke()
    q = P(s, "swim", 0.3, 4.0)
    lx = PX + 80 + 480 * q
    lemming(c, lx, PY + 250, 0.9, s.T, walk=s.T * 6, look=(1, 0))
    c.rectangle(PX, PY + 236, PW, 30); c.set_source_rgba(0.40, 0.66, 0.88, 0.7); c.fill()
    for k in range(4):
        c.arc(lx - 60 - 18 * k, PY + 244 + 4 * math.sin(s.T * 6 + k), 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    label(c, "GOOD SWIMMERS, NOT JUMPERS", PX + PW / 2, PY + 100, 34, a=ease(P(s, "swim", 1.0, 1.4)))

def draw_startle(c, s):
    panel_bg(c)
    c.save(); c.translate(PX + 230, PY + 400)                                  # a big elephant foot
    rrect(c, -120, -300, 240, 300, 60); fill_stroke(c, (0.62, 0.64, 0.70), lw=6)
    for k in range(3): c.arc(-70 + 70 * k, -6, 24, math.pi, 2 * math.pi); fill_stroke(c, (0.92, 0.90, 0.86), lw=4)
    c.restore()
    q = P(s, "startle", 0.6, 1.2)
    mouse(c, PX + 470 - 60 * ease(q), PY + 410, 1.2, s.T, walk=s.T * 9, flip=True, look=(-1, 0))
    if q > 0.3:
        big_text(c, "!", PX + 420, PY + 230 + 10 * math.sin(s.T * 12), 110, fill=(1, 0.86, 0.3), sw=10)
    label(c, "STARTLED, NOT SCARED", PX + PW / 2, PY + 64, 38, a=ease(P(s, "startle", 2.4, 2.8)))

def speaker(c, x, y, s=1.0, T=0.0, on=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -40, -60, 80, 120, 12); fill_stroke(c, (0.24, 0.26, 0.32), lw=5)
    c.arc(0, -22, 18, 0, 2 * math.pi); fill_stroke(c, (0.50, 0.52, 0.58), lw=4)
    c.arc(0, 28, 26, 0, 2 * math.pi); fill_stroke(c, (0.50, 0.52, 0.58), lw=4)
    for k in range(3):
        r = 60 + k * 30 + 10 * ((T * 3) % 1)
        c.arc(0, 0, r, -0.6, 0.6); c.set_source_rgba(*INK, on * (1 - k * 0.25)); c.set_line_width(5); c.stroke()
    c.restore()

def draw_bees(c, s):
    panel_bg(c, (0.98, 0.95, 0.80))
    hive(c, PX + PW / 2, PY + 40, 1.2, sway=0.04 * math.sin(s.T * 2))
    swarm(c, PX + PW / 2, PY + 260, s.T, n=9, r=170, s=0.7, seed=2)

def draw_study(c, s):
    panel_bg(c, (0.94, 0.90, 0.78))
    speaker(c, PX + 110, PY + 300, 1.0, s.T)
    for i in range(3):
        q = P(s, "study", 2.4 + 0.3 * i, 6.0 + 0.3 * i)
        ex = PX + 330 + 150 * i + 260 * ease(q)
        c.save(); c.rectangle(PX, PY, PW, PH); c.clip()
        C.elephant(c, ex, PY + 400, 0.36 - 0.06 * (i == 2), s.T, walk=s.T * 6 if 0 < q < 1 else 0.0, flip=True, ear=1.0)
        c.restore()
    a = ease(P(s, "study", 3.0, 3.5))
    c.save(); c.translate(PX + PW / 2, PY + 90)
    grouped(c, a, lambda: (rrect(c, -200, -50, 400, 90, 16), fill_stroke(c, (1, 1, 1), lw=5),
                           label(c, "16 OF 17 LEFT", 0, 24, 56, col=(0.86, 0.12, 0.16))))
    c.restore()
    label(c, "HALF WITHIN 10 SECONDS", PX + PW / 2, PY + PH - 30, 30, a=ease(P(s, "study", 6.0, 6.5)))

def box_hive(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(2):
        c.rectangle(-46, -60 - 50 * k, 92, 50); fill_stroke(c, (0.98, 0.80, 0.34) if k else (0.96, 0.72, 0.28), lw=4)
    c.rectangle(-54, -172, 108, 14); fill_stroke(c, (0.80, 0.56, 0.30), lw=4)
    c.rectangle(-20, -14, 40, 8); c.set_source_rgb(*INK); c.fill()
    c.restore()

def draw_fence(c, s):
    panel_bg(c, (0.84, 0.94, 0.80))
    y = PY + 330
    c.rectangle(PX, y + 10, PW, PH - 340); c.set_source_rgb(0.56, 0.80, 0.40); c.fill()
    for k in range(5):                                                       # crops behind the fence
        for j in range(3):
            c.move_to(PX + 60 + 130 * k + 30 * j, y + 140); c.line_to(PX + 60 + 130 * k + 30 * j, y + 80)
            c.set_source_rgb(0.26, 0.56, 0.22); c.set_line_width(6); c.stroke()
            ell(c, PX + 60 + 130 * k + 30 * j, y + 76, 9, 14); c.set_source_rgb(0.98, 0.80, 0.30); c.fill()
    for k in range(4):
        px = PX + 70 + 170 * k
        c.rectangle(px - 8, y - 160, 16, 180); fill_stroke(c, (0.58, 0.40, 0.24), lw=4)
    c.move_to(PX + 70, y - 140); c.line_to(PX + 70 + 510, y - 140); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for k in range(3):
        a = ease(P(s, "fence", 0.4 + 0.3 * k, 0.8 + 0.3 * k))
        if a > 0: box_hive(c, PX + 155 + 170 * k, y - 20 + 10 * (1 - a), 0.9)
    swarm(c, PX + PW / 2, y - 200, s.T, n=6, r=200, s=0.45, seed=9)
    label(c, "BEEHIVE FENCE", PX + PW / 2, PY + 70, 42, a=ease(P(s, "fence", 1.4, 1.8)))

def draw_diet(c, s):
    panel_bg(c)
    items = (("SEEDS", lambda x, y: [ell(c, x + dx, y + dy, 10, 6) or fill_stroke(c, (0.86, 0.72, 0.40), lw=3) for dx, dy in ((-20, 0), (0, -12), (20, 4), (-6, 14), (14, -24))]),
             ("GRAINS", lambda x, y: [ell(c, x + dx, y + dy, 7, 14) or fill_stroke(c, (0.96, 0.82, 0.36), lw=3) for dx, dy in ((-16, 0), (0, -10), (16, 0), (-8, -30), (8, -30))]),
             ("FRUIT", lambda x, y: KS.apple(c, x, y, 40)),
             ("SWEETS", lambda x, y: KS.cookie(c, x, y, 40)))
    for i, (lab, fn) in enumerate(items):
        a = ease(P(s, "diet", 0.4 + 0.5 * i, 0.8 + 0.5 * i))
        x = PX + 95 + 157 * i; y = PY + 200
        def one(fn=fn, x=x, y=y, lab=lab):
            c.save(); c.translate(x, y); c.scale(1.7, 1.7); c.translate(-x, -y); fn(x, y); c.restore()
            label(c, lab, x, y + 120, 34)
        grouped(c, a, one)
    mouse(c, PX + PW / 2 - 40, PY + PH - 30, 1.2, s.T, sniff=s.T, look=(1, -0.2))

def draw_putoff(c, s):
    panel_bg(c)
    cheese(c, PX + 220, PY + 330, 1.2)
    stink(c, PX + 220, PY + 230, s.T, 1.0, n=5, h=140)
    mouse(c, PX + 480, PY + 330, 1.3, s.T, flip=True, look=(1, 0), yuck=1.0)
    word_pop(c, "NO THANKS", PX + 470, PY + 170, P(s, "putoff", 1.0, 1.3), size=46, col=(1, 1, 1))
    q = ease(P(s, "putoff", 0.2, 0.6))
    label(c, "\"EVOLVED ALMOST ENTIRELY WITHOUT CHEESE\"", PX + PW / 2, PY + 70, 26, a=q)
    label(c, "DAVID HOLMES, ANIMAL BEHAVIOUR EXPERT", PX + PW / 2, PY + 104, 20, a=q, col=(0.40, 0.40, 0.46))

def draw_hungry(c, s):
    panel_bg(c)
    for i, (fn, lab) in enumerate(((lambda x, y: seeds_plate(c, x, y, 1.2), "FAVOURITES"), (lambda x, y: cheese(c, x, y, 0.8), "ONLY IF HUNGRY"))):
        x = PX + 170 + 330 * i; y = PY + 300
        fn(x, y)
        label(c, lab, x, y + 80, 32, col=(0.10, 0.62, 0.30) if i == 0 else (0.86, 0.40, 0.16))
    big_text(c, ">", PX + PW / 2, PY + 290, 110, fill=(1, 0.86, 0.3), sw=10)

def peanut_jar(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -170, 140, 170, 24); fill_stroke(c, (0.80, 0.56, 0.30), lw=6)
    rrect(c, -76, -200, 152, 40, 10); fill_stroke(c, (0.86, 0.20, 0.20), lw=5)
    rrect(c, -56, -126, 112, 70, 10); fill_stroke(c, (0.99, 0.96, 0.86), lw=4)
    ell(c, -16, -92, 14, 9); fill_stroke(c, (0.88, 0.70, 0.44), lw=3); ell(c, 14, -92, 14, 9); fill_stroke(c, (0.88, 0.70, 0.44), lw=3)
    c.restore()

def draw_peanut(c, s):
    panel_bg(c)
    peanut_jar(c, PX + 200, PY + 380, 1.1)
    cheese(c, PX + 480, PY + 380, 0.8)
    big_text(c, "BAIT", PX + 200, PY + 120, 60, fill=(0.10, 0.62, 0.30), sw=6)
    c.save(); c.translate(PX + 480, PY + 300)
    KS_x = ease(P(s, "peanut", 0.8, 1.2))
    c.move_to(-80, -80); c.line_to(80, 80); c.move_to(80, -80); c.line_to(-80, 80)
    c.set_source_rgba(0.86, 0.12, 0.16, KS_x); c.set_line_width(14); c.set_line_cap(1); c.stroke()
    c.restore()

def draw_fat(c, s):
    panel_bg(c)
    hump_cut(c, PX + PW / 2, PY + 380, 1.6, T=s.T)
    label(c, "FAT", PX + PW / 2, PY + 300, 70, col=(0.86, 0.55, 0.05), a=ease(P(s, "fat", 0.6, 1.0)))
    label(c, "NOT WATER", PX + PW / 2, PY + 90, 50, col=(0.86, 0.12, 0.16), a=ease(P(s, "fat", 1.0, 1.4)))

def draw_flop(c, s):
    panel_bg(c)
    for i, (lab, hp, fl, col) in enumerate((("WELL FED", 1.0, 0.0, (0.10, 0.62, 0.30)), ("HUNGRY", 0.35, 1.0, (0.86, 0.40, 0.16)))):
        x = PX + 170 + 320 * i
        a = ease(P(s, "flop", 0.4 + 1.6 * i, 0.8 + 1.6 * i))
        def one(x=x, hp=hp, fl=fl, lab=lab, col=col):
            c.save(); c.translate(x, PY + 380); c.scale(0.55, 0.55); camel(c, 0, 0, 1.0, s.T, hump=hp, flop=fl, look=(1, 0.3)); c.restore()
            label(c, lab, x, PY + 440, 36, col=col)
        grouped(c, a, one)

def draw_drink(c, s):
    panel_bg(c, (0.86, 0.92, 0.98))
    q = ease(P(s, "drink", 0.6, 4.6))
    x0, y0, w, h = PX + 380, PY + 100, 200, 300                              # a big tank filling up
    c.rectangle(x0, y0, w, h); fill_stroke(c, (1, 1, 1), lw=6)
    c.rectangle(x0 + 3, y0 + h * (1 - q), w - 6, h * q - 3); c.set_source_rgb(0.40, 0.70, 0.92); c.fill()
    for k in range(1, 4):
        yy = y0 + h * k / 4; c.move_to(x0, yy); c.line_to(x0 + 24, yy); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    label(c, "%d L" % int(round(75 * q)), x0 + w / 2, y0 - 20, 54)
    c.save(); c.translate(PX + 190, PY + 400); c.scale(0.5, 0.5); camel(c, 0, 0, 1.0, s.T, drink=1.0, chew=s.T); c.restore()
    label(c, "IN ONE GO", PX + 190, PY + 90, 38, a=ease(P(s, "drink", 2.0, 2.4)))

def draw_faint(c, s):
    panel_bg(c, (0.94, 0.92, 0.98))
    q = ease(P(s, "faint", 0.4, 1.4))
    opossum(c, PX + PW / 2, PY + 360, 2.0, s.T, dead=q, twitch=math.sin(s.T * 6))
    for k in range(4):
        ang = s.T * 3 + k * math.pi / 2
        WS.IZ_star(c, PX + PW / 2 + 120 * math.cos(ang), PY + 160 + 30 * math.sin(ang), 18, a=q)
    label(c, "AUTOMATIC", PX + PW / 2, PY + 80, 50, col=(0.45, 0.30, 0.70), a=ease(P(s, "faint", 1.6, 2.0)))

def fox(c, x, y, s=1.0, T=0.0, walk=0.0, flip=False, look=(1, 0)):
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    FOX = (0.92, 0.50, 0.18)
    c.save(); c.translate(-60, -50); c.rotate(-0.5 + 0.1 * math.sin(T * 4)); ell(c, -40, 0, 50, 22); fill_stroke(c, FOX, lw=4)
    ell(c, -78, 0, 14, 12); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
    for i, dx in enumerate((-40, -20, 24, 44)):
        ph = walk * 2 + (0 if i % 2 else math.pi)
        c.move_to(dx, -30); c.line_to(dx + 8 * math.sin(ph), 0); c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(1); c.stroke_preserve()
        c.set_source_rgb(0.30, 0.20, 0.16); c.set_line_width(7); c.stroke()
    ell(c, 0, -50, 60, 28); fill_stroke(c, FOX, lw=4)
    c.save(); c.translate(64, -74)
    for ex in (-14, 6):
        c.move_to(ex - 10, -14); c.line_to(ex, -44); c.line_to(ex + 10, -14); c.close_path(); fill_stroke(c, FOX, lw=3)
    c.move_to(-20, -14); c.curve_to(0, -24, 30, -10, 46, 6); c.curve_to(20, 16, -10, 18, -22, 8); c.close_path(); fill_stroke(c, FOX, lw=4)
    c.move_to(10, 6); c.curve_to(26, 14, 40, 10, 46, 6); c.set_source_rgb(1, 1, 1); c.set_line_width(0); c.new_path()
    c.arc(46, 6, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    C.eye(c, 4, -6, 6, look=look)
    c.restore(); c.restore()

def draw_smell(c, s):
    panel_bg(c, (0.94, 0.96, 0.90))
    opossum(c, PX + 220, PY + 380, 1.6, s.T, dead=1.0, twitch=math.sin(s.T * 6))
    stink(c, PX + 220, PY + 300, s.T, 1.0, n=5, h=180)
    q = P(s, "smell", 1.4, 5.0)
    fx = PX + 560 - 120 * ease(prog(q, 0, 0.35)) + 260 * ease(prog(q, 0.55, 1.0))
    fox(c, fx, PY + 400, 1.1, s.T, walk=s.T * 7 if (q < 0.35 or q > 0.55) else 0.0, flip=q < 0.5, look=(-1, 0))
    if 0.35 < q < 0.55: word_pop(c, "EWW", PX + 440, PY + 200, prog(q, 0.36, 0.42), size=50)

def draw_wake(c, s):
    panel_bg(c)
    clock_face(c, PX + 180, PY + 250, 110, 4 * ease(P(s, "wake", 0.4, 3.0)))
    label(c, "4 MINUTES", PX + 470, PY + 200, 48, a=ease(P(s, "wake", 0.4, 0.8)))
    label(c, "TO", PX + 470, PY + 260, 34, a=ease(P(s, "wake", 1.0, 1.4)))
    label(c, "4 HOURS", PX + 470, PY + 330, 58, col=(0.86, 0.40, 0.16), a=ease(P(s, "wake", 1.6, 2.0)))

def draw_skeleton(c, s):
    panel_bg(c, (0.10, 0.16, 0.30))
    turtle(c, PX + PW / 2, PY + 380, 2.2, s.T, head=1.0, legs=1.0, look=(1, 0), xray=ease(P(s, "skeleton", 0.6, 1.4)))
    label(c, "X-RAY", PX + 80, PY + 70, 40, col=(0.70, 0.90, 1.0))

def draw_ribs(c, s):
    panel_bg(c, (0.10, 0.16, 0.30))
    turtle(c, PX + PW / 2, PY + 380, 2.2, s.T, head=1.0, legs=1.0, look=(1, 0), xray=1.0)
    for i, (lab, x, y, tx, ty) in enumerate((("BACKBONE", PX + 140, PY + 110, PX + PW / 2 - 40, PY + 205),
                                             ("RIBS", PX + 540, PY + 110, PX + PW / 2 + 130, PY + 260))):
        a = ease(P(s, "ribs", 0.6 + 1.0 * i, 1.0 + 1.0 * i))
        label(c, lab, x, y, 38, a=a, col=(1, 0.86, 0.3)); arrow(c, x, y + 14, tx, ty, a=a, col=(1, 0.86, 0.3), lw=6)

def draw_hide(c, s):
    panel_bg(c)
    k = ease(P(s, "hide", 0.8, 1.2)) * (1 - ease(P(s, "hide", 2.6, 3.0)))
    turtle(c, PX + 220, PY + 380, 1.6, s.T, head=1 - k, legs=1 - k, look=(1, 0))
    label(c, "HIDE", PX + 220, PY + 110, 54, col=(0.10, 0.62, 0.30))
    turtle(c, PX + 500, PY + 380, 1.0, s.T, head=0.0, legs=0.0)
    c.save(); c.translate(PX + 500, PY + 300)
    c.move_to(-90, -90); c.line_to(90, 90); c.move_to(90, -90); c.line_to(-90, 90)
    c.set_source_rgba(0.86, 0.12, 0.16, ease(P(s, "hide", 3.2, 3.6))); c.set_line_width(14); c.set_line_cap(1); c.stroke(); c.restore()
    label(c, "STEP OUT", PX + 500, PY + 110, 54, col=(0.86, 0.12, 0.16), a=ease(P(s, "hide", 3.2, 3.6)))

def draw_warn(c, s):
    panel_bg(c, (0.94, 0.98, 0.90))
    q = P(s, "warn", 0.0, 9.0)
    steps = (("1. STAMP", 0.0), ("2. HANDSTAND", 0.33), ("3. TAIL UP", 0.66))
    for i, (lab, t0) in enumerate(steps):
        a = ease(prog(q, t0 * 0.6 + 0.05, t0 * 0.6 + 0.12))
        x = PX + 115 + 215 * i
        def one(x=x, i=i, lab=lab):
            skunk(c, x, PY + 330, 0.95, s.T, stand=1.0 if i else 0.0, stamp=(s.T * 2) % 1 if i == 0 else 0.0)
            label(c, lab, x, PY + 420, 30)
        grouped(c, a, one)
    label(c, "SPOTTED SKUNK", PX + PW / 2, PY + 70, 40, a=ease(P(s, "warn", 0.3, 0.7)))

def draw_enough(c, s):
    panel_bg(c)
    skunk(c, PX + 200, PY + 360, 1.5, s.T, stand=1.0)
    q = P(s, "enough", 0.8, 3.0)
    fox(c, PX + 470 + 200 * ease(prog(q, 0.3, 1.0)), PY + 380, 1.1, s.T, walk=s.T * 8 if q > 0.3 else 0.0, flip=False, look=(-1, 0) if q < 0.3 else (1, 0))
    if q < 0.3 and q > 0: word_pop(c, "!", PX + 480, PY + 200, prog(q, 0, 0.1), size=80)
    label(c, "NO SPRAY NEEDED", PX + 450, PY + 90, 40, col=(0.10, 0.62, 0.30), a=ease(P(s, "enough", 2.6, 3.0)))

def draw_refill(c, s):
    panel_bg(c)
    q = ease(P(s, "refill", 0.4, 4.0))
    x0, y0, w, h = PX + 120, PY + 200, 420, 70
    rrect(c, x0, y0, w, h, 30); fill_stroke(c, (1, 1, 1), lw=6)
    rrect(c, x0 + 6, y0 + 6, max(1e-3, (w - 12) * (0.1 + 0.9 * q)), h - 12, 26); c.set_source_rgb(0.55, 0.78, 0.30); c.fill()
    label(c, "SPRAY", x0 + w / 2, y0 - 26, 38)
    for i in range(5):
        a = ease(prog(q, i * 0.2, i * 0.2 + 0.1))
        label(c, "DAY %d" % (i + 1), x0 + 40 + i * 85, y0 + 140, 26, a=a)
    stink(c, x0 + w + 40, y0 + 40, s.T, 0.6, n=2, h=60)

def draw_larvae(c, s):
    panel_bg(c, (0.99, 0.92, 0.70))
    for row in range(4):                                                       # honeycomb with larvae
        for col in range(6):
            hx = PX + 90 + col * 96 + (48 if row % 2 else 0); hy = PY + 120 + row * 84
            c.save(); c.translate(hx, hy)
            for k in range(6):
                ang = k * math.pi / 3 + math.pi / 6; (c.move_to if k == 0 else c.line_to)(52 * math.cos(ang), 52 * math.sin(ang))
            c.close_path(); fill_stroke(c, (0.98, 0.76, 0.24), lw=4)
            if (row + col) % 3 != 0:
                a = ease(P(s, "larvae", 1.6 + 0.05 * (row * 6 + col), 2.0 + 0.05 * (row * 6 + col)))
                c.save(); c.rotate(0.6); c.arc(0, 0, 22, 0.3, 2 * math.pi - 0.3); c.set_source_rgba(0.99, 0.97, 0.92, a); c.set_line_width(16); c.set_line_cap(1); c.stroke(); c.restore()
            else:
                c.arc(0, 0, 30, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.68, 0.10, 0.9); c.fill()
            c.restore()
    rrect(c, PX + 170, PY + PH - 96, 320, 70, 20); fill_stroke(c, (1, 1, 1), lw=5)
    label(c, "BABY BEES", PX + 330, PY + PH - 46, 44, col=(0.86, 0.40, 0.16), a=ease(P(s, "larvae", 2.4, 2.8)))

def draw_protein(c, s):
    panel_bg(c)
    for i, (lab, col, val) in enumerate((("HONEY", (1.0, 0.70, 0.12), "SUGAR"), ("BABY BEES", (0.98, 0.96, 0.88), "PROTEIN"))):
        x = PX + 170 + 320 * i
        a = ease(P(s, "protein", 0.3 + 1.0 * i, 0.7 + 1.0 * i))
        def one(x=x, lab=lab, col=col, val=val, i=i):
            if i == 0: KS.honey_jar(c, x, PY + 330, 1.3)
            else:
                for k in range(3):
                    c.save(); c.translate(x - 60 + 60 * k, PY + 280); c.rotate(0.6)
                    c.arc(0, 0, 24, 0.3, 2 * math.pi - 0.3); c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_cap(1); c.stroke_preserve()
                    c.set_source_rgb(*col); c.set_line_width(15); c.stroke(); c.restore()
            label(c, lab, x, PY + 390, 34); label(c, val, x, PY + 110, 48, col=(0.86, 0.40, 0.16) if i else (0.86, 0.55, 0.05))
        grouped(c, a, one)

def draw_efence(c, s):
    panel_bg(c, (0.84, 0.94, 0.80))
    y = PY + 360
    for k in range(3): box_hive(c, PX + 220 + 110 * k, y + 20, 0.9)
    for k in range(5):
        px = PX + 90 + 120 * k
        c.rectangle(px - 7, y - 160, 14, 190); fill_stroke(c, (0.58, 0.40, 0.24), lw=4)
    for j in range(3):
        yy = y - 140 + 50 * j
        c.move_to(PX + 90, yy); c.line_to(PX + 90 + 480, yy); c.set_source_rgb(0.30, 0.30, 0.34); c.set_line_width(4); c.stroke()
    z = (s.T * 2.5) % 1
    if z < 0.35:
        W2.bolt_icon(c, PX + 560, y - 110, 1.0, a=1 - z / 0.35)
    bear(c, PX + 630, y + 60, 0.45, s.T, flip=True, look=(-1, 0), happy=0.0)
    label(c, "ZAP!", PX + 560, PY + 90, 56, col=(0.98, 0.80, 0.10), a=1.0 if z < 0.35 else 0.4)

def draw_algae(c, s):
    panel_bg(c, (0.90, 0.96, 0.92))
    c.save(); c.translate(PX + PW / 2, PY + PH / 2 + 20)                       # a magnified hair strand with algae
    for k in range(3):
        c.save(); c.rotate(-0.5 + 0.4 * k)
        rrect(c, -300, -22, 600, 44, 22); fill_stroke(c, SLOTH, lw=5)
        for j in range(9):
            for i in range(3):
                c.arc(-250 + 60 * j + 14 * i, -12 + 8 * ((i + j) % 3), 7, 0, 2 * math.pi)
                c.set_source_rgba(0.30, 0.66, 0.30, ease(P(s, "algae", 0.6 + 0.08 * j, 1.0 + 0.08 * j))); c.fill()
        c.restore()
    c.restore()
    label(c, "ONE SLOTH HAIR, ZOOMED IN", PX + PW / 2, PY + 70, 34)
    label(c, "GREEN ALGAE", PX + PW / 2, PY + PH - 34, 40, col=(0.20, 0.56, 0.24), a=ease(P(s, "algae", 1.6, 2.0)))

def beetle(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3):
        c.move_to(-12 + 12 * k, 0); c.line_to(-18 + 12 * k + 4 * math.sin(T * 10 + k), 16); c.move_to(-12 + 12 * k, 0); c.line_to(-18 + 12 * k, -16)
    c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    ell(c, 0, 0, 24, 15); fill_stroke(c, (0.30, 0.20, 0.46), lw=3)
    c.arc(24, 0, 8, 0, 2 * math.pi); fill_stroke(c, (0.20, 0.14, 0.30), lw=3)
    c.restore()

def draw_garden(c, s):
    panel_bg(c, (0.90, 0.96, 0.92))
    c.save(); c.rectangle(PX, PY, PW, PH); c.clip()
    c.translate(PX + PW / 2, PY + 110); c.scale(1.5, 1.5); c.translate(0, -150)
    sloth(c, 0, 0, 1.0, s.T, turn=1.0, green=1.0)
    c.restore()
    C.moth(c, PX + 115 + 20 * math.sin(s.T * 2), PY + 180 + 16 * math.cos(s.T * 3), 1.4, s.T * 9)
    beetle(c, PX + 565, PY + 300 + 6 * math.sin(s.T * 3), 1.5, s.T)
    label(c, "MOTHS", PX + 115, PY + 270, 34, a=ease(P(s, "garden", 2.4, 2.8)))
    label(c, "BEETLES", PX + 565, PY + 370, 34, a=ease(P(s, "garden", 3.0, 3.4)))

def draw_camo(c, s):
    panel_bg(c, (0.84, 0.92, 0.80))
    leafy_branch(c, PX - 20, PX + PW + 20, PY + 120, s.T, 1.3)
    sloth(c, PX + PW / 2, PY + 126, 0.75, s.T, turn=1.0, green=1.0)
    R = random.Random(4)
    for i in range(22):
        lx, ly = PX + R.uniform(0, PW), PY + R.uniform(160, PH)
        c.save(); c.translate(lx, ly); c.rotate(R.uniform(-1.5, 1.5)); ell(c, 0, 0, 40, 18)
        c.set_source_rgba(0.28, 0.60, 0.26, 0.85 * ease(P(s, "camo", 0.8, 1.6))); c.fill(); c.restore()
    WS.question if False else None
    PO.question(c, PX + PW - 70, PY + 90, 80, a=ease(P(s, "camo", 1.4, 1.8)))

def myth_overlays(c, s):
    k = s.seg["key"]
    if k == "lemming":
        card_panel(c, s, "oscar", None, "THE FILM", draw_oscar)
        card_panel(c, s, "staged", None, "YEARS LATER", draw_staged)
        card_panel(c, s, "pushed", None, "WHAT REALLY HAPPENED", draw_pushed)
        card_panel(c, s, "boom", None, "REAL LEMMINGS", draw_boom)
        card_panel(c, s, "swim", None, "ON THE MOVE", draw_swim)
    elif k == "elephant":
        card_panel(c, s, "startle", None, "SURPRISE!", draw_startle)
        card_panel(c, s, "bees", None, "THE REAL FEAR", draw_bees)
        card_panel(c, s, "study", None, "THE KENYA TEST", draw_study)
        card_panel(c, s, "fence", None, "ON THE FARM", draw_fence)
    elif k == "mouse":
        card_panel(c, s, "diet", None, "WHAT MICE EAT", draw_diet)
        card_panel(c, s, "putoff", None, "SMELLY CHEESE", draw_putoff)
        card_panel(c, s, "hungry", None, "IF THEY'RE HUNGRY", draw_hungry)
        card_panel(c, s, "peanut", None, "PEST EXPERTS", draw_peanut)
    elif k == "camel":
        card_panel(c, s, "fat", None, "INSIDE THE HUMP", draw_fat)
        card_panel(c, s, "flop", None, "THE HUMP", draw_flop)
        card_panel(c, s, "drink", None, "A THIRSTY CAMEL", draw_drink)
    elif k == "possum":
        card_panel(c, s, "faint", None, "A FRIGHT FAINT", draw_faint)
        card_panel(c, s, "smell", None, "THE ACT", draw_smell)
        card_panel(c, s, "wake", None, "HOW LONG?", draw_wake)
    elif k == "turtle":
        card_panel(c, s, "skeleton", None, "INSIDE THE SHELL", draw_skeleton)
        card_panel(c, s, "ribs", None, "JOINED ON", draw_ribs)
        card_panel(c, s, "hide", None, "WHAT A TURTLE CAN DO", draw_hide)
    elif k == "skunk":
        card_panel(c, s, "warn", None, "THE WARNING", draw_warn)
        card_panel(c, s, "enough", None, "USUALLY", draw_enough)
        card_panel(c, s, "refill", None, "REFILL TIME", draw_refill)
    elif k == "bear":
        card_panel(c, s, "larvae", None, "INSIDE THE HIVE", draw_larvae)
        card_panel(c, s, "protein", None, "A BEAR'S MENU", draw_protein)
        card_panel(c, s, "efence", None, "BEEKEEPERS", draw_efence)
    elif k == "sloth":
        card_panel(c, s, "algae", None, "ZOOM IN", draw_algae)
        card_panel(c, s, "garden", None, "WHO LIVES THERE", draw_garden)
        card_panel(c, s, "camo", None, "A BONUS?", draw_camo)

def myth_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno panicking in the snow as a lemming stands at the CLIFF sign: DO LEMMINGS JUMP?!"""
    s = E.make_state(30.0, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 60.0, 1.35
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "tundra", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1150
    bruno(c, s, bx, look=(1, 0.3), mood="panic", pose="both_up")
    W2.scarf(c, bx, GY - 152 + bob(s), (0.90, 0.25, 0.30))
    cliff_sign(c, 1590, GY, 0.9, left=False)
    lemming(c, 1430, GY + 20, 1.6, 1.0, look=(1, -0.2))
    c.restore()
    E.paint_layer(c, "tundra", "front", camx, zoom)
    big_text(c, "DO LEMMINGS", 560, 250, 130, fill=(1, 0.86, 0.3), sw=18)
    big_text(c, "REALLY JUMP?!", 560, 410, 140, fill=(1, 1, 1), sw=18)
    c.save(); c.translate(1075, 150); c.rotate(math.radians(10))                # a film-clapper sticker
    rrect(c, -110, -100, 220, 200, 30); fill_stroke(c, (1, 1, 1), lw=8); clapper(c, 0, 10, 0.7, open_=0.6); c.restore()
    c.save(); c.translate(475, 560); c.rotate(math.radians(-4))
    rrect(c, -385, -54, 770, 96, 48); fill_stroke(c, INK, lw=6)
    big_text(c, "CARTOON ANIMAL MYTHS: TRUE OR MYTH?", 0, 20, 44, fill=(1, 0.86, 0.3), sw=0); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

_plate_prev = E.plate
def myth_plate(setname, layer):
    """This film uses the left of the frame (animals, sign, hive, sloth): drop the framing rock there."""
    if layer == "front" and setname in ("tundra", "day", "dusk", "forest", "room"):
        key = ("_empty", "front")
        if key not in E._SURF: E._SURF[key] = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2880, 1080)
        return E._SURF[key]
    return _plate_prev(setname, layer)

# ================================================================== wire into the engine
E.plate = myth_plate
E.VERDICT.update({"MYTH": (("MYTH", "BUSTED!"), (0.86, 0.12, 0.16)), "TRUE": (("TRUE!",), (0.10, 0.62, 0.30)),
                  "MOSTLY_TRUE": (("MOSTLY", "TRUE"), (0.86, 0.55, 0.05)), "MOSTLY_MYTH": (("MOSTLY", "MYTH"), (0.90, 0.38, 0.08))})
E.VERDICT_SHORT.update({"MYTH": "MYTH", "TRUE": "TRUE", "MOSTLY_TRUE": "MOSTLY TRUE", "MOSTLY_MYTH": "MOSTLY MYTH"})
E.CARD_LABELS = ("TRUE", "MYTH")
E.ITEM_WORD = "SAYING"
E.TITLE_TEXT = "IS IT TRUE?"
E.END_SUB = "Which animal myth should we test next?"
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("LEMMINGS JUMP?", "lemming"), ("SCARED OF MICE?", "elephant"), ("MICE LOVE CHEESE?", "mouse"),
             ("WATER IN THE HUMP?", "camel"), ("PLAYING DEAD?", "possum"), ("PLANTS ON SLOTHS?", "sloth")]
E.MONTAGE_ART = montage_myths
E.TITLE_SUB = "Cartoon animal myths put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = myth_overlays
E.FRAME_FILTER = myth_filter
E.thumbnail = thumbnail
E.QA_ACTS = tuple(dict.fromkeys(b["act"] for sg in SEGMENTS for b in sg["beats"] if b["act"]))
E.TEXTS = dict(
    title="Did Disney Fake the Lemmings? Cartoon Animal Myths Put to the Test 🐹",
    hook=("Do lemmings really jump off cliffs, or did a famous 1958 nature film fake it? Are elephants scared of mice? "
          "Do mice love cheese, and is there water in a camel's hump? Kiki and Bruno put nine animal myths from cartoons "
          "and films to the test: true, or myth? Guess along and keep score!"),
    facts=("Facts checked against the sources: White Wilderness (1958) and the staged lemming scene (Alaska Department of "
           "Fish and Game, Wildlife News); elephants and bees (King, Douglas-Hamilton & Vollrath, Current Biology, 2007) "
           "and beehive fences (Save the Elephants); what mice really eat (Manchester Metropolitan University, 2006); the "
           "camel's fat hump and how much camels drink (San Diego Zoo; Library of Congress); opossums playing dead "
           "(Missouri Department of Conservation); the turtle's shell and skeleton; spotted-skunk handstands (Virginia "
           "Department of Wildlife Resources); bears, honey and bee brood (Alaska Department of Fish and Game; Maryland DNR); "
           "algae in sloth fur (Suutari et al., BMC Evolutionary Biology, 2010)."),
    hashtags="#IdiomZoo #animals #mythbusting #funfacts #learnenglish #animalfacts",
    tags=["idiom zoo", "animal myths", "cartoon myths", "lemmings", "do lemmings jump off cliffs", "white wilderness",
          "elephants scared of mice", "do mice like cheese", "camel hump water", "playing possum", "opossum plays dead",
          "turtle shell", "skunk handstand", "bears honey", "sloth algae", "true or myth", "learn english", "animal facts"])

if __name__ == "__main__":
    E.main(sys.argv)
