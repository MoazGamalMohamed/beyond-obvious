# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #2 - "Do Carrots Really Help You See in the Dark? Body Sayings Put to the Test" (1920x1080, 30 fps).

Same engine and look as film #1 (film_animal_sayings.py: Blender cel sets, cairo cast, Kokoro voices, quiz format);
this file only supplies the script, the scenes, the props and the upload text.

Facts used (kept conservative):
 1 Carrots: beta-carotene -> vitamin A, which the eye needs for dim-light vision; too little causes night blindness,
   extra does not give night vision. WWII Britain promoted carrots ("see in the blackout"); a rumour credited RAF
   night pilot John Cunningham's success to carrots - whether it was meant to hide radar is debated.  -> MOSTLY MYTH
 2 Butterflies: stress (fight-or-flight) moves blood from the gut to the muscles; the gut has its own nervous system
   with hundreds of millions of neurons (enteric nervous system).                                   -> TRUE
 3 Hair on end: arrector pili muscles pull hairs upright (goosebumps in people, puffed fur in animals = look bigger). -> TRUE
 4 Pigs have few working sweat glands; they wallow, and drying mud cools them and protects from sun.  -> MYTH
 5 Brain: imaging shows practically all of it is used over a day; ~2% of body mass, ~20% of resting energy. -> MYTH
 6 Cold feet: fear narrows blood vessels in the skin of hands and feet (peripheral vasoconstriction). -> TRUE
 7 Eyes vs stomach: adult eyeball ~2.4 cm across; stomach stretches to ~1 litre or more; fullness signals lag
   (often quoted as ~20 minutes).                                                                    -> MYTH
 8 Sleep on it: Wagner et al. 2004 (Nature): more than twice as many people found the hidden shortcut in a number
   task after sleeping than after staying awake.                                                     -> TRUE
 9 Broken heart syndrome (takotsubo cardiomyopathy, named in Japan in 1990 after an octopus trap): sudden severe
   stress can temporarily weaken the heart muscle; rare, most recover within weeks.                  -> TRUE

No voiced grunts or interjections: every line is a real sentence; physical moments are carried by SFX.

  python film_body_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, P_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, LT, INK, fill_stroke)

SLUG = "IdiomZoo_Body_Sayings_Put_to_the_Test"

# ================================================================== the script
SEGMENTS = [
    dict(key="intro", set="room", music="Monkeys_Spinning_Monkeys", chapter="Is it true?", beats=[
        A("open", 1.3),
        B("Twenty carrots! Any second now, I'll be able to see in the dark!", "happy", act="crunch", pad=0.1),
        A("bump", 1.1),
        K("Bruno. That was the plant pot.", "sly", act="lights", pad=0.3),
        B("But I can see stars! Is that my night vision?", "shock", act="stars", pad=0.2),
        K("Those stars are real, actually. A bump on the head can make you see flashes of light. But that's not night vision.",
          "wise", act="flashes", chip="A BUMP CAN MAKE YOU SEE FLASHES"),
        K("People say lots of things about our bodies. Today, we're putting nine famous body sayings to the test.", "happy", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="carrots", set="room", music="Monkeys_Spinning_Monkeys", n=1, chapter="1. Carrots help you see in the dark",
         saying="CARROTS HELP YOU SEE IN THE DARK", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. Eating carrots helps you see in the dark. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I've had twenty-one now. Turn off the lights, and I'll prove it!", "excited", act="dare", pad=0.1),
        A("dark", 0.9),
        B("I can see everything. There's the sofa, there's the window, and there's the", "happy", act="walk_dark", pad=0.0),
        A("bonk", 1.3),
        K("Carrots do help your eyes, a little. They're full of beta-carotene, which your body turns into vitamin A.",
          "wise", act="lights2", chip="CARROTS GIVE YOU VITAMIN A"),
        K("Your eyes need vitamin A to see in dim light. People who don't get enough can get night blindness.",
          "wise", act="eye", chip="TOO LITTLE = NIGHT BLINDNESS"),
        K("But if you already eat well, extra carrots won't give you night vision.", "happy", act="extra", chip="EXTRA CARROTS, NO NIGHT VISION"),
        B("Then why does everybody say it?", "shock"),
        K("Because of a war-time story. In World War Two, Britain told people that carrots help you see in the blackout, "
          "when every light was switched off at night.", "wise", act="poster", chip="WORLD WAR TWO"),
        K("And a rumour spread that their best night pilot ate lots of carrots. Some say it was to hide a secret invention "
          "called radar. Historians still argue about that part.", "sly", act="radar", chip="SECRET INVENTION: RADAR"),
        B("So the carrots might have been a cover story!", "excited"),
        K("Maybe. Carrots are good for you, but they won't give you night vision. Mostly myth!", "happy",
          act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        B("I'll keep eating them anyway. They're crunchy.", "happy", act="munch_after", pad=0.9),
        A("out", 0.9),
    ]),
    dict(key="butterflies", set="day", music="Quirky_Dog", n=2, chapter="2. Butterflies in your stomach",
         saying="NERVES GIVE YOU BUTTERFLIES IN YOUR STOMACH", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. When you're nervous, you get butterflies in your stomach. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        K("Bruno, you're singing for everyone in ten seconds.", "happy", act="crowd", pad=0.3),
        B("Ten seconds? Kiki, something is fluttering in my tummy!", "panic", act="flutter"),
        B("It's true! Real butterflies! Open wide, everybody out!", "panic", act="openwide", pad=0.1),
        A("nothing", 1.6),
        K("There are no butterflies in there, Bruno. Let's take a look inside.", "sly", act="xray_on", pad=0.2),
        K("When you're nervous, your body gets ready for action. It sends blood away from your stomach, to the muscles in your legs and arms.",
          "wise", act="xray_blood", chip="BLOOD RUSHES TO YOUR MUSCLES"),
        K("And your gut has hundreds of millions of nerve cells of its own. They feel the change, and you get that fluttery feeling.",
          "wise", act="xray_nerves", chip="YOUR GUT HAS ITS OWN NERVES"),
        B("So the butterflies are just my body getting ready to run?", "shock", act="xray_off"),
        K("Exactly. No real butterflies, but a real feeling. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone has butterflies in their stomach, they feel nervous about something that's about to happen.",
          "wise", act="idiom", idiom=("butterflies in your stomach", "a nervous, fluttery feeling")),
        B("Okay. Deep breath. I'm ready to sing!", "happy", act="sing", pad=1.8),
        A("out", 0.9),
    ]),
    dict(key="hair", set="dusk", music="Investigations", n=3, chapter="3. Hair standing on end",
         saying="FEAR MAKES YOUR HAIR STAND ON END", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. When you're scared, your hair stands on end. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I'm never scared. Not even out here, in the dark, all alone.", "happy", act="brave", pad=0.2),
        A("rustle", 1.4),
        B("Kiki? Was that you?", "shock", act="who", pad=0.1),
        A("swoop", 1.6),
        B("Who turned me into a hedgehog?", "panic", act="puffed"),
        K("That's your fur standing on end! A tiny muscle at the bottom of each hair pulled it straight up.",
          "wise", act="skin", chip="A TINY MUSCLE ON EVERY HAIR"),
        K("In people, the same tiny muscles give you goosebumps.", "happy", act="goose", chip="GOOSEBUMPS"),
        K("For furry animals, it's a trick. Puffing up makes you look bigger and scarier.", "wise", act="bigger", chip="PUFF UP = LOOK BIGGER"),
        B("So right now, I look big and scary?", "excited", act="pose_big"),
        K("Big, yes. True!", "sly", act="stamp", verdict="TRUE", pad=0.9),
        K("So when a story makes your hair stand on end, it's really, really frightening.", "wise", act="idiom",
          idiom=("make your hair stand on end", "be very frightening")),
        A("out", 0.9),
    ]),
    dict(key="pig", set="meadow", music="Fluffing_a_Duck", n=4, chapter="4. Sweating like a pig",
         saying="PIGS SWEAT A LOT", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. We say sweating like a pig. So, do pigs really sweat a lot? True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! It's so hot today, and I've done ten jumping jacks. I'm sweating like a pig!", "excited", act="jacks", pad=0.2),
        K("Let's ask a real pig.", "sly", act="pig_in", pad=1.0),
        B("He's not sweating at all!", "shock"),
        K("Pigs hardly sweat. They have very few sweat glands that work, so sweating can't cool them down.",
          "wise", chip="PIGS HARDLY SWEAT"),
        A("mud", 2.2),
        K("Instead, they roll in mud. As the wet mud dries, it cools them down. It even works like sunscreen.",
          "happy", act="mudcool", chip="MUD COOLS AND WORKS LIKE SUNSCREEN"),
        B("Mud? Now that's my kind of science!", "excited", act="jump_mud", pad=0.1),
        A("splat", 1.5),
        K("Myth, busted.", "sly", act="stamp", verdict="MYTH", pad=0.9),
        K("So when someone is sweating like a pig, they're sweating a lot. Even though pigs barely sweat at all.",
          "wise", act="idiom", idiom=("sweating like a pig", "sweating a lot")),
        A("out", 0.9),
    ]),
    dict(key="brain", set="room", music="Sneaky_Snitch", n=5, chapter="5. You only use 10% of your brain",
         saying="YOU ONLY USE 10% OF YOUR BRAIN", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number five. You only use ten percent of your brain. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! And today, I'm switching on the other ninety percent. Genius helmet, on!", "excited", act="helmet", pad=0.2),
        A("fizzle", 1.6),
        B("Why isn't it working?", "sad"),
        K("Because there's nothing left to switch on. Brain scans show that over a day, you use pretty much all of it.",
          "wise", act="scan", chip="YOU USE ALL OF YOUR BRAIN"),
        K("Moving your paw. Sniffing. Listening. Remembering. Each job lights up different parts.", "happy", act="jobs", pad=0.4),
        K("And your brain is only about two percent of your body weight, but it uses about a fifth of your energy.",
          "wise", act="energy", chip="2% OF YOUR WEIGHT, 20% OF YOUR ENERGY"),
        B("So my brain is already working on full power?", "shock"),
        K("All day long. Even while you sleep. Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So next time someone tells you to use your brain, you can tell them you already do. All of it.", "sly", act="after"),
        A("out", 0.9),
    ]),
    dict(key="coldfeet", set="river", music="Life_of_Riley", n=6, chapter="6. Getting cold feet",
         saying="FEAR GIVES YOU COLD FEET", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number six. When you're scared, you get cold feet. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! My feet are always warm. Watch me jump in the river. One, two", "excited", act="ready", pad=0.0),
        A("croc_eyes", 1.8),
        B("On second thought, maybe later.", "panic", act="backoff", pad=0.2),
        K("Let's look at you with a heat camera.", "sly", act="thermal_on", pad=0.3),
        A("thermal", 1.8),
        B("My paws are going blue!", "shock"),
        K("When you're scared, your body squeezes the blood vessels in your hands and feet, and sends the warm blood to your heart and big muscles.",
          "wise", act="explain", chip="SCARED = COLDER HANDS AND FEET"),
        K("It gets you ready to run. So your toes really do get colder.", "happy", act="thermal_off", chip="READY TO RUN"),
        B("So my feet got cold because I got scared!", "excited"),
        K("Exactly. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("And when a person gets cold feet, they get too nervous to do something they had planned.", "wise", act="idiom",
          idiom=("get cold feet", "get too nervous to do what you planned")),
        B("Like jumping into a river with a crocodile in it.", "sad", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="eyes", set="meadow", music="Wallpaper", n=7, chapter="7. Eyes bigger than your stomach",
         saying="YOUR EYES ARE BIGGER THAN YOUR STOMACH", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number seven. Your eyes are bigger than your stomach. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! My stomach is enormous. Watch me eat this whole picnic!", "excited", act="pile", pad=0.3),
        A("munch", 2.0),
        B("I'm full. And there's still a whole mountain left.", "sad", act="full", pad=0.2),
        K("You're right, it's a myth. A human eyeball is only about two and a half centimetres across.", "wise", act="measure",
          chip="EYEBALL: ABOUT 2.5 CM"),
        K("But a human stomach can stretch to hold about a litre of food, or even more.", "happy", act="stomach",
          chip="STOMACH: ABOUT 1 LITRE OR MORE"),
        B("Then why did I pile up so much?", "shock"),
        K("Because the I'm full message is slow. It can take about twenty minutes to travel from your stomach to your brain.",
          "wise", act="message", chip="'I'M FULL' TAKES ABOUT 20 MINUTES"),
        K("So your eyes choose the food long before your stomach can say stop. Myth, busted!", "happy",
          act="stamp", verdict="MYTH", pad=0.9),
        K("So if your eyes are bigger than your stomach, you took more food than you can eat.", "wise", act="idiom",
          idiom=("your eyes are bigger than your stomach", "you took more food than you can eat")),
        B("I'll save the rest for later.", "happy", act="save", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="sleep", set="room", music="Carefree", n=8, chapter="8. Sleep on it",
         saying="SLEEPING ON IT HELPS YOU DECIDE", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. If you can't decide, sleep on it. Does sleep really help? True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("I don't know. I can't even decide between my ball and my bone. Ball? Bone? Ball?", "sad", act="decide", pad=0.2),
        K("Then sleep on it.", "sly", pad=0.3),
        B("Good idea. Goodnight!", "happy", act="lie_on", pad=0.3),
        A("night", 3.4),
        B("The ball! Definitely the ball! How did I know?", "excited", act="wake"),
        K("You slept on it. While you sleep, your brain sorts through what you learned that day.", "wise", act="sort",
          chip="YOUR BRAIN SORTS THINGS OUT AT NIGHT"),
        K("In one famous experiment, people worked on a number puzzle with a hidden shortcut. "
          "More than twice as many found it after a night's sleep as after staying awake.", "wise", act="graph",
          chip="AFTER SLEEP: TWICE AS MANY FOUND IT"),
        B("So sleeping is a superpower!", "excited"),
        K("A real one. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone says sleep on it, they mean wait until tomorrow before you decide.", "wise", act="idiom",
          idiom=("sleep on it", "wait until tomorrow before you decide")),
        B("Next time, I'll use a pillow.", "sad", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="heart", set="day", music="Carefree", n=9, chapter="9. A broken heart",
         saying="A BROKEN HEART CAN HURT YOUR REAL HEART", verdict="TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. A broken heart can hurt your real heart. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! A broken heart is just a feeling. Hearts don't really break.", "happy", act="duck_toss", pad=0.5),
        B("Wait. Where's my squeaky duck?", "shock", act="lost", pad=0.2),
        B("My squeaky duck is gone! My heart is broken! Quick, Kiki, I need a plaster!", "panic", act="plaster", pad=0.3),
        K("Usually, a broken heart is a feeling, not an injury. But doctors did find something real.", "wise", pad=0.1),
        K("A sudden shock, or very deep sadness, can make the heart muscle weak for a while. It's called broken heart syndrome.",
          "wise", act="syndrome", chip="BROKEN HEART SYNDROME"),
        K("Doctors in Japan named it takotsubo, after an octopus trap, because the weakened heart balloons into that shape.",
          "happy", act="octopus", chip="TAKOTSUBO = OCTOPUS TRAP"),
        K("It's rare, and most people get completely better within a few weeks.", "happy", act="recover",
          chip="RARE, AND MOST PEOPLE RECOVER"),
        B("So a broken heart really can hurt your heart!", "shock"),
        K("It can. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when someone has a broken heart, they feel deep sadness after losing someone or something they love.",
          "wise", act="idiom", idiom=("a broken heart", "deep sadness after a loss")),
        A("found", 2.0),
        B("My duck! It was on my head the whole time! My heart is all better!", "excited", pad=0.5),
        A("out", 0.9),
    ]),
    dict(key="outro", set="room", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's five true, three myths, and one mostly myth. How many did you guess right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all nine right!", "excited"),
        K("Bruno. You got two.", "sly", pad=0.3),
        B("Two? Then I need more carrots.", "sad", act="carrot_end", pad=1.0),
        A("dark_end", 1.8),
        A("end", 3.4),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

# ================================================================== sound effects (adds to the engine's set)
_base_sfx = E.sfx

def sfx(kind, dur=None):
    from scipy.signal import butter, lfilter
    SR = E.SR
    d = dur or {"crunch": 0.32, "click": 0.08, "crickets": 1.4, "applause": 2.0, "rustle": 1.0, "zap": 0.5, "splat": 0.7,
                "squeak_toy": 0.35, "chirp": 1.2, "dundun": 1.2, "fizz": 0.9, "tick2": 0.05, "flutter": 1.2}.get(kind, 0)
    if not d: return _base_sfx(kind, dur)
    rng = np.random.default_rng(abs(hash(kind)) % 997); n = int(SR * d); t = np.arange(n) / SR
    def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)
    def lp(x, hi): b, a = butter(2, hi / (SR / 2)); return lfilter(b, a, x)
    if kind == "crunch":                     # two crisp bites
        x = np.zeros(n)
        for st in (0.0, 0.15):
            tt = np.clip(t - st, 0, None); x += (t >= st) * bp(rng.normal(0, 1, n), 1800, 6500) * np.exp(-tt * 38)
        return (x * 0.45).astype(np.float32)
    if kind in ("click", "tick2"):
        return (bp(rng.normal(0, 1, n), 2500, 7000) * np.exp(-t * 160) * 0.8 + np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 120) * 0.3).astype(np.float32)
    if kind == "crickets":
        x = np.zeros(n)
        for k_ in range(4):
            st = 0.35 * k_; tt = t - st; m = (tt >= 0) & (tt < 0.16)
            x += m * np.sin(2 * np.pi * 4300 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 45 * t)) * 0.12
        return x.astype(np.float32)
    if kind == "applause":
        x = np.zeros(n)
        for i in range(int(d * 34)):
            st = rng.uniform(0, d - 0.05); tt = np.clip(t - st, 0, None)
            x += (t >= st) * bp(rng.normal(0, 1, n), 900, 5000) * np.exp(-tt * 70) * rng.uniform(0.3, 0.8)
        env = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.6)
        return (x * env * 0.12).astype(np.float32)
    if kind == "rustle":
        env = (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t)) * np.sin(np.pi * t / d)
        return (bp(rng.normal(0, 1, n), 2500, 7000) * env * 0.16).astype(np.float32)
    if kind == "zap":
        f = 900 + 500 * np.sin(2 * np.pi * 37 * t)
        return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 7) * 0.12).astype(np.float32)
    if kind == "fizz":
        return (bp(rng.normal(0, 1, n), 3000, 8000) * np.exp(-t * 4) * 0.12).astype(np.float32)
    if kind == "splat":
        return (lp(rng.normal(0, 1, n), 1200) * np.exp(-t * 7) * 0.7 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 18) * 0.5).astype(np.float32)
    if kind == "squeak_toy":
        f = 1500 + 900 * np.sin(np.pi * t / d)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * 0.35).astype(np.float32)
    if kind == "chirp":                     # morning birds
        x = np.zeros(n)
        for k_, st in enumerate((0.0, 0.18, 0.55, 0.72)):
            tt = t - st; m = (tt >= 0) & (tt < 0.12)
            f = 3200 + 1400 * np.clip(tt / 0.12, 0, 1)
            x += m * np.sin(2 * np.pi * np.cumsum(np.where(m, f, 0)) / SR) * np.sin(np.pi * np.clip(tt / 0.12, 0, 1)) * 0.2
        return x.astype(np.float32)
    if kind == "dundun":                    # two low ominous notes
        x = np.zeros(n)
        for st, f in ((0.0, 98.0), (0.45, 92.5)):
            tt = np.clip(t - st, 0, None)
            x += (t >= st) * (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 3.5) * 0.45
        return x.astype(np.float32)
    if kind == "flutter":
        env = np.sin(np.pi * t / d) * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * t)) ** 2
        return (bp(rng.normal(0, 1, n), 600, 2400) * env * 0.18).astype(np.float32)
    return _base_sfx(kind, dur)

