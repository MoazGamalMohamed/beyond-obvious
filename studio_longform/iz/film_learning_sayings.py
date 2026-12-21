# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Apr 21 2027) - "Can You Really Teach an Old Dog New Tricks? Learning Sayings Put to the Test"
(1920x1080, 30 fps). Kiki is teaching Bruno to juggle, and Bruno gives up: he's too old to learn new tricks. Kiki tests
nine things people say about learning. It ends with Bruno juggling three balls, because guessing wrong helped him learn.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); props shared with film_body_sayings.py,
film_mom_sayings.py and film_night_sayings.py. Checked against all earlier IZ films (the 10 % brain myth is already used,
so it stays out), IZ daily shorts, ultras and songs through Mar 31 2027, the April IZ daily slate and all brands' used
topics. Idioms at the end of each saying are new to Idiom Zoo (learn the ropes, hit the books and burn the midnight oil
are already used, so they stay out).

Facts used (kept conservative; checked Dec 2026):
 1 You can't teach an old dog new tricks: Wallis et al., Frontiers in Psychology / Age 2016 (Clever Dog Lab, Vienna):
   pet dogs from about 6 months to 14 years learned touchscreen tasks; older dogs needed more tries, but they learned.
   People keep learning too: London taxi drivers who learned the city's ~25,000 streets had a larger back part of the
   hippocampus (Maguire et al., PNAS 2000; Woollett & Maguire, Current Biology 2011).                      -> MYTH
 2 People are left-brained or right-brained: Nielsen et al., PLOS ONE 2013, brain scans of about 1,000 people aged 7-29:
   no sign that people use one half more overall. Some jobs lean on one side (language mostly left in most people),
   but both halves work together all the time.                                                                 -> MYTH
 3 Listening to Mozart makes you smarter: Rauscher, Shaw & Ky, Nature 1993: 36 students, about 10 minutes of a Mozart
   sonata, a small boost on a paper-folding puzzle that faded in 10-15 minutes. Pietschnig et al., Intelligence 2010:
   about 40 studies, about 3,000 people: little or no effect. Thompson, Schellenberg & Husain 2001: any music that
   cheers you up gives the same short boost.                                                                   -> MYTH
 4 You learn best in your own learning style (seeing, hearing or doing): Pashler, McDaniel, Rohrer & Bjork, Psychological
   Science in the Public Interest 2008: no good evidence that matching lessons to a style helps; Dekker et al. 2012:
   over 9 in 10 teachers surveyed in the UK believed it. People do have preferences, and words plus pictures help
   almost everyone (Mayer, multimedia learning).                                                         -> MOSTLY MYTH
 5 Practice makes perfect: Macnamara, Hambrick & Oswald, Psychological Science 2014 (88 studies): practice explained
   about a quarter of the differences in games, about a fifth in music, about a fifth in sports. Practice makes you
   much better, rarely perfect; good feedback matters (Ericsson 1993, deliberate practice).               -> MOSTLY TRUE
 6 Cramming the night before is the best way to study: the spacing effect (Ebbinghaus 1885; Cepeda et al., Psychological
   Bulletin 2006, hundreds of experiments): the same study time spread over days is remembered far longer; cramming
   can work for tomorrow, then fades fast.                                                               -> MOSTLY MYTH
 7 Kids learn languages more easily than adults: Hartshorne, Tenenbaum & Pinker, Cognition 2018, about 670,000 people:
   the ability to learn grammar stays strong until about 17-18, and native-like grammar is most likely when people
   start before about 10. Adults often learn faster at first (Snow & Hoefnagel-Hoehle 1978).            -> MOSTLY TRUE
 8 You never forget how to ride a bike: skills are kept in procedural memory (cerebellum and basal ganglia), separate
   from memories of events. Henry Molaison (H.M.) could not form new memories of events, yet got better at mirror
   drawing day after day (Milner 1962). Skills get rusty, then come back fast.                                 -> TRUE
 9 Making mistakes helps you learn: Kornell, Hays & Bjork 2009: trying to answer before you're told, even wrongly,
   helped people remember the answer later (the pretesting effect); Butterfield & Metcalfe 2001: confident mistakes,
   once corrected, are remembered best (hypercorrection).                                                       -> TRUE
No voiced grunts or interjections: every line is a real sentence; dings and whooshes are SFX.

  python film_learning_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
import film_mom_sayings as MS                        # shared props (also wires itself in; overridden below)
import film_night_sayings as NS                      # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, win, RED, ball, brain_icon
from film_mom_sayings import (book, person, bars, during, bounce, pop, overlay_box, simple_world, _bruno, paw)
from film_night_sayings import clock, bed, zz

SLUG = "IdiomZoo_Learning_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: do bees really die when they sting?"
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
TEAL = (0.20, 0.62, 0.66)
ORANGE = (0.95, 0.55, 0.15)
DOGC = (0.85, 0.62, 0.38)
BALLS = (RED, GOLD, BLUE)

