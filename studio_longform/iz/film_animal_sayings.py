# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #1 - "Do Ostriches Really Bury Their Heads? Animal Sayings Put to the Test" (1920x1080, 30 fps).

Kiki (the parrot who knows) and Bruno (the dog who takes every saying literally) put seven famous animal
sayings to the test, one per segment, each in its own cel-shaded Blender set (sets.py) with the cairo cast
(kit/idiomzoo.py + cast.py + the ostrich from look_test_ostriches.py). Every segment: the saying + a
"TRUE or MYTH?" guess-along countdown -> Bruno acts it out literally -> the real animal shows what happens
-> Kiki explains the science -> verdict stamp -> what the idiom means for people. Scoreboard + comment CTA
at the end, then a callback to the cold open.

Facts used (kept conservative):
 1 Ostriches never bury their heads: they nest in a scrape in the ground and lower their heads to turn the
   eggs; they run at up to ~70 km/h.                                                    -> MYTH
 2 Goldfish memory: trained to push a lever for food / to come to a sound; remembered for months. -> MYTH
 3 Crocodile tears: Shaner & Vliet (2007, BioScience) watched 7 captive caimans and alligators eat on land;
   5 of 7 had tears/bubbles in their eyes, probably from hissing and huffing.             -> TRUE
 4 Blind as a bat: no bat species is blind; fruit bats find food mostly by sight + smell;
   many small bats also echolocate.                                                       -> MYTH
 5 Chameleons change colour mainly to signal (rivals, mates) and to control temperature, by tuning the
   spacing of guanine nanocrystals in their skin (Teyssier et al. 2015).                  -> MOSTLY MYTH
 6 Bulls are red-green colour-blind (dichromats); the cape's movement triggers the charge.  -> MYTH
 7 Elephants: recognise the calls of ~100 individuals (McComb et al. 2000); older matriarchs appear to
   remember water sources in droughts decades later (Foley et al. 2008); "never" is too strong. -> MOSTLY TRUE

No voiced grunts or interjections: every line is a real sentence; physical moments are carried by SFX.

Pipeline (all free): Kokoro-82M TTS (Kiki af_bella, Bruno am_fenrir) - pycairo - ffmpeg.
Music: Kevin MacLeod (incompetech.com), CC BY 4.0.

  python film_animal_sayings.py prep               # TTS, timeline, mix, captions, upload text -> $IZ_BUILD
  python film_animal_sayings.py render I N         # frames of chunk I of N -> $IZ_BUILD/part_I.mp4 (video only)
  python film_animal_sayings.py assemble N         # concat parts + mux audio -> $IZ_BUILD/<slug>.mp4 + thumbnail
  python film_animal_sayings.py stills 12.5,40     # PNG stills (needs prep)