CUES = {
    "open": [("crunch", 0.15, None), ("crunch", 0.75, None)], "crunch": [("crunch", -0.3, None)],
    "bump": [("bump", 0.35, None), ("boing", 0.45, 0.5)], "lights": [("click", 0.05, None)], "lights2": [("click", 0.05, None)],
    "dark": [("click", 0.1, None)], "bonk": [("bump", 0.1, None), ("boing", 0.2, 0.55)], "munch_after": [("crunch", -0.75, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "poster": [("pop", 0.1, 0.3)], "radar": [("ding", 0.4, None)], "eye": [("pop", 0.2, 0.3)],
    "crowd": [("pop", 0.1, 0.3), ("boing", 0.3, 0.45)], "flutter": [("flutter", 0.2, None)], "nothing": [("crickets", 0.1, None)],
    "xray_on": [("whoosh", -0.4, 0.4)], "sing": [("applause", 1.0, 2.0)],
    "rustle": [("rustle", 0.1, None)], "swoop": [("whoosh", 0.2, 0.6), ("squeak", 0.3, 0.6), ("pop", 0.75, 0.3), ("boing", 0.8, 0.6)],
    "pose_big": [("boing", 0.2, 0.45)],
    "jacks": [("boing", 0.4 + 0.5 * i, 0.3) for i in range(4)], "pig_in": [("boing", 0.4, 0.4)],
    "mud": [("splat", 0.9, None), ("pop", 1.5, 0.25)], "splat": [("whoosh", 0.0, 0.4), ("splat", 0.45, None)],
    "helmet": [("pop", -0.5, 0.3)], "fizzle": [("sparkle", 0.0, 0.6), ("zap", 0.6, None), ("pop", 0.9, 0.3), ("fizz", 0.95, None)],
    "scan": [("sparkle", 0.4, 0.6)], "jobs": [("pop", 0.0, 0.2)],
    "croc_eyes": [("dundun", 0.3, None)], "thermal_on": [("whoosh", -0.4, 0.4)], "thermal": [("sparkle", 0.3, 0.6)],
    "pile": [("pop", 0.3 + 0.26 * i, 0.22) for i in range(10)], "munch": [("chomp", 0.2, None), ("chomp", 0.8, None), ("gulp", 1.4, None)],
    "measure": [("pop", 0.2, 0.3)], "stomach": [("pop", 0.2, 0.3)], "message": [("tick2", 0.5 + 0.5 * i, None) for i in range(10)],
    "lie_on": [("squeak_toy", -0.5, None)], "night": [("ding", 3.0, None), ("chirp", 2.2, None)], "wake": [("boing", 0.0, 0.4)],
    "graph": [("pop", 0.8, 0.3), ("pop", 1.6, 0.3)],
    "duck_toss": [("squeak_toy", 0.6, None), ("swish", -0.6, None), ("plop", -0.15, None)], "plaster": [("pop", -0.3, 0.3)],
    "syndrome": [("pop", 0.2, 0.3)], "octopus": [("pop", 0.4, 0.3)], "found": [("squeak_toy", 0.5, None), ("pop", 1.0, 0.3), ("sparkle", 1.2, 0.6)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "carrot_end": [("crunch", -0.8, None)],
    "dark_end": [("click", 0.1, None), ("bump", 0.9, None), ("boing", 1.0, 0.5)], "end": [("ding", 0.2, None)],
}

# ================================================================== props
ORANGE = (1.0, 0.56, 0.14); LEAF = (0.36, 0.70, 0.30); PINK = (1.0, 0.72, 0.76); PINK_D = (0.92, 0.55, 0.62)
MUD = (0.48, 0.32, 0.20); RED = (0.88, 0.18, 0.20); YEL = (1.0, 0.84, 0.22)

def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

def carrot(c, x, y, s=1.0, rot=0.0, bite=0.0):
    """Tip at (x, y) pointing along +x after rotation; leaves at the other end. bite 0..1 shortens it from the tip."""
    L = 130 * (1 - 0.6 * bite)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k, a in enumerate((-0.5, 0.0, 0.5)):
        c.save(); c.translate(-L, 0); c.rotate(math.pi + a)
        c.move_to(0, 0); c.curve_to(30, -14, 60, -10, 78, 0); c.curve_to(60, 10, 30, 14, 0, 0); c.close_path()
        fill_stroke(c, LEAF, lw=4); c.restore()
    c.move_to(-L, -26); c.curve_to(-L * 0.5, -24, -L * 0.1 - 6, -8, 0, 0); c.curve_to(-L * 0.1 - 6, 8, -L * 0.5, 24, -L, 26); c.close_path()
    fill_stroke(c, ORANGE, lw=5)
    c.set_source_rgba(*INK, 0.5); c.set_line_width(3)
    for k in range(3):
        xx = -L * (0.25 + 0.22 * k); c.move_to(xx, -14 + 2 * k); c.line_to(xx + 12, -8 + 2 * k); c.stroke()
    if bite > 0.05:                                        # bite marks at the tip end
        for k in range(3):
            c.arc(-2, -12 + 12 * k, 7, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.80, 0.55); c.fill()
    c.restore()

def carrot_pile(c, x, y, n=6):
    R = random.Random(5)
    for i in range(n):
        carrot(c, x + R.uniform(-90, 90), y - 14 - 12 * (i % 3), 0.75, R.uniform(-0.4, 0.4) + (math.pi if i % 2 else 0), bite=0)

def lamp(c, x, on):
    c.set_source_rgb(*INK); ell(c, x, GY - 4, 70, 14); fill_stroke(c, (0.40, 0.36, 0.42), lw=5)
    C.limb(c, [(x, GY - 10), (x, GY - 430)], (0.45, 0.40, 0.46), 14)
    if on > 0:
        g = cairo.RadialGradient(x, GY - 440, 20, x, GY - 440, 520)
        g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.35 * on); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        c.set_source(g); c.arc(x, GY - 440, 520, 0, 2 * math.pi); c.fill()
    c.move_to(x - 70, GY - 400); c.line_to(x + 70, GY - 400); c.line_to(x + 46, GY - 500); c.line_to(x - 46, GY - 500); c.close_path()
    fill_stroke(c, tuple(lerp(a, b, on) for a, b in zip((0.95, 0.80, 0.55), (1.0, 0.95, 0.70))), lw=6)
    c.move_to(x + 40, GY - 400); c.line_to(x + 40, GY - 340); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.arc(x + 40, GY - 334, 7, 0, 2 * math.pi); fill_stroke(c, (0.9, 0.7, 0.3), lw=3)

def plant_pot(c, x, wob=0.0):
    c.save(); c.translate(x, GY); c.rotate(0.05 * wob)
    for (lx, ly, r, a) in ((-60, -260, 80, -0.5), (60, -280, 85, 0.5), (0, -340, 90, 0.0), (-90, -190, 60, -0.9), (90, -200, 62, 0.9)):
        c.save(); c.translate(lx, ly); c.rotate(a + 0.05 * wob)
        c.move_to(0, r); c.curve_to(-r * 0.9, r * 0.3, -r * 0.7, -r * 0.8, 0, -r); c.curve_to(r * 0.7, -r * 0.8, r * 0.9, r * 0.3, 0, r); c.close_path()
        fill_stroke(c, (0.30, 0.62, 0.34), lw=6); c.restore()
    c.move_to(-85, -150); c.line_to(85, -150); c.line_to(62, 0); c.line_to(-62, 0); c.close_path(); fill_stroke(c, (0.86, 0.47, 0.30), lw=6)
    c.rectangle(-95, -170, 190, 28); fill_stroke(c, (0.80, 0.42, 0.27), lw=6)
    c.restore()

def butterfly(c, x, y, s=1.0, flap=0.0, col=(0.98, 0.55, 0.20)):
    c.save(); c.translate(x, y); c.scale(s, s)
    k = 0.35 + 0.65 * abs(math.cos(flap))
    for sgn in (-1, 1):
        c.save(); c.scale(sgn * max(1e-3, k), 1)
        c.move_to(0, -4); c.curve_to(30, -60, 80, -50, 66, -6); c.curve_to(56, 10, 20, 6, 0, 0); c.close_path(); fill_stroke(c, col, lw=4)
        c.move_to(0, 2); c.curve_to(26, 10, 52, 26, 40, 46); c.curve_to(24, 56, 8, 30, 0, 6); c.close_path(); fill_stroke(c, YEL, lw=4)
        c.arc(42, -26, 8, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        c.restore()
    ell(c, 0, 8, 7, 30); fill_stroke(c, INK, lw=2)
    c.move_to(-3, -20); c.curve_to(-10, -36, -16, -40, -20, -44); c.move_to(3, -20); c.curve_to(10, -36, 16, -40, 20, -44)
    c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.restore()

def pig(c, x, y, s=1.0, t=0.0, walk=0.0, look=(-1, 0.2), mud=0.0, roll=0.0, blink=False, happy=1.0):
    """A pink pig facing LEFT, feet on y. roll 0..1 = flopped onto his side (rolling in the mud)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.translate(0, -100); c.rotate(roll * 1.25); c.translate(0, 100 - 30 * roll)
    for i, lx in enumerate((-95, -55, 55, 95)):              # legs
        sw = 16 * math.sin(walk * 2 * math.pi + (0 if i % 2 else math.pi)) if walk else 0
        C.limb(c, [(lx, -60), (lx + sw, -4)], PINK_D, 30)
        c.rectangle(lx + sw - 15, -16, 30, 16); fill_stroke(c, (0.55, 0.35, 0.38), lw=4)
    c.save(); c.translate(150, -140)                          # curly tail
    c.move_to(0, 0); c.curve_to(30, -30, 60, 10, 30, 14); c.curve_to(10, 16, 16, -16, 40, -24)
    c.set_source_rgb(*INK); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*PINK_D); c.set_line_width(7); c.stroke(); c.restore()
    ell(c, 0, -120, 160, 92)
    g = cairo.LinearGradient(0, -212, 0, -28); g.add_color_stop_rgb(0, 1.0, 0.80, 0.83); g.add_color_stop_rgb(1, *PINK_D)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for (ex, ey) in ((-180, -230), (-112, -238)):              # ears
        c.move_to(ex - 26, ey + 34); c.line_to(ex, ey - 26); c.line_to(ex + 28, ey + 30); c.close_path(); fill_stroke(c, PINK_D, lw=5)
    c.arc(-150, -170, 74, 0, 2 * math.pi); fill_stroke(c, PINK, lw=7)
    C.eye(c, -172, -188, 13, look=look, blink=blink); C.eye(c, -128, -192, 13, look=look, blink=blink)
    ell(c, -212, -150, 32, 26); fill_stroke(c, PINK_D, lw=5)
    for nx in (-222, -202):
        ell(c, nx, -150, 5, 8); c.set_source_rgb(0.45, 0.20, 0.25); c.fill()
    c.move_to(-180, -118); c.curve_to(-165, -104 + 8 * happy, -140, -104 + 8 * happy, -130, -120)
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if mud > 0:                                               # mud coat (patches)
        R = random.Random(3)
        for i in range(14):
            px, py = R.uniform(-150, 140), R.uniform(-190, -50)
            if (px + 150) ** 2 / 160 ** 2 + (py + 120) ** 2 / 92 ** 2 > 0.85: continue
            ell(c, px, py, R.uniform(18, 40), R.uniform(12, 26)); c.set_source_rgba(*MUD, 0.85 * mud); c.fill()
        ell(c, -150, -125, 50, 16); c.set_source_rgba(*MUD, 0.6 * mud); c.fill()
    c.restore()

def puddle(c, x, w=260):
    ell(c, x, GY - 6, w, 34); fill_stroke(c, MUD, lw=6)
    ell(c, x - w * 0.3, GY - 14, w * 0.25, 8); c.set_source_rgba(1, 1, 1, 0.25); c.fill()

def sun(c, x, y, t, a=1.0):
    for i in range(12):
        ang = i * math.pi / 6 + t * 0.3
        c.move_to(x + 95 * math.cos(ang), y + 95 * math.sin(ang)); c.line_to(x + 135 * math.cos(ang), y + 135 * math.sin(ang))
    c.set_source_rgba(1, 0.75, 0.15, a); c.set_line_width(12); c.set_line_cap(1); c.stroke()
    c.arc(x, y, 80, 0, 2 * math.pi); c.set_source_rgba(1, 0.86, 0.25, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()

def drop(c, x, y, s=1.0, col=(0.55, 0.80, 1.0), a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -18); c.curve_to(10, -4, 12, 6, 0, 12); c.curve_to(-12, 6, -10, -4, 0, -18); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke(); c.restore()

def heart_path(c, x, y, r):
    c.move_to(x, y + r * 0.95)
    c.curve_to(x - r * 1.5, y - r * 0.1, x - r * 0.9, y - r * 1.2, x, y - r * 0.45)
    c.curve_to(x + r * 0.9, y - r * 1.2, x + r * 1.5, y - r * 0.1, x, y + r * 0.95); c.close_path()

def heart(c, x, y, r, col=RED, crack=0.0, a=1.0):
    if crack <= 0:
        heart_path(c, x, y, r); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(3, r * 0.08)); c.stroke(); return
    zz = [(0, -0.45), (-0.12, -0.15), (0.1, 0.1), (-0.08, 0.4), (0, 0.95)]
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * r * 0.18 * crack, r * 0.05 * crack); c.rotate(sgn * 0.12 * crack)
        c.save(); c.move_to(x, y - r * 2); c.line_to(x + sgn * r * 2, y - r * 2); c.line_to(x + sgn * r * 2, y + r * 2); c.line_to(x, y + r * 2)
        for px, py in reversed(zz): c.line_to(x + px * r, y + py * r)
        c.close_path(); c.clip()
        heart_path(c, x, y, r); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(3, r * 0.08)); c.stroke()
        c.restore(); c.restore()

def duck(c, x, y, s=1.0, rot=0.0, squeeze=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + 0.15 * squeeze), s * (1 - 0.2 * squeeze))
    ell(c, 0, -30, 50, 32); fill_stroke(c, YEL, lw=5)
    c.arc(-30, -74, 28, 0, 2 * math.pi); fill_stroke(c, YEL, lw=5)
    c.move_to(-56, -76); c.line_to(-82, -68); c.line_to(-56, -62); c.close_path(); fill_stroke(c, (1.0, 0.55, 0.15), lw=4)
    c.arc(-38, -80, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(4, -36); c.curve_to(24, -48, 40, -40, 34, -24); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def plaster(c, x, y, s=1.0):
    for a in (0.6, -0.6):
        c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
        rrect(c, -62, -18, 124, 36, 16); fill_stroke(c, (0.96, 0.82, 0.66), lw=4)
        rrect(c, -18, -14, 36, 28, 6); c.set_source_rgb(0.90, 0.72, 0.58); c.fill()
        c.restore()

def ball(c, x, y, col, r=44):
    c.arc(x, y - r, r, 0, 2 * math.pi); fill_stroke(c, col, lw=5)
    c.arc(x - r * 0.35, y - r * 1.35, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def food(c, kind, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == "sausage":
        rrect(c, -70, -26, 140, 52, 26); fill_stroke(c, (0.80, 0.36, 0.28), lw=5)
        c.move_to(-40, -8); c.line_to(40, -8); c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(5); c.stroke()
    elif kind == "bone": C.bone(c, 0, 0, 0.9)
    elif kind == "apple":
        c.arc(0, 0, 34, 0, 2 * math.pi); fill_stroke(c, RED, lw=5)
        c.move_to(0, -30); c.line_to(4, -48); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    elif kind == "cake":
        c.move_to(-60, 26); c.line_to(60, 26); c.line_to(60, -14); c.line_to(-60, -30); c.close_path(); fill_stroke(c, (1.0, 0.92, 0.75), lw=5)
        c.move_to(-60, -30); c.line_to(60, -14); c.line_to(60, -4); c.line_to(-60, -20); c.close_path(); fill_stroke(c, (0.98, 0.55, 0.62), lw=3)
        c.arc(10, -38, 10, 0, 2 * math.pi); fill_stroke(c, RED, lw=3)
    elif kind == "sandwich":
        c.move_to(-64, 24); c.line_to(64, 24); c.line_to(0, -36); c.close_path(); fill_stroke(c, (0.98, 0.84, 0.55), lw=5)
        c.move_to(-50, 14); c.line_to(50, 14); c.set_source_rgb(*LEAF); c.set_line_width(7); c.stroke()
    c.restore()

def panel(c, x0, y0, w, h, a, tag=None, dark=False, tagcol=None):
    if a <= 0: return
    rrect(c, x0, y0, w, h, 30)
    c.set_source_rgba(*((0.10, 0.12, 0.22) if dark else (0.99, 0.97, 0.91)), a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    if tag:
        c.select_font_face("Anton"); c.set_font_size(36); tw = c.text_extents(tag).x_advance
        rrect(c, x0 + 28, y0 - 26, tw + 44, 54, 20); c.set_source_rgba(*(tagcol or IZ.TEAL), a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        c.move_to(x0 + 50, y0 + 14); c.set_source_rgba(1, 1, 1, a); show(c, tag)

def label(c, txt, x, y, size=40, a=1.0, col=INK, font="Anton"):
    if font == "Anton": c.select_font_face("Anton")
    else: c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); ext = c.text_extents(txt); c.move_to(x - ext.x_advance / 2, y); c.set_source_rgba(*col, a); show(c, txt)

def arrow(c, x0, y0, x1, y1, a=1.0, col=INK, lw=8):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x0, y0); c.line_to(x1 - 18 * math.cos(ang), y1 - 18 * math.sin(ang)); c.set_source_rgba(*col, a); c.set_line_width(lw); c.stroke()
    c.move_to(x1, y1); c.line_to(x1 - 30 * math.cos(ang - 0.45), y1 - 30 * math.sin(ang - 0.45))
    c.line_to(x1 - 30 * math.cos(ang + 0.45), y1 - 30 * math.sin(ang + 0.45)); c.close_path(); c.fill()

def win(s, a0, a1=None, fin=0.4, fout=0.3, e0=0.0, e1=0.0):
    """Fade-in at the start of act a0, fade-out at the end of act a1 (default a0)."""
    b0 = B_(s, a0); b1 = B_(s, a1 or a0)
    return ease(prog(s.t, b0["t0"] + e0, b0["t0"] + e0 + fin)) * (1 - ease(prog(s.t, b1["t1"] + e1 - fout, b1["t1"] + e1)))

def eye_icon(c, x, y, r, a=1.0, look=(0, 0), fog=0.0):
    ell(c, x, y, r * 1.5, r); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.arc(x + look[0] * r * 0.3, y + look[1] * r * 0.3, r * 0.62, 0, 2 * math.pi); c.set_source_rgba(0.25, 0.55, 0.80, a); c.fill()
    c.arc(x + look[0] * r * 0.3, y + look[1] * r * 0.3, r * 0.30, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(x + look[0] * r * 0.3 - r * 0.2, y + look[1] * r * 0.3 - r * 0.2, r * 0.12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    if fog > 0:
        ell(c, x, y, r * 1.5, r); c.set_source_rgba(0.55, 0.58, 0.65, 0.85 * fog * a); c.fill()

def brain_icon(c, x, y, s=1.0, lit=(0, 0, 0, 0), a=1.0):
    """Side view (front to the LEFT). lit = glow of 4 regions: movement (top), smell (front-bottom),
    hearing (side), memory (middle)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    blobs = [(-110, -10, 80), (-50, -70, 85), (40, -80, 88), (115, -30, 78), (80, 40, 70), (-20, 30, 85), (-100, 50, 55)]
    C.limb(c, [(60, 90), (40, 170)], (1.0, 0.62, 0.66), 34)       # brain stem
    c.new_path()
    for bx_, by_, r in blobs: c.new_sub_path(); c.arc(bx_, by_, r, 0, 2 * math.pi)
    c.set_source_rgba(*INK, a); c.set_line_width(14); c.stroke_preserve()     # outline only on the outside:
    c.set_source_rgba(1.0, 0.70, 0.74, a); c.fill()                            # the fill covers the inner half
    regions = [(-10, -105, 70, (0.30, 0.65, 1.0)), (-140, 40, 55, (0.35, 0.80, 0.40)), (60, 50, 60, (1.0, 0.60, 0.15)), (0, 10, 55, (0.70, 0.40, 0.95))]
    c.save()
    for bx_, by_, r in blobs: c.new_sub_path(); c.arc(bx_, by_, r, 0, 2 * math.pi)
    c.clip()
    for (rx, ry, rr, col), k in zip(regions, lit):
        if k <= 0: continue
        g = cairo.RadialGradient(rx, ry, 0, rx, ry, rr * 1.6); g.add_color_stop_rgba(0, *col, 0.95 * k * a); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.arc(rx, ry, rr * 1.6, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.75, 0.40, 0.48, 0.8 * a); c.set_line_width(6); c.set_line_cap(1)
    R = random.Random(9)
    for i in range(16):
        px, py = R.uniform(-170, 170), R.uniform(-140, 100)
        c.move_to(px, py); c.curve_to(px + 20, py - 30, px + 40, py + 30, px + 60, py); c.stroke()
    c.restore()
    c.restore()

def stomach_icon(c, x, y, s=1.0, a=1.0, col=(1.0, 0.62, 0.62)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, -110); c.curve_to(-30, -60, -110, -40, -100, 30); c.curve_to(-90, 110, 60, 120, 100, 40)
    c.curve_to(130, -20, 80, -70, 40, -40); c.curve_to(10, -20, -5, -80, -5, -110); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(7); c.stroke()
    c.restore()

def snail(c, x, y, s=1.0, t=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 0); c.curve_to(-60, -24, 50, -24, 70, 0); c.close_path(); c.set_source_rgba(0.75, 0.80, 0.55, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.arc(0, -40, 36, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.55, 0.30, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.arc(4, -40, 18, 0, 1.6 * math.pi); c.stroke()
    for dx in (54, 66):
        c.move_to(dx, -10); c.line_to(dx + 6, -40 + 3 * math.sin(t * 5)); c.stroke()
        c.arc(dx + 6, -42 + 3 * math.sin(t * 5), 5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    rrect(c, -30, -110, 64, 42, 6); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(-30, -110); c.line_to(2, -88); c.line_to(34, -110); c.stroke()
    c.restore()

def clock(c, x, y, r, hours, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    for i in range(12):
        ang = i * math.pi / 6; c.move_to(x + r * 0.78 * math.cos(ang), y + r * 0.78 * math.sin(ang))
        c.line_to(x + r * 0.9 * math.cos(ang), y + r * 0.9 * math.sin(ang))
    c.set_line_width(4); c.stroke()
    for ln, ang, lw in ((0.5, hours / 12 * 2 * math.pi, 7), (0.75, hours * 2 * math.pi, 4)):
        c.move_to(x, y); c.line_to(x + r * ln * math.sin(ang), y - r * ln * math.cos(ang)); c.set_line_width(lw); c.stroke()

# ================================================================== darkness, glowing eyes, heat camera
def dark_amount(s):
    k, t = s.seg["key"], s.t
    def on_off(a_off, a_on, off_at=0.1, ramp=0.12):
        d = 0.0
        if a_off: d = ease(prog(t, B_(s, a_off)["t0"] + off_at, B_(s, a_off)["t0"] + off_at + ramp))
        if a_on: d *= 1 - ease(prog(t, B_(s, a_on)["t0"] + 0.05, B_(s, a_on)["t0"] + 0.05 + ramp))
        return d
    if k == "intro": return 1.0 - ease(prog(t, B_(s, "lights")["t0"] + 0.05, B_(s, "lights")["t0"] + 0.17))
    if k == "carrots": return on_off("dark", "lights2")
    if k == "outro": return ease(prog(t, B_(s, "dark_end")["t0"] + 0.1, B_(s, "dark_end")["t0"] + 0.22))
    if k == "sleep":
        n = B_(s, "night"); return 0.72 * ease(prog(t, n["t0"], n["t0"] + 0.8)) * (1 - ease(prog(t, n["t1"] - 0.9, n["t1"] - 0.2)))
    return 0.0

def glow_eyes(c, s, x, y, look=(1, 0), sc=1.0, who="bruno"):
    """Remember where a character's eyes are (device space) so they can glow over the darkness."""
    if dark_amount(s) <= 0: return
    if who == "bruno": pts, r = ((x - 34 * sc, y - 250 * sc), (x + 34 * sc, y - 250 * sc)), 26 * sc
    else: pts, r = ((x - 40 * sc, y - 210 * sc), (x + 40 * sc, y - 210 * sc)), 30 * sc
    if not hasattr(s, "glow"): s.glow = []
    for px, py in pts:
        dx, dy = c.user_to_device(px, py); rr = c.user_to_device_distance(r, 0)[0]
        s.glow.append((dx, dy, rr, look))

def lit_later(c, s, fn):
    """Draw fn over the darkness, in the current world transform."""
    if not hasattr(s, "lit"): s.lit = []
    s.lit.append((c.get_matrix(), fn))

def body_filter(surf, c, s):
    edited = False
    if s.seg["key"] == "coldfeet":
        edited = heat_camera(surf, s)
        if edited: c = cairo.Context(surf)
    d = dark_amount(s)
    if d > 0:
        c.save(); c.identity_matrix(); c.set_source_rgba(0.02, 0.03, 0.10, 0.86 * d); c.paint()
        for (x, y, r, lk) in getattr(s, "glow", []):
            g = cairo.RadialGradient(x, y, 0, x, y, r * 2.6)
            g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.55 * d); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0)
            c.set_source(g); c.arc(x, y, r * 2.6, 0, 2 * math.pi); c.fill()
            c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.92, d); c.fill()
            c.arc(x + lk[0] * r * 0.35, y + lk[1] * r * 0.35, r * 0.42, 0, 2 * math.pi); c.set_source_rgba(*INK, d); c.fill()
        for m, fn in getattr(s, "lit", []):
            c.save(); c.set_matrix(m); fn(c, d); c.restore()
        c.restore()
    return edited

_LUT = None
def heat_amount(s):
    if s.seg["key"] != "coldfeet": return 0.0
    on, off = B_(s, "thermal_on"), B_(s, "thermal_off")
    return ease(prog(s.t, on["t1"] - 0.25, on["t1"] + 0.15)) * (1 - ease(prog(s.t, off["t1"] - 0.3, off["t1"] + 0.1)))

def heat_camera(surf, s):
    global _LUT
    k = heat_amount(s)
    if k <= 0: return False
    if _LUT is None:                       # background: cool end of an iron palette
        v = np.linspace(0, 1, 256)[:, None]
        stops = np.array([[0.04, 0.02, 0.16], [0.16, 0.06, 0.42], [0.36, 0.08, 0.55], [0.55, 0.10, 0.50]])
        idx = v[:, 0] * (len(stops) - 1); i0 = np.floor(idx).astype(int).clip(0, len(stops) - 2); f = (idx - i0)[:, None]
        _LUT = ((stops[i0] * (1 - f) + stops[i0 + 1] * f) * 255).astype(np.float32)
    surf.flush()
    arr = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, buffer=surf.get_data())[:, :W]
    rgb = arr[..., 2::-1].astype(np.float32)
    lum = (rgb @ np.array([0.299, 0.587, 0.114], np.float32)).clip(0, 255).astype(np.uint8)
    th = _LUT[lum]
    arr[..., 2::-1] = np.clip(rgb + (th - rgb) * k, 0, 255).astype(np.uint8)
    surf.mark_dirty()
    c = cairo.Context(surf)
    for m, draw, cold_pts, cold in getattr(s, "heat", []):
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp); tc.set_matrix(m); draw(tc)
        c.save(); c.set_matrix(m)
        cx, cy = cold_pts[0]
        g = cairo.RadialGradient(cx, cy - 150, 10, cx, cy - 150, 230)
        g.add_color_stop_rgba(0, 1.0, 0.97, 0.70, k); g.add_color_stop_rgba(0.45, 1.0, 0.62, 0.12, k)
        g.add_color_stop_rgba(0.8, 0.92, 0.22, 0.30, k); g.add_color_stop_rgba(1, 0.70, 0.12, 0.45, k)
        c.set_source(g); c.identity_matrix(); c.mask_surface(tmp, 0, 0)
        for (px, py) in cold_pts[1:]:
            if cold <= 0: break
            c.set_matrix(m); rg = cairo.RadialGradient(px, py, 0, px, py, 70)
            rg.add_color_stop_rgba(0, 0.20, 0.55, 1.0, cold * k); rg.add_color_stop_rgba(0.6, 0.25, 0.35, 0.95, 0.8 * cold * k)
            rg.add_color_stop_rgba(1, 0.4, 0.2, 0.8, 0)
            c.set_source(rg); c.identity_matrix(); c.mask_surface(tmp, 0, 0)
        c.restore()
    return True

def heat_overlay(c, s):
    k = heat_amount(s)
    if k <= 0: return
    rrect(c, 60, 140, 330, 64, 22); c.set_source_rgba(0.08, 0.06, 0.18, 0.85 * k); c.fill()
    c.arc(96, 172, 11, 0, 2 * math.pi); c.set_source_rgba(1, 0.25, 0.25, k * (0.5 + 0.5 * math.sin(s.T * 6))); c.fill()
    c.select_font_face("Anton"); c.set_font_size(40); c.move_to(124, 188); c.set_source_rgba(1, 1, 1, k); show(c, "HEAT CAMERA")
    x0, y0, w = 60, 230, 330                                     # colour scale
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    for p, col in ((0, (0.16, 0.06, 0.42)), (0.3, (0.20, 0.55, 1.0)), (0.6, (0.92, 0.22, 0.30)), (0.8, (1.0, 0.62, 0.12)), (1, (1.0, 0.97, 0.70))):
        g.add_color_stop_rgba(p, *col, k)
    rrect(c, x0, y0, w, 26, 10); c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, k); c.set_line_width(3); c.stroke()
    c.select_font_face("Anton"); c.set_font_size(30)
    c.move_to(x0, y0 + 62); c.set_source_rgba(1, 1, 1, k); show(c, "COLD")
    tw = c.text_extents("WARM").x_advance; c.move_to(x0 + w - tw, y0 + 62); show(c, "WARM")

# ================================================================== scenes
LX, PX = 400, 1440           # room: Kiki's lamp, the plant pot Bruno keeps walking into

def lamp_on(s):
    return 1.0 - dark_amount(s) if s.seg["set"] == "room" else 0.0

def bruno_walk_x(s, x0, x1, t0, t1):
    p = ease(prog(s.t, t0, t1)); return lerp(x0, x1, p), (abs(math.sin(math.pi * 6 * prog(s.t, t0, t1))) * -18 if 0 < p < 1 else 0)

# ---------- intro: the dark room
def w_intro(c, s):
    t = s.t; lights = B_(s, "lights")
    zoom = 1.18 - 0.18 * ease(prog(t, lights["t0"], lights["t0"] + 1.2))
    camx = 140 * (1 - ease(prog(t, lights["t0"], lights["t0"] + 1.2)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    cr, bump, lights = B_(s, "crunch"), B_(s, "bump"), B_(s, "lights")
    lamp(c, LX, lamp_on(s))
    hit = bump["t0"] + 0.35
    wob = math.sin((t - hit) * 18) * math.exp(-(t - hit) * 3) if t > hit else 0
    plant_pot(c, PX, wob)
    carrot_pile(c, 1120, GY, 5)
    if t < cr["talk1"] - 0.2:
        bx, hop = 940, 0
    elif t < hit:
        bx, hop = bruno_walk_x(s, 940, PX - 205, cr["talk1"] - 0.2, hit)
    else:
        q = prog(t, hit, hit + 0.35); bx = PX - 205 - 50 * math.sin(math.pi * 0.5 * q); hop = -30 * math.sin(math.pi * q)
    dazed = t >= hit and t < B_(s, "flashes")["t0"] + 1.0
    rot = 0.08 * math.sin(T * 4) if dazed else 0.0
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("shock" if dazed else "happy")
    pose = "up" if t < cr["talk1"] - 0.2 else None
    bruno(c, s, bx, look=(1, 0) if t < lights["t0"] + 0.3 else (-1, 0), pose=pose, mood=mood, jump=hop, rot=rot)
    if t < cr["talk1"] - 0.2:                           # munching
        bite = clamp(t / 1.3) if t < 1.3 else 0.6
        carrot(c, bx + 160, GY - 196 + dog_bob(s, mouth(s, "bruno")), 0.9, math.pi + 0.3, bite=bite)
    glow_eyes(c, s, bx, GY + hop + dog_bob(s, mouth(s, "bruno")), look=(1, 0) if t < lights["t0"] else (-1, 0))
    if t >= hit:
        a = 1 - prog(t, B_(s, "flashes")["t0"] + 0.6, B_(s, "flashes")["t0"] + 1.2)
        if a > 0:
            stars_ring(c, bx - 10, GY - 330, T, a=a)
            if dark_amount(s) > 0: lit_later(c, s, lambda cc, d, bx=bx, a=a: stars_ring(cc, bx - 10, GY - 330, T, a=a))
    kpose = "up" if lights["t0"] - 0.1 <= t < lights["t0"] + 0.5 else None
    kiki(c, s, KX, look=(1, 0), pose=kpose)
    glow_eyes(c, s, KX, GY, look=(1, 0), sc=0.95, who="kiki")

def montage_body(c, who, T):
    y0 = 880
    if who == "carrot":
        carrot(c, W / 2 + 260, 560, 2.6, math.pi - 0.5)
        eye_icon(c, W / 2 - 330, 560, 80, look=(1, 0))
    elif who == "butterfly":
        for i, (dx, dy) in enumerate(((-250, 60), (0, -40), (250, 80))):
            butterfly(c, W / 2 + dx, 600 + dy + 20 * math.sin(T * 3 + i), 2.0, T * 12 + i, col=((0.98, 0.55, 0.20), (0.55, 0.45, 0.95), (0.30, 0.75, 0.55))[i])
    elif who == "pig": pig(c, W / 2 + 60, y0, 1.6, T, look=(-1, 0)); [drop(c, W / 2 - 200 + 120 * i, 440 + 30 * math.sin(T * 4 + i), 2.0) for i in range(4)]
    elif who == "brain": brain_icon(c, W / 2, 620, 1.5, lit=(0.3 + 0.3 * math.sin(T * 5), 0, 0, 0))
    elif who == "cold":
        c.save(); c.translate(W / 2 - 120, 660)
        ell(c, 0, 60, 120, 100); fill_stroke(c, (0.62, 0.85, 1.0), lw=10)
        for (tx, ty) in ((-130, -70), (-50, -140), (50, -140), (130, -70)):
            ell(c, tx, ty, 46, 58); fill_stroke(c, (0.62, 0.85, 1.0), lw=10)
        c.restore()
        c.save(); c.translate(W / 2 + 300, 600)
        for i in range(6):
            ang = i * math.pi / 3; c.move_to(0, 0); c.line_to(130 * math.cos(ang), 130 * math.sin(ang))
            c.move_to(80 * math.cos(ang), 80 * math.sin(ang)); c.line_to(80 * math.cos(ang) + 35 * math.cos(ang + 0.8), 80 * math.sin(ang) + 35 * math.sin(ang + 0.8))
            c.move_to(80 * math.cos(ang), 80 * math.sin(ang)); c.line_to(80 * math.cos(ang) + 35 * math.cos(ang - 0.8), 80 * math.sin(ang) + 35 * math.sin(ang - 0.8))
        c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.set_line_cap(1); c.stroke(); c.restore()
    else: heart(c, W / 2, 620, 210, crack=1.0)

# ---------- 1 carrots (room)
def w_carrots(c, s):
    t = s.t; bonk, l2 = B_(s, "bonk"), B_(s, "lights2")
    k = ease(prog(t, B_(s, "walk_dark")["t0"], bonk["t0"])) * (1 - ease(prog(t, l2["t0"], l2["t0"] + 0.8)))
    camx, zoom = cam_base(s, 180 * k, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_carrots(c, s)

def _w_carrots(c, s):
    t = s.t; T = s.T
    dare, walk, bonk, l2 = B_(s, "dare"), B_(s, "walk_dark"), B_(s, "bonk"), B_(s, "lights2")
    lamp(c, LX, lamp_on(s))
    hit = bonk["t0"] + 0.1
    wob = math.sin((t - hit) * 18) * math.exp(-(t - hit) * 3) if t > hit else 0
    plant_pot(c, PX, wob)
    carrot_pile(c, 1210, GY, 4)
    home = 1040
    if t < walk["t0"]: bx, hop = home, 0
    elif t < hit: bx, hop = bruno_walk_x(s, home, PX - 205, walk["t0"], hit)
    elif t < l2["t0"] + 0.3:
        q = prog(t, hit, hit + 0.35); bx = PX - 205 - 50 * math.sin(math.pi * 0.5 * q); hop = -30 * math.sin(math.pi * q)
    else: bx, hop = bruno_walk_x(s, PX - 255, home, l2["t0"] + 0.3, l2["t0"] + 1.3)
    dazed = hit <= t < l2["t0"] + 1.3
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("shock" if dazed else None)
    pose = "up" if during(s, "dare") and t < dare["t0"] + 1.0 else None
    munching = during(s, "munch_after") and t > B_(s, "munch_after")["talk1"]
    if munching: pose = "up"
    bruno(c, s, bx, look=(1, 0) if t < l2["t0"] + 0.3 else (-1, 0), mood=mood, pose=pose, jump=hop, rot=0.08 * math.sin(T * 4) if dazed else 0)
    if (during(s, "dare") and t < dare["t0"] + 1.0) or munching:
        carrot(c, bx + 160, GY - 196 + dog_bob(s, mouth(s, "bruno")), 0.9, math.pi + 0.3, bite=0.5 if munching else 0.2)
    glow_eyes(c, s, bx, GY + hop + dog_bob(s, mouth(s, "bruno")), look=(1, 0))
    if hit <= t < l2["t0"] + 1.6:
        a = 1 - prog(t, l2["t0"] + 1.0, l2["t0"] + 1.6)
        stars_ring(c, bx - 10, GY - 330, T, a=a)
        if dark_amount(s) > 0: lit_later(c, s, lambda cc, d, bx=bx, a=a: stars_ring(cc, bx - 10, GY - 330, T, a=a))
    kpose = "up" if (B_(s, "dark")["t0"] - 0.1 <= t < B_(s, "dark")["t0"] + 0.5 or l2["t0"] - 0.1 <= t < l2["t0"] + 0.4) else None
    kiki(c, s, KX, look=(1, 0), pose=kpose)
    glow_eyes(c, s, KX, GY, look=(1, 0), sc=0.95, who="kiki")

def carrots_overlay(c, s):
    t = s.t; T = s.T
    if t < B_(s, "lights2")["t0"] or t > B_(s, "radar")["t1"] + 0.4: return
    x0, y0, w, h = 1180, 250, 660, 440
    a = win(s, "lights2", "radar")
    st_vit = B_(s, "lights2"); st_eye = B_(s, "eye"); st_ex = B_(s, "extra"); st_po = B_(s, "poster"); st_ra = B_(s, "radar")
    if t < st_po["t0"]:
        panel(c, x0, y0, w, h, a, tag="VITAMIN A")
        if t < st_eye["t0"]:                                   # carrot -> vitamin A -> eye
            p1 = ease(prog(t, st_vit["t0"] + 0.4, st_vit["t0"] + 0.9)); p2 = ease(prog(t, st_vit["t0"] + 2.4, st_vit["t0"] + 2.9))
            p3 = ease(prog(t, st_vit["t0"] + 4.0, st_vit["t0"] + 4.5))
            if p1 > 0: carrot(c, x0 + 170, y0 + 210, 1.0 * back(p1), math.pi - 0.6)
            if p2 > 0:
                arrow(c, x0 + 190, y0 + 210, x0 + 270, y0 + 210, a=p2)
                rrect(c, x0 + 285, y0 + 175, 160, 70, 30); c.set_source_rgba(1.0, 0.60, 0.15, p2); c.fill_preserve(); c.set_source_rgba(*INK, p2); c.set_line_width(5); c.stroke()
                label(c, "VITAMIN A", x0 + 365, y0 + 224, 36, a=p2, col=(1, 1, 1))
            if p3 > 0:
                arrow(c, x0 + 455, y0 + 210, x0 + 515, y0 + 210, a=p3)
                eye_icon(c, x0 + 580, y0 + 210, 40 * back(p3), a=p3)
            label(c, "beta-carotene", x0 + 170, y0 + 330, 30, a=p1, font="M")
        else:
            pe = ease(prog(t, st_eye["t0"] + 0.2, st_eye["t0"] + 0.7))
            for i, (lab, fog) in enumerate((("ENOUGH", 0.0), ("TOO LITTLE", 1.0))):
                cx = x0 + 180 + 300 * i
                ff = fog * ease(prog(t, st_eye["t0"] + 2.6, st_eye["t0"] + 3.4))
                eye_icon(c, cx, y0 + 190, 56, a=pe, look=(0.4 * math.sin(T * 2), 0), fog=ff)
                label(c, lab, cx, y0 + 300, 40, a=pe)
                if i == 1 and ff > 0.3: label(c, "NIGHT BLINDNESS", cx, y0 + 350, 32, a=pe * ff, col=RED)
            c.arc(x0 + 330, y0 + 80, 26, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.7, pe); c.fill()
            c.arc(x0 + 342, y0 + 72, 22, 0, 2 * math.pi); c.set_source_rgba(0.99, 0.97, 0.91, pe); c.fill()
            if t >= st_ex["t0"]:                               # extra carrots: the eye stays the same
                pa = ease(prog(t, st_ex["t0"] + 0.3, st_ex["t0"] + 0.8))
                for j in range(4): carrot(c, x0 + 90 + 50 * j, y0 + 400, 0.55 * back(pa), math.pi - 0.2 + 0.1 * j)
                label(c, "+ EXTRA", x0 + 420, y0 + 412, 34, a=pa, col=ORANGE)
    elif t < st_ra["t0"]:                                       # the war-time poster
        pa = ease(prog(t, st_po["t0"], st_po["t0"] + 0.4))
        c.save(); c.translate(x0 + w / 2, y0 + h / 2 + 10); c.rotate(-0.03); c.scale(max(1e-3, back(pa)), max(1e-3, back(pa)))
        rrect(c, -230, -240, 460, 480, 12); c.set_source_rgba(0.95, 0.90, 0.76, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
        rrect(c, -205, -215, 410, 120, 8); c.set_source_rgba(0.12, 0.20, 0.38, a); c.fill()
        label(c, "CARROTS HELP YOU", 0, -168, 44, a=a, col=(1.0, 0.85, 0.40)); label(c, "SEE IN THE BLACKOUT", 0, -116, 44, a=a, col=(1, 1, 1))
        carrot(c, 0, 195, 1.4, math.pi / 2)
        for ex in (-12, 12): c.arc(ex, 52, 6, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        c.arc(0, 66, 14, 0.35, math.pi - 0.35); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "1940s BRITAIN", 0, 226, 28, a=a, col=INK)
        c.restore()
    else:                                                       # radar finds the night bombers
        panel(c, x0, y0, w, h, a, tag="RADAR", dark=True)
        cx, cy, R = x0 + 200, y0 + 240, 150
        c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.25, 0.12, a); c.fill_preserve(); c.set_source_rgba(0.3, 1.0, 0.5, a); c.set_line_width(5); c.stroke()
        for rr in (50, 100): c.arc(cx, cy, rr, 0, 2 * math.pi); c.set_source_rgba(0.3, 1.0, 0.5, 0.4 * a); c.set_line_width(2); c.stroke()
        ang = T * 2.4
        c.move_to(cx, cy); c.arc(cx, cy, R, ang - 0.5, ang); c.close_path(); c.set_source_rgba(0.3, 1.0, 0.5, 0.35 * a); c.fill()
        bx_, by_ = cx + 70, cy - 60
        bl = 0.5 + 0.5 * math.cos(ang - math.atan2(by_ - cy, bx_ - cx))
        c.arc(bx_, by_, 11, 0, 2 * math.pi); c.set_source_rgba(0.6, 1.0, 0.7, a * (0.3 + 0.7 * bl)); c.fill()
        px_ = x0 + 470 + 30 * math.sin(T); py_ = y0 + 170                         # the night fighter
        c.save(); c.translate(px_, py_)
        c.move_to(-110, 0); c.line_to(110, -6); c.line_to(110, 8); c.line_to(-110, 12); c.close_path(); c.set_source_rgba(0.75, 0.80, 0.90, a); c.fill()
        c.move_to(-20, -70); c.line_to(20, -70); c.line_to(30, 80); c.line_to(-30, 80); c.close_path(); c.fill()
        c.restore()
        for i in range(3):
            q = (T * 0.8 + i / 3) % 1
            c.arc(px_ - 110, py_ + 4, 40 + 120 * q, math.pi * 0.75, math.pi * 1.25); c.set_source_rgba(0.6, 0.9, 1.0, a * (1 - q)); c.set_line_width(4); c.stroke()
        label(c, "NIGHT PILOT", x0 + 470, y0 + 330, 34, a=a, col=(1, 1, 1))

# ---------- 2 butterflies (day): the talent show
SX = 1040       # stage centre (Bruno stands on it)
STAGE_H = 70
def w_butterflies(c, s):
    t = s.t; on, off = B_(s, "xray_on"), B_(s, "xray_off")
    k = ease(prog(t, B_(s, "flutter")["t0"], B_(s, "flutter")["t0"] + 0.8)) * (1 - ease(prog(t, on["t0"], on["t0"] + 0.8)))
    camx, zoom = cam_base(s, 90 * k, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_butterflies(c, s)

def stage(c, x):
    c.rectangle(x - 230, GY - STAGE_H, 460, STAGE_H + 8); fill_stroke(c, (0.72, 0.48, 0.30), lw=6)
    for i in range(1, 5):
        c.move_to(x - 230 + i * 92, GY - STAGE_H); c.line_to(x - 230 + i * 92, GY + 8)
    c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.stroke()
    c.rectangle(x - 240, GY - STAGE_H - 14, 480, 18); fill_stroke(c, (0.82, 0.58, 0.38), lw=5)

def _w_butterflies(c, s):
    t = s.t; T = s.T
    crowd, fl, ow, no, sing = B_(s, "crowd"), B_(s, "flutter"), B_(s, "openwide"), B_(s, "nothing"), B_(s, "sing")
    ca = back(prog(t, crowd["t0"] + 0.1, crowd["t0"] + 0.5)) if t >= crowd["t0"] else 0.0
    cheer = t >= sing["talk1"] + 0.6
    if ca > 0:                                                  # the audience
        jump = -30 * abs(math.sin(T * 7)) if cheer else 0
        c.save(); c.translate(1470, GY); c.scale(max(1e-3, ca), max(1e-3, ca)); c.translate(-1470, -GY)
        LT.shadow(c, 1470, GY + 4, 110, 16)
        c.save(); c.translate(0, jump); LT.ostrich(c, 1470, s=0.55, t=T, look=(-1, 0.3), flip=True); c.restore()
        c.restore()
        c.save(); c.translate(1790, GY); c.scale(max(1e-3, ca), max(1e-3, ca)); c.translate(-1790, -GY)
        c.save(); c.translate(0, jump * 0.6); C.elephant(c, 1820, GY, 0.62, T, look=(-1, 0), smile=1 if cheer else 0, trunk=-1.0 if cheer else 0.0); c.restore()
        c.restore()
    stage(c, SX)
    if during(s, "sing") and t > sing["talk1"]:                  # spotlight
        g = cairo.RadialGradient(SX, GY - 200, 20, SX, GY - 200, 380)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.35); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        c.set_source(g); c.arc(SX, GY - 200, 380, 0, 2 * math.pi); c.fill()
    shake = 0.0
    if fl["t0"] <= t < no["t1"]: shake = 6 * math.sin(T * 50)
    wide = ow["t0"] <= t < no["t1"]
    mood = "shock" if wide else None
    look = (0, -1) if wide else ((1, 0) if t < crowd["t0"] else (1, 0))
    pose = "both_up" if wide else None
    if during(s, "sing") and t > sing["talk1"]: pose = "both_up"; mood = "excited"
    bruno(c, s, SX + shake, y=GY - STAGE_H, look=look, pose=pose, mood=mood)
    if wide:                                                    # mouth wide open: nothing comes out
        bb = GY - STAGE_H + dog_bob(s, 1.0)
        ell(c, SX + shake, bb - 176, 30, 26); c.set_source_rgb(0.42, 0.12, 0.16); c.fill()
    if fl["t0"] <= t < ow["t1"]:                                 # flutter lines on the tummy
        for i in range(3):
            q = (T * 3 + i / 3) % 1
            c.move_to(SX - 40 + 30 * i, GY - STAGE_H - 70 - 40 * q); c.curve_to(SX - 30 + 30 * i, GY - STAGE_H - 80 - 40 * q, SX - 20 + 30 * i, GY - STAGE_H - 60 - 40 * q, SX - 10 + 30 * i, GY - STAGE_H - 70 - 40 * q)
            c.set_source_rgba(*INK, 1 - q); c.set_line_width(4); c.stroke()
    if no["t0"] <= t < no["t1"]:                                 # "..."
        for i in range(3):
            a = clamp((t - no["t0"]) * 3 - i * 0.5)
            c.arc(SX + 120 + i * 34, GY - STAGE_H - 380, 10, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    if during(s, "sing") and t > sing["talk1"]:                  # notes
        for i in range(4):
            q = ((t - sing["talk1"]) * 0.8 + i / 4) % 1
            nx, ny = SX + 80 + 160 * q + 30 * math.sin(i * 2 + T * 3), GY - STAGE_H - 300 - 260 * q
            c.arc(nx, ny, 14, 0, 2 * math.pi); c.set_source_rgba(*INK, 1 - q); c.fill()
            c.move_to(nx + 12, ny); c.line_to(nx + 12, ny - 52); c.line_to(nx + 34, ny - 40); c.set_line_width(5); c.stroke()
    kiki(c, s, KX - 60, look=(1, 0))

def xray_overlay(c, s):
    t = s.t; T = s.T
    on, bl, nv, off = B_(s, "xray_on"), B_(s, "xray_blood"), B_(s, "xray_nerves"), B_(s, "xray_off")
    if t < on["t0"] + 0.8 or t > off["t1"] + 0.3: return
    a = ease(prog(t, on["t0"] + 0.8, on["t0"] + 1.2)) * (1 - ease(prog(t, off["t1"] - 0.2, off["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="X-RAY", dark=True)
    cx, cy = x0 + w / 2, y0 + 215
    c.save(); c.translate(cx, cy); c.scale(0.8, 0.8)                 # Bruno's silhouette, x-ray blue
    c.set_source_rgba(0.55, 0.80, 1.0, 0.35 * a); c.set_line_width(5)
    ell(c, 0, 20, 120, 150); c.stroke(); c.arc(0, -170, 70, 0, 2 * math.pi); c.stroke()
    for sx in (-1, 1):
        c.move_to(sx * 95, -30); c.line_to(sx * 190, 40); c.move_to(sx * 50, 150); c.line_to(sx * 60, 190); c.stroke()
    c.restore()
    blood = ease(prog(t, bl["t0"] + 0.5, bl["t0"] + 1.5))
    pale = 0.45 * blood
    stomach_icon(c, cx - 10, cy + 20, 0.85, a=a, col=(1.0 - pale * 0.2, 0.62 + pale * 0.25, 0.62 + pale * 0.25))
    if t >= bl["t0"]:
        targets = [(-160, 30), (160, 30), (-50, 150), (50, 150)]
        for i in range(16):
            tx, ty = targets[i % 4]; q = (T * 0.7 + i / 16) % 1
            px = cx - 10 + tx * q; py = cy + 20 + ty * q
            c.arc(px, py, 13, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.25, 0.25, a * blood * (1 - 0.6 * q)); c.fill()
        for tx, ty in targets:
            c.arc(cx - 10 + tx, cy + 20 + ty, 34 + 5 * math.sin(T * 6), 0, 2 * math.pi); c.set_source_rgba(1.0, 0.35, 0.35, 0.5 * a * blood); c.fill()
        label(c, "MUSCLES", cx + 220, cy + 110, 34, a=a * blood, col=(1, 0.6, 0.6))
    if t >= nv["t0"]:
        nk = ease(prog(t, nv["t0"] + 0.3, nv["t0"] + 1.2))
        R = random.Random(4); c.set_line_width(5)
        for i in range(26):
            px, py = cx - 10 + R.uniform(-75, 75), cy + 20 + R.uniform(-70, 70)
            fl = 0.5 + 0.5 * math.sin(T * 14 + i)
            c.move_to(px, py); c.line_to(px + R.uniform(-30, 30), py + R.uniform(-30, 30))
            c.set_source_rgba(1.0, 0.9, 0.3, a * nk * fl); c.stroke()
        label(c, "GUT NERVES", cx - 10, cy + 208, 36, a=a * nk, col=(1.0, 0.9, 0.3))
        for i in range(3):                                         # the "butterfly" feeling
            butterfly(c, cx - 230 + 50 * i, cy - 90 - 25 * math.sin(T * 3 + i), 0.45, T * 14 + i, col=(1.0, 0.9, 0.3))

# ---------- 3 hair (dusk)
BUSH = 1560
def w_hair(c, s):
    t = s.t; sw = B_(s, "swoop")
    k = ease(prog(t, sw["t0"] + 0.6, sw["t0"] + 0.9)) * (1 - ease(prog(t, B_(s, "skin")["t0"], B_(s, "skin")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 120 * k, 1.0 + 0.14 * k)
    return camx, zoom, lambda: _w_hair(c, s)

def fur_puff(c, x, y, p, T):
    """Spiky puffed-up fur behind Bruno (p 0..1)."""
    if p <= 0: return
    c.save(); c.translate(x, y)
    n = 26
    for layer, (rr, col) in enumerate(((1.0, IZ.BROWN), (0.9, IZ.TAN))):
        c.new_path()
        for i in range(n * 2 + 1):
            ang = -math.pi / 2 + i * math.pi / n
            base_r = 150 if math.sin(ang) > -0.3 else 120
            r = (base_r + (60 if i % 2 == 0 else 0) * p + 4 * math.sin(T * 20 + i)) * rr * (0.85 + 0.15 * p)
            px, py = r * math.cos(ang), -170 + r * math.sin(ang) * 1.15
            if i == 0: c.move_to(px, py)
            else: c.line_to(px, py)
        c.close_path(); c.set_source_rgba(*col, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()

def bush(c, x, shake=0.0):
    for (dx, dy, r) in ((-90, -70, 80), (0, -110, 100), (95, -70, 85), (-40, -30, 70), (50, -30, 72)):
        c.arc(x + dx + shake * math.sin(dx), GY + dy, r, 0, 2 * math.pi); fill_stroke(c, (0.20, 0.32, 0.26), lw=6)

def _w_hair(c, s):
    t = s.t; T = s.T
    br, ru, sw, pu, pb, st = (B_(s, a) for a in ("brave", "rustle", "swoop", "puffed", "pose_big", "stamp"))
    shake = 10 * math.sin(T * 40) if during(s, "rustle") else 0
    bush(c, BUSH, shake)
    puff = ease(prog(t, sw["t0"] + 0.75, sw["t0"] + 0.95)) * (1 - ease(prog(t, B_(s, "idiom")["t0"], B_(s, "idiom")["t0"] + 0.6)))
    if t >= pb["t0"]: puff = max(puff, 1.0) if t < B_(s, "idiom")["t0"] else puff
    bx = BX + (40 * math.sin(T * 1.5) if during(s, "brave") else 0)
    bob = dog_bob(s, mouth(s, "bruno"))
    fur_puff(c, bx, GY + bob, puff * (1.25 if t >= pb["t0"] and t < st["t1"] else 1.0), T)
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if puff > 0.5 and t < B_(s, "skin")["t0"] + 1 else None)
    look = (1, 0) if during(s, "rustle") or during(s, "who") else (-1, 0)
    pose = "both_up" if (during(s, "pose_big") or puff > 0.5 and t < pu["t1"]) else None
    bruno(c, s, bx, look=look, mood=mood, pose=pose, sc=1.0 + 0.06 * puff)
    if sw["t0"] <= t < sw["t1"]:                                 # the bat swoops right past Bruno's nose
        q = prog(t, sw["t0"], sw["t0"] + 1.1)
        bxp = lerp(BUSH + 100, -100, q); byp = GY - 520 + 300 * math.sin(math.pi * q)
        C.tiny_bat(c, bxp, byp, 2.0, flap=T * 26)
    if during(s, "bigger"):                                     # size arrows
        a = ease(prog(t, B_(s, "bigger")["t0"] + 0.5, B_(s, "bigger")["t0"] + 1.0))
        for sx in (-1, 1): arrow(c, bx + sx * 170, GY - 170, bx + sx * 270, GY - 170, a=a, col=(1, 0.85, 0.3))
        arrow(c, bx, GY - 360, bx, GY - 450, a=a, col=(1, 0.85, 0.3))
    kiki(c, s, KX, look=(1, 0))

def skin_overlay(c, s):
    t = s.t; T = s.T
    sk, go, bg = B_(s, "skin"), B_(s, "goose"), B_(s, "bigger")
    if t < sk["t0"] or t > go["t1"] + 0.3: return
    a = ease(prog(t, sk["t0"] + 0.2, sk["t0"] + 0.6)) * (1 - ease(prog(t, go["t1"] - 0.2, go["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="UNDER THE SKIN")
    pull = ease(prog(t, sk["t0"] + 1.5, sk["t0"] + 2.6))
    top = y0 + 190
    c.move_to(x0 + 30, top); c.line_to(x0 + w - 30, top); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for i, (col, hh) in enumerate((((1.0, 0.82, 0.72), 50), ((0.98, 0.70, 0.62), 90), ((1.0, 0.90, 0.70), 90))):
        yy = top + sum(v for _, v in ((None, 50), (None, 90), (None, 90))[:i])
        c.rectangle(x0 + 30, yy, w - 60, hh); c.set_source_rgba(*col, a); c.fill()
    for j, fx in enumerate((x0 + 200, x0 + 460)):
        bump_ = 46 * pull
        c.move_to(fx - 60, top); c.curve_to(fx - 30, top, fx - 30, top - bump_, fx, top - bump_); c.curve_to(fx + 30, top - bump_, fx + 30, top, fx + 60, top)
        c.line_to(fx + 60, top + 6); c.line_to(fx - 60, top + 6); c.close_path(); c.set_source_rgba(1.0, 0.82, 0.72, a); c.fill()
        c.move_to(fx - 60, top); c.curve_to(fx - 30, top, fx - 30, top - bump_, fx, top - bump_); c.curve_to(fx + 30, top - bump_, fx + 30, top, fx + 60, top)
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        ell(c, fx, top + 150, 22, 50); c.set_source_rgba(0.85, 0.55, 0.45, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        ang = lerp(-0.85, 0.0, pull)                              # the hair: lying flat -> standing up
        c.save(); c.translate(fx, top + 120); c.rotate(ang)
        c.move_to(0, 0); c.line_to(0, -270); c.set_source_rgba(*IZ.BROWN, a); c.set_line_width(10); c.set_line_cap(1); c.stroke(); c.restore()
        mx0, my0 = fx + 18, top + 140                              # the tiny muscle
        mx1, my1 = fx + 120 - 30 * pull, top + 40 + 20 * pull
        c.move_to(mx0, my0); c.line_to(mx1, my1); c.set_source_rgba(0.85, 0.20, 0.25, a); c.set_line_width(16 + 8 * pull); c.stroke()
    label(c, "HAIR", x0 + 100, y0 + 120, 34, a=a)
    label(c, "TINY MUSCLE", x0 + 330, y0 + 410, 34, a=a, col=(0.85, 0.20, 0.25))
    if t >= go["t0"]: label(c, "GOOSEBUMPS", x0 + w / 2, y0 + 120, 40, a=a * ease(prog(t, go["t0"], go["t0"] + 0.4)), col=IZ.TEAL)

# ---------- 4 pig (meadow)
PIGX, MUDX = 1560, 1520
def w_pig(c, s):
    t = s.t; sp = B_(s, "splat")
    k = ease(prog(t, B_(s, "mud")["t0"], B_(s, "mud")["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "mudcool")["t1"] - 0.5, B_(s, "mudcool")["t1"])))
    k2 = ease(prog(t, sp["t0"] - 0.2, sp["t0"] + 0.3)) * (1 - ease(prog(t, B_(s, "stamp")["t1"], B_(s, "stamp")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 300 * k + 160 * k2, 1.0 + 0.12 * k)
    return camx, zoom, lambda: _w_pig(c, s)

def _w_pig(c, s):
    t = s.t; T = s.T
    jk, pin, mud, jm, sp, mc = (B_(s, a) for a in ("jacks", "pig_in", "mud", "jump_mud", "splat", "mudcool"))
    puddle(c, MUDX, 260)
    if t >= pin["t0"]:                                            # the pig
        q = prog(t, pin["t0"], pin["t0"] + 1.2)
        px = lerp(2150, PIGX + 200, ease(q)); walk = T * 2.2 if q < 1 else 0
        roll = 0.0; mudk = 0.0; py = GY
        if t >= mud["t0"]:
            q2 = prog(t, mud["t0"], mud["t0"] + 0.9)
            px = lerp(PIGX + 200, MUDX, ease(q2)); walk = T * 2.2 if q2 < 1 else 0
            roll = math.sin(math.pi * prog(t, mud["t0"] + 0.9, mud["t0"] + 2.0)) if t < mud["t0"] + 2.0 else 0.0
            mudk = ease(prog(t, mud["t0"] + 1.0, mud["t0"] + 1.6))
            if t >= mud["t0"] + 2.0: roll = 0.25 * (1 + math.sin(T * 1.2)) / 2      # lounging
        pig(c, px, py, 0.9, T, walk=walk, look=(-1, 0.2), mud=mudk, roll=roll, blink=(T % 3.7) < 0.12)
        if mud["t0"] + 0.9 <= t < mud["t0"] + 1.6:
            burst(c, MUDX, GY - 10, t, mud["t0"] + 0.9, mud["t0"] + 1.2, 31, rate=40, col=MUD, life=0.7)
        if during(s, "mudcool"):                                  # cool wisps rising off the drying mud
            for i in range(4):
                q = ((t - mc["t0"]) * 0.6 + i / 4) % 1
                c.move_to(MUDX - 120 + 80 * i, GY - 200 - 120 * q); c.curve_to(MUDX - 100 + 80 * i, GY - 240 - 120 * q, MUDX - 140 + 80 * i, GY - 260 - 120 * q, MUDX - 120 + 80 * i, GY - 300 - 120 * q)
                c.set_source_rgba(0.85, 0.95, 1.0, 0.8 * (1 - q)); c.set_line_width(6); c.stroke()
    # Bruno: jumping jacks + sweat, then the mud jump
    jump, pose, bx = 0.0, None, BX
    if during(s, "jacks"):
        ph = (t - jk["t0"]) * 2.0
        jump = -50 * abs(math.sin(math.pi * ph)); pose = "both_up" if int(ph * 2) % 2 == 0 else "rest"
    if t >= sp["t0"]:
        q = prog(t, sp["t0"], sp["t0"] + 0.5)
        bx = lerp(BX, MUDX - 120, ease(q)); jump = -260 * math.sin(math.pi * q) if q < 1 else 0
    in_mud = t >= sp["t0"] + 0.5
    if in_mud:
        c.save(); c.rectangle(-4000, -4000, 9000, 4000 + GY - 30); c.clip()
        bruno(c, s, bx, y=GY + 60, look=(-1, 0), mood=s.cur["mood"] if s.cur["who"] == "bruno" else "happy", shadow=False)
        c.restore()
        for i in range(8):                                        # mud on Bruno
            R = random.Random(70 + i); ell(c, bx + R.uniform(-90, 90), GY - R.uniform(60, 260), R.uniform(16, 30), R.uniform(10, 20))
            c.set_source_rgba(*MUD, 0.9); c.fill()
        if t < sp["t0"] + 1.0: burst(c, bx, GY - 10, t, sp["t0"] + 0.5, sp["t0"] + 0.8, 41, rate=60, col=MUD, life=0.9, vx=(300, 800))
    else:
        bruno(c, s, bx, look=(-1, 0) if t < pin["t0"] else (1, 0), pose=pose, jump=jump,
              mood="excited" if during(s, "jacks") else None)
    if t < pin["t1"] + 2:                                         # sweat drops fly off Bruno
        for i in range(6):
            q = ((t * 1.3) + i / 6) % 1; sx = -1 if i % 2 else 1
            drop(c, bx + sx * (70 + 150 * q), GY - 300 + jump - 80 * math.sin(math.pi * q) + 200 * q * q, 1.1, a=(1 - q) * (1 - prog(t, pin["t1"], pin["t1"] + 1)))
    kx = KX
    kiki(c, s, kx, look=(1, 0), mood=("sly" if t >= sp["t0"] + 0.6 and s.cur["who"] != "kiki" else None))
    if t >= sp["t0"] + 0.6:                                       # Kiki got splattered
        for i in range(6):
            R = random.Random(90 + i); ell(c, kx + R.uniform(-70, 70), GY - R.uniform(60, 280), R.uniform(10, 20), R.uniform(8, 14))
            c.set_source_rgba(*MUD, 0.95 * ease(prog(t, sp["t0"] + 0.6, sp["t0"] + 0.8))); c.fill()

def pig_overlay(c, s):
    a = 1 - ease(prog(s.t, B_(s, "mud")["t0"], B_(s, "mud")["t0"] + 1.0))
    if a > 0: sun(c, 1700, 330, s.T, a=a)

# ---------- 5 brain (room)
def w_brain(c, s):
    t = s.t; fz = B_(s, "fizzle")
    k = ease(prog(t, B_(s, "helmet")["t0"] + 1.0, B_(s, "helmet")["t0"] + 1.6)) * (1 - ease(prog(t, fz["t1"], fz["t1"] + 0.6)))
    camx, zoom = cam_base(s, 40 * k, 1.0 + 0.16 * k)
    return camx, zoom, lambda: _w_brain(c, s)

def helmet(c, x, y, T, on, broken):
    c.save(); c.translate(x, y)
    c.arc(0, -262, 104, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, (0.78, 0.80, 0.86), lw=7)
    c.rectangle(-112, -272, 224, 26); fill_stroke(c, (0.60, 0.62, 0.70), lw=6)
    for i, dx in enumerate((-70, 0, 70)):
        top = -360 - (30 if dx == 0 else 0)
        C.limb(c, [(dx * 0.8, -330), (dx, top + 40)], (0.55, 0.57, 0.62), 10)
        glow = on * (0.6 + 0.4 * math.sin(T * 30 + i)) if not broken else 0.0
        if glow > 0:
            g = cairo.RadialGradient(dx, top, 0, dx, top, 80); g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.7 * glow); g.add_color_stop_rgba(1, 1, 0.95, 0.5, 0)
            c.set_source(g); c.arc(dx, top, 80, 0, 2 * math.pi); c.fill()
        c.arc(dx, top, 26, 0, 2 * math.pi)
        fill_stroke(c, (1, 0.93, 0.45) if glow > 0.2 else ((0.45, 0.45, 0.5) if broken else (0.95, 0.95, 0.88)), lw=5)
        if broken:
            c.move_to(dx - 12, top - 8); c.line_to(dx + 2, top + 2); c.line_to(dx - 4, top + 10); c.line_to(dx + 12, top + 18)
            c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.restore()

def _w_brain(c, s):
    t = s.t; T = s.T
    hm, fz, jobs = B_(s, "helmet"), B_(s, "fizzle"), B_(s, "jobs")
    pose, look, mood = None, (-1, 0), None
    if during(s, "jobs"):
        el = prog(t, jobs["t0"], jobs["talk1"])
        if el < 0.17: pose = "wave"
        elif el < 0.33: look = (0, -0.5)
        elif el < 0.50: look = (1, -0.2)
        elif el < 0.75: pose = "chin"
    if during(s, "fizzle") and t > fz["t0"] + 0.7: mood = "shock"
    bruno(c, s, BX, look=look, pose=pose, mood=mood)
    hb = GY + dog_bob(s, mouth(s, "bruno"))
    worn = hm["talk1"] - 0.6 <= t < B_(s, "scan")["t0"] + 0.4
    if worn:
        k = back(prog(t, hm["talk1"] - 0.6, hm["talk1"] - 0.2))
        c.save(); c.translate(BX, hb); c.scale(max(1e-3, k), max(1e-3, k)); c.translate(-BX, -hb)
        on = ease(prog(t, fz["t0"], fz["t0"] + 0.3)); broken = t >= fz["t0"] + 0.6
        helmet(c, BX, hb, T, on, broken); c.restore()
        if fz["t0"] + 0.6 <= t < fz["t0"] + 1.0:
            burst(c, BX, hb - 380, t, fz["t0"] + 0.6, fz["t0"] + 0.75, 51, rate=60, col=(1, 0.9, 0.3), life=0.5, r=(4, 8), vy=(300, 600))
        if t >= fz["t0"] + 0.9:
            dust(c, BX, hb - 330, t, fz["t0"] + 0.9, fz["t0"] + 2.6, 61, rate=8, col=(0.55, 0.55, 0.6))
    if during(s, "jobs"):                                            # little job icons next to Bruno
        el = prog(t, jobs["t0"], jobs["talk1"])
        if 0.17 <= el < 0.33:
            for i in range(3):
                q = ((t * 2) + i / 3) % 1; c.arc(BX - 30 - 60 * q, GY - 190, 6 + 8 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 1 - q); c.fill()
        elif 0.33 <= el < 0.50:
            for i in range(3):
                q = ((t * 1.5) + i / 3) % 1; c.arc(BX + 130, GY - 250, 30 + 60 * q, -0.6, 0.6); c.set_source_rgba(*INK, 1 - q); c.set_line_width(5); c.stroke()
    kiki(c, s, KX, look=(1, 0))

def brain_overlay(c, s):
    t = s.t; T = s.T
    sc, jobs, en = B_(s, "scan"), B_(s, "jobs"), B_(s, "energy")
    if t < sc["t0"] or t > en["t1"] + 0.3: return
    a = ease(prog(t, sc["t0"] + 0.2, sc["t0"] + 0.6)) * (1 - ease(prog(t, en["t1"] - 0.2, en["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    if t < en["t0"]:
        panel(c, x0, y0, w, h, a, tag="BRAIN SCAN", dark=True)
        if t < jobs["t0"]:
            p = prog(t, sc["t0"] + 1.0, sc["talk1"])
            lit = tuple(clamp(p * 4 - i) * (0.75 + 0.25 * math.sin(T * 4 + i)) for i in range(4))
        else:
            el = prog(t, jobs["t0"], jobs["talk1"])
            order = (0, 1, 2, 3); bands = ((0.0, 0.17), (0.17, 0.33), (0.33, 0.50), (0.50, 0.75))
            lit = [0.15] * 4
            for r_, (b0, b1) in zip(order, bands):
                if b0 <= el < b1: lit[r_] = 1.0
            if el >= 0.75: lit = [0.7 + 0.3 * math.sin(T * 5 + i) for i in range(4)]
            names = ("MOVING", "SMELL", "HEARING", "MEMORY")
            for i, (nm, (b0, b1)) in enumerate(zip(names, bands)):
                if b0 <= el < b1 or el >= 0.75:
                    label(c, nm, x0 + 110 + 147 * i, y0 + 418, 30, a=a, col=(1, 1, 1))
        brain_icon(c, x0 + w / 2, y0 + 195, 0.9, lit=lit, a=a)
    else:
        panel(c, x0, y0, w, h, a, tag="YOUR BRAIN")
        p = ease(prog(t, en["t0"] + 0.6, en["t0"] + 1.6)); p2 = ease(prog(t, en["t0"] + 3.2, en["t0"] + 4.2))
        for i, (nm, frac, pp, col) in enumerate((("BODY WEIGHT", 0.02, p, (0.55, 0.55, 0.62)), ("ENERGY USED", 0.20, p2, (1.0, 0.55, 0.15)))):
            yy = y0 + 110 + 170 * i
            c.select_font_face("Anton"); c.set_font_size(38); c.move_to(x0 + 60, yy); c.set_source_rgba(*INK, a); show(c, nm)
            rrect(c, x0 + 60, yy + 24, 540, 60, 20); c.set_source_rgba(0.90, 0.90, 0.92, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
            ww = max(22, 540 * frac * 2.5 * pp)
            rrect(c, x0 + 60, yy + 24, ww, 60, 20); c.set_source_rgba(*col, a * (1 if pp > 0 else 0)); c.fill()
            if pp > 0:
                c.select_font_face("Anton"); c.set_font_size(52); v = "%d%%" % round(frac * 100); tw = c.text_extents(v).x_advance
                c.move_to(x0 + 600 - tw, yy + 4); c.set_source_rgba(*col if pp else INK, a * pp); show(c, v)

# ---------- 6 cold feet (river)
EDGE = 1120
def w_coldfeet(c, s):
    t = s.t; ce = B_(s, "croc_eyes")
    k = ease(prog(t, ce["t0"], ce["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "backoff")["t1"], B_(s, "backoff")["t1"] + 0.6)))
    camx, zoom = cam_base(s, 150 * k, 1.0 + 0.12 * k)
    return camx, zoom, lambda: _w_coldfeet(c, s)

def _w_coldfeet(c, s):
    t = s.t; T = s.T
    rd, ce, bo, th = B_(s, "ready"), B_(s, "croc_eyes"), B_(s, "backoff"), B_(s, "thermal")
    if t >= ce["t0"]:                                              # crocodile eyes glide up, and stay
        q = prog(t, ce["t0"], ce["t0"] + 1.2)
        C.crocodile(c, lerp(2100, 1430, ease(q)), 760, 0.9, T, rise=0.0, look=(-1, 0.4), blink=((T % 3.9) < 0.12))
    crouch = 0.0
    if during(s, "ready"): crouch = 0.5 + 0.5 * math.sin(T * 6)
    bx = EDGE
    if t >= bo["t0"]: bx = lerp(EDGE, BX - 20, ease(prog(t, bo["t0"], bo["t0"] + 0.6)))
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if t >= ce["t0"] + 0.9 and t < B_(s, "stamp")["t0"] else None)
    look = (0.5, -1) if during(s, "ready") else ((1, 0) if during(s, "croc_eyes") else (-1, 0))
    shiver = 4 * math.sin(T * 45) if (ce["t0"] + 0.9 <= t < B_(s, "thermal_off")["t1"]) else 0
    cold = ease(prog(t, th["t0"] + 0.2, th["t1"] + 0.4)) * (1 - ease(prog(t, B_(s, "stamp")["t0"], B_(s, "stamp")["t0"] + 1.0)))
    bruno(c, s, bx + shiver, look=look, mood=mood, sq=1 - 0.08 * crouch, pose="both_up" if during(s, "backoff") else None)
    if heat_amount(s) > 0:
        if not hasattr(s, "heat"): s.heat = []
        pose = "both_up" if during(s, "backoff") else ("up" if s.cur["who"] == "bruno" and s.cur["mood"] == "excited" else "rest")
        if s.cur["who"] == "bruno" and s.cur["mood"] in ("panic", "shock"): pose = "both_up"
        if s.cur["who"] == "bruno" and s.cur["mood"] == "sad": pose = "rest"
        la, ra = IZ.ARMS.get(pose, IZ.ARMS["rest"]); bob = dog_bob(s, mouth(s, "bruno")); x0_ = bx + shiver
        pts = [(x0_, GY), (x0_ - 92 + la[0], GY - 150 + la[1] + bob), (x0_ + 92 + ra[0], GY - 150 + ra[1] + bob),
               (x0_ - 40, GY - 6 + bob), (x0_ + 40, GY - 6 + bob)]
        s.heat.append((c.get_matrix(), lambda cc, x=x0_: bruno(cc, s, x, look=look, mood=mood, shadow=False,
                                                                  pose="both_up" if during(s, "backoff") else None), pts, cold))
        s.heat.append((c.get_matrix(), lambda cc: IZ.parrot(cc, KX, GY, s=0.95, t=T, mouth=mouth(s, "kiki"), look=(1, 0)),
                       [(KX, GY - 20)], 0.0))
    kiki(c, s, KX, look=(1, 0))

# ---------- 7 eyes bigger than your stomach (meadow picnic)
TOWX = 1420
PILE = ["cake", "sausage", "apple", "sandwich", "bone", "sausage", "apple", "cake", "sandwich", "sausage"]
def w_eyes(c, s):
    t = s.t
    k = ease(prog(t, B_(s, "pile")["t0"], B_(s, "pile")["t0"] + 1.0)) * (1 - ease(prog(t, B_(s, "measure")["t0"], B_(s, "measure")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 120 * k, 1.0 - 0.04 * k)
    return camx, zoom, lambda: _w_eyes(c, s)

def _w_eyes(c, s):
    t = s.t; T = s.T
    pl, mu, fu, sv = B_(s, "pile"), B_(s, "munch"), B_(s, "full"), B_(s, "save")
    ell(c, TOWX, GY - 4, 300, 46); fill_stroke(c, (0.95, 0.35, 0.35), lw=6)     # picnic blanket
    c.save(); ell(c, TOWX, GY - 4, 300, 46); c.clip()
    for i in range(-6, 7):
        c.rectangle(TOWX + i * 50, GY - 60, 24, 120); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()
    eaten = int(2.5 * ease(prog(t, mu["t0"], mu["t1"]))) if t >= mu["t0"] else 0
    if t >= sv["talk1"]: eaten = len(PILE)
    sway = 0.03 * math.sin(T * 2.5)
    for i, kind in enumerate(PILE):
        if i >= len(PILE) - eaten: continue
        p = prog(t, pl["t0"] + 0.3 + 0.26 * i, pl["t0"] + 0.5 + 0.26 * i)
        if p <= 0: continue
        y = GY - 50 - 62 * i; drop_ = (1 - ease(p)) * -300
        c.save(); c.translate(TOWX, GY); c.rotate(sway * i / 4); c.translate(-TOWX, -GY)
        food(c, kind, TOWX + 10 * math.sin(i * 1.7), y + drop_, 1.25); c.restore()
    full = during(s, "full")
    bx = BX + 20
    if during(s, "munch") or full: bx = TOWX - 270
    bruno(c, s, bx, look=(1, 0) if t < fu["t0"] else (-1, 0), mood=("sad" if full and s.cur["who"] != "bruno" else None),
          pose="up" if during(s, "munch") else None, sq=0.92 if full else 1.0)
    if t >= sv["talk1"]:                                         # Bruno packs it all into one bag
        ell(c, bx + 160, GY - 60, 80, 60); fill_stroke(c, (0.85, 0.75, 0.55), lw=6)
    kiki(c, s, KX, look=(1, 0))

def eyes_overlay(c, s):
    t = s.t; T = s.T
    me, sto, msg = B_(s, "measure"), B_(s, "stomach"), B_(s, "message")
    if t < me["t0"] or t > msg["t1"] + 0.3: return
    x0, y0, w, h = 1180, 250, 660, 440
    if t < msg["t0"]:
        a = ease(prog(t, me["t0"] + 0.1, me["t0"] + 0.5)) * (1 - ease(prog(t, msg["t0"] - 0.2, msg["t0"] + 0.1)))
        panel(c, x0, y0, w, h, a, tag="HUMAN SIZES")
        pe = back(prog(t, me["t0"] + 0.3, me["t0"] + 0.8))
        eye_icon(c, x0 + 150, y0 + 200, 32 * pe, a=a)
        c.move_to(x0 + 102, y0 + 260); c.line_to(x0 + 198, y0 + 260); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for xx in (x0 + 102, x0 + 198): c.move_to(xx, y0 + 250); c.line_to(xx, y0 + 270); c.stroke()
        label(c, "2.5 CM", x0 + 150, y0 + 310, 36, a=a * pe)
        label(c, "EYEBALL", x0 + 150, y0 + 380, 34, a=a * pe, col=IZ.TEAL)
        if t >= sto["t0"]:
            ps = back(prog(t, sto["t0"] + 0.2, sto["t0"] + 0.9))
            stomach_icon(c, x0 + 440, y0 + 200, 1.1 * ps, a=a)
            label(c, "1 LITRE +", x0 + 440, y0 + 345, 36, a=a * clamp(ps))
            label(c, "STOMACH", x0 + 440, y0 + 395, 34, a=a * clamp(ps), col=IZ.TEAL)
    else:
        a = ease(prog(t, msg["t0"], msg["t0"] + 0.4)) * (1 - ease(prog(t, msg["t1"] - 0.2, msg["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="THE 'I'M FULL' MESSAGE")
        stomach_icon(c, x0 + 150, y0 + 310, 0.55, a=a)
        brain_icon(c, x0 + 510, y0 + 150, 0.38, a=a)
        c.set_dash([10, 14]); c.move_to(x0 + 200, y0 + 300); c.curve_to(x0 + 330, y0 + 330, x0 + 380, y0 + 200, x0 + 450, y0 + 180)
        c.set_source_rgba(*INK, 0.6 * a); c.set_line_width(5); c.stroke(); c.set_dash([])
        q = prog(t, msg["t0"] + 0.3, msg["t1"] - 0.3)
        sx_ = lerp(x0 + 220, x0 + 430, q); sy_ = lerp(y0 + 315, y0 + 200, q) + 20 * math.sin(math.pi * q)
        snail(c, sx_, sy_, 0.8, T, a=a)
        clock(c, x0 + 560, y0 + 340, 52, 4 * q, a=a)
        label(c, "ABOUT 20 MIN", x0 + 560, y0 + 430, 30, a=a)

# ---------- 8 sleep on it (room)
BALLX, BONEX = 1290, 1430
def w_sleep(c, s):
    t = s.t; n = B_(s, "night")
    k = ease(prog(t, B_(s, "lie_on")["t0"], B_(s, "lie_on")["t1"])) * (1 - ease(prog(t, B_(s, "wake")["t0"], B_(s, "wake")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 240 * k, 1.0 + 0.12 * k)
    return camx, zoom, lambda: _w_sleep(c, s)

def _w_sleep(c, s):
    t = s.t; T = s.T
    de, lo, ni, wk = B_(s, "decide"), B_(s, "lie_on"), B_(s, "night"), B_(s, "wake")
    hrs = 10 + 9 * ease(prog(t, ni["t0"] + 0.3, ni["t1"] - 0.3))
    clock(c, 1560, 470, 56, hrs)
    lamp(c, LX, 1.0 - dark_amount(s) / 0.72 if dark_amount(s) > 0 else 1.0)
    picked = t >= wk["t0"]
    if not picked or True:
        if not (picked and t > wk["t0"] + 0.2): ball(c, BALLX, GY - 4, (0.88, 0.22, 0.22))
        C.bone(c, BONEX, GY - 30, 1.0)
    lying = lo["talk1"] - 0.1 <= t < wk["t0"]
    if lying:
        q = prog(t, lo["talk1"] - 0.1, lo["talk1"] + 0.4)
        c.save(); c.translate(lerp(BX, 1370, ease(q)), GY - 70 - 120 * math.sin(math.pi * min(q, 1))); c.rotate(-math.pi / 2 * ease(q))
        IZ.dog(c, 0, 0, s=1.0, t=T, mouth=0.0, mood="happy", look=(0, 0), pose="rest")
        for ex in (-34, 34):                                       # eyes shut
            c.arc(ex, -250 + 5 * math.sin(T * 2 * math.pi * 0.7 + 1), 28, 0, 2 * math.pi); c.set_source_rgb(*IZ.TAN_HI); c.fill()
            c.arc(ex, -254 + 5 * math.sin(T * 2 * math.pi * 0.7 + 1), 16, 0.2, math.pi - 0.2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()
        if t >= ni["t0"]:
            for i in range(3):                                      # Zzz
                qq = ((t - ni["t0"]) * 0.6 + i / 3) % 1
                label(c, "Z", 1250 + 70 * qq + 20 * i, GY - 300 - 160 * qq, 50 + 30 * qq, a=1 - qq, col=(1, 1, 1) if dark_amount(s) > 0.3 else INK)
                if dark_amount(s) > 0:
                    lit_later(c, s, lambda cc, d, qq=qq, i=i: label(cc, "Z", 1250 + 70 * qq + 20 * i, GY - 300 - 160 * qq, 50 + 30 * qq, a=(1 - qq) * d, col=(1, 1, 0.85)))
    else:
        bx = BX if t < wk["t0"] else (1250 if t < B_(s, "sort")["t0"] else lerp(1250, BX, ease(prog(t, B_(s, "sort")["t0"], B_(s, "sort")["t0"] + 0.8))))
        jump = -120 * math.sin(math.pi * prog(t, wk["t0"], wk["t0"] + 0.5)) if t < wk["t0"] + 0.5 else 0
        look = (1, 0) if not during(s, "decide") else ((1, 0) if int((t - de["t0"]) * 1.4) % 2 else (1, 0.4))
        bruno(c, s, bx, look=look, jump=jump, pose="up" if picked and t < B_(s, "sort")["t0"] else None)
        if picked and t > wk["t0"] + 0.2:
            ball(c, bx + 150, GY - 190 + jump + dog_bob(s, mouth(s, "bruno")), (0.88, 0.22, 0.22), r=40)
        if during(s, "decide"):
            k_ = int((t - de["t0"]) * 1.4) % 2
            arrow(c, bx + 120, GY - 360, (BALLX if k_ else BONEX), GY - 160, a=0.0)
    if during(s, "sort"):                                          # thought bubble: sorting the day
        a = ease(prog(t, B_(s, "sort")["t0"], B_(s, "sort")["t0"] + 0.5))
        for r_, (dx, dy) in ((14, (-40, -340)), (22, (-10, -390))):
            c.arc(BX + 100 + dx, GY + dy, r_, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        ell(c, BX + 160 + 80, GY - 520, 170, 100); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
        q = prog(t, B_(s, "sort")["t0"] + 0.8, B_(s, "sort")["t0"] + 2.2)
        ball(c, BX + 180, GY - 498, (0.88, 0.22, 0.22), r=34)
        C.bone(c, BX + 310, GY - 530, 0.7)
        if q > 0:
            c.save(); c.translate(BX + 180, GY - 600); c.scale(max(1e-3, back(q)), max(1e-3, back(q)))
            c.arc(0, 0, 28, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.62, 0.30, a); c.fill()
            c.move_to(-13, 1); c.line_to(-3, 12); c.line_to(15, -10); c.set_source_rgba(1, 1, 1, a); c.set_line_width(7); c.stroke(); c.restore()
    kiki(c, s, KX, look=(1, 0), mood="sly" if lying else None)
    if dark_amount(s) > 0 and not lying: glow_eyes(c, s, KX, GY, look=(1, 0), sc=0.95, who="kiki")

def sleep_overlay(c, s):
    t = s.t
    g = B_(s, "graph")
    if not (g["t0"] <= t < g["t1"] + 0.3): return
    a = ease(prog(t, g["t0"], g["t0"] + 0.4)) * (1 - ease(prog(t, g["t1"] - 0.2, g["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="FOUND THE SHORTCUT")
    base = y0 + 360
    for i, (nm, v, col, st) in enumerate((("AFTER SLEEP", 0.59, IZ.TEAL, 0.8), ("STAYED AWAKE", 0.23, (0.65, 0.62, 0.70), 1.6))):
        p = ease(prog(t, g["t0"] + st, g["t0"] + st + 0.8))
        bx_ = x0 + 170 + 300 * i; hh = 420 * v * p
        rrect(c, bx_ - 80, base - hh, 160, max(hh, 1), 14); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, nm, bx_, base + 50, 34, a=a)
    c.move_to(x0 + 60, base); c.line_to(x0 + w - 60, base); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    p2 = ease(prog(t, g["t0"] + 2.6, g["t0"] + 3.2))
    label(c, "2X", x0 + 170, base - 420 * 0.59 - 28, 56, a=a * p2, col=IZ.TEAL)

# ---------- 9 broken heart (day)
def w_heart(c, s):
    t = s.t
    k = ease(prog(t, B_(s, "lost")["t0"], B_(s, "lost")["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "plaster")["t1"], B_(s, "plaster")["t1"] + 0.8)))
    f = B_(s, "found"); k2 = ease(prog(t, f["t0"], f["t0"] + 0.5))
    camx, zoom = cam_base(s, 0, 1.0 + 0.14 * max(k, 0.1 * k2))
    return camx, zoom, lambda: _w_heart(c, s)

def _w_heart(c, s):
    t = s.t; T = s.T
    dt, lost, pl, fd = B_(s, "duck_toss"), B_(s, "lost"), B_(s, "plaster"), B_(s, "found")
    bob = dog_bob(s, mouth(s, "bruno"))
    toss0 = dt["talk1"] - 0.2; land = dt["talk1"] + 0.35
    holding = t < toss0 or t >= fd["t0"] + 1.0
    pose = "up" if holding else None
    if during(s, "plaster") or (lost["t0"] <= t < pl["t1"] and s.cur["who"] == "bruno"): pose = "both_up"
    look = (0, -1) if during(s, "found") and t < fd["t0"] + 1.0 else (-1, 0)
    bruno(c, s, BX, look=look, pose=pose)
    sq = 1.0 if not (dt["t0"] + 0.5 <= t < dt["t0"] + 0.9) else 0.6
    if holding:
        duck(c, BX + 160, GY - 196 + bob, 1.0, squeeze=1 - sq if sq < 1 else 0)
    elif t < land:
        q = prog(t, toss0, land)
        duck(c, lerp(BX + 160, BX, q), lerp(GY - 196, GY - 330, q) - 260 * math.sin(math.pi * q) + bob * q, 1.0, rot=q * 6.28)
    elif t < fd["t0"] + 0.6:
        duck(c, BX + 10, GY - 318 + bob, 0.9)                       # sitting on his head the whole time
    else:
        q = prog(t, fd["t0"] + 0.6, fd["t0"] + 1.0)
        duck(c, lerp(BX + 10, BX + 160, q), lerp(GY - 318, GY - 196, q) + bob - 80 * math.sin(math.pi * q), 1.0)
    if pl["talk1"] - 0.5 <= t < fd["t0"] + 1.2:                     # the plaster
        k = back(prog(t, pl["talk1"] - 0.5, pl["talk1"] - 0.2))
        if t > fd["t0"] + 1.0:
            q = prog(t, fd["t0"] + 1.0, fd["t0"] + 1.2); plaster(c, BX - 30 + 200 * q, GY - 120 + bob - 200 * q, 0.7 * k)
        else: plaster(c, BX - 30, GY - 120 + bob, 0.7 * k)
    if t >= fd["t0"] + 1.0:                                         # little hearts float up
        for i in range(5):
            q = ((t - fd["t0"] - 1.0) * 0.6 + i / 5) % 1
            heart(c, BX - 120 + 60 * i + 20 * math.sin(T * 3 + i), GY - 330 - 220 * q, 22, a=(1 - q) * (1 - prog(t, fd["t1"] + 2.0, fd["t1"] + 3.0)))
    kpose = "point" if during(s, "found") and t < fd["t0"] + 1.0 else None
    kiki(c, s, KX, look=(1, -0.6) if kpose else (1, 0), pose=kpose)

def heart_overlay(c, s):
    t = s.t; T = s.T
    sy, oc, rc = B_(s, "syndrome"), B_(s, "octopus"), B_(s, "recover")
    if t < sy["t0"] or t > rc["t1"] + 0.3: return
    a = ease(prog(t, sy["t0"] + 0.2, sy["t0"] + 0.6)) * (1 - ease(prog(t, rc["t1"] - 0.2, rc["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE HEART", tagcol=RED)
    weak = ease(prog(t, sy["t0"] + 1.6, sy["t0"] + 3.0)) * (1 - ease(prog(t, rc["t0"] + 0.3, rc["t0"] + 1.5)))
    beat = 1 + (0.08 * (1 - 0.7 * weak)) * max(0, math.sin(T * 7))
    balloon = ease(prog(t, oc["t0"] + 2.5, oc["t0"] + 3.5)) * (1 - ease(prog(t, rc["t0"] + 0.3, rc["t0"] + 1.5)))
    hx = x0 + (180 if t >= oc["t0"] else w / 2); hy = y0 + 230
    c.save(); c.translate(hx, hy); c.scale(max(1e-3, beat * (1 + 0.15 * balloon)), max(1e-3, beat * (1 + 0.1 * balloon)))
    col = tuple(lerp(a_, b_, 0.45 * weak) for a_, b_ in zip(RED, (0.75, 0.6, 0.62)))
    heart_path(c, 0, 0, 110)
    if balloon > 0:
        c.new_path(); c.move_to(0, -50); c.curve_to(-120, -160, -170, 30, -60, 120); c.curve_to(-20, 150 + 30 * balloon, 60, 150 + 30 * balloon, 80, 100)
        c.curve_to(150, 30, 120, -160, 0, -50); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(7); c.stroke(); c.restore()
    if weak > 0.2 and t < oc["t0"]: label(c, "WEAK FOR A WHILE", hx, y0 + 410, 34, a=a * weak)
    if t >= oc["t0"]:                                              # the octopus trap (takotsubo)
        p = back(prog(t, oc["t0"] + 0.3, oc["t0"] + 0.8))
        c.save(); c.translate(x0 + 480, y0 + 250); c.scale(max(1e-3, p), max(1e-3, p))
        c.move_to(-40, -110); c.line_to(40, -110); c.curve_to(40, -60, 120, -40, 120, 40); c.curve_to(120, 130, -120, 130, -120, 40)
        c.curve_to(-120, -40, -40, -60, -40, -110); c.close_path(); fill_stroke(c, (0.78, 0.45, 0.30), lw=6)
        c.arc(0, -120, 44, math.pi, 2 * math.pi); fill_stroke(c, (0.95, 0.45, 0.55), lw=5)
        C.eye(c, -15, -130, 9, look=(0, 0)); C.eye(c, 15, -130, 9, look=(0, 0))
        for i in range(3):
            c.move_to(-30 + 30 * i, -112); c.curve_to(-40 + 30 * i, -90, -20 + 30 * i, -70, -30 + 30 * i, -60)
            c.set_source_rgb(0.95, 0.45, 0.55); c.set_line_width(10); c.stroke()
        c.restore()
        label(c, "TAKOTSUBO", x0 + 480, y0 + 392, 38, a=a * clamp(p))
        label(c, "octopus trap", x0 + 480, y0 + 424, 26, a=a * clamp(p), font="M")
    if t >= rc["t0"]:
        p = ease(prog(t, rc["t0"] + 0.8, rc["t0"] + 1.4))
        c.save(); c.translate(hx + 120, hy - 120); c.scale(max(1e-3, p), max(1e-3, p))
        c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.62, 0.30, a); c.fill()
        c.move_to(-18, 2); c.line_to(-4, 16); c.line_to(20, -14); c.set_source_rgba(1, 1, 1, a); c.set_line_width(9); c.stroke(); c.restore()

# ---------- outro (room)
def w_outro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    ce, de = B_(s, "carrot_end"), B_(s, "dark_end")
    lamp(c, LX, lamp_on(s))
    hit = de["t0"] + 0.9
    wob = math.sin((t - hit) * 18) * math.exp(-(t - hit) * 3) if t > hit else 0
    plant_pot(c, PX, wob)
    bx, hop = BX, 0
    if t >= de["t0"] + 0.2:
        if t < hit: bx, hop = bruno_walk_x(s, BX, PX - 205, de["t0"] + 0.2, hit)
        else: q = prog(t, hit, hit + 0.35); bx = PX - 205 - 50 * math.sin(math.pi * 0.5 * q); hop = -30 * math.sin(math.pi * q)
    munch = t >= ce["talk1"] - 0.2
    bruno(c, s, bx, look=(1, 0) if t >= de["t0"] else (-1, 0), jump=hop, pose="up" if munch else None,
          mood="shock" if t >= hit else None)
    if munch: carrot(c, bx + 160, GY - 196 + hop + dog_bob(s, mouth(s, "bruno")), 0.9, math.pi + 0.3, bite=0.4)
    glow_eyes(c, s, bx, GY + hop + dog_bob(s, mouth(s, "bruno")), look=(1, 0))
    if t >= hit:
        stars_ring(c, bx - 10, GY - 330, T)
        lit_later(c, s, lambda cc, d, bx=bx: stars_ring(cc, bx - 10, GY - 330, T, a=d))
    kiki(c, s, KX, look=(1, 0), pose="up" if de["t0"] - 0.1 <= t < de["t0"] + 0.5 else None)
    glow_eyes(c, s, KX, GY, look=(1, 0), sc=0.95, who="kiki")

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]

WORLD = {"intro": w_intro, "carrots": w_carrots, "butterflies": w_butterflies, "hair": w_hair, "pig": w_pig, "brain": w_brain,
         "coldfeet": w_coldfeet, "eyes": w_eyes, "sleep": w_sleep, "heart": w_heart, "outro": w_outro}

def body_overlays(c, s):
    k = s.seg["key"]
    if k == "carrots": carrots_overlay(c, s)
    elif k == "butterflies": xray_overlay(c, s)
    elif k == "hair": skin_overlay(c, s)
    elif k == "pig": pig_overlay(c, s)
    elif k == "brain": brain_overlay(c, s)
    elif k == "coldfeet": heat_overlay(c, s)
    elif k == "eyes": eyes_overlay(c, s)
    elif k == "sleep": sleep_overlay(c, s)
    elif k == "heart": heart_overlay(c, s)

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno in the dark room with glowing eyes, crunching a carrot: NIGHT VISION?"""
    T = 1.0
    s = E.make_state(0.6, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 120.0, 1.22
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "room", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    carrot_pile(c, 1250, GY, 6)
    bx = 1180
    bruno(c, s, bx, look=(-1, 0), pose="up", mood="excited")
    carrot(c, bx + 160, GY - 196, 1.0, math.pi + 0.3, bite=0.4)
    eyes_at = [c.user_to_device(bx + sx * 34, GY - 250 + 5 * math.sin(T * 2 * math.pi * 0.7 + 1)) for sx in (-1, 1)]
    rr = c.user_to_device_distance(26, 0)[0]
    c.restore()
    E.paint_layer(c, "room", "front", camx, zoom)
    c.set_source_rgba(0.02, 0.03, 0.10, 0.80); c.paint()
    for x, y in eyes_at:
        g = cairo.RadialGradient(x, y, 0, x, y, rr * 3); g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.7); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0)
        c.set_source(g); c.arc(x, y, rr * 3, 0, 2 * math.pi); c.fill()
        c.arc(x, y, rr, 0, 2 * math.pi); c.set_source_rgb(1, 1, 0.92); c.fill()
        c.arc(x - rr * 0.35, y, rr * 0.42, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    big_text(c, "NIGHT VISION", 600, 300, 170, fill=(1, 0.86, 0.3), sw=20)
    big_text(c, "FROM CARROTS?", 600, 470, 150, fill=(1, 1, 1), sw=18)
    c.save(); c.translate(600, 580); c.rotate(math.radians(-4))
    big_text(c, "9 BODY MYTHS TESTED", 0, 0, 64, fill=(1, 0.55, 0.15), sw=11); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("CARROTS = NIGHT VISION?", "carrot"), ("BUTTERFLIES IN YOUR TUMMY?", "butterfly"), ("SWEAT LIKE A PIG?", "pig"),
             ("ONLY 10% OF YOUR BRAIN?", "brain"), ("COLD FEET?", "cold"), ("A BROKEN HEART?", "heart")]
E.MONTAGE_ART = montage_body
E.TITLE_SUB = "Body sayings put to the test"
E.BOARD_END = "carrot_end"
E.EXTRA_OVERLAYS = body_overlays
E.FRAME_FILTER = body_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "bump", "lights", "flashes", "montage", "title", "card", "guess", "dark", "bonk", "lights2", "eye", "extra",
             "poster", "radar", "stamp", "idiom", "crowd", "nothing", "xray_blood", "xray_nerves", "sing", "swoop", "puffed", "skin",
             "goose", "bigger", "jacks", "mud", "mudcool", "splat", "helmet", "fizzle", "scan", "jobs", "energy", "croc_eyes",
             "thermal", "explain", "pile", "full", "measure", "stomach", "message", "lie_on", "night", "sort", "graph", "plaster",
             "syndrome", "octopus", "recover", "found", "board_fill", "dark_end", "end")
E.TEXTS = dict(
    title="Do Carrots Really Help You See in the Dark? Body Sayings Put to the Test 🥕",
    hook=("Can carrots give you night vision? Do you really only use 10% of your brain? Can a broken heart hurt your real heart? "
          "Kiki and Bruno put nine famous body sayings to the test, and learn what each idiom really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: vitamin A and night blindness, the WWII carrot story (and the debated radar rumour), "
           "fight-or-flight and the gut's own nervous system, goosebumps (arrector pili muscles), why pigs wallow, brain energy use, "
           "cold hands and feet under stress, stomach size and fullness signals, sleep and insight (Wagner et al., Nature 2004), "
           "and broken heart syndrome (takotsubo cardiomyopathy)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #humanbody",
    tags=["idiom zoo", "body myths", "body facts", "idioms", "english idioms", "learn english", "carrots night vision",
          "butterflies in your stomach", "hair stand on end", "sweating like a pig", "10 percent of your brain", "cold feet",
          "eyes bigger than your stomach", "sleep on it", "broken heart syndrome", "is it true", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
