# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Feb 10 2027) - "Can Your Heart Really Skip a Beat? Love Sayings Put to the Test"
(1920x1080, 30 fps). Valentine's week: warm and funny, never soppy. Bruno is making a Valentine card for the thing he
loves most (sausages); every saying resolves with a true payoff and the idiom it lives on in.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative; checked Dec 2026):
 1 Your heart can skip a beat: the heartbeat starts in its own pacemaker (the sinoatrial node); an extra, early beat
   (an ectopic or premature beat) can sneak in, then a short pause while the heart resets, then a stronger beat. That
   pause + thump is the "skip". Very common, usually harmless; adrenaline, excitement and caffeine can set them off
   (NHS / British Heart Foundation on palpitations and ectopic beats). Nothing is really skipped.  -> MOSTLY TRUE
 2 Love is blind: Bartels & Zeki (University College London, NeuroImage 2004): looking at a loved one's photo
   switched on reward areas and turned DOWN areas linked to negative emotion and to judging other people.  -> MOSTLY TRUE
 3 A real heart is shaped like a valentine heart: no; it is a muscular, cone-shaped pump about the size of a fist,
   with four chambers; nobody knows for sure where the symbol's shape came from.              -> MYTH
 4 "Head over heels" used to mean upside down: the older form was "heels over head" (a tumble, upside down);
   it flipped to "head over heels" in the 1700s, and only later came to mean "madly in love" (Etymonline;
   Merriam-Webster).                                                                          -> TRUE
 5 Opposites attract: for magnets, yes; for people, couples are mostly alike. Horwitz, Balbona, Paulich & Keller,
   Nature Human Behaviour 2023 (199 studies + UK Biobank, 133 traits): partners were similar on most traits and
   "opposite" on very few.                                                                     -> MYTH
 6 Love at first sight: Zsok et al., Personal Relationships 2017 (University of Groningen): people who said they
   felt it rated the other person as much more attractive, but not higher on closeness, commitment or passion. Strong
   attraction at first sight, not love.                                                        -> MOSTLY MYTH
 7 Looking into a dog's eyes makes you both feel loved: Nagasawa et al., Science 2015 (Azabu University, Japan):
   after owners and dogs gazed at each other, oxytocin rose in BOTH the owners and the dogs.  -> TRUE
 8 A hug can help keep you healthy: Cohen et al., Psychological Science 2015 (Carnegie Mellon): 404 adults, then
   exposed to a cold virus; those who got more hugs had milder illness (hugs explained about a third of the
   protective effect of social support).                                                       -> MOSTLY TRUE
 9 Penguins give pebbles to the one they love: Adélie and gentoo penguins build nests of pebbles; males bring
   pebbles to their partner during courtship, and pebbles are so precious that some penguins steal them from
   neighbours' nests.                                                                          -> TRUE
No voiced grunts or interjections: every line is a real sentence; beats, pops and squeaks are SFX.

  python film_love_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, drop, heart, heart_path, win, food, RED