"""
import os, sys, math, random, subprocess, pickle, json
import numpy as np, cairo

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get("IZ_RENDER_KIT", os.path.join(HERE, "kit"))
sys.path.insert(0, KIT); sys.path.insert(0, HERE)
import idiomzoo as IZ
from draw import INK, fill_stroke
import cast as C
import look_test_ostriches as LT

SETS = os.environ.get("IZ_SETS", os.path.join(HERE, "sets"))            # sets/<day|room|river|dusk|meadow>/<layer>.png
MODELS = os.environ.get("IZ_MODELS", os.path.join(os.path.dirname(HERE), "models"))
MUSIC_DIR = os.environ.get("IZ_MUSIC_DIR", os.path.join(HERE, "music"))
BUILD = os.environ.get("IZ_BUILD", os.path.join(HERE, "build"))
SLUG = "IdiomZoo_Animal_Sayings_Put_to_the_Test"
PRESET = os.environ.get("IZ_PRESET", "medium")
W, H, FPS, SR = 1920, 1080, 30, 24000
GY = LT.GY
VOICE = {"kiki": ("af_bella", 1.02), "bruno": ("am_fenrir", 1.0)}
KX, BX = 640, 1040

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(p): p = clamp(p); return p * p * (3 - 2 * p)
def prog(t, a, b): return clamp((t - a) / max(b - a, 1e-6))
def lerp(a, b, k): return a + (b - a) * k
back = LT.back

# ================================================================== the script
def K(line, mood="happy", pad=0.25, act=None, **kw): return dict(who="kiki", line=line, mood=mood, pad=pad, act=act, **kw)
def B(line, mood="excited", pad=0.25, act=None, **kw): return dict(who="bruno", line=line, mood=mood, pad=pad, act=act, **kw)
def A(act, dur, **kw): return dict(who=None, line="", mood=None, pad=dur, act=act, **kw)

GUESS = 3.6
SEGMENTS = [
    dict(key="intro", set="day", music="Monkeys_Spinning_Monkeys", chapter="Is it true?", beats=[
        A("open", 0.5),
        B("Don't worry, Kiki! If I can't see the lion, the lion can't see me!", "happy", act="insand", muffled=True, pad=0.3),
        K("Bruno. Everybody can see you.", "sly", pad=0.35),
        A("popout", 0.9),
        B("But that's what ostriches do! Everybody says so!", "panic"),
        K("Everybody says a lot of things. Today, we're putting nine famous animal sayings to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="ostrich", set="day", music="Monkeys_Spinning_Monkeys", n=1, chapter="1. Ostriches bury their heads",
         saying="OSTRICHES BURY THEIR HEADS IN THE SAND", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number one. Ostriches bury their heads in the sand when they're scared. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I just did it, and it's really comfy down there.", "excited"),
        K("Then why is there an ostrich right behind you, with her head up high?", "sly", act="ostrich_in", pad=1.1),
        B("Is she doing it wrong?", "shock", pad=0.3),
        K("She's doing it right. Ostriches never bury their heads. They lay their eggs in a shallow hole in the ground.",
          "wise", act="nest", chip="THE NEST IS A HOLE IN THE GROUND"),
        K("Several times a day, they lower their heads into the nest to turn the eggs with their beaks.", "happy", act="turn", pad=0.5),
        B("So from far away, it looks like her head is in the sand!", "excited", act="far"),
        K("Exactly. And when an ostrich is in danger, it doesn't hide. It runs, at up to seventy kilometres an hour!",
          "happy", act="dash_prep", chip="UP TO 70 KM/H", pad=0.0),
        A("dash", 1.7),
        B("Seventy? That's faster than cars are allowed to drive in town!", "shock", pad=0.2),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("The saying is really about people. To bury your head in the sand means to ignore a problem and hope it goes away.",
          "wise", act="idiom", idiom=("bury your head in the sand", "ignore a problem and hope it goes away")),
        B("Like when I hide from bath time.", "sad", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="goldfish", set="room", music="Quirky_Dog", n=2, chapter="2. Goldfish have a 3-second memory",
         saying="GOLDFISH HAVE A 3-SECOND MEMORY", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number two. Goldfish have a three-second memory. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Hi! I'm Bruno!", "excited", act="hi1", pad=1.0),
        B("Hi! I'm Bruno!", "excited", act="hi2", pad=0.6),
        K("Bruno, what are you doing?", "sly"),
        B("Goldfish forget everything after three seconds. So every time I say hello, I make a brand new friend. Hi! I'm Bruno!",
          "happy", act="hi3", pad=0.2),
        A("eyeroll", 1.1),
        K("Watch this.", "sly", act="bell", pad=0.2),
        A("ring", 2.2),
        B("He came to the bell before the food even landed!", "shock"),
        K("Because he remembers that the bell means dinner. Scientists have trained goldfish to push a lever for food, "
          "and to come when they hear a sound.", "wise", chip="TRAINED TO PUSH A LEVER"),
        K("And they still remembered months later.", "happy", chip="REMEMBERED FOR MONTHS", pad=0.3),
        B("Months? So he remembers me saying hello three times?", "shock", act="embarrassed"),
        A("nod", 1.0),
        K("Every single time. Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if someone says you have a memory like a goldfish, they mean you forget things quickly. Which is a little unfair to goldfish.",
          "sly", act="idiom", idiom=("a memory like a goldfish", "you forget things very quickly")),
        A("out", 0.9),
    ]),
    dict(key="croc", set="river", music="Sneaky_Snitch", n=3, chapter="3. Crocodile tears",
         saying="CROCODILES CRY WHEN THEY EAT", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. Crocodiles cry when they eat. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Crocodiles are way too tough to cry. Watch. Lunch time, Mister Crocodile!", "excited", act="toss", pad=0.1),
        A("eat", 3.0),
        B("He's crying! Is he sad? Was the fish too spicy?", "shock"),
        K("He's not sad at all. Scientists watched alligators and caimans, the crocodile's close cousins, while they ate. "
          "Five out of seven had tears in their eyes.", "wise", chip="5 OUT OF 7 HAD TEARY EYES"),
        K("All that hissing and huffing while they eat probably squeezes their tear glands.", "happy", act="huff"),
        B("So the tears are real, but the sadness is fake!", "excited"),
        K("Exactly. And people noticed long ago. A famous travel book from the thirteen hundreds already said crocodiles weep while they eat. "
          "This one is true!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("That's why crocodile tears means pretending to be sad when you're not.", "wise", act="idiom",
          idiom=("crocodile tears", "pretending to be sad when you're not")),
        A("out", 0.9),
    ]),
    dict(key="bat", set="dusk", music="Investigations", n=4, chapter="4. Blind as a bat",
         saying="BATS ARE BLIND", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. Bats are blind. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Look, I'm a bat now. Bats can't see anything, so neither can I.", "happy", act="blindwalk", pad=0.0),
        A("bump", 1.2),
        K("Bruno, take that off and look up.", "sly", act="lookup", pad=0.2),
        A("eyes", 1.4),
        B("Look at those huge eyes!", "shock"),
        K("Every kind of bat can see. Big fruit bats have large eyes, and they find their fruit mostly by sight and smell.",
          "wise", chip="NO BAT IS BLIND", pad=0.2),
        A("echo_in", 0.8),
        K("Lots of small bats also use echolocation. They make high squeaks, and listen for the echoes, "
          "so they can catch tiny insects in total darkness.", "happy", act="echo", chip="ECHOLOCATION", pad=0.6),
        B("So bats can see, and hear in the dark. That's two superpowers!", "excited"),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when we say someone is as blind as a bat, we mean they can't see well at all. Bats would like a word.",
          "sly", act="idiom", idiom=("as blind as a bat", "not able to see well at all")),
        A("out", 0.9),
    ]),
    dict(key="cat", set="room", music="Wallpaper", n=5, chapter="5. Cats always land on their feet",
         saying="CATS ALWAYS LAND ON THEIR FEET", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Cats always land on their feet. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Nobody always lands on their feet. Watch, I'll try it!", "excited", act="bjump", pad=0.1),
        A("bflop", 1.7),
        B("See? Nobody lands on their feet. Myth!", "happy", act="lying", pad=0.2),
        K("Now watch the expert.", "sly", act="slip", pad=0.3),
        A("fall", 2.8),
        B("She flipped over in mid air!", "shock", pad=0.3),
        K("Cats have a special trick called the righting reflex. As they fall, they twist the front of their body first, "
          "then the back, so their feet end up underneath.", "wise", act="replay", chip="THE RIGHTING REFLEX", pad=0.6),
        K("Kittens start doing it when they're about a month old.", "happy"),
        K("But it isn't magic. Cats can still get hurt in a fall, so always is too strong. Mostly true!", "happy",
          act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("And when a person lands on their feet, it means things turned out fine after a tricky situation.", "wise",
          act="idiom", idiom=("land on your feet", "end up fine after a tricky situation")),
        B("I always land on my face.", "sad", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="chameleon", set="meadow", music="Fluffing_a_Duck", n=6, chapter="6. Chameleons change colour to hide",
         saying="CHAMELEONS CHANGE COLOUR TO BLEND IN", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Chameleons change colour to blend in. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Watch. I'm blending in with the bushes. You can't see me at all.", "happy", act="hide"),
        K("I can see you, Bruno. But look at our friend on the branch.", "sly", act="look"),
        B("Hello, little buddy!", "excited", act="poke", pad=0.1),
        A("flash", 1.8),
        B("He turned bright yellow and red! That's the opposite of hiding!", "shock"),
        K("Exactly. Chameleons mostly change colour to send messages. Bright colours can mean back off, or look at me.",
          "wise", chip="COLOUR SENDS MESSAGES"),
        K("They also turn darker to soak up more sunlight and warm up.", "happy", act="dark", chip="DARKER = WARMER"),
        K("They do it by changing the spacing of tiny crystals in their skin, which changes the colour of the light they reflect.",
          "wise", act="crystals", chip="TINY CRYSTALS IN THE SKIN"),
        B("So their colour is how they talk!", "excited", act="calm"),
        K("Their normal colours already blend in well. But changing colour to hide? Mostly myth!", "happy",
          act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("And when we call a person a chameleon, we mean they change how they act to fit in with whoever they're with.",
          "wise", act="idiom", idiom=("a chameleon", "someone who changes to fit in")),
        A("out", 0.9),
    ]),
    dict(key="bull", set="meadow", music="Life_of_Riley", n=7, chapter="7. Bulls hate red",
         saying="BULLS HATE THE COLOUR RED", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number seven. Bulls hate the colour red. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Everybody knows that. Hey, bull! Look! A red cape! Red, red, red!", "excited", act="cape", pad=0.1),
        A("chew", 1.3),
        B("He doesn't care at all!", "sad"),
        K("Bulls can't even tell red from green. Their eyes don't see red the way ours do.", "wise", chip="BULLS CAN'T SEE RED"),
        B("Then what makes them charge?", "shock", act="dance", pad=0.1),
        A("snort", 1.4),
        B("Now he cares! Now he really cares!", "panic", act="charge", pad=0.6),
        K("It's the movement, not the colour. In tests, bulls charged at moving capes of any colour, and ignored a red one that stayed still.",
          "wise", chip="IT'S THE MOVEMENT"),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when something is like a red rag to a bull, it makes someone really angry. Even though the bull doesn't care about the colour.",
          "sly", act="idiom", idiom=("like a red rag to a bull", "something that makes someone very angry")),
        B("Note to self. Stand very, very still.", "sad", act="dusty", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="dogs", set="meadow", music="Quirky_Dog", n=8, chapter="8. Dogs see in black and white",
         saying="DOGS ONLY SEE IN BLACK AND WHITE", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight is about you, Bruno. Dogs only see in black and white. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("How would I know? I've only ever looked through my own eyes!", "shock"),
        K("Then let's look through them together.", "happy", act="dv_on", pad=0.2),
        A("dv", 1.6),
        K("Dogs do see colours, just fewer of them. Blues and yellows stand out, but reds and greens look a lot alike.",
          "wise", chip="DOGS SEE BLUE AND YELLOW"),
        B("That's why I can never find my red ball in the grass!", "excited", act="redball", pad=0.1),
        A("flicker", 2.4),
        K("Exactly. So if you want a dog to spot a toy, pick a blue one.", "happy", act="blueball", pad=0.6),
        B("So I'm a bit like the bull!", "excited", act="dv_off"),
        K("You both see fewer colours than we do, but not zero. Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So if your dog walks right past a red toy in the grass, now you know why.", "sly", act="after"),
        A("out", 0.9),
    ]),
    dict(key="elephant", set="day", music="Carefree", n=9, chapter="9. Elephants never forget",
         saying="AN ELEPHANT NEVER FORGETS", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. An elephant never forgets. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("I don't know. I buried my bone here last week, and I forgot where. Was it here? Or here? Or maybe here?", "sad", act="dig3", pad=0.3),
        A("ele_in", 2.6),
        A("give", 1.8),
        B("She found it! She saw me bury it last week, and she still remembers?", "excited"),
        K("Elephants have amazing memories. They can recognise the voices of around a hundred other elephants.",
          "wise", chip="ABOUT 100 VOICES RECOGNISED"),
        K("And in a drought, the oldest females seem to remember where to find water, even decades later.",
          "happy", chip="WATER REMEMBERED FOR DECADES"),
        B("So elephants really never forget!", "excited"),
        K("Never is a big word. Elephants forget things too. But their memory is excellent. Mostly true!", "happy",
          act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So if someone has a memory like an elephant, they remember everything.", "wise", act="idiom",
          idiom=("a memory like an elephant", "remembering everything")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's three true, and six myths. How many did you guess right? Tell us in the comments!", "happy", act="cta", pad=0.3),
        B("I got all seven right!", "excited"),
        K("Bruno. You got zero.", "sly", pad=0.3),
        B("Then I'm going back in the sand.", "sad", act="dive_again", pad=0.1),
        A("dive", 1.4),
        A("end", 3.4),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]
VERDICT = {"MYTH": (("MYTH", "BUSTED!"), (0.86, 0.12, 0.16)), "TRUE": (("TRUE!",), (0.10, 0.62, 0.30)),
           "MOSTLY_TRUE": (("MOSTLY", "TRUE"), (0.86, 0.55, 0.05)), "MOSTLY_MYTH": (("MOSTLY", "MYTH"), (0.90, 0.38, 0.08))}
VERDICT_SHORT = {"MYTH": "MYTH", "TRUE": "TRUE", "MOSTLY_TRUE": "MOSTLY TRUE", "MOSTLY_MYTH": "MOSTLY MYTH"}

# ================================================================== audio
def tts_all():
    from kokoro_onnx import Kokoro
    from scipy.signal import butter, lfilter
    k = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
    for seg in SEGMENTS:
        for b in seg["beats"]:
            if not b["who"]:
                b["audio"] = None; continue
            v, sp = VOICE[b["who"]]
            a, sr = k.create(b["line"], voice=v, speed=sp, lang="en-us")
            a = np.asarray(a, np.float32)
            if sr != SR:
                a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False), np.arange(len(a)), a).astype(np.float32)
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1800]
            if b.get("muffled"):                     # talking with his head under the sand: a real line, low-passed
                bb, aa = butter(4, 650 / (SR / 2)); a = lfilter(bb, aa, a).astype(np.float32)
                a = a / (np.abs(a).max() + 1e-9) * 0.62
            else:
                a = a / (np.abs(a).max() + 1e-9) * 0.85
            b["audio"] = a

def build_timeline():
    t = 0.0
    for seg in SEGMENTS:
        seg["t0"] = t; lt = 0.0
        for b in seg["beats"]:
            talk = len(b["audio"]) / SR if b.get("audio") is not None else 0.0
            b["t0"], b["talk1"], b["t1"] = lt, lt + talk, lt + talk + b["pad"]
            lt = b["t1"]
        seg["dur"] = lt; t += lt; seg["t1"] = t
    return t

def envelope(a):
    hop = SR // FPS; n = len(a) // hop + 1
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(a) else 0 for i in range(n)])
    return np.clip(e / (e.max() + 1e-9) * 1.4, 0, 1).astype(np.float32)

def sfx(kind, dur=None):
    from scipy.signal import butter, lfilter
    rng = np.random.default_rng(abs(hash(kind)) % 1000)
    d = dur or {"tick": 0.06, "ding": 0.9, "bell": 1.4, "bump": 0.35, "snort": 0.6, "chomp": 0.35, "splash": 0.9,
                "squeak": 1.0, "sparkle": 0.8, "gallop": 1.8, "swish": 0.4, "gulp": 0.25, "plop": 0.3}.get(kind, 0.6)
    n = int(SR * d); t = np.arange(n) / SR
    def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)
    def lp(x, hi): b, a = butter(2, hi / (SR / 2)); return lfilter(b, a, x)
    if kind in ("scratch", "pop", "whoosh", "stamp", "boing"):
        return LT.synth_sfx(kind, d).astype(np.float32)
    if kind == "tick":
        return (np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 60) * 0.5).astype(np.float32)
    if kind == "ding":
        return ((np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 5) * 0.35).astype(np.float32)
    if kind == "bell":
        out = np.zeros(n)
        for st in (0.0, 0.28, 0.56, 0.84):
            tt = np.clip(t - st, 0, None); on = (t >= st)
            out += on * (np.sin(2 * np.pi * 1760 * tt) + 0.5 * np.sin(2 * np.pi * 2793 * tt) + 0.25 * np.sin(2 * np.pi * 4200 * tt)) * np.exp(-tt * 7) * 0.3
        return out.astype(np.float32)
    if kind == "bump":
        return (np.sin(2 * np.pi * 75 * t) * np.exp(-t * 14) + lp(rng.normal(0, 1, n), 900) * np.exp(-t * 30) * 0.5).astype(np.float32) * 0.9
    if kind == "snort":
        env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
        return (bp(rng.normal(0, 1, n), 250, 1600) * env * 0.7).astype(np.float32)
    if kind == "chomp":
        x = np.zeros(n)
        for st in (0.0, 0.14):
            tt = np.clip(t - st, 0, None); x += (t >= st) * (np.sin(2 * np.pi * 140 * tt) * np.exp(-tt * 25) + bp(rng.normal(0, 1, n), 800, 4000) * np.exp(-tt * 45) * 0.6)
        return (x * 0.8).astype(np.float32)
    if kind == "splash":
        return (lp(rng.normal(0, 1, n), 2600) * np.exp(-t * 4) * 0.6).astype(np.float32)
    if kind == "squeak":      # stylised echolocation calls (real ones are ultrasonic)
        x = np.zeros(n)
        for k_ in range(7):
            st = 0.13 * k_; tt = t - st; m = (tt >= 0) & (tt < 0.04)
            f = 5200 - 2400 * np.clip(tt / 0.04, 0, 1)
            x += m * np.sin(2 * np.pi * np.cumsum(np.where(m, f, 0)) / SR) * 0.18
        return x.astype(np.float32)
    if kind == "sparkle":
        x = np.zeros(n)
        for k_, f in enumerate((1047, 1319, 1568, 2093, 2637)):
            st = 0.08 * k_; tt = np.clip(t - st, 0, None)
            x += (t >= st) * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.22
        return x.astype(np.float32)
    if kind == "gallop":
        x = np.zeros(n)
        for k_ in range(int(d / 0.11)):
            st = 0.11 * k_ + (0.03 if k_ % 2 else 0); tt = np.clip(t - st, 0, None)
            x += (t >= st) * np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 40) * 0.6
        return x.astype(np.float32)
    if kind == "swish":
        env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
        return (bp(rng.normal(0, 1, n), 1500, 6000) * env * 0.35).astype(np.float32)
    if kind in ("gulp", "plop"):
        f = (600 if kind == "gulp" else 900) * np.exp(-t * 9) + 180
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12) * 0.5).astype(np.float32)
    return np.zeros(n, np.float32)

# act -> [(sfx kind, offset from beat start (s), duration or None)]; negative offset = from beat END
CUES = {
    "insand": [("scratch", 0.0, 0.9)], "popout": [("pop", 0.1, 0.3), ("boing", 0.15, 0.5)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)],
    "ostrich_in": [("boing", -0.7, 0.5)], "dash": [("whoosh", 0.0, 0.9)], "stamp": [("stamp", 0.0, 0.6)],
    "hi1": [("pop", 0.0, 0.25)], "hi2": [("pop", 0.0, 0.25)], "eyeroll": [("boing", 0.2, 0.45)],
    "ring": [("bell", 0.0, None), ("plop", 1.0, None), ("gulp", 1.5, None)], "nod": [("pop", 0.3, 0.25)],
    "toss": [("swish", -0.2, None)], "eat": [("splash", 0.2, None), ("chomp", 0.9, None), ("chomp", 1.5, None), ("gulp", 2.2, None)],
    "huff": [("snort", 0.3, 0.7)], "bump": [("bump", 0.15, None), ("boing", 0.25, 0.6)],
    "eyes": [("pop", 0.5, 0.3)], "echo": [("squeak", 0.3, 1.0), ("squeak", 3.5, 1.0), ("chomp", 5.6, 0.3)],
    "hide": [("swish", 0.0, None)], "flash": [("sparkle", 0.1, None)], "dark": [("sparkle", 0.6, 0.6)],
    "cape": [("swish", 1.0, None), ("swish", 2.0, None)], "dance": [("boing", 1.0, 0.5)],
    "snort": [("snort", 0.2, None), ("snort", 0.9, None)], "charge": [("gallop", 0.0, 2.2), ("whoosh", 0.3, 0.8)],
    "dig3": [("scratch", 2.4, 0.7), ("scratch", 3.6, 0.7), ("scratch", 4.8, 0.7)],
    "ele_in": [("scratch", 1.9, 0.6)], "give": [("pop", 0.15, 0.3), ("whoosh", 0.3, 0.5), ("ding", 1.1, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "dive": [("whoosh", 0.0, 0.45), ("pop", 0.45, 0.3), ("scratch", 0.6, 0.8)], "end": [("ding", 0.2, None)],
}

def music_track(name, sec, start=0.0):
    src = None
    for d in (MUSIC_DIR, os.path.join(HERE, "..", "..", "wl_render", "music")):
        p = os.path.join(d, name + ".mp3")
        if os.path.exists(p): src = p; break
    if not src: raise SystemExit("missing music " + name)
    cache = os.path.join(BUILD, "_m_%s.wav" % name)
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), cache], check=True)
    import soundfile as sf
    m, _ = sf.read(cache, dtype="float32")
    need = int(SR * (start + sec)) + 1
    xf = int(SR * 0.05)
    out = m.copy()
    while len(out) < need:                               # loop with a short crossfade at the seam
        nxt = m.copy(); ramp = np.linspace(0, 1, xf, dtype=np.float32)
        out[-xf:] = out[-xf:] * (1 - ramp) + nxt[:xf] * ramp
        out = np.concatenate([out, nxt[xf:]])
    i0 = int(SR * start)
    return out[i0:i0 + int(SR * sec)]

def mix(total):
    import soundfile as sf
    n = int(SR * (total + 0.5))
    voice = np.zeros(n, np.float32); fx = np.zeros(n, np.float32); mus = np.zeros(n, np.float32)
    for seg in SEGMENTS:
        for b in seg["beats"]:
            g0 = seg["t0"] + b["t0"]
            if b.get("audio") is not None:
                i = int(g0 * SR); voice[i:i + len(b["audio"])] += b["audio"][:max(0, n - i)]
            for kind, off, d in CUES.get(b["act"], []):
                s = sfx(kind, d); st = g0 + off if off >= 0 else seg["t0"] + b["t1"] + off
                i = int(st * SR); fx[i:i + len(s)] += s[:max(0, n - i)]
    # music: one track per segment (continuing across consecutive segments that share it), 1 s crossfades
    groups = []
    for seg in SEGMENTS:
        if groups and groups[-1][0] == seg["music"]: groups[-1][2] = seg["t1"]
        else: groups.append([seg["music"], seg["t0"], seg["t1"]])
    XF = 1.0
    for gi, (name, g0, g1) in enumerate(groups):
        a0 = max(0.0, g0 - XF / 2); a1 = min(total + 0.5, g1 + XF / 2)
        m = music_track(name, a1 - a0)
        env = np.ones(len(m), np.float32)
        if gi > 0: env[:int(SR * XF)] = np.linspace(0, 1, int(SR * XF))
        if gi < len(groups) - 1: env[-int(SR * XF):] = np.linspace(1, 0, int(SR * XF))
        i = int(a0 * SR); mus[i:i + len(m)] += (m * env)[:max(0, n - i)]
    act = np.convolve((np.abs(voice) > 0.02).astype(np.float32), np.ones(int(SR * 0.25)) / (SR * 0.25), "same")
    duck = 0.30 - 0.18 * np.clip(act * 3, 0, 1)
    fade = np.clip(np.minimum(np.arange(n) / (SR * 0.8), (n - np.arange(n)) / (SR * 2.0)), 0, 1)
    fx *= min(1.0, 0.6 * np.abs(voice).max() / (np.abs(fx).max() + 1e-9))      # SFX never out-shout the voices
    out = voice + fx + mus * duck * fade
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    raw = os.path.join(BUILD, "_mix_raw.wav"); sf.write(raw, out, SR)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    mj = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
          % (mj["input_i"], mj["input_tp"], mj["input_lra"], mj["input_thresh"], mj["target_offset"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", os.path.join(BUILD, "mix.wav")], check=True)

# ================================================================== captions + upload text
def ts(t, sep=","):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return "%02d:%02d:%02d%s%03d" % (h, m, int(s), sep, int((s - int(s)) * 1000))

TEXTS = dict(
    title="Do Ostriches Really Bury Their Heads? Animal Sayings Put to the Test 🐦",
    hook=("Do ostriches really bury their heads in the sand? Do goldfish forget everything in three seconds? "
          "Kiki and Bruno put nine famous animal sayings to the test, and learn what each idiom really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: crocodile tears (Shaner & Vliet 2007), chameleon skin crystals (Teyssier et al. 2015), "
           "elephant memory (McComb et al. 2000; Foley et al. 2008), the cat righting reflex and dog colour vision (dichromacy)."),
    hashtags="#IdiomZoo #animals #idioms #learnenglish #mythbusting #funfacts",
    tags=["idiom zoo", "animal myths", "animal facts", "idioms", "english idioms", "learn english",
          "ostrich bury head in sand", "goldfish memory", "crocodile tears", "blind as a bat",
          "chameleon colour change", "bulls hate red", "cats land on their feet", "dog colour vision", "elephants never forget", "is it true", "myth busting"])

def write_texts(total):
    srt, i = [], 1
    for seg in SEGMENTS:
        for b in seg["beats"]:
            if b["who"]:
                a, z = seg["t0"] + b["t0"], seg["t0"] + b["talk1"]
                srt.append("%d\n%s --> %s\n%s\n" % (i, ts(a), ts(z), b["line"])); i += 1
    open(os.path.join(BUILD, SLUG + ".en.srt"), "w").write("\n".join(srt))
    ch = []
    for seg in SEGMENTS:
        m, s = divmod(int(seg["t0"] + (0.6 if seg["t0"] > 0 else 0)), 60)
        ch.append("%d:%02d %s" % (m, s, seg["chapter"]))
    credits = sorted({seg["music"].replace("_", " ") for seg in SEGMENTS})
    desc = (TEXTS["hook"] + "\n\n" + "\n".join(ch) + "\n\n" + TEXTS["facts"] + "\n\n"
            "Music by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 "
            "(https://creativecommons.org/licenses/by/4.0/): " + ", ".join(credits) + ".\n\n" + TEXTS["hashtags"])
    up = {"title": TEXTS["title"], "description": desc, "chapters": ch, "tags": TEXTS["tags"],
          "made_for_kids": False, "duration_s": round(total, 2)}
    json.dump(up, open(os.path.join(BUILD, SLUG + "_upload.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(BUILD, SLUG + "_upload.txt"), "w").write(up["title"] + "\n\n" + desc + "\n\nTags: " + ", ".join(up["tags"]) + "\n")

def prep():
    os.makedirs(BUILD, exist_ok=True)
    tts_all()
    total = build_timeline()
    mix(total)
    env = {}
    for si, seg in enumerate(SEGMENTS):
        for bi, b in enumerate(seg["beats"]):
            if b.get("audio") is not None: env[(si, bi)] = envelope(b["audio"])
    slim = [dict({k: v for k, v in seg.items() if k != "beats"},
                 beats=[{k: v for k, v in b.items() if k != "audio"} for b in seg["beats"]]) for seg in SEGMENTS]
    pickle.dump(dict(segments=slim, env=env, total=total), open(os.path.join(BUILD, "timeline.pkl"), "wb"))
    write_texts(total)
    print("duration %.1f s (%.2f min)" % (total, total / 60), flush=True)
    for seg in SEGMENTS:
        print("  %-10s %6.1f - %6.1f  (%5.1f s)" % (seg["key"], seg["t0"], seg["t1"], seg["dur"]))

def load_timeline():
    d = pickle.load(open(os.path.join(BUILD, "timeline.pkl"), "rb"))
    TIMING = ("t0", "t1", "dur", "talk1")             # timings come from prep; staging keys (set, chip, board...) from the code
    for seg, s2 in zip(SEGMENTS, d["segments"]):
        seg.update({k: v for k, v in s2.items() if k != "beats" and (k in TIMING or k not in seg)})
        for b, b2 in zip(seg["beats"], s2["beats"]): b.update({k: v for k, v in b2.items() if k in TIMING or k not in b})
    return d["env"], d["total"]

# ================================================================== layers (pre-scaled once per set)
_SURF = {}
def plate(setname, layer):
    key = (setname, layer)
    if key not in _SURF:
        src = cairo.ImageSurface.create_from_png(os.path.join(SETS, setname, layer + ".png"))
        if layer == "front" and setname != "room":      # keep only the big framing rock at the left
            cc = cairo.Context(src); cc.set_operator(cairo.OPERATOR_CLEAR); cc.rectangle(1900, 0, 4000, 2000); cc.fill()
        dst = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2880, 1080); cc = cairo.Context(dst)
        cc.scale(2880 / src.get_width(), 1080 / src.get_height()); cc.set_source_surface(src, 0, 0)
        cc.get_source().set_filter(cairo.FILTER_GOOD); cc.paint()
        _SURF[key] = dst
    return _SURF[key]
PAR = {"sky": 0.08, "far": 0.25, "mid": 0.55, "ground": 1.0, "front": 1.45}

def paint_layer(c, setname, layer, camx, zoom):
    par = PAR[layer]; z = 1 + (zoom - 1) * (0.35 + 0.65 * min(par, 1.2))
    c.save(); c.translate(W / 2, GY); c.scale(z, z); c.translate(-W / 2, -GY)
    c.translate(-camx * par - (2880 - W) / 2, 0)
    c.set_source_surface(plate(setname, layer), 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()

def char_xform(c, camx, zoom):
    c.translate(W / 2, GY); c.scale(zoom, zoom); c.translate(-W / 2, -GY); c.translate(-camx, 0)

# ================================================================== per-frame state
class S:
    pass

def make_state(T, env):
    s = S(); s.T = T; s.f = int(round(T * FPS))
    seg = next((sg for sg in SEGMENTS if sg["t0"] <= T < sg["t1"]), SEGMENTS[-1])
    s.seg = seg; s.t = T - seg["t0"]
    s.cur = next((b for b in seg["beats"] if b["t0"] <= s.t < b["t1"]), seg["beats"][-1])
    s.si = SEGMENTS.index(seg); s.bi = seg["beats"].index(s.cur)
    s.env = env
    return s

def B_(s, act):
    return next(b for b in s.seg["beats"] if b["act"] == act)
def P_(s, act, a=0.0, b=None, from_end=False):
    bt = B_(s, act); t0 = bt["t0"] + a; t1 = bt["t0"] + b if b is not None else bt["t1"]
    return prog(s.t, t0, t1)
def after(s, act): return s.t >= B_(s, act)["t0"]
def during(s, act): bt = B_(s, act); return bt["t0"] <= s.t < bt["t1"]

def mouth(s, who):
    if s.cur["who"] != who or s.t > s.cur["talk1"]: return 0.0
    e = s.env.get((s.si, s.bi))
    if e is None: return 0.0
    i = int((s.t - s.cur["t0"]) * FPS)
    return float(e[i]) if i < len(e) else 0.0

def dog_bob(s, m=0.0): return 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * m

def kiki(c, s, x, y=GY, sc=0.95, look=(1, 0), pose=None, mood=None, flip=False, jump=0.0):
    talking = s.cur["who"] == "kiki"
    if mood is None: mood = s.cur["mood"] if talking else "happy"
    if pose is None:
        if talking: pose = "chin" if mood in ("sly", "wise") and s.bi % 2 == 0 else ("point" if s.bi % 3 else "present")
        else: pose = "rest"
    LT.shadow(c, x, GY + 2, 105 * sc / 0.95 * (1 - 0.3 * min(1, abs(jump) / 300)), 16)
    IZ.parrot(c, x, y + jump, s=sc, t=s.T, mouth=mouth(s, "kiki"), mood=mood, look=look, pose=pose, flip=flip)

def bruno(c, s, x, y=GY, sc=1.0, look=(-1, 0), pose=None, mood=None, flip=False, jump=0.0, rot=0.0, sq=1.0, shadow=True):
    talking = s.cur["who"] == "bruno"
    if mood is None: mood = s.cur["mood"] if talking else "happy"
    if pose is None:
        if talking:
            if mood == "excited": pose = "up" if (s.f // 12) % 2 else "both_up"
            elif mood in ("panic", "shock"): pose = "both_up"
            elif mood == "sad": pose = "rest"
            else: pose = "present"
        else: pose = "rest"
    if shadow: LT.shadow(c, x, GY + 2, 120 * (1 - 0.3 * min(1, abs(jump) / 300)), 18)
    c.save(); c.translate(x, y + jump); c.rotate(rot); c.scale(1 / sq, sq)
    IZ.dog(c, 0, 0, s=sc, t=s.T, mouth=mouth(s, "bruno"), mood=mood, look=look, pose=pose, flip=flip)
    c.restore()

def bruno_in_sand(c, s, x, dp, kick_t):
    """Head-first in the sand, rump and kicking legs up (dp 0..1 = dive progress)."""
    dp = ease(dp)
    c.save(); c.rectangle(-4000, -4000, 9000, 4000 + GY + 6); c.clip()
    c.translate(x, GY - 130 * dp - 220 * math.sin(math.pi * dp)); c.rotate(math.pi * dp + 0.10 * math.sin(kick_t * 14) * dp)
    for sgn in (-1, 1):
        k = math.sin(kick_t * 13 + (0 if sgn < 0 else math.pi)) * dp
        c.set_line_cap(1); c.move_to(sgn * 40, -30); c.line_to(sgn * (46 + 14 * k), 78 + 10 * k)
        c.set_source_rgb(*INK); c.set_line_width(42); c.stroke_preserve(); c.set_source_rgb(*IZ.TAN); c.set_line_width(30); c.stroke()
        c.save(); c.translate(sgn * (46 + 14 * k), 92 + 10 * k); c.scale(30, 17); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        fill_stroke(c, IZ.TAN_HI, lw=4)
    IZ.dog(c, 0, 0, s=1.0, t=s.T, mouth=0.0, mood="happy", look=(0, 0), pose="both_up")
    c.restore()
    LT.mound(c, x, 120, front=True)

def sand_on_head(c, x, y):
    c.save(); c.translate(x - 10, y - 322); c.scale(1.5, 0.75); c.arc(0, 0, 34, math.pi, 2 * math.pi); c.restore()
    fill_stroke(c, (0.93, 0.72, 0.42), lw=4)
    for gx, gy in ((-60, -300), (40, -296), (-30, -270), (70, -262)):
        c.arc(x + gx, y + gy, 6, 0, 2 * math.pi); c.set_source_rgb(0.93, 0.72, 0.42); c.fill()

def burst(c, x, y, t, t0, t1, seed, rate=24, col=(0.90, 0.66, 0.36), dirx=0, life=1.4, r=(6, 13), vy=(380, 720), vx=(200, 520)):
    """Stateless particle spray (sand, dust, water): emitted at `rate`/s between t0 and t1."""
    if t < t0: return
    for i in range(int((min(t, t1) - t0) * rate) + 1):
        te = t0 + i / rate; dt = t - te
        if dt < 0 or dt > life or te > t1: continue
        R = random.Random(seed * 7919 + i)
        sx = dirx if dirx else R.choice((-1, 1))
        px = x + R.uniform(-20, 20) + sx * R.uniform(*vx) * dt; py = y + (-R.uniform(*vy)) * dt + 750 * dt * dt
        if py > y + 30: continue
        c.arc(px, py, R.uniform(*r), 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()

def dust(c, x, y, t, t0, t1, seed, rate=14, col=(0.92, 0.85, 0.70)):
    if t < t0: return
    for i in range(int((min(t, t1) - t0) * rate) + 1):
        te = t0 + i / rate; dt = t - te
        if dt < 0 or dt > 0.9 or te > t1: continue
        R = random.Random(seed * 131 + i); q = dt / 0.9
        c.arc(x + R.uniform(-60, 60) - 60 * q, y - 20 - 60 * q * R.uniform(0.5, 1.2), 20 + 50 * q, 0, 2 * math.pi)
        c.set_source_rgba(*col, 0.75 * (1 - q)); c.fill()

def stars_ring(c, x, y, t, a=1.0):
    for i in range(4):
        ang = t * 5 + i * math.pi / 2; px, py = x + 90 * math.cos(ang), y + 26 * math.sin(ang)
        c.save(); c.translate(px, py); c.rotate(t * 4)
        c.move_to(0, -18)
        for k in range(1, 10):
            rr = 18 if k % 2 == 0 else 8; aa = -math.pi / 2 + k * math.pi / 5
            c.line_to(rr * math.cos(aa), rr * math.sin(aa))
        c.close_path(); c.restore(); c.set_source_rgba(1, 0.85, 0.2, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def tree(c, x, ytop, x0, x1, s=1.0):
    """A tree trunk from the ground up to a horizontal branch at ytop (x0..x1), with a leafy crown."""
    for (cx, cy, r) in ((x - 40, ytop - 120, 150), (x + 140, ytop - 140, 130), (x + 300, ytop - 100, 120), (x - 200, ytop - 80, 110)):
        c.arc(cx, cy, r, 0, 2 * math.pi); fill_stroke(c, (0.33, 0.55, 0.32) if True else None, lw=7)
    C.limb(c, [(x, GY + 4), (x - 6, ytop + 40), (x, ytop)], (0.48, 0.32, 0.20), 56)
    C.branch(c, x0, x1, ytop, 1.0)

def leaf(c, x, y, sc=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.move_to(0, 120); c.curve_to(-150, 40, -130, -130, 0, -170); c.curve_to(130, -130, 150, 40, 0, 120); c.close_path()
    fill_stroke(c, (0.36, 0.70, 0.34), lw=7)
    c.move_to(0, 120); c.line_to(0, -150); c.set_source_rgba(*INK, 0.6); c.set_line_width(5); c.stroke()
    for k in range(4):
        yy = 60 - k * 50; c.move_to(0, yy); c.line_to(-70 + k * 8, yy - 40); c.move_to(0, yy); c.line_to(70 - k * 8, yy - 40); c.stroke()
    c.restore()

def hand_bell(c, x, y, ring):
    c.save(); c.translate(x, y); c.rotate(0.5 * math.sin(ring * 22) * (1 - ring) if 0 < ring < 1 else 0)
    C.limb(c, [(0, 0), (0, -50)], (0.55, 0.36, 0.22), 12)
    c.move_to(-38, 70); c.curve_to(-38, 0, 38, 0, 38, 70); c.close_path(); fill_stroke(c, (1.0, 0.80, 0.25), lw=6)
    c.arc(0, 76, 9, 0, 2 * math.pi); fill_stroke(c, (0.9, 0.6, 0.2), lw=4)
    c.restore()

# ================================================================== segment direction (camera + world)
def cam_base(s, camx=0.0, zoom=1.0):
    # punch in on surprise / panic lines, breathe on held shots
    b = s.cur
    if b["who"] == "bruno" and b["mood"] in ("shock", "panic"):
        k = ease(prog(s.t, b["t0"], b["t0"] + 0.25)) * (1 - ease(prog(s.t, b["t1"] - 0.3, b["t1"] + 0.2)))
        zoom += 0.07 * k
    camx += 8 * math.sin(s.T * 0.7)
    return camx, zoom

# ---------- intro (cold open)
MONTAGE = [("BULLS HATE RED?", "bull"), ("CROCODILE TEARS?", "croc"), ("3-SECOND MEMORY?", "goldfish"),
           ("BLIND AS A BAT?", "bat"), ("CHAMELEON CAMOUFLAGE?", "chameleon"), ("ELEPHANTS NEVER FORGET?", "elephant")]

def w_intro(c, s):
    t = s.t; pop = B_(s, "popout")
    camx = 120 * (1 - ease(prog(t, 0, 2.0)))
    zoom = 1.12 - 0.12 * ease(prog(t, 0, 2.5))
    zoom += 0.10 * ease(prog(t, pop["t0"], pop["t0"] + 0.25)) * (1 - ease(prog(t, pop["t1"] + 1.2, pop["t1"] + 1.8)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; pop = B_(s, "popout")
    LT.hole(c, BX, 95)
    LT.mound(c, BX + 170, 70, front=False)
    if t < pop["t0"]:
        bruno_in_sand(c, s, BX, 1.0, s.T)
        burst(c, BX, GY - 6, t, 0.0, 1.2, 11, rate=18, dirx=1)
    else:
        pp = prog(t, pop["t0"], pop["t0"] + 0.5)
        jump = -260 * math.sin(math.pi * pp) if pp < 1 else 0
        sq = 1 + 0.15 * math.sin(math.pi * 2 * pp) if pp < 1 else 1.0
        mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if t < pop["t1"] + 0.6 else "happy")
        look = (-1, 0)
        bruno(c, s, BX, jump=jump, sq=sq, mood=mood, look=look)
        sand_on_head(c, BX, GY + jump + dog_bob(s, mouth(s, "bruno")))
    kmood = s.cur["mood"] if s.cur["who"] == "kiki" else ("sly" if t < pop["t0"] else "happy")
    kiki(c, s, KX, look=(1, 0.3), mood=kmood, pose="chin" if s.cur["who"] == "kiki" and s.cur["mood"] == "sly" else None)

def montage_overlay(c, s):
    bt = B_(s, "montage")
    if not (bt["t0"] <= s.t < bt["t1"]): return
    i = min(len(MONTAGE) - 1, int((s.t - bt["t0"]) / 0.73)); lt = s.t - bt["t0"] - i * 0.73
    label, who = MONTAGE[i]
    cols = [(0.98, 0.42, 0.36), (0.30, 0.70, 0.55), (0.98, 0.70, 0.25), (0.45, 0.40, 0.75), (0.40, 0.75, 0.40), (0.55, 0.65, 0.90)]
    col = cols[i % len(cols)]; dark = tuple(v * 0.75 for v in col)
    c.set_source_rgb(*col); c.paint()
    c.save(); c.translate(W / 2, H * 0.58); c.rotate(s.T * 0.4)
    for k in range(16):
        a0 = k * 2 * math.pi / 16
        c.move_to(0, 0); c.arc(0, 0, 1600, a0, a0 + math.pi / 16); c.close_path()
        c.set_source_rgba(*dark, 0.55 if k % 2 == 0 else 0); c.fill()
    c.restore()
    k = back(prog(lt, 0, 0.25)); T = s.T
    c.save(); c.translate(W / 2, 0); c.scale(k, k); c.translate(-W / 2, 0)
    MONTAGE_ART(c, who, T)
    c.restore()
    big_text(c, label, W / 2, 190, 104, a=clamp(lt * 8), fill=(1, 1, 1))

def montage_animals(c, who, T):
    y0 = 880
    if who == "bull": C.bull(c, W / 2 + 60, y0, 1.0, T, head_down=0.6, angry=1.0, snort=(T * 1.5) % 1); C.cape(c, W / 2 - 520, y0 - 330, 0.9, T, wave=1)
    elif who == "croc":
        C.crocodile(c, W / 2 + 150, 700, 1.2, T, rise=1.0, mouth=0.25, tears=1.0, chew=1.0)
        c.rectangle(0, 704, W, 400); c.set_source_rgba(0.45, 0.75, 0.90, 1); c.fill()
    elif who == "goldfish":
        C.bowl(c, W / 2, 900, 1.3, T); C.goldfish(c, W / 2, 900 - 260, 1.3, T, look=(-1, 0), happy=1); C.bowl(c, W / 2, 900, 1.3, T, front=True)
    elif who == "bat": C.fruit_bat(c, W / 2, 560, 1.5, T, mode="fly", flap=T * 9)
    elif who == "chameleon": C.branch(c, W / 2 - 500, W / 2 + 500, 720, 1.4); C.chameleon(c, W / 2 + 60, 720, 1.6, T, roll=T * 3)
    else: C.elephant(c, W / 2 + 230, y0, 1.0, T, trunk=-1.0, smile=1, ear=1)

def title_overlay(c, s):
    bt = B_(s, "title")
    if s.t < bt["t0"]: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.4))
    c.set_source_rgba(*INK, 0.45 * a); c.paint()
    k = back(prog(s.t, bt["t0"], bt["t0"] + 0.45))
    c.save(); c.translate(W / 2, 300); c.scale(k, k); c.translate(-W / 2, -300)
    big_text(c, TITLE_TEXT, W / 2, 330, 190, a=a, fill=(1, 0.86, 0.3), sw=18)
    c.restore()
    sub_text(c, TITLE_SUB, W / 2, 430, 58, a=ease(prog(s.t, bt["t0"] + 0.3, bt["t0"] + 0.7)))

# ---------- 1 ostrich (day set)
NX = 1760
def w_ostrich(c, s):
    t = s.t; nest = B_(s, "nest"); dash = B_(s, "dash")
    camx = 0.0; zoom = 1.0
    camx += 170 * ease(prog(t, nest["t0"], nest["t0"] + 1.4)) * (1 - ease(prog(t, dash["t0"] - 0.6, dash["t0"] + 0.3)))
    zoom += 0.06 * ease(P_(s, "far")) * (1 - ease(P_(s, "dash_prep", 0, 1.0)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_ostrich(c, s)

def _w_ostrich(c, s):
    t = s.t
    oin, nest, turn, far, prep, dash = (B_(s, a) for a in ("ostrich_in", "nest", "turn", "far", "dash_prep", "dash"))
    LT.nest(c, NX)
    LT.hole(c, BX + 40, 95 * (1 - ease(prog(t, 0, 1.0))))
    o_in = prog(t, oin["t0"], oin["t1"] - 0.5)
    OX = 1420
    ox = 2600 - (2600 - OX) * ease(o_in) if t < nest["t0"] + 0.6 else OX + (NX - 300 - OX) * ease(prog(t, nest["t0"] + 0.6, nest["t0"] + 2.4))
    walking = (oin["t0"] <= t < oin["t1"] - 0.5) or (nest["t0"] + 0.6 <= t < nest["t0"] + 2.4)
    neck = ease(prog(t, turn["t0"] + 0.2, turn["t0"] + 1.1)) * (1 - ease(prog(t, prep["t0"] + 1.0, prep["t0"] + 1.6)))
    dp = prog(t, dash["t0"], dash["t1"])
    if dp > 0: ox += 3200 * dp ** 1.6
    if t >= oin["t0"] and ox < 3300:
        LT.shadow(c, ox, GY + 4, 170, 22)
        look_o = (-1, 0.6) if t < nest["t0"] + 0.6 else (1, 0.5)
        LT.ostrich(c, ox, s=0.9, t=s.T, walk=(s.T * (16 if dp > 0 else 7)) if (walking or dp > 0) else 0.0, run=dp > 0,
                   neck_down=neck, look=look_o, blink=((s.T * 1.0) % 3.3) < 0.12, flip=t < nest["t0"] + 0.6)
        if dp > 0: LT.speed_lines(c, ox - 640, GY - 360, clamp(1 - dp * 0.6))
    LT.rim(c, NX)
    if dp > 0: dust(c, ox - 200, GY, t, dash["t0"], dash["t0"] + 0.9, 5)
    # Bruno: looks at the ostrich once she's in, points at the nest
    look_b = (1, 0) if (t >= oin["t0"] + 0.6) else (-1, 0)
    pose_b = "point" if (far["t0"] <= t < far["t1"]) else None
    mood_b = "shock" if (dash["t0"] <= t < dash["t1"] + 0.4) else None
    bruno(c, s, BX, look=look_b, pose=pose_b, mood=mood_b if s.cur["who"] != "bruno" else None)
    kiki(c, s, KX, look=(1, 0))

# ---------- 2 goldfish (room set)
TBX = 1400
def w_goldfish(c, s):
    t = s.t; ring = B_(s, "ring")
    camx = 60 * ease(prog(t, B_(s, "hi1")["t0"] - 0.6, B_(s, "hi1")["t0"])) * (1 - ease(P_(s, "bell", 0, 0.6)))
    zoom = 1.0 + 0.10 * ease(prog(t, B_(s, "hi1")["t0"] - 0.6, B_(s, "hi1")["t0"])) * (1 - ease(P_(s, "bell", 0, 0.6)))
    zoom += 0.08 * ease(prog(t, ring["t0"] + 0.6, ring["t0"] + 1.0)) * (1 - ease(prog(t, ring["t1"], ring["t1"] + 0.5)))
    camx += 120 * ease(prog(t, ring["t0"] + 0.6, ring["t0"] + 1.0)) * (1 - ease(prog(t, ring["t1"], ring["t1"] + 0.5)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_goldfish(c, s)

def _w_goldfish(c, s):
    t = s.t; T = s.T
    hi1, hi2, hi3, roll, bell, ring, emb, nod = (B_(s, a) for a in ("hi1", "hi2", "hi3", "eyeroll", "bell", "ring", "embarrassed", "nod"))
    top = C.side_table(c, TBX, GY, 1.0)
    bsc = 0.85; R = 190 * bsc; cy = top - R * 0.95
    C.bowl(c, TBX, top, bsc, T)
    # fish: lazy laps; faces Bruno when he says hi; rolls eyes; darts up for food at the bell
    lap = math.sin(T * 0.9)
    fx = TBX + 55 * lap; fy = cy + 18 + 10 * math.sin(T * 1.7)
    flip = math.cos(T * 0.9) < 0
    look = (1, 0)
    at_bruno = (hi1["t0"] <= t < roll["t1"]) or (emb["t0"] <= t < nod["t1"])
    if at_bruno:
        fx, fy, flip = TBX - 30, cy + 10, True; look = (1, 0)
    if roll["t0"] <= t < roll["t1"]: look = (math.cos(T * 9), -abs(math.sin(T * 9)))
    rp = prog(t, ring["t0"] + 0.3, ring["t0"] + 0.9)
    if ring["t0"] + 0.3 <= t < ring["t1"] + 1.4:
        k = ease(rp) * (1 - ease(prog(t, ring["t1"] + 0.6, ring["t1"] + 1.4)))
        fx = lerp(fx, TBX, k); fy = lerp(fy, cy - R * 0.38, k); flip = False; look = (0.3, -1)
    gm = 1.0 if (ring["t0"] + 1.3 <= t < ring["t0"] + 2.1) and (s.f // 5) % 2 else 0.0
    nodk = math.sin(math.pi * 4 * prog(t, nod["t0"], nod["t1"])) * 12 if nod["t0"] <= t < nod["t1"] else 0
    C.goldfish(c, fx, fy + nodk, 0.7, T, flip=flip, look=look, happy=1.0 if not (roll["t0"] <= t < roll["t1"]) else 0.0, mouth=gm)
    if ring["t0"] + 0.9 <= t < ring["t0"] + 1.8:
        C.food_flakes(c, TBX, cy - R * 0.95, prog(t, ring["t0"] + 0.9, ring["t0"] + 1.8) * 0.6)
    C.bowl(c, TBX, top, bsc, T, front=True)
    if roll["t0"] <= t < roll["t1"]:           # a little "..." above the bowl
        for i in range(3):
            a = clamp((t - roll["t0"]) * 4 - i * 0.6)
            c.arc(TBX - 40 + i * 40, cy - R - 40, 10, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    # Bruno walks up to the bowl to say hi, then back
    near = ease(prog(t, hi1["t0"] - 0.6, hi1["t0"])) * (1 - ease(P_(s, "bell", 0, 0.6)))
    bx = lerp(BX, TBX - 270, near)
    hop = 0.0
    for hb in (hi1, hi2):
        if hb["t0"] <= t < hb["t0"] + 0.45: hop = -70 * math.sin(math.pi * prog(t, hb["t0"], hb["t0"] + 0.45))
    pose = "wave" if (s.cur in (hi1, hi2) or (s.cur is hi3 and t > hi3["talk1"] - 1.0)) else None
    mood = "panic" if (emb["t0"] <= t < nod["t1"]) and s.cur["who"] != "bruno" else None
    bruno(c, s, bx, look=(1, 0) if near > 0.3 else (-1, 0), pose=pose, jump=hop, mood=mood)
    if emb["t0"] + 0.4 <= t < nod["t1"] + 0.6:      # blush
        for sgn in (-1, 1):
            c.save(); c.translate(bx + sgn * 62, GY - 200 + dog_bob(s)); c.scale(26, 12); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(1.0, 0.45, 0.45, 0.6); c.fill()
    # Kiki with a hand bell
    ringing = prog(t, ring["t0"], ring["t0"] + 1.3)
    kpose = "up" if (bell["t0"] <= t < ring["t1"]) else None
    kiki(c, s, 560, look=(1, 0), pose=kpose)
    if bell["t0"] <= t < ring["t1"] + 0.3:
        hand_bell(c, 560 + 150 * 0.95, GY - 214 + 5 * math.sin(T * 2 * math.pi * 0.8), ringing if t >= ring["t0"] else 0)
        if ring["t0"] <= t < ring["t0"] + 1.3:
            for i in range(3):
                q = ((t - ring["t0"]) * 2.2 + i / 3) % 1
                c.arc(560 + 143, GY - 170, 40 + 90 * q, -1.2, 0.2); c.set_source_rgba(1, 0.85, 0.3, 1 - q); c.set_line_width(6); c.stroke()

# ---------- 3 crocodile (river set)
CRX, CWY = 1480, 760
def w_croc(c, s):
    t = s.t; eat = B_(s, "eat")
    camx = 90 * ease(prog(t, eat["t0"] - 0.3, eat["t0"] + 0.6))
    zoom = 1.0 + 0.12 * ease(prog(t, eat["t0"] + 1.6, eat["t0"] + 2.4)) * (1 - ease(prog(t, eat["t1"] + 2.0, eat["t1"] + 3.0)))
    camx += 120 * ease(prog(t, eat["t0"] + 1.6, eat["t0"] + 2.4)) * (1 - ease(prog(t, eat["t1"] + 2.0, eat["t1"] + 3.0)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_croc(c, s)

def _w_croc(c, s):
    t = s.t; T = s.T
    toss, eat, huff = B_(s, "toss"), B_(s, "eat"), B_(s, "huff")
    rise = ease(prog(t, eat["t0"], eat["t0"] + 0.5))
    tears = ease(prog(t, eat["t0"] + 1.6, eat["t0"] + 2.6))
    tears *= 1 - ease(prog(t, s.seg["dur"] - 3, s.seg["dur"] - 1.5))
    mo = 0.0
    if eat["t0"] + 0.2 <= t < eat["t0"] + 0.85: mo = ease(prog(t, eat["t0"] + 0.2, eat["t0"] + 0.6))
    elif eat["t0"] + 0.85 <= t < eat["t0"] + 0.95: mo = 1 - prog(t, eat["t0"] + 0.85, eat["t0"] + 0.95)
    chew = 1.0 if eat["t0"] + 0.95 <= t < eat["t1"] + 2.0 else 0.0
    if huff["t0"] <= t < huff["t1"]: mo = 0.15 + 0.1 * math.sin(T * 10)
    C.crocodile(c, CRX, CWY, 1.0, T, rise=rise, mouth=mo, tears=tears, chew=chew, look=(-1, 0.4), blink=((T % 4.1) < 0.12))
    if huff["t0"] <= t < huff["t1"]:
        for i in range(3):
            q = ((t - huff["t0"]) * 1.3 + i / 3) % 1
            c.arc(CRX - 330 - 80 * q, CWY - 50 - 40 * q, 14 + 26 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7 * (1 - q)); c.fill()
    # the fish: held by Bruno, then thrown in an arc into the open jaws
    bx = BX + 40
    fp = prog(t, toss["t1"] - 0.25, eat["t0"] + 0.8)
    if t < toss["t1"] - 0.25 and t > toss["t0"] + 1.0:
        C.snack_fish(c, bx + 160, GY - 230 + dog_bob(s, mouth(s, "bruno")), 0.9, -0.3)
    elif 0 < fp < 1:
        x0, y0, x1, y1 = bx + 160, GY - 230, CRX - 200, CWY - 70 - 60
        fx = lerp(x0, x1, fp); fy = lerp(y0, y1, fp) - 280 * math.sin(math.pi * fp)
        C.snack_fish(c, fx, fy, 0.9, fp * 7)
    if eat["t0"] <= t < eat["t0"] + 0.7:
        burst(c, CRX - 150, CWY, t, eat["t0"], eat["t0"] + 0.3, 21, rate=40, col=(0.75, 0.90, 1.0), life=0.8, r=(5, 11))
    pose = "present" if (toss["t0"] + 1.0 <= t < toss["t1"] - 0.25) else ("up" if toss["t1"] - 0.25 <= t < toss["t1"] + 0.3 else None)
    bruno(c, s, bx, look=(1, 0) if t > toss["t0"] + 1.0 else (-1, 0), pose=pose,
          mood=("sad" if (eat["t0"] + 2.0 <= t and s.cur["who"] != "bruno" and t < B_(s, "stamp")["t0"]) else None))
    kiki(c, s, KX, look=(1, 0))

# ---------- 4 bat (dusk set)
TRX, TRY = 1560, 330
def w_bat(c, s):
    t = s.t; eyes = B_(s, "eyes"); echo = B_(s, "echo")
    zoom = 1.0 + 0.14 * ease(prog(t, eyes["t0"], eyes["t0"] + 0.8)) * (1 - ease(prog(t, B_(s, "echo_in")["t0"], B_(s, "echo_in")["t1"])))
    camx = 160 * ease(prog(t, eyes["t0"], eyes["t0"] + 0.8)) * (1 - ease(prog(t, B_(s, "echo_in")["t0"], B_(s, "echo_in")["t1"])))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_bat(c, s)

def _w_bat(c, s):
    t = s.t; T = s.T
    walk, bump, lookup, eyes, ein, echo = (B_(s, a) for a in ("blindwalk", "bump", "lookup", "eyes", "echo_in", "echo"))
    tree(c, TRX, TRY, TRX - 380, TRX + 260)
    oe = ease(prog(t, eyes["t0"] + 0.3, eyes["t0"] + 0.8))
    C.fruit_bat(c, TRX + 80, TRY + 6, 1.0, T, mode="hang", open_eyes=oe, look=(-0.6, 0.6) if oe > 0.5 else (0, 0))
    # echolocation: a small bat swoops in, calls (rings) and catches a moth
    ep = prog(t, ein["t0"], echo["t1"])
    if ein["t0"] <= t < echo["t1"] + 0.5:
        mx, my = 520 + 120 * math.sin(T * 1.3), 260 + 40 * math.sin(T * 2.1)
        caught = t >= echo["t0"] + 5.6
        bxx = lerp(2100, mx + 150, ease(prog(t, ein["t0"], echo["t0"] + 5.6)))
        byy = lerp(150, my, ease(prog(t, ein["t0"], echo["t0"] + 5.6))) + 20 * math.sin(T * 6)
        if caught: bxx -= 900 * prog(t, echo["t0"] + 5.6, echo["t1"] + 0.5); byy -= 200 * prog(t, echo["t0"] + 5.6, echo["t1"] + 0.5)
        if not caught: C.moth(c, mx, my, 1.4, T * 20)
        for call in (0.3, 3.5):
            if echo["t0"] + call <= t < echo["t0"] + call + 1.4:
                C.echo_rings(c, bxx - 20, byy, (t - echo["t0"] - call) / 1.4 * 2 % 1, dirx=-1, n=3)
                if t >= echo["t0"] + call + 0.6:       # the echo coming back from the moth
                    C.echo_rings(c, mx + 20, my, (t - echo["t0"] - call - 0.6) / 0.8 % 1, dirx=1, n=2, col=(1, 0.85, 0.3))
        C.tiny_bat(c, bxx, byy, 2.2, T * 18)
    # Bruno: blindfolded walk into the tree, stars, then mask off and looks up
    bx = BX
    if walk["t0"] <= t < bump["t0"] + 0.15:
        bx = lerp(BX - 120, TRX - 165, ease(prog(t, walk["t0"] + 0.6, bump["t0"] + 0.15)))
    elif t >= bump["t0"] + 0.15:
        bx = TRX - 165 - 195 * ease(prog(t, bump["t0"] + 0.15, bump["t0"] + 0.6)) - 60 * ease(prog(t, lookup["t1"], eyes["t0"] + 1.0))
    else:
        bx = BX - 120
    rot = -0.25 * math.sin(math.pi * prog(t, bump["t0"] + 0.15, bump["t0"] + 0.6)) if bump["t0"] <= t < bump["t0"] + 0.6 else 0
    masked = walk["t0"] + 0.5 <= t < lookup["t1"] + 0.1
    walking = walk["t0"] + 0.6 <= t < bump["t0"] + 0.15
    jb = -abs(math.sin(T * 9)) * 22 if walking else 0
    look_b = (0.4, -1) if t >= eyes["t0"] else (1, 0)
    pose_b = "point" if (walking or (bump["t0"] <= t < bump["t0"] + 0.2)) else None
    if t >= eyes["t0"] and s.cur["who"] != "bruno": pose_b = "both_up"
    bruno(c, s, bx, look=look_b, pose=pose_b, rot=rot, jump=jb, mood="happy" if masked else None)
    if masked:
        C.blindfold(c, bx + 34 * 0 + 0, GY - 250 + jb + dog_bob(s, mouth(s, "bruno")), 1.0)
    if bump["t0"] + 0.2 <= t < lookup["t0"] + 0.8:
        stars_ring(c, bx, GY - 360 + jb, T, a=1 - prog(t, lookup["t0"], lookup["t0"] + 0.8))
    kiki(c, s, KX, look=(1, -0.6) if t >= eyes["t0"] else (1, 0))
    # magnifier on the fruit bat's big eyes ("Look at those huge eyes!")
    if eyes["t0"] + 0.5 <= t < ein["t0"] + 0.3:
        a = ease(prog(t, eyes["t0"] + 0.5, eyes["t0"] + 0.9)) * (1 - ease(prog(t, ein["t0"] - 0.1, ein["t0"] + 0.3)))
        mx0, my0, r = 1423, 509, 120 * a              # left of the bat, under the top chip, above Bruno
        hx, hy = TRX + 80, TRY + 6 + 198
        if r > 2:
            c.new_path(); c.set_dash([16, 12]); c.set_source_rgba(*INK, 0.55 * a); c.set_line_width(5)
            c.move_to(hx - 45, hy - 5); c.line_to(mx0 + r * 0.97, my0 + r * 0.15); c.stroke(); c.set_dash([])
            c.save(); c.new_path(); c.arc(mx0, my0, r, 0, 2 * math.pi)
            c.set_source_rgb(0.93, 0.80, 0.84); c.fill_preserve(); c.clip(); c.new_path()
            c.translate(mx0, my0); c.scale(2.5 * a, 2.5 * a); c.translate(-hx, -hy + 12)
            C.fruit_bat(c, TRX + 80, TRY + 6, 1.0, T, mode="hang", open_eyes=oe, look=(-0.6, 0.6))
            c.restore(); c.new_path()
            c.arc(mx0, my0, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
            c.arc(mx0, my0, r - 7, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4); c.stroke()

# ---------- 5 chameleon (meadow set)
CHX, CHY = 1500, 560
def cham_colour(s):
    t = s.t; flash, dark, calm = B_(s, "flash"), B_(s, "dark"), B_(s, "calm")
    green = (0.40, 0.72, 0.30); yellow = (0.98, 0.82, 0.18); red = (0.95, 0.35, 0.22); darkc = (0.22, 0.36, 0.20)
    if t < flash["t0"]: return green
    if t < calm["t0"]:
        if t < dark["t0"]:
            q = prog(t, flash["t0"], flash["t0"] + 1.2)
            if q < 0.5: k = ease(q * 2); return tuple(lerp(a, b, k) for a, b in zip(green, yellow))
            k = 0.5 + 0.5 * math.sin(s.T * 6)
            return tuple(lerp(a, b, k) for a, b in zip(yellow, red))
        k = ease(prog(t, dark["t0"] + 0.4, dark["t0"] + 1.4)) * (1 - ease(prog(t, dark["t1"] + 0.4, dark["t1"] + 1.2)))
        base = tuple(lerp(a, b, 0.5 + 0.5 * math.sin(s.T * 6)) for a, b in zip(yellow, red))
        base = tuple(lerp(a, b, ease(prog(t, dark["t1"] + 0.4, dark["t1"] + 1.2))) for a, b in zip(base, green)) if t > dark["t1"] else base
        return tuple(lerp(a, b, k) for a, b in zip(base, darkc))
    return tuple(lerp(a, b, ease(prog(t, calm["t0"], calm["t0"] + 1.0))) for a, b in zip(c_last(s), green))

def c_last(s):
    return (0.40, 0.72, 0.30)

def w_chameleon(c, s):
    t = s.t; flash = B_(s, "flash"); cr = B_(s, "crystals")
    zoom = 1.0 + 0.16 * ease(prog(t, flash["t0"] - 0.2, flash["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "calm")["t0"], B_(s, "calm")["t0"] + 0.8)))
    camx = 200 * ease(prog(t, flash["t0"] - 0.2, flash["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "calm")["t0"], B_(s, "calm")["t0"] + 0.8)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_chameleon(c, s)

def _w_chameleon(c, s):
    t = s.t; T = s.T
    hide, look, poke, flash, cr = (B_(s, a) for a in ("hide", "look", "poke", "flash", "crystals"))
    # a shrub/tree with the chameleon's branch
    for (cx, cy, r) in ((CHX + 260, CHY - 150, 160), (CHX + 420, CHY - 60, 140), (CHX + 110, CHY - 230, 120)):
        c.arc(cx, cy, r, 0, 2 * math.pi); fill_stroke(c, (0.36, 0.62, 0.34), lw=7)
    C.limb(c, [(CHX + 300, GY + 4), (CHX + 290, CHY + 60), (CHX + 260, CHY)], (0.48, 0.32, 0.20), 50)
    C.branch(c, CHX - 330, CHX + 300, CHY, 1.0)
    col = cham_colour(s)
    roll = T * 2.4 if t < poke["t0"] else (math.pi if poke["t0"] <= t < flash["t1"] + 2 else T * 1.5)
    tongue = 0.0
    C.chameleon(c, CHX, CHY, 1.15, T, col=col, look=(-1, 0), roll=roll, tongue=tongue)
    if flash["t0"] <= t < flash["t0"] + 1.0:      # bright flash rings
        q = prog(t, flash["t0"], flash["t0"] + 1.0)
        c.arc(CHX - 40, CHY - 90, 120 + 260 * q, 0, 2 * math.pi); c.set_source_rgba(1, 0.9, 0.3, 0.8 * (1 - q)); c.set_line_width(10); c.stroke()
    if cr["t0"] <= t < cr["t1"]:                  # magnified skin: a lattice of crystals that spreads apart / squeezes together
        q = 0.5 + 0.5 * math.sin(s.T * 1.6)
        cx0, cy0, rr = 1790, 470, 170                 # beside the chameleon, clear of the top chip
        a = ease(prog(t, cr["t0"], cr["t0"] + 0.5)) * (1 - ease(prog(t, cr["t1"] - 0.4, cr["t1"])))
        c.save(); c.arc(cx0, cy0, rr, 0, 2 * math.pi); c.clip()
        hue = tuple(lerp(a_, b_, q) for a_, b_ in zip((0.30, 0.55, 0.95), (0.98, 0.55, 0.15)))
        c.set_source_rgba(*hue, a); c.paint()
        sp = 34 + 22 * q
        for i in range(-7, 8):
            for j in range(-7, 8):
                px, py = cx0 + i * sp + (j % 2) * sp / 2, cy0 + j * sp * 0.87
                c.arc(px, py, 11, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85 * a); c.fill()
        c.restore()
        c.arc(cx0, cy0, rr, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(10); c.stroke()
        c.set_line_width(8); c.move_to(cx0 - rr * 0.8, cy0 + rr * 0.6); c.line_to(CHX + 60, CHY - 70); c.stroke()
    # Bruno: hides behind a big leaf, then walks up to say hello, jumps back at the flash
    bx = BX
    if poke["t0"] - 0.3 <= t < flash["t1"]:
        bx = lerp(BX, CHX - 420, ease(prog(t, poke["t0"] - 0.3, poke["t0"] + 0.5)))
    if t >= flash["t0"]:
        bx = lerp(CHX - 420, BX + 40, ease(prog(t, flash["t0"] + 0.1, flash["t0"] + 0.5)))
    jump = -150 * math.sin(math.pi * prog(t, flash["t0"] + 0.1, flash["t0"] + 0.5)) if flash["t0"] + 0.1 <= t < flash["t0"] + 0.5 else 0
    hiding = hide["t0"] <= t < look["t1"]
    pose = "up" if hiding else ("wave" if s.cur is poke else None)
    mood = "shock" if flash["t0"] <= t < flash["t1"] else None
    bruno(c, s, bx, look=(1, 0) if t >= look["t0"] + 0.5 else (-1, 0), pose=pose, jump=jump, mood=mood if s.cur["who"] != "bruno" else None)
    if hiding:
        k = ease(prog(t, hide["t0"], hide["t0"] + 0.4))
        leaf(c, bx + 10, GY - 190 + dog_bob(s, mouth(s, "bruno")) + 60 * (1 - k), 1.15 * k, 0.05 * math.sin(s.T * 3))
    kiki(c, s, KX, look=(1, 0), mood="sly" if hiding and s.cur["who"] != "kiki" else None)

# ---------- 6 bull (meadow set, further along)
BLX = 1520
def w_bull(c, s):
    t = s.t; ch = B_(s, "charge")
    camx = 200 + 40 * math.sin(s.t * 0.2)
    camx -= 140 * ease(prog(t, ch["t0"], ch["t0"] + 1.0)) * (1 - ease(prog(t, ch["t1"] + 0.5, ch["t1"] + 1.6)))
    zoom = 1.0 + 0.08 * ease(P_(s, "snort", 0, 0.5)) * (1 - ease(P_(s, "charge", 0, 0.4)))
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_bull(c, s, camx)

def _w_bull(c, s, camx):
    t = s.t; T = s.T
    cape_b, chew, dance, snort, ch, dusty, stamp_b = (B_(s, a) for a in ("cape", "chew", "dance", "snort", "charge", "dusty", "stamp"))
    off = 200                                        # this scene is framed further right in the meadow (rock out of shot)
    KXb, BXb, BLXb = KX + off, BX + off, BLX + off
    # bull: grazing / chewing -> head up + snorts -> charge (left, off-screen) -> walks back calmly at the end
    cp = prog(t, ch["t0"], ch["t0"] + 1.6)
    bx = BLXb
    walk = 0.0; head = 0.0; angry = 0.0; sn = 0.0; flip = False
    if snort["t0"] <= t < ch["t0"]:
        head = 0.6 * ease(prog(t, snort["t0"], snort["t0"] + 0.5)); angry = 1.0; sn = (t - snort["t0"]) * 1.4 % 1
        bx += 10 * math.sin(T * 30) * (t > snort["t0"] + 0.5)
    if ch["t0"] <= t:
        bx = BLXb - 2600 * cp ** 1.3; walk = T * 18; head = 0.8; angry = 1.0
    back_in = prog(t, dusty["t0"] - 0.2, dusty["t0"] + 2.2)
    if back_in > 0:
        bx = lerp(-500 + off, BLXb - 60, ease(back_in)); walk = T * 7 if back_in < 1 else 0.0; head = 0.0; angry = 0.0
        flip = True
        if back_in >= 1: flip = False
    chewing = (t < snort["t0"]) or (back_in >= 1)
    if bx > -600 + off:
        LT.shadow(c, bx, GY + 4, 230, 26)
        C.bull(c, bx, GY, 1.0, T, walk=walk, head_down=head, look=(-1, 0.3) if t < cape_b["t0"] + 1.0 else (-1, 0.1), angry=angry,
               snort=sn, chew=1.0 if chewing else 0.0, flip=flip, blink=((T % 3.7) < 0.12) or (chew["t0"] <= t < chew["t1"] and (T % 1.1) < 0.35))
    if ch["t0"] <= t < ch["t0"] + 1.6:
        dust(c, bx + 200, GY, t, ch["t0"], ch["t0"] + 1.6, 9)
    # Bruno: holds the cape out (still), drops it, dances, runs; comes back dusty
    run = prog(t, ch["t0"] - 0.1, ch["t0"] + 0.9)
    hop = 0.0; pose = None; mood = None; bxp = BXb; rot = 0.0; look = (1, 0)
    if dance["t0"] <= t < ch["t0"]:
        hop = -90 * abs(math.sin(T * 9)); pose = "both_up" if (s.f // 6) % 2 else "up"; rot = 0.12 * math.sin(T * 9)
        mood = "excited" if s.cur["who"] != "bruno" else None
    if t >= ch["t0"] - 0.1 and back_in <= 0:
        bxp = BXb - 1500 * ease(run); hop = -40 * abs(math.sin(T * 12)); pose = "both_up"; mood = "panic"; look = (1, 0)
    if back_in > 0:
        bxp = lerp(-400 + off, BXb, ease(prog(t, dusty["t0"] - 0.6, dusty["t0"] + 1.4))); mood = "sad" if s.cur["who"] != "bruno" else None
    holding = cape_b["t0"] + 0.4 <= t < dance["t0"]
    if bxp > -500 + off:
        bruno(c, s, bxp, look=look, pose="present" if holding else pose, jump=hop, rot=rot, mood=mood)
        if holding:
            C.cape(c, bxp + 170, GY - 140 + dog_bob(s, mouth(s, "bruno")), 0.8, T, wave=0.15)
        if back_in > 0:
            dust(c, bxp, GY - 120, t, dusty["t0"], dusty["t1"], 17, rate=6, col=(0.85, 0.78, 0.62))
    if t >= dance["t0"]:                             # dropped cape lies on the grass
        c.save(); c.translate(BXb + 220, GY - 6); c.scale(1.0, 0.25); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); fill_stroke(c, (0.86, 0.12, 0.15), lw=5)
    # Kiki: hops up out of the way as they stampede past
    kj = -320 * math.sin(math.pi * prog(t, ch["t0"] + 0.15, ch["t0"] + 1.1)) if ch["t0"] + 0.15 <= t < ch["t0"] + 1.1 else 0
    kiki(c, s, KXb, look=(1, 0), jump=kj, mood="shock" if kj else None, pose="both_up" if kj else None)

# ---------- 7 elephant (day set)
BONE_X = 1330
def ele_pos(s):
    t = s.t; ein, give = B_(s, "ele_in"), B_(s, "give")
    ex = lerp(2700, BONE_X + 440, ease(prog(t, ein["t0"], ein["t0"] + 1.6)))
    walking = ein["t0"] <= t < ein["t0"] + 1.6
    if t < ein["t0"]: ex = 2900
    trunk = 0.0
    if ein["t0"] + 1.6 <= t < ein["t1"]: trunk = ease(prog(t, ein["t0"] + 1.6, ein["t0"] + 2.1))
    if t >= ein["t1"]: trunk = 1 - 1.6 * ease(prog(t, give["t0"], give["t0"] + 0.5))
    if t >= give["t1"]: trunk = lerp(-0.6, 0.0, ease(prog(t, give["t1"], give["t1"] + 1.0)))
    return ex, walking, max(-1.0, min(1.0, trunk))

def trunk_tip(ex, trunk, sc, walk):
    bob = 6 * abs(math.sin(walk)); hx, hy = -190, -400 - bob
    k = trunk
    if k >= 0: p3 = (hx - 60 - 230 * k, hy + 340 - 30 * k)
    else: k = -k; p3 = (hx - 120 - 40 * k, hy - 140 - 160 * k)
    return ex + p3[0] * sc, GY + p3[1] * sc

def w_elephant(c, s):
    t = s.t; give = B_(s, "give")
    camx = 140 * ease(P_(s, "ele_in", 0, 1.6)) * (1 - ease(prog(t, give["t1"] + 1.0, give["t1"] + 2.0)))
    zoom = 1.0 - 0.0
    camx, zoom = cam_base(s, camx, zoom)
    return camx, zoom, lambda: _w_elephant(c, s)

def _w_elephant(c, s):
    t = s.t; T = s.T
    dig, ein, give = B_(s, "dig3"), B_(s, "ele_in"), B_(s, "give")
    spots = [(900, 2.4), (1060, 3.6), (1180, 4.8)]
    for i, (hx, st) in enumerate(spots):
        r = 70 * ease(prog(t, dig["t0"] + st, dig["t0"] + st + 0.7))
        LT.hole(c, hx, r); LT.mound(c, hx + 120, 46 * ease(prog(t, dig["t0"] + st, dig["t0"] + st + 0.7)), front=False)
        if dig["t0"] + st <= t < dig["t0"] + st + 0.7:
            burst(c, hx, GY - 6, t, dig["t0"] + st, dig["t0"] + st + 0.7, 40 + i, rate=20, dirx=1)
    LT.hole(c, BONE_X, 60 * ease(prog(t, ein["t0"] + 1.9, ein["t0"] + 2.5)))
    if ein["t0"] + 1.9 <= t < ein["t0"] + 2.5:
        burst(c, BONE_X, GY - 6, t, ein["t0"] + 1.9, ein["t0"] + 2.5, 51, rate=18)
    ex, walking, trunk = ele_pos(s)
    sc = 0.95; wk = T * 6 if walking else 0.0
    if ex < 2800:
        LT.shadow(c, ex - 20, GY + 4, 280, 28)
        C.elephant(c, ex, GY, sc, T, walk=wk, trunk=trunk, look=(-1, 0.5), ear=1.0 if t > give["t1"] else 0.3,
                   smile=1.0 if t >= give["t0"] else 0.0, blink=(T % 3.9) < 0.12)
    # the bone: in the trunk tip, then tossed to Bruno
    tx, ty = trunk_tip(ex, trunk, sc, wk)
    tp = prog(t, give["t0"] + 0.3, give["t0"] + 1.1)
    if ein["t0"] + 2.3 <= t < give["t0"] + 0.3:
        C.bone(c, tx, ty + 10, 0.8, 0.4)
    elif 0 < tp < 1:
        x0, y0, x1, y1 = tx, ty, 1180 + 120, GY - 260
        C.bone(c, lerp(x0, x1, tp), lerp(y0, y1, tp) - 220 * math.sin(math.pi * tp), 0.8, tp * 9)
    # Bruno: digs three wrong holes, then catches the bone
    bx = BX - 160
    for i, (hx, st) in enumerate(spots):
        if t >= dig["t0"] + st - 0.5: bx = lerp(bx, hx - 150, ease(prog(t, dig["t0"] + st - 0.5, dig["t0"] + st)))
    digging = any(dig["t0"] + st <= t < dig["t0"] + st + 0.7 for _, st in spots)
    caught = t >= give["t0"] + 1.1
    pose = ("both_up" if (s.f // 3) % 2 else "up") if digging else ("both_up" if caught and t < give["t1"] + 2.0 else None)
    rot = math.radians(18) if digging else 0.0
    bruno(c, s, bx, look=(1, 0) if t > ein["t0"] + 0.5 else (-1, 0), pose=pose, rot=rot,
          mood=("excited" if caught and s.cur["who"] != "bruno" else None))
    if caught:
        C.bone(c, bx + 0, GY - 330 + dog_bob(s, mouth(s, "bruno")) if t < give["t1"] + 2.0 else GY - 140, 0.8, 0.2)
    kiki(c, s, KX - 60, look=(1, 0))

# ---------- outro (day set)
def w_outro(c, s):
    t = s.t
    camx, zoom = cam_base(s, 0.0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; dv = B_(s, "dive")
    if t >= dv["t0"]:
        LT.hole(c, BX, 95 * ease(prog(t, dv["t0"], dv["t0"] + 0.4)))
        bruno_in_sand(c, s, BX, prog(t, dv["t0"], dv["t0"] + 0.7), s.T)
        burst(c, BX, GY - 6, t, dv["t0"] + 0.4, dv["t1"] + 3, 77, rate=14, dirx=1)
    else:
        bruno(c, s, BX, look=(-1, 0))
    kpose = "chin" if t >= dv["t0"] else None
    kiki(c, s, KX, look=(1, 0) if t >= B_(s, "dive_again")["t0"] else (0, 0), pose=kpose, mood="sly" if t >= dv["t0"] else None)


# ---------- 5 cat (room set)
SOFA_Y, CAT_X = 405, 1330
def cat_fall_pose(p):
    """Righting reflex: front half turns first, then the back half, then the legs reach down."""
    rf = math.pi * (1 - ease(prog(p, 0.12, 0.50)))
    rb = math.pi * (1 - ease(prog(p, 0.38, 0.78)))
    legs = 0.25 + 0.75 * ease(prog(p, 0.62, 0.92))
    return rf, rb, legs

def w_cat(c, s):
    t = s.t; fall = B_(s, "fall")
    k = ease(prog(t, fall["t0"] - 0.5, fall["t0"] + 0.2)) * (1 - ease(prog(t, fall["t1"] + 0.3, fall["t1"] + 1.0)))
    camx, zoom = cam_base(s, 485.0 * k, 1.0 + 0.22 * k)
    return camx, zoom, lambda: _w_cat(c, s)

def _w_cat(c, s):
    t = s.t; T = s.T
    bj, flop, lying, slip, fall = (B_(s, a) for a in ("bjump", "bflop", "lying", "slip", "fall"))
    # the cat
    p = prog(t, fall["t0"], fall["t1"] - 0.3)
    if t < slip["t0"] + 0.5:
        lick = max(0.0, math.sin(T * 3)) if t < bj["t0"] else 0.0
        C.cat(c, CAT_X, SOFA_Y, 0.62, T, pose="sit", look=(-1, 0.4) if t > flop["t0"] else (0, 0), lick=lick,
              blink=(T % 3.4) < 0.12, mood="smug" if t > flop["t0"] + 0.6 else "calm")
    elif t < fall["t0"]:                              # rolls onto her back on the sofa top, starts to slide off
        q = prog(t, slip["t0"] + 0.5, fall["t0"])
        C.cat(c, CAT_X + 40 * q, SOFA_Y - 40 + 10 * q, 0.62, T, pose="fall", rf=math.pi, rb=math.pi, legs=0.2, look=(0, -1))
    elif p < 1:
        rf, rb, legs = cat_fall_pose(p)
        y = lerp(SOFA_Y - 30, GY - 62, p ** 1.6); x = CAT_X + 60 + 120 * p
        C.cat(c, x, y, 0.62, T, pose="fall", rf=rf, rb=rb, legs=legs, look=(0, 1) if p > 0.3 else (0, -1))
    else:                                             # landed: sits, smug
        sq = 1 - 0.12 * math.sin(math.pi * prog(t, fall["t1"] - 0.3, fall["t1"]))
        c.save(); c.translate(CAT_X + 180, GY); c.scale(1 / sq, sq)
        LT.shadow(c, 0, 4, 70, 12)
        C.cat(c, 0, 0, 0.62, T, pose="sit", look=(-1, 0), blink=(T % 3.4) < 0.12, mood="smug", lick=max(0.0, math.sin(T * 3)) if t > fall["t1"] + 4 else 0.0)
        c.restore()
    # Bruno: big jump + spin, lands flat on his back, stars; gets up when the cat goes
    bx = 900
    jp = prog(t, flop["t0"], flop["t0"] + 0.75)
    if t < flop["t0"]:
        bruno(c, s, bx, look=(1, 0))
    elif t < slip["t0"] + 0.6:
        if jp < 1:
            jump = -380 * math.sin(math.pi * jp); rot = -2 * math.pi * 0.75 * ease(jp)
            bruno(c, s, bx, jump=jump, rot=rot, mood="excited", pose="both_up")
        else:
            c.save(); c.translate(bx + 120, GY - 4); c.rotate(-math.pi / 2)
            IZ.dog(c, 0, 0, s=1.0, t=T, mouth=mouth(s, "bruno"), mood=s.cur["mood"] if s.cur["who"] == "bruno" else "sad", look=(0, -1), pose="both_up")
            c.restore()
            stars_ring(c, bx - 100, GY - 150, T, a=1 - prog(t, lying["t1"], lying["t1"] + 0.6))
    else:
        up = prog(t, slip["t0"] + 0.6, slip["t0"] + 1.1)
        bruno(c, s, bx, look=(1, -0.3), jump=-60 * math.sin(math.pi * up) if up < 1 else 0)
    kiki(c, s, 520, look=(1, 0) if t < fall["t0"] else (1, -0.2))

def replay_inset(c, s):
    """Step-by-step replay of the righting reflex while Kiki explains it."""
    rb_ = B_(s, "replay")
    if not (rb_["t0"] <= s.t < rb_["t1"] + 0.3): return
    a = ease(prog(s.t, rb_["t0"], rb_["t0"] + 0.4)) * (1 - ease(prog(s.t, rb_["t1"] - 0.2, rb_["t1"] + 0.3)))
    x0, y0, w, h = 1190, 250, 660, 430
    rrect(c, x0, y0, w, h, 30); c.set_source_rgba(0.98, 0.95, 0.88, 0.96 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    c.select_font_face("Anton"); c.set_font_size(34)
    rrect(c, x0 + 24, y0 - 22, 150, 48, 16); c.set_source_rgba(*IZ.CREST, a); c.fill()
    c.move_to(x0 + 46, y0 + 14); c.set_source_rgba(1, 1, 1, a); show(c, "REPLAY")
    loop = 4.2; q = ((s.t - rb_["t0"]) % loop) / loop
    p = clamp(q / 0.8)
    rf, rb, legs = cat_fall_pose(p)
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    if a > 0.05:
        c.push_group()
        C.cat(c, x0 + w / 2 + 40, y0 + 110 + 190 * p, 1.1, s.T, pose="fall", rf=rf, rb=rb, legs=legs, look=(0, 1) if p > 0.3 else (0, -1))
        c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
    step = "1  FRONT HALF TURNS" if p < 0.38 else ("2  BACK HALF FOLLOWS" if p < 0.62 else "3  FEET DOWN")
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(36)
    ext = c.text_extents(step); c.move_to(x0 + w / 2 - ext.x_advance / 2, y0 + h - 26); c.set_source_rgba(*INK, a); show(c, step)

def slowmo_label(c, s):
    fb = B_(s, "fall")
    if not (fb["t0"] <= s.t < fb["t1"]): return
    a = ease(prog(s.t, fb["t0"], fb["t0"] + 0.2)) * (1 - ease(prog(s.t, fb["t1"] - 0.3, fb["t1"])))
    for y in (0, H - 70):                            # letterbox bars
        c.rectangle(0, y, W, 70); c.set_source_rgba(0, 0, 0, 0.85 * a); c.fill()
    c.select_font_face("Anton"); c.set_font_size(44)
    tw = c.text_extents("SLOW MOTION").x_advance; x0 = W / 2 - tw / 2 + 14     # centred in the top bar, clear of the brand tag
    c.move_to(x0, 52); c.set_source_rgba(1, 1, 1, a); show(c, "SLOW MOTION")
    c.new_path(); c.arc(x0 - 22, 36, 10, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.2, 0.2, a * (0.5 + 0.5 * math.sin(s.T * 8))); c.fill()

# ---------- 8 dog vision (meadow set, framed further right)
DV_M = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]], np.float32)
RBX, BLBX = 1500, 1700
_BALL = {}
TUFT = (0.30, 0.56, 0.22)
def red_ball_colour():
    """The red that dog (dichromat) vision maps to exactly the same colour as the grass tuft: tuft + lambda * null(M)."""
    if "red" not in _BALL:
        g = np.array(TUFT, np.float32)
        v = np.linalg.svd(DV_M)[2][-1]
        if v[0] - v[1] < 0: v = -v
        lam = min([((0.95 if vi > 0 else 0.05) - gi) / vi for gi, vi in zip(g, v) if abs(vi) > 1e-6])
        _BALL["red"] = tuple(float(x) for x in np.clip(g + lam * v, 0, 1))
    return _BALL["red"]

def tuft(c, x, y, front, sc=1.0):
    """A clump of long grass; front=True draws only the blades in front of the ball."""
    R = random.Random(5)
    blades = [(R.uniform(-150, 150), R.uniform(90, 170), R.uniform(-0.35, 0.35)) for _ in range(22)]
    if not front:
        c.save(); c.translate(x, y + 4); c.scale(170 * sc, 46 * sc); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
        c.set_source_rgb(*TUFT); c.fill()
    for i, (dx, hh, lean) in enumerate(blades):
        if (i % 3 == 0) != front: continue
        bx_ = x + dx * sc; h_ = hh * sc
        c.move_to(bx_ - 12 * sc, y + 4); c.curve_to(bx_ - 6 * sc, y - h_ * 0.5, bx_ + lean * h_ * 0.6, y - h_ * 0.8, bx_ + lean * h_, y - h_)
        c.curve_to(bx_ + 4 * sc, y - h_ * 0.5, bx_ + 10 * sc, y - h_ * 0.2, bx_ + 12 * sc, y + 4); c.close_path()
        c.set_source_rgb(*TUFT); c.fill_preserve(); c.set_source_rgba(*INK, 0.55); c.set_line_width(3); c.stroke()

def dv_amount(s):
    if s.seg["key"] != "dogs": return 0.0
    t = s.t; on, off, fl = B_(s, "dv"), B_(s, "dv_off"), B_(s, "flicker")
    k = ease(prog(t, on["t0"], on["t0"] + 1.0)) * (1 - ease(prog(t, off["t1"], off["t1"] + 0.8)))
    if fl["t0"] <= t < fl["t1"]:
        k = 0.0 if int((t - fl["t0"]) / 0.6) % 2 == 0 else 1.0
    return k

def dog_vision(surf, k):
    surf.flush()
    arr = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, buffer=surf.get_data())[:, :W]
    rgb = arr[..., 2::-1].astype(np.float32)
    out = rgb @ DV_M.T
    out = rgb + (out - rgb) * k
    arr[..., 2::-1] = np.clip(out, 0, 255).astype(np.uint8)
    surf.mark_dirty()

def dv_overlay(c, s, k):
    if k <= 0: return
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45 * k)
    c.set_source(g); c.paint()
    fl = B_(s, "flicker")
    lab = "DOG VISION" if (k > 0.5) else "HUMAN VISION"
    if not (fl["t0"] <= s.t < fl["t1"]) and k < 0.5: return
    c.select_font_face("Anton"); c.set_font_size(40); ext = c.text_extents(lab)
    rrect(c, 40, 120, ext.x_advance + 48, 62, 20); c.set_source_rgba(*((0.20, 0.35, 0.80) if k > 0.5 else (0.85, 0.25, 0.20)), 0.95); c.fill_preserve()
    c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    c.move_to(64, 166); c.set_source_rgba(1, 1, 1, 1); show(c, lab)

def w_dogs(c, s):
    camx, zoom = cam_base(s, 240.0, 1.0 + 0.06 * ease(P_(s, "flicker", 0, 0.5)) * (1 - ease(P_(s, "dv_off", 0, 0.6))))
    return camx, zoom, lambda: _w_dogs(c, s, camx)

def ball(c, x, y, col, r=42):
    c.arc(x, y - r, r, 0, 2 * math.pi); fill_stroke(c, col, lw=6)
    c.arc(x - r * 0.35, y - r * 1.35, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

def _w_dogs(c, s, camx):
    t = s.t; T = s.T
    rb_, bb = B_(s, "redball"), B_(s, "blueball")
    tuft(c, RBX + 240, GY - 6, front=False)
    r_ = 44; c.arc(RBX + 240, GY - 6 - r_ * 0.8, r_, 0, 2 * math.pi); c.set_source_rgb(*red_ball_colour()); c.fill()   # no outline: only colour tells it apart
    tuft(c, RBX + 240, GY - 6, front=True)
    if t >= bb["t0"] + 0.3:
        k = back(prog(t, bb["t0"] + 0.3, bb["t0"] + 0.7))
        c.save(); c.translate(BLBX + 240, GY + 2); c.scale(k, k); ball(c, 0, 0, (0.15, 0.40, 0.95)); c.restore()
    looking = rb_["t0"] <= t < B_(s, "flicker")["t1"]
    look = (math.copysign(1, math.sin(T * 2.2)), 0.3) if looking else (1, 0)
    bruno(c, s, BX + 240, look=look, pose="chin" if (looking and s.cur["who"] != "bruno") else None)
    kiki(c, s, KX + 240, look=(1, 0))

WORLD = {"intro": w_intro, "ostrich": w_ostrich, "goldfish": w_goldfish, "croc": w_croc, "bat": w_bat, "cat": w_cat,
         "chameleon": w_chameleon, "bull": w_bull, "dogs": w_dogs, "elephant": w_elephant, "outro": w_outro}

# ================================================================== overlays (text, cards, stamps)
def big_text(c, txt, x, y, size, a=1.0, fill=(1, 1, 1), sw=14, font="Anton", stroke=INK):
    if a <= 0: return
    c.select_font_face(font); c.set_font_size(size)
    ext = c.text_extents(txt); c.move_to(x - ext.x_advance / 2, y); c.text_path(txt)
    c.set_source_rgba(*stroke, a); c.set_line_width(sw); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgba(*fill, a); c.fill()

def sub_text(c, txt, x, y, size, a=1.0, fill=(1, 1, 1), sw=8):
    if a <= 0: return
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    ext = c.text_extents(txt); c.move_to(x - ext.x_advance / 2, y); c.text_path(txt)
    c.set_source_rgba(*INK, a); c.set_line_width(sw); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgba(*fill, a); c.fill()

def show(c, txt):
    c.show_text(txt); c.new_path()

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def fit_size(c, txt, size, maxw, font="Anton"):
    c.select_font_face(font); c.set_font_size(size)
    w = c.text_extents(txt).x_advance
    return size if w <= maxw else size * maxw / w

def caption(c, who, text, a):
    if not text or a <= 0: return
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    words = text.split(); lines, cur = [], ""
    for w_ in words:
        t2 = (cur + " " + w_).strip()
        if c.text_extents(t2).x_advance > 1400 and cur: lines.append(cur); cur = w_
        else: cur = t2
    lines.append(cur)
    y0 = H - 62 - (len(lines) - 1) * 56
    fillc = (0.80, 1.0, 0.95) if who == "kiki" else (1.0, 0.93, 0.78)
    for i, ln in enumerate(lines):
        ext = c.text_extents(ln); x = W / 2 - ext.x_advance / 2; y = y0 + i * 56
        c.move_to(x, y); c.text_path(ln)
        c.set_source_rgba(*INK, a); c.set_line_width(9); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgba(*fillc, a); c.fill()

def caption_text(s):
    """Long lines are shown one sentence-chunk at a time, in step with the voice."""
    b = s.cur; line = b["line"]
    parts, cur = [], ""
    for tok in line.replace("? ", "?|").replace("! ", "!|").replace(". ", ".|").split("|"):
        if len(cur) + len(tok) < 95 or not cur: cur = (cur + " " + tok).strip()
        else: parts.append(cur); cur = tok
    parts.append(cur)
    if len(parts) == 1: return parts[0]
    total = sum(len(p) for p in parts); dur = max(0.1, b["talk1"] - b["t0"]); el = s.t - b["t0"]; acc = 0
    for p in parts:
        acc += len(p) / total * dur
        if el < acc: return p
    return parts[-1]

def stamp(c, verdict, p, fade=1.0):
    if p <= 0 or fade <= 0: return
    words, col = VERDICT[verdict]
    k = 2.2 - 1.2 * back(prog(p, 0, 0.35)); a = clamp(p * 4) * fade
    c.save(); c.translate(W / 2, 330); c.rotate(math.radians(-8)); c.scale(k, k)
    c.select_font_face("Anton"); c.set_font_size(108)
    bw = max(c.text_extents(wd).x_advance for wd in words) + 140; bh = 140 + 112 * (len(words) - 1)
    rrect(c, -bw / 2, -bh / 2, bw, bh, 26); c.set_source_rgba(1, 0.97, 0.92, 0.94 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(14); c.stroke()
    y = -bh / 2 + 112
    for wd in words:
        ext = c.text_extents(wd); c.move_to(-ext.x_advance / 2, y); c.text_path(wd); c.set_source_rgba(*col, a); c.fill(); y += 112
    c.restore()

def board_text(seg):
    """Scoreboard line: an all-caps saying/board is sentence-cased; a board written in mixed case is kept as written."""
    b = seg.get("board", seg["saying"])
    return b.capitalize() if b == b.upper() else b

def chip(c, txt, p, fade):
    if p <= 0 or fade <= 0: return
    a = clamp(p * 5) * fade; k = back(prog(p, 0, 0.3))
    sz = fit_size(c, txt, 70, 1500)
    c.select_font_face("Anton"); c.set_font_size(sz); ext = c.text_extents(txt)
    w, h = ext.x_advance + 90, sz + 50
    c.save(); c.translate(W / 2, 150); c.scale(k, k)
    rrect(c, -w / 2, -h / 2, w, h, 24); c.set_source_rgba(1.0, 0.86, 0.30, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    c.move_to(-ext.x_advance / 2, sz * 0.36); c.set_source_rgba(*INK, a); show(c, txt)
    c.restore()

def idiom_card(c, phrase, meaning, p, fade, tag="IDIOM"):
    if p <= 0 or fade <= 0: return
    a = clamp(p * 4) * fade; dy = 40 * (1 - ease(prog(p, 0, 0.3)))
    c.save(); c.translate(0, dy)
    w, h = 1500, 230; x0, y0 = (W - w) / 2, 150
    rrect(c, x0, y0, w, h, 30); c.set_source_rgba(1, 1, 1, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    rrect(c, x0 + 30, y0 - 26, 210, 56, 20); c.set_source_rgba(*IZ.TEAL, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.select_font_face("Anton"); c.set_font_size(40); ext = c.text_extents(tag)
    c.move_to(x0 + 135 - ext.x_advance / 2, y0 + 16); c.set_source_rgba(1, 1, 1, a); show(c, tag)
    q = "“" + phrase + "”"
    sz = fit_size(c, q, 76, w - 120, "Anton"); c.set_font_size(sz); ext = c.text_extents(q)
    c.move_to(W / 2 - ext.x_advance / 2, y0 + 108); c.set_source_rgba(*IZ.TEAL, a); show(c, q)
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    m = "= " + meaning; sz = 44 if len(m) < 50 else 38; c.set_font_size(sz); ext = c.text_extents(m)
    c.move_to(W / 2 - ext.x_advance / 2, y0 + 185); c.set_source_rgba(*INK, a); show(c, m)
    c.restore()

def saying_card(c, s):
    seg = s.seg; card, guess = B_(s, "card"), B_(s, "guess")
    if not (card["t0"] <= s.t < guess["t1"] + 0.3): return
    a = ease(prog(s.t, card["t0"], card["t0"] + 0.3)) * (1 - ease(prog(s.t, guess["t1"] - 0.1, guess["t1"] + 0.3)))
    k = back(prog(s.t, card["t0"], card["t0"] + 0.4))
    c.save(); c.translate(W / 2, 170); c.scale(k, k); c.translate(-W / 2, -170)
    lab = "%s #%d" % (ITEM_WORD, seg["n"])
    c.select_font_face("Anton"); c.set_font_size(46); ext = c.text_extents(lab)
    rrect(c, W / 2 - ext.x_advance / 2 - 30, 50, ext.x_advance + 60, 70, 22); c.set_source_rgba(*IZ.CREST, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.move_to(W / 2 - ext.x_advance / 2, 102); c.set_source_rgba(1, 1, 1, a); show(c, lab)
    sz = fit_size(c, seg["saying"], 96, 1700)
    big_text(c, seg["saying"], W / 2, 220, sz, a=a, fill=(1, 1, 1), sw=14)
    c.restore()
    if s.t >= guess["t0"] - 0.2:                     # TRUE / MYTH buttons + 3-2-1 countdown
        ga = ease(prog(s.t, guess["t0"] - 0.2, guess["t0"] + 0.2)) * (1 - ease(prog(s.t, guess["t1"] - 0.1, guess["t1"] + 0.3)))
        for lab2, col, cx in ((CARD_LABELS[0], (0.10, 0.62, 0.30), W / 2 - 330), (CARD_LABELS[1], (0.86, 0.12, 0.16), W / 2 + 330)):
            pulse = 1 + 0.04 * math.sin(s.T * 8 + (0 if cx < W / 2 else math.pi))
            c.save(); c.translate(cx, 330); c.scale(pulse, pulse)
            rrect(c, -170, -55, 340, 110, 50); c.set_source_rgba(*col, ga); c.fill_preserve(); c.set_source_rgba(*INK, ga); c.set_line_width(8); c.stroke()
            c.select_font_face("Anton"); c.set_font_size(76); ext = c.text_extents(lab2)
            c.move_to(-ext.x_advance / 2, 28); c.set_source_rgba(1, 1, 1, ga); show(c, lab2)
            c.restore()
        el = s.t - guess["t0"]
        if 0 <= el < 3.0:
            num = str(3 - int(el)); q = el % 1
            c.arc(W / 2, 330, 62, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, ga); c.fill_preserve(); c.set_source_rgba(*INK, ga); c.set_line_width(7); c.stroke()
            c.arc(W / 2, 330, 62, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - q)); c.set_source_rgba(*IZ.CREST, ga); c.set_line_width(12); c.stroke()
            big_text(c, num, W / 2, 330 + 30, 84, a=ga, fill=INK, sw=0.1, stroke=INK)
        sub_text(c, "Make your guess!", W / 2, 455, 46, a=ga, fill=(1, 0.95, 0.75))

def progress_pill(c, s):
    seg = s.seg
    if not seg.get("n") or s.t < B_(s, "guess")["t1"]: return
    a = ease(prog(s.t, B_(s, "guess")["t1"], B_(s, "guess")["t1"] + 0.4)) * (1 - ease(prog(s.t, seg["dur"] - 1.0, seg["dur"] - 0.6)))
    nq = len(QUIZ); txt = "%s %d / %d" % (ITEM_WORD, seg["n"], nq)
    c.select_font_face("Anton"); c.set_font_size(34); ext = c.text_extents(txt)
    x1 = W - 40; w = ext.x_advance + 44
    rrect(c, x1 - w, 34, w, 58, 20); c.set_source_rgba(1, 1, 1, 0.85 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(x1 - w + 22, 76); c.set_source_rgba(*INK, a); show(c, txt)
    for i in range(nq):                              # little progress dots
        c.arc(x1 - w + 22 + i * (w - 44) / max(1, nq - 1), 108, 6, 0, 2 * math.pi)
        c.set_source_rgba(*(IZ.CREST if i < seg["n"] else (1, 1, 1)), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(2.5); c.stroke()

def scoreboard(c, s):
    bt = B_(s, "board")
    be = B_(s, BOARD_END)["t0"]
    if s.t < bt["t0"] or s.t >= be + 0.3: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.4)) * (1 - ease(prog(s.t, be - 0.1, be + 0.3)))
    c.set_source_rgba(*INK, 0.35 * a); c.paint()
    x0, y0, w, h = 300, 70, 1320, 800
    rrect(c, x0, y0, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(9); c.stroke()
    big_text(c, "THE SCOREBOARD", W / 2, y0 + 88, 70, a=a, fill=IZ.TEAL, sw=8)
    fill_t0 = B_(s, "board_fill")["t0"]
    for i, seg in enumerate(QUIZ):
        ra = ease(prog(s.t, fill_t0 + 0.25 + 0.62 * i - 0.15, fill_t0 + 0.25 + 0.62 * i + 0.1)) * a
        if ra <= 0: continue
        y = y0 + 150 + i * 70
        c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(36)
        c.move_to(x0 + 60, y + 12); c.set_source_rgba(*INK, ra); show(c, "%d. %s" % (seg["n"], board_text(seg)))
        words, col = VERDICT[seg["verdict"]]; lab = VERDICT_SHORT[seg["verdict"]]
        c.select_font_face("Anton"); c.set_font_size(38); ext = c.text_extents(lab)
        bw = ext.x_advance + 40; bx1 = x0 + w - 50
        rrect(c, bx1 - bw, y - 30, bw, 56, 18); c.set_source_rgba(*col, ra); c.fill()
        c.move_to(bx1 - bw + 20, y + 13); c.set_source_rgba(1, 1, 1, ra); show(c, lab)

def end_card(c, s):
    bt = B_(s, "end")
    if s.t < bt["t0"]: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.6))
    c.set_source_rgba(*INK, 0.55 * a); c.paint()
    big_text(c, "IDIOM ZOO", W / 2, 360, 130, a=a, fill=(1, 1, 1), sw=12)
    sub_text(c, END_SUB, W / 2, 450, 50, a=ease(prog(s.t, bt["t0"] + 0.3, bt["t0"] + 0.8)), fill=(1.0, 0.86, 0.3))

def overlays(c, s):
    seg, t = s.seg, s.t
    if seg["key"] == "intro":
        montage_overlay(c, s); title_overlay(c, s)
    EXTRA_OVERLAYS(c, s)
    if seg.get("n"):
        saying_card(c, s); progress_pill(c, s)
    b = s.cur
    if b.get("chip"):
        chip(c, b["chip"], prog(t, b["t0"] + 0.15, b["t0"] + 1.0), 1 - ease(prog(t, b["t1"] - 0.25, b["t1"] + 0.05)))
    if b.get("idiom"):
        idiom_card(c, b["idiom"][0], b["idiom"][1], prog(t, b["t0"] + 0.1, b["t0"] + 1.0), 1 - ease(prog(t, b["t1"] - 0.2, b["t1"] + 0.2)),
                   *b["idiom"][2:])
    if seg.get("verdict"):
        sb = B_(s, "stamp"); nb = seg["beats"][seg["beats"].index(sb) + 1]
        st0 = max(sb["t0"], sb["talk1"] - 1.4)
        stamp(c, seg["verdict"], prog(t, st0, st0 + 1.0), 1 - ease(prog(t, nb["t0"] - 0.1, nb["t0"] + 0.3)))
    if seg["key"] == "outro":
        scoreboard(c, s); end_card(c, s)
    if b["who"] and not (seg["key"] == "intro" and b["act"] is None and False):
        if not os.environ.get("IZ_NO_CAPS"):          # teasers burn their own, larger captions
            caption(c, b["who"], caption_text(s), clamp((t - b["t0"]) * 6) * clamp((b["t1"] - t) * 6))
    if not (seg["key"] == "intro" and during(s, "montage")):
        c.save(); IZ.iz_tag(c); c.restore()

# ================================================================== frame
def render_frame(T, env, surf=None):
    if surf is None: surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    s = make_state(T, env)
    seg = s.seg
    camx, zoom, world = WORLD[seg["key"]](c, s)
    c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgb(0, 0, 0); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    for nm in ("sky", "far", "mid", "ground"):
        paint_layer(c, seg["set"], nm, camx, zoom)
    c.save(); char_xform(c, camx, zoom); world(); c.restore()
    paint_layer(c, seg["set"], "front", camx, zoom)
    if FRAME_FILTER(surf, c, s): c = cairo.Context(surf)
    overlays(c, s)
    # iris transition between segments (closes on the old set, opens on the new one)
    total = SEGMENTS[-1]["t1"]
    for sg in SEGMENTS[1:]:
        d = T - sg["t0"]
        if -0.45 <= d < 0.45:
            r = 1300 * ease(abs(d) / 0.45)
            c.save(); c.rectangle(0, 0, W, H); c.arc_negative(W / 2, H * 0.52, max(r, 0.5), 2 * math.pi, 0)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*INK); c.fill(); c.restore()
    fa = max(1 - clamp(T / 0.4), clamp((T - (total - 1.0)) / 1.0))
    if fa > 0: c.set_source_rgba(0, 0, 0, fa); c.paint()
    surf.flush()
    return surf

def render_chunk(i, n):
    env, total = load_timeline()
    N = int(total * FPS); f0, f1 = N * i // n, N * (i + 1) // n
    out = os.path.join(BUILD, "part_%03d.mp4" % i)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", PRESET, "-crf", "17", "-pix_fmt", "yuv420p", "-g", "60", out],
                          stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    import time; t0 = time.time()
    for f in range(f0, f1):
        render_frame(f / FPS, env, surf)
        ff.stdin.write(bytes(surf.get_data()))
        if (f - f0) % 600 == 0: print("chunk %d: frame %d/%d  %.1f fps" % (i, f - f0, f1 - f0, (f - f0) / max(1e-3, time.time() - t0)), flush=True)
    ff.stdin.close(); ff.wait()
    print("chunk", i, "done", f1 - f0, "frames in %.0f s" % (time.time() - t0))

def assemble(n):
    env, total = load_timeline()
    lst = os.path.join(BUILD, "parts.txt")
    open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(os.path.join(BUILD, "part_%03d.mp4" % i)) for i in range(n)))
    out = os.path.join(BUILD, SLUG + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", os.path.join(BUILD, "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    thumbnail(env)
    print("DONE", out)

def thumbnail(env):
    """Bruno head-first in the sand, a real (head-up) ostrich right behind him, IS IT TRUE?"""
    seg = SEGMENTS[0]; T = 1.0
    s = make_state(T, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 60.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): paint_layer(c, "day", nm, camx, zoom)
    c.save(); char_xform(c, camx, zoom)
    LT.hole(c, BX, 120); LT.mound(c, BX + 210, 88, front=False)
    LT.shadow(c, 1480, GY + 4, 150, 20)
    LT.ostrich(c, 1480, s=0.72, t=T, walk=0.0, neck_down=0.0, look=(-1, 0.8), flip=True)
    c.save(); c.translate(BX, GY); c.scale(1.25, 1.25); c.translate(-BX, -GY)
    bruno_in_sand(c, s, BX, 1.0, 0.3); c.restore()
    burst(c, BX, GY - 6, 0.5, 0.0, 0.5, 11, rate=30, dirx=1)
    c.restore()
    paint_layer(c, "day", "front", camx, zoom)
    big_text(c, "IS IT TRUE?", W / 2 - 330, 250, 200, fill=(1, 0.86, 0.3), sw=20)
    c.save(); c.translate(W / 2 - 330, 340); c.rotate(math.radians(-4))
    big_text(c, "9 ANIMAL MYTHS TESTED", 0, 0, 72, fill=(1, 1, 1), sw=12); c.restore()
    surf.write_to_png(os.path.join(BUILD, SLUG + "_thumb.png"))

def stills(times):
    env, total = load_timeline()
    os.makedirs(os.path.join(BUILD, "stills"), exist_ok=True)
    for T in times:
        surf = render_frame(T, env)
        surf.write_to_png(os.path.join(BUILD, "stills", "s_%06.1f.png" % T))

# ================================================================== per-film hooks (a new film overrides these)
TITLE_TEXT = "IS IT TRUE?"
ITEM_WORD = "SAYING"              # "SAYING #n" on each card + the progress pill
CARD_LABELS = ("TRUE", "MYTH")     # the two guess buttons on each saying card
END_SUB = "Which saying surprised you most?"
BOARD_END = "dive_again"           # the act that clears the scoreboard
TITLE_SUB = "Animal sayings put to the test"
MONTAGE_ART = montage_animals

def animal_overlays(c, s):
    if s.seg["key"] == "cat":
        slowmo_label(c, s); replay_inset(c, s)
    if s.seg["key"] == "dogs":
        dv_overlay(c, s, dv_amount(s))
EXTRA_OVERLAYS = animal_overlays

def animal_filter(surf, c, s):
    """Full-frame effects after the world is drawn, before the overlays. Return True if the surface was edited directly."""
    k = dv_amount(s)
    if k > 0: dog_vision(surf, k); return True
    return False
FRAME_FILTER = animal_filter

QA_ACTS = ("insand", "montage", "title", "card", "guess", "nest", "turn", "dash", "stamp", "idiom", "hi3", "ring",
           "eat", "bump", "eyes", "echo", "flash", "crystals", "cape", "charge", "dig3", "give", "board_fill", "end")

def qa_stills():
    env, total = load_timeline()
    ts = [round(seg["t0"] + (b["t0"] + b["t1"]) / 2, 1) for seg in SEGMENTS for b in seg["beats"] if b["act"] in QA_ACTS]
    stills(ts); print(len(ts), "stills")

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "prep"
    M = sys.modules[__name__]
    if cmd == "prep": M.prep()
    elif cmd == "render": M.render_chunk(int(argv[2]), int(argv[3]))
    elif cmd == "assemble": M.assemble(int(argv[2]))
    elif cmd == "stills": M.stills([float(x) for x in argv[2].split(",")])
    elif cmd == "qa": M.qa_stills()
    elif cmd == "thumb": M.thumbnail(M.load_timeline()[0])
    elif cmd == "slug": print(M.SLUG)
    elif cmd == "all": M.prep(); M.render_chunk(0, 1); M.assemble(1)

if __name__ == "__main__":
    main(sys.argv)
