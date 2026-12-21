# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Apr 14 2027) - "Does a Full Moon Really Make People Act Wild? Night Sayings Put to the Test"
(1920x1080, 30 fps). It's a full moon and Bruno is howling at it, sure the Moon is making him wild. Kiki tests nine
things people say about the night and sleep. It ends with Bruno finally going to bed, so he can grow.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); props shared with film_body_sayings.py and
film_mom_sayings.py. Checked against all earlier IZ films, IZ daily shorts, ultras and songs through Mar 31 2027, the
April IZ daily slate and all brands' used topics: no red sky at night (weather film), no sleepwalkers (scary film), no
counting sheep, no night owl / nightmare / once in a blue moon / sleep on it idioms, no moon illusion (BO-036), no
"taller in the morning" (BO Apr 9 film).

Facts used (kept conservative; checked Dec 2026):
 1 A full moon makes people act wild: Rotton & Kelly, Psychological Bulletin 1985, review of 37 studies: no link between
   the Moon's phase and behaviour. People remember the wild full-moon nights and forget the calm ones. Small twist: some
   sleep studies (Cajochen et al. 2013; Casiraghi et al., Science Advances 2021) find people fall asleep a little
   later and sleep a little less in the nights before a full moon.                                             -> MYTH
 2 Babies sleep soundly all night ("sleep like a baby"): newborns sleep about 14-17 hours a day but wake every 2-3 hours
   to feed (US National Sleep Foundation, American Academy of Pediatrics); about half of a newborn's sleep is active
   (REM) sleep, full of twitches and little noises.                                                            -> MYTH
 3 Cheese at bedtime gives you nightmares: Nielsen & Powell, Frontiers in Psychology 2015, 396 students: about 1 in 6
   thought food changed their dreams, dairy blamed most; no study shows cheese causes nightmares. A big, late meal can
   make sleep restless, and waking more means remembering more dreams.                                   -> MOSTLY MYTH
 4 It's always darkest just before dawn: the night is darkest around the middle of the night, when the Sun is farthest
   below the horizon; twilight starts more than an hour before sunrise, so the sky is already brightening.     -> MYTH
 5 Dreams only last a few seconds: vivid dreams come mostly in REM sleep, every ~90 minutes, and REM periods get longer
   through the night (later ones ~20-30 minutes or more). LaBerge 1985 and later lucid-dream studies: counting to ten
   in a dream took about as long as when awake.                                                                -> MYTH
 6 Cats can see in total darkness: cats need only about a sixth of the light people need (reflective tapetum lucidum,
   lots of rod cells: that's why their eyes shine); with no light at all, no eye can see.                 -> MOSTLY MYTH
 7 Warm milk makes you sleepy: milk contains tryptophan, which the body uses to make serotonin and melatonin, but a
   glass holds far too little to make you drowsy; a calm, warm bedtime routine helps people relax.         -> MOSTLY MYTH
 8 Screens before bed keep you awake: Chang, Aeschbach, Duffy & Czeisler, PNAS 2015: reading on a light-emitting
   e-reader before bed, compared with a printed book, people took longer to fall asleep, made less melatonin and were
   sleepier the next morning; exciting games and videos also keep the brain busy.                         -> MOSTLY TRUE
 9 You grow while you sleep: most growth hormone is released in deep sleep, especially early in the night (Takahashi,
   Kipnis & Daughaday 1968, and later work); children aged 6-12 need about 9-12 hours (American Academy of Sleep
   Medicine 2016).                                                                                             -> TRUE
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_night_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
import film_mom_sayings as MS                        # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, win, RED, eye_icon, stomach_icon, food, drop, lamp, sun
from film_mom_sayings import (tv, pillow, bars, book, cup, person, during, bounce, pop, overlay_box, simple_world,
                              _bruno)

SLUG = "IdiomZoo_Night_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: can you really teach an old dog new tricks?"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.30, 0.74, 0.36)
DGREEN = (0.18, 0.52, 0.24)
BLUE = (0.30, 0.52, 0.92)
PINK = (0.98, 0.62, 0.72)
WOOD = (0.62, 0.42, 0.24)
GREY = (0.62, 0.64, 0.70)
PAPER = (0.96, 0.92, 0.80)
PURPLE = (0.62, 0.45, 0.85)
NAVY = (0.16, 0.20, 0.38)
NIGHT = (0.07, 0.09, 0.22)
MOONC = (0.98, 0.95, 0.82)
CHEESE = (1.0, 0.80, 0.30)
MILK = (0.97, 0.97, 0.94)
TEAL = (0.20, 0.62, 0.66)