SLUG = "IdiomZoo_Love_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: does money really burn a hole in your pocket?"
PINK = (1.00, 0.62, 0.74)
GOLD = (1.0, 0.86, 0.3)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, what are you making?", "sly", pad=0.2),
        B("A Valentine card, for the thing I love most in the whole wide world.", "excited", act="showcard", pad=0.2),
        K("That's so sweet. Who is it for?", "happy", pad=0.1),
        B("Someone very special. Someone I think about all day long.", "happy", pad=0.1),
        B("Sausages!", "excited", act="reveal", pad=0.4),
        K("Of course it is. Well, it's Valentine's week, so today we're putting nine love sayings to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="skip", set="room", music="Life_of_Riley", n=1, chapter="1. Skip a beat",
         saying="YOUR HEART CAN REALLY SKIP A BEAT", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. Your heart can really skip a beat. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! My heart never stops. It's a very hard-working heart.", "happy", pad=0.2),
        A("ring", 1.6),
        B("A parcel! It smells like sausages! My heart just skipped a beat!", "excited", act="skipped", pad=0.2),
        K("Your heart has its own little pacemaker. It sends out a tiny electric signal for every beat.", "wise",
          act="pacer", chip="THE HEART'S OWN PACEMAKER"),
        K("But sometimes an extra beat sneaks in early, especially when you're excited.", "wise",
          act="early", chip="AN EXTRA, EARLY BEAT"),
        K("Then the heart takes a tiny pause to reset, and the next beat comes extra strong. That pause and thump is the skip you feel.",
          "happy", act="pause", chip="A PAUSE, THEN A THUMP"),
        K("It's very common, and usually harmless. Nothing is really skipped. It just feels that way.", "wise",
          chip="USUALLY HARMLESS"),
        K("Coffee, a big fright, or a lovely surprise can all set off these extra beats.", "happy",
          chip="EXCITEMENT CAN SET THEM OFF"),
        B("So my heart did a little dance for the sausages.", "happy", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So when your heart skips a beat, you suddenly feel very excited, or a bit scared.", "wise", act="idiom",
          idiom=("my heart skipped a beat", "I suddenly felt very excited or scared")),
        A("out", 0.9),
    ]),
    dict(key="blind", set="meadow", music="Monkeys_Spinning_Monkeys", n=2, chapter="2. Love is blind",
         saying="LOVE IS BLIND", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. Love is blind. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I can see perfectly. Look, here's Mister Squeaky, my favourite toy. Isn't he beautiful?", "excited",
          act="toy", pad=0.2),
        K("Bruno, he's chewed, he's soggy, and he's missing an ear.", "sly", act="look"),
        B("He's perfect.", "happy", act="hug", pad=0.3),
        K("In two thousand and four, scientists in London scanned people's brains while they looked at photos of the person they loved.",
          "wise", act="scan", chip="2004: THE BRAIN SCAN STUDY"),
        K("Parts of the brain linked to reward lit up. But parts we use to judge other people went quiet.", "wise",
          act="quiet", chip="JUDGING GOES QUIET"),
        K("It's as if the brain turns down its inner critic whenever it looks at someone it loves.", "happy"),
        K("So love doesn't make you blind. But it does make you less likely to notice faults.", "happy",
          chip="FEWER FAULTS NOTICED"),
        B("Mister Squeaky has no faults.", "happy", act="squeeze", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So love is blind means people in love don't see each other's faults.", "wise", act="idiom",
          idiom=("love is blind", "people in love don't see each other's faults")),
        A("out", 0.9),
    ]),
    dict(key="shape", set="kitchen", music="Fluffing_a_Duck", n=3, chapter="3. The heart shape",
         saying="A REAL HEART IS SHAPED LIKE A VALENTINE HEART", board="A REAL HEART LOOKS LIKE A VALENTINE HEART",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number three. A real heart is shaped like a valentine heart. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm baking heart cookies, and every heart I've ever seen looks like this.", "excited", act="cookies", pad=0.2),
        K("Every heart on a card, maybe. Let's look at a real one.", "sly", act="real"),
        K("Your real heart is a strong muscle, about the size of your fist, shaped more like a cone.", "wise",
          act="fist", chip="ABOUT THE SIZE OF YOUR FIST"),
        K("Inside are four rooms, called chambers. They squeeze in turn and pump blood all around your body.", "wise",
          act="chambers", chip="FOUR CHAMBERS"),
        K("And it beats about a hundred thousand times, every single day.", "happy", chip="ABOUT 100,000 BEATS A DAY"),
        K("Nobody knows for sure where the cute heart shape came from. But it isn't a picture of the real thing.", "happy",
          chip="A SYMBOL, NOT A PICTURE"),
        B("I'm still making heart cookies.", "happy", act="bite", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when you do something with all your heart, you do it completely and sincerely.", "wise", act="idiom",
          idiom=("with all my heart", "completely and sincerely")),
        A("out", 0.9),
    ]),
    dict(key="heels", set="town", music="Life_of_Riley", n=4, chapter="4. Head over heels",
         saying="'HEAD OVER HEELS' USED TO MEAN UPSIDE DOWN", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number four. 'Head over heels' used to mean upside down. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It means you're so in love you do a somersault. Watch!", "excited", act="flip", pad=0.1),
        A("tumble", 1.8),
        K("Bruno, think about it. Your head is always over your heels. That's just standing up!", "sly", act="stand"),
        K("That's the funny thing. More than six hundred years ago, people said heels over head. It meant tumbling upside down.",
          "wise", act="old", chip="FIRST: HEELS OVER HEAD"),
        K("In the seventeen hundreds, the words got flipped around, and it became head over heels, still meaning upside down.",
          "wise", act="flipped", chip="THEN: HEAD OVER HEELS"),
        K("Later still, it came to mean falling madly in love, as if love turns you upside down.", "happy",
          act="love", chip="LATER: MADLY IN LOVE"),
        B("So I was right, just upside down.", "happy", act="dizzy", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So head over heels in love means completely in love.", "wise", act="idiom",
          idiom=("head over heels in love", "completely in love")),
        A("out", 0.9),
    ]),
    dict(key="opposites", set="room", music="Quirky_Dog", n=5, chapter="5. Opposites attract",
         saying="OPPOSITES ATTRACT", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number five. Opposites attract. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("magnets", 1.8),
        B("True! Look, these two magnets are opposites, and they snap together.", "excited", act="snap", pad=0.2),
        K("For magnets, yes. A north pole and a south pole pull together. But what about people?", "sly", act="poles"),
        K("In twenty twenty-three, scientists put together the results of almost two hundred studies of couples.", "wise",
          act="study", chip="2023: ALMOST 200 STUDIES"),
        K("They checked more than a hundred things, like interests, habits and beliefs. For most of them, couples were alike.",
          "wise", act="alike", chip="MOSTLY ALIKE"),
        K("Real opposites were rare. When it comes to people, alike attracts.", "happy", chip="ALIKE ATTRACTS"),
        B("That's why I like you, Kiki. We both love snacks.", "happy", act="snack", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So birds of a feather flock together means people who are alike stick together.", "wise", act="idiom",
          idiom=("birds of a feather flock together", "people who are alike stick together")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="sight", set="town", music="Sneaky_Snitch", n=6, chapter="6. Love at first sight",
         saying="LOVE AT FIRST SIGHT IS REAL LOVE", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Love at first sight is real love. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("stall", 1.6),
        B("A sausage stand! I've never seen it before, and I already love it. That's love at first sight!", "excited",
          act="smitten", pad=0.2),
        K("Scientists in the Netherlands tested this. They asked people about their feelings the moment they met someone new.",
          "wise", act="survey", chip="THE FIRST-MEETING STUDY"),
        K("People who said it was love at first sight mostly found the other person very attractive.", "wise",
          act="meters", chip="STRONG ATTRACTION"),
        K("But they didn't feel more closeness or caring. That kind of love takes time to grow.", "happy",
          chip="REAL LOVE TAKES TIME"),
        B("So it's not love yet. It's a very strong sausage crush.", "happy", act="crush", pad=0.2),
        B("I'll get to know this sausage stand slowly. Over a long lunch.", "happy", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So love at first sight means falling for someone the moment you see them.", "wise", act="idiom",
          idiom=("love at first sight", "falling for someone the moment you see them")),
        A("out", 0.9),
    ]),
    dict(key="puppy", set="room", music="Carefree", n=7, chapter="7. Puppy eyes",
         saying="LOOKING INTO A DOG'S EYES MAKES YOU BOTH FEEL LOVED", board="A DOG'S GAZE MAKES YOU BOTH FEEL LOVED",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. Looking into a dog's eyes makes you both feel loved. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("gaze", 2.0),
        B("I'm not saying anything. I'm just looking at you, Kiki.", "happy", act="eyes", pad=0.2),
        K("In twenty fifteen, scientists in Japan asked dog owners to look into their dogs' eyes.", "wise",
          act="japan", chip="2015: THE GAZE STUDY"),
        K("Afterwards, both the owners and the dogs had more oxytocin, a chemical linked to feeling close and loved.", "wise",
          act="oxy", chip="OXYTOCIN UP IN BOTH"),
        K("And the longer a dog gazed at its owner, the bigger the boost for the owner.", "happy", chip="LONGER GAZE, BIGGER BOOST"),
        K("It's the same chemical that helps parents bond with a new baby.", "happy", chip="THE BONDING CHEMICAL"),
        B("So when I look at you, we both feel the love.", "excited", act="beam", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("And puppy love means a young person's sweet first crush.", "wise", act="idiom",
          idiom=("puppy love", "a young person's sweet first crush")),
        A("out", 0.9),
    ]),
    dict(key="hug", set="river", music="Wallpaper", n=8, chapter="8. A good hug",
         saying="A HUG CAN HELP KEEP YOU HEALTHY", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. A hug can help keep you healthy. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("splash", 1.6),
        B("My ball fell in the river. This is the worst day ever.", "sad", act="mope", pad=0.2),
        K("Come here, Bruno.", "happy", act="hug", pad=0.6),
        K("In twenty fifteen, scientists in America asked four hundred adults how often they got hugs.", "wise",
          act="study", chip="2015: THE HUG STUDY"),
        K("Then they gave them a common cold virus, on purpose. People who got more hugs had milder colds.", "wise",
          act="colds", chip="MORE HUGS, MILDER COLDS"),
        K("People who felt cared for were also less likely to get sick when life was stressful.", "wise"),
        K("A hug isn't a cure. But feeling cared for seems to help your body cope with stress and germs.", "happy",
          chip="CARE HELPS YOU COPE"),
        B("I feel better already. Can I have another one?", "happy", act="again", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So a shoulder to cry on is someone who listens and comforts you.", "wise", act="idiom",
          idiom=("a shoulder to cry on", "someone who listens and comforts you")),
        A("out", 0.9),
    ]),
    dict(key="pebble", set="tundra", music="Investigations", n=9, chapter="9. The pebble",
         saying="PENGUINS GIVE PEBBLES TO THE ONE THEY LOVE", verdict="TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. Penguins give pebbles to the one they love. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nobody wants a pebble. A sausage, maybe.", "happy", pad=0.1),
        A("waddle", 2.2),
        B("He's giving me a pebble!", "shock", act="gift", pad=0.2),
        K("Some penguins, like Adélie and gentoo penguins, build their nests out of pebbles.", "wise",
          act="nest", chip="NESTS MADE OF PEBBLES"),
        K("When a male finds a partner, he brings her pebbles for their nest, one at a time.", "wise",
          act="bring", chip="A PEBBLE FOR HIS PARTNER"),
        K("Good pebbles are so precious that some penguins even steal them from their neighbours' nests.", "happy",
          act="steal", chip="PEBBLE THIEVES!"),
        K("So a smooth, shiny pebble is a very romantic present, if you're a penguin.", "sly"),
        B("I'll keep it forever.", "happy", act="keep", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("And to pop the question means to ask someone to marry you.", "wise", act="idiom",
          idiom=("pop the question", "to ask someone to marry you")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, three mostly true, two myths, and one mostly myth. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got three.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I changed my mind. This card is for you.", "happy", act="give"),
        K("Bruno, that's lovely. But it says sausages on it.", "sly", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "showcard": [("sparkle", 0.2, 0.6)], "reveal": [("boing", 0.1, 0.5)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "ring": [("bell", 0.2, None), ("heartbeat_skip", 0.9, None)], "early": [("heartbeat_skip", 0.6, None)],
    "toy": [("squeak_toy", 0.6, None)], "hug": [("sparkle", 0.3, 0.6)], "squeeze": [("squeak_toy", 0.3, None)],
    "cookies": [("plop", 0.4, None), ("plop", 0.8, None)], "bite": [("crunch", 0.2, None)],
    "flip": [("whoosh", 0.4, 0.5)], "tumble": [("whoosh", 0.1, 0.6), ("bump", 1.2, None)], "dizzy": [("sparkle", 0.1, 0.6)],
    "magnets": [("swish", 0.4, None), ("click", 1.2, None)], "snap": [("click", 0.3, None)],
    "stall": [("sparkle", 0.4, 0.8)], "smitten": [("heartbeat", 0.0, 2.0)],
    "gaze": [("sparkle", 0.6, 0.8)], "oxy": [("sparkle", 0.6, 0.6)],
    "splash": [("splash", 0.6, 0.8)], "mope": [("dundun", 0.0, None)],
    "waddle": [("tick2", 0.2 + 0.35 * i, None) for i in range(5)], "gift": [("plop", -0.3, None)],
    "steal": [("swish", 1.2, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "give": [("sparkle", 0.3, 0.6)],
    "end": [("ding", 0.2, None)],
}


def sfx(kind, dur=None):
    SR = E.SR
    if kind in ("heartbeat", "heartbeat_skip"):        # lub-dub; "skip" = two beats, an early one, a pause, a big thump
        d = dur or (2.0 if kind == "heartbeat" else 2.4); n = int(SR * d); t = np.arange(n) / SR; x = np.zeros(n)
        times = ([0.0, 0.6, 1.2, 1.8] if kind == "heartbeat" else [0.0, 0.7, 1.05, 2.0])
        gains = ([1.0, 1.0, 1.0, 1.0] if kind == "heartbeat" else [1.0, 0.6, 0.0, 1.5])
        for st, g in zip(times, gains):
            if st >= d - 0.15 or g == 0: continue
            for off, gg in ((0.0, 1.0), (0.17, 0.7)):
                tt = t - st - off; m = tt >= 0
                x += m * np.sin(2 * np.pi * 55 * t) * np.exp(-np.clip(tt, 0, None) * 30) * g * gg
        return (x * 0.5).astype(np.float32)
    return BS.sfx(kind, dur)


# ================================================================== props (world space unless noted)
def valentine(c, x, y, s=1.0, rot=0.0, a=1.0, txt="SAUSAGES"):
    """Bruno's hand-made card: a red heart on cream card, with a sausage drawn on it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -110, -140, 220, 260, 18); c.set_source_rgba(1.0, 0.96, 0.88, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    heart(c, 0, -40, 70, col=RED, a=a)
    food(c, "sausage", 0, -40, 0.55)
    c.select_font_face("Anton"); c.set_font_size(30); ext = c.text_extents(txt)
    c.move_to(-ext.x_advance / 2, 92); c.set_source_rgba(*RED, a); show(c, txt)
    c.restore()

def squeaky(c, x, y, s=1.0, sq=0.0):
    """Mister Squeaky: a chewed, one-eared rubber toy."""
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.15 * sq), s * (1 - 0.18 * sq))
    ell(c, 0, 0, 60, 52); fill_stroke(c, (0.98, 0.78, 0.30), lw=5)
    ell(c, -36, -46, 18, 24); fill_stroke(c, (0.98, 0.78, 0.30), lw=5)          # one ear (the other is chewed off)
    c.move_to(30, -40); c.line_to(38, -50); c.line_to(44, -38); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for dx in (-18, 18):
        c.arc(dx, -6, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    for (px, py) in ((-30, 26), (10, 34), (34, 14)):                               # chew marks
        c.move_to(px, py); c.line_to(px + 8, py + 6); c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.stroke()
    c.restore()

def cookie(c, x, y, s=1.0, bite=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if bite > 0: c.push_group()                                   # bite is cleared inside the group only
    heart_path(c, 0, 0, 40); c.set_source_rgb(0.86, 0.62, 0.36); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    heart_path(c, 0, 2, 30); c.set_source_rgb(0.98, 0.55, 0.65); c.fill()
    if bite > 0:
        c.arc(34, -26, 26 * bite, 0, 2 * math.pi); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
        c.pop_group_to_source(); c.paint()
    c.restore()

def tray(c, x, y, n=4, bite=0.0):
    rrect(c, x - 200, y - 14, 400, 28, 10); fill_stroke(c, (0.75, 0.78, 0.82), lw=5)
    for i in range(n):
        cookie(c, x - 150 + 100 * i, y - 46, 0.9, bite=bite if i == n - 1 else 0.0)

def real_heart(c, x, y, s=1.0, a=1.0, beat=0.0, labels=False):
    """A simple anatomical heart: cone-shaped muscle, aorta arch and vessels; optional four-chamber lines."""
    c.save(); c.translate(x, y); k = s * (1 + 0.06 * beat); c.scale(k, k)
    c.move_to(-30, -110); c.curve_to(-34, -170, 50, -180, 52, -120); c.line_to(30, -112)          # aorta arch
    c.set_source_rgba(0.90, 0.35, 0.35, a); c.set_line_width(26); c.stroke()
    c.move_to(-60, -100); c.line_to(-70, -160); c.set_source_rgba(0.40, 0.55, 0.85, a); c.set_line_width(22); c.stroke()
    c.move_to(-90, -80); c.curve_to(-140, -10, -80, 90, 10, 140)                                    # body: a lopsided cone
    c.curve_to(70, 90, 110, 10, 90, -70); c.curve_to(70, -120, -60, -130, -90, -80); c.close_path()
    g = cairo.LinearGradient(-100, -100, 100, 140)
    g.add_color_stop_rgba(0, 0.88, 0.36, 0.36, a); g.add_color_stop_rgba(1, 0.66, 0.16, 0.22, a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.move_to(-10, -100); c.curve_to(20, -30, 10, 40, 30, 110); c.set_source_rgba(0.95, 0.80, 0.45, 0.8 * a); c.set_line_width(6); c.stroke()
    if labels:
        c.move_to(-110, -20); c.line_to(95, -20); c.move_to(-5, -110); c.line_to(0, 130)
        c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(4); c.set_dash([10, 8]); c.stroke(); c.set_dash([])
    c.restore()

def door(c, x, op=0.0):
    rrect(c, x - 110, GY - 470, 220, 470, 10); fill_stroke(c, (0.62, 0.42, 0.28), lw=7)
    c.arc(x + 70, GY - 230, 12, 0, 2 * math.pi); c.set_source_rgb(*GOLD); c.fill()
    if op > 0:
        rrect(c, x - 110, GY - 470, 220 * op, 470, 10); c.set_source_rgba(0.95, 0.92, 0.80, 0.9); c.fill()

def parcel(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -70, 160, 120, 10); fill_stroke(c, (0.82, 0.66, 0.44), lw=6)
    c.move_to(0, -70); c.line_to(0, 50); c.move_to(-80, -10); c.line_to(80, -10); c.set_source_rgb(0.80, 0.20, 0.25); c.set_line_width(10); c.stroke()
    c.restore()

def magnet(c, x, y, s=1.0, rot=0.0, flip=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (-1 if flip else 1), s)
    rrect(c, -90, -36, 90, 72, 8); fill_stroke(c, (0.90, 0.25, 0.25), lw=5)
    rrect(c, 0, -36, 90, 72, 8); fill_stroke(c, (0.25, 0.45, 0.90), lw=5)
    c.select_font_face("Anton"); c.set_font_size(40)
    for lab, lx in (("N", -45), ("S", 45)):
        ext = c.text_extents(lab); c.save(); c.translate(lx, 0); c.scale(-1 if flip else 1, 1)
        c.move_to(-ext.x_advance / 2, 14); c.set_source_rgb(1, 1, 1); show(c, lab); c.restore()
    c.restore()

def stall(c, x, a=1.0):
    """A sausage stand with a striped awning and a little heart sign."""
    rrect(c, x - 200, GY - 230, 400, 230, 14); fill_stroke(c, (0.98, 0.92, 0.80), lw=7)
    for i in range(8):
        c.move_to(x - 220 + 55 * i, GY - 360); c.line_to(x - 220 + 55 * (i + 1), GY - 360); c.line_to(x - 220 + 55 * (i + 1), GY - 300)
        c.line_to(x - 220 + 55 * i, GY - 300); c.close_path(); c.set_source_rgb(*((0.90, 0.25, 0.30) if i % 2 else (1, 1, 1))); c.fill()
    c.rectangle(x - 220, GY - 360, 440, 60); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for dx in (-190, 190):
        c.move_to(x + dx, GY - 300); c.line_to(x + dx, GY - 230); c.set_line_width(10); c.stroke()
    for i in range(4): food(c, "sausage", x - 120 + 80 * i, GY - 190, 0.45)
    heart(c, x, GY - 420, 36)

def penguin(c, x, y, s=1.0, t=0.0, waddle=0.0, look=(-1, 0), flip=False, peb=False):
    c.save(); c.translate(x, y); c.rotate(0.10 * math.sin(t * 8) * waddle); c.scale(s * (-1 if flip else 1), s)
    ell(c, 0, -130, 78, 130); fill_stroke(c, (0.12, 0.14, 0.20), lw=6)                   # body
    ell(c, 0, -110, 56, 100); c.set_source_rgb(1, 1, 1); c.fill()                         # belly
    ell(c, 0, -270, 58, 54); fill_stroke(c, (0.12, 0.14, 0.20), lw=6)                     # head
    for sx in (-1, 1):                                                                    # gentoo white patch over each eye
        ell(c, sx * 26, -288, 16, 9); c.set_source_rgb(1, 1, 1); c.fill()
        c.arc(sx * 22 + look[0] * 4, -270, 9, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        c.arc(sx * 22 + look[0] * 7, -270 + look[1] * 3, 4.5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-60 * 0 - 14, -258); c.line_to(-62, -246); c.line_to(-12, -240); c.close_path()   # orange beak, facing left
    fill_stroke(c, (1.0, 0.45, 0.15), lw=4)
    for sx in (-1, 1):                                                                    # flippers
        c.save(); c.translate(sx * 70, -170); c.rotate(sx * (0.3 + 0.15 * math.sin(t * 8) * waddle))
        ell(c, 0, 50, 18, 62); fill_stroke(c, (0.12, 0.14, 0.20), lw=5); c.restore()
    for sx in (-1, 1):
        ell(c, sx * 30, -4, 30, 12); fill_stroke(c, (1.0, 0.55, 0.20), lw=4)
    if peb:
        ell(c, -58, -240, 14, 11); fill_stroke(c, (0.62, 0.62, 0.66), lw=3)
    c.restore()

def pebble(c, x, y, s=1.0, col=(0.62, 0.62, 0.66)):
    ell(c, x, y, 16 * s, 12 * s); fill_stroke(c, col, lw=3)

def nest(c, x, y, n=14):
    rng = random.Random(3)
    for i in range(n):
        ang = i / n * 2 * math.pi
        pebble(c, x + 110 * math.cos(ang) + rng.uniform(-8, 8), y + 26 * math.sin(ang), 1.2,
               col=(0.55 + rng.uniform(-0.05, 0.08),) * 3)

def hearts_float(c, x, y, T, n=5, a=1.0, spread=120):
    for i in range(n):
        ph = (T * 0.5 + i / n) % 1
        heart(c, x + spread * math.sin(i * 2.3 + T) * 0.6, y - 240 * ph, 18 + 6 * (i % 3), col=PINK, a=a * (1 - ph))

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]


# ================================================================== scenes
# ---------- intro (day)
def w_intro(c, s):
    t = s.t; rv = B_(s, "reveal")
    zoom = 1.12 - 0.12 * ease(prog(t, 0, 2.2))
    zoom += 0.08 * ease(prog(t, rv["t0"], rv["t0"] + 0.3)) * (1 - ease(prog(t, rv["t1"], rv["t1"] + 0.6)))
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    sc_, rv = B_(s, "showcard"), B_(s, "reveal")
    bob = dog_bob(s, mouth(s, "bruno"))
    show_ = t >= sc_["t0"]
    bruno(c, s, BX, look=(-1, 0), pose="present" if show_ else None)
    if not show_:                                                  # bent over his work: crayons and the card on the grass
        valentine(c, BX + 200, GY - 40, 0.55, rot=-1.3)
    else:
        k = back(prog(t, sc_["t0"], sc_["t0"] + 0.5))
        valentine(c, BX + 150, GY - 250 + bob, 0.85 * k, rot=-0.08 + 0.03 * math.sin(T * 2))
    if t >= rv["t0"]:
        hearts_float(c, BX + 150, GY - 420, T, a=1 - ease(prog(t, rv["t1"] + 1.0, rv["t1"] + 2.0)))
    kiki(c, s, KX, look=(1, 0))

def montage_love(c, who, T):
    if who == "skip":
        k = 1 + 0.12 * max(0, math.sin(T * 9)); c.save(); c.translate(W / 2, 640); c.scale(k, k); heart(c, 0, 0, 220); c.restore()
    elif who == "shape":
        heart(c, W / 2 - 230, 660, 150); real_heart(c, W / 2 + 230, 700, 1.25, beat=max(0, math.sin(T * 6)))
    elif who == "heels":
        c.save(); c.translate(W / 2, 640); c.rotate(math.pi + 0.3 * math.sin(T * 2))
        IZ.dog(c, 0, 250, s=0.9, t=T, mood="excited", look=(1, 0), pose="both_up"); c.restore()
    elif who == "magnets":
        g = 40 + 60 * (0.5 + 0.5 * math.sin(T * 3))
        magnet(c, W / 2 - 150 - g, 660, 1.6); magnet(c, W / 2 + 150 + g, 660, 1.6)
    elif who == "puppy":
        IZ.dog(c, W / 2, 940, s=1.25, t=T, mood="happy", look=(0, -0.3), pose="rest")
        hearts_float(c, W / 2, 480, T, n=6)
    else:
        nest(c, W / 2, 900); penguin(c, W / 2, 900, 1.4, T, peb=True)

# ---------- 1 skip a beat (room, a door and a parcel)
DOORX = 1580
def w_skip(c, s):
    t = s.t; rg = B_(s, "ring")
    k = ease(prog(t, rg["t0"], rg["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "pacer")["t0"], B_(s, "pacer")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 180 * k, 1.0 + 0.08 * k)
    return camx, zoom, lambda: _w_skip(c, s)

def _w_skip(c, s):
    t = s.t; T = s.T
    rg, sk = B_(s, "ring"), B_(s, "skipped")
    op = ease(prog(t, rg["t0"] + 0.5, rg["t0"] + 1.1)) * (1 - ease(prog(t, rg["t1"] + 0.2, rg["t1"] + 0.8)))
    door(c, DOORX, op)
    if rg["t0"] + 0.4 <= t < rg["t0"] + 0.9:                      # ring! a little bell burst at the door
        label(c, "DING DONG!", DOORX, GY - 520, 54, col=RED)
    if t >= rg["t0"] + 0.9:
        parcel(c, lerp(DOORX, BX + 240, ease(prog(t, rg["t0"] + 0.9, rg["t0"] + 1.5))), GY - 50, 1.0)
    excited = sk["t0"] - 0.6 <= t < sk["t1"]
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(1, 0) if t >= rg["t0"] else (-1, 0), mood=s.cur["mood"] if s.cur["who"] == "bruno" else ("excited" if excited else None))
    if excited:                                                   # his heart: beat, beat, early beat... pause... THUMP
        ph = (t - (sk["t0"] - 0.6)) % 2.4
        k = 1.0
        for st, g in ((0.0, 0.12), (0.7, 0.08), (2.0, 0.35)):
            if st <= ph < st + 0.25: k = 1 + g * math.sin(math.pi * (ph - st) / 0.25)
        c.save(); c.translate(BX + 10, GY - 160 + bob); c.scale(k, k); heart(c, 0, 0, 40); c.restore()
    kiki(c, s, KX, look=(1, 0))

def ecg(c, x0, y0, w, a, early=False, pause=False, T=0.0, col=RED):
    """A heartbeat trace: regular spikes; early=True adds an early beat, pause=True a longer gap and a tall beat."""
    beats = [0.06, 0.24, 0.42]
    if early: beats += [0.53]
    nxt = 0.80 if pause else 0.60
    beats += [nxt, nxt + 0.18 if nxt + 0.18 < 0.98 else 0.97]
    c.move_to(x0, y0)
    for i in range(240):
        f = i / 239; xx = x0 + w * f; yy = y0
        for j, b in enumerate(beats):
            d = f - b
            amp = 1.0 if not (pause and abs(b - nxt) < 1e-6) else 1.4
            if early and abs(b - 0.53) < 1e-6: amp = 0.7
            if 0 <= d < 0.012: yy = y0 - 90 * amp * (d / 0.012)
            elif 0.012 <= d < 0.024: yy = y0 - 90 * amp * (1 - (d - 0.012) / 0.012) + 30 * amp * ((d - 0.012) / 0.012)
            elif 0.024 <= d < 0.034: yy = y0 + 30 * amp * (1 - (d - 0.024) / 0.01)
        c.line_to(xx, yy)
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    return beats, nxt

def skip_overlay(c, s):
    t = s.t; T = s.T
    pc, ea, pa = B_(s, "pacer"), B_(s, "early"), B_(s, "pause")
    if not (pc["t0"] <= t < pa["t1"] + 0.3): return
    a = win(s, "pacer", "pause")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="YOUR HEARTBEAT", tagcol=RED, dark=True)
    if t < ea["t0"]:                                              # the pacemaker: a spark in the top right of the heart
        real_heart(c, x0 + 200, y0 + 270, 0.95, a=a, beat=max(0, math.sin(T * 7)))
        q = (T * 1.2) % 1
        c.arc(x0 + 170, y0 + 170, 10 + 30 * q, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a * (1 - q)); c.set_line_width(5); c.stroke()
        c.arc(x0 + 170, y0 + 170, 10, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
        label(c, "PACEMAKER", x0 + 470, y0 + 190, 40, a=a, col=GOLD)
        label(c, "ONE SPARK", x0 + 470, y0 + 250, 34, a=a, col=(1, 1, 1))
        label(c, "= ONE BEAT", x0 + 470, y0 + 294, 34, a=a, col=(1, 1, 1))
    else:
        early = True; pause = t >= pa["t0"]
        p = ease(prog(t, ea["t0"] + 0.2, ea["t0"] + 1.6))
        c.save(); c.rectangle(x0 + 30, y0 + 60, (w - 60) * p if not pause else w - 60, h - 100); c.clip()
        beats, nxt = ecg(c, x0 + 30, y0 + 240, w - 60, a, early=early, pause=pause)
        c.restore()
        xe = x0 + 30 + (w - 60) * 0.53
        if p > 0.55:
            label(c, "EARLY BEAT", xe, y0 + 110, 32, a=a, col=GOLD)
            arrow(c, xe, y0 + 120, xe, y0 + 170, a=a, col=GOLD, lw=5)
        if pause:
            q = ease(prog(t, pa["t0"] + 0.3, pa["t0"] + 1.0))
            xa, xb = x0 + 30 + (w - 60) * 0.56, x0 + 30 + (w - 60) * nxt
            c.move_to(xa, y0 + 330); c.line_to(xb, y0 + 330); c.set_source_rgba(1, 1, 1, a * q); c.set_line_width(4); c.stroke()
            label(c, "PAUSE", (xa + xb) / 2, y0 + 380, 32, a=a * q, col=(1, 1, 1))
            label(c, "THUMP!", xb, y0 + 110, 36, a=a * q, col=RED)

# ---------- 2 love is blind (meadow, Mister Squeaky)
def w_blind(c, s):
    t = s.t; lk = B_(s, "look")
    k = ease(prog(t, lk["t0"], lk["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "scan")["t0"], B_(s, "scan")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 80 * k, 1.0 + 0.14 * k)
    return camx, zoom, lambda: _w_blind(c, s)

def _w_blind(c, s):
    t = s.t; T = s.T
    ty, hg, sq = B_(s, "toy"), B_(s, "hug"), B_(s, "squeeze")
    bob = dog_bob(s, mouth(s, "bruno"))
    hugging = during(s, "hug") or during(s, "squeeze")
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if hugging else ("present" if t >= ty["t0"] else None))
    if t >= ty["t0"]:
        q = back(prog(t, ty["t0"], ty["t0"] + 0.5))
        sqk = max(0, math.sin(math.pi * prog(t, sq["t0"] + 0.2, sq["t0"] + 0.6))) if t >= sq["t0"] else 0
        scanning = B_(s, "scan")["t0"] <= t < B_(s, "quiet")["t1"] + 0.3
        hx = BX + (60 if (hugging or scanning) else 150); hy = GY - (230 if hugging else 250) + bob
        squeaky(c, hx, hy, 0.9 * q, sq=sqk)
        if hugging: hearts_float(c, hx, hy - 60, T, n=4)
    kiki(c, s, KX, look=(1, 0), mood="sly" if during(s, "look") else None)

def blind_overlay(c, s):
    t = s.t; T = s.T
    sc_, qt = B_(s, "scan"), B_(s, "quiet")
    if not (sc_["t0"] <= t < qt["t1"] + 0.3): return
    a = win(s, "scan", "quiet")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="A BRAIN IN LOVE", dark=True)
    lit_r = ease(prog(t, sc_["t0"] + 0.8, sc_["t0"] + 1.6))
    dim = ease(prog(t, qt["t0"] + 0.4, qt["t0"] + 1.2))
    BS.brain_icon(c, x0 + 170, y0 + 230, 0.7, a=a)
    g = 0.5 + 0.5 * math.sin(T * 5)
    c.arc(x0 + 170, y0 + 255, 22 + 4 * g, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.45, 0.60, a * lit_r * 0.85); c.fill()
    c.arc(x0 + 132, y0 + 205, 26, 0, 2 * math.pi); c.set_source_rgba(0.45, 0.75, 1.0, a * (1 - 0.8 * dim) * 0.85); c.fill()
    label(c, "REWARD: LIGHTS UP", x0 + 490, y0 + 200, 34, a=a * lit_r, col=PINK)
    label(c, "JUDGING: GOES QUIET", x0 + 490, y0 + 290, 34, a=a * dim, col=(0.60, 0.80, 1.0))
    label(c, "BARTELS & ZEKI, 2004", x0 + w / 2, y0 + 410, 26, a=a, col=(0.8, 0.8, 0.85))

# ---------- 3 the heart shape (kitchen, heart cookies)
def w_shape(c, s):
    t = s.t; rl = B_(s, "real")
    k = ease(prog(t, rl["t0"], rl["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "fist")["t0"], B_(s, "fist")["t0"] + 0.6)))
    camx, zoom = cam_base(s, 60 * k, 1.0 + 0.08 * k)
    return camx, zoom, lambda: _w_shape(c, s)

def _w_shape(c, s):
    t = s.t; T = s.T
    ck, bt = B_(s, "cookies"), B_(s, "bite")
    bite = ease(prog(t, bt["t0"] + 0.1, bt["t0"] + 0.4))
    if t >= ck["t0"]:
        tray(c, 1560, GY - 210, 4, bite=bite)
        rrect(c, 1340, GY - 200, 440, 200, 12); fill_stroke(c, (0.80, 0.62, 0.42), lw=7)       # the table
    bruno(c, s, BX, look=(1, 0) if t >= ck["t0"] else (-1, 0))
    kiki(c, s, KX, look=(1, 0))

def shape_overlay(c, s):
    t = s.t; T = s.T
    rl, fi, ch = B_(s, "real"), B_(s, "fist"), B_(s, "chambers")
    if not (rl["t0"] <= t < ch["t1"] + 0.3): return
    a = win(s, "real", "chambers")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="CARD HEART VS REAL HEART")
    heart(c, x0 + 170, y0 + 240, 90, a=a)
    label(c, "ON A CARD", x0 + 170, y0 + 400, 32, a=a)
    real_heart(c, x0 + 470, y0 + 250, 0.95, a=a, beat=max(0, math.sin(T * 7)), labels=t >= ch["t0"])
    label(c, "REAL", x0 + 470, y0 + 400, 32, a=a, col=RED)
    if fi["t0"] <= t < ch["t0"]:
        q = ease(prog(t, fi["t0"] + 0.4, fi["t0"] + 1.0))
        c.arc(x0 + 470, y0 + 230, 120, 0, 2 * math.pi); c.set_source_rgba(*INK, a * q); c.set_line_width(4)
        c.set_dash([10, 8]); c.stroke(); c.set_dash([])
        label(c, "FIST-SIZED", x0 + 470, y0 + 80, 32, a=a * q, col=INK)
    if t >= ch["t0"]:
        q = ease(prog(t, ch["t0"] + 0.3, ch["t0"] + 0.9))
        label(c, "4 CHAMBERS", x0 + 470, y0 + 80, 32, a=a * q, col=INK)

# ---------- 4 head over heels (town)
def w_heels(c, s):
    t = s.t; tb = B_(s, "tumble")
    k = ease(prog(t, tb["t0"], tb["t0"] + 0.4)) * (1 - ease(prog(t, tb["t1"], tb["t1"] + 0.6)))
    camx, zoom = cam_base(s, 0, 1.0 + 0.06 * k)
    return camx, zoom, lambda: _w_heels(c, s)

def _w_heels(c, s):
    t = s.t; T = s.T
    tb, dz = B_(s, "tumble"), B_(s, "dizzy")
    q = prog(t, tb["t0"] + 0.1, tb["t0"] + 1.3)
    if 0 < q < 1:                                                 # a full forward roll: head over heels
        rot = 2 * math.pi * ease(q); jump = -140 * math.sin(math.pi * q)
        bruno(c, s, BX + 260 * ease(q), look=(1, 0), rot=rot, jump=jump, pose="both_up", mood="excited")
        x_end = BX + 260 * ease(q)
    else:
        x_end = BX + (260 * (1 - ease(prog(t, tb["t1"] + 1.0, tb["t1"] + 1.8))) if t >= tb["t0"] + 1.3 else 0)
        wob = 0.08 * math.sin(T * 6) if during(s, "dizzy") or (tb["t0"] + 1.3 <= t < tb["t1"] + 1.0) else 0.0
        bruno(c, s, x_end, look=(-1, 0), rot=wob)
        if during(s, "dizzy") or (tb["t0"] + 1.3 <= t < tb["t1"] + 1.0):
            stars_ring(c, x_end, GY - 470, T)
    kiki(c, s, KX, look=(1, 0))

def heels_overlay(c, s):
    t = s.t; T = s.T
    od, fl, lv = B_(s, "old"), B_(s, "flipped"), B_(s, "love")
    if not (od["t0"] <= t < lv["t1"] + 0.3): return
    a = win(s, "old", "love")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW THE SAYING FLIPPED")
    rows = [("1300s", "HEELS OVER HEAD", "UPSIDE DOWN", od), ("1700s", "HEAD OVER HEELS", "STILL UPSIDE DOWN", fl),
            ("LATER", "HEAD OVER HEELS", "MADLY IN LOVE", lv)]
    for i, (when, phrase, meaning, bt) in enumerate(rows):
        q = ease(prog(t, bt["t0"] + 0.2, bt["t0"] + 0.8))
        if q <= 0: continue
        y = y0 + 110 + 120 * i
        label(c, when, x0 + 90, y + 10, 36, a=a * q, col=IZ.TEAL)
        label(c, phrase, x0 + 340, y - 10, 38, a=a * q, col=INK)
        label(c, meaning, x0 + 340, y + 34, 28, a=a * q, col=RED if i == 2 else (0.35, 0.35, 0.40))
    q = ease(prog(t, fl["t0"] + 0.2, fl["t0"] + 0.8))
    if q > 0:
        c.save(); c.translate(x0 + 590, y0 + 170); c.rotate(math.pi * ease(prog(t, fl["t0"] + 0.4, fl["t0"] + 1.2)))
        arrow(c, 0, -30, 0, 30, a=a * q, col=RED, lw=6); c.restore()

# ---------- 5 opposites attract (room, magnets)
def w_opp(c, s):
    t = s.t; mg = B_(s, "magnets")
    k = ease(prog(t, mg["t0"], mg["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "study")["t0"], B_(s, "study")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 120 * k, 1.0 + 0.12 * k)
    return camx, zoom, lambda: _w_opp(c, s)

def _w_opp(c, s):
    t = s.t; T = s.T
    mg, sn, sk = B_(s, "magnets"), B_(s, "snap"), B_(s, "snack")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(1, 0), pose="present" if t >= mg["t0"] else None)
    if t >= mg["t0"] and t < sk["t0"]:
        g = 220 * (1 - ease(prog(t, mg["t0"] + 1.0, mg["t0"] + 1.25)))
        mx = BX + 430; my = GY - 170 + bob * 0.3                  # both read N|S, so S meets N in the middle
        magnet(c, mx - 82, my, 0.9); magnet(c, mx + 82 + 2 * g, my, 0.9)
        if g < 5 and t < mg["t1"] + 0.6:
            burst(c, mx, my, t, mg["t0"] + 1.25, mg["t0"] + 1.4, 51, rate=60, col=GOLD, life=0.4, r=(4, 8))
    if t >= sk["t0"]:
        food(c, "sausage", BX + 120, GY - 220 + bob, 0.7); food(c, "cake", KX + 120, GY - 200, 0.7)
    kiki(c, s, KX, look=(1, 0))

def opp_overlay(c, s):
    t = s.t; T = s.T
    st, al = B_(s, "study"), B_(s, "alike")
    if not (st["t0"] <= t < al["t1"] + 0.3): return
    a = win(s, "study", "alike")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="COUPLES: ALIKE OR OPPOSITE?")
    traits = ["INTERESTS", "HABITS", "BELIEFS", "EDUCATION", "HEIGHT", "SLEEP TIME"]
    for i, tr in enumerate(traits):
        q = ease(prog(t, st["t0"] + 0.6 + 0.25 * i, st["t0"] + 1.0 + 0.25 * i))
        if q <= 0: continue
        y = y0 + 90 + 54 * i
        label(c, tr, x0 + 170, y + 12, 32, a=a * q)
        alike = t >= al["t0"]
        rrect(c, x0 + 330, y - 16, 270, 36, 14); c.set_source_rgba(0.9, 0.9, 0.9, a * q); c.fill()
        bw = 270 * 0.82 * ease(prog(t, al["t0"] + 0.2 + 0.1 * i, al["t0"] + 0.8 + 0.1 * i)) if alike else 0.0
        if bw > 28:
            rrect(c, x0 + 330, y - 16, bw, 36, 14); c.set_source_rgba(*IZ.TEAL, a * q); c.fill()
    if t >= al["t0"]:
        q = ease(prog(t, al["t0"] + 1.0, al["t0"] + 1.5))
        label(c, "= ALIKE", x0 + 465, y0 + 420, 34, a=a * q, col=IZ.TEAL)

# ---------- 6 love at first sight (town, a sausage stand)
STALLX = 1580
def w_sight(c, s):
    t = s.t; stl = B_(s, "stall")
    k = ease(prog(t, stl["t0"], stl["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "survey")["t0"], B_(s, "survey")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 200 * k, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_sight(c, s)

def _w_sight(c, s):
    t = s.t; T = s.T
    stl, sm = B_(s, "stall"), B_(s, "smitten")
    if t >= stl["t0"]:
        q = ease(prog(t, stl["t0"], stl["t0"] + 0.7))
        c.save(); c.translate(0, 300 * (1 - q)); stall(c, STALLX); c.restore()
    smit = sm["t0"] - 0.4 <= t < B_(s, "crush")["t1"]
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(1, -0.1), mood=s.cur["mood"] if s.cur["who"] == "bruno" else ("excited" if smit else None))
    if smit:
        for sx in (-1, 1):                                       # heart eyes
            heart(c, BX + sx * 34 + 8, GY - 250 + bob, 22 + 3 * math.sin(T * 8), col=RED)
    kiki(c, s, KX, look=(1, 0))

def sight_overlay(c, s):
    t = s.t
    sv, mt = B_(s, "survey"), B_(s, "meters")
    if not (sv["t0"] <= t < mt["t1"] + 1.0): return
    a = ease(prog(t, sv["t0"], sv["t0"] + 0.4)) * (1 - ease(prog(t, mt["t1"] + 0.7, mt["t1"] + 1.0)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="FEELINGS AT FIRST SIGHT")
    rows = [("ATTRACTION", 0.92, RED), ("CLOSENESS", 0.35, IZ.TEAL), ("CARING", 0.33, IZ.TEAL)]
    for i, (lab, v, col) in enumerate(rows):
        q = ease(prog(t, mt["t0"] + 0.3 + 0.5 * i, mt["t0"] + 1.0 + 0.5 * i)) if t >= mt["t0"] else 0
        y = y0 + 130 + 100 * i
        label(c, lab, x0 + 150, y + 12, 34, a=a)
        rrect(c, x0 + 290, y - 22, 320, 44, 18); c.set_source_rgba(0.9, 0.9, 0.9, a); c.fill()
        if q > 0:
            rrect(c, x0 + 290, y - 22, max(30, 320 * v * q), 44, 18); c.set_source_rgba(*col, a); c.fill()
    label(c, "UNIVERSITY OF GRONINGEN, 2017", x0 + w / 2, y0 + 420, 26, a=a, col=(0.35, 0.35, 0.40))

# ---------- 7 puppy eyes (room)
def w_puppy(c, s):
    t = s.t; gz = B_(s, "gaze")
    k = ease(prog(t, gz["t0"], gz["t0"] + 0.8)) * (1 - ease(prog(t, B_(s, "japan")["t0"], B_(s, "japan")["t0"] + 0.8)))
    camx, zoom = cam_base(s, -200 * k, 1.0 + 0.22 * k)
    return camx, zoom, lambda: _w_puppy(c, s)

def _w_puppy(c, s):
    t = s.t; T = s.T
    gz, bm = B_(s, "gaze"), B_(s, "beam")
    gazing = gz["t0"] <= t < B_(s, "eyes")["t1"]
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, -0.2), mood="happy" if gazing else None)
    if gazing or during(s, "beam"):
        hearts_float(c, (BX + KX) / 2, GY - 330, T, n=6, spread=200)
    kiki(c, s, KX, look=(1, 0), mood="happy" if gazing else None)

def puppy_overlay(c, s):
    t = s.t; T = s.T
    jp, ox = B_(s, "japan"), B_(s, "oxy")
    if not (jp["t0"] <= t < ox["t1"] + 0.3): return
    a = win(s, "japan", "oxy")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE GAZE STUDY")
    # an owner (simple person) and a dog looking at each other, oxytocin meters rise in both
    px, dx, gy = x0 + 170, x0 + 470, y0 + 330
    c.arc(px, gy - 150, 40, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.84, 0.72), lw=5)
    rrect(c, px - 50, gy - 105, 100, 120, 30); fill_stroke(c, (0.40, 0.55, 0.85), lw=5)
    IZ.dog(c, dx, gy + 40, s=0.45, t=T, mood="happy", look=(-1, -0.3), pose="rest")
    if t >= jp["t0"] + 0.6:
        q = (T * 0.8) % 1
        for k in range(3):
            xx = lerp(px + 50, dx - 60, (q + k / 3) % 1)
            heart(c, xx, gy - 170, 12, col=PINK, a=a)
    if t >= ox["t0"]:
        lv = ease(prog(t, ox["t0"] + 0.3, ox["t0"] + 1.6))
        for (mx, lab) in ((px + 100, "OWNER"), (dx + 110, "DOG")):
            rrect(c, mx - 16, y0 + 80, 32, 220, 14); c.set_source_rgba(0.9, 0.9, 0.9, a); c.fill()
            hh = 200 * (0.3 + 0.6 * lv)
            rrect(c, mx - 16, y0 + 300 - hh, 32, hh, 14); c.set_source_rgba(*PINK, a); c.fill()
            label(c, lab, mx, y0 + 330, 24, a=a)
        label(c, "OXYTOCIN UP IN BOTH", x0 + w / 2, y0 + 412, 32, a=a * lv, col=RED)

# ---------- 8 a good hug (river)
def w_hug(c, s):
    t = s.t; hg = B_(s, "hug")
    k = ease(prog(t, hg["t0"], hg["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "study")["t0"], B_(s, "study")["t0"] + 0.8)))
    camx, zoom = cam_base(s, -160 * k, 1.0 + 0.14 * k)
    return camx, zoom, lambda: _w_hug(c, s)

def _w_hug(c, s):
    t = s.t; T = s.T
    sp, hg, ag = B_(s, "splash"), B_(s, "hug"), B_(s, "again")
    if sp["t0"] <= t:                                             # the ball bounces away and plops into the river
        q = prog(t, sp["t0"], sp["t0"] + 0.9)
        if q < 1:
            bx = lerp(BX + 120, BX + 700, q); by = GY - 40 - 260 * math.sin(math.pi * q)
            BS.ball(c, bx, by, (0.95, 0.35, 0.30), r=36)
        else:
            ph = (T * 0.6) % 1
            BS.ball(c, BX + 760 + 260 * prog(t, sp["t0"] + 0.9, sp["t0"] + 20), GY + 60 + 4 * math.sin(T * 3), (0.95, 0.35, 0.30), r=30)
        if sp["t0"] + 0.85 <= t < sp["t0"] + 1.4:
            burst(c, BX + 700, GY + 40, t, sp["t0"] + 0.85, sp["t0"] + 1.0, 61, rate=50, col=(0.55, 0.80, 1.0), life=0.5)
    hugging = hg["t0"] <= t < B_(s, "study")["t0"] + 0.4 or during(s, "again")
    kx = lerp(KX, BX - 170, ease(prog(t, hg["t0"], hg["t0"] + 0.5))) if hugging else KX
    if not hugging and t > hg["t0"]:
        kx = lerp(BX - 170, KX, ease(prog(t, B_(s, "study")["t0"] + 0.4, B_(s, "study")["t0"] + 1.0)))
    sad = during(s, "mope") or (sp["t0"] + 1.0 <= t < hg["t0"])
    bruno(c, s, BX, look=(-1, 0), mood=s.cur["mood"] if s.cur["who"] == "bruno" else ("sad" if sad else ("happy" if hugging else None)))
    kiki(c, s, kx, look=(1, 0), pose="up" if hugging else None, mood="happy" if hugging else None)
    if hugging: hearts_float(c, BX - 90, GY - 380, T, n=4)

def hug_overlay(c, s):
    t = s.t; T = s.T
    st, co = B_(s, "study"), B_(s, "colds")
    if not (st["t0"] <= t < co["t1"] + 0.3): return
    a = win(s, "study", "colds")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE HUG STUDY")
    q = ease(prog(t, st["t0"] + 0.4, st["t0"] + 1.2))
    for i in range(20):                                           # 400 adults, drawn as 20 little people (1 = 20)
        x = x0 + 70 + (i % 10) * 54; y = y0 + 110 + (i // 10) * 90
        c.arc(x, y - 26, 12, 0, 2 * math.pi); c.set_source_rgba(*INK, a * q); c.fill()
        rrect(c, x - 13, y - 12, 26, 34, 10); c.fill()
    label(c, "ABOUT 400 ADULTS", x0 + w / 2, y0 + 280, 30, a=a * q)
    if t >= co["t0"]:
        q2 = ease(prog(t, co["t0"] + 0.4, co["t0"] + 1.2))
        for j, (lab, v, col) in enumerate((("FEW HUGS", 0.85, (0.55, 0.60, 0.70)), ("MORE HUGS", 0.45, IZ.TEAL))):
            y = y0 + 330 + 52 * j
            label(c, lab, x0 + 130, y + 12, 28, a=a * q2)
            rrect(c, x0 + 240, y - 16, 300 * v * q2 + 10, 34, 14); c.set_source_rgba(*col, a * q2); c.fill()
        label(c, "HOW BAD THE COLD WAS", x0 + 560, y0 + 300, 22, a=a * q2, col=(0.35, 0.35, 0.40))

# ---------- 9 the pebble (tundra, penguins)
PENX = 1600
def w_pebble(c, s):
    t = s.t; wd = B_(s, "waddle")
    k = ease(prog(t, wd["t0"], wd["t0"] + 0.8)) * (1 - ease(prog(t, B_(s, "nest")["t0"], B_(s, "nest")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 160 * k, 1.0 + 0.06 * k)
    return camx, zoom, lambda: _w_pebble(c, s)

def _w_pebble(c, s):
    t = s.t; T = s.T
    wd, gf, kp = B_(s, "waddle"), B_(s, "gift"), B_(s, "keep")
    q = ease(prog(t, wd["t0"], wd["t1"] - 0.1))
    px = lerp(2200, BX + 260, q) if t >= wd["t0"] else 2200
    given = t >= gf["t0"] - 0.3
    if t >= wd["t0"]:
        penguin(c, px, GY, 0.9, T, waddle=1.0 if 0 < q < 1 else 0.0, look=(-1, 0.2), peb=not given)
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(1, 0), pose="present" if given else None)
    if given:
        pebble(c, BX + 150, GY - 250 + bob, 1.3)
        if during(s, "keep") or during(s, "gift"): hearts_float(c, BX + 150, GY - 330, T, n=3)
    kiki(c, s, KX, look=(1, 0))

def pebble_overlay(c, s):
    t = s.t; T = s.T
    ns, br, stl = B_(s, "nest"), B_(s, "bring"), B_(s, "steal")
    if not (ns["t0"] <= t < stl["t1"] + 0.3): return
    a = win(s, "nest", "steal")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="A PENGUIN NEST")
    c.save(); c.rectangle(x0 + 8, y0 + 8, w - 16, h - 16); c.clip()
    cx, cy = x0 + 260, y0 + 350
    n = 14 if t >= br["t0"] else 8
    nest(c, cx, cy, n=n)
    penguin(c, cx, cy, 0.55, T, look=(1, 0))
    if br["t0"] <= t < stl["t0"]:                                   # a second penguin brings a pebble, again and again
        q = (t - br["t0"]) * 0.6 % 1
        penguin(c, lerp(x0 + 620, cx + 140, ease(min(1, q * 1.4))), cy, 0.5, T, waddle=1.0, look=(-1, 0), peb=q < 0.7)
    if t >= stl["t0"]:                                              # ...and a thief sneaks one away
        q = ease(prog(t, stl["t0"] + 0.4, stl["t0"] + 2.0))
        penguin(c, lerp(cx - 150, x0 - 60, q), cy, 0.5, T, waddle=1.0, look=(-1, 0), flip=False, peb=True)
        if q > 0.1: label(c, "THIEF!", lerp(cx - 150, x0 - 60, q) + 80, cy - 220, 34, a=a, col=RED)
    c.restore()

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    gv = B_(s, "give")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= gv["t0"] else None)
    if t >= gv["t0"]:
        q = ease(prog(t, gv["t0"] + 0.2, gv["t0"] + 1.0))
        valentine(c, lerp(BX - 140, KX + 160, q), GY - 250 + bob * (1 - q), 0.75, rot=-0.08)
        hearts_float(c, (BX + KX) / 2, GY - 380, T, n=5, spread=220)
    kiki(c, s, KX, look=(1, 0))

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

WORLD = {"intro": w_intro, "skip": w_skip, "blind": w_blind, "shape": w_shape, "heels": w_heels, "opposites": w_opp,
         "sight": w_sight, "puppy": w_puppy, "hug": w_hug, "pebble": w_pebble, "outro": w_outro}

def love_overlays(c, s):
    f = {"skip": skip_overlay, "blind": blind_overlay, "shape": shape_overlay, "heels": heels_overlay, "opposites": opp_overlay,
         "sight": sight_overlay, "puppy": puppy_overlay, "hug": hug_overlay, "pebble": pebble_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno with heart eyes and a big pounding heart, in the warm room: SKIP A BEAT?"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "room", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="excited", look=(-1, -0.2), pose="both_up")
    for sx in (-1, 1): heart(c, bx + sx * 34 + 8, GY - 250, 26, col=RED)
    c.save(); c.translate(bx + 10, GY - 150); c.scale(1.6, 1.6); heart(c, 0, 0, 40); c.restore()
    hearts_float(c, bx, GY - 420, 0.3, n=6, spread=220)
    c.restore()
    E.paint_layer(c, "room", "front", camx, zoom)
    big_text(c, "SKIP", 480, 290, 200, fill=(1, 1, 1), sw=20)
    big_text(c, "A BEAT?!", 520, 480, 190, fill=(1, 0.40, 0.50), sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 LOVE SAYINGS TESTED", 0, 0, 60, fill=GOLD, sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("SKIP A BEAT?", "skip"), ("A HEART LOOKS LIKE THIS?", "shape"), ("HEAD OVER HEELS?", "heels"),
             ("OPPOSITES ATTRACT?", "magnets"), ("PUPPY LOVE?", "puppy"), ("PEBBLES FOR LOVE?", "pebble")]
E.MONTAGE_ART = montage_love
E.TITLE_SUB = "Love sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = love_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "showcard", "reveal", "montage", "title", "card", "guess", "ring", "skipped", "pacer", "early", "pause",
             "stamp", "idiom", "toy", "look", "hug", "scan", "quiet", "squeeze", "cookies", "real", "fist", "chambers", "bite",
             "flip", "tumble", "stand", "old", "flipped", "love", "dizzy", "magnets", "snap", "poles", "study", "alike", "snack",
             "stall", "smitten", "survey", "meters", "crush", "gaze", "eyes", "japan", "oxy", "beam", "splash", "mope", "colds",
             "again", "waddle", "gift", "nest", "bring", "steal", "keep", "board_fill", "give", "end")
E.TEXTS = dict(
    title="Can Your Heart Really Skip a Beat? Love Sayings Put to the Test ❤️",
    hook=("Can your heart really skip a beat? Is love really blind? Do opposites attract? "
          "Kiki and Bruno put nine famous love sayings to the test, and learn what each saying really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: extra (ectopic) heartbeats and the pause that feels like a skip (NHS, British Heart Foundation), "
           "the brain scan study of people in love (Bartels & Zeki, NeuroImage 2004), what a real heart looks like, how "
           "'heels over head' became 'head over heels' (Etymonline), couples are mostly alike (Horwitz et al., Nature Human "
           "Behaviour 2023), love at first sight (Zsok et al., Personal Relationships 2017), dog and owner gazing and "
           "oxytocin (Nagasawa et al., Science 2015), hugs and colds (Cohen et al., Psychological Science 2015), and "
           "pebble-giving penguins."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #valentinesday",
    tags=["idiom zoo", "love sayings", "valentines day", "idioms", "english idioms", "learn english", "skip a beat",
          "love is blind", "head over heels", "opposites attract", "love at first sight", "puppy love", "hugs",
          "penguin pebbles", "heart shape", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
