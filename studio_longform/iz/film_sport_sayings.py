# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Mar 3 2027) - "Why Is a Marathon 42 km? Sport Sayings Put to the Test"
(1920x1080, 30 fps). Bruno has a headband, a whistle and big plans to be Champion Bruno; Kiki tests nine sayings
from sport while he trains for everything at once. It ends with Bruno hanging up his headband.
(Dec 15: "throw in the towel" swapped for "jump the gun", because an IZ daily short covers the towel on Mar 7.)

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative; checked Dec 2026):
 1 "Jump the gun" comes from running races: starting before the starter's pistol, a false start; in print from the
   early 1900s (Merriam-Webster; Phrase Finder). World Athletics counts a push-off less than 0.100 s after the gun,
   measured by sensors in the blocks, as a false start.                                                         -> TRUE
 2 "On the ropes" comes from boxing: a beaten boxer is driven back against the ring ropes; figurative "close to
   defeat" from the 1920s (Merriam-Webster). Early prize fights (Broughton's rules, 1743) used a circle/"ring" of
   spectators; the London Prize Ring rules (1838) set a 24-foot square ring with ropes.                       -> TRUE
   (Dec 15: replaces "saved by the bell", already tested in the Dec 30 phrase-origins film.)
 3 "Hat trick" comes from cricket: in 1858 H. H. Stephenson took three wickets with three balls, and fans collected
   money to buy him a hat (ICC; Merriam-Webster).                                                              -> TRUE
 4 The marathon is 42 km because that's how far the messenger ran from Marathon to Athens: the legend's road is about
   40 km, and the first Olympic marathons varied; 42.195 km comes from the 1908 London Olympics course (Windsor Castle
   to the royal box), made the standard in 1921 (World Athletics; Olympics.com).                                -> MYTH
 5 "Throw your hat in the ring" comes from boxing: in the 1800s a challenger threw a hat into the ring to say "I'll
   fight"; Theodore Roosevelt used it for running for president in 1912 (Merriam-Webster; Phrase Finder).      -> TRUE
 6 A lucky charm can make you play better: one 2010 study found golfers putted better with a "lucky" ball (Damisch,
   Stoberock & Mussweiler), but larger repeat studies found no effect (Calin-Jageman & Caldwell 2014); the charm
   does nothing itself, and feeling calm and confident is what can help.                                      -> MOSTLY MYTH
 7 "Win hands down" comes from horse racing: a jockey far in front could relax and drop the hands on the reins and
   still win (mid-1800s; Merriam-Webster; Phrase Finder).                                                      -> TRUE
 8 You can really get a "second wind": many runners feel breathless early on and then suddenly find it easier as the
   body warms up and breathing and circulation catch up; exactly why is still debated (Britannica).        -> MOSTLY TRUE
 9 "Below the belt" comes from boxing rules: 1800s boxing rules banned punches below the waist (the London Prize
   Ring rules and the 1867 Queensberry rules) (Merriam-Webster).                                             -> TRUE
No voiced grunts or interjections: every line is a real sentence; bells, whistles and whooshes are SFX.

  python film_sport_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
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