SEGMENTS = [
    dict(key="intro", set="meadow", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Okay, Bruno. Three balls. Throw, throw, catch. You can do it!", "happy", act="juggle", pad=0.2),
        B("I can't. I'm too old to learn new tricks. Everyone knows you can't teach an old dog new tricks.", "sad",
          act="drop", pad=0.2),
        K("Everyone knows? People say lots of things about learning.", "sly", act="hmm", pad=0.1),
        B("Wait. You mean some of them aren't true?", "shock", act="worry", pad=0.2),
        K("Let's find out. Today we test nine things people say about learning, and about your brain.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="olddog", set="day", music="Life_of_Riley", n=1, chapter="1. Old dogs, new tricks",
         saying="YOU CAN'T TEACH AN OLD DOG NEW TRICKS", verdict="MYTH",
         board="You can't teach an old dog new tricks", beats=[
        A("in", 0.8),
        K("Saying number one. You can't teach an old dog new tricks. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! And I'm the proof. I'm an old dog, and I can't juggle.", "sad", act="proof", pad=0.2),
        K("Scientists in Vienna really tested this. They taught pet dogs to use a touchscreen, from young puppies to fourteen-year-olds.",
          "wise", act="screen", chip="DOGS ON A TOUCHSCREEN"),
        K("The older dogs needed more tries. But they learned. Every age learned something new.", "happy",
          act="tries", chip="SLOWER, BUT THEY LEARNED"),
        K("People are the same. London taxi drivers learn about twenty five thousand streets, and a memory part of their brain actually grows.",
          "sly", act="taxi", chip="LEARNING CHANGES THE BRAIN"),
        K("So older learners may take longer. But the door to learning never closes.", "wise",
          chip="IT NEVER CLOSES"),
        B("So there's still hope for my juggling. Mostly for the balls.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone is the teacher's pet, they're the teacher's favourite in the class.", "wise", act="idiom",
          idiom=("the teacher's pet", "the teacher's favourite student")),
        A("out", 0.9),
    ]),
    dict(key="brain", set="room", music="Wallpaper", n=2, chapter="2. Left brain, right brain",
         saying="PEOPLE ARE LEFT-BRAINED OR RIGHT-BRAINED", verdict="MYTH",
         board="People are left-brained or right-brained", beats=[
        A("in", 0.8),
        K("Saying number two. Some people are left-brained, logical and tidy. Others are right-brained, creative and dreamy. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm right-brained. That's why my room is a mess. It's art.", "excited", act="mess", pad=0.2),
        K("Your brain does have two halves, and some jobs lean more on one side. For most people, words lean left.",
          "wise", act="halves", chip="TWO HALVES, SOME JOBS LEAN"),
        K("In twenty thirteen, scientists looked at brain scans of about a thousand people. Nobody used one half more than the other overall.",
          "happy", act="scans", chip="1,000 SCANS: NO SIDE WINS"),
        K("Both halves are joined by a thick bridge of nerves, and they work together all the time.", "sly",
          act="bridge", chip="BOTH HALVES WORK TOGETHER"),
        K("So being logical and being creative aren't opposite sides. You can be both.", "wise",
          chip="YOU CAN BE BOTH"),
        B("Then my messy room is logical too. It's a system.", "wise", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if you rack your brains, you think really, really hard.", "wise", act="idiom",
          idiom=("rack your brains", "think really hard")),
        A("out", 0.9),
    ]),
    dict(key="mozart", set="town", music="Sneaky_Snitch", n=3, chapter="3. The Mozart effect",
         saying="LISTENING TO MOZART MAKES YOU SMARTER", verdict="MYTH",
         board="Listening to Mozart makes you smarter", beats=[
        A("in", 0.8),
        K("Saying number three. Listening to Mozart makes you smarter. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'll play Mozart all night, and wake up a genius.", "excited", act="notes", pad=0.2),
        K("In nineteen ninety three, a small study played college students ten minutes of Mozart. They did a little better on a paper-folding puzzle.",
          "wise", act="study", chip="1993: A SMALL BOOST"),
        K("But the boost was tiny, and it was gone in about fifteen minutes.", "happy", act="fade",
          chip="GONE IN ~15 MINUTES"),
        K("Later, scientists put together about forty studies with three thousand people. Mozart made little or no difference.",
          "sly", act="forty", chip="40 STUDIES: LITTLE OR NO EFFECT"),
        K("Any music that puts you in a good mood gives the same short boost. Learning to play music is a different story, but just listening won't make you a genius.",
          "wise", act="mood", chip="A GOOD MOOD HELPS A BIT"),
        B("So I can listen to my favourite song instead. It's about sausages.", "happy", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if something is music to your ears, it's news you're really happy to hear.", "wise", act="idiom",
          idiom=("music to your ears", "news you're happy to hear")),
        A("out", 0.9),
    ]),
    dict(key="styles", set="kitchen", music="Investigations", n=4, chapter="4. Learning styles",
         saying="YOU LEARN BEST IN YOUR OWN LEARNING STYLE", verdict="MOSTLY_MYTH",
         board="You learn best in your own learning style", beats=[
        A("in", 0.8),
        K("Saying number four. Everyone has a learning style. Some learn best by seeing, some by hearing, some by doing. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'm a tasting learner. I learn everything by eating it.", "excited", act="taste", pad=0.2),
        K("Lots of teachers believe this. In one survey, more than nine out of ten did.", "wise", act="believe",
          chip="9 IN 10 TEACHERS BELIEVED IT"),
        K("In two thousand eight, scientists checked the research. Matching lessons to someone's style didn't help them learn more.",
          "happy", act="match", chip="MATCHING DIDN'T HELP"),
        K("People do have favourite ways to learn. But the best way depends on what you're learning. You learn a map by looking, and a song by listening.",
          "sly", act="depends", chip="IT DEPENDS ON THE TOPIC"),
        K("And for almost everyone, words plus pictures work better than words alone.", "wise", act="both",
          chip="WORDS + PICTURES"),
        B("So I can't learn juggling by eating the balls?", "shock", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you learn something by heart, you know it so well you can say it without looking.", "wise",
          act="idiom", idiom=("learn by heart", "know it without looking")),
        A("out", 0.9),
    ]),
    dict(key="practice", set="meadow", music="Monkeys_Spinning_Monkeys", n=5, chapter="5. Practice makes perfect",
         saying="PRACTICE MAKES PERFECT", verdict="MOSTLY_TRUE", board="Practice makes perfect", beats=[
        A("in", 0.8),
        K("Saying number five. Practice makes perfect. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I've practised napping every day for years. I'm perfect at it.", "happy", act="nap", pad=0.2),
        K("Practice really works. Every time you practise, the paths in your brain for that skill get stronger and faster.",
          "wise", act="paths", chip="PRACTICE BUILDS BRAIN PATHS"),
        K("In twenty fourteen, scientists put together eighty eight studies. Practice explained about a quarter of the difference between players in games like chess.",
          "happy", act="quarter", chip="88 STUDIES: ABOUT 1/4"),
        K("In music and sports, about a fifth. The rest came from things like when you start, your body, and good coaching.",
          "sly", act="rest", chip="NOT THE WHOLE STORY"),
        K("So practice makes you much better. Perfect is rare. Practising the hard parts, with someone telling you what to fix, works best.",
          "wise", chip="BETTER, NOT PERFECT"),
        B("Then I'll practise juggling with a coach. You're hired.", "excited", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So once you get the hang of it, you've learned how to do something.", "wise", act="idiom",
          idiom=("get the hang of it", "learn how to do something")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy",
          act="follow", chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="cram", set="dusk", music="Quirky_Dog", n=6, chapter="6. Cramming",
         saying="CRAMMING THE NIGHT BEFORE IS THE BEST WAY TO STUDY", verdict="MOSTLY_MYTH",
         board="Cramming the night before is best", beats=[
        A("in", 0.8),
        K("Saying number six. Cramming everything the night before a test is the best way to study. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I always study the night before. Well, the hour before.", "wise", act="books", pad=0.2),
        K("Cramming can get you through tomorrow's test. But most of it is forgotten within days.", "wise",
          act="forget", chip="FORGOTTEN WITHIN DAYS"),
        K("Over a hundred years ago, a scientist named Ebbinghaus tested his own memory, and found the same thing.",
          "happy", act="ebbing", chip="1885: THE FORGETTING CURVE"),
        K("Since then, hundreds of experiments agree. The same study time, spread over a few days, is remembered much, much longer.",
          "sly", act="spaced", chip="SPREAD IT OUT"),
        K("A little every day beats a lot in one night. Plus, you get to sleep.", "wise",
          chip="A LITTLE EVERY DAY"),
        B("Sleeping is part of studying? This is the best news ever.", "excited", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if something goes in one ear and out the other, you forget it as soon as you hear it.", "wise",
          act="idiom", idiom=("in one ear and out the other", "forgotten as soon as it's heard")),
        A("out", 0.9),
    ]),
    dict(key="language", set="river", music="Fluffing_a_Duck", n=7, chapter="7. Kids and languages",
         saying="KIDS LEARN LANGUAGES MORE EASILY THAN ADULTS", verdict="MOSTLY_TRUE",
         board="Kids learn languages more easily", beats=[
        A("in", 0.8),
        K("Saying number seven. Kids learn new languages more easily than grown-ups. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Grown-ups know more words. They're bigger. They have room.", "wise", act="words", pad=0.2),
        K("In twenty eighteen, about six hundred and seventy thousand people took an online grammar quiz.", "wise",
          act="quiz", chip="2018: ~670,000 PEOPLE"),
        K("The ability to learn grammar stayed strong until about seventeen or eighteen, then slowly dropped.", "happy",
          act="curve", chip="STRONG UNTIL ABOUT 17"),
        K("To sound just like a native speaker, it helps a lot to start before about ten.", "sly", act="ten",
          chip="START BEFORE ~10"),
        K("But here's a twist. Grown-ups often learn faster at the start. They just rarely reach the same level. And anyone can learn a language at any age.",
          "wise", act="twist", chip="ANY AGE CAN LEARN"),
        B("Then I'll learn Cat. Meow. That means hello. I think.", "happy", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if something is all Greek to me, I can't understand it at all.", "wise", act="idiom",
          idiom=("it's all Greek to me", "I can't understand it at all")),
        A("out", 0.9),
    ]),
    dict(key="bike", set="forest", music="Life_of_Riley", n=8, chapter="8. Riding a bike",
         saying="YOU NEVER FORGET HOW TO RIDE A BIKE", verdict="TRUE", board="You never forget how to ride a bike",
         beats=[
        A("in", 0.8),
        K("Saying number eight. Once you learn to ride a bike, you never forget how. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I forget everything. Where I put my bone. My name, sometimes.", "panic", act="forgetful", pad=0.2),
        K("Your brain keeps skills in a different place from facts and stories. Scientists call it skill memory.",
          "wise", act="two", chip="SKILLS ARE KEPT SEPARATELY"),
        K("A famous patient called Henry couldn't make any new memories of things that happened. Each day, he forgot he'd practised drawing in a mirror.",
          "happy", act="mirror", chip="HE FORGOT THE PRACTICE"),
        K("But his drawing still got better, day after day. The skill stayed, even when the memory didn't.", "sly",
          act="better", chip="BUT THE SKILL STAYED"),
        K("Skills do get rusty. But after a few wobbles, they come right back.", "wise", chip="RUSTY, THEN BACK"),
        B("So once I learn to juggle, I'll juggle forever. No pressure.", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you get back in the saddle, you go back to something after a break.", "wise", act="idiom",
          idiom=("get back in the saddle", "go back to it after a break")),
        A("out", 0.9),
    ]),
    dict(key="mistakes", set="tundra", music="Carefree", n=9, chapter="9. Learning from mistakes",
         saying="MAKING MISTAKES HELPS YOU LEARN", verdict="TRUE", board="Making mistakes helps you learn", beats=[
        A("in", 0.8),
        K("And saying number nine. Making mistakes helps you learn. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Mistakes just mean you got it wrong. I'm an expert.", "sad", act="wrong", pad=0.2),
        K("In two thousand nine, scientists asked people to guess answers before they were told. Most guesses were wrong.",
          "wise", act="guessfirst", chip="GUESS FIRST, THEN LEARN"),
        K("Later, those people remembered the right answers better than people who just read them.", "happy",
          act="remember", chip="GUESSERS REMEMBERED MORE"),
        K("And when you're really sure, and you're wrong, the surprise helps the right answer stick even better.",
          "sly", act="surprise", chip="SURPRISE MAKES IT STICK"),
        K("That's why we ask you to guess along. Every wrong guess today helped you learn.", "wise",
          chip="YOUR GUESSES HELPED YOU"),
        B("So all my wrong answers were helping me? I've been learning this whole time!", "excited", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if it's back to the drawing board, you start again after something didn't work.", "wise",
          act="idiom", idiom=("back to the drawing board", "start again after it didn't work")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="meadow", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's two true, two mostly true, two mostly myths, and three myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got them all wrong. Which means I learned the most!", "excited"),
        K("Bruno, that's actually not bad thinking.", "sly", pad=0.3),
        A("last", 0.6),
        K("Now, one more try. Three balls. Throw, throw, catch.", "happy", act="again", pad=0.2),
        B("Look! I'm juggling! An old dog with a brand new trick!", "excited", act="cheer", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "juggle": [("pop", 0.3 + 0.4 * i, None) for i in range(3)],
    "drop": [("boing", 0.2, 0.4), ("splat", 0.6, None)], "hmm": [("dundun", 0.2, None)],
    "worry": [("swish", 0.2, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "proof": [("swish", 0.3, None)], "screen": [("click", 0.3, None), ("click", 0.8, None)],
    "tries": [("tick2", 0.3 + 0.2 * i, None) for i in range(6)], "taxi": [("ding", 0.3, None)],
    "mess": [("rustle", 0.3, None)], "halves": [("swish", 0.3, None)],
    "scans": [("tick2", 0.2 + 0.1 * i, None) for i in range(10)], "bridge": [("sparkle", 0.3, 0.5)],
    "notes": [("chirp", 0.3, None)], "study": [("ding", 0.3, None)], "fade": [("swish", 0.4, None)],
    "forty": [("tick2", 0.2 + 0.1 * i, None) for i in range(10)], "mood": [("sparkle", 0.3, 0.5)],
    "taste": [("chomp", 0.3, None)], "believe": [("swish", 0.3, None)], "match": [("dundun", 0.2, None)],
    "depends": [("ding", 0.4, None), ("ding", 1.0, None)], "both": [("sparkle", 0.3, 0.5)],
    "nap": [("crickets", 0.3, None)], "paths": [("fizz", 0.3, None)], "quarter": [("ding", 0.4, None)],
    "rest": [("pop", 0.3, None)],
    "books": [("rustle", 0.2, None)], "forget": [("swish", 0.4, None)], "ebbing": [("tick2", 0.3, None)],
    "spaced": [("ding", 0.4 + 0.5 * i, None) for i in range(4)],
    "words": [("pop", 0.3, None)], "quiz": [("tick2", 0.2 + 0.1 * i, None) for i in range(8)],
    "curve": [("swish", 0.4, None)], "ten": [("ding", 0.3, None)], "twist": [("dundun", 0.2, None)],
    "forgetful": [("boing", 0.3, 0.4)], "two": [("swish", 0.3, None)], "mirror": [("sparkle", 0.3, 0.5)],
    "better": [("ding", 0.4 + 0.6 * i, None) for i in range(3)],
    "wrong": [("dundun", 0.2, None)], "guessfirst": [("tick", 0.3 + 0.4 * i, None) for i in range(3)],
    "remember": [("ding", 0.4, None)], "surprise": [("boing", 0.3, 0.4)],
    "follow": [("sparkle", 0.2, 0.5)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "again": [("pop", 0.3 + 0.4 * i, None) for i in range(3)],
    "cheer": [("sparkle", 0.3, 0.6), ("boing", 0.6, 0.4)], "end": [("chirp", 0.2, None)],
}


# ================================================================== props
def note(c, x, y, s=1.0, a=1.0, col=PURPLE):
    """A quaver (music note)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 18, 13); c.set_source_rgba(*col, a); c.fill()
    c.move_to(16, 0); c.line_to(16, -70); c.curve_to(30, -60, 44, -50, 40, -30)
    c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    c.restore()

def screen_tab(c, x, y, s=1.0, a=1.0, lit=0):
    """A touchscreen with two shapes; lit = 0 none, 1 left, 2 right."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -90, 260, 180, 20); c.set_source_rgba(0.15, 0.16, 0.22, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.arc(-55, 0, 40, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if lit == 1 else (0.55, 0.55, 0.60)), a); c.fill()
    rrect(c, 20, -38, 76, 76, 10); c.set_source_rgba(*(BLUE if lit == 2 else (0.55, 0.55, 0.60)), a); c.fill()
    c.restore()

def dog_head(c, x, y, r, a=1.0, col=DOGC, grey=0.0):
    """A simple front-view dog head; grey = 0..1 greying muzzle (older dog)."""
    for sd in (-1, 1):
        ell(c, x + sd * r * 0.85, y + r * 0.05, r * 0.32, r * 0.62); c.set_source_rgba(0.55, 0.36, 0.22, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a)
    c.set_line_width(5); c.stroke()
    ell(c, x, y + r * 0.42, r * 0.48, r * 0.36)
    mz = tuple(lerp(v, 0.92, grey) for v in (0.96, 0.86, 0.72)); c.set_source_rgba(*mz, a); c.fill()
    ell(c, x, y + r * 0.28, r * 0.16, r * 0.11); c.set_source_rgba(*INK, a); c.fill()
    for sd in (-1, 1):
        c.arc(x + sd * r * 0.36, y - r * 0.18, r * 0.11, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()

def bike(c, x, y, s=1.0, a=1.0, spin=0.0, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    for wx in (-90, 90):
        c.arc(wx, 0, 60, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
        for k in range(4):
            an = spin + k * math.pi / 4
            c.move_to(wx - 56 * math.cos(an), -56 * math.sin(an)); c.line_to(wx + 56 * math.cos(an), 56 * math.sin(an))
        c.set_line_width(2.5); c.stroke()
    c.move_to(-90, 0); c.line_to(-20, -80); c.line_to(60, -80); c.line_to(0, 0); c.close_path()
    c.move_to(60, -80); c.line_to(90, 0); c.move_to(-20, -80); c.line_to(-30, -100)
    c.move_to(60, -80); c.line_to(70, -110); c.line_to(95, -112)
    c.set_source_rgba(*col, a); c.set_line_width(9); c.stroke()
    rrect(c, -52, -108, 44, 12, 6); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def calendar(c, x, y, s=1.0, a=1.0, marks=(), col=GREEN):
    """A 7-day strip; marks = indexes of days with a study tick."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(7):
        rrect(c, -245 + 70 * k, -34, 60, 68, 10)
        c.set_source_rgba(*((0.85, 0.95, 0.85) if k in marks else (1, 1, 1)), a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        if k in marks:
            c.move_to(-230 + 70 * k, 0); c.line_to(-218 + 70 * k, 14); c.line_to(-196 + 70 * k, -14)
            c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    c.restore()

def juggle(c, x, y, T, a=1.0, h=170, w=120, k=3, r=26):
    """Three balls in a cascade above (x, y)."""
    for i in range(k):
        ph = (T * 1.4 + i / k) % 1.0
        side = 1 if int(T * 1.4 + i / k) % 2 == 0 else -1
        bx = x + side * w * math.cos(math.pi * ph)
        by = y - h * math.sin(math.pi * ph)
        c.arc(bx, by, r, 0, 2 * math.pi); c.set_source_rgba(*BALLS[i % 3], a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()

def tick_cross(c, x, y, r, ok, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*(DGREEN if ok else RED), a); c.fill()
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(max(3, r * 0.22))
    if ok:
        c.move_to(x - r * 0.45, y); c.line_to(x - r * 0.1, y + r * 0.4); c.line_to(x + r * 0.5, y - r * 0.4)
    else:
        c.move_to(x - r * 0.4, y - r * 0.4); c.line_to(x + r * 0.4, y + r * 0.4)
        c.move_to(x + r * 0.4, y - r * 0.4); c.line_to(x - r * 0.4, y + r * 0.4)
    c.stroke()

# ---------- intro (meadow)
def w_intro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), 1.0)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    jg, dr = B_(s, "juggle"), B_(s, "drop")
    if jg["t0"] <= s.t < dr["t0"] + 0.6:                    # Kiki's demo, then Bruno's balls tumble
        juggle(c, KX + 10, GY - 330, s.T, a=1.0, h=150, w=90)
    if dr["t0"] <= s.t < dr["t1"]:
        for i in range(3):
            f = ease(prog(s.t, dr["t0"] + 0.1 * i, dr["t0"] + 0.5 + 0.1 * i))
            ball(c, BX + 120 + 70 * i, lerp(GY - 380, GY, f), BALLS[i], r=24)
    elif s.t >= dr["t1"]:
        for i in range(3): ball(c, BX + 120 + 70 * i, GY, BALLS[i], r=24)
    wr = during(s, "worry")
    _bruno(c, s, look=(1, 0.4) if during(s, "drop") else (-1, 0), pose="chin" if wr else None,
           mood="sad" if during(s, "drop") else None)
    kiki(c, s, KX, look=(1, 0), pose="both_up" if during(s, "juggle") else ("point" if during(s, "hmm") else None))

def montage_learn(c, who, T):
    if who == "olddog":
        dog_head(c, W / 2, 640, 170, grey=0.8)
    elif who == "brain":
        brain_icon(c, W / 2, 640, 1.5)
    elif who == "mozart":
        for k in range(3): note(c, W / 2 - 160 + 160 * k, 700 - 40 * math.sin(T * 3 + k), 2.2, col=(PURPLE, BLUE, PINK)[k])
    elif who == "practice":
        juggle(c, W / 2, 820, T, h=320, w=220, r=60)
    elif who == "language":
        for k, w_ in enumerate(("HELLO", "HOLA", "BONJOUR")):
            label(c, w_, W / 2, 520 + 140 * k, 110, col=(BLUE, ORANGE, PURPLE)[k])
    else:
        bike(c, W / 2, 760, 2.2, spin=T * 4)

# ---------- 1 old dog (day)
def _w_olddog(c, s):
    pr = during(s, "proof")
    if pr:
        for i in range(3): ball(c, BX + 140 + 60 * i, GY, BALLS[i], r=22)
    _bruno(c, s, look=(1, 0.5) if pr else (-1, 0), pose="chin" if pr else None, mood="sad" if pr else None)
    kiki(c, s, KX, look=(1, 0))

def olddog_overlay(c, s):
    t = s.t; T = s.T
    sc_, tr, tx = B_(s, "screen"), B_(s, "tries"), B_(s, "taxi")
    if not (sc_["t0"] <= t < tx["t1"] + 3.0): return
    a = win(s, "screen", "taxi", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "OLD DOGS, NEW TRICKS?", ORANGE)
    if t < tr["t0"]:
        lit = 1 + int(T * 1.5) % 2
        screen_tab(c, x0 + w / 2 + 110, y0 + 200, 1.0, a=a, lit=lit)
        dog_head(c, x0 + 160, y0 + 210, 80, a=a, grey=0.2)
        paw(c, x0 + w / 2 + 40, y0 + 250 - 20 * abs(math.sin(T * 3)), 0.4, a=a)
        label(c, "DOGS AGED 6 MONTHS TO 14 YEARS", x0 + w / 2, y0 + 370, 30, a=a)
        label(c, "VIENNA, 2016", x0 + w / 2, y0 + 420, 30, a=a, col=GREY)
    elif t < tx["t0"]:
        q = ease(prog(t, tr["t0"] + 0.3, tr["t0"] + 1.6))
        bars(c, x0 + 90, y0 + 330, w - 180, (("YOUNG DOGS", 0.45, GOLD, "FEWER TRIES"),
                                              ("OLD DOGS", 0.85, ORANGE, "MORE TRIES")), a=a, hmax=200, q=q, size=28)
        tick_cross(c, x0 + w / 2 - 120, y0 + 412, 22, True, a=a * q); tick_cross(c, x0 + w / 2 + 120, y0 + 412, 22, True, a=a * q)
        label(c, "BOTH LEARNED", x0 + w / 2, y0 + 425, 30, a=a * q, col=DGREEN)
    else:
        q = ease(prog(t, tx["t0"] + 0.4, tx["t0"] + 1.6))
        rng = random.Random(3)
        for k in range(14):                                   # a street grid filling in
            xx = x0 + 70 + 40 * k
            c.move_to(xx, y0 + 70); c.line_to(xx + 30 * rng.random(), y0 + 270)
        for k in range(6):
            yy = y0 + 80 + 36 * k
            c.move_to(x0 + 60, yy); c.line_to(x0 + w - 60, yy + 10 * rng.random())
        c.set_source_rgba(0.55, 0.58, 0.66, a); c.set_line_width(4); c.stroke()
        label(c, "~25,000 STREETS", x0 + w / 2, y0 + 330, 44, a=a, col=NAVY)
        label(c, "A MEMORY AREA GREW", x0 + w / 2, y0 + 405, 34, a=a * q, col=DGREEN)

# ---------- 2 brain (room)
def _w_brain(c, s):
    ms = during(s, "mess")
    if ms:
        for k, col in enumerate((RED, BLUE, GOLD, PINK)):
            rrect(c, BX + 150 + 60 * k, GY - 30 - 14 * (k % 2), 50, 30, 8); c.set_source_rgba(*col, pop(s, "mess")); c.fill()
    _bruno(c, s, look=(1, 0) if ms else (-1, 0), pose="present" if ms else None, mood="excited" if ms else None)
    kiki(c, s, KX, look=(1, 0))

def halves(c, x, y, r, a=1.0, left=1.0, right=1.0, gap=16):
    """A top-view brain: two halves; left/right = how lit each half is."""
    for sd, lit in ((-1, left), (1, right)):
        cx = x + sd * (r * 0.5 + gap / 2)
        ell(c, cx, y, r * 0.5, r * 0.78)
        col = tuple(lerp(v, w_, lit) for v, w_ in zip((0.85, 0.80, 0.82), (1.0, 0.55, 0.62)))
        c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for k in range(3):
            c.move_to(cx - r * 0.3, y - r * 0.4 + r * 0.3 * k); c.curve_to(cx - r * 0.1, y - r * 0.5 + r * 0.3 * k,
                                                                          cx + r * 0.1, y - r * 0.3 + r * 0.3 * k,
                                                                          cx + r * 0.3, y - r * 0.4 + r * 0.3 * k)
            c.set_source_rgba(*INK, 0.5 * a); c.set_line_width(3); c.stroke()

def brain_overlay(c, s):
    t = s.t; T = s.T
    hv, sc_, br = B_(s, "halves"), B_(s, "scans"), B_(s, "bridge")
    if not (hv["t0"] <= t < br["t1"] + 3.0): return
    a = win(s, "halves", "bridge", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "LEFT BRAIN, RIGHT BRAIN?", PINK)
    if t < sc_["t0"]:
        halves(c, x0 + w / 2, y0 + 215, 150, a=a, left=0.9, right=0.4)
        label(c, "LEFT", x0 + w / 2 - 170, y0 + 90, 32, a=a, col=GREY)
        label(c, "RIGHT", x0 + w / 2 + 170, y0 + 90, 32, a=a, col=GREY)
        label(c, "WORDS: MOSTLY LEFT (FOR MOST PEOPLE)", x0 + w / 2, y0 + 400, 28, a=a, col=PINK)
    elif t < br["t0"]:
        q = clamp(prog(t, sc_["t0"] + 0.2, sc_["t0"] + 1.6))
        for k in range(24):
            cx = x0 + 90 + (k % 8) * 68; cy = y0 + 110 + (k // 8) * 70
            on = k < int(24 * q)
            halves(c, cx, cy, 30, a=a * (1 if on else 0.3), left=0.7, right=0.7, gap=4)
        label(c, "~1,000 BRAIN SCANS", x0 + w / 2, y0 + 360, 40, a=a)
        label(c, "NO SIDE WINS OVERALL", x0 + w / 2, y0 + 412, 32, a=a * ease(prog(t, sc_["t0"] + 1.7, sc_["t0"] + 2.2)), col=DGREEN)
    else:
        q = 0.5 + 0.5 * math.sin(T * 4)
        halves(c, x0 + w / 2, y0 + 200, 150, a=a, left=q, right=1 - q, gap=50)
        for k in range(4):
            yy = y0 + 155 + 30 * k
            c.move_to(x0 + w / 2 - 34, yy); c.line_to(x0 + w / 2 + 34, yy)
        c.set_source_rgba(*GOLD, a); c.set_line_width(6); c.stroke()
        label(c, "A BRIDGE OF NERVES", x0 + w / 2, y0 + 380, 36, a=a, col=(0.80, 0.55, 0.05))
        label(c, "BOTH HALVES WORK TOGETHER", x0 + w / 2, y0 + 425, 28, a=a)

# ---------- 3 mozart (town)
def _w_mozart(c, s):
    nt = during(s, "notes")
    if nt:
        for k in range(3):
            note(c, BX + 200 + 70 * k, GY - 300 - 30 * math.sin(s.T * 4 + k), 1.0, a=pop(s, "notes"), col=(PURPLE, BLUE, PINK)[k])
    _bruno(c, s, look=(1, -0.3) if nt else (-1, 0), pose="both_up" if nt else None, mood="excited" if nt else None,
           jump=bounce(s, "notes", 40, 0.5))
    kiki(c, s, KX, look=(1, 0))

def mozart_overlay(c, s):
    t = s.t; T = s.T
    st, fd, ft, md = B_(s, "study"), B_(s, "fade"), B_(s, "forty"), B_(s, "mood")
    if not (st["t0"] <= t < md["t1"] + 3.0): return
    a = win(s, "study", "mood", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "THE MOZART EFFECT", PURPLE)
    if t < fd["t0"]:
        q = ease(prog(t, st["t0"] + 0.4, st["t0"] + 1.4))
        for k in range(3): note(c, x0 + 120 + 60 * k, y0 + 180 - 20 * math.sin(T * 3 + k), 1.0, a=a)
        c.save(); c.translate(x0 + 440, y0 + 190); c.rotate(-0.2 * q)       # a folded paper puzzle
        c.move_to(-90, -70); c.line_to(90, -70); c.line_to(90, 70); c.line_to(-90 + 90 * q, 70); c.close_path()
        c.set_source_rgba(*PAPER, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        c.move_to(-90 + 90 * q, 70); c.line_to(-90, -70 + 140 * (1 - q)); c.stroke(); c.restore()
        label(c, "10 MINUTES OF MOZART", x0 + w / 2, y0 + 350, 36, a=a)
        label(c, "THEN A PAPER-FOLDING PUZZLE", x0 + w / 2, y0 + 410, 28, a=a, col=GREY)
    elif t < ft["t0"]:
        q = clamp(prog(t, fd["t0"] + 0.3, fd["t0"] + 2.5))
        bx0, bx1, by = x0 + 70, x0 + w - 70, y0 + 330
        c.move_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.move_to(bx0, by - 20)
        N = 50
        for i in range(int(N * q) + 1):
            u = i / N
            c.line_to(lerp(bx0, bx1, u), by - 20 - 150 * math.exp(-((u - 0.12) / 0.10) ** 2) * (u > 0.02))
        c.set_source_rgba(*PURPLE, a); c.set_line_width(7); c.stroke()
        label(c, "SMALL BOOST", bx0 + 110, by - 200, 30, a=a, col=PURPLE)
        label(c, "0 MIN", bx0 + 10, by + 40, 26, a=a, col=GREY); label(c, "~15 MIN", bx1 - 40, by + 40, 26, a=a, col=GREY)
        label(c, "GONE IN ABOUT 15 MINUTES", x0 + w / 2, y0 + 425, 30, a=a * ease(prog(t, fd["t0"] + 2.0, fd["t0"] + 2.6)))
    elif t < md["t0"]:
        q = clamp(prog(t, ft["t0"] + 0.2, ft["t0"] + 1.4))
        n = int(40 * q)
        for k in range(40):
            cx = x0 + 80 + (k % 10) * 55; cy = y0 + 90 + (k // 10) * 62
            rrect(c, cx - 18, cy - 24, 36, 48, 6); c.set_source_rgba(*(PAPER if k < n else (0.9, 0.9, 0.9)), a); c.fill_preserve()
            c.set_source_rgba(*INK, a * (1 if k < n else 0.2)); c.set_line_width(3); c.stroke()
        label(c, "~40 STUDIES, ~3,000 PEOPLE", x0 + w / 2, y0 + 370, 36, a=a)
        label(c, "LITTLE OR NO EFFECT", x0 + w / 2, y0 + 420, 32, a=a * ease(prog(t, ft["t0"] + 1.5, ft["t0"] + 2.0)), col=RED)
    else:
        q = ease(prog(t, md["t0"] + 0.3, md["t0"] + 1.2))
        note(c, x0 + 150, y0 + 220, 1.6, a=a, col=PURPLE); note(c, x0 + 280, y0 + 200, 1.6, a=a, col=ORANGE)
        arrow(c, x0 + 350, y0 + 190, x0 + 430, y0 + 190, a=a * q)
        c.arc(x0 + 520, y0 + 190, 70, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for sd in (-1, 1):
            c.arc(x0 + 520 + sd * 24, y0 + 170, 8, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        c.arc(x0 + 520, y0 + 195, 36, 0.15 * math.pi, 0.85 * math.pi); c.set_line_width(6); c.stroke()
        label(c, "ANY MUSIC YOU ENJOY", x0 + w / 2, y0 + 360, 36, a=a)
        label(c, "= THE SAME SHORT BOOST", x0 + w / 2, y0 + 412, 30, a=a * q, col=DGREEN)

# ---------- 4 styles (kitchen)
def _w_styles(c, s):
    ts = during(s, "taste")
    if ts:
        ball(c, BX + 160, GY - 250 + 40 * math.sin(s.T * 6), RED, r=26)
    _bruno(c, s, look=(1, -0.2) if ts else (-1, 0), pose="present" if ts else None, mood="excited" if ts else None)
    kiki(c, s, KX, look=(1, 0))

def styles_overlay(c, s):
    t = s.t; T = s.T
    bl, mt, dp, bt = B_(s, "believe"), B_(s, "match"), B_(s, "depends"), B_(s, "both")
    if not (bl["t0"] <= t < bt["t1"] + 3.0): return
    a = win(s, "believe", "both", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "LEARNING STYLES?", TEAL)
    if t < mt["t0"]:
        for k in range(10):
            q = ease(prog(t, bl["t0"] + 0.2 + 0.08 * k, bl["t0"] + 0.5 + 0.08 * k))
            person(c, x0 + 90 + 54 * k, y0 + 230, 2.0, a=a * q, col=TEAL if k < 9 else GREY)
        label(c, "9 IN 10 TEACHERS BELIEVED IT", x0 + w / 2, y0 + 360, 36, a=a, col=TEAL)
        label(c, "(ONE UK SURVEY)", x0 + w / 2, y0 + 410, 28, a=a, col=GREY)
    elif t < dp["t0"]:
        q = ease(prog(t, mt["t0"] + 0.4, mt["t0"] + 1.4))
        eye = (x0 + 150, y0 + 170); ear = (x0 + 150, y0 + 300)
        BS.eye_icon(c, eye[0], eye[1], 36, a=a)
        ell(c, ear[0], ear[1], 30, 44); c.set_source_rgba(1.0, 0.80, 0.70, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for yy, lab in ((eye[1], "PICTURE LESSON"), (ear[1], "SPOKEN LESSON")):
            arrow(c, x0 + 220, yy, x0 + 300, yy, a=a)
            label(c, lab, x0 + 440, yy + 12, 30, a=a)
        tick_cross(c, x0 + w - 70, y0 + 235, 34, False, a=a * q)
        label(c, "MATCHING DIDN'T HELP (2008)", x0 + w / 2, y0 + 410, 32, a=a * q, col=RED)
    elif t < bt["t0"]:
        q1 = ease(prog(t, dp["t0"] + 0.3, dp["t0"] + 0.9)); q2 = ease(prog(t, dp["t0"] + 1.0, dp["t0"] + 1.6))
        c.save(); c.translate(x0 + 170, y0 + 200)                              # a map: learn by looking
        rrect(c, -100, -80, 200, 160, 12); c.set_source_rgba(0.85, 0.94, 0.80, a * q1); c.fill_preserve()
        c.set_source_rgba(*INK, a * q1); c.set_line_width(5); c.stroke()
        c.move_to(-80, 50); c.curve_to(-20, -40, 20, 60, 80, -50); c.set_source_rgba(*RED, a * q1); c.set_line_width(5); c.stroke()
        c.restore()
        for k in range(3): note(c, x0 + 430 + 50 * k, y0 + 220 - 20 * math.sin(T * 3 + k), 1.1, a=a * q2)
        label(c, "A MAP: LOOK", x0 + 170, y0 + 340, 30, a=a * q1, col=DGREEN)
        label(c, "A SONG: LISTEN", x0 + 480, y0 + 340, 30, a=a * q2, col=PURPLE)
        label(c, "IT DEPENDS ON THE TOPIC", x0 + w / 2, y0 + 415, 32, a=a)
    else:
        q = ease(prog(t, bt["t0"] + 0.3, bt["t0"] + 1.3))
        bars(c, x0 + 90, y0 + 330, w - 180, (("WORDS", 0.5, GREY, ""), ("WORDS + PICTURES", 0.9, TEAL, "")),
             a=a, hmax=200, q=q, size=28)
        label(c, "LEARNED MORE: ALMOST EVERYONE", x0 + w / 2, y0 + 90, 30, a=a, col=TEAL)

# ---------- 5 practice (meadow)
def _w_practice(c, s):
    nap = during(s, "nap")
    if nap:
        zz(c, BX + 120, GY - 300, a=pop(s, "nap"), T=s.T)
    _bruno(c, s, look=(-1, 0), pose="chin" if nap else None, mood="happy" if nap else None)
    kiki(c, s, KX, look=(1, 0))

def practice_overlay(c, s):
    t = s.t; T = s.T
    pa, qu, rs = B_(s, "paths"), B_(s, "quarter"), B_(s, "rest")
    if not (pa["t0"] <= t < rs["t1"] + 3.0): return
    a = win(s, "paths", "rest", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "PRACTICE MAKES PERFECT?", DGREEN)
    if t < qu["t0"]:
        q = clamp(prog(t, pa["t0"] + 0.3, pa["t0"] + 2.6))
        pts = [(x0 + 90, y0 + 260), (x0 + 220, y0 + 160), (x0 + 360, y0 + 250), (x0 + 490, y0 + 150), (x0 + 590, y0 + 230)]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgba(*DGREEN, a); c.set_line_width(4 + 18 * q); c.set_line_join(1); c.stroke()
        for p in pts:
            c.arc(p[0], p[1], 22, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        f = (T * (0.6 + 1.6 * q)) % 1
        seg = min(3, int(f * 4)); u = f * 4 - seg
        c.arc(lerp(pts[seg][0], pts[seg + 1][0], u), lerp(pts[seg][1], pts[seg + 1][1], u), 12, 0, 2 * math.pi)
        c.set_source_rgba(*GOLD, a); c.fill()
        label(c, "PRACTICE %d" % (1 + int(9 * q)) if q < 1 else "PRACTICE 10", x0 + w / 2, y0 + 360, 34, a=a, col=GREY)
        label(c, "THE PATH GETS STRONGER", x0 + w / 2, y0 + 415, 32, a=a, col=DGREEN)
    elif t < rs["t0"]:
        q = clamp(prog(t, qu["t0"] + 0.4, qu["t0"] + 1.6))
        cx, cy, r = x0 + 200, y0 + 210, 110
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(0.90, 0.90, 0.88, a); c.fill()
        c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.26 * q); c.close_path()
        c.set_source_rgba(*DGREEN, a); c.fill()
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "PRACTICE", x0 + 470, y0 + 170, 36, a=a, col=DGREEN)
        label(c, "ABOUT 1/4", x0 + 470, y0 + 220, 44, a=a * q, col=DGREEN)
        label(c, "IN GAMES LIKE CHESS", x0 + 470, y0 + 262, 24, a=a * q, col=GREY)
        label(c, "88 STUDIES (2014)", x0 + w / 2, y0 + 410, 32, a=a)
    else:
        q = ease(prog(t, rs["t0"] + 0.3, rs["t0"] + 1.3))
        items = (("PRACTICE", DGREEN), ("WHEN YOU START", BLUE), ("YOUR BODY", ORANGE), ("GOOD COACHING", PURPLE))
        for k, (lab, col) in enumerate(items):
            qk = a * ease(prog(t, rs["t0"] + 0.2 + 0.3 * k, rs["t0"] + 0.6 + 0.3 * k))
            rrect(c, x0 + 80, y0 + 80 + 72 * k, w - 160, 56, 18); c.set_source_rgba(*col, 0.2 * qk); c.fill_preserve()
            c.set_source_rgba(*col, qk); c.set_line_width(4); c.stroke()
            label(c, lab, x0 + w / 2, y0 + 120 + 72 * k, 32, a=qk, col=col)
        label(c, "MANY THINGS ADD UP", x0 + w / 2, y0 + 425, 30, a=a * q)

# ---------- 6 cram (dusk)
def _w_cram(c, s):
    bk = during(s, "books")
    if bk:
        book(c, BX + 220, GY - 230, 0.9, a=pop(s, "books"))
        clock(c, BX + 380, GY - 420, 60, a=pop(s, "books"), hour=11, minute=50)
    _bruno(c, s, look=(1, 0.2) if bk else (-1, 0), pose="present" if bk else None, mood="wise" if bk else None)
    kiki(c, s, KX, look=(1, 0))

def forget_curve(c, x0, y0, w, h, a, q, spaced=False):
    c.move_to(x0, y0 - h); c.line_to(x0, y0); c.line_to(x0 + w, y0); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    N = 80
    c.move_to(x0, y0 - h * 0.95)
    for i in range(1, int(N * q) + 1):
        u = i / N
        if spaced:
            k = min(3, int(u * 4)); uu = u - k / 4
            v = 0.95 * math.exp(-uu * (3.5 / (k + 1)))                  # review resets, forgetting slows
            if k > 0 and abs(uu) < 1e-6: v = 0.95
        else:
            v = 0.95 * math.exp(-u * 5.0)
        c.line_to(x0 + w * u, y0 - h * v)
    c.set_source_rgba(*(DGREEN if spaced else RED), a); c.set_line_width(6); c.stroke()

def cram_overlay(c, s):
    t = s.t; T = s.T
    fg, eb, sp = B_(s, "forget"), B_(s, "ebbing"), B_(s, "spaced")
    if not (fg["t0"] <= t < sp["t1"] + 3.0): return
    a = win(s, "forget", "spaced", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "CRAMMING?", NAVY)
    if t < eb["t0"]:
        q = clamp(prog(t, fg["t0"] + 0.3, fg["t0"] + 2.4))
        forget_curve(c, x0 + 80, y0 + 330, w - 160, 230, a, q)
        label(c, "TEST DAY", x0 + 130, y0 + 370, 26, a=a, col=GREY); label(c, "A WEEK LATER", x0 + w - 150, y0 + 370, 26, a=a, col=GREY)
        label(c, "REMEMBERED", x0 + 150, y0 + 80, 26, a=a, col=GREY)
        label(c, "MOST OF IT FADES IN DAYS", x0 + w / 2, y0 + 425, 30, a=a, col=RED)
    elif t < sp["t0"]:
        q = clamp(prog(t, eb["t0"] + 0.3, eb["t0"] + 2.0))
        book(c, x0 + 160, y0 + 230, 1.0, a=a, col=NAVY)
        label(c, "1885", x0 + 160, y0 + 110, 56, a=a, col=NAVY)
        forget_curve(c, x0 + 330, y0 + 280, 250, 160, a, q)
        label(c, "THE FORGETTING CURVE", x0 + w / 2, y0 + 380, 36, a=a)
        label(c, "HERMANN EBBINGHAUS", x0 + w / 2, y0 + 425, 28, a=a, col=GREY)
    else:
        q = clamp(prog(t, sp["t0"] + 0.3, sp["t0"] + 2.6))
        forget_curve(c, x0 + 80, y0 + 300, w - 160, 200, a, q, spaced=True)
        calendar(c, x0 + w / 2 + 10, y0 + 370, 0.8, a=a, marks=tuple(k for k in (0, 2, 4, 6) if q * 8 > k))
        label(c, "SPREAD OVER DAYS: IT STAYS", x0 + w / 2, y0 + 80, 30, a=a, col=DGREEN)

# ---------- 7 language (river)
def _w_language(c, s):
    wd = during(s, "words")
    if wd:
        for k, w_ in enumerate(("WORDS", "MORE WORDS")):
            label(c, w_, BX + 260, GY - 420 + 60 * k, 40, a=pop(s, "words"), col=(BLUE, ORANGE)[k])
    _bruno(c, s, look=(1, -0.3) if wd else (-1, 0), pose="both_up" if wd else None, mood="wise" if wd else None)
    kiki(c, s, KX, look=(1, 0))

def language_overlay(c, s):
    t = s.t; T = s.T
    qz, cv, tn, tw = B_(s, "quiz"), B_(s, "curve"), B_(s, "ten"), B_(s, "twist")
    if not (qz["t0"] <= t < tw["t1"] + 3.0): return
    a = win(s, "quiz", "twist", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "KIDS AND LANGUAGES", BLUE)
    if t < cv["t0"]:
        q = clamp(prog(t, qz["t0"] + 0.2, qz["t0"] + 1.8))
        for k in range(30):
            if k < int(30 * q):
                person(c, x0 + 80 + (k % 10) * 55, y0 + 120 + (k // 10) * 80, 1.3, a=a, col=(BLUE, ORANGE, TEAL)[k % 3])
        label(c, "~670,000 PEOPLE", x0 + w / 2, y0 + 370, 44, a=a, col=BLUE)
        label(c, "TOOK A GRAMMAR QUIZ (2018)", x0 + w / 2, y0 + 420, 28, a=a)
    elif t < tn["t0"]:
        q = clamp(prog(t, cv["t0"] + 0.3, cv["t0"] + 2.2))
        bx0, bx1, by = x0 + 80, x0 + w - 60, y0 + 330
        c.move_to(bx0, by - 220); c.line_to(bx0, by); c.line_to(bx1, by); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        N = 60
        c.move_to(bx0, by - 190)
        for i in range(1, int(N * q) + 1):
            u = i / N                                            # ages 0..40 on the axis; drop after ~17
            age = 40 * u
            v = 190 if age < 17 else 190 - 120 * (1 - math.exp(-(age - 17) / 8))
            c.line_to(lerp(bx0, bx1, u), by - v)
        c.set_source_rgba(*BLUE, a); c.set_line_width(7); c.stroke()
        x17 = lerp(bx0, bx1, 17 / 40)
        c.move_to(x17, by - 230); c.line_to(x17, by); c.set_source_rgba(*GOLD, a * clamp(q * 2 - 0.6)); c.set_line_width(4); c.stroke()
        label(c, "~17", x17, by + 40, 28, a=a, col=(0.80, 0.55, 0.05))
        label(c, "AGE", bx1 - 30, by + 40, 26, a=a, col=GREY)
        label(c, "GRAMMAR LEARNING", x0 + 210, y0 + 80, 28, a=a, col=BLUE)
        label(c, "STRONG UNTIL ABOUT 17", x0 + w / 2, y0 + 425, 32, a=a)
    elif t < tw["t0"]:
        q = ease(prog(t, tn["t0"] + 0.3, tn["t0"] + 1.2))
        label(c, "10", x0 + w / 2, y0 + 250, 190, a=a, col=BLUE)
        label(c, "START BEFORE ABOUT 10", x0 + w / 2, y0 + 340, 36, a=a * q)
        label(c, "TO SOUND LIKE A NATIVE SPEAKER", x0 + w / 2, y0 + 400, 28, a=a * q, col=GREY)
    else:
        q = ease(prog(t, tw["t0"] + 0.4, tw["t0"] + 1.4))
        person(c, x0 + 200, y0 + 260, 3.4, a=a, col=ORANGE); person(c, x0 + 440, y0 + 260, 2.4, a=a, col=BLUE)
        label(c, "ADULT", x0 + 200, y0 + 310, 30, a=a, col=ORANGE); label(c, "CHILD", x0 + 440, y0 + 310, 30, a=a, col=BLUE)
        label(c, "FASTER AT FIRST", x0 + 200, y0 + 360, 26, a=a * q); label(c, "FURTHER IN THE END", x0 + 440, y0 + 360, 26, a=a * q)
        label(c, "ANY AGE CAN LEARN", x0 + w / 2, y0 + 425, 34, a=a * q, col=DGREEN)

# ---------- 8 bike (forest)
def _w_bike(c, s):
    fg = during(s, "forgetful")
    _bruno(c, s, look=(1, -0.3) if fg else (-1, 0), pose="chin" if fg else None, mood="panic" if fg else None,
           jump=bounce(s, "forgetful", 30, 0.4))
    if fg:
        for k in range(3):
            label(c, "?", BX + 120 + 50 * k, GY - 420 - 20 * math.sin(s.T * 4 + k), 60, a=pop(s, "forgetful"), col=PURPLE)
    kiki(c, s, KX, look=(1, 0))

def bike_overlay(c, s):
    t = s.t; T = s.T
    tw, mi, bt = B_(s, "two"), B_(s, "mirror"), B_(s, "better")
    if not (tw["t0"] <= t < bt["t1"] + 3.0): return
    a = win(s, "two", "better", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "NEVER FORGET HOW TO RIDE?", RED)
    if t < mi["t0"]:
        q = ease(prog(t, tw["t0"] + 0.4, tw["t0"] + 1.4))
        book(c, x0 + 170, y0 + 230, 0.9, a=a, col=BLUE)
        bike(c, x0 + 480, y0 + 250, 0.8, a=a * q, spin=T * 4)
        label(c, "FACTS + STORIES", x0 + 170, y0 + 330, 30, a=a, col=BLUE)
        label(c, "SKILLS", x0 + 480, y0 + 330, 30, a=a * q, col=RED)
        label(c, "KEPT IN DIFFERENT PLACES", x0 + w / 2, y0 + 415, 32, a=a)
    elif t < bt["t0"]:
        q = ease(prog(t, mi["t0"] + 0.4, mi["t0"] + 1.4))
        for k in range(3):
            xx = x0 + 130 + 200 * k
            rrect(c, xx - 70, y0 + 110, 140, 150, 12); c.set_source_rgba(*PAPER, a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
            label(c, "DAY %d" % (k + 1), xx, y0 + 95, 28, a=a, col=GREY)
            label(c, "?", xx, y0 + 215, 70, a=a * q, col=PURPLE)
        label(c, "\"HAVE I DONE THIS BEFORE?\"", x0 + w / 2, y0 + 340, 30, a=a * q, col=PURPLE)
        label(c, "HE FORGOT EVERY TIME", x0 + w / 2, y0 + 410, 32, a=a)
    else:
        q = clamp(prog(t, bt["t0"] + 0.3, bt["t0"] + 2.0))
        bars(c, x0 + 90, y0 + 330, w - 180, (("DAY 1", 0.9, GREY, "MANY ERRORS"), ("DAY 2", 0.5, ORANGE, ""),
                                              ("DAY 3", 0.2, DGREEN, "FEW")), a=a, hmax=200, q=q, size=28)
        label(c, "BUT HIS DRAWING GOT BETTER", x0 + w / 2, y0 + 425, 30, a=a * ease(prog(t, bt["t0"] + 1.6, bt["t0"] + 2.2)), col=DGREEN)

# ---------- 9 mistakes (tundra)
def _w_mistakes(c, s):
    wr = during(s, "wrong")
    if wr:
        tick_cross(c, BX + 260, GY - 400, 50, False, a=pop(s, "wrong"))
    _bruno(c, s, look=(1, -0.3) if wr else (-1, 0), pose="present" if wr else None, mood="sad" if wr else None)
    kiki(c, s, KX, look=(1, 0))

def mistakes_overlay(c, s):
    t = s.t; T = s.T
    gf, rm, sp = B_(s, "guessfirst"), B_(s, "remember"), B_(s, "surprise")
    if not (gf["t0"] <= t < sp["t1"] + 3.0): return
    a = win(s, "guessfirst", "surprise", e1=3.0)
    x0, y0, w, h = overlay_box(c, a, "DO MISTAKES HELP?", (0.86, 0.55, 0.05))
    if t < rm["t0"]:
        steps = (("GUESS", PURPLE), ("WRONG!", RED), ("LEARN THE ANSWER", DGREEN))
        for k, (lab, col) in enumerate(steps):
            qk = a * ease(prog(t, gf["t0"] + 0.3 + 0.6 * k, gf["t0"] + 0.8 + 0.6 * k))
            rrect(c, x0 + 90, y0 + 80 + 90 * k, w - 180, 66, 20); c.set_source_rgba(*col, 0.18 * qk); c.fill_preserve()
            c.set_source_rgba(*col, qk); c.set_line_width(4); c.stroke()
            label(c, lab, x0 + w / 2, y0 + 126 + 90 * k, 36, a=qk, col=col)
        label(c, "2009 MEMORY STUDY", x0 + w / 2, y0 + 410, 30, a=a, col=GREY)
    elif t < sp["t0"]:
        q = ease(prog(t, rm["t0"] + 0.3, rm["t0"] + 1.4))
        bars(c, x0 + 90, y0 + 330, w - 180, (("JUST READ IT", 0.5, GREY, ""), ("GUESSED FIRST", 0.75, DGREEN, "MORE")),
             a=a, hmax=200, q=q, size=28)
        label(c, "REMEMBERED LATER", x0 + w / 2, y0 + 90, 32, a=a)
    else:
        q = ease(prog(t, sp["t0"] + 0.3, sp["t0"] + 1.2))
        label(c, "\"I'M SURE!\"", x0 + 180, y0 + 170, 44, a=a, col=PURPLE)
        tick_cross(c, x0 + 180, y0 + 260, 44, False, a=a)
        arrow(c, x0 + 290, y0 + 220, x0 + 380, y0 + 220, a=a * q)
        c.arc(x0 + 490, y0 + 210, 80, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.92, 0.55, a * q); c.fill()
        label(c, "!", x0 + 490, y0 + 250, 120, a=a * q, col=(0.86, 0.55, 0.05))
        label(c, "SURPRISE MAKES IT STICK", x0 + w / 2, y0 + 410, 34, a=a * q, col=DGREEN)

# ---------- outro (meadow)
def _w_outro(c, s):
    t = s.t
    ag, ch, en = B_(s, "again"), B_(s, "cheer"), B_(s, "end")
    if t >= en["t0"]:
        pass
    elif t >= ch["t0"]:
        juggle(c, BX + 10, GY - 380, s.T, a=1.0, h=170, w=100)
    elif t >= ag["t0"]:
        juggle(c, KX + 10, GY - 330, s.T, a=1.0, h=150, w=90)
    ch_on = t >= ch["t0"]
    _bruno(c, s, look=(1, -0.5) if ch_on else (-1, 0), pose="both_up" if ch_on else None, mood="excited" if ch_on else None,
           jump=bounce(s, "cheer", 50, 0.5))
    kiki(c, s, KX, look=(1, 0), pose="both_up" if (ch_on or t >= ag["t0"]) else None)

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

WORLD = {"intro": w_intro, "olddog": simple_world(_w_olddog), "brain": simple_world(_w_brain),
         "mozart": simple_world(_w_mozart), "styles": simple_world(_w_styles), "practice": simple_world(_w_practice),
         "cram": simple_world(_w_cram), "language": simple_world(_w_language), "bike": simple_world(_w_bike),
         "mistakes": simple_world(_w_mistakes), "outro": simple_world(_w_outro)}

def learn_overlays(c, s):
    f = {"olddog": olddog_overlay, "brain": brain_overlay, "mozart": mozart_overlay, "styles": styles_overlay,
         "practice": practice_overlay, "cram": cram_overlay, "language": language_overlay, "bike": bike_overlay,
         "mistakes": mistakes_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno with three juggling balls mid-air: OLD DOG, NEW TRICKS?!"""
    T = 0.35
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "meadow", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    for (bx, by), col in zip(((1130, GY - 470), (1270, GY - 600), (1410, GY - 470)), BALLS):
        c.arc(bx, by, 34, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    IZ.dog(c, 1250, GY, s=1.0, t=1.0, mood="shock", look=(0.3, -1), pose="both_up")
    IZ.parrot(c, 1650, GY, s=0.95, t=1.0, mood="happy", look=(-1, 0), pose="point", flip=True)
    c.restore()
    E.paint_layer(c, "meadow", "front", camx, zoom)
    big_text(c, "OLD DOG,", 470, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "NEW TRICKS?!", 470, 470, 140, fill=(1.0, 0.82, 0.25), sw=20)
    c.save(); c.translate(480, 600); c.rotate(math.radians(-4))
    big_text(c, "9 LEARNING SAYINGS TESTED", 0, 0, 58, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = BS.sfx
E.WORLD = WORLD
E.MONTAGE = [("OLD DOG, NEW TRICKS?", "olddog"), ("LEFT OR RIGHT BRAIN?", "brain"), ("MOZART GENIUS?", "mozart"),
             ("PRACTICE MAKES PERFECT?", "practice"), ("KIDS LEARN FASTER?", "language"), ("NEVER FORGET?", "bike")]
E.MONTAGE_ART = montage_learn
E.TITLE_SUB = "Learning sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = learn_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "juggle", "drop", "hmm", "worry", "montage", "title", "card", "guess", "stamp", "idiom",
             "proof", "screen", "tries", "taxi", "mess", "halves", "scans", "bridge", "notes", "study", "fade",
             "forty", "mood", "taste", "believe", "match", "depends", "both", "nap", "paths", "quarter", "rest",
             "follow", "books", "forget", "ebbing", "spaced", "words", "quiz", "curve", "ten", "twist", "forgetful",
             "two", "mirror", "better", "wrong", "guessfirst", "remember", "surprise", "board_fill", "again", "cheer",
             "end")
E.TEXTS = dict(
    title="Can You Really Teach an Old Dog New Tricks? Learning Sayings Put to the Test 🐶",
    hook=("Can you really teach an old dog new tricks? Does Mozart make you smarter? Are you left-brained or "
          "right-brained? Kiki and Bruno put nine things people say about learning to the test. Guess along and keep "
          "score: it turns out guessing helps you learn."),
    facts=("Every fact is checked: the 2016 Vienna touchscreen study of pet dogs, the London taxi-driver brain studies "
           "(PNAS 2000), the 2013 study of about 1,000 brain scans (PLOS ONE), the 1993 Mozart study (Nature) and the 2010 "
           "review of about 40 studies (Intelligence), the 2008 learning-styles review (Psychological Science in the "
           "Public Interest), the 2014 review of 88 practice studies (Psychological Science), the forgetting curve and "
           "the spacing effect (Psychological Bulletin 2006), the 2018 grammar study of about 670,000 people "
           "(Cognition), Henry Molaison's mirror drawing (Milner 1962), and the 2009 guessing-first memory study."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #learning",
    tags=["idiom zoo", "learning sayings", "idioms", "english idioms", "learn english", "old dog new tricks",
          "left brain right brain", "mozart effect", "learning styles", "practice makes perfect", "cramming",
          "kids learn languages", "ride a bike", "learn from mistakes", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