SEGMENTS = [
    dict(key="intro", set="dusk", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, what are you doing out here?", "sly", pad=0.2),
        B("I'm howling at the Moon. It's a full moon, and the full moon makes everyone go wild.", "excited",
          act="howl", pad=0.2),
        K("Does it, though? People say lots of things about the night.", "sly", act="hmm", pad=0.1),
        B("Wait. You mean some of them aren't true?", "shock", act="worry", pad=0.2),
        K("Let's find out. Today we test nine things people say about the night, and about sleep.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="moon", set="dusk", music="Life_of_Riley", n=1, chapter="1. The full moon",
         saying="A FULL MOON MAKES PEOPLE ACT WILD", verdict="MYTH", board="A full moon makes people act wild", beats=[
        A("in", 0.8),
        K("Saying number one. A full moon makes people act wild. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Look at me. I'm wild, and the Moon is full. That's proof.", "excited", act="wild", pad=0.2),
        K("Lots of people believe it, even some nurses and police officers. So scientists checked.", "wise",
          act="believe", chip="LOTS OF PEOPLE BELIEVE IT"),
        K("In nineteen eighty five, a review put together thirty seven studies. The Moon's phase made no difference to how people behaved.",
          "happy", act="review", chip="37 STUDIES: NO LINK"),
        K("So why does it feel true? We remember the wild full-moon nights, and forget all the calm ones.", "sly",
          act="memory", chip="WE REMEMBER THE WILD NIGHTS"),
        K("There's one tiny twist. Some sleep studies find people fall asleep a little later in the nights before a full moon.",
          "wise", act="twist", chip="TWIST: A LITTLE LESS SLEEP"),
        B("So the Moon doesn't make me wild. I'm just naturally this exciting.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone is moonlighting, they have a second job on the side, often at night.", "wise", act="idiom",
          idiom=("moonlighting", "having a second job on the side")),
        A("out", 0.9),
    ]),
    dict(key="baby", set="room", music="Wallpaper", n=2, chapter="2. Sleep like a baby",
         saying="BABIES SLEEP SOUNDLY ALL NIGHT", verdict="MYTH", board="Babies sleep soundly all night", beats=[
        A("in", 0.8),
        K("Saying number two. When we sleep really well, we say we slept like a baby. So, babies sleep soundly all night. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Babies sleep all the time. That's basically their job.", "wise", act="yawn", pad=0.2),
        K("Babies do sleep a lot. A newborn sleeps about fourteen to seventeen hours a day.", "wise", act="hours",
          chip="14-17 HOURS A DAY"),
        K("But not in one go. A newborn wakes up about every two or three hours, hungry for milk. Day and night.",
          "happy", act="wake", chip="AWAKE EVERY 2-3 HOURS"),
        K("And about half of a baby's sleep is light, busy sleep, full of twitches, wriggles and little noises.", "sly",
          act="busy", chip="HALF IS BUSY SLEEP"),
        K("Ask any new mom or dad. Sleeping like a baby means waking up a lot.", "wise", chip="ASK ANY NEW PARENT"),
        B("Then I'll sleep like a bear instead. All winter, no snacks.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're out like a light, you fall asleep really fast.", "wise", act="idiom",
          idiom=("out like a light", "falling asleep really fast")),
        A("out", 0.9),
    ]),
    dict(key="cheese", set="town", music="Sneaky_Snitch", n=3, chapter="3. Cheese and bad dreams",
         saying="CHEESE AT BEDTIME GIVES YOU NIGHTMARES", verdict="MOSTLY_MYTH",
         board="Cheese at bedtime gives you nightmares", beats=[
        A("in", 0.8),
        K("Saying number three. Eat cheese before bed, and you'll have nightmares. True, or myth?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("True! I ate a cheese pizza once, and dreamed a giant slipper chased me.", "panic", act="pizza", pad=0.2),
        K("In twenty fifteen, scientists in Canada asked almost four hundred students about food and dreams.", "wise",
          act="survey", chip="2015: ALMOST 400 STUDENTS"),
        K("About one in six thought food changed their dreams, and cheese and milk got the most blame.", "happy",
          act="blame", chip="1 IN 6 BLAMED FOOD"),
        K("But no study has shown that cheese makes nightmares. Blaming it doesn't make it true.", "sly",
          act="nostudy", chip="NO PROOF CHEESE DOES IT"),
        K("Here's the small truth. A big meal late at night can make your sleep restless. And if you wake up more, you remember more dreams.",
          "wise", act="restless", chip="BIG LATE MEALS: RESTLESS SLEEP"),
        B("So the slipper wasn't the cheese's fault. It was the eleven slices.", "wise", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if someone is the big cheese, they're the most important person in charge.", "wise", act="idiom",
          idiom=("the big cheese", "the most important person")),
        A("out", 0.9),
    ]),
    dict(key="dawn", set="tundra", music="Investigations", n=4, chapter="4. Darkest before dawn",
         saying="IT'S ALWAYS DARKEST JUST BEFORE DAWN", verdict="MYTH", board="It's always darkest just before dawn",
         beats=[
        A("in", 0.8),
        K("Saying number four. It's always darkest just before dawn. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! That's why I keep my eyes shut until breakfast. Too dark.", "wise", act="eyes", pad=0.2),
        K("The night is darkest around the middle of the night. That's when the Sun is farthest below the horizon.",
          "wise", act="middle", chip="DARKEST: THE MIDDLE OF THE NIGHT"),
        K("As morning comes, the Sun creeps closer to the edge of the Earth, and its light starts to spill into the sky.",
          "happy", act="spill", chip="SUNLIGHT SPILLS INTO THE SKY"),
        K("That glow is called twilight. It starts more than an hour before sunrise. So just before dawn, the sky is already getting lighter.",
          "sly", act="twilight", chip="TWILIGHT: OVER AN HOUR EARLY"),
        K("People use the saying to mean hard times often feel worst just before they get better. And that's a nice thing to remember.",
          "wise", chip="A SAYING ABOUT HOPE"),
        B("So I can open my eyes earlier. Breakfast could start at five.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you get up at the crack of dawn, you get up very, very early.", "wise", act="idiom",
          idiom=("at the crack of dawn", "very early in the morning")),
        A("out", 0.9),
    ]),
    dict(key="dream", set="meadow", music="Monkeys_Spinning_Monkeys", n=5, chapter="5. How long is a dream?",
         saying="DREAMS ONLY LAST A FEW SECONDS", verdict="MYTH", board="Dreams only last a few seconds", beats=[
        A("in", 0.8),
        K("Saying number five. Dreams only last a few seconds, even when they feel long. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Last night I dreamed a whole holiday, and it was over in a blink.", "excited", act="holiday", pad=0.2),
        K("Most of our vivid dreams happen in a kind of sleep called REM sleep, when our eyes dart around under our eyelids.",
          "wise", act="rem", chip="REM SLEEP: DARTING EYES"),
        K("It comes back about every ninety minutes, and each time it lasts longer. By morning, one can last half an hour.",
          "happy", act="cycles", chip="LATER ONES: UP TO 30 MINUTES"),
        K("Scientists even worked with people who know when they're dreaming. In their dreams, they counted to ten and signalled with their eyes.",
          "sly", act="count", chip="COUNTING TO 10 IN A DREAM"),
        K("Counting in the dream took about as long as counting awake. Dream time runs close to real time.", "wise",
          act="same", chip="ABOUT THE SAME TIME"),
        B("So my holiday was real-time? Then I want my money back.", "wise", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone says in your dreams, they mean that's never going to happen.", "wise", act="idiom",
          idiom=("in your dreams", "that will never happen")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy",
          act="follow", chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="cats", set="forest", music="Quirky_Dog", n=6, chapter="6. Cats in the dark",
         saying="CATS CAN SEE IN TOTAL DARKNESS", verdict="MOSTLY_MYTH", board="Cats can see in total darkness", beats=[
        A("in", 0.8),
        K("Saying number six. Cats can see in total darkness. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! The cat next door always finds me in the dark. Every single time.", "panic", act="glow", pad=0.2),
        K("Cats are amazing in dim light. They need only about a sixth of the light that we need to see.", "wise",
          act="sixth", chip="1/6 OF THE LIGHT WE NEED"),
        K("Behind their eyes is a shiny layer, like a mirror. It bounces light back through the eye for a second chance. That's why cats' eyes shine at night.",
          "happy", act="mirror", chip="A MIRROR INSIDE THE EYE"),
        K("But total darkness means no light at all. And with no light, no eye can see anything. Not ours, not a cat's.",
          "sly", act="nolight", chip="NO LIGHT: NO SEEING"),
        K("In the pitch dark, cats feel their way with their whiskers, and listen with their amazing ears.", "wise",
          act="whiskers", chip="WHISKERS AND EARS"),
        B("So the cat didn't see me. It heard me. I should stop singing while I sneak.", "wise", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you take a catnap, you have a short sleep during the day.", "wise", act="idiom",
          idiom=("take a catnap", "have a short daytime sleep")),
        A("out", 0.9),
    ]),
    dict(key="milk", set="kitchen", music="Fluffing_a_Duck", n=7, chapter="7. A glass of warm milk",
         saying="WARM MILK MAKES YOU SLEEPY", verdict="MOSTLY_MYTH", board="Warm milk makes you sleepy", beats=[
        A("in", 0.8),
        K("Saying number seven. A glass of warm milk at bedtime makes you sleepy. True, or myth?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("True! I drank three glasses, and now I'm very sleepy. And very full.", "happy", act="gulp", pad=0.2),
        K("Milk has something called tryptophan. Our bodies use it to make the chemicals that help us sleep.", "wise",
          act="trypto", chip="MILK HAS TRYPTOPHAN"),
        K("But one glass has only a tiny amount. Far too little to make you drowsy by itself.", "happy",
          act="tiny", chip="FAR TOO LITTLE"),
        K("So why do so many people love it? A warm drink, a quiet room, the same routine every night. That calms you down.",
          "sly", act="routine", chip="A CALM ROUTINE HELPS"),
        K("Your brain learns that routine means bedtime. The milk is part of the ritual, not a sleeping potion.",
          "wise", chip="IT'S THE RITUAL"),
        B("So any calm drink works? Even warm lemonade? Asking for me.", "excited", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you nod off, you fall asleep without meaning to.", "wise", act="idiom",
          idiom=("nod off", "fall asleep without meaning to")),
        A("out", 0.9),
    ]),
    dict(key="screen", set="room", music="Investigations", n=8, chapter="8. Screens at bedtime",
         saying="SCREENS BEFORE BED KEEP YOU AWAKE", verdict="MOSTLY_TRUE", board="Screens before bed keep you awake",
         beats=[
        A("in", 0.8),
        K("Saying number eight. Screens before bed keep you awake. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I watch cartoons in bed, and I fall asleep instantly. Around two in the morning.", "wise",
          act="phone", pad=0.2),
        K("When it gets dark, your body makes a sleepy chemical called melatonin. Bright light, especially blue light, can slow it down.",
          "wise", act="melatonin", chip="LIGHT SLOWS MELATONIN"),
        K("In twenty fifteen, scientists had people read on a glowing tablet before bed, or read a paper book.",
          "happy", act="readers", chip="2015: TABLET OR PAPER BOOK?"),
        K("With the tablet, people took longer to fall asleep, made less melatonin, and felt sleepier the next morning.",
          "sly", act="result", chip="TABLET: LATER, SLEEPIER"),
        K("And exciting games and videos keep your brain buzzing too. So switch off a while before bed.", "wise",
          chip="SWITCH OFF BEFORE BED"),
        B("Then I'll read a paper book. About cartoons.", "happy", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if you burn the candle at both ends, you stay up late and get up early until you're worn out.", "wise",
          act="idiom", idiom=("burn the candle at both ends", "stay up late, get up early, wear out")),
        A("out", 0.9),
    ]),
    dict(key="grow", set="day", music="Life_of_Riley", n=9, chapter="9. Growing in your sleep",
         saying="YOU GROW WHILE YOU SLEEP", verdict="TRUE", board="You grow while you sleep", beats=[
        A("in", 0.8),
        K("And saying number nine. You grow while you sleep. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I slept for twelve hours, and I'm still the same size. I checked.", "wise", act="measure", pad=0.2),
        K("This one's true. Your body makes growth hormone, a chemical messenger that helps bones and muscles grow.",
          "wise", act="hormone", chip="GROWTH HORMONE"),
        K("And most of it comes out during deep sleep, especially in the first part of the night.", "happy",
          act="deep", chip="MOSTLY IN DEEP SLEEP"),
        K("That's one reason kids need so much sleep. Children aged six to twelve need about nine to twelve hours a night.",
          "sly", act="hours", chip="AGES 6-12: 9-12 HOURS"),
        K("You won't see it overnight. Growing happens a tiny bit at a time, night after night.", "wise",
          chip="A TINY BIT EACH NIGHT"),
        B("So bedtime is really growing time. I'll go to bed early, and wake up a giant.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you hit the sack, you go to bed.", "wise", act="idiom", idiom=("hit the sack", "go to bed")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="dusk", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's one true, one mostly true, three mostly myths, and four myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got zero.", "sly", pad=0.3),
        A("last", 0.6),
        K("Now, no more howling. It's time to hit the sack.", "happy", act="bed", pad=0.2),
        B("Good night, Moon. I'm off to do some growing!", "excited", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("crickets", 0.3, None)], "howl": [("boing", 0.2, 0.4)], "hmm": [("dundun", 0.2, None)],
    "worry": [("swish", 0.2, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "wild": [("boing", 0.2, 0.4)], "believe": [("swish", 0.3, None)],
    "review": [("tick2", 0.2 + 0.1 * i, None) for i in range(10)], "memory": [("sparkle", 0.3, 0.5)],
    "twist": [("dundun", 0.2, None)],
    "yawn": [("swish", 0.3, None)], "wake": [("bell", 0.3, None)], "busy": [("rustle", 0.3, None)],
    "pizza": [("chomp", 0.3, None)], "survey": [("tick2", 0.3 + 0.25 * i, None) for i in range(3)],
    "blame": [("ding", 0.3, None)], "nostudy": [("dundun", 0.2, None)], "restless": [("rustle", 0.3, None)],
    "eyes": [("swish", 0.3, None)], "middle": [("crickets", 0.3, None)], "spill": [("whoosh", 0.3, 0.4)],
    "twilight": [("sparkle", 0.3, 0.5)],
    "holiday": [("whoosh", 0.2, 0.4)], "rem": [("swish", 0.3, None)],
    "cycles": [("ding", 0.4 + 0.5 * i, None) for i in range(4)], "count": [("tick", 0.3 + 0.35 * i, None) for i in range(4)],
    "same": [("ding", 0.3, None)], "follow": [("sparkle", 0.2, 0.5)],
    "glow": [("boing", 0.3, 0.4)], "sixth": [("ding", 0.3, None)], "mirror": [("sparkle", 0.3, 0.5)],
    "nolight": [("click", 0.3, None)], "whiskers": [("swish", 0.3, None)],
    "gulp": [("gulp", 0.3, None)], "trypto": [("fizz", 0.3, None)], "tiny": [("pop", 0.3, None)],
    "routine": [("chirp", 0.3, None)],
    "phone": [("click", 0.3, None)], "melatonin": [("swish", 0.3, None)], "readers": [("ding", 0.3, None)],
    "result": [("dundun", 0.2, None)],
    "measure": [("tick2", 0.3, None)], "hormone": [("sparkle", 0.3, 0.5)], "deep": [("swish", 0.3, None)],
    "hours": [("ding", 0.3, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "bed": [("crickets", 0.3, None)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props
def moon(c, x, y, r, a=1.0, glow=1.0, face=False):
    if glow > 0:
        g = cairo.RadialGradient(x, y, r * 0.8, x, y, r * 2.6)
        g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.45 * glow * a); g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
        c.arc(x, y, r * 2.6, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*MOONC, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(max(3, r * 0.05)); c.stroke()
    for dx, dy, rr in ((-0.3, -0.25, 0.18), (0.25, 0.1, 0.13), (-0.05, 0.4, 0.1), (0.35, -0.4, 0.08)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.82, 0.70, a); c.fill()

def night_box(c, x0, y0, w, h, a, dark=1.0, top=NIGHT, bot=(0.16, 0.18, 0.40)):
    """Paint a night sky inside the overlay panel."""
    c.save(); rrect(c, x0 + 8, y0 + 8, w - 16, h - 16, 24); c.clip()
    g = cairo.LinearGradient(0, y0, 0, y0 + h)
    g.add_color_stop_rgba(0, *top, a * dark); g.add_color_stop_rgba(1, *bot, a * dark)
    c.set_source(g); c.paint()
    rng = random.Random(14)
    for _ in range(40):
        c.arc(x0 + 20 + rng.random() * (w - 40), y0 + 20 + rng.random() * (h * 0.6), 1.5 + 2 * rng.random(), 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, a * dark * 0.8); c.fill()
    c.restore()

def zz(c, x, y, a=1.0, T=0.0, size=40):
    for k in range(3):
        f = (T * 0.6 + k / 3) % 1
        label(c, "Z", x + 30 * k + 20 * f, y - 40 * k - 40 * f, size * (0.7 + 0.3 * k), a=a * (1 - f), col=BLUE)

def baby(c, x, y, s=1.0, a=1.0, awake=0.0):
    """A swaddled baby lying down (y = bottom). awake 0..1 opens the eyes and mouth."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -70, 180, 70, 35); c.set_source_rgba(0.75, 0.86, 1.0, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.arc(95, -40, 44, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.86, 0.72, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for dx in (82, 112):
        if awake > 0.5:
            c.arc(dx, -48, 6, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        else:
            c.move_to(dx - 8, -48); c.curve_to(dx - 4, -42, dx + 4, -42, dx + 8, -48)
            c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    if awake > 0.5:
        ell(c, 97, -22, 10, 8 * awake); c.set_source_rgba(0.6, 0.2, 0.25, a); c.fill()
    c.restore()

def cheese(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-90, 30); c.line_to(90, 30); c.line_to(90, -10); c.line_to(-90, -50); c.close_path()
    c.set_source_rgba(*CHEESE, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for hx, hy, hr in ((-40, -10, 10), (20, 5, 13), (60, 15, 7), (-60, 15, 6)):
        c.arc(hx, hy, hr, 0, 2 * math.pi); c.set_source_rgba(0.88, 0.62, 0.15, a); c.fill()
    c.restore()

def pizza(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-70, -60); c.line_to(70, -60); c.line_to(0, 70); c.close_path()
    c.set_source_rgba(*CHEESE, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -78, -76, 156, 26, 13); c.set_source_rgba(0.85, 0.60, 0.30, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for px, py in ((-25, -30), (20, -20), (0, 15)):
        c.arc(px, py, 10, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.25, 0.22, a); c.fill()
    c.restore()

def glass(c, x, y, s=1.0, a=1.0, fill=0.8, steam=0.0, T=0.0):
    """A glass of milk (y = bottom)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-45, -150); c.line_to(45, -150); c.line_to(36, 0); c.line_to(-36, 0); c.close_path()
    c.set_source_rgba(0.85, 0.92, 1.0, 0.35 * a); c.fill()
    top = -150 * fill
    c.move_to(-45 + 9 * (1 - fill), top); c.line_to(45 - 9 * (1 - fill), top); c.line_to(36, 0); c.line_to(-36, 0); c.close_path()
    c.set_source_rgba(*MILK, a); c.fill()
    c.move_to(-45, -150); c.line_to(-36, 0); c.line_to(36, 0); c.line_to(45, -150)
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k in range(3):
        if steam <= 0: break
        sx = -20 + 20 * k
        c.move_to(sx, -165)
        for j in range(4):
            c.line_to(sx + 8 * math.sin(T * 3 + j + k), -175 - 18 * j)
        c.set_source_rgba(1, 1, 1, 0.7 * a * steam); c.set_line_width(4); c.stroke()
    c.restore()

def phone(c, x, y, s=1.0, a=1.0, glow=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, -90, 20, 0, -90, 260)
        g.add_color_stop_rgba(0, 0.45, 0.70, 1.0, 0.45 * glow * a); g.add_color_stop_rgba(1, 0.45, 0.70, 1.0, 0)
        c.arc(0, -90, 260, 0, 2 * math.pi); c.set_source(g); c.fill()
    rrect(c, -60, -200, 120, 200, 18); c.set_source_rgba(0.12, 0.12, 0.16, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -50, -188, 100, 176, 10); c.set_source_rgba(0.45 + 0.3 * glow, 0.70 + 0.2 * glow, 1.0, a); c.fill()
    c.restore()

def cat_eyes(c, x, y, r, a=1.0, shine=1.0):
    for sd in (-1, 1):
        ex = x + sd * r * 1.4
        if shine > 0:
            g = cairo.RadialGradient(ex, y, 2, ex, y, r * 2.2)
            g.add_color_stop_rgba(0, 0.75, 1.0, 0.45, 0.7 * shine * a); g.add_color_stop_rgba(1, 0.75, 1.0, 0.45, 0)
            c.arc(ex, y, r * 2.2, 0, 2 * math.pi); c.set_source(g); c.fill()
        ell(c, ex, y, r, r * 0.75); c.set_source_rgba(0.80, 0.95, 0.35, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        ell(c, ex, y, r * 0.18, r * 0.68); c.set_source_rgba(*INK, a); c.fill()

def cat_head(c, x, y, r, a=1.0, whisk=0.0):
    c.move_to(x - r * 0.9, y - r * 0.3); c.line_to(x - r * 0.75, y - r * 1.25); c.line_to(x - r * 0.25, y - r * 0.85)
    c.line_to(x + r * 0.25, y - r * 0.85); c.line_to(x + r * 0.75, y - r * 1.25); c.line_to(x + r * 0.9, y - r * 0.3)
    c.close_path(); c.set_source_rgba(0.35, 0.36, 0.42, a); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.36, 0.42, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    cat_eyes(c, x, y - r * 0.15, r * 0.22, a=a, shine=0.0)
    c.set_source_rgba(1, 1, 1, a * (0.6 + 0.4 * whisk)); c.set_line_width(3 + 2 * whisk)
    for sd in (-1, 1):
        for k in (-1, 0, 1):
            c.move_to(x + sd * r * 0.25, y + r * 0.3); c.line_to(x + sd * (r * 1.25 + 40 * whisk), y + r * 0.3 + k * r * 0.2)
    c.stroke()

def clock(c, x, y, r, a=1.0, hour=0.0, minute=0.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    for k in range(12):
        ang = k * math.pi / 6
        c.move_to(x + r * 0.8 * math.cos(ang), y + r * 0.8 * math.sin(ang)); c.line_to(x + r * 0.92 * math.cos(ang), y + r * 0.92 * math.sin(ang))
    c.set_line_width(4); c.stroke()
    for ang, L, lw in ((hour / 12 * 2 * math.pi, 0.5, 8), (minute / 60 * 2 * math.pi, 0.75, 5)):
        c.move_to(x, y); c.line_to(x + r * L * math.sin(ang), y - r * L * math.cos(ang)); c.set_line_width(lw); c.stroke()

def bed(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -190, -90, 380, 70, 16); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    rrect(c, -200, -170, 40, 170, 12); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    rrect(c, -160, -130, 330, 50, 22); c.set_source_rgba(0.55, 0.70, 1.0, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, -110, -140, 50, 22); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.restore()


def sky_moon(c, s, acts):
    """The world moon, faded out while a card, overlay, stamp, idiom box, board or end card covers the sky."""
    hide = 0.0
    for a0, a1, e1 in acts:
        try:
            hide = max(hide, win(s, a0, a1, fin=0.4, fout=0.4, e1=e1))
        except Exception:
            pass
    if hide < 0.99:
        moon(c, BX + 420, GY - 640, 90, a=1 - hide, glow=1.0)

# ---------- intro (dusk)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    sky_moon(c, s, (("montage", "title", 0.0),))
    hw, wr = during(s, "howl"), during(s, "worry")
    _bruno(c, s, look=(1, -0.6) if hw else (-1, 0), pose="both_up" if hw else ("chin" if wr else None),
           mood="excited" if hw else None, jump=bounce(s, "howl", 40, 0.5))
    kiki(c, s, KX, look=(1, 0), pose="point" if during(s, "hmm") else None)

def montage_night(c, who, T):
    if who == "moon":
        moon(c, W / 2, 640, 220)
    elif who == "baby":
        baby(c, W / 2 - 80, 820, 2.6, awake=1.0 if math.sin(T * 3) > 0 else 0.0)
    elif who == "cheese":
        cheese(c, W / 2, 740, 2.6)
    elif who == "dream":
        clock(c, W / 2, 680, 200, hour=T * 2, minute=T * 24)
    elif who == "cats":
        c.set_source_rgba(0.03, 0.04, 0.10, 0.85); c.paint()
        cat_eyes(c, W / 2, 660, 70)
    else:
        glass(c, W / 2, 900, 2.4, steam=1.0, T=T)

# ---------- 1 moon (dusk)
def _w_moon(c, s):
    sky_moon(c, s, (("card", "guess", 0.0), ("believe", "twist", 3.0), ("stamp", "idiom", 0.0)))
    wl = during(s, "wild")
    _bruno(c, s, look=(1, -0.6) if wl else (-1, 0), pose="both_up" if wl else None, mood="excited" if wl else None,
           jump=bounce(s, "wild", 60, 0.6))
    kiki(c, s, KX, look=(1, 0))

def moon_overlay(c, s):
    t = s.t; T = s.T
    be, rv, me, tw = B_(s, "believe"), B_(s, "review"), B_(s, "memory"), B_(s, "twist")
    if not (be["t0"] <= t < tw["t1"] + 3.0): return
    a = win(s, "believe", "twist", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DOES THE MOON MAKE US WILD?", PURPLE)
    if t < rv["t0"]:
        moon(c, x0 + w / 2, y0 + 150, 80, a=a, glow=0.5)
        for k, col in enumerate((BLUE, NAVY, PURPLE, TEAL, GREY)):
            q = ease(prog(t, be["t0"] + 0.3 + 0.2 * k, be["t0"] + 0.7 + 0.2 * k))
            person(c, x0 + 130 + 100 * k, y0 + 360, 1.5, a=a * q, col=col)
        label(c, "LOTS OF PEOPLE BELIEVE IT", x0 + w / 2, y0 + 420, 34, a=a, col=PURPLE)
    elif t < me["t0"]:
        q = clamp(prog(t, rv["t0"] + 0.2, rv["t0"] + 1.4))
        n = int(37 * q)
        for k in range(37):
            cx = x0 + 90 + (k % 10) * 53; cy = y0 + 90 + (k // 10) * 66
            rrect(c, cx - 18, cy - 24, 36, 48, 6); c.set_source_rgba(*(PAPER if k < n else (0.9, 0.9, 0.9)), a); c.fill_preserve()
            c.set_source_rgba(*INK, a * (1 if k < n else 0.2)); c.set_line_width(3); c.stroke()
        q2 = ease(prog(t, rv["t0"] + 1.6, rv["t0"] + 2.2))
        label(c, "37 STUDIES", x0 + w / 2, y0 + 380, 44, a=a)
        label(c, "NO LINK TO BEHAVIOUR", x0 + w / 2, y0 + 425, 34, a=a * q2, col=DGREEN)
    elif t < tw["t0"]:
        q = ease(prog(t, me["t0"] + 0.3, me["t0"] + 1.2))
        for k in range(6):
            cx = x0 + 110 + 90 * k; cy = y0 + 170
            full = k in (1, 4)
            c.arc(cx, cy, 34, 0, 2 * math.pi); c.set_source_rgba(*(MOONC if full else (0.75, 0.75, 0.70)), a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
            if full:
                label(c, "WILD!", cx, cy + 90, 32, a=a, col=RED)
            else:
                label(c, "calm", cx, cy + 90, 28, a=a * (1 - 0.8 * q), col=GREY, font="Montserrat")
        label(c, "REMEMBERED", x0 + w / 2 - 140, y0 + 360, 30, a=a, col=RED)
        label(c, "FORGOTTEN", x0 + w / 2 + 140, y0 + 360, 30, a=a * (1 - 0.6 * q), col=GREY)
        label(c, "WE REMEMBER THE WILD NIGHTS", x0 + w / 2, y0 + 425, 32, a=a, col=PURPLE)
    else:
        q = ease(prog(t, tw["t0"] + 0.4, tw["t0"] + 1.6))
        night_box(c, x0, y0, w, h, a, dark=0.9)
        moon(c, x0 + 140, y0 + 150, 60, a=a, glow=0.6)
        clock(c, x0 + w / 2 + 120, y0 + 200, 100, a=a, hour=10 + 1 * q, minute=60 * q)
        label(c, "FALLING ASLEEP A LITTLE LATER", x0 + w / 2, y0 + 410, 32, a=a, col=GOLD)

# ---------- 2 baby (room)
def _w_baby(c, s):
    yw = during(s, "yawn")
    _bruno(c, s, look=(-1, 0), pose="chin" if yw else None, mood="wise" if yw else None)
    kiki(c, s, KX, look=(1, 0))

def baby_overlay(c, s):
    t = s.t; T = s.T
    hr, wk, bz = B_(s, "hours"), B_(s, "wake"), B_(s, "busy")
    if not (hr["t0"] <= t < bz["t1"] + 3.0): return
    a = win(s, "hours", "busy", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "SLEEP LIKE A BABY?", BLUE)
    if t < wk["t0"]:
        q = clamp(prog(t, hr["t0"] + 0.3, hr["t0"] + 2.0))
        baby(c, x0 + w / 2 - 40, y0 + 300, 1.6, a=a)
        zz(c, x0 + w / 2 + 160, y0 + 160, a=a, T=T)
        label(c, "%d HOURS" % int(round(lerp(0, 17, q))) if q < 1 else "14-17 HOURS", x0 + w / 2, y0 + 390, 44, a=a, col=BLUE)
        label(c, "OF SLEEP A DAY", x0 + w / 2, y0 + 430, 30, a=a)
    elif t < bz["t0"]:
        q = clamp(prog(t, wk["t0"] + 0.2, wk["t1"]))
        bx0, bx1, by = x0 + 60, x0 + w - 60, y0 + 250
        c.move_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for k in range(9):                                  # a 24 h strip: wakes every ~3 h
            xk = lerp(bx0, bx1, k / 8)
            on = q * 9 > k
            c.arc(xk, by, 18, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if on else (0.85, 0.85, 0.85)), a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        label(c, "DAY", bx0 + 40, by - 50, 28, a=a, col=GREY); label(c, "NIGHT", bx1 - 60, by - 50, 28, a=a, col=NAVY)
        label(c, "EVERY 2-3 HOURS: AWAKE!", x0 + w / 2, y0 + 360, 38, a=a, col=RED)
        label(c, "(HUNGRY)", x0 + w / 2, y0 + 410, 30, a=a, col=GREY)
    else:
        jig = 6 * math.sin(T * 14)
        baby(c, x0 + 200 + jig, y0 + 300, 1.3, a=a, awake=0.0)
        for k in range(3):
            xx = x0 + 330 + 40 * k; yy = y0 + 170 - 30 * k
            c.move_to(xx, yy); c.curve_to(xx + 10, yy - 15, xx + 20, yy + 15, xx + 30, yy)
            c.set_source_rgba(*PINK, a); c.set_line_width(5); c.stroke()
        c.arc(x0 + 520, y0 + 230, 90, -math.pi / 2, math.pi / 2); c.line_to(x0 + 520, y0 + 140); c.close_path()
        c.set_source_rgba(*BLUE, a); c.fill()
        c.arc(x0 + 520, y0 + 230, 90, math.pi / 2, 3 * math.pi / 2); c.close_path(); c.set_source_rgba(*PINK, a); c.fill()
        c.arc(x0 + 520, y0 + 230, 90, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "BUSY", x0 + 470, y0 + 360, 30, a=a, col=PINK); label(c, "QUIET", x0 + 575, y0 + 360, 30, a=a, col=BLUE)
        label(c, "TWITCHES AND WRIGGLES", x0 + w / 2, y0 + 425, 34, a=a, col=PINK)

# ---------- 3 cheese (town)
def _w_cheese(c, s):
    pz = during(s, "pizza")
    if pz: pizza(c, BX + 260, GY - 260, 0.9, a=pop(s, "pizza"))
    _bruno(c, s, look=(1, 0.2) if pz else (-1, 0), pose="present" if pz else None, mood="panic" if pz else None)
    kiki(c, s, KX, look=(1, 0))

def cheese_overlay(c, s):
    t = s.t; T = s.T
    sv, bl, ns, rs = B_(s, "survey"), B_(s, "blame"), B_(s, "nostudy"), B_(s, "restless")
    if not (sv["t0"] <= t < rs["t1"] + 3.0): return
    a = win(s, "survey", "restless", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "CHEESE AND NIGHTMARES (2015)", (0.86, 0.55, 0.05))
    if t < bl["t0"]:
        for k in range(18):
            q = ease(prog(t, sv["t0"] + 0.2 + 0.05 * k, sv["t0"] + 0.5 + 0.05 * k))
            person(c, x0 + 90 + (k % 9) * 60, y0 + 160 + (k // 9) * 110, 1.2, a=a * q, col=(BLUE, NAVY, TEAL)[k % 3])
        label(c, "ALMOST 400 STUDENTS", x0 + w / 2, y0 + 370, 40, a=a)
        label(c, "ASKED ABOUT FOOD AND DREAMS", x0 + w / 2, y0 + 420, 30, a=a, col=GREY)
    elif t < ns["t0"]:
        q = ease(prog(t, bl["t0"] + 0.3, bl["t0"] + 1.1))
        for k in range(6):
            person(c, x0 + 110 + 90 * k, y0 + 220, 1.6, a=a, col=(0.86, 0.55, 0.05) if k == 0 else GREY)
        rrect(c, x0 + 60, y0 + 100, 100, 150, 20); c.set_source_rgba(0.86, 0.55, 0.05, a * q); c.set_line_width(5); c.stroke()
        label(c, "1 IN 6 BLAMED FOOD", x0 + w / 2, y0 + 320, 40, a=a * q, col=(0.86, 0.55, 0.05))
        cheese(c, x0 + w / 2 + 40, y0 + 400, 0.7, a=a * q); glass(c, x0 + w / 2 + 190, y0 + 440, 0.5, a=a * q)
        label(c, "MOST BLAMED:", x0 + 170, y0 + 410, 32, a=a * q, col=GREY)
    elif t < rs["t0"]:
        q = ease(prog(t, ns["t0"] + 0.3, ns["t0"] + 1.0))
        cheese(c, x0 + w / 2, y0 + 220, 1.3, a=a)
        c.set_source_rgba(*RED, a * q); c.set_line_width(12)
        c.arc(x0 + w / 2, y0 + 210, 150, 0, 2 * math.pi); c.stroke()
        c.move_to(x0 + w / 2 - 106, y0 + 104); c.line_to(x0 + w / 2 + 106, y0 + 316); c.stroke()
        label(c, "NO PROOF CHEESE CAUSES NIGHTMARES", x0 + w / 2, y0 + 420, 30, a=a, col=RED)
    else:
        q = ease(prog(t, rs["t0"] + 0.3, rs["t0"] + 1.2))
        food(c, "cake", x0 + 120, y0 + 200, 0.9); pizza(c, x0 + 220, y0 + 200, 0.6, a=a)
        arrow(c, x0 + 290, y0 + 200, x0 + 370, y0 + 200, a=a * q)
        bed(c, x0 + 510, y0 + 280, 0.55, a=a)
        for k in range(3):
            label(c, "?", x0 + 450 + 50 * k, y0 + 150 - 20 * math.sin(T * 4 + k), 40, a=a * q, col=PURPLE)
        label(c, "BIG LATE MEAL: RESTLESS SLEEP", x0 + w / 2, y0 + 370, 32, a=a * q, col=PURPLE)
        label(c, "WAKE MORE = REMEMBER MORE DREAMS", x0 + w / 2, y0 + 420, 28, a=a * q)

# ---------- 4 dawn (tundra)
def _w_dawn(c, s):
    ey = during(s, "eyes")
    _bruno(c, s, look=(-1, 0), pose="chin" if ey else None, mood="wise" if ey else None)
    kiki(c, s, KX, look=(1, 0))

def dawn_sky(c, x0, y0, w, h, a, sun_depth):
    """sun_depth: degrees below the horizon (0 = sunrise). Sky brightness follows it."""
    light = clamp(1 - sun_depth / 18.0)
    top = tuple(lerp(n, d, light) for n, d in zip(NIGHT, (0.35, 0.55, 0.88)))
    bot = tuple(lerp(n, d, light) for n, d in zip((0.12, 0.14, 0.32), (1.0, 0.72, 0.45)))
    c.save(); rrect(c, x0 + 8, y0 + 8, w - 16, h - 16, 24); c.clip()
    g = cairo.LinearGradient(0, y0, 0, y0 + h * 0.72)
    g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a); c.set_source(g); c.paint()
    rng = random.Random(4)
    for _ in range(35):
        c.arc(x0 + 20 + rng.random() * (w - 40), y0 + 20 + rng.random() * h * 0.5, 2 + 1.5 * rng.random(), 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, a * (1 - light)); c.fill()
    c.rectangle(x0, y0 + h * 0.72, w, h); c.set_source_rgba(0.10, 0.12, 0.16, a); c.fill()
    c.restore()

def dawn_overlay(c, s):
    t = s.t; T = s.T
    md, sp, tw = B_(s, "middle"), B_(s, "spill"), B_(s, "twilight")
    if not (md["t0"] <= t < tw["t1"] + 3.0): return
    a = win(s, "middle", "twilight", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DARKEST BEFORE DAWN?", NAVY)
    if t < sp["t0"]:
        dawn_sky(c, x0, y0, w, h, a, 40)
        q = ease(prog(t, md["t0"] + 0.3, md["t0"] + 1.0))
        cx, cy, R = x0 + w / 2, y0 + h * 0.72, 120                    # Earth cut-away: Sun far below
        label(c, "MIDNIGHT-ISH:", x0 + w / 2, y0 + 120, 36, a=a, col=(1, 1, 1))
        label(c, "THE DARKEST SKY", x0 + w / 2, y0 + 170, 44, a=a * q, col=GOLD)
        label(c, "SUN FARTHEST BELOW THE HORIZON", x0 + w / 2, y0 + 400, 28, a=a, col=(1, 1, 1))
    elif t < tw["t0"]:
        q = clamp(prog(t, sp["t0"] + 0.2, sp["t1"]))
        dawn_sky(c, x0, y0, w, h, a, lerp(30, 10, q))
        sx = x0 + w / 2 + 160; sy = y0 + h * 0.72 + lerp(170, 60, q)
        c.save(); rrect(c, x0 + 8, y0 + 8, w - 16, h * 0.72 - 8, 24); c.clip()
        g = cairo.RadialGradient(sx, sy, 10, sx, sy, 380)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.6 * a * q); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        c.set_source(g); c.paint(); c.restore()
        label(c, "SUNLIGHT SPILLS INTO THE SKY", x0 + w / 2, y0 + 120, 36, a=a, col=(1, 1, 1))
    else:
        dawn_sky(c, x0, y0, w, h, a, 6)
        bx0, bx1, by = x0 + 70, x0 + w - 70, y0 + 400
        c.move_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(1, 1, 1, a); c.set_line_width(4); c.stroke()
        for xx, lb in ((bx0, "MIDNIGHT"), (lerp(bx0, bx1, 0.62), "TWILIGHT"), (bx1, "SUNRISE")):
            c.arc(xx, by, 10, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
            label(c, lb, xx + (40 if xx == bx0 else -40 if xx == bx1 else 0), by - 26, 26, a=a, col=(1, 1, 1))
        q = ease(prog(t, tw["t0"] + 0.4, tw["t0"] + 1.4))
        g = cairo.LinearGradient(lerp(bx0, bx1, 0.62), 0, bx1, 0)
        g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0); g.add_color_stop_rgba(1, 1, 0.8, 0.4, a * q)
        c.rectangle(lerp(bx0, bx1, 0.62), by - 8, bx1 - lerp(bx0, bx1, 0.62), 16); c.set_source(g); c.fill()
        label(c, "GETTING LIGHTER FOR", x0 + w / 2, y0 + 130, 34, a=a, col=(1, 1, 1))
        label(c, "OVER AN HOUR", x0 + w / 2, y0 + 190, 52, a=a * q, col=GOLD)

# ---------- 5 dream (meadow)
def _w_dream(c, s):
    hd = during(s, "holiday")
    _bruno(c, s, look=(-1, 0), pose="both_up" if hd else None, mood="excited" if hd else None,
           jump=bounce(s, "holiday", 40, 0.5))
    kiki(c, s, KX, look=(1, 0))

def dream_overlay(c, s):
    t = s.t; T = s.T
    rm, cy_, ct, sm = B_(s, "rem"), B_(s, "cycles"), B_(s, "count"), B_(s, "same")
    if not (rm["t0"] <= t < sm["t1"] + 3.0): return
    a = win(s, "rem", "same", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "HOW LONG IS A DREAM?", PURPLE)
    if t < cy_["t0"]:
        for sd in (-1, 1):
            ex = x0 + w / 2 + sd * 130
            ell(c, ex, y0 + 200, 100, 60); c.set_source_rgba(1.0, 0.86, 0.72, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
            px = ex + 40 * math.sin(T * 9 + sd)
            ell(c, px, y0 + 200, 26, 22); c.set_source_rgba(0.75, 0.62, 0.55, a); c.fill()
            c.move_to(ex - 100, y0 + 200); c.curve_to(ex - 50, y0 + 240, ex + 50, y0 + 240, ex + 100, y0 + 200)
            c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "REM SLEEP", x0 + w / 2, y0 + 340, 50, a=a, col=PURPLE)
        label(c, "EYES DART UNDER THE EYELIDS", x0 + w / 2, y0 + 400, 30, a=a)
    elif t < ct["t0"]:
        q = clamp(prog(t, cy_["t0"] + 0.3, cy_["t0"] + 2.4))
        bx0, bx1, by = x0 + 60, x0 + w - 60, y0 + 330
        c.move_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for k, L in enumerate((10, 15, 22, 30)):            # REM blocks every ~90 min, growing
            xk = lerp(bx0, bx1, (k + 1) / 5)
            hk = 5 * L * clamp(q * 4 - k)
            rrect(c, xk - 30, by - hk, 60, max(hk, 2), 8); c.set_source_rgba(*PURPLE, a); c.fill()
            if k == 3 and hk > 10: label(c, "UP TO ~30 MIN", xk - 20, by - hk - 14, 28, a=a, col=PURPLE)
        label(c, "BEDTIME", bx0 + 50, by + 40, 26, a=a, col=GREY); label(c, "MORNING", bx1 - 50, by + 40, 26, a=a, col=GREY)
        label(c, "DREAM SLEEP EVERY ~90 MINUTES", x0 + w / 2, y0 + 110, 32, a=a)
    elif t < sm["t0"]:
        q = clamp(prog(t, ct["t0"] + 0.3, ct["t1"]))
        n = 1 + int(9 * q)
        ell(c, x0 + w / 2, y0 + 210, 230, 130); c.set_source_rgba(0.90, 0.88, 1.0, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        for k, (dx, dy, r) in enumerate(((-150, 170, 26), (-190, 215, 16))):
            c.arc(x0 + w / 2 + dx, y0 + 210 + dy, r, 0, 2 * math.pi); c.set_source_rgba(0.90, 0.88, 1.0, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        label(c, str(n), x0 + w / 2, y0 + 250, 110, a=a, col=PURPLE)
        label(c, "COUNTING IN A DREAM", x0 + w / 2 + 60, y0 + 420, 32, a=a)
    else:
        q = ease(prog(t, sm["t0"] + 0.3, sm["t0"] + 1.3))
        bars(c, x0 + 90, y0 + 340, w - 180, (("DREAMING", 0.9, PURPLE, "~10 S"), ("AWAKE", 0.9, GREY, "~10 S")),
             a=a, hmax=200, q=q, size=28)
        label(c, "COUNTING TO 10 TOOK", x0 + w / 2, y0 + 90, 30, a=a)
        label(c, "ABOUT THE SAME TIME", x0 + w / 2, y0 + 425, 34, a=a * q, col=DGREEN)

# ---------- 6 cats (forest)
def _w_cats(c, s):
    gl = during(s, "glow")
    if gl:
        cat_eyes(c, BX + 420, GY - 260, 22, a=pop(s, "glow"))
    _bruno(c, s, look=(1, 0) if gl else (-1, 0), pose="both_up" if gl else None, mood="panic" if gl else None)
    kiki(c, s, KX, look=(1, 0))

def cats_overlay(c, s):
    t = s.t; T = s.T
    sx_, mi, nl, wh = B_(s, "sixth"), B_(s, "mirror"), B_(s, "nolight"), B_(s, "whiskers")
    if not (sx_["t0"] <= t < wh["t1"] + 3.0): return
    a = win(s, "sixth", "whiskers", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "CAN CATS SEE IN THE DARK?", TEAL)
    if t < mi["t0"]:
        q = ease(prog(t, sx_["t0"] + 0.8, sx_["t0"] + 1.6))
        label(c, "LIGHT NEEDED TO SEE", x0 + w / 2, y0 + 90, 32, a=a, col=GREY)
        for row, (who, nb, col, qa) in enumerate((("PEOPLE", 6, (0.80, 0.55, 0.05), 1.0), ("CATS", 1, TEAL, q))):
            yy = y0 + 130 + 130 * row
            label(c, who, x0 + 110, yy + 65, 38, a=a * qa, col=col)
            for k in range(nb):
                c.arc(x0 + 230 + 66 * k, yy + 50, 26, 0, 2 * math.pi); c.set_source_rgba(1, 0.85, 0.35, a * qa); c.fill_preserve()
                c.set_source_rgba(*INK, a * qa); c.set_line_width(4); c.stroke()
        label(c, "CATS: ABOUT 1/6 OF OUR LIGHT", x0 + w / 2, y0 + 420, 34, a=a * q, col=TEAL)
    elif t < nl["t0"]:
        q = clamp(prog(t, mi["t0"] + 0.3, mi["t1"]))
        cx, cy = x0 + w / 2 - 40, y0 + 210
        c.arc(cx, cy, 130, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        c.arc(cx, cy, 130, -0.8, 0.8); c.set_source_rgba(0.75, 1.0, 0.45, a); c.set_line_width(16); c.stroke()
        ell(c, cx - 128, cy, 14, 44); c.set_source_rgba(*INK, a); c.fill()
        f = (q * 3) % 1
        xx = lerp(x0 + 20, cx + 120, min(1, f * 2)) if f < 0.5 else lerp(cx + 120, x0 + 20, (f - 0.5) * 2)
        c.arc(xx, cy, 12, 0, 2 * math.pi); c.set_source_rgba(1, 0.9, 0.4, a); c.fill()
        label(c, "SHINY LAYER", cx + 230, cy - 20, 30, a=a, col=DGREEN)
        label(c, "BOUNCES LIGHT BACK", x0 + w / 2, y0 + 410, 34, a=a, col=TEAL)
    elif t < wh["t0"]:
        q = ease(prog(t, nl["t0"] + 0.3, nl["t0"] + 1.0))
        night_box(c, x0, y0, w, h, a, dark=1.0, top=(0.02, 0.02, 0.04), bot=(0.02, 0.02, 0.04))
        cat_eyes(c, x0 + w / 2, y0 + 200, 40, a=a * (1 - q), shine=1 - q)
        label(c, "NO LIGHT AT ALL", x0 + w / 2, y0 + 330, 44, a=a, col=(1, 1, 1))
        label(c, "= NOTHING TO SEE", x0 + w / 2, y0 + 390, 38, a=a * q, col=GOLD)
    else:
        q = ease(prog(t, wh["t0"] + 0.3, wh["t0"] + 1.0))
        night_box(c, x0, y0, w, h, a, dark=0.7)
        cat_head(c, x0 + w / 2, y0 + 220, 110, a=a, whisk=q)
        for sd in (-1, 1):                                  # sound waves reaching the ears
            for k in range(3):
                r = 30 + 26 * k + 16 * ((T * 1.5) % 1)
                a0 = math.pi * 0.95 if sd < 0 else -math.pi * 0.45
                c.new_sub_path(); c.arc(x0 + w / 2 + sd * 110, y0 + 110, r, a0, a0 + math.pi * 0.5)
                c.set_source_rgba(1, 1, 1, a * 0.5); c.set_line_width(4); c.stroke()
        label(c, "WHISKERS AND EARS", x0 + w / 2, y0 + 410, 38, a=a, col=GOLD)

# ---------- 7 milk (kitchen)
def _w_milk(c, s):
    gp = during(s, "gulp")
    for k in range(3):
        glass(c, BX + 260 + 90 * k, GY, 0.7, fill=0.1 if gp else 0.8)
    _bruno(c, s, look=(1, 0.2) if gp else (-1, 0), pose="present" if gp else None)
    kiki(c, s, KX, look=(1, 0))

def milk_overlay(c, s):
    t = s.t; T = s.T
    tr, ti, rt = B_(s, "trypto"), B_(s, "tiny"), B_(s, "routine")
    if not (tr["t0"] <= t < rt["t1"] + 3.0): return
    a = win(s, "trypto", "routine", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "WARM MILK AT BEDTIME", BLUE)
    if t < ti["t0"]:
        q = ease(prog(t, tr["t0"] + 0.3, tr["t0"] + 1.2))
        glass(c, x0 + 160, y0 + 360, 1.3, a=a, steam=1.0, T=T)
        for k in range(5):
            c.arc(x0 + 160 + 25 * math.sin(T * 2 + k), y0 + 240 + 20 * k, 9, 0, 2 * math.pi); c.set_source_rgba(*PURPLE, a); c.fill()
        arrow(c, x0 + 270, y0 + 220, x0 + 380, y0 + 220, a=a * q)
        zz(c, x0 + 440, y0 + 260, a=a * q, T=T, size=50)
        label(c, "TRYPTOPHAN", x0 + 160, y0 + 420, 34, a=a, col=PURPLE)
        label(c, "SLEEP CHEMICALS", x0 + 480, y0 + 420, 30, a=a * q, col=BLUE)
    elif t < rt["t0"]:
        q = ease(prog(t, ti["t0"] + 0.3, ti["t0"] + 1.2))
        bars(c, x0 + 90, y0 + 340, w - 180, (("ONE GLASS", 0.08, BLUE, "A TINY BIT"), ("TO FEEL DROWSY", 0.95, PURPLE, "MUCH MORE")),
             a=a, hmax=210, q=q, size=26)
        label(c, "FAR TOO LITTLE", x0 + w / 2, y0 + 425, 36, a=a * q, col=RED)
    else:
        q = clamp(prog(t, rt["t0"] + 0.3, rt["t0"] + 3.0))
        items = ("WARM DRINK", "QUIET ROOM", "SAME TIME", "BED")
        for k, it in enumerate(items):
            qk = ease(clamp(q * 4 - k))
            cx = x0 + 110 + 145 * k
            c.arc(cx, y0 + 200, 50, 0, 2 * math.pi); c.set_source_rgba(*(BLUE, TEAL, PURPLE, NAVY)[k], a * qk); c.fill()
            label(c, str(k + 1), cx, y0 + 216, 44, a=a * qk, col=(1, 1, 1))
            label(c, it, cx, y0 + 290, 24, a=a * qk)
            if k < 3: arrow(c, cx + 56, y0 + 200, cx + 88, y0 + 200, a=a * qk, lw=5)
        label(c, "A CALM ROUTINE HELPS", x0 + w / 2, y0 + 410, 38, a=a, col=DGREEN)

# ---------- 8 screens (room)
def _w_screen(c, s):
    ph = during(s, "phone")
    if ph: phone(c, BX + 250, GY - 200, 0.9, a=pop(s, "phone"))
    _bruno(c, s, look=(1, 0.1) if ph else (-1, 0), pose="present" if ph else None)
    kiki(c, s, KX, look=(1, 0))

def screen_overlay(c, s):
    t = s.t; T = s.T
    ml, rd, rs = B_(s, "melatonin"), B_(s, "readers"), B_(s, "result")
    if not (ml["t0"] <= t < rs["t1"] + 3.0): return
    a = win(s, "melatonin", "result", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "SCREENS AT BEDTIME", NAVY)
    if t < rd["t0"]:
        q = ease(prog(t, ml["t0"] + 1.5, ml["t0"] + 2.5))
        night_box(c, x0, y0, w, h, a, dark=0.85)
        moon(c, x0 + 120, y0 + 120, 45, a=a, glow=0.5)
        phone(c, x0 + 470, y0 + 330, 0.9, a=a * q, glow=q)
        for k in range(6):
            yy = y0 + 360 - 25 * k
            c.arc(x0 + 200 + 30 * (k % 2), yy, 10, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a * (1 - 0.7 * q * (k / 5))); c.fill()
        label(c, "MELATONIN", x0 + 215, y0 + 410, 34, a=a, col=GOLD)
        label(c, "BLUE LIGHT SLOWS IT", x0 + 470, y0 + 410, 28, a=a * q, col=(0.6, 0.8, 1.0))
    elif t < rs["t0"]:
        phone(c, x0 + 180, y0 + 320, 1.0, a=a, glow=0.8)
        book(c, x0 + 470, y0 + 320, 1.3, a=a)
        label(c, "TABLET", x0 + 180, y0 + 400, 36, a=a, col=BLUE); label(c, "PAPER BOOK", x0 + 470, y0 + 400, 36, a=a, col=WOOD)
        label(c, "VS", x0 + w / 2 + 15, y0 + 150, 44, a=a, col=GREY)
    else:
        rows = (("FELL ASLEEP", "LATER"), ("MELATONIN", "LESS"), ("NEXT MORNING", "SLEEPIER"))
        for k, (lb, vl) in enumerate(rows):
            qk = ease(prog(t, rs["t0"] + 0.3 + 0.5 * k, rs["t0"] + 0.8 + 0.5 * k))
            yy = y0 + 120 + 95 * k
            label(c, lb, x0 + 200, yy, 34, a=a)
            label(c, vl, x0 + 470, yy, 40, a=a * qk, col=RED)
        label(c, "WITH THE TABLET", x0 + w / 2, y0 + 420, 32, a=a, col=NAVY)

# ---------- 9 grow (day)
def _w_grow(c, s):
    ms = during(s, "measure")
    if ms:
        rrect(c, BX + 170, GY - 520, 40, 520, 8); c.set_source_rgba(*PAPER, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
        for k in range(10):
            c.move_to(BX + 170, GY - 50 * k); c.line_to(BX + 192, GY - 50 * k); c.stroke()
    _bruno(c, s, look=(1, -0.3) if ms else (-1, 0), pose="chin" if ms else None)
    kiki(c, s, KX, look=(1, 0))

def grow_overlay(c, s):
    t = s.t; T = s.T
    hm, dp, hr = B_(s, "hormone"), B_(s, "deep"), B_(s, "hours")
    if not (hm["t0"] <= t < hr["t1"] + 3.0): return
    a = win(s, "hormone", "hours", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "GROWING IN YOUR SLEEP", DGREEN)
    if t < dp["t0"]:
        q = ease(prog(t, hm["t0"] + 0.3, hm["t0"] + 1.4))
        c.arc(x0 + 160, y0 + 200, 70, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "BRAIN", x0 + 160, y0 + 212, 30, a=a)
        for k in range(4):
            f = (T * 0.8 + k / 4) % 1
            c.arc(lerp(x0 + 240, x0 + 470, f), y0 + 200 + 20 * math.sin(f * 6), 10, 0, 2 * math.pi); c.set_source_rgba(*DGREEN, a * q); c.fill()
        C.bone(c, x0 + 530, y0 + 200, 0.8 + 0.15 * q)
        label(c, "GROWTH HORMONE", x0 + w / 2, y0 + 340, 42, a=a * q, col=DGREEN)
        label(c, "TELLS BONES AND MUSCLES TO GROW", x0 + w / 2, y0 + 400, 28, a=a * q)
    elif t < hr["t0"]:
        q = clamp(prog(t, dp["t0"] + 0.3, dp["t0"] + 2.2))
        bx0, bx1, by = x0 + 70, x0 + w - 70, y0 + 340
        c.move_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.move_to(bx0, by)
        N = 60
        for i in range(int(N * q) + 1):
            u = i / N
            v = math.exp(-((u - 0.18) / 0.08) ** 2) + 0.25 * math.exp(-((u - 0.5) / 0.06) ** 2) + 0.1 * math.exp(-((u - 0.75) / 0.05) ** 2)
            c.line_to(lerp(bx0, bx1, u), by - 220 * v)
        c.set_source_rgba(*DGREEN, a); c.set_line_width(7); c.stroke()
        label(c, "BEDTIME", bx0 + 40, by + 40, 26, a=a, col=GREY); label(c, "MORNING", bx1 - 40, by + 40, 26, a=a, col=GREY)
        label(c, "BIG BURST IN EARLY DEEP SLEEP", x0 + w / 2, y0 + 90, 30, a=a, col=DGREEN)
    else:
        q = ease(prog(t, hr["t0"] + 0.3, hr["t0"] + 1.2))
        bed(c, x0 + 220, y0 + 300, 0.8, a=a)
        zz(c, x0 + 200, y0 + 150, a=a, T=T)
        clock(c, x0 + 500, y0 + 210, 90, a=a, hour=9 * q, minute=0)
        label(c, "AGES 6-12", x0 + 500, y0 + 360, 34, a=a, col=GREY)
        label(c, "9-12 HOURS A NIGHT", x0 + w / 2, y0 + 420, 38, a=a * q, col=DGREEN)

# ---------- outro (dusk)
def _w_outro(c, s):
    t = s.t
    sky_moon(c, s, (("board", "board_fill", 0.0), ("cta", "cta", 0.0), ("end", "end", 0.0)))
    bd, ch = B_(s, "bed"), B_(s, "cheer")
    if t >= bd["t0"]:
        pillow(c, BX + 300, GY, 1.0, a=pop(s, "bed"))
    ch_on = t >= ch["t0"]
    _bruno(c, s, look=(1, -0.5) if ch_on else (-1, 0), pose="both_up" if ch_on else None, mood="excited" if ch_on else None,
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

WORLD = {"intro": w_intro, "moon": simple_world(_w_moon), "baby": simple_world(_w_baby),
         "cheese": simple_world(_w_cheese), "dawn": simple_world(_w_dawn), "dream": simple_world(_w_dream),
         "cats": simple_world(_w_cats), "milk": simple_world(_w_milk), "screen": simple_world(_w_screen),
         "grow": simple_world(_w_grow), "outro": simple_world(_w_outro)}

def night_overlays(c, s):
    f = {"moon": moon_overlay, "baby": baby_overlay, "cheese": cheese_overlay, "dawn": dawn_overlay,
         "dream": dream_overlay, "cats": cats_overlay, "milk": milk_overlay, "screen": screen_overlay,
         "grow": grow_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno howling under a giant full moon: FULL MOON MADNESS?!"""
    T = 1.0
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "dusk", nm, camx, zoom)
    c.set_source_rgba(0.05, 0.06, 0.20, 0.45); c.paint()
    moon(c, 1480, 300, 210, glow=1.0)
    c.save(); E.char_xform(c, camx, zoom)
    IZ.dog(c, 1250, GY, s=1.0, t=T, mood="panic", look=(1, -0.6), pose="both_up")
    IZ.parrot(c, 1650, GY, s=0.95, t=T, mood="shock", look=(-1, 0), pose="point", flip=True)
    c.restore()
    E.paint_layer(c, "dusk", "front", camx, zoom)
    big_text(c, "FULL MOON", 470, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "MADNESS?!", 470, 470, 150, fill=(1.0, 0.82, 0.25), sw=20)
    c.save(); c.translate(480, 600); c.rotate(math.radians(-4))
    big_text(c, "9 NIGHT SAYINGS TESTED", 0, 0, 62, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("FULL MOON MADNESS?", "moon"), ("SLEEP LIKE A BABY?", "baby"), ("CHEESE NIGHTMARES?", "cheese"),
             ("HOW LONG IS A DREAM?", "dream"), ("CATS IN THE DARK?", "cats"), ("WARM MILK?", "milk")]
E.MONTAGE_ART = montage_night
E.TITLE_SUB = "Night sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = night_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "howl", "hmm", "worry", "montage", "title", "card", "guess", "stamp", "idiom", "wild", "believe",
             "review", "memory", "twist", "yawn", "hours", "wake", "busy", "pizza", "survey", "blame", "nostudy",
             "restless", "eyes", "middle", "spill", "twilight", "holiday", "rem", "cycles", "count", "same", "follow",
             "glow", "sixth", "mirror", "nolight", "whiskers", "gulp", "trypto", "tiny", "routine", "phone",
             "melatonin", "readers", "result", "measure", "hormone", "deep", "board_fill", "bed", "cheer", "end")
E.TEXTS = dict(
    title="Does a Full Moon Really Make People Act Wild? Night Sayings Put to the Test 🌕",
    hook=("Does a full moon really make people act wild? Do babies really sleep soundly all night? Can cats see in "
          "total darkness? Kiki and Bruno put nine things people say about the night to the test. Guess along and "
          "keep score: how many will you get right?"),
    facts=("Every fact is checked: the 1985 review of 37 lunar studies (Psychological Bulletin) and later moon-and-sleep "
           "studies (Science Advances 2021), newborn sleep (US National Sleep Foundation, American Academy of "
           "Pediatrics), the 2015 food-and-dreams survey (Frontiers in Psychology), twilight before sunrise, REM sleep "
           "and lucid-dream timing studies, how cats see in dim light, tryptophan in milk, the 2015 e-reader sleep study "
           "(PNAS), growth hormone in deep sleep, and children's sleep needs (American Academy of Sleep Medicine)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #sleep",
    tags=["idiom zoo", "night sayings", "idioms", "english idioms", "learn english", "full moon", "sleep like a baby",
          "cheese nightmares", "darkest before dawn", "how long do dreams last", "can cats see in the dark",
          "warm milk sleep", "screens before bed", "grow while you sleep", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