SLUG = "IdiomZoo_Sport_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: can you really turn green with envy?"
GOLD = (1.0, 0.82, 0.25)
GREEN = (0.35, 0.72, 0.42)
BLUE = (0.35, 0.55, 0.90)
NAVY = (0.16, 0.24, 0.50)
WOOD = (0.62, 0.42, 0.24)
BAND = (0.92, 0.25, 0.30)
TOWEL = (0.98, 0.98, 0.96)
GLOVE = (0.85, 0.18, 0.18)
BRASS = (0.92, 0.72, 0.30)
GREY = (0.62, 0.64, 0.70)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you wearing a headband?", "sly", pad=0.2),
        B("Because I'm Champion Bruno now! Boxing, running, cricket. I'm going to win at everything.", "excited",
          act="band", pad=0.2),
        K("All of them? At once?", "happy", pad=0.1),
        B("I've already got the whistle. That's half the job.", "excited", act="whistle", pad=0.3),
        K("Well, every champion should know the sayings of sport. Today we're putting nine of them to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="gun", set="room", music="Life_of_Riley", n=1, chapter="1. Jump the gun",
         saying="'JUMP THE GUN' COMES FROM RUNNING RACES", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. Jump the gun comes from running races. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It comes from my garden. I jump over the hose all the time.", "happy", act="hop", pad=0.2),
        K("A running race starts with a loud bang from the starter's pistol. Every runner has to wait for that sound.",
          "wise", act="start", chip="WAIT FOR THE BANG"),
        K("A runner who leaves before the bang has jumped the gun. That's called a false start.",
          "wise", act="early", chip="TOO EARLY = FALSE START"),
        K("The saying comes from those races. It shows up in print about a hundred years ago.", "happy",
          act="print", chip="IN PRINT: EARLY 1900s"),
        K("Today, top sprinters stand on blocks with sensors. If you push off less than a tenth of a second after the bang, "
          "it counts as a false start, because nobody can react that fast.", "sly", act="blocks", chip="FASTER THAN 0.1 S = TOO EARLY"),
        B("So if I go before the bang, I'm not fast. I'm just early.", "happy", act="wait", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone jumps the gun, they do something too soon.", "wise", act="idiom",
          idiom=("jump the gun", "act too soon")),
        A("out", 0.9),
    ]),
    dict(key="bell", set="town", music="Investigations", n=2, chapter="2. On the ropes",
         saying="'ON THE ROPES' COMES FROM BOXING", verdict="TRUE", board="'On the ropes' comes from boxing", beats=[
        A("in", 0.8),
        K("Saying number two. On the ropes comes from boxing. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Ropes are for skipping. I skip every morning. Nearly.", "excited", act="ring", pad=0.2),
        K("A boxing ring has ropes all the way round it, so the fighters can't tumble out.", "wise",
          act="patent", chip="ROPES ALL ROUND THE RING"),
        K("A boxer who's losing gets pushed back and back, until they're leaning on the ropes, with nowhere left to go.",
          "sly", act="norecord", chip="BACK ON THE ROPES"),
        K("About a hundred years ago, people started saying on the ropes about anyone close to losing, in the ring or out of it.",
          "wise", chip="NOW: CLOSE TO LOSING"),
        K("And here's a twist. A boxing ring is square. In the seventeen hundreds, fighters fought inside a circle on the ground, with a ring of people watching.",
          "happy", act="round", chip="A SQUARE 'RING'"),
        K("Ropes and a square came in eighteen thirty eight. The name ring just stayed.", "sly",
          chip="1838: SQUARE, WITH ROPES"),
        B("Then I'll stay right in the middle. Far away from those ropes.", "happy", act="relief", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if someone is on the ropes, they're in big trouble and close to losing.", "wise", act="idiom",
          idiom=("on the ropes", "close to losing")),
        A("out", 0.9),
    ]),
    dict(key="hattrick", set="meadow", music="Monkeys_Spinning_Monkeys", n=3, chapter="3. Hat trick",
         saying="'HAT TRICK' COMES FROM CRICKET", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. A hat trick comes from cricket. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! A hat trick is a magic trick. You pull a rabbit out of a hat.", "excited", act="magic", pad=0.2),
        K("In cricket, the bowler throws the ball at three wooden sticks called the wicket. Knock them down, and the batter is out.",
          "wise", act="wicket", chip="HIT THE WICKET: OUT!"),
        K("In eighteen fifty eight, a bowler called H. H. Stephenson got three batters out with three balls in a row.",
          "wise", act="three", chip="3 BALLS, 3 OUTS: 1858"),
        K("The fans were so impressed that they collected money and bought him a brand new hat.", "happy",
          act="newhat", chip="A NEW HAT!"),
        K("After that, three in a row became a hat trick. Now it's used in football and hockey too.", "wise",
          chip="NOW IN EVERY SPORT"),
        K("In football, a hat trick is when one player scores three goals in the same game.", "happy",
          chip="FOOTBALL: 3 GOALS, 1 PLAYER"),
        B("I'd like a hat as well. I've scored zero in a row.", "happy", act="wanthat", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So a hat trick means doing something three times in a row.", "wise", act="idiom",
          idiom=("a hat trick", "three successes in a row")),
        A("out", 0.9),
    ]),
    dict(key="marathon", set="river", music="Fluffing_a_Duck", n=4, chapter="4. The marathon",
         saying="A MARATHON IS 42 KM BECAUSE THAT'S HOW FAR THE MESSENGER RAN", verdict="MYTH", board="A marathon is 42 km because of the messenger", beats=[
        A("in", 0.8),
        K("Saying number four. A marathon is forty two kilometres, because that's how far an ancient messenger ran, from Marathon to Athens. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I ran it this morning. Well, to the gate.", "excited", act="jog", pad=0.2),
        K("The old Greek story says a messenger ran from Marathon to Athens with news of a battle. That road is about forty kilometres.",
          "wise", act="legend", chip="THE LEGEND: ABOUT 40 KM"),
        K("At the first modern Olympics, the marathons were about that long, and not always the same.", "wise",
          act="varied", chip="EARLY RACES: ALL DIFFERENT"),
        K("Then in nineteen oh eight, in London, the race started at Windsor Castle and finished in front of the royal box.",
          "happy", act="london", chip="LONDON, 1908"),
        K("That course was forty two point one nine five kilometres, and in nineteen twenty one it became the official distance.",
          "wise", act="official", chip="42.195 KM: OFFICIAL IN 1921"),
        B("So the extra two kilometres were for the king and queen.", "happy", act="bow", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when something is a marathon, not a sprint, it's a long job that needs a steady pace.", "wise", act="idiom",
          idiom=("a marathon, not a sprint", "a long job that needs a steady pace")),
        A("out", 0.9),
    ]),
    dict(key="hatring", set="forest", music="Quirky_Dog", n=5, chapter="5. Hat in the ring",
         saying="'THROW YOUR HAT IN THE RING' COMES FROM BOXING", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Throw your hat in the ring comes from boxing too. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! If I throw my hat in the ring, I'll just lose my hat.", "happy", act="clutch", pad=0.2),
        K("In the eighteen hundreds, boxing matches were often open to anyone brave enough to have a go.", "wise",
          act="open", chip="ANYONE COULD FIGHT"),
        K("If you wanted to fight, you threw your hat into the ring. It meant: I'm in!", "happy",
          act="tossin", chip="HAT IN = I'M IN"),
        K("In nineteen twelve, Theodore Roosevelt used it about running for president. My hat is in the ring!", "wise",
          act="tr", chip="1912: RUNNING FOR PRESIDENT"),
        B("I'll throw my headband in instead. It's easier to find.", "excited", act="bandin", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you throw your hat in the ring, you say you'll join the contest.", "wise", act="idiom",
          idiom=("throw your hat in the ring", "say you'll join a contest")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="charm", set="kitchen", music="Sneaky_Snitch", n=6, chapter="6. Lucky charms",
         saying="A LUCKY CHARM CAN MAKE YOU PLAY BETTER", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. A lucky charm can make you play better. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! This is my lucky sock. I've never lost while wearing it. I've also never played.", "excited",
          act="sock", pad=0.2),
        K("Lots of athletes have lucky socks, lucky routines and lucky charms.", "wise", act="athletes",
          chip="LUCKY SOCKS, LUCKY ROUTINES"),
        K("In twenty ten, one study found that golfers putted better when they were told their ball was lucky.", "wise",
          act="study", chip="2010: 'LUCKY' BALL, BETTER PUTTS"),
        K("But when other scientists repeated it with many more people, the lucky effect disappeared.", "sly",
          act="repeat", chip="BIGGER TESTS: NO EFFECT"),
        K("A charm can't change the ball. At most, it helps you feel calm and confident, and that part can help.", "wise",
          act="calm", chip="CALM HELPS. THE CHARM DOESN'T"),
        B("So my sock is just a sock.", "sad", act="sadsock", pad=0.2),
        K("A calm, happy sock, though. If it helps you feel brave, keep wearing it.", "happy", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you keep your fingers crossed, you hope for good luck.", "wise", act="idiom",
          idiom=("keep your fingers crossed", "hope for good luck")),
        A("out", 0.9),
    ]),
    dict(key="hands", set="tundra", music="Life_of_Riley", n=7, chapter="7. Hands down",
         saying="'WIN HANDS DOWN' COMES FROM HORSE RACING", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. Win hands down comes from horse racing. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I always win with my hands up. Like this!", "excited", act="handsup", pad=0.2),
        K("In a race, a jockey holds the reins tight and pushes the horse with their hands to go faster.", "wise",
          act="reins", chip="HANDS UP: PUSHING HARD"),
        K("But a jockey who was far in front could relax, let the reins go loose, and drop their hands.", "wise",
          act="drop", chip="FAR AHEAD: HANDS DOWN"),
        K("They'd still win, without even trying. People were saying it in the eighteen hundreds.", "happy",
          chip="WIN WITHOUT TRYING"),
        K("Soon the saying left the racetrack. Now you can win a game, a quiz, or an argument hands down.", "wise",
          chip="NOW: ANY EASY WIN"),
        B("Then I'll put my hands down. Am I winning?", "happy", act="handsdown", pad=0.2),
        K("Bruno, you need a horse first. And a race.", "sly", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if you win hands down, you win very easily.", "wise", act="idiom",
          idiom=("win hands down", "win very easily")),
        A("out", 0.9),
    ]),
    dict(key="wind", set="dusk", music="Wallpaper", n=8, chapter="8. Second wind",
         saying="YOU CAN REALLY GET A 'SECOND WIND'", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. When you're running and tired, you can suddenly get a second wind. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I only have one wind. And it's coming out of my mouth very fast.", "panic", act="pant", pad=0.2),
        K("Lots of runners say the first few minutes feel awful. You puff, and your legs feel heavy.", "wise",
          act="hard", chip="FIRST MINUTES: HARD"),
        K("Then, suddenly, it gets easier. Your breathing settles down, and you feel like you could keep going.", "happy",
          act="easy", chip="THEN: SUDDENLY EASIER"),
        K("Your body warms up, and your heart and lungs catch up with your muscles. But scientists still argue about exactly why.",
          "wise", act="catch", chip="THE BODY CATCHES UP"),
        K("It's real for lots of people, but not for everyone, every time. So it's mostly true.", "sly",
          chip="REAL, NOT ALWAYS"),
        B("I've got it! My second wind! Oh. No. It's gone again.", "excited", act="burst", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So when you get a second wind, you find new energy to keep going.", "wise", act="idiom",
          idiom=("get a second wind", "find new energy to keep going")),
        A("out", 0.9),
    ]),
    dict(key="belt", set="day", music="Carefree", n=9, chapter="9. Below the belt",
         saying="'BELOW THE BELT' COMES FROM BOXING RULES", verdict="TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. Below the belt comes from the rules of boxing. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! It comes from trousers. Everything below the belt is trousers.", "happy", act="trousers", pad=0.2),
        K("Early boxing was very rough. So in the eighteen hundreds, boxing got proper written rules.", "wise",
          act="rules", chip="1800s: BOXING GETS RULES"),
        K("One of the most famous rules says: no punching below the waist, where the belt goes.", "wise",
          act="line", chip="NO PUNCHES BELOW THE BELT"),
        K("The famous Queensberry Rules of eighteen sixty seven also brought in boxing gloves, and rounds of three minutes.",
          "wise", chip="1867: GLOVES + 3-MINUTE ROUNDS"),
        K("A punch down there was a foul. It was against the rules, and very unfair.", "happy",
          act="foul", chip="FOUL!"),
        B("Good. My trousers are safe.", "happy", act="safe", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if something is below the belt, it's unfair and hurtful.", "wise", act="idiom",
          idiom=("below the belt", "unfair and hurtful")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's five true, one mostly true, one mostly myth, and two myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got two of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I've trained all day, I've tried every sport, and I've decided something.", "happy", act="decide"),
        K("That you're a champion?", "happy", pad=0.1),
        B("That I'm hanging up my headband. Champions need a nap. Catch!", "excited", act="toss", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "band": [("boing", 0.1, 0.5)], "whistle": [("whistle", 0.2, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "hop": [("boing", 0.1, 0.5)], "start": [("bump", 0.4, None)], "early": [("whoosh", 0.3, 0.35)],
    "print": [("ding", 0.3, None)], "blocks": [("tick", 0.3 + 0.4 * i, None) for i in range(3)], "wait": [("sparkle", 0.2, 0.5)], "ring": [("boing", 0.2, 0.5)], "patent": [("ding", 0.3, None)],
    "norecord": [("whoosh", 0.2, 0.35)], "round": [("ding", 0.4, None)], "relief": [("sparkle", 0.2, 0.5)],
    "magic": [("sparkle", 0.3, 0.6)], "wicket": [("tock", 0.6, None)], "three": [("tock", 0.3 + 0.5 * i, None) for i in range(3)],
    "newhat": [("boing", 0.3, 0.5)], "jog": [("tick2", 0.2 + 0.3 * i, None) for i in range(4)],
    "london": [("ding", 0.3, None)], "bow": [("sparkle", 0.2, 0.5)], "tossin": [("whoosh", 0.3, 0.35)],
    "bandin": [("whoosh", 0.3, 0.35)], "sock": [("sparkle", 0.2, 0.5)], "repeat": [("dundun", 0.2, None)],
    "sadsock": [("boing", 0.3, 0.4)], "handsup": [("boing", 0.2, 0.4)], "drop": [("swish", 0.3, None)],
    "handsdown": [("ding", 0.3, None)], "pant": [("whoosh", 0.2, 0.3)], "easy": [("sparkle", 0.3, 0.5)],
    "burst": [("boing", 0.2, 0.5)], "line": [("swish", 0.3, None)], "foul": [("whistle", 0.2, None)],
    "safe": [("sparkle", 0.2, 0.5)], "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "toss": [("whoosh", 0.4, 0.35)], "end": [("bell", 0.2, None)],
}


def sfx(kind, dur=None):
    SR = E.SR
    if kind == "bell":                              # a boxing-ring bell: bright metal partials, fast decay
        d = dur or 1.6; n = int(SR * d); t = np.arange(n) / SR
        x = sum(amp * np.sin(2 * np.pi * f * t) for f, amp in ((1180, 1.0), (2950, 0.5), (4120, 0.3), (5600, 0.15)))
        x = x * np.exp(-t * 3.2)
        return (x / (np.abs(x).max() + 1e-9) * 0.22).astype(np.float32)
    if kind == "whistle":                           # referee whistle: two-tone trill with a short attack
        d = dur or 0.7; n = int(SR * d); t = np.arange(n) / SR
        f = 2900 + 120 * np.sign(np.sin(2 * np.pi * 28 * t))
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.02) * np.exp(-np.clip(t - d + 0.15, 0, None) * 30)
        return (x * 0.12).astype(np.float32)
    if kind == "tock":                              # wooden knock (ball on the wicket)
        d = 0.25; n = int(SR * d); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * 620 * t) * np.exp(-t * 38) + 0.4 * np.sin(2 * np.pi * 1450 * t) * np.exp(-t * 60)
        return (x / (np.abs(x).max() + 1e-9) * 0.25).astype(np.float32)
    return BS.sfx(kind, dur)


# ================================================================== props (world space unless noted)
def headband(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-96, 8); c.curve_to(-60, -14, 60, -14, 96, 8); c.line_to(96, 30); c.curve_to(60, 8, -60, 8, -96, 30); c.close_path()
    c.set_source_rgba(*BAND, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(-90, 20); c.curve_to(-130, 30, -140, 60, -128, 80); c.set_source_rgba(*BAND, a); c.set_line_width(12); c.stroke()
    c.restore()

def band_on(c, s, bob, x=BX):
    headband(c, x + 6, GY - 330 + bob, 0.62)

def whistle(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -40, -18, 70, 36, 16); c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(30, 0, 18, 0, 2 * math.pi); c.set_source_rgba(*GREY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.restore()

def towel(c, x, y, s=1.0, a=1.0, ang=0.0, flutter=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-70, -50)
    c.curve_to(-20, -60 + 10 * flutter, 20, -40 - 10 * flutter, 70, -50)
    c.line_to(60, 60); c.curve_to(20, 70 + 10 * flutter, -20, 50, -60, 60); c.close_path()
    c.set_source_rgba(*TOWEL, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k in (-1, 1):
        c.move_to(-66, 10 * k + 25); c.line_to(64, 10 * k + 25); c.set_source_rgba(*BLUE, a); c.set_line_width(6); c.stroke()
    c.restore()

def sponge(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -55, -35, 110, 70, 22); c.set_source_rgba(0.98, 0.85, 0.35, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for (px, py) in ((-25, -10), (10, 8), (30, -15), (-5, 15)):
        c.arc(px, py, 6, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.68, 0.20, a); c.fill()
    c.restore()

def ring_ropes(c, x0, x1, y, a=1.0):
    for k in range(3):
        yy = y - 60 * k
        c.move_to(x0, yy); c.line_to(x1, yy); c.set_source_rgba(*(RED if k == 1 else (0.95, 0.95, 0.95)), a); c.set_line_width(8); c.stroke()
    for xx in (x0, x1):
        rrect(c, xx - 12, y - 150, 24, 170, 6); c.set_source_rgba(0.25, 0.30, 0.45, a); c.fill()

def bell(c, x, y, s=1.0, a=1.0, swing=0.0):
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    c.move_to(-50, 40); c.curve_to(-50, -30, -30, -60, 0, -60); c.curve_to(30, -60, 50, -30, 50, 40); c.close_path()
    c.set_source_rgba(*BRASS, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, 0, 40, 56, 10); c.set_source_rgba(*BRASS, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.arc(0, 52, 10, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def coffin_bell(c, x, y, s=1.0, a=1.0, swing=0.0):
    """A cartoon grave marker with a little bell on a post (no body, nothing grim)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-70, 0); c.line_to(-70, -150); c.curve_to(-70, -210, 70, -210, 70, -150); c.line_to(70, 0); c.close_path()
    c.set_source_rgba(0.70, 0.72, 0.76, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(110, 0); c.line_to(110, -200); c.line_to(150, -200); c.set_source_rgba(*WOOD, a); c.set_line_width(8); c.stroke()
    c.restore()
    bell(c, x + 150 * s, y - 175 * s, 0.4 * s, a, swing)

def cricket_wicket(c, x, y, s=1.0, a=1.0, fall=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, dx in enumerate((-30, 0, 30)):
        ang = (-0.5 + 0.5 * k) * fall
        c.save(); c.translate(dx, 0); c.rotate(ang)
        rrect(c, -7, -160, 14, 160, 5); c.set_source_rgba(0.95, 0.85, 0.60, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        c.restore()
    for k, dx in enumerate((-15, 15)):
        by = -166 - 60 * fall + 40 * fall * k; bx = dx + 50 * fall * (1 if k else -1)
        rrect(c, bx - 16, by - 5, 32, 10, 4); c.set_source_rgba(0.95, 0.85, 0.60, a); c.fill()
    c.restore()

def ball(c, x, y, r=18, a=1.0, col=(0.80, 0.15, 0.15)):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.arc(x, y, r * 0.75, -0.6, 0.6); c.set_source_rgba(1, 1, 1, a); c.set_line_width(2); c.stroke()

def top_hat(c, x, y, s=1.0, a=1.0, col=(0.18, 0.18, 0.22)):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 90, 18); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.rectangle(-55, -110, 110, 110); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.rectangle(-55, -28, 110, 18); c.set_source_rgba(*BAND, a); c.fill()
    c.restore()

def sock(c, x, y, s=1.0, a=1.0, droop=0.0):
    c.save(); c.translate(x, y); c.rotate(droop); c.scale(s, s)
    c.move_to(-25, -110); c.line_to(25, -110); c.line_to(25, 0); c.curve_to(25, 30, 80, 20, 80, 45); c.curve_to(80, 70, -25, 70, -25, 30); c.close_path()
    c.set_source_rgba(0.98, 0.98, 0.98, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in range(2):
        c.rectangle(-25, -100 + 22 * k, 50, 10); c.set_source_rgba(*BAND, a); c.fill()
    c.restore()

def clover(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(4):
        ang = k * math.pi / 2 + math.pi / 4
        c.save(); c.rotate(ang); c.translate(0, -26); heart(c, 0, 0, 28, GREEN, a=a); c.restore()
    c.move_to(0, 0); c.curve_to(6, 30, 18, 50, 10, 70); c.set_source_rgba(*GREEN, a); c.set_line_width(6); c.stroke()
    c.restore()

def golf_putt(c, x, y, s=1.0, a=1.0, q=0.0, hole=True):
    """A green, a hole and a rolling ball; q = 0..1 how far the ball has rolled."""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 230, 40); c.set_source_rgba(0.45, 0.78, 0.40, a); c.fill()
    if hole:
        ell(c, 160, 0, 20, 7); c.set_source_rgba(0.1, 0.1, 0.1, a); c.fill()
        c.move_to(160, -2); c.line_to(160, -120); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.move_to(160, -120); c.line_to(210, -105); c.line_to(160, -90); c.close_path(); c.set_source_rgba(*RED, a); c.fill()
    bx = lerp(-180, 160, q)
    c.arc(bx, -10 if q < 0.98 else 4, 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def horse_rider(c, x, y, s=1.0, a=1.0, T=0.0, hands_down=False, col=(0.55, 0.35, 0.22)):
    """A simple galloping horse and jockey, side view, facing right."""
    c.save(); c.translate(x, y); c.scale(s, s)
    g = math.sin(T * 10)
    for k, lx in enumerate((-70, -40, 50, 80)):            # legs
        ph = g * (1 if k % 2 else -1)
        c.move_to(lx, -90); c.line_to(lx + 22 * ph, -10); c.set_source_rgba(*col, a); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ell(c, 0, -110, 110, 40); c.set_source_rgba(*col, a); c.fill()
    c.move_to(90, -120); c.line_to(150, -190); c.set_line_width(36); c.stroke()
    ell(c, 165, -195, 34, 20); c.fill()
    c.move_to(-105, -120); c.curve_to(-150, -110, -160, -60, -150, -40); c.set_source_rgba(0.25, 0.15, 0.10, a); c.set_line_width(12); c.stroke()
    # jockey
    c.move_to(10, -150); c.line_to(30, -210); c.set_source_rgba(*BAND, a); c.set_line_width(22); c.stroke()
    c.arc(38, -232, 18, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.82, 0.70, a); c.fill()
    c.arc(38, -238, 19, math.pi, 2 * math.pi); c.set_source_rgba(*BLUE, a); c.fill()
    hy = -150 if hands_down else -190
    c.move_to(28, -200); c.line_to(80, hy); c.set_source_rgba(*BAND, a); c.set_line_width(10); c.stroke()
    c.move_to(80, hy); c.curve_to(110, hy + (40 if hands_down else 10), 130, -180, 150, -185)
    c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def medal(c, x, y, s=1.0, a=1.0, txt=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-30, -120); c.line_to(0, -40); c.line_to(30, -120); c.set_source_rgba(*BLUE, a); c.set_line_width(14); c.stroke()
    c.arc(0, 0, 44, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    if txt: label(c, txt, 0, 14, 40, a=a)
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

# ---------- intro (day)
def w_intro(c, s):
    t = s.t; wh = B_(s, "whistle")
    zoom = 1.0 + 0.08 * ease(prog(t, wh["t0"], wh["t0"] + 0.3)) * (1 - ease(prog(t, wh["t1"], wh["t1"] + 0.6)))
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    bd, wh = B_(s, "band"), B_(s, "whistle")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if wh["t0"] <= t < wh["t1"] + 0.6 else None, jump=bounce(s, "band"))
    if t >= wh["t0"]:
        whistle(c, BX + 120, GY - 230 + bob, 0.8 * pop(s, "whistle"))
    if t >= bd["t0"]:
        headband(c, BX + 6, GY - 330 + bob - 200 * (1 - ease(prog(t, bd["t0"], bd["t0"] + 0.4))), 0.62)
    kiki(c, s, KX, look=(1, 0))

def montage_sport(c, who, T):
    if who == "gun":
        _bang(c, W / 2, 700, 230 + 20 * math.sin(T * 6), 1.0)
    elif who == "bell":
        bell(c, W / 2, 700, 2.6, swing=0.3 * math.sin(T * 8))
    elif who == "hat":
        cricket_wicket(c, W / 2 - 180, 900, 2.0, fall=0.5 + 0.5 * math.sin(T * 2))
        top_hat(c, W / 2 + 260, 820, 1.6)
    elif who == "marathon":
        medal(c, W / 2, 760, 2.4, txt="42")
    elif who == "charm":
        sock(c, W / 2 - 160, 820, 2.0); clover(c, W / 2 + 220, 680, 2.4)
    else:
        horse_rider(c, W / 2 - 60, 960, 1.6, T=T)

# ---------- 1 jump the gun (room)
def w_gun(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_gun(c, s)

def _w_gun(c, s):
    t = s.t
    hp, ea = B_(s, "hop"), B_(s, "early")
    bob = dog_bob(s, mouth(s, "bruno"))
    dash = 0.0
    if ea["t0"] <= t < ea["t1"]:                            # Bruno dashes off early, then sheepishly walks back
        q = prog(t, ea["t0"] + 0.2, ea["t1"])
        dash = 140 * math.sin(math.pi * q)
    bruno(c, s, BX + dash, look=(1, 0) if dash > 5 else (-1, 0), jump=bounce(s, "hop", h=90, d=0.6),
          pose="present" if hp["t0"] <= t < hp["t1"] + 0.6 else None)
    band_on(c, s, bob, BX + dash)
    kiki(c, s, KX, look=(1, 0))

def _bang(c, x, y, r, a):
    c.save(); c.translate(x, y); c.new_path()
    for k in range(24):
        rr = r if k % 2 == 0 else r * 0.62; ang = k * math.pi / 12
        (c.move_to if k == 0 else c.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    c.close_path(); c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.restore()
    label(c, "BANG!", x, y + 16, 46, a=a, col=RED)

def gun_overlay(c, s):
    t = s.t
    st, ea, pr, bl = B_(s, "start"), B_(s, "early"), B_(s, "print"), B_(s, "blocks")
    if not (st["t0"] <= t < bl["t1"] + 1.5): return
    a = win(s, "start", "blocks", e1=1.5)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE START OF A RACE")
    lx = x0 + 250                                             # the start line
    c.set_source_rgba(*INK, a); c.rectangle(lx - 4, y0 + 90, 8, 300); c.fill()
    lanes = [y0 + 150, y0 + 240, y0 + 330]
    if t < pr["t0"]:
        q = ease(prog(t, st["t0"] + 0.3, st["t0"] + 0.9))
        for k, ly in enumerate(lanes):
            ahead = 0.0
            if t >= ea["t0"] and k == 1:
                ahead = 160 * ease(prog(t, ea["t0"] + 0.2, ea["t0"] + 1.0))
            c.arc(lx - 50 + ahead, ly, 26, 0, 2 * math.pi); c.set_source_rgba(*(RED if (k == 1 and ahead > 0) else IZ.TEAL), a * q); c.fill()
        if t < ea["t0"]:
            _bang(c, x0 + 520, y0 + 170, 90 * ease(prog(t, st["t0"] + 1.6, st["t0"] + 2.0)), a)
        else:
            q2 = ease(prog(t, ea["t0"] + 1.0, ea["t0"] + 1.4))
            label(c, "FALSE START", x0 + 480, y0 + 120, 44, a=a * q2, col=RED)
            label(c, "NO BANG YET", x0 + 480, y0 + 170, 28, a=a * q2)
    elif t < bl["t0"]:
        q = ease(prog(t, pr["t0"] + 0.2, pr["t0"] + 0.8))
        label(c, "EARLY 1900s", x0 + w / 2, y0 + 230, 80, a=a * q, col=GOLD)
        label(c, "'JUMP THE GUN' IN PRINT", x0 + w / 2, y0 + 300, 34, a=a * q)
    else:
        q = ease(prog(t, bl["t0"] + 0.2, bl["t0"] + 0.8))
        label(c, "0.1 S", x0 + w / 2, y0 + 220, 110, a=a * q, col=RED)
        label(c, "FASTER THAN THIS = FALSE START", x0 + w / 2, y0 + 300, 32, a=a * q)

# ---------- 2 saved by the bell (town)
def w_bell(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_bell(c, s)

def _w_bell(c, s):
    t = s.t; T = s.T
    rg, rl = B_(s, "ring"), B_(s, "relief")
    bob = dog_bob(s, mouth(s, "bruno"))
    shake = 0
    hopp = 40 * abs(math.sin(T * 7)) if rg["t0"] <= t < rg["t1"] else 0
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if rg["t0"] <= t < rg["t1"] else None, jump=hopp)
    band_on(c, s, bob, BX + shake)
    kiki(c, s, KX, look=(1, 0))

def bell_overlay(c, s):
    t = s.t; T = s.T
    pt, nr, rd = B_(s, "patent"), B_(s, "norecord"), B_(s, "round")
    if not (pt["t0"] <= t < rd["t1"] + 2.6): return
    a = win(s, "patent", "round", e1=2.6)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="IN THE BOXING RING")
    if t < rd["t0"]:
        q = ease(prog(t, pt["t0"] + 0.2, pt["t0"] + 0.8))
        c.save(); rrect(c, x0, y0, w, h, 30); c.clip()
        ring_ropes(c, x0 + 60, x0 + w - 60, y0 + 380, a * q)
        c.restore()
        if t < nr["t0"]:
            label(c, "ROPES ALL ROUND", x0 + w / 2, y0 + 130, 40, a=a * q)
        else:
            q2 = ease(prog(t, nr["t0"] + 0.2, nr["t0"] + 1.0))
            gx = x0 + w / 2 + 120 * q2                       # a pair of gloves pushed back to the ropes
            for dy in (0, 70):
                c.arc(gx + 140, y0 + 250 + dy, 34, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.fill_preserve()
                c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
            arrow(c, x0 + 120, y0 + 285, gx + 80, y0 + 285, a=a * q2)
            label(c, "PUSHED BACK", x0 + 220, y0 + 150, 40, a=a * q2, col=RED)
    else:
        q = ease(prog(t, rd["t0"] + 0.2, rd["t0"] + 1.0))
        cx, cy = x0 + 200, y0 + 260
        c.arc(cx, cy, 110, 0, 2 * math.pi); c.set_source_rgba(*INK, a * q); c.set_line_width(6); c.stroke()
        label(c, "1700s: A CIRCLE", cx, y0 + 420, 30, a=a * q)
        q2 = ease(prog(t, rd["t0"] + 1.4, rd["t0"] + 2.2))
        sx = x0 + 480
        rrect(c, sx - 110, cy - 110, 220, 220, 8); c.set_source_rgba(*RED, a * q2); c.set_line_width(6); c.stroke()
        for k in range(3):
            c.move_to(sx - 110, cy - 70 + 50 * k); c.line_to(sx + 110, cy - 70 + 50 * k)
            c.set_source_rgba(0.95, 0.95, 0.95, a * q2); c.set_line_width(4); c.stroke()
        label(c, "1838: A SQUARE", sx, y0 + 420, 30, a=a * q2, col=RED)

# ---------- 3 hat trick (meadow)
def w_hattrick(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_hattrick(c, s)

def _w_hattrick(c, s):
    t = s.t; T = s.T
    mg, wh = B_(s, "magic"), B_(s, "wanthat")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if mg["t0"] <= t < mg["t1"] + 0.6 else None)
    if mg["t0"] <= t < mg["t1"] + 0.8:
        q = pop(s, "magic")
        top_hat(c, BX + 170, GY - 190 + bob, 0.6 * q)
        if t > mg["t0"] + 0.6: stars_ring(c, BX + 170, GY - 300 + bob, T)
    if t >= wh["t0"]:
        top_hat(c, BX + 6, GY - 330 + bob - 200 * (1 - ease(prog(t, wh["t0"] + 0.6, wh["t0"] + 1.0))), 0.5,
                a=1 if t >= wh["t0"] + 0.6 else 0)
    else:
        band_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def hattrick_overlay(c, s):
    t = s.t; T = s.T
    wk, th, nh = B_(s, "wicket"), B_(s, "three"), B_(s, "newhat")
    if not (wk["t0"] <= t < nh["t1"] + 2.4): return
    a = win(s, "wicket", "newhat", e1=2.4)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="CRICKET, 1858")
    if t < th["t0"]:
        q = prog(t, wk["t0"] + 0.4, wk["t0"] + 1.2)
        fall = ease(prog(t, wk["t0"] + 1.2, wk["t0"] + 1.6))
        cricket_wicket(c, x0 + 470, y0 + 380, 1.0, a=a, fall=fall)
        if q < 1: ball(c, lerp(x0 + 90, x0 + 450, q), y0 + 300 - 60 * math.sin(math.pi * q), 16, a=a)
        label(c, "THE WICKET", x0 + 470, y0 + 150, 32, a=a)
    else:
        for k in range(3):
            q = ease(prog(t, th["t0"] + 0.3 + 0.5 * k, th["t0"] + 0.7 + 0.5 * k))
            cx = x0 + 140 + 190 * k
            cricket_wicket(c, cx, y0 + 330, 0.7, a=a * max(q, 0.35), fall=q)
            label(c, "OUT" if q > 0.5 else "", cx, y0 + 380, 34, a=a * q, col=RED)
        if t >= nh["t0"]:
            q = ease(prog(t, nh["t0"] + 0.2, nh["t0"] + 0.8))
            top_hat(c, x0 + w / 2, y0 + 170 + 20 * (1 - q), 0.8 * back(min(1, q * 1.2)), a=a * q)
            label(c, "+ A NEW HAT", x0 + w / 2 + 170, y0 + 150, 32, a=a * q, col=RED)

# ---------- 4 marathon (river)
def w_marathon(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_marathon(c, s)

def _w_marathon(c, s):
    t = s.t; T = s.T
    jg, bw = B_(s, "jog"), B_(s, "bow")
    bob = dog_bob(s, mouth(s, "bruno"))
    jog = jg["t0"] <= t < jg["t1"] + 0.4
    jump = -18 * abs(math.sin(T * 9)) if jog else 0
    rot = 0.15 if bw["t0"] <= t < bw["t1"] + 0.4 else 0.0
    bruno(c, s, BX, look=(-1, 0), jump=jump, rot=rot)
    band_on(c, s, bob + jump)
    kiki(c, s, KX, look=(1, 0))

def marathon_overlay(c, s):
    t = s.t
    lg, vr, ln, of = B_(s, "legend"), B_(s, "varied"), B_(s, "london"), B_(s, "official")
    if not (lg["t0"] <= t < of["t1"] + 0.3): return
    a = win(s, "legend", "official")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW LONG IS A MARATHON?")
    rows = [("THE LEGEND", "ABOUT 40 KM", 0.95, lg, (0.55, 0.55, 0.60)), ("EARLY OLYMPICS", "ALL DIFFERENT", 0.90, vr, BLUE),
            ("LONDON 1908", "42.195 KM", 1.0, ln, RED)]
    for i, (h1, h2, f, bt, col) in enumerate(rows):
        q = ease(prog(t, bt["t0"] + 0.2, bt["t0"] + 1.0))
        if q <= 0: continue
        y = y0 + 110 + 100 * i
        label(c, h1, x0 + 140, y + 12, 28, a=a * q)
        bw_ = 380 * f * q
        if i == 1:
            bw_ = 380 * (0.86 + 0.08 * math.sin(s.T * 3)) * q
        rrect(c, x0 + 250, y - 22, bw_, 44, 12); c.set_source_rgba(*col, a * q); c.fill()
        label(c, h2, x0 + 250 + bw_ / 2, y + 14, 26, a=a * q, col=(1, 1, 1))
    if t >= of["t0"]:
        q = ease(prog(t, of["t0"] + 0.2, of["t0"] + 0.8))
        label(c, "OFFICIAL SINCE 1921", x0 + w / 2, y0 + 410, 34, a=a * q, col=RED)

# ---------- 5 hat in the ring (forest)
def w_hatring(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_hatring(c, s)

def _w_hatring(c, s):
    t = s.t; T = s.T
    cl, bi = B_(s, "clutch"), B_(s, "bandin")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if cl["t0"] <= t < cl["t1"] else ("present" if bi["t0"] <= t < bi["t1"] else None))
    if t < bi["t0"] + 0.3:
        band_on(c, s, bob)
    else:                                                    # the headband flies off to the right
        q = ease(prog(t, bi["t0"] + 0.3, bi["t0"] + 1.1))
        headband(c, BX + 6 + 380 * q, GY - 330 + bob - 160 * math.sin(math.pi * q) + 260 * q, 0.62)
    kiki(c, s, KX, look=(1, 0))

def hatring_overlay(c, s):
    t = s.t; T = s.T
    op, ti, tr = B_(s, "open"), B_(s, "tossin"), B_(s, "tr")
    if not (op["t0"] <= t < tr["t1"] + 0.3): return
    a = win(s, "open", "tr")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW TO SAY 'I'M IN'")
    c.save(); rrect(c, x0, y0, w, h, 30); c.clip()
    ring_ropes(c, x0 + 60, x0 + w - 60, y0 + 380, a)
    c.restore()
    if t >= ti["t0"]:
        q = ease(prog(t, ti["t0"] + 0.2, ti["t0"] + 1.2))
        top_hat(c, lerp(x0 + 90, x0 + 380, q), y0 + 330 - 200 * math.sin(math.pi * q), 0.55, a=a)
        if q >= 1:
            label(c, "I'M IN!", x0 + 380, y0 + 160, 52, a=a, col=RED)
    if t >= tr["t0"]:
        q = ease(prog(t, tr["t0"] + 0.2, tr["t0"] + 0.8))
        rrect(c, x0 + 40, y0 + 70, 270, 120, 16); c.set_source_rgba(1, 1, 1, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(3); c.stroke()
        label(c, "1912", x0 + 175, y0 + 125, 44, a=a * q)
        label(c, "RUNNING FOR PRESIDENT", x0 + 175, y0 + 168, 22, a=a * q)

# ---------- 6 lucky charms (kitchen)
def w_charm(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_charm(c, s)

def _w_charm(c, s):
    t = s.t; T = s.T
    sk, sd = B_(s, "sock"), B_(s, "sadsock")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if sk["t0"] <= t else None)
    if t >= sk["t0"]:
        droop = 0.7 * ease(prog(t, sd["t0"] + 0.3, sd["t0"] + 1.0)) if t >= sd["t0"] else 0.0
        sock(c, BX + 160, GY - 200 + bob, 0.6 * pop(s, "sock"), droop=droop)
        if sk["t0"] + 0.4 <= t < sk["t1"]: stars_ring(c, BX + 170, GY - 260 + bob, T)
    band_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def charm_overlay(c, s):
    t = s.t
    at, st, rp, cm = B_(s, "athletes"), B_(s, "study"), B_(s, "repeat"), B_(s, "calm")
    if not (at["t0"] <= t < cm["t1"] + 0.3): return
    a = win(s, "athletes", "calm")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="DO LUCKY CHARMS WORK?")
    if t < st["t0"]:
        q = ease(prog(t, at["t0"] + 0.2, at["t0"] + 0.8))
        sock(c, x0 + 200, y0 + 300, 1.0, a=a * q); clover(c, x0 + 450, y0 + 220, 1.4, a=a * q)
        return
    q = ease(prog(t, st["t0"] + 0.2, st["t0"] + 2.0))
    golf_putt(c, x0 + 330, y0 + 210, 1.1, a=a, q=q)
    label(c, "2010: 'LUCKY' BALL", x0 + 330, y0 + 110, 32, a=a)
    if t >= rp["t0"]:
        q2 = ease(prog(t, rp["t0"] + 0.2, rp["t0"] + 0.8))
        base = y0 + 400
        for k, (lab, hh, col) in enumerate((("LUCKY", 70, GREEN), ("NORMAL", 70, GREY))):
            x = x0 + 230 + 200 * k
            rrect(c, x - 50, base - hh * q2, 100, hh * q2, 10); c.set_source_rgba(*col, a); c.fill()
            label(c, lab, x, base + 34, 26, a=a * q2)
        label(c, "BIG REPEAT: SAME SCORES", x0 + w / 2, base - 100, 30, a=a * q2, col=RED)

# ---------- 7 hands down (tundra)
def w_hands(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_hands(c, s)

def _w_hands(c, s):
    t = s.t; T = s.T
    hu, hd = B_(s, "handsup"), B_(s, "handsdown")
    bob = dog_bob(s, mouth(s, "bruno"))
    pose = "both_up" if hu["t0"] <= t < hd["t0"] else None
    bruno(c, s, BX, look=(-1, 0), pose=pose, jump=bounce(s, "handsup", 40))
    if t >= hd["t0"] + 0.6: stars_ring(c, BX, GY - 420 + bob, T, a=1 - ease(prog(t, hd["t1"] + 0.5, hd["t1"] + 1.0)))
    band_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def hands_overlay(c, s):
    t = s.t; T = s.T
    rn, dp = B_(s, "reins"), B_(s, "drop")
    if not (rn["t0"] <= t < dp["t1"] + 2.6): return
    a = win(s, "reins", "drop", e1=2.6)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HORSE RACING")
    c.save(); rrect(c, x0, y0, w, h, 30); c.clip()
    down = t >= dp["t0"] + 0.4
    lead = ease(prog(t, dp["t0"], dp["t0"] + 1.0)) if t >= dp["t0"] else 0
    horse_rider(c, x0 + 230 + 120 * lead, y0 + 400, 0.8, a=a, T=T, hands_down=down)
    horse_rider(c, x0 + 160 - 200 * lead, y0 + 410, 0.6, a=a * 0.6, T=T + 0.3, col=(0.35, 0.25, 0.18))
    c.restore()
    label(c, "HANDS DOWN" if down else "HANDS UP, PUSHING", x0 + w / 2, y0 + 110, 40, a=a, col=RED if down else INK)
    if down: label(c, "FAR AHEAD: STILL WINS", x0 + w / 2, y0 + 155, 26, a=a)

# ---------- 8 second wind (dusk)
def w_wind(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_wind(c, s)

def _w_wind(c, s):
    t = s.t; T = s.T
    pn, bu = B_(s, "pant"), B_(s, "burst")
    bob = dog_bob(s, mouth(s, "bruno"))
    panting = pn["t0"] <= t < pn["t1"] + 0.6
    jump = bounce(s, "burst", 60, 0.6)
    bruno(c, s, BX, look=(-1, 0.2) if panting else (-1, 0), jump=jump, mood="panic" if panting else None)
    if panting:
        for k in range(3):                                  # puffs of breath
            z = ((t - pn["t0"]) * 1.5 + k / 3) % 1
            c.arc(BX - 120 - 80 * z, GY - 250 + bob - 30 * z, 14 + 18 * z, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.6 * (1 - z)); c.fill()
    if bu["t0"] <= t < bu["t0"] + 1.0: stars_ring(c, BX, GY - 420 + bob, T)
    band_on(c, s, bob + jump)
    kiki(c, s, KX, look=(1, 0))

def wind_overlay(c, s):
    t = s.t
    hd, ez, ct = B_(s, "hard"), B_(s, "easy"), B_(s, "catch")
    if not (hd["t0"] <= t < ct["t1"] + 0.3): return
    a = win(s, "hard", "catch")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW HARD IT FEELS")
    gx0, gx1, gy0, gy1 = x0 + 80, x0 + w - 50, y0 + 370, y0 + 120
    c.move_to(gx0, gy1); c.line_to(gx0, gy0); c.line_to(gx1, gy0); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    label(c, "MINUTES OF RUNNING", x0 + w / 2 + 10, gy0 + 46, 26, a=a)
    upto = 0.45 if t < ez["t0"] else ease(prog(t, ez["t0"] + 0.2, ez["t0"] + 1.4)) * 0.55 + 0.45
    q0 = ease(prog(t, hd["t0"] + 0.2, hd["t0"] + 1.4))
    n = 60; c.new_path()
    for i in range(int(n * min(upto, 0.45 * q0 if t < ez["t0"] else upto)) + 1):
        f = i / n
        effort = 0.25 + 0.65 * math.sin(math.pi * min(f / 0.5, 1) * 0.5) if f < 0.42 else 0.9 - 0.55 * ease(prog(f, 0.42, 0.6))
        x = lerp(gx0, gx1, f); y = lerp(gy0, gy1, effort)
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.set_source_rgba(*RED, a); c.set_line_width(7); c.stroke()
    if t >= ez["t0"] + 0.8:
        q = ease(prog(t, ez["t0"] + 0.8, ez["t0"] + 1.4))
        label(c, "SECOND WIND!", lerp(gx0, gx1, 0.72), lerp(gy0, gy1, 0.62), 40, a=a * q, col=GREEN)
    if t >= ct["t0"]:
        q = ease(prog(t, ct["t0"] + 0.2, ct["t0"] + 0.8))
        label(c, "WHY? STILL DEBATED", lerp(gx0, gx1, 0.30), lerp(gy0, gy1, 1.05), 28, a=a * q)

# ---------- 9 below the belt (day)
def w_belt(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_belt(c, s)

def _w_belt(c, s):
    t = s.t; T = s.T
    tr_, sf = B_(s, "trousers"), B_(s, "safe")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0.2) if tr_["t0"] <= t < tr_["t1"] else (-1, 0), pose="present" if tr_["t0"] <= t < tr_["t1"] else None)
    if tr_["t0"] <= t < sf["t1"] + 0.8:                    # a belt appears round Bruno's middle
        q = pop(s, "trousers")
        rrect(c, BX - 95 * q, GY - 120, 190 * q, 26, 8); c.set_source_rgba(0.35, 0.22, 0.12, 1); c.fill()
        rrect(c, BX - 18 * q, GY - 124, 36 * q, 34, 6); c.set_source_rgba(*BRASS, 1); c.fill()
    band_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def belt_overlay(c, s):
    t = s.t; T = s.T
    rl, ln, fl = B_(s, "rules"), B_(s, "line"), B_(s, "foul")
    if not (rl["t0"] <= t < fl["t1"] + 2.4): return
    a = win(s, "rules", "foul", e1=2.4)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE RULES OF BOXING")
    q = ease(prog(t, rl["t0"] + 0.2, rl["t0"] + 0.8))
    # a simple boxer figure (glove, body, belt line)
    bx, by = x0 + 220, y0 + 410
    c.set_source_rgba(0.55, 0.62, 0.78, a * q)
    rrect(c, bx - 60, by - 250, 120, 170, 30); c.fill()
    c.arc(bx, by - 290, 44, 0, 2 * math.pi); c.fill()
    c.rectangle(bx - 55, by - 80, 45, 80); c.rectangle(bx + 10, by - 80, 45, 80); c.set_source_rgba(*NAVY, a * q); c.fill()
    for gx in (-90, 90):
        c.arc(bx + gx, by - 200, 30, 0, 2 * math.pi); c.set_source_rgba(*GLOVE, a * q); c.fill()
    if t >= ln["t0"]:
        q2 = ease(prog(t, ln["t0"] + 0.2, ln["t0"] + 0.8))
        c.rectangle(bx - 64, by - 96, 128, 18); c.set_source_rgba(0.35, 0.22, 0.12, a * q2); c.fill()
        c.move_to(x0 + 40, by - 87); c.line_to(x0 + w - 40, by - 87); c.set_source_rgba(*RED, a * q2); c.set_line_width(5)
        c.set_dash([16, 10]); c.stroke(); c.set_dash([])
        label(c, "ABOVE: ALLOWED", x0 + 480, by - 150, 30, a=a * q2, col=GREEN)
        label(c, "BELOW: FOUL", x0 + 480, by - 30, 30, a=a * q2, col=RED)
    else:
        label(c, "1800s RULE BOOKS", x0 + 480, y0 + 200, 32, a=a * q)
    if t >= fl["t0"]:
        q3 = ease(prog(t, fl["t0"] + 0.1, fl["t0"] + 0.5))
        c.save(); c.translate(x0 + 480, y0 + 150); c.rotate(-0.12)
        rrect(c, -110, -48, 220, 96, 14); c.set_source_rgba(1, 1, 1, a * q3); c.fill_preserve()
        c.set_source_rgba(*RED, a * q3); c.set_line_width(7); c.stroke()
        label(c, "FOUL!", 0, 26, 64, a=a * q3, col=RED)
        c.restore()

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    ts = B_(s, "toss")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="up" if ts["t0"] + 0.6 <= t < ts["t1"] + 0.4 else None)
    if t >= ts["t0"] + 0.9:                                   # the headband sails over to Kiki
        q = ease(prog(t, ts["t0"] + 0.9, ts["t0"] + 1.9))
        c.save(); c.translate(lerp(BX + 6, KX + 10, q), GY - 330 + bob - 260 * math.sin(math.pi * q) + 60 * q)
        c.rotate(5 * q); headband(c, 0, 0, 0.62); c.restore()
    else:
        band_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0), pose="both_up" if t >= ts["t0"] + 1.6 else None)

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

WORLD = {"intro": w_intro, "gun": w_gun, "bell": w_bell, "hattrick": w_hattrick, "marathon": w_marathon,
         "hatring": w_hatring, "charm": w_charm, "hands": w_hands, "wind": w_wind, "belt": w_belt, "outro": w_outro}

def sport_overlays(c, s):
    f = {"gun": gun_overlay, "bell": bell_overlay, "hattrick": hattrick_overlay, "marathon": marathon_overlay,
         "hatring": hatring_overlay, "charm": charm_overlay, "hands": hands_overlay, "wind": wind_overlay,
         "belt": belt_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno in a headband with a giant 42 medal: WHY 42 KM?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "room", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="excited", look=(1, -0.2), pose="both_up")
    headband(c, bx + 6, GY - 330, 0.62)
    medal(c, bx + 420, GY - 360, 2.8, txt="42")
    c.restore()
    E.paint_layer(c, "room", "front", camx, zoom)
    big_text(c, "WHY", 460, 290, 170, fill=(1, 1, 1), sw=20)
    big_text(c, "42 KM?!", 480, 470, 170, fill=GOLD, sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 SPORT SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("WHY 42 KM?", "marathon"), ("JUMP THE GUN?", "gun"), ("HAT TRICK?", "hat"),
             ("ON THE ROPES?", "bell"), ("LUCKY SOCKS?", "charm"), ("HANDS DOWN?", "hands")]
E.MONTAGE_ART = montage_sport
E.TITLE_SUB = "Sport sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = sport_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "band", "whistle", "montage", "title", "card", "guess", "hop", "start", "early", "print", "blocks", "wait",
             "stamp", "idiom", "ring", "patent", "norecord", "round", "relief", "magic", "wicket", "three", "newhat",
             "wanthat", "jog", "legend", "varied", "london", "official", "bow", "clutch", "tossin", "tr", "bandin",
             "follow", "sock", "athletes", "study", "repeat", "calm", "sadsock", "handsup", "reins", "drop", "handsdown",
             "pant", "hard", "easy", "catch", "burst", "trousers", "rules", "line", "foul", "safe", "board_fill",
             "decide", "toss", "end")
E.TEXTS = dict(
    title="Why Is a Marathon 42 km? Sport Sayings Put to the Test 🏅",
    hook=("Why is a marathon 42 kilometres? Where does jump the gun come from? What does on the ropes have to do with boxing? "
          "Kiki and Champion Bruno put nine sayings from sport to the test, and learn what each one really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: false starts and jumping the gun (Merriam-Webster; World Athletics), on the ropes and the "
           "London Prize Ring rules of 1838 (Merriam-Webster), H. H. Stephenson's hat trick in 1858 (ICC), the 1908 London marathon "
           "and the 42.195 km standard of 1921 (World Athletics), throwing your hat in the ring and Theodore Roosevelt in "
           "1912, the 'lucky ball' golf study (Damisch et al. 2010) and the bigger repeat that found no effect "
           "(Calin-Jageman & Caldwell 2014), jockeys winning hands down, the second wind (Britannica), and boxing's rule "
           "against punches below the belt."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #sport",
    tags=["idiom zoo", "sport sayings", "idioms", "english idioms", "learn english", "jump the gun",
          "on the ropes", "hat trick", "marathon distance", "throw your hat in the ring", "lucky charm",
          "win hands down", "second wind", "below the belt", "myth busting", "sports facts"])

if __name__ == "__main__":
    E.main(sys.argv)
