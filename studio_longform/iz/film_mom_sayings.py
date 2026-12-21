# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Apr 7 2027) - "Will Your Face Really Get Stuck That Way? Mom Sayings Put to the Test"
(1920x1080, 30 fps). Bruno is pulling his scariest monster face; Kiki warns him it might get stuck, and then tests
nine things moms and dads always tell us. It ends at bedtime: Bruno sleeps on it, and his face did not get stuck.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.
Checked against all earlier IZ films, IZ daily shorts and ultras through Mar 31 2027 and the April IZ daily slate:
no carrots/night vision (Body film), no bread crusts, no cold feet, no couch potato / under the weather idioms.

Facts used (kept conservative; checked Dec 2026):
 1 Your face will get stuck that way: no case known; facial muscles relax when you stop. Expressions repeated for
   decades contribute to expression lines (smile lines, frown lines).                                         -> MYTH
 2 Sitting close to the TV hurts your eyes: American Academy of Ophthalmology: no damage, may cause eye strain;
   children focus up close more easily than adults. 1967: tests found some large new colour TVs emitting X-rays above
   safe levels; fixed, and the US 1968 radiation-control law followed. Flat panels (LCD) emit no X-rays (US FDA). -> MYTH
 3 Wait 30 minutes after eating before you swim: American Red Cross Scientific Advisory Council review: no evidence
   that swimming soon after eating raises drowning risk; at most mild discomfort.                              -> MYTH
 4 Sugar makes kids hyper: Wolraich, Wilson & White, JAMA 1995, meta-analysis of 16 double-blind studies: no effect
   on behaviour. Hoover & Milich 1994: mothers told their sons had sugar (the drink was sugar-free) rated them more
   hyperactive.                                                                                                -> MYTH
 5 Wash your hands or you'll get sick: US CDC summary: handwashing education cuts diarrhoeal illness by about 23-40 %
   and respiratory illness such as colds by about 16-21 %; scrub about 20 s.                                    -> TRUE
 6 Reading in dim light ruins your eyes: AAO: tired eyes, no lasting damage. More outdoor time in daylight lowers the
   risk of children becoming short-sighted (e.g. He et al., JAMA 2015, Guangzhou school trial).                 -> MYTH
 7 An apple a day keeps the doctor away: first printed in Wales, 1866 ("Eat an apple on going to bed, and you'll keep
   the doctor from earning his bread"). Davis et al., JAMA Internal Medicine 2015, 8,399 US adults: daily apple eaters
   had no fewer doctor visits after adjustment, slightly fewer prescription medicines.                   -> MOSTLY MYTH
 8 Go out with wet hair in the cold and you'll catch a cold: colds are caused by viruses (200+ kinds). Johnson &
   Eccles, Cardiff University, Family Practice 2005: 180 volunteers, half with feet in cold water for 20 minutes;
   29 % vs 9 % reported cold symptoms in the next 4-5 days (chilling may let a virus already carried take hold).
                                                                                                         -> MOSTLY MYTH
 9 Sleep on it: Wagner, Gais, Haider, Verleger & Born, Nature 2004 (Luebeck, Germany): number task with a hidden
   shortcut; about 60 % of those who slept found it vs about 22 % of those who stayed awake.                     -> TRUE
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_mom_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, heart, win, RED, eye_icon, stomach_icon, food, drop, lamp, sun

SLUG = "IdiomZoo_Mom_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: does a full moon make people act wild?"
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
SKIN = (1.0, 0.84, 0.66)
GERM = (0.55, 0.80, 0.30)
ICE = (0.78, 0.92, 1.0)

SEGMENTS = [
    dict(key="intro", set="room", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, what is that face?", "sly", pad=0.2),
        B("It's my scariest monster face. Do you like it?", "panic", act="face", pad=0.2),
        K("Careful. Your face might get stuck that way. At least, that's what moms always say.", "sly", act="warn",
          pad=0.1),
        B("Wait. Can it really get stuck?", "shock", act="worry", pad=0.2),
        K("Let's find out. Today we test nine things moms and dads always tell us.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="face", set="town", music="Life_of_Riley", n=1, chapter="1. A stuck face",
         saying="YOUR FACE WILL GET STUCK THAT WAY", verdict="MYTH", board="Your face will get stuck that way", beats=[
        A("in", 0.8),
        K("Saying number one. Make a funny face, and it can get stuck that way. True, or myth?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("True! I've been making this face for ten minutes, and I'm a little worried.", "panic", act="pull", pad=0.2),
        K("Good news. Your face is moved by dozens of small muscles, and they relax the moment you stop.", "wise",
          act="muscles", chip="DOZENS OF FACE MUSCLES"),
        K("A change in the wind, a pat on the back, a loud bang. None of them can freeze a face. Doctors have never seen it happen.",
          "happy", act="never", chip="NEVER SEEN IT HAPPEN"),
        K("But there's a tiny bit of truth. Faces you make a lot, for years and years, slowly leave lines. That's why happy people get smile lines.",
          "sly", act="lines", chip="YEARS OF SMILES: SMILE LINES"),
        K("So if you're going to make one face thousands of times, make it a smile.", "happy", chip="PICK A SMILE"),
        B("Then I'll practise my smile. Is this a smile? It feels like a smile.", "happy", act="smile", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you keep a straight face, you manage not to laugh, even when something's really funny.", "wise",
          act="idiom", idiom=("keep a straight face", "manage not to laugh")),
        A("out", 0.9),
    ]),
    dict(key="tv", set="room", music="Investigations", n=2, chapter="2. Too close to the TV",
         saying="SITTING TOO CLOSE TO THE TV HURTS YOUR EYES", verdict="MYTH",
         board="Sitting close to the TV hurts your eyes", beats=[
        A("in", 0.8),
        K("Saying number two. Sitting too close to the TV will hurt your eyes. True, or myth?", "sly", act="card",
          pad=0.1),
        A("guess", GUESS),
        B("True! That's why I sit with my nose on the screen. To be brave.", "excited", act="close", pad=0.2),
        K("Eye doctors say it won't hurt your eyes. At most, your eyes get tired, and a short break fixes that.",
          "wise", act="tired", chip="AT MOST: TIRED EYES"),
        K("And kids sit close for a reason. Young eyes can focus up close much more easily than grown-up eyes.",
          "happy", act="focus", chip="KIDS FOCUS UP CLOSE"),
        K("So where did the worry come from? In nineteen sixty seven, tests found some big new colour TVs giving off too many X-rays.",
          "sly", act="xray", chip="1967: X-RAY TVs"),
        K("Makers fixed them, and new laws followed. And today's flat-screen TVs can't make X-rays at all.", "wise",
          act="flat", chip="FLAT SCREENS: NO X-RAYS"),
        B("So my nose is safe. But the screen is very smudgy.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you're glued to the screen, you just can't stop watching.", "wise", act="idiom",
          idiom=("glued to the screen", "can't stop watching")),
        A("out", 0.9),
    ]),
    dict(key="swim", set="river", music="Monkeys_Spinning_Monkeys", n=3, chapter="3. Swimming after lunch",
         saying="WAIT 30 MINUTES AFTER EATING BEFORE YOU SWIM", verdict="MYTH",
         board="Wait 30 minutes after eating to swim", beats=[
        A("in", 0.8),
        K("Saying number three. After you eat, wait thirty minutes before you swim, or you'll get a cramp and sink. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I ate a sandwich this morning, so I'm not going in until Tuesday.", "wise", act="sandwich", pad=0.2),
        K("The old idea was that blood rushes to your stomach to digest, so your arms and legs get weak.", "wise",
          act="blood", chip="THE OLD IDEA: WEAK LEGS"),
        K("But safety experts at the American Red Cross looked at the research. Eating first did not make swimming more dangerous.",
          "happy", act="checked", chip="NO EXTRA DANGER FOUND"),
        K("At worst, a big meal can make you feel a bit full and slow. Nothing more.", "sly", act="full",
          chip="AT WORST: FEELING FULL"),
        K("What really keeps swimmers safe is simple. Swim where a grown-up or a lifeguard can see you.", "wise",
          chip="SWIM WHERE SOMEONE CAN SEE YOU"),
        B("Then I'll eat my sandwich in the water. Saves time.", "excited", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So sink or swim means you either manage on your own, or you fail.", "wise", act="idiom",
          idiom=("sink or swim", "manage alone, or fail")),
        A("out", 0.9),
    ]),
    dict(key="sugar", set="kitchen", music="Fluffing_a_Duck", n=4, chapter="4. The sugar rush",
         saying="SUGAR MAKES KIDS HYPER", verdict="MYTH", board="Sugar makes kids hyper", beats=[
        A("in", 0.8),
        K("Saying number four. Sugar makes kids go wild. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! One cookie, and I can run around the house eleven times.", "excited", act="zoom", pad=0.2),
        K("Scientists have tested this again and again. In nineteen ninety five, a review of sixteen studies found sugar didn't change how kids behaved.",
          "wise", act="review", chip="16 STUDIES: NO CHANGE"),
        K("Then came a sneaky test. Moms were told their sons had drunk lots of sugar. Really, the drink had no sugar at all.",
          "sly", act="sneaky", chip="THE DRINK HAD NO SUGAR"),
        K("Those moms still said their boys were more wild. The sugar rush was in the grown-ups' heads.", "happy",
          act="heads", chip="IT WAS IN THEIR HEADS"),
        K("Kids at parties are excited because it's a party. But sugar really is bad for your teeth, so brush!",
          "wise", chip="PARTIES ARE EXCITING"),
        B("So it's not the cookie. It's me. I'm just this much fun.", "happy", act="fun", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you sugarcoat something, you make bad news sound nicer than it really is.", "wise", act="idiom",
          idiom=("sugarcoat it", "make bad news sound nicer")),
        A("out", 0.9),
    ]),
    dict(key="hands", set="meadow", music="Quirky_Dog", n=5, chapter="5. Wash your hands",
         saying="WASH YOUR HANDS, OR YOU'LL GET SICK", verdict="TRUE", board="Wash your hands or you'll get sick",
         beats=[
        A("in", 0.8),
        K("Saying number five. Wash your hands, or you'll get sick. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! My paws are clean. I only dug three holes today.", "wise", act="paws", pad=0.2),
        K("This one's true. Germs from the things we touch get onto our hands, and then into our mouths, noses and eyes.",
          "wise", act="germs", chip="HANDS CARRY GERMS"),
        K("Health experts found that washing with soap cuts tummy bugs by about a third, and colds by about a fifth.",
          "happy", act="cut", chip="FEWER TUMMY BUGS AND COLDS"),
        K("Soap is clever. It breaks some germs apart, and lifts the rest off your skin, so water can rinse them away.",
          "sly", act="soap", chip="SOAP LIFTS GERMS OFF"),
        K("The trick is time. Scrub for about twenty seconds. That's like singing Happy Birthday twice.", "wise",
          act="scrub", chip="SCRUB FOR 20 SECONDS"),
        B("Twenty seconds? I'll need a longer song. My paws are big.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you wash your hands of something, you want nothing more to do with it.", "wise", act="idiom",
          idiom=("wash your hands of it", "want nothing more to do with it")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy",
          act="follow", chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="dim", set="dusk", music="Wallpaper", n=6, chapter="6. Reading in the dark",
         saying="READING IN DIM LIGHT RUINS YOUR EYES", verdict="MYTH", board="Reading in dim light ruins your eyes",
         beats=[
        A("in", 0.8),
        K("Saying number six. Reading in dim light will ruin your eyes. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! That's why I read with my eyes closed.", "wise", act="book", pad=0.2),
        K("Eye doctors say dim light can make your eyes tired, and you may blink less. But it doesn't do lasting harm.",
          "wise", act="tired", chip="TIRED, NOT HARMED"),
        K("Once you rest, or turn on a light, your eyes feel fine again.", "happy", act="lampon",
          chip="REST, AND THEY'RE FINE"),
        K("But here's a twist. Many studies find that kids who spend more time outdoors in daylight are less likely to become short-sighted.",
          "sly", act="outdoors", chip="DAYLIGHT HELPS YOUNG EYES"),
        K("Short-sighted means far-away things look blurry. So playing outside really is good for your eyes.", "wise",
          act="blur", chip="FAR THINGS LOOK BLURRY"),
        B("Then I'll read outside, in the sunshine. With my eyes open, this time.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you burn the midnight oil, you work or study late into the night.", "wise", act="idiom",
          idiom=("burn the midnight oil", "work late into the night")),
        A("out", 0.9),
    ]),
    dict(key="apple", set="day", music="Sneaky_Snitch", n=7, chapter="7. An apple a day",
         saying="AN APPLE A DAY KEEPS THE DOCTOR AWAY", verdict="MOSTLY_MYTH",
         board="An apple a day keeps the doctor away", beats=[
        A("in", 0.8),
        K("Saying number seven. An apple a day keeps the doctor away. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I ate an apple every day this week, and I haven't seen a single doctor.", "excited", act="munch",
          pad=0.2),
        K("The saying started in Wales over a hundred and fifty years ago. Eat an apple on going to bed, and you'll keep the doctor from earning his bread.",
          "wise", act="wales", chip="WALES, 1866"),
        K("In twenty fifteen, scientists checked it on more than eight thousand adults in America.", "happy",
          act="study", chip="2015: OVER 8,000 ADULTS"),
        K("People who ate an apple a day didn't see the doctor any less. They did use slightly fewer medicines.", "sly",
          act="result", chip="SAME DOCTOR VISITS"),
        K("Apples are still good for you, full of fibre and water. They just aren't magic.", "wise",
          chip="HEALTHY, NOT MAGIC"),
        B("So I need an apple a day, and a doctor. Got it.", "happy", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if someone is the apple of your eye, you love them more than anyone.", "wise", act="idiom",
          idiom=("the apple of your eye", "the one you love most")),
        A("out", 0.9),
    ]),
    dict(key="cold", set="tundra", music="Investigations", n=8, chapter="8. Wet hair, cold day",
         saying="GO OUT WITH WET HAIR AND YOU'LL CATCH A COLD", verdict="MOSTLY_MYTH",
         board="Wet hair in the cold gives you a cold", beats=[
        A("in", 0.8),
        K("Saying number eight. Go out in the cold with wet hair, and you'll catch a cold. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I had a bath once, and the next day I sneezed. Once.", "wise", act="sneeze", pad=0.2),
        K("A cold is caused by a virus, a tiny germ, and there are over two hundred kinds. Being chilly alone can't make one appear.",
          "wise", act="virus", chip="COLDS COME FROM VIRUSES"),
        K("But in two thousand and five, scientists in Wales asked people to sit with their feet in icy water for twenty minutes.",
          "happy", act="feet", chip="FEET IN ICY WATER"),
        K("Over the next few days, about three times as many of them got cold symptoms as people who kept their feet warm.",
          "sly", act="three", chip="ABOUT 3 TIMES AS MANY"),
        K("Scientists think the chill may help a virus you already carry to get going. So a cold still needs a germ first.",
          "wise", chip="A GERM HAS TO BE THERE FIRST"),
        B("So I'll dry my ears before I go out. Both of them.", "happy", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you're chilled to the bone, you feel very, very cold.", "wise", act="idiom",
          idiom=("chilled to the bone", "very, very cold")),
        A("out", 0.9),
    ]),
    dict(key="sleep", set="room", music="Wallpaper", n=9, chapter="9. Sleep on it",
         saying="SLEEP ON IT, AND YOU'LL SEE IT MORE CLEARLY", verdict="TRUE",
         board="Sleep on it, and you'll see it clearly", beats=[
        A("in", 0.8),
        K("And saying number nine. Stuck on a problem? Sleep on it, and you'll see it more clearly in the morning. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! When I sleep on things, they just get squashed.", "wise", act="squash", pad=0.2),
        K("In two thousand and four, scientists in Germany gave people a number puzzle with a hidden shortcut.", "wise",
          act="puzzle", chip="2004: A HIDDEN SHORTCUT"),
        K("Some of them slept for a night before they tried again. Others stayed awake.", "happy", act="split",
          chip="SLEEP, OR STAY AWAKE"),
        K("Of the people who slept, sixty percent found the shortcut. Of those who stayed awake, only about twenty two percent did.",
          "sly", act="bars", chip="SLEPT: NEARLY 3 TIMES AS MANY"),
        K("While you sleep, your brain sorts through what you learned that day, and sometimes it spots the answer.",
          "wise", chip="YOUR BRAIN SORTS IT OUT"),
        B("So naps are homework. I've been working hard my whole life.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you sleep on it, you wait until tomorrow before you decide.", "wise", act="idiom",
          idiom=("sleep on it", "wait until tomorrow to decide")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="room", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's two true, two mostly myths, and five myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got zero.", "sly", pad=0.3),
        A("last", 0.6),
        K("Time for bed. Brush your teeth, and wash your paws.", "happy", act="bed", pad=0.2),
        B("And tomorrow I'll do my monster face again. It didn't get stuck!", "excited", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "face": [("boing", 0.2, 0.4)], "warn": [("dundun", 0.2, None)],
    "worry": [("swish", 0.2, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "pull": [("boing", 0.2, 0.4)], "muscles": [("swish", 0.3, None)], "never": [("whoosh", 0.3, 0.4)],
    "lines": [("sparkle", 0.3, 0.5)], "smile": [("pop", 0.2, None)],
    "close": [("boing", 0.2, 0.4)], "tired": [("swish", 0.3, None)], "focus": [("ding", 0.3, None)],
    "xray": [("zap", 0.3, None)], "flat": [("sparkle", 0.3, 0.5)],
    "sandwich": [("chomp", 0.3, None)], "blood": [("whoosh", 0.3, 0.4)], "checked": [("tick2", 0.3 + 0.3 * i, None) for i in range(3)],
    "full": [("gulp", 0.3, None)],
    "zoom": [("whoosh", 0.2, 0.4), ("whoosh", 0.7, 0.4)], "review": [("tick2", 0.2 + 0.12 * i, None) for i in range(8)],
    "sneaky": [("swish", 0.3, None)], "heads": [("dundun", 0.2, None)], "fun": [("sparkle", 0.2, 0.5)],
    "paws": [("splat", 0.2, None)], "germs": [("fizz", 0.3, None)], "cut": [("ding", 0.4, None), ("ding", 1.0, None)],
    "soap": [("pop", 0.3, None), ("pop", 0.6, None), ("pop", 0.9, None)], "scrub": [("tick", 0.2 + 0.5 * i, None) for i in range(4)],
    "follow": [("sparkle", 0.2, 0.5)],
    "book": [("rustle", 0.2, None)], "lampon": [("click", 0.3, None)], "outdoors": [("chirp", 0.3, None)],
    "blur": [("swish", 0.3, None)],
    "munch": [("crunch", 0.3, None)], "wales": [("swish", 0.3, None)], "study": [("ding", 0.3, None)],
    "result": [("dundun", 0.2, None)],
    "sneeze": [("boing", 0.3, 0.4)], "virus": [("fizz", 0.3, None)], "feet": [("splash", 0.3, None)],
    "three": [("ding", 0.3, None)],
    "squash": [("splat", 0.3, None)], "puzzle": [("ding", 0.3, None)], "split": [("whoosh", 0.3, 0.4)],
    "bars": [("ding", 0.4, None), ("ding", 1.2, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "bed": [("crickets", 0.3, None)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props (world space unless noted)
def tv(c, x, y, s=1.0, a=1.0, glow=1.0, old=False, T=0.0):
    """A TV on its stand. y = floor. old=True draws a deep 1960s box set."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if old:
        rrect(c, -150, -300, 300, 230, 26); c.set_source_rgba(*WOOD, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        rrect(c, -120, -275, 190, 160, 40); c.set_source_rgba(0.55, 0.62, 0.58, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for k in range(2):
            c.arc(110, -250 + 50 * k, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        for dx in (-110, 110):
            c.move_to(dx, -70); c.line_to(dx * 1.1, 0); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    else:
        c.move_to(-30, 0); c.line_to(30, 0); c.line_to(12, -80); c.line_to(-12, -80); c.close_path()
        c.set_source_rgba(0.30, 0.30, 0.34, a); c.fill()
        rrect(c, -220, -330, 440, 260, 14); c.set_source_rgba(0.12, 0.12, 0.15, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        rrect(c, -204, -316, 408, 232, 8)
        g = cairo.LinearGradient(0, -316, 0, -84)
        g.add_color_stop_rgba(0, 0.35 + 0.25 * glow, 0.60 + 0.2 * glow, 0.95, a)
        g.add_color_stop_rgba(1, 0.20, 0.35 + 0.3 * glow, 0.70, a)
        c.set_source(g); c.fill()
        for k in range(3):                                   # cartoon on the screen: bouncing ball
            bx = -120 + 120 * k; by = -150 - 50 * abs(math.sin(T * 3 + k))
            c.arc(bx, by, 22, 0, 2 * math.pi); c.set_source_rgba(*(GOLD, PINK, GREEN)[k], a * glow); c.fill()
    c.restore()

def germ(c, x, y, r=30, a=1.0, col=GERM, T=0.0, face=True):
    c.save(); c.translate(x, y); c.rotate(0.3 * math.sin(T * 2 + x * 0.01))
    for k in range(8):
        ang = k * math.pi / 4
        c.move_to(r * 0.8 * math.cos(ang), r * 0.8 * math.sin(ang)); c.line_to(r * 1.35 * math.cos(ang), r * 1.35 * math.sin(ang))
        c.set_source_rgba(*INK, a); c.set_line_width(max(2, r * 0.1)); c.stroke()
        c.arc(r * 1.4 * math.cos(ang), r * 1.4 * math.sin(ang), r * 0.14, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    ell(c, 0, 0, r, r * 0.92); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a)
    c.set_line_width(max(2, r * 0.1)); c.stroke()
    if face:
        for dx in (-0.32, 0.32):
            c.arc(dx * r, -0.12 * r, r * 0.13, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        c.arc(0, 0.1 * r, r * 0.35, 0.15 * math.pi, 0.85 * math.pi); c.set_line_width(max(2, r * 0.08)); c.stroke()
    c.restore()

def soap(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -40, 140, 80, 30); c.set_source_rgba(0.75, 0.90, 1.0, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, -20, -16, 30, 8); c.set_source_rgba(1, 1, 1, 0.6 * a); c.fill()
    c.restore()

def bubble(c, x, y, r, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.95, 1.0, 0.35 * a); c.fill_preserve()
    c.set_source_rgba(0.35, 0.55, 0.80, a); c.set_line_width(3); c.stroke()
    c.arc(x - r * 0.35, y - r * 0.35, r * 0.2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * a); c.fill()

def paw(c, x, y, s=1.0, a=1.0, col=(0.85, 0.65, 0.45)):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 70, 60); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k, (dx, dy) in enumerate(((-52, -62), (-18, -84), (18, -84), (52, -62))):
        ell(c, dx, dy, 20, 24); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    ell(c, 0, 10, 30, 22); c.set_source_rgba(0.55, 0.35, 0.30, a); c.fill()
    c.restore()

def book(c, x, y, s=1.0, a=1.0, col=BLUE):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        c.move_to(0, 0); c.curve_to(sd * 40, -14, sd * 80, -14, sd * 110, -4); c.line_to(sd * 110, -84)
        c.curve_to(sd * 80, -94, sd * 40, -94, 0, -80); c.close_path()
        c.set_source_rgba(*PAPER, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for k in range(4):
            c.move_to(sd * 18, -66 + 14 * k); c.line_to(sd * 92, -70 + 14 * k)
            c.set_source_rgba(0.55, 0.52, 0.48, a); c.set_line_width(3); c.stroke()
    c.move_to(-112, 0); c.line_to(112, 0); c.set_source_rgba(*col, a); c.set_line_width(8); c.stroke()
    c.restore()

def cookie(c, x, y, r=40, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.62, 0.35, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for (dx, dy) in ((-0.4, -0.3), (0.3, -0.4), (0.1, 0.2), (-0.3, 0.4), (0.45, 0.25)):
        c.arc(x + dx * r, y + dy * r, r * 0.1, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.22, 0.15, a); c.fill()

def cup(c, x, y, s=1.0, a=1.0, txt=None, col=PINK):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, -120); c.line_to(50, -120); c.line_to(38, 0); c.line_to(-38, 0); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(20, -120); c.line_to(40, -180); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.restore()
    if txt: label(c, txt, x, y - 50 * s, 26 * s, a=a, col=(1, 1, 1))

def pillow(c, x, y, s=1.0, a=1.0, squash=0.0):
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.25 * squash), s * (1 - 0.45 * squash))
    c.move_to(-120, -10); c.curve_to(-140, -60, -100, -90, -60, -80); c.curve_to(0, -96, 60, -96, 100, -80)
    c.curve_to(140, -70, 140, -20, 120, -10); c.curve_to(60, 6, -60, 6, -120, -10); c.close_path()
    c.set_source_rgba(0.92, 0.94, 1.0, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.restore()

def person(c, x, y, s=1.0, a=1.0, col=BLUE):
    c.arc(x, y - 52 * s, 14 * s, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    rrect(c, x - 16 * s, y - 34 * s, 32 * s, 38 * s, 12 * s); c.fill()

def bars(c, x0, y0, w, items, a=1.0, hmax=220, q=1.0, size=28):
    """items: (label, value 0..1, colour, value text). Vertical bars on a baseline at y0."""
    n = len(items); bw = w / n
    c.move_to(x0, y0); c.line_to(x0 + w, y0); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k, (lb, v, col, vt) in enumerate(items):
        bx = x0 + bw * (k + 0.5); bh = hmax * v * q
        rrect(c, bx - bw * 0.28, y0 - bh, bw * 0.56, max(bh, 2), 10); c.set_source_rgba(*col, a); c.fill()
        if vt: label(c, vt, bx, y0 - bh - 14, size + 6, a=a * clamp(q * 2 - 1), col=col)
        label(c, lb, bx, y0 + 40, size, a=a)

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
    bruno(c, s, x, look=look, pose=pose, mood=mood, jump=jump)

def face_disc(c, x, y, r, a=1.0, grin=0.0, lines=0.0, muscles=0.0):
    """A plain round face (overlay). grin: -1 monster grimace .. 0 relaxed .. 1 big smile."""
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    if muscles > 0:                                           # bands of muscle around eyes, cheeks and mouth
        c.set_source_rgba(0.90, 0.45, 0.45, 0.55 * a * muscles); c.set_line_width(r * 0.07)
        for sd in (-1, 1):
            ell(c, x + sd * r * 0.36, y - r * 0.22, r * 0.26, r * 0.2); c.stroke()
            c.move_to(x + sd * r * 0.75, y - r * 0.1); c.line_to(x + sd * r * 0.3, y + r * 0.35); c.stroke()
        ell(c, x, y + r * 0.42, r * 0.36, r * 0.16); c.stroke()
    for sd in (-1, 1):
        c.arc(x + sd * r * 0.36, y - r * 0.22, r * 0.09, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        if grin < -0.2:                                       # angry brows
            c.move_to(x + sd * r * 0.55, y - r * 0.48); c.line_to(x + sd * r * 0.18, y - r * 0.36)
            c.set_line_width(r * 0.06); c.stroke()
        if lines > 0:                                         # smile lines at the eye corners
            for k in (-1, 0, 1):
                c.move_to(x + sd * r * 0.52, y - r * 0.22 + k * r * 0.08)
                c.line_to(x + sd * (r * 0.52 + r * 0.14 * lines), y - r * 0.22 + k * r * 0.13)
            c.set_source_rgba(0.55, 0.38, 0.30, a * lines); c.set_line_width(r * 0.03); c.stroke()
    my = y + r * 0.42
    if grin < -0.2:                                           # monster mouth: zig-zag teeth
        k = -grin
        rrect(c, x - r * 0.42, my - r * 0.14 * k, r * 0.84, r * 0.3 * k, r * 0.1); c.set_source_rgba(0.35, 0.10, 0.12, a); c.fill()
        c.move_to(x - r * 0.42, my - r * 0.14 * k)
        for i in range(6): c.line_to(x - r * 0.42 + r * 0.14 * (i + 0.5), my - r * 0.02 * k); c.line_to(x - r * 0.42 + r * 0.14 * (i + 1), my - r * 0.14 * k)
        c.set_source_rgba(1, 1, 1, a); c.fill()
    else:
        c.move_to(x - r * 0.38, my); c.curve_to(x - r * 0.15, my + r * 0.3 * grin, x + r * 0.15, my + r * 0.3 * grin, x + r * 0.38, my)
        c.set_source_rgba(*INK, a); c.set_line_width(r * 0.06); c.stroke()

# ---------- intro (room)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    fc, wr = during(s, "face"), during(s, "worry")
    _bruno(c, s, look=(-1, 0), pose="both_up" if fc else ("chin" if wr else None), mood="panic" if fc else None,
           jump=bounce(s, "face", 40, 0.5))
    kiki(c, s, KX, look=(1, 0), pose="point" if during(s, "warn") else None)

def montage_mom(c, who, T):
    if who == "face":
        face_disc(c, W / 2, 700, 230, grin=-1.0)
    elif who == "tv":
        tv(c, W / 2, 960, 1.6, T=T)
    elif who == "swim":
        food(c, "sandwich", W / 2 - 220, 720, 2.4)
        for k in range(5):
            drop(c, W / 2 + 180 + 70 * k, 640 + 40 * math.sin(T * 3 + k), 2.0)
    elif who == "sugar":
        for k in range(5):
            cookie(c, W / 2 - 400 + 200 * k, 700 + 40 * math.sin(T * 4 + k), 70)
    elif who == "dim":
        book(c, W / 2, 800, 2.6)
        c.set_source_rgba(0.05, 0.05, 0.15, 0.45); c.paint()
    else:
        for k in range(5):
            food(c, "apple", W / 2 - 400 + 200 * k, 720, 2.2)

# ---------- 1 face (town)
def _w_face(c, s):
    pl, sm = during(s, "pull"), during(s, "smile")
    _bruno(c, s, look=(1, 0) if pl else (-1, 0), pose="both_up" if pl else ("present" if sm else None),
           mood="panic" if pl else ("happy" if sm else None), jump=bounce(s, "smile", 40, 0.5))
    kiki(c, s, KX, look=(1, 0))

def face_overlay(c, s):
    t = s.t
    mu, nv, ln = B_(s, "muscles"), B_(s, "never"), B_(s, "lines")
    if not (mu["t0"] <= t < ln["t1"] + 3.0): return
    a = win(s, "muscles", "lines", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "CAN A FACE GET STUCK?", PURPLE)
    if t < nv["t0"]:
        q = ease(prog(t, mu["t0"] + 0.8, mu["t0"] + 2.6))
        face_disc(c, x0 + w / 2, y0 + 210, 130, a=a, grin=lerp(-1.0, 0.0, q), muscles=1.0)
        label(c, "MUSCLES RELAX WHEN YOU STOP", x0 + w / 2, y0 + 405, 34, a=a, col=PURPLE)
    elif t < ln["t0"]:
        q = ease(prog(t, nv["t0"] + 0.2, nv["t0"] + 0.8))
        face_disc(c, x0 + w / 2, y0 + 210, 120, a=a, grin=0.2)
        for k, yy in enumerate((y0 + 120, y0 + 200, y0 + 280)):           # gusts of wind blow past, nothing sticks
            xx = x0 + 60 + ((t - nv["t0"]) * 260 + 140 * k) % (w - 120)
            c.move_to(xx, yy); c.curve_to(xx + 40, yy - 20, xx + 80, yy + 20, xx + 120, yy)
            c.set_source_rgba(0.45, 0.65, 0.90, a * 0.8); c.set_line_width(6); c.stroke()
        label(c, "NEVER SEEN IT HAPPEN", x0 + w / 2, y0 + 400, 38, a=a * q, col=RED)
    else:
        q = ease(prog(t, ln["t0"] + 0.3, ln["t0"] + 2.2))
        face_disc(c, x0 + w / 2, y0 + 210, 130, a=a, grin=1.0, lines=q)
        label(c, "YEARS OF SMILES", x0 + w / 2, y0 + 380, 34, a=a)
        label(c, "= SMILE LINES", x0 + w / 2, y0 + 420, 34, a=a * q, col=DGREEN)

# ---------- 2 TV (room)
def _w_tv(c, s):
    T = s.T
    cl = B_(s, "close")
    q = ease(prog(s.t, cl["t0"], cl["t0"] + 0.8)) * (1 - ease(prog(s.t, cl["t1"], cl["t1"] + 0.8)))
    tv(c, BX + 380, GY, 0.9, T=T)
    _bruno(c, s, x=BX + 200 * q, look=(1, 0) if q > 0.1 else (-1, 0), pose="present" if q > 0.5 else None)
    kiki(c, s, KX, look=(1, 0))

def tv_overlay(c, s):
    t = s.t; T = s.T
    ti, fo, xr, fl = B_(s, "tired"), B_(s, "focus"), B_(s, "xray"), B_(s, "flat")
    if not (ti["t0"] <= t < fl["t1"] + 3.0): return
    a = win(s, "tired", "flat", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "TOO CLOSE TO THE TV?", BLUE)
    if t < fo["t0"]:
        q = clamp(prog(t, ti["t0"] + 0.5, ti["t1"] - 0.5))
        fog = 0.7 * math.sin(math.pi * q)
        for sd in (-1, 1): eye_icon(c, x0 + w / 2 + sd * 130, y0 + 210, 60, a=a, fog=fog)
        label(c, "TIRED FOR A BIT" if q < 0.6 else "A SHORT BREAK FIXES IT", x0 + w / 2, y0 + 380, 36, a=a,
              col=GREY if q < 0.6 else DGREEN)
    elif t < xr["t0"]:
        q = ease(prog(t, fo["t0"] + 0.3, fo["t0"] + 1.2))
        for k, (who, dist, col) in enumerate((("KIDS", 0.25, DGREEN), ("GROWN-UPS", 0.65, BLUE))):
            yy = y0 + 150 + 130 * k
            eye_icon(c, x0 + 90, yy, 34, a=a)
            xe = x0 + 150 + (w - 230) * dist * q
            c.move_to(x0 + 150, yy); c.line_to(xe, yy); c.set_source_rgba(*col, a); c.set_line_width(8); c.stroke()
            c.arc(xe, yy, 14, 0, 2 * math.pi); c.fill()
            label(c, who, x0 + 150 + (w - 230) * dist * q / 2, yy - 30, 32, a=a * q, col=col)
        label(c, "HOW CLOSE EYES CAN FOCUS", x0 + w / 2, y0 + 410, 32, a=a)
    elif t < fl["t0"]:
        q = ease(prog(t, xr["t0"] + 0.2, xr["t0"] + 0.8))
        tv(c, x0 + 230, y0 + 400, 0.95, a=a, old=True)
        for k in range(3):                                      # wavy rays leaking out of the old set
            r = 40 + ((t - xr["t0"]) * 90 + 50 * k) % 150
            c.arc(x0 + 210, y0 + 210, 120 + r, -0.5, 0.5); c.set_source_rgba(0.55, 0.85, 0.35, a * q * (1 - r / 190))
            c.set_line_width(6); c.stroke()
        label(c, "1967", x0 + 520, y0 + 200, 64, a=a * q, col=RED)
        label(c, "TOO MANY X-RAYS", x0 + 500, y0 + 260, 32, a=a * q, col=RED)
    else:
        q = ease(prog(t, fl["t0"] + 0.2, fl["t0"] + 0.8))
        tv(c, x0 + w / 2, y0 + 360, 0.8, a=a, T=T)
        label(c, "FLAT SCREEN: NO X-RAYS", x0 + w / 2, y0 + 415, 36, a=a * q, col=DGREEN)

# ---------- 3 swim (river)
def _w_swim(c, s):
    sw = during(s, "sandwich")
    food(c, "sandwich", BX + 300, GY - 30, 1.1)
    _bruno(c, s, look=(1, 0.3) if sw else (-1, 0), pose="point" if sw else None)
    kiki(c, s, KX, look=(1, 0))

def swim_overlay(c, s):
    t = s.t
    bl, ck, fu = B_(s, "blood"), B_(s, "checked"), B_(s, "full")
    if not (bl["t0"] <= t < fu["t1"] + 3.0): return
    a = win(s, "blood", "full", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "SWIMMING AFTER LUNCH", BLUE)
    if t < ck["t0"]:
        q = clamp(prog(t, bl["t0"] + 0.3, bl["t1"]))
        stomach_icon(c, x0 + w / 2, y0 + 230, 1.1, a=a)
        for k, (sx, sy) in enumerate(((x0 + 90, y0 + 120), (x0 + w - 90, y0 + 120), (x0 + 120, y0 + 370), (x0 + w - 120, y0 + 370))):
            f = (q * 2 + k * 0.25) % 1
            arrow(c, lerp(sx, x0 + w / 2, 0.15), lerp(sy, y0 + 230, 0.15), lerp(sx, x0 + w / 2, 0.15 + 0.45 * f),
                  lerp(sy, y0 + 230, 0.15 + 0.45 * f), a=a * 0.8, col=RED, lw=6)
        label(c, "THE OLD IDEA", x0 + w / 2, y0 + 425, 34, a=a, col=RED)
    elif t < fu["t0"]:
        q = ease(prog(t, ck["t0"] + 0.2, ck["t0"] + 0.8))
        rrect(c, x0 + 200, y0 + 90, 260, 300, 18); c.set_source_rgba(*PAPER, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for k in range(3):
            qk = ease(prog(t, ck["t0"] + 0.3 + 0.3 * k, ck["t0"] + 0.6 + 0.3 * k))
            yy = y0 + 160 + 80 * k
            c.move_to(x0 + 230, yy); c.line_to(x0 + 250, yy + 20 * qk); c.line_to(x0 + 250 + 30 * qk, yy - 20 * qk)
            c.set_source_rgba(*DGREEN, a); c.set_line_width(7); c.stroke()
            c.move_to(x0 + 300, yy); c.line_to(x0 + 430, yy); c.set_source_rgba(*GREY, a); c.set_line_width(6); c.stroke()
        label(c, "NO EXTRA DANGER FOUND", x0 + w / 2, y0 + 430, 34, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, fu["t0"] + 0.2, fu["t0"] + 0.8))
        food(c, "sandwich", x0 + 200, y0 + 240, 1.6, )
        arrow(c, x0 + 300, y0 + 240, x0 + 400, y0 + 240, a=a * q)
        stomach_icon(c, x0 + 510, y0 + 240, 0.8, a=a)
        label(c, "AT WORST: A BIT FULL", x0 + w / 2, y0 + 410, 36, a=a * q, col=BLUE)

# ---------- 4 sugar (kitchen)
def _w_sugar(c, s):
    T = s.T
    zm = during(s, "zoom")
    if zm:
        b = B_(s, "zoom"); p = (s.t - b["t0"]) * 1.4
        x = BX + 260 * math.sin(p * math.pi)
        _bruno(c, s, x=x, look=(1 if math.cos(p * math.pi) > 0 else -1, 0), pose="both_up", mood="excited",
               jump=-40 * abs(math.sin(p * 6)))
    else:
        cookie(c, BX + 300, GY - 40, 34)
        _bruno(c, s, look=(-1, 0), pose="present" if during(s, "fun") else None, jump=bounce(s, "fun", 40, 0.5))
    kiki(c, s, KX, look=(1, 0))

def sugar_overlay(c, s):
    t = s.t
    rv, sn, hd = B_(s, "review"), B_(s, "sneaky"), B_(s, "heads")
    if not (rv["t0"] <= t < hd["t1"] + 3.0): return
    a = win(s, "review", "heads", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "THE SUGAR RUSH", PINK)
    if t < sn["t0"]:
        n = int(clamp(prog(t, rv["t0"] + 0.3, rv["t0"] + 2.3)) * 16 + 0.0001)
        for k in range(n):
            xx = x0 + 95 + (k % 8) * 67; yy = y0 + 120 + (k // 8) * 120
            rrect(c, xx - 26, yy - 34, 52, 68, 6); c.set_source_rgba(*PAPER, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
            label(c, "=", xx, yy + 14, 40, a=a, col=DGREEN)
        label(c, "16 STUDIES", x0 + w / 2, y0 + 360, 40, a=a)
        label(c, "NO CHANGE IN BEHAVIOUR", x0 + w / 2, y0 + 410, 32, a=a, col=DGREEN)
    elif t < hd["t0"]:
        q = ease(prog(t, sn["t0"] + 0.2, sn["t0"] + 0.8))
        cup(c, x0 + 190, y0 + 330, 1.3, a=a, col=BLUE)
        label(c, "NO SUGAR", x0 + 190, y0 + 400, 36, a=a, col=BLUE)
        rrect(c, x0 + 330, y0 + 100, 290, 120, 40); c.set_source_rgba(1, 1, 1, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        label(c, "MOMS WERE TOLD:", x0 + 475, y0 + 150, 28, a=a * q)
        label(c, "LOTS OF SUGAR!", x0 + 475, y0 + 196, 34, a=a * q, col=RED)
    else:
        q = ease(prog(t, hd["t0"] + 0.3, hd["t0"] + 1.3))
        bars(c, x0 + 80, y0 + 340, w - 160, (("REAL SUGAR", 0.0, GREY, "0"), ("HOW WILD MOMS SAID", 0.8, RED, "MORE!")),
             a=a, q=q, size=26)
        label(c, "IT WAS IN THEIR HEADS", x0 + w / 2, y0 + 430, 32, a=a * q, col=PURPLE)

# ---------- 5 hands (meadow)
def _w_hands(c, s):
    pw = during(s, "paws")
    _bruno(c, s, look=(-1, 0.3) if pw else (-1, 0), pose="present" if pw else None)
    if pw:                                                       # muddy paw prints next to Bruno
        for k in range(3): paw(c, BX + 200 + 90 * k, GY - 10, 0.35, col=(0.45, 0.32, 0.22))
    kiki(c, s, KX, look=(1, 0))

def hands_overlay(c, s):
    t = s.t; T = s.T
    gm, ct, sp, sc = B_(s, "germs"), B_(s, "cut"), B_(s, "soap"), B_(s, "scrub")
    if not (gm["t0"] <= t < sc["t1"] + 3.0): return
    a = win(s, "germs", "scrub", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "WASH YOUR HANDS", DGREEN)
    if t < ct["t0"]:
        paw(c, x0 + 200, y0 + 300, 1.3, a=a)
        q = clamp(prog(t, gm["t0"] + 0.8, gm["t1"]))
        face_disc(c, x0 + 510, y0 + 200, 90, a=a, grin=0.3)
        for k in range(5):
            f = clamp(q * 1.5 - k * 0.12)
            gx = lerp(x0 + 160 + 30 * k, x0 + 510, f); gy = lerp(y0 + 260 + 10 * (k % 2), y0 + 240, f)
            germ(c, gx, gy, 16, a=a, T=T)
        label(c, "HAND TO MOUTH, NOSE, EYES", x0 + w / 2, y0 + 420, 32, a=a)
    elif t < sp["t0"]:
        q = ease(prog(t, ct["t0"] + 0.4, ct["t0"] + 1.6))
        for k, (nm, cut, txt) in enumerate((("TUMMY BUGS", 1 / 3, "ABOUT 1/3 FEWER"), ("COLDS", 1 / 5, "ABOUT 1/5 FEWER"))):
            gx = x0 + 40 + k * 300
            bars(c, gx, y0 + 300, 280, (("NO SOAP", 1.0, GREY, None), ("SOAP", 1 - q * cut, DGREEN, None)), a=a,
                 hmax=170, q=1.0, size=24)
            label(c, nm, gx + 140, y0 + 100, 32, a=a)
            label(c, txt, gx + 140, y0 + 395, 28, a=a * q, col=DGREEN)
    elif t < sc["t0"]:
        q = clamp(prog(t, sp["t0"] + 0.3, sp["t1"]))
        paw(c, x0 + 220, y0 + 320, 1.2, a=a)
        rnd = random.Random(3)
        for k in range(7):
            ph = (q * 1.3 + k / 7) % 1
            bx = x0 + 150 + rnd.uniform(0, 160); by = lerp(y0 + 300, y0 + 90, ph)
            bubble(c, bx + 20 * math.sin(T * 2 + k), by, 26, a=a * (1 - ph))
            if k < 4: germ(c, bx + 20 * math.sin(T * 2 + k), by, 10, a=a * (1 - ph), T=T, face=False)
        soap(c, x0 + 500, y0 + 260, 1.3, a=a)
        label(c, "SOAP LIFTS GERMS OFF", x0 + w / 2, y0 + 420, 34, a=a, col=DGREEN)
    else:
        q = clamp(prog(t, sc["t0"] + 0.2, sc["t1"]))
        cx, cy, r = x0 + w / 2, y0 + 210, 120
        c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * q); c.close_path()
        c.set_source_rgba(*GREEN, a * 0.6); c.fill()
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        label(c, "%d" % int(round(20 * q)), cx, cy + 30, 90, a=a)
        label(c, "SCRUB ABOUT 20 SECONDS", cx, y0 + 410, 34, a=a, col=DGREEN)

# ---------- 6 dim light (dusk)
def _w_dim(c, s):
    bk = during(s, "book")
    if bk: book(c, BX + 150, GY - 200, 0.9)
    _bruno(c, s, look=(1, 0.2) if bk else (-1, 0), pose="present" if bk else None)
    kiki(c, s, KX, look=(1, 0))

def dim_overlay(c, s):
    t = s.t; T = s.T
    ti, lo, od, bl = B_(s, "tired"), B_(s, "lampon"), B_(s, "outdoors"), B_(s, "blur")
    if not (ti["t0"] <= t < bl["t1"] + 3.0): return
    a = win(s, "tired", "blur", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "READING IN THE DARK", NAVY)
    if t < od["t0"]:
        lit = ease(prog(t, lo["t0"] + 0.3, lo["t0"] + 0.9)) if t >= lo["t0"] else 0.0
        book(c, x0 + 220, y0 + 340, 1.2, a=a)
        c.save(); rrect(c, x0 + 8, y0 + 8, w - 16, h - 16, 24); c.clip()
        c.set_source_rgba(0.05, 0.06, 0.18, a * 0.55 * (1 - lit)); c.paint(); c.restore()
        fog = 0.6 * clamp(prog(t, ti["t0"] + 0.5, ti["t0"] + 2.0)) * (1 - lit)
        for sd in (-1, 1): eye_icon(c, x0 + 470 + sd * 70, y0 + 170, 42, a=a, fog=fog)
        label(c, "TIRED EYES" if lit < 0.5 else "BACK TO NORMAL", x0 + 470, y0 + 270, 36, a=a,
              col=(1, 1, 1) if lit < 0.5 else DGREEN)
        label(c, "NO LASTING HARM", x0 + w / 2, y0 + 420, 34, a=a, col=(1, 1, 1) if lit < 0.5 else NAVY)
    elif t < bl["t0"]:
        q = ease(prog(t, od["t0"] + 0.3, od["t0"] + 1.3))
        sun(c, x0 + 140, y0 + 150, T, a=a * 0.9)
        bars(c, x0 + 260, y0 + 330, 360, (("LESS OUTSIDE", 0.8, GREY, None), ("MORE OUTSIDE", 0.55, DGREEN, None)),
             a=a, hmax=190, q=q, size=28)
        label(c, "CHANCE OF SHORT SIGHT", x0 + w / 2, y0 + 420, 32, a=a)
    else:
        q = ease(prog(t, bl["t0"] + 0.4, bl["t0"] + 1.4))
        for k, (dx, sh) in enumerate(((-160, 0.0), (160, 1.0))):       # left: sharp tree, right: blurry tree
            cx, cy = x0 + w / 2 + dx, y0 + 250
            reps = 1 if sh == 0 else 6
            for r in range(reps):
                off = (r - reps / 2) * 7 * q
                ell(c, cx + off, cy - 40, 80, 90); c.set_source_rgba(*GREEN, a / reps * (1 if sh == 0 else 1.6)); c.fill()
                c.rectangle(cx - 14 + off, cy + 40, 28, 70); c.set_source_rgba(*WOOD, a / reps * (1 if sh == 0 else 1.6)); c.fill()
        label(c, "NORMAL", x0 + w / 2 - 160, y0 + 395, 32, a=a)
        label(c, "SHORT-SIGHTED", x0 + w / 2 + 160, y0 + 395, 32, a=a * q, col=RED)

# ---------- 7 apple (day)
def _w_apple(c, s):
    mc = during(s, "munch")
    for k in range(3): food(c, "apple", BX + 260 + 70 * k, GY - 34, 1.0)
    _bruno(c, s, look=(1, 0.2) if mc else (-1, 0), pose="present" if mc else None)
    kiki(c, s, KX, look=(1, 0))

def apple_overlay(c, s):
    t = s.t
    wl, st, rs = B_(s, "wales"), B_(s, "study"), B_(s, "result")
    if not (wl["t0"] <= t < rs["t1"] + 3.0): return
    a = win(s, "wales", "result", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "AN APPLE A DAY", RED)
    if t < st["t0"]:
        q = ease(prog(t, wl["t0"] + 0.2, wl["t0"] + 0.8))
        rrect(c, x0 + 40, y0 + 100, w - 80, 230, 14); c.set_source_rgba(*PAPER, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        label(c, "EAT AN APPLE ON GOING TO BED,", x0 + w / 2, y0 + 170, 28, a=a * q, font="Montserrat")
        label(c, "AND YOU'LL KEEP THE DOCTOR", x0 + w / 2, y0 + 215, 28, a=a * q, font="Montserrat")
        label(c, "FROM EARNING HIS BREAD.", x0 + w / 2, y0 + 260, 28, a=a * q, font="Montserrat")
        label(c, "WALES, 1866", x0 + w / 2, y0 + 400, 40, a=a * q, col=RED)
    elif t < rs["t0"]:
        n = int(clamp(prog(t, st["t0"] + 0.3, st["t0"] + 2.0)) * 80 + 0.0001)
        for k in range(n):
            person(c, x0 + 70 + (k % 16) * 34, y0 + 140 + (k // 16) * 58, 0.7, a=a, col=BLUE if k % 10 else RED)
        label(c, "OVER 8,000 ADULTS (2015)", x0 + w / 2, y0 + 425, 34, a=a)
    else:
        q = ease(prog(t, rs["t0"] + 0.3, rs["t0"] + 1.3))
        for k, (nm, v, col, txt) in enumerate((("DOCTOR VISITS", 0.8, RED, "THE SAME"), ("MEDICINES", 0.72, DGREEN, "A BIT FEWER"))):
            gx = x0 + 40 + k * 300
            bars(c, gx, y0 + 310, 280, (("NO APPLE", 0.8, GREY, None), ("DAILY APPLE", v, col, None)), a=a, hmax=170,
                 q=q, size=24)
            label(c, nm, gx + 140, y0 + 100, 32, a=a)
            label(c, txt, gx + 140, y0 + 405, 32, a=a * q, col=col)

# ---------- 8 wet hair, cold day (tundra)
def _w_cold(c, s):
    T = s.T
    sz = during(s, "sneeze")
    for k in range(18):                                          # falling snow
        rnd = random.Random(k)
        xx = rnd.uniform(0, 2600); yy = (rnd.uniform(0, 900) + T * 60 * rnd.uniform(0.6, 1.2)) % 900
        c.arc(xx, yy, 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    _bruno(c, s, look=(-1, 0), mood="shock" if sz else None, jump=bounce(s, "sneeze", 50, 0.4))
    if sz:
        for k in range(3): drop(c, BX - 40 + 30 * k, GY - 360 - 20 * k, 1.0)
    kiki(c, s, KX, look=(1, 0))

def cold_overlay(c, s):
    t = s.t; T = s.T
    vi, fe, th = B_(s, "virus"), B_(s, "feet"), B_(s, "three")
    if not (vi["t0"] <= t < th["t1"] + 3.0): return
    a = win(s, "virus", "three", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DOES THE COLD GIVE YOU A COLD?", BLUE)
    if t < fe["t0"]:
        n = 1 + int(clamp(prog(t, vi["t0"] + 1.0, vi["t0"] + 3.0)) * 11)
        rnd = random.Random(5)
        for k in range(n):
            gx = x0 + w / 2 if k == 0 else x0 + rnd.uniform(80, w - 80)
            gy = y0 + 220 if k == 0 else y0 + rnd.uniform(90, 330)
            germ(c, gx, gy, 60 if k == 0 else 22, a=a, T=T, col=(GERM, PINK, GOLD, (0.6, 0.7, 1.0))[k % 4])
        label(c, "COLDS COME FROM VIRUSES", x0 + w / 2, y0 + 390, 34, a=a)
        label(c, "OVER 200 KINDS", x0 + w / 2, y0 + 430, 30, a=a, col=RED)
    elif t < th["t0"]:
        q = ease(prog(t, fe["t0"] + 0.2, fe["t0"] + 0.8))
        c.move_to(x0 + 200, y0 + 220); c.line_to(x0 + 460, y0 + 220); c.line_to(x0 + 430, y0 + 380); c.line_to(x0 + 230, y0 + 380)
        c.close_path(); c.set_source_rgba(*ICE, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for k in range(4):
            rrect(c, x0 + 240 + 50 * k, y0 + 236 + 6 * math.sin(T * 2 + k), 36, 30, 6); c.set_source_rgba(1, 1, 1, a * 0.9)
            c.fill_preserve(); c.set_source_rgba(0.45, 0.65, 0.90, a); c.set_line_width(3); c.stroke()
        for sd in (-1, 1):
            rrect(c, x0 + 330 + sd * 45 - 20, y0 + 120, 40, 140, 18); c.set_source_rgba(*SKIN, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        label(c, "20 MINUTES", x0 + w / 2, y0 + 425, 38, a=a * q, col=BLUE)
    else:
        q = ease(prog(t, th["t0"] + 0.3, th["t0"] + 1.3))
        bars(c, x0 + 80, y0 + 330, w - 160, (("ICY FEET", 0.87, BLUE, "29%"), ("WARM FEET", 0.27, GREY, "9%")),
             a=a, hmax=200, q=q, size=28)
        label(c, "GOT COLD SYMPTOMS", x0 + w / 2, y0 + 425, 32, a=a)

# ---------- 9 sleep on it (room)
def _w_sleep(c, s):
    sq = during(s, "squash")
    b = B_(s, "squash")
    p = math.sin(math.pi * prog(s.t, b["t0"] + 0.2, b["t0"] + 1.2)) if sq else 0.0
    pillow(c, BX + 300, GY, 1.0, squash=p)
    _bruno(c, s, look=(1, 0.3) if sq else (-1, 0), pose="point" if sq else None)
    kiki(c, s, KX, look=(1, 0))

def sleep_overlay(c, s):
    t = s.t
    pz, sp, br = B_(s, "puzzle"), B_(s, "split"), B_(s, "bars")
    if not (pz["t0"] <= t < br["t1"] + 3.0): return
    a = win(s, "puzzle", "bars", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "SLEEP ON IT (GERMANY, 2004)", NAVY)
    if t < sp["t0"]:
        q = clamp(prog(t, pz["t0"] + 0.3, pz["t0"] + 2.0))
        digits = "1 4 9 4 4 9 1 9"
        label(c, digits, x0 + w / 2, y0 + 190, 54, a=a)
        label(c, "?", x0 + w / 2, y0 + 310, 110, a=a * q, col=GOLD)
        label(c, "A HIDDEN SHORTCUT", x0 + w / 2, y0 + 410, 36, a=a, col=NAVY)
    elif t < br["t0"]:
        q = ease(prog(t, sp["t0"] + 0.2, sp["t0"] + 0.8))
        pillow(c, x0 + 180, y0 + 260, 0.9, a=a)
        c.arc(x0 + 180, y0 + 120, 40, 0.6, 2 * math.pi - 0.6); c.set_source_rgba(*GOLD, a); c.fill()
        sun_y = y0 + 150
        sun(c, x0 + 480, sun_y, s.T, a=a * q * 0.6)
        label(c, "SLEPT", x0 + 180, y0 + 360, 40, a=a, col=NAVY)
        label(c, "STAYED AWAKE", x0 + 480, y0 + 360, 40, a=a * q, col=GREY)
    else:
        q = ease(prog(t, br["t0"] + 0.4, br["t0"] + 1.6))
        bars(c, x0 + 80, y0 + 340, w - 160, (("SLEPT", 0.6 / 0.65, NAVY, "60%"), ("STAYED AWAKE", 0.22 / 0.65, GREY, "22%")),
             a=a, hmax=230, q=q, size=28)
        label(c, "FOUND THE SHORTCUT", x0 + w / 2, y0 + 425, 32, a=a)

# ---------- outro (room)
def _w_outro(c, s):
    t = s.t
    bd, ch = B_(s, "bed"), B_(s, "cheer")
    if t >= bd["t0"]:
        pillow(c, BX + 300, GY, 1.0, a=pop(s, "bed"))
    ch_on = t >= ch["t0"]
    _bruno(c, s, look=(-1, 0), pose="both_up" if ch_on else None, mood="panic" if ch_on else None,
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

WORLD = {"intro": w_intro, "face": simple_world(_w_face), "tv": simple_world(_w_tv), "swim": simple_world(_w_swim),
         "sugar": simple_world(_w_sugar), "hands": simple_world(_w_hands), "dim": simple_world(_w_dim),
         "apple": simple_world(_w_apple), "cold": simple_world(_w_cold), "sleep": simple_world(_w_sleep),
         "outro": simple_world(_w_outro)}

def mom_overlays(c, s):
    f = {"face": face_overlay, "tv": tv_overlay, "swim": swim_overlay, "sugar": sugar_overlay, "hands": hands_overlay,
         "dim": dim_overlay, "apple": apple_overlay, "cold": cold_overlay, "sleep": sleep_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno pulling his monster face next to a big grimace disc: STUCK FOREVER?!"""
    T = 1.0
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "town", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    IZ.dog(c, 1250, GY, s=1.0, t=T, mood="panic", look=(-1, 0), pose="both_up")
    IZ.parrot(c, 1650, GY, s=0.95, t=T, mood="shock", look=(-1, 0), pose="point", flip=True)
    c.restore()
    E.paint_layer(c, "town", "front", camx, zoom)
    big_text(c, "STUCK", 420, 290, 180, fill=(1, 1, 1), sw=20)
    big_text(c, "FOREVER?!", 470, 480, 150, fill=(1.0, 0.82, 0.25), sw=20)
    c.save(); c.translate(500, 610); c.rotate(math.radians(-4))
    big_text(c, "9 MOM SAYINGS TESTED", 0, 0, 62, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("A STUCK FACE?", "face"), ("TOO CLOSE TO THE TV?", "tv"), ("SWIM AFTER LUNCH?", "swim"),
             ("A SUGAR RUSH?", "sugar"), ("READING IN THE DARK?", "dim"), ("AN APPLE A DAY?", "apple")]
E.MONTAGE_ART = montage_mom
E.TITLE_SUB = "Mom sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = mom_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "face", "warn", "worry", "montage", "title", "card", "guess", "stamp", "idiom", "pull", "muscles",
             "never", "lines", "smile", "close", "tired", "focus", "xray", "flat", "sandwich", "blood", "checked", "full",
             "zoom", "review", "sneaky", "heads", "fun", "paws", "germs", "cut", "soap", "scrub", "follow", "book",
             "lampon", "outdoors", "blur", "munch", "wales", "study", "result", "sneeze", "virus", "feet", "three",
             "squash", "puzzle", "split", "bars", "board_fill", "bed", "cheer", "end")
E.TEXTS = dict(
    title="Will Your Face Really Get Stuck That Way? Mom Sayings Put to the Test 😝",
    hook=("Will your face really get stuck that way? Do you really have to wait 30 minutes after lunch before you swim? "
          "Does sugar make kids wild? Kiki and Bruno put nine things moms and dads always say to the test. Guess along "
          "and keep score: how many will you get right?"),
    facts=("Every fact is checked: eye doctors on sitting close to the TV and reading in dim light (American Academy of "
           "Ophthalmology), the 1967 X-ray colour TVs, the American Red Cross review on eating before swimming, the 1995 "
           "review of 16 sugar studies (JAMA) and the 1994 sugar-expectation study, handwashing and illness (US CDC), "
           "outdoor time and short sight in children, the 1866 Welsh apple proverb and the 2015 apple study (JAMA "
           "Internal Medicine), the 2005 Cardiff cold-feet study (Family Practice), and the 2004 'Sleep inspires "
           "insight' study (Nature)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #parenting",
    tags=["idiom zoo", "mom sayings", "idioms", "english idioms", "learn english", "face stuck that way",
          "sitting too close to the tv", "swimming after eating", "sugar rush", "wash your hands", "reading in the dark",
          "an apple a day", "wet hair cold", "sleep on it", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
