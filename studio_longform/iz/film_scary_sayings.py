# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Feb 3 2027) - "Can Fear Really Turn You White as a Sheet? Scary Sayings Put to the Test"
(1920x1080, 30 fps). Spooky-fun, never scary: every fright is a harmless one (a sheet on the washing line, a garden hose,
a balloon, a cat in the shed, bath time) and every saying resolves with a true, calming payoff.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative):
 1 White as a sheet: fear triggers fight or flight; adrenaline narrows the small blood vessels in the skin and sends blood
   to the big muscles, so the skin goes pale.                                                       -> TRUE
 2 Frozen with fear: many prey animals freeze because predators spot movement; people show a brief freeze too (less body
   sway and a short slowing of the heart: "fear bradycardia", Roelofs et al. 2010; Hagenaars et al. 2014). -> TRUE
 3 Jump before you know why: the acoustic startle reflex runs through a brainstem shortcut; the blink comes within a few
   hundredths of a second and the body flinch within about a tenth, before conscious recognition.      -> TRUE
 4 Heart in your mouth: the heart never moves; adrenaline can push a resting ~70 bpm past 120; the carotid pulse in the
   neck and a tight throat make it feel high up.                                                     -> MYTH
 5 Cold sweat: stress switches on sweating (palms, soles, armpits) through the nerves while blood leaves the skin, so it
   feels cold and clammy; dogs sweat through their paw pads.                                         -> TRUE
 6 Waking a sleepwalker is dangerous: myth; sleepwalking happens in deep non-REM sleep; waking them won't harm them but can
   confuse or upset them, so gently guiding them back to bed is the usual advice (NHS).               -> MYTH
 7 Hair white overnight: the hair shaft is dead and can't change colour; stress depleted pigment stem cells in mice so NEW
   hair grew grey (Zhang et al., Nature 2020) - slowly, not overnight.                               -> MOSTLY MYTH
 8 A scare cures hiccups: a hiccup = a sudden diaphragm spasm, then the vocal cords snap shut ("hic"); no good evidence
   that a scare works; most bouts stop by themselves within minutes.                                 -> MOSTLY MYTH
 9 Dogs can smell fear: Queen's University Belfast (Wilson et al., PLOS ONE 2022): dogs told breath + sweat samples
   taken before and after a stressful maths task apart in 93.75% of trials - they smell stress, "fear" itself unknown.
                                                                                                     -> MOSTLY TRUE
No voiced grunts or interjections: every line is a real sentence; hiccups, pops and creaks are SFX.

  python film_scary_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, drop, heart, heart_path, win, bush, RED

SLUG = "IdiomZoo_Scary_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: can your heart really skip a beat?"

SEGMENTS = [
    dict(key="intro", set="forest", music="Sneaky_Snitch", chapter="Is it true?", beats=[
        A("open", 1.6),
        A("hic1", 0.9),
        K("Bruno, is that you?", "sly", pad=0.3),
        B("Yes, it's me. I've got the hiccups, and I'm a little bit scared of the dark.", "sad", act="hic_a", pad=0.2),
        A("eyes", 1.6),
        B("Something's in that bush! Kiki, run!", "panic", act="flee", pad=0.1),
        A("lights", 1.1),
        K("It's only a little bat. But that's perfect, because today, we're putting nine scary sayings to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="white", set="dusk", music="Sneaky_Snitch", n=1, chapter="1. White as a sheet",
         saying="FEAR CAN TURN YOU AS WHITE AS A SHEET", board="FEAR CAN TURN YOU WHITE AS A SHEET", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. Fear can turn you as white as a sheet. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I'm a brown dog. Nothing could ever turn me white.", "happy", pad=0.2),
        A("flap", 1.8),
        B("A ghost! A real ghost!", "panic", act="pale", pad=0.2),
        K("Bruno, that's just a sheet on the washing line. But look at you. You've gone pale!", "sly", act="look"),
        K("When you get a fright, your body gets ready to run or to fight. Scientists call it fight or flight.", "wise",
          act="fof", chip="FIGHT OR FLIGHT"),
        K("Tiny blood vessels in your skin squeeze tight, and send the blood to your big muscles instead.", "wise",
          act="vessels", chip="BLOOD LEAVES THE SKIN"),
        K("Less blood near the surface means paler skin. People really can go white with fear.", "happy",
          chip="LESS BLOOD = PALER SKIN"),
        B("So I went pale, right under all this fur?", "shock"),
        K("Right under the fur. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So as white as a sheet means very pale, because of fear or a shock.", "wise", act="idiom",
          idiom=("as white as a sheet", "very pale, because of fear or a shock")),
        A("out", 0.9),
    ]),
    dict(key="frozen", set="meadow", music="Investigations", n=2, chapter="2. Frozen with fear",
         saying="FEAR CAN FREEZE YOU TO THE SPOT", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. Fear can freeze you to the spot. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! When I'm scared, I run. Fast. Like a rocket!", "excited", act="brag", pad=0.1),
        A("hose", 1.5),
        B("There's a snake in the grass!", "panic", act="spot", pad=0.0),
        A("freeze", 2.4),
        K("Bruno, you're not running. You're frozen like a statue!", "sly"),
        K("That's called the freeze response. Lots of animals do it, because many hunters spot their prey when it moves.",
          "wise", act="hawk", chip="HUNTERS SPOT MOVEMENT"),
        K("So staying perfectly still can keep you hidden. And people freeze too, for a moment, when something scares them.",
          "wise", chip="PEOPLE FREEZE TOO"),
        K("Scientists have measured it. When people freeze, their body goes still, and their heart slows down for a moment.",
          "happy", act="slow", chip="THE HEART SLOWS FOR A MOMENT"),
        B("And that snake is a garden hose.", "sad", act="reveal", pad=0.3),
        K("It is. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when you're frozen with fear, you're so scared you can't move.", "wise", act="idiom",
          idiom=("frozen with fear", "so scared that you can't move")),
        A("out", 0.9),
    ]),
    dict(key="jump", set="room", music="Quirky_Dog", n=3, chapter="3. Jump out of your skin",
         saying="A SUDDEN FRIGHT MAKES YOU JUMP BEFORE YOU KNOW WHY", board="A FRIGHT MAKES YOU JUMP BEFORE YOU KNOW WHY",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. A sudden fright makes you jump before you even know why. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I always know why I jump. I jump for sausages.", "happy", act="hop", pad=0.1),
        A("sneak", 1.6),
        A("pop", 1.5),
        B("What was that?", "shock", pad=0.2),
        K("That was a balloon. And that jump was your startle reflex.", "happy", act="reflex", chip="THE STARTLE REFLEX"),
        K("A sudden bang zips from your ears through a shortcut deep in your brain, and your whole body flinches.", "wise",
          act="shortcut", chip="A SHORTCUT IN YOUR BRAIN"),
        K("Your eyes blink in a few hundredths of a second, and your body jumps in about a tenth of a second.", "wise",
          act="timer", chip="ABOUT 0.1 SECONDS"),
        K("The thinking part of your brain only works out what the noise was afterwards.", "happy", act="think",
          chip="THINKING COMES SECOND"),
        B("So my legs jumped before I even told them to!", "excited"),
        K("Exactly. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when you jump out of your skin, you get a really big fright.", "wise", act="idiom",
          idiom=("jump out of your skin", "to get a really big fright")),
        A("out", 0.9),
    ]),
    dict(key="heart", set="dusk", music="Sneaky_Snitch", n=4, chapter="4. Heart in your mouth",
         saying="A FRIGHT CAN MAKE YOUR HEART JUMP INTO YOUR MOUTH", board="A FRIGHT CAN PUT YOUR HEART IN YOUR MOUTH",
         verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. A big fright can make your heart jump up into your mouth. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Hearts stay where they are. Now let's look inside this spooky old shed.", "happy", act="shed", pad=0.1),
        A("creak", 2.0),
        B("My heart is in my mouth! I can feel it right up in my throat!", "panic", act="pound", pad=0.2),
        K("It's only a cat, Bruno. Your heart is racing, but it hasn't moved at all. It's still right here, in your chest.",
          "wise", act="xray", chip="IT STAYS IN YOUR CHEST"),
        K("A fright floods your body with adrenaline. A resting heart beats about seventy times a minute. A scare can push it past a hundred and twenty.",
          "wise", act="bpm", chip="ABOUT 70 → 120+ BEATS A MINUTE"),
        K("Big blood vessels run up the sides of your neck, so you can feel every hard beat, right up in your throat.",
          "happy", act="neck", chip="YOU FEEL IT IN YOUR NECK"),
        K("And your throat muscles tighten too, so it feels like something's stuck in there.", "happy"),
        B("So it only feels like my heart jumped.", "sad"),
        K("It only feels like it. Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when your heart is in your mouth, you feel very nervous or scared.", "wise", act="idiom",
          idiom=("my heart was in my mouth", "I felt very nervous or scared")),
        A("out", 0.9),
    ]),
    dict(key="sweat", set="room", music="Quirky_Dog", n=5, chapter="5. A cold sweat",
         saying="FEAR CAN GIVE YOU A COLD SWEAT", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Fear can give you a cold sweat. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Sweat is for hot days. And right now, I feel perfectly cool.", "happy", pad=0.1),
        K("Bruno. It's bath time.", "sly", act="bath", pad=0.2),
        A("sweatup", 1.8),
        B("My paws are all wet! But I'm not hot at all!", "shock", act="paws"),
        K("Dogs sweat through their paw pads. And people sweat when they're scared, on their hands, their feet and under their arms.",
          "wise", act="where", chip="DOGS SWEAT THROUGH THEIR PAWS"),
        K("Your nerves switch the sweat on, even when you're not hot at all. That's called stress sweat.", "wise",
          chip="STRESS SWEAT"),
        K("And at the same time, blood leaves your skin, so it feels cool. Cool skin that's wet with sweat feels cold and clammy.",
          "wise", act="clammy", chip="COOL + WET = CLAMMY"),
        B("A cold sweat! It's real, and it's all over my paws.", "sad"),
        K("True! And don't worry, it's a lovely warm bath.", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when you break out in a cold sweat, you suddenly feel very afraid or worried.", "wise", act="idiom",
          idiom=("break out in a cold sweat", "to suddenly feel very afraid or worried")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="sleep", set="room", music="Investigations", n=6, chapter="6. Never wake a sleepwalker",
         saying="WAKING A SLEEPWALKER IS DANGEROUS", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Never wake a sleepwalker, because it's dangerous. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I saw it in a film. You wake them up, and something terrible happens.", "panic", pad=0.1),
        A("night", 1.4),
        A("walk", 2.4),
        K("Shh. Bruno's sleepwalking. It happens in the deepest part of sleep, so his brain is half asleep, and half awake.",
          "wise", act="deep", chip="HALF ASLEEP, HALF AWAKE"),
        K("Waking a sleepwalker won't hurt them. That old warning is a myth.", "happy", act="safe",
          chip="WAKING THEM WON'T HURT THEM"),
        K("But they can wake up confused, or upset. So doctors say the kindest thing is to gently guide them back to bed.",
          "wise", act="guide", chip="GENTLY GUIDE THEM BACK TO BED"),
        A("tobed", 2.2),
        B("Why am I in bed? I was just eating a giant sausage.", "shock", act="wake"),
        K("That was a dream, Bruno. Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("And when people sleepwalk into something, they drift into a situation without noticing.", "wise", act="idiom",
          idiom=("sleepwalk into something", "to drift into a situation without noticing")),
        A("out", 0.9),
    ]),
    dict(key="hair", set="room", music="Wallpaper", n=7, chapter="7. White hair overnight",
         saying="A TERRIBLE FRIGHT CAN TURN YOUR HAIR WHITE OVERNIGHT", board="A FRIGHT CAN TURN YOUR HAIR WHITE OVERNIGHT",
         verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number seven. A terrible fright can turn your hair white overnight. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("mirror", 1.5),
        B("True! Look at me! After all these scares, my fur has turned white!", "panic", act="whitefur", pad=0.1),
        K("Bruno, you knocked over the flour.", "sly", act="flour", pad=0.3),
        K("The hair you can see is already dead, so it can't suddenly change colour.", "wise", act="strand",
          chip="THE HAIR YOU SEE IS DEAD"),
        K("Hair gets its colour at the root, from special colour cells, while it grows.", "wise",
          chip="COLOUR IS ADDED AT THE ROOT"),
        K("In twenty twenty, scientists found that big stress used up those colour cells in mice, and their new hair grew in grey.",
          "happy", act="mice", chip="2020: STRESS TURNED MICE GREY"),
        K("So stress can make new hair grey, but slowly, as it grows. Not in one night.", "wise", chip="SLOWLY, NOT OVERNIGHT"),
        B("Then I just need a bath.", "happy"),
        K("Another bath! Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("And if you do something without turning a hair, you don't look scared or worried at all.", "wise", act="idiom",
          idiom=("without turning a hair", "without looking scared or worried at all")),
        A("out", 0.9),
    ]),
    dict(key="hiccup", set="meadow", music="Fluffing_a_Duck", n=8, chapter="8. A scare cures hiccups",
         saying="A GOOD SCARE CURES THE HICCUPS", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight. A good scare will cure your hiccups. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Somebody please scare me. I've had these hiccups all day.", "sad", act="hics", pad=0.1),
        A("boo", 1.7),
        A("hic2", 1.3),
        B("It didn't work!", "sad", pad=0.2),
        K("A hiccup starts when the big muscle under your lungs, your diaphragm, suddenly twitches.", "wise",
          act="diaphragm", chip="YOUR DIAPHRAGM TWITCHES"),
        K("You suck in air, and your vocal cords snap shut. That snap is the hic sound.", "wise", act="snap", chip="SNAP = HIC"),
        K("People try all sorts of cures. A scare, holding your breath, sipping cold water. But there's no good proof that a scare works.",
          "happy", act="cures", chip="NO PROOF A SCARE WORKS"),
        K("Most hiccups stop all by themselves, within a few minutes.", "happy", chip="MOST STOP ON THEIR OWN"),
        B("A few minutes? Mine feel like they've lasted forever!", "shock", act="hic3"),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("And a hiccup can also mean a small problem that slows things down.", "wise", act="idiom",
          idiom=("a hiccup", "a small problem or delay")),
        A("out", 0.9),
    ]),
    dict(key="nose", set="day", music="Carefree", n=9, chapter="9. Dogs can smell fear",
         saying="DOGS CAN SMELL FEAR", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. Dogs can smell fear. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("sniff", 1.8),
        B("True! I can smell it on you, Kiki. You're nervous about this one!", "excited", act="accuse"),
        K("A little. Because scientists really tested this.", "sly", pad=0.2),
        K("In twenty twenty-two, in Northern Ireland, people did a hard maths test. Scientists collected their sweat and breath, before and after.",
          "wise", act="study", chip="2022: THE MATHS TEST STUDY"),
        K("Then trained dogs sniffed the samples. The dogs picked out the stressed one about ninety-four times out of a hundred!",
          "happy", act="pick", chip="ABOUT 94 TIMES OUT OF 100"),
        K("So dogs can smell the change in our bodies when we're stressed. But nobody knows yet if they smell fear itself.",
          "wise", chip="THEY SMELL STRESS"),
        B("And right now, I can smell your sandwich.", "happy", act="sandwich", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("And when you smell a rat, you sense that something is wrong.", "wise", act="idiom",
          idiom=("smell a rat", "to sense that something is wrong")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="meadow", music="Sneaky_Snitch", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's four true, two myths, two mostly myths, and one mostly true. How many did you guess right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got every single one right!", "excited"),
        K("Bruno. You got two.", "sly", pad=0.3),
        A("last", 0.6),
        B("Hey, my hiccups are gone! The scoreboard scared them away!", "excited", act="nohic"),
        K("Or they just stopped on their own.", "sly", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("hoot", 0.3, None), ("crickets", 0.2, None)], "hic1": [("hic", 0.25, None)],
    "hic_a": [("hic", -0.35, None)], "eyes": [("rustle", 0.1, None)], "flee": [("flutter", -0.6, None)],
    "lights": [("pop", 0.1, 0.3)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "flap": [("whoosh", 0.3, 0.9), ("flutter", 0.4, None)], "pale": [("dundun", 0.0, None)],
    "hose": [("rustle", 0.1, None)], "freeze": [("crickets", 0.5, None)], "reveal": [("squeak_toy", -0.4, None)],
    "sneak": [("tick2", 0.3, None), ("tick2", 0.7, None), ("tick2", 1.1, None)], "pop": [("pop", 0.15, 0.3), ("boing", 0.2, 0.5)],
    "creak": [("creak", 0.2, None), ("squeak", 1.2, None)], "pound": [("heartbeat", 0.0, 2.2)], "bpm": [("heartbeat", 0.3, 3.0)],
    "bath": [("splash", 0.4, 0.8)], "sweatup": [("plop", 0.5, None), ("plop", 0.9, None), ("plop", 1.3, None)],
    "night": [("click", 0.3, None)], "walk": [("snore", 0.0, 2.2)], "tobed": [("whoosh", 0.4, 0.6)], "wake": [("click", -0.5, None)],
    "mirror": [("sparkle", 0.3, 0.6)], "whitefur": [("dundun", -0.2, None)], "flour": [("pop", 0.2, 0.3)],
    "hics": [("hic", -0.4, None)], "boo": [("whoosh", 0.4, 0.5), ("boing", 0.6, 0.5)], "hic2": [("hic", 0.6, None)],
    "hic3": [("hic", -0.4, None)],
    "sniff": [("sniff", 0.2, None), ("sniff", 0.9, None)], "pick": [("ding", 1.5, None)], "sandwich": [("sniff", -0.6, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "nohic": [("sparkle", 0.3, 0.6)],
    "end": [("ding", 0.2, None)],
}

def sfx(kind, dur=None):
    SR = E.SR
    from scipy.signal import butter, lfilter
    rng = np.random.default_rng(abs(hash(kind)) % 991)
    def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)
    if kind == "hic":                       # a short, soft gulp-click: low thump + a tiny glottal click
        d = 0.22; n = int(SR * d); t = np.arange(n) / SR
        f = 420 - 900 * t
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 26) * 0.5 + bp(rng.normal(0, 1, n), 1200, 3500) * np.exp(-t * 90) * 0.25
        return x.astype(np.float32)
    if kind == "hoot":                      # two soft owl hoots
        d = 1.3; n = int(SR * d); t = np.arange(n) / SR; x = np.zeros(n)
        for st, ln in ((0.0, 0.35), (0.55, 0.6)):
            tt = t - st; m = (tt >= 0) & (tt < ln)
            x += m * np.sin(2 * np.pi * (390 - 30 * np.clip(tt, 0, None)) * t) * np.sin(np.pi * np.clip(tt / ln, 0, 1)) * 0.35
        return x.astype(np.float32)
    if kind == "creak":                     # a slow door creak: a rough rising tone
        d = 1.2; n = int(SR * d); t = np.arange(n) / SR
        f = 180 + 140 * t + 25 * np.sin(2 * np.pi * 9 * t)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
        x = bp(x, 300, 2400) * np.sin(np.pi * t / d) * 0.10
        return x.astype(np.float32)
    if kind == "heartbeat":                 # lub-dub, speeding up a little
        d = dur or 2.0; n = int(SR * d); t = np.arange(n) / SR; x = np.zeros(n); st = 0.0; per = 0.6
        while st < d - 0.2:
            for off, g in ((0.0, 1.0), (0.17, 0.7)):
                tt = t - st - off; m = tt >= 0
                x += m * np.sin(2 * np.pi * 55 * t) * np.exp(-np.clip(tt, 0, None) * 30) * g
            st += per; per = max(0.42, per - 0.03)
        return (x * 0.55).astype(np.float32)
    if kind == "sniff":                     # two quick sniffs
        d = 0.5; n = int(SR * d); t = np.arange(n) / SR; x = np.zeros(n)
        for st in (0.0, 0.2):
            tt = t - st; m = (tt >= 0) & (tt < 0.14)
            x += m * bp(rng.normal(0, 1, n), 1500, 6000) * np.sin(np.pi * np.clip(tt / 0.14, 0, 1))
        return (x * 0.14).astype(np.float32)
    if kind == "snore":                     # a gentle, low snore
        d = dur or 2.0; n = int(SR * d); t = np.arange(n) / SR
        env = np.clip(np.sin(2 * np.pi * t / 1.1), 0, None) ** 2
        x = bp(rng.normal(0, 1, n), 80, 600) * env * 0.25 + np.sin(2 * np.pi * 70 * t) * env * 0.15
        return x.astype(np.float32)
    return BS.sfx(kind, dur)

# ================================================================== props (world space unless noted)
def hic_bubble(c, x, y, p):
    """A comic 'HIC!' burst that pops in and floats up (p 0..1)."""
    if p <= 0 or p >= 1: return
    a = 1 - ease(prog(p, 0.65, 1.0)); k = back(prog(p, 0, 0.25))
    c.save(); c.translate(x + 30 * p, y - 70 * p); c.rotate(-0.12); c.scale(k, k)
    c.new_path()
    for i in range(16):
        r = 78 if i % 2 == 0 else 58; ang = i * math.pi / 8
        (c.move_to if i == 0 else c.line_to)(r * 1.35 * math.cos(ang), r * math.sin(ang))
    c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.select_font_face("Anton"); c.set_font_size(52); ext = c.text_extents("HIC!")
    c.move_to(-ext.x_advance / 2, 18); c.set_source_rgba(*RED, a); show(c, "HIC!")
    c.restore()

def hics_at(c, s, times, x, y):
    for t0 in times: hic_bubble(c, x, y, prog(s.t, t0, t0 + 0.9))

def washing_line(c, x0, x1, y, T, flap=0.0):
    """Two poles, a line, and a white sheet that billows up like a ghost when flap > 0."""
    for px in (x0, x1):
        c.rectangle(px - 9, y - 10, 18, GY - y + 10); fill_stroke(c, (0.55, 0.40, 0.28), lw=5)
    c.move_to(x0, y); c.curve_to((x0 + x1) / 2, y + 30, (x0 + x1) / 2, y + 30, x1, y); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    sx0, sx1 = x0 + 110, x1 - 110; sw = sx1 - sx0
    lift = 160 * flap
    c.new_path(); c.move_to(sx0, y + 18)
    c.curve_to(sx0 + sw * 0.3, y + 26, sx0 + sw * 0.7, y + 26, sx1, y + 18)
    n = 6
    for i in range(n, -1, -1):
        xx = sx0 + sw * i / n; wav = 26 * math.sin(T * 7 + i * 1.3) * (0.3 + flap)
        yy = y + 330 - lift * (0.75 + 0.25 * math.sin(math.pi * i / n)) + wav
        c.line_to(xx + 60 * flap * (i / n - 0.5) * 2, yy)
    c.close_path(); fill_stroke(c, (0.98, 0.98, 0.96), lw=6)
    if flap > 0.35:                                     # the 'ghost face' is just folds and two clothes pegs' shadows
        a = clamp((flap - 0.35) * 3)
        for dx in (-60, 60):
            ell(c, (sx0 + sx1) / 2 + dx, y + 140 - lift * 0.4, 18, 30); c.set_source_rgba(0.55, 0.58, 0.66, 0.8 * a); c.fill()
        ell(c, (sx0 + sx1) / 2, y + 220 - lift * 0.45, 34, 22); c.set_source_rgba(0.55, 0.58, 0.66, 0.6 * a); c.fill()
    for px in (sx0 + 30, sx1 - 30):
        c.rectangle(px - 8, y + 4, 16, 34); fill_stroke(c, (0.85, 0.55, 0.30), lw=4)

def hose(c, x, y, T, wig=1.0, nozzle=True):
    """A green garden hose lying in a loose S in the grass (looks like a snake)."""
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(-300, 0)
    for i in range(1, 25):
        u = i / 24; xx = -300 + 560 * u; yy = 26 * math.sin(u * 9 + T * 3 * wig) * wig - 10 * math.sin(u * 3)
        c.line_to(xx, yy)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve()
    c.set_source_rgb(0.28, 0.66, 0.30); c.set_line_width(28); c.stroke()
    if nozzle:
        c.rectangle(262, -18, 60, 36); fill_stroke(c, (0.95, 0.70, 0.20), lw=5)
    c.restore()

def balloon(c, x, y, r=70, col=(0.95, 0.30, 0.40), a=1.0):
    ell(c, x, y, r * 0.86, r); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, x - r * 0.3, y - r * 0.35, r * 0.16, r * 0.24); c.set_source_rgba(1, 1, 1, 0.6 * a); c.fill()
    c.move_to(x, y + r); c.curve_to(x + 20, y + r + 60, x - 20, y + r + 120, x + 6, y + r + 170); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()

def shed(c, x, open_=0.0):
    """A little wooden garden shed with a door that swings open (open_ 0..1)."""
    w, h = 420, 380
    c.rectangle(x - w / 2, GY - h, w, h); fill_stroke(c, (0.55, 0.38, 0.26), lw=7)
    c.move_to(x - w / 2 - 30, GY - h); c.line_to(x, GY - h - 150); c.line_to(x + w / 2 + 30, GY - h); c.close_path(); fill_stroke(c, (0.40, 0.26, 0.20), lw=7)
    for i in range(1, 5):
        c.move_to(x - w / 2, GY - h + i * h / 5); c.line_to(x + w / 2, GY - h + i * h / 5); c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.stroke()
    dw, dh = 170, 280; dx0 = x - dw / 2
    c.rectangle(dx0, GY - dh, dw, dh); c.set_source_rgb(0.06, 0.05, 0.08); c.fill()
    ww = dw * (1 - 0.85 * ease(open_))
    c.rectangle(dx0, GY - dh, ww, dh); fill_stroke(c, (0.68, 0.48, 0.32), lw=6)
    c.arc(dx0 + ww - 20, GY - dh / 2, 9, 0, 2 * math.pi); fill_stroke(c, (0.95, 0.80, 0.30), lw=3)

def bathtub(c, x, y, a=1.0, T=0.0):
    c.save(); c.translate(x, y)
    rrect(c, -230, -150, 460, 150, 60); c.set_source_rgba(0.97, 0.98, 1.0, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(7); c.stroke()
    for fx in (-180, 180):
        ell(c, fx, 6, 26, 16); c.set_source_rgba(0.85, 0.70, 0.30, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for i in range(9):
        bx_ = -180 + 45 * i; by = -160 - 10 * math.sin(T * 3 + i)
        c.arc(bx_, by, 30 + 6 * (i % 3), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(0.55, 0.75, 0.95, a); c.set_line_width(3); c.stroke()
    c.restore()

def bed(c, x, a=1.0):
    c.rectangle(x - 260, GY - 120, 520, 90); fill_stroke(c, (0.36, 0.55, 0.85), lw=6)
    c.rectangle(x - 280, GY - 220, 40, 220); fill_stroke(c, (0.55, 0.38, 0.26), lw=6)
    c.rectangle(x + 240, GY - 160, 40, 160); fill_stroke(c, (0.55, 0.38, 0.26), lw=6)
    ell(c, x - 170, GY - 140, 70, 34); fill_stroke(c, (1, 1, 1), lw=5)

def mirror(c, x, y):
    ell(c, x, y, 150, 210); fill_stroke(c, (0.80, 0.62, 0.36), lw=7)
    ell(c, x, y, 122, 182); c.set_source_rgb(0.78, 0.88, 0.95); c.fill()
    c.move_to(x - 60, y - 120); c.line_to(x - 10, y - 150); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(10); c.stroke()

def flour_bag(c, x, y, tip=0.0):
    c.save(); c.translate(x, y); c.rotate(-1.3 * tip)
    rrect(c, -70, -150, 140, 150, 18); fill_stroke(c, (0.96, 0.92, 0.82), lw=6)
    label(c, "FLOUR", 0, -60, 34)
    c.restore()

def sandwich(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-70, 30); c.line_to(70, 30); c.line_to(0, -60); c.close_path(); fill_stroke(c, (0.96, 0.82, 0.55), lw=5)
    c.move_to(-60, 18); c.line_to(60, 18); c.set_source_rgb(0.40, 0.75, 0.30); c.set_line_width(10); c.stroke()
    c.restore()

def sample_jar(c, x, y, lab, col, a=1.0, glow=0.0):
    if glow > 0:
        g = cairo.RadialGradient(x, y - 50, 0, x, y - 50, 120); g.add_color_stop_rgba(0, 1, 0.86, 0.3, 0.7 * glow * a); g.add_color_stop_rgba(1, 1, 0.86, 0.3, 0)
        c.set_source(g); c.arc(x, y - 50, 120, 0, 2 * math.pi); c.fill()
    rrect(c, x - 55, y - 130, 110, 130, 16); c.set_source_rgba(0.85, 0.93, 1.0, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.rectangle(x - 60, y - 150, 120, 26); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    label(c, lab, x, y + 46, 30, a=a)

# ================================================================== night + pale filters
def dark_amount(s):
    k, t = s.seg["key"], s.t
    if k == "intro":
        return 0.85 * (1 - ease(prog(t, B_(s, "lights")["t0"] + 0.1, B_(s, "lights")["t0"] + 0.6)))
    if k == "sleep":
        n, tb = B_(s, "night"), B_(s, "wake")
        return 0.78 * ease(prog(t, n["t0"] + 0.3, n["t0"] + 0.6)) * (1 - ease(prog(t, tb["t0"] - 0.6, tb["t0"] - 0.3)))
    return 0.0

def eyes_glow(c, s, x, y, r, look=(0, 0), shut=False):
    if dark_amount(s) <= 0: return
    if not hasattr(s, "glow"): s.glow = []
    dx, dy = c.user_to_device(x, y); rr = c.user_to_device_distance(r, 0)[0]
    s.glow.append((dx, dy, rr, look, shut))

def bruno_eyes_glow(c, s, x, y, look=(-1, 0), shut=False):
    for sx in (-1, 1): eyes_glow(c, s, x + sx * 34, y - 250, 26, look, shut)

def pale_amount(s):
    if s.seg["key"] != "white": return 0.0
    p, st = B_(s, "pale"), B_(s, "stamp")
    return ease(prog(s.t, p["t0"] - 0.2, p["t0"] + 0.5)) * (1 - ease(prog(s.t, st["t0"], st["t0"] + 1.2)))

def tint_over(c, s, draw, col, k):
    """Remember a character draw to wash over with a flat colour (pale skin, flour) in the filter."""
    if k <= 0: return
    if not hasattr(s, "tint"): s.tint = []
    s.tint.append((c.get_matrix(), draw, col, k))

def scary_filter(surf, c, s):
    for m, draw, col, k in getattr(s, "tint", []):
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp); tc.set_matrix(m); draw(tc)
        c.save(); c.identity_matrix(); c.set_source_rgba(*col, k); c.mask_surface(tmp, 0, 0); c.restore()
    d = dark_amount(s)
    if d > 0:
        c.save(); c.identity_matrix(); c.set_source_rgba(0.02, 0.03, 0.10, d); c.paint()
        for (x, y, r, lk, shut) in getattr(s, "glow", []):
            g = cairo.RadialGradient(x, y, 0, x, y, r * 2.6)
            g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.5 * d); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0)
            c.set_source(g); c.arc(x, y, r * 2.6, 0, 2 * math.pi); c.fill()
            if shut:
                c.move_to(x - r, y); c.curve_to(x - r * 0.4, y + r * 0.6, x + r * 0.4, y + r * 0.6, x + r, y)
                c.set_source_rgba(1, 1, 0.92, d); c.set_line_width(max(2, r * 0.25)); c.stroke()
            else:
                c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.92, d); c.fill()
                c.arc(x + lk[0] * r * 0.35, y + lk[1] * r * 0.35, r * 0.42, 0, 2 * math.pi); c.set_source_rgba(*INK, d); c.fill()
        for m, fn in getattr(s, "lit", []):
            c.save(); c.set_matrix(m); fn(c, d); c.restore()
        c.restore()
    return False

def lit_later(c, s, fn):
    if not hasattr(s, "lit"): s.lit = []
    s.lit.append((c.get_matrix(), fn))

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]

# ================================================================== scenes
# ---------- intro (forest at night)
BUSHX = 1560
def w_intro(c, s):
    t = s.t; li = B_(s, "lights")
    zoom = 1.14 - 0.14 * ease(prog(t, li["t0"], li["t0"] + 1.2))
    camx, zoom = cam_base(s, 90 * (1 - ease(prog(t, li["t0"], li["t0"] + 1.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    ey, fl, li = B_(s, "eyes"), B_(s, "flee"), B_(s, "lights")
    shake = 10 * math.sin(T * 40) if ey["t0"] <= t < fl["t1"] else 0
    bush(c, BUSHX, shake)
    if t < fl["t1"] - 0.4:                                     # two little eyes blink in the bush
        bl = (T % 2.3) < 0.12
        for dx in (-28, 28): eyes_glow(c, s, BUSHX + dx, GY - 130, 13, (-1, 0), shut=bl)
    if fl["t1"] - 0.6 <= t < li["t1"] + 1.5:                    # ... and it's a tiny bat, flying off
        q = prog(t, fl["t1"] - 0.6, li["t1"] + 1.5)
        C.tiny_bat(c, lerp(BUSHX, 2200, q), GY - 140 - 520 * q, 1.8, flap=T * 26)
    bob = dog_bob(s, mouth(s, "bruno"))
    hide = during(s, "flee") or (fl["t1"] <= t < li["t1"])
    bx = BX - (60 * ease(prog(t, fl["t0"], fl["t0"] + 0.5)) if hide else 0)
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if hide else ("sad" if t < li["t0"] else None))
    bruno(c, s, bx, look=(1, 0) if ey["t0"] <= t < li["t1"] else (-1, 0), mood=mood, pose="both_up" if hide else None)
    bruno_eyes_glow(c, s, bx, GY + bob, look=(1, 0) if ey["t0"] <= t < li["t1"] else (-1, 0))
    hc = B_(s, "hic1"); ha = B_(s, "hic_a")
    hics_at(c, s, (hc["t0"] + 0.25, ha["t1"] - 0.35), bx + 80, GY - 360 + bob)
    if dark_amount(s) > 0:
        lit_later(c, s, lambda cc, d, bx=bx, bob=bob: hics_at(cc, s, (hc["t0"] + 0.25, ha["t1"] - 0.35), bx + 80, GY - 360 + bob))
    kiki(c, s, KX, look=(1, 0), pose="up" if li["t0"] - 0.1 <= t < li["t0"] + 0.6 else None)
    for sx in (-1, 1): eyes_glow(c, s, KX + sx * 40 * 0.95, GY - 210 * 0.95, 30 * 0.95, (1, 0))

def montage_scary(c, who, T):
    if who == "sheet": washing_line(c, W / 2 - 520, W / 2 + 520, 360, T, flap=0.8)
    elif who == "hose": hose(c, W / 2 - 20, 760, T, wig=1.4)
    elif who == "heart":
        k = 1 + 0.1 * max(0, math.sin(T * 9)); c.save(); c.translate(W / 2, 640); c.scale(k, k); heart(c, 0, 0, 220); c.restore()
    elif who == "sleep":
        bed(c, W / 2, 1.0)
        for i in range(3): label(c, "Z", W / 2 + 120 + 60 * i, 540 - 70 * i - 20 * math.sin(T * 2 + i), 70 + 20 * i, col=(1, 1, 1))
    elif who == "hair":
        mirror(c, W / 2, 620)
    else:
        IZ.dog(c, W / 2, 940, s=1.25, t=T, mood="excited", look=(1, -0.3), pose="up")

# ---------- 1 white as a sheet (dusk)
LINE_X0, LINE_X1, LINE_Y = 1280, 1880, 430
def w_white(c, s):
    t = s.t; fl = B_(s, "flap")
    k = ease(prog(t, fl["t0"], fl["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "fof")["t0"], B_(s, "fof")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 160 * k, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_white(c, s)

def _w_white(c, s):
    t = s.t; T = s.T
    fl = B_(s, "flap")
    flap = ease(prog(t, fl["t0"] + 0.2, fl["t0"] + 0.8)) * (1 - ease(prog(t, B_(s, "look")["t0"] + 0.5, B_(s, "look")["t0"] + 1.2)))
    washing_line(c, LINE_X0, LINE_X1, LINE_Y, T, flap=flap)
    pk = pale_amount(s)
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if flap > 0.4 else None)
    shiver = 4 * math.sin(T * 45) if flap > 0.3 else 0
    pose = "both_up" if flap > 0.4 or during(s, "pale") else None
    bruno(c, s, BX + shiver, look=(1, 0) if t < B_(s, "fof")["t0"] else (-1, 0), mood=mood, pose=pose)
    tint_over(c, s, lambda cc, x=BX + shiver, mood=mood, pose=pose: bruno(cc, s, x, look=(1, 0), mood=mood, pose=pose, shadow=False),
              (0.97, 0.97, 0.95), 0.72 * pk)
    kiki(c, s, KX, look=(1, 0))

def white_overlay(c, s):
    t = s.t
    if not (B_(s, "fof")["t0"] <= t < B_(s, "vessels")["t1"] + 0.3): return
    a = win(s, "fof", "vessels")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="FIGHT OR FLIGHT", tagcol=RED)
    # left: skin with a vessel that narrows; right: a muscle that fills up
    sq = ease(prog(t, B_(s, "vessels")["t0"] + 0.4, B_(s, "vessels")["t0"] + 1.6))
    c.rectangle(x0 + 40, y0 + 90, 260, 300); c.set_source_rgba(lerp(0.98, 0.99, sq), lerp(0.74, 0.93, sq), lerp(0.66, 0.88, sq), a); c.fill()
    c.rectangle(x0 + 40, y0 + 90, 260, 300); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for i in range(3):
        yy = y0 + 160 + 80 * i; ww = 26 * (1 - 0.7 * sq)
        c.move_to(x0 + 60, yy); c.curve_to(x0 + 130, yy - 20, x0 + 210, yy + 20, x0 + 280, yy)
        c.set_source_rgba(*RED, a); c.set_line_width(ww); c.stroke()
    label(c, "SKIN", x0 + 170, y0 + 430 - 10, 34, a=a)
    arrow(c, x0 + 320, y0 + 240, x0 + 410, y0 + 240, a=a * sq, col=RED)
    mk = 1 + 0.18 * sq
    c.save(); c.translate(x0 + 520, y0 + 230); c.scale(mk, mk)
    ell(c, 0, 0, 95, 130); c.set_source_rgba(lerp(0.85, 0.92, sq), lerp(0.45, 0.25, sq), lerp(0.45, 0.30, sq), a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for dx in (-40, 0, 40):
        c.move_to(dx, -110); c.line_to(dx, 110); c.set_source_rgba(*INK, 0.3 * a); c.set_line_width(3); c.stroke()
    c.restore()
    label(c, "MUSCLES", x0 + 520, y0 + 420, 34, a=a)

# ---------- 2 frozen with fear (meadow)
HOSEX = 1530
def w_frozen(c, s):
    t = s.t; fr = B_(s, "freeze")
    k = ease(prog(t, fr["t0"], fr["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "hawk")["t0"], B_(s, "hawk")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 40 * k, 1.0 + 0.14 * k)
    if s.seg["key"] == "frozen" and during(s, "freeze"): camx += 0    # a locked-off shot while he's frozen
    return camx, zoom, lambda: _w_frozen(c, s)

def _w_frozen(c, s):
    t = s.t; T = s.T
    hs, sp, fr, rv = B_(s, "hose"), B_(s, "spot"), B_(s, "freeze"), B_(s, "reveal")
    wig = 1.0 if hs["t0"] <= t < fr["t0"] + 0.3 else 0.08
    hose(c, HOSEX, GY - 20, T if wig > 0.5 else 0.4, wig=wig, nozzle=t >= rv["t0"])
    frozen = sp["t0"] <= t < B_(s, "slow")["t1"]
    bx = BX
    if during(s, "brag"): bx = BX + 30 * math.sin(T * 9)
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("shock" if frozen else None)
    if frozen and s.cur["who"] != "bruno":                               # a statue: no breathing, eyes dart only
        IZ.dog(c, bx, GY, s=1.0, t=1.0, mouth=0.0, mood="shock", look=(math.sin(T * 3), 0), pose="up")
        LT.shadow(c, bx, GY + 2, 120, 18)
        if during(s, "freeze"):                                     # frost-blue 'freeze' outline
            a = ease(prog(t, fr["t0"], fr["t0"] + 0.3))
            c.save(); c.set_source_rgba(0.55, 0.80, 1.0, 0.35 * a); c.arc(bx, GY - 190, 250, 0, 2 * math.pi); c.fill(); c.restore()
    else:
        bruno(c, s, bx, look=(1, 0.2), mood=mood, pose="up" if frozen else None)
    kiki(c, s, KX, look=(1, 0))

def frozen_overlay(c, s):
    t = s.t; T = s.T
    hk, sl = B_(s, "hawk"), B_(s, "slow")
    if not (hk["t0"] <= t < sl["t1"] + 0.3): return
    a = win(s, "hawk", "slow")
    x0, y0, w, h = 1180, 250, 660, 440
    if t < sl["t0"]:
        panel(c, x0, y0, w, h, a, tag="WHAT A HUNTER SEES")
        c.save(); c.rectangle(x0 + 8, y0 + 8, w - 16, h - 16); c.clip()
        for i in range(14):                                        # grass
            gx = x0 + 30 + 46 * i; c.move_to(gx, y0 + h - 20); c.line_to(gx + 10, y0 + h - 120 - 30 * (i % 3))
            c.set_source_rgba(0.30, 0.60, 0.30, a); c.set_line_width(10); c.stroke()
        mx = x0 + 160 + 340 * ((t - hk["t0"]) * 0.25 % 1)            # a mouse that moves vs one that keeps still
        for (px, moving) in ((mx, True), (x0 + 470, False)):
            ell(c, px, y0 + h - 70, 34, 22); c.set_source_rgba(0.60, 0.55, 0.52, a); c.fill()
            if moving:
                c.arc(px, y0 + h - 70, 62, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.set_line_width(7); c.stroke()
        c.restore()
        label(c, "MOVING = SPOTTED", x0 + w / 2, y0 + 90, 40, a=a, col=RED)
        label(c, "STILL = HIDDEN", x0 + w / 2, y0 + 140, 40, a=a, col=(0.10, 0.62, 0.30))
    else:
        b = ease(prog(t, sl["t0"] + 0.4, sl["t0"] + 1.2))
        panel(c, x0, y0, w, h, a, tag="YOUR HEART", tagcol=RED)
        per = lerp(0.6, 1.0, b); beat = 1 + 0.1 * max(0, math.sin(T * 2 * math.pi / per))
        c.save(); c.translate(x0 + 170, y0 + 230); c.scale(beat, beat); heart(c, 0, 0, 90, a=a); c.restore()
        c.move_to(x0 + 300, y0 + 230)                               # a heartbeat trace with wider spacing
        for i in range(60):
            xx = x0 + 300 + 5.5 * i; ph = (i * 5.5 / (40 + 30 * b)) % 1
            yy = y0 + 230 - (70 if 0.45 < ph < 0.5 else (-30 if 0.5 <= ph < 0.55 else 0))
            c.line_to(xx, yy)
        c.set_source_rgba(*RED, a); c.set_line_width(5); c.stroke()
        label(c, "SLOWS FOR A MOMENT", x0 + w / 2, y0 + 400, 40, a=a)

# ---------- 3 jump (room)
def w_jump(c, s):
    t = s.t; pp = B_(s, "pop")
    k = ease(prog(t, pp["t0"] + 0.15, pp["t0"] + 0.25)) * (1 - ease(prog(t, pp["t1"], pp["t1"] + 0.6)))
    camx, zoom = cam_base(s, 0, 1.0 + 0.08 * k)
    if pp["t0"] + 0.15 <= t < pp["t0"] + 0.5: camx += 16 * math.sin(t * 80)
    return camx, zoom, lambda: _w_jump(c, s)

def _w_jump(c, s):
    t = s.t; T = s.T
    sn, pp = B_(s, "sneak"), B_(s, "pop")
    hit = pp["t0"] + 0.15
    q = prog(t, hit + 0.05, hit + 0.75)
    jump = -330 * math.sin(math.pi * q) if 0 < q < 1 else 0
    sq = 1 + 0.18 * math.sin(math.pi * 2 * q) if 0 < q < 1 else 1.0
    if during(s, "hop"): jump = -60 * abs(math.sin(T * 6))
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if hit <= t < pp["t1"] else None)
    if t >= hit: bruno(c, s, BX, look=(-1, 0), jump=jump, sq=sq, mood=mood, pose="both_up" if hit <= t < pp["t1"] else None)
    if t < hit:                                                   # Kiki tiptoes behind him with a balloon
        kx = KX if t < sn["t0"] else lerp(KX, BX + 300, ease(prog(t, sn["t0"], sn["t1"] - 0.2)))
        hop = -12 * abs(math.sin(T * 8)) if sn["t0"] <= t < sn["t1"] else 0
        kiki(c, s, kx, look=(-1, 0) if t >= sn["t0"] else (1, 0), flip=t >= sn["t0"], jump=hop, mood="sly",
             pose="up" if t >= sn["t0"] else None)
        if t >= sn["t0"]: balloon(c, kx + 10, GY - 420 + hop, 70)
        bruno(c, s, BX, look=(-1, 0), jump=jump, sq=sq, mood=mood, pose=None)
    else:
        kx = lerp(BX + 300, KX, ease(prog(t, pp["t1"] - 0.6, pp["t1"] + 0.6)))
        kiki(c, s, kx, look=(1, 0) if t >= pp["t1"] else (-1, 0), flip=t < pp["t1"])
        burst(c, BX + 310, GY - 420, t, hit, hit + 0.15, 33, rate=60, col=(0.95, 0.30, 0.40), life=0.5, r=(5, 10))

def jump_overlay(c, s):
    t = s.t
    sc, tm, th = B_(s, "shortcut"), B_(s, "timer"), B_(s, "think")
    if not (sc["t0"] <= t < th["t1"] + 0.3): return
    a = win(s, "shortcut", "think")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE STARTLE REFLEX")
    # ear -> brainstem shortcut -> body ; the slow loop to the thinking brain
    p1 = ease(prog(t, sc["t0"] + 0.4, sc["t0"] + 1.4))
    ell(c, x0 + 90, y0 + 230, 34, 50); c.set_source_rgba(1.0, 0.80, 0.70, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    label(c, "EAR", x0 + 90, y0 + 320, 30, a=a)
    rrect(c, x0 + 250, y0 + 200, 130, 70, 20); c.set_source_rgba(1, 0.86, 0.3, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    label(c, "SHORTCUT", x0 + 315, y0 + 300, 28, a=a)
    arrow(c, x0 + 130, y0 + 235, lerp(x0 + 130, x0 + 245, p1), y0 + 235, a=a * clamp(p1 * 3), col=RED)
    arrow(c, x0 + 385, y0 + 235, lerp(x0 + 385, x0 + 520, p1), y0 + 235, a=a * clamp(p1 * 3 - 1), col=RED)
    label(c, "JUMP!", x0 + 580, y0 + 248, 46, a=a * clamp(p1 * 3 - 2), col=RED)
    if t >= tm["t0"]:
        q = ease(prog(t, tm["t0"] + 0.3, tm["t0"] + 1.0))
        c.move_to(x0 + 60, y0 + 380); c.line_to(x0 + w - 60, y0 + 380); c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        for frac, lab in ((0.12, "BLINK"), (0.30, "JUMP")):
            xx = x0 + 60 + (w - 120) * frac
            c.arc(xx, y0 + 380, 10, 0, 2 * math.pi); c.set_source_rgba(*RED, a * q); c.fill()
            label(c, lab, xx, y0 + 360, 26, a=a * q)
        label(c, "0.1 S", x0 + 60 + (w - 120) * 0.30, y0 + 420, 26, a=a * q)
    if t >= th["t0"]:
        q = ease(prog(t, th["t0"] + 0.2, th["t0"] + 0.9))
        BS.brain_icon(c, x0 + 315, y0 + 110, 0.55, a=a * q)
        xx = x0 + 60 + (w - 120) * 0.8
        c.arc(xx, y0 + 380, 10, 0, 2 * math.pi); c.set_source_rgba(*IZ.TEAL, a * q); c.fill()
        label(c, "\"WHAT WAS THAT?\"", xx - 40, y0 + 360, 26, a=a * q, col=IZ.TEAL)

# ---------- 4 heart in your mouth (dusk, garden shed)
SHEDX = 1560
def w_heart(c, s):
    t = s.t; cr = B_(s, "creak")
    k = ease(prog(t, cr["t0"], cr["t0"] + 1.2)) * (1 - ease(prog(t, B_(s, "xray")["t0"], B_(s, "xray")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 200 * k, 1.0 + 0.12 * k)
    return camx, zoom, lambda: _w_heart(c, s)

def _w_heart(c, s):
    t = s.t; T = s.T
    cr, po = B_(s, "creak"), B_(s, "pound")
    op = ease(prog(t, cr["t0"] + 0.2, cr["t0"] + 1.3))
    shed(c, SHEDX, op)
    if cr["t0"] + 1.2 <= t:                                       # a cat strolls out of the shed
        q = ease(prog(t, cr["t0"] + 1.2, cr["t0"] + 3.4))
        C.cat(c, lerp(SHEDX - 40, SHEDX + 250, q), GY - 6 * abs(math.sin(T * 9)) * (0 < q < 1), 0.7, T, pose="sit", look=(1, 0))
    bx = BX + 120 * ease(prog(t, B_(s, "shed")["t0"] + 0.5, cr["t0"])) - 120 * ease(prog(t, cr["t0"] + 1.2, cr["t0"] + 1.6))
    panic = cr["t0"] + 1.2 <= t < B_(s, "xray")["t0"] + 0.5
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if panic else None)
    bruno(c, s, bx, look=(1, 0), mood=mood, pose="both_up" if panic else None)
    if po["t0"] <= t < po["t1"]:                                  # a pounding heart right at his throat
        k = 1 + 0.18 * max(0, math.sin(T * 14))
        bob = dog_bob(s, mouth(s, "bruno"))
        c.save(); c.translate(bx + 10, GY - 160 + bob); c.scale(k, k); heart(c, 0, 0, 34); c.restore()
    kiki(c, s, KX, look=(1, 0))

def heart_overlay(c, s):
    t = s.t; T = s.T
    xr, bp_, nk = B_(s, "xray"), B_(s, "bpm"), B_(s, "neck")
    if not (xr["t0"] <= t < nk["t1"] + 0.3): return
    a = win(s, "xray", "neck")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHERE YOUR HEART IS", dark=True)
    cx = x0 + 200                                                 # a simple body outline
    c.arc(cx, y0 + 90, 46, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.set_line_width(5); c.stroke()
    c.move_to(cx - 20, y0 + 136); c.line_to(cx - 20, y0 + 170); c.move_to(cx + 20, y0 + 136); c.line_to(cx + 20, y0 + 170); c.stroke()
    rrect(c, cx - 100, y0 + 170, 200, 230, 50); c.stroke()
    bpm = lerp(70, 125, ease(prog(t, bp_["t0"] + 0.8, bp_["t0"] + 3.0))) if t >= bp_["t0"] else 70
    beat = 1 + 0.12 * max(0, math.sin(T * 2 * math.pi * bpm / 60))
    c.save(); c.translate(cx + 20, y0 + 250); c.scale(beat, beat); heart(c, 0, 0, 40, a=a); c.restore()
    if t >= nk["t0"]:                                             # the pulse travels up the neck
        q = ((t - nk["t0"]) * bpm / 60) % 1
        for sx in (-1, 1):
            c.move_to(cx + sx * 12, y0 + 230); c.line_to(cx + sx * 12, y0 + 130); c.set_source_rgba(*RED, a); c.set_line_width(6); c.stroke()
            c.arc(cx + sx * 12, lerp(y0 + 230, y0 + 130, q), 12, 0, 2 * math.pi); c.set_source_rgba(1, 0.86, 0.3, a); c.fill()
    big_text(c, "%d" % round(bpm), x0 + 480, y0 + 250, 140, a=a, fill=(1, 0.86, 0.3), sw=10)
    label(c, "BEATS A MINUTE", x0 + 480, y0 + 320, 34, a=a, col=(1, 1, 1))

# ---------- 5 cold sweat (room)
TUBX = 1560
def w_sweat(c, s):
    t = s.t; su = B_(s, "sweatup")
    k = ease(prog(t, su["t0"], su["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "where")["t0"], B_(s, "where")["t0"] + 0.8)))
    camx, zoom = cam_base(s, -60 * k, 1.0 + 0.14 * k)
    return camx, zoom, lambda: _w_sweat(c, s)

def _w_sweat(c, s):
    t = s.t; T = s.T
    ba, su, st = B_(s, "bath"), B_(s, "sweatup"), B_(s, "stamp")
    if t >= ba["t0"]:
        q = ease(prog(t, ba["t0"] + 0.2, ba["t0"] + 0.9)); bathtub(c, lerp(2300, TUBX, q), GY, 1.0, T)
    scared = su["t0"] <= t < st["t0"] + 0.5
    shiver = 4 * math.sin(T * 45) if scared else 0
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if scared else None)
    bruno(c, s, BX + shiver, look=(1, 0) if t >= ba["t0"] else (-1, 0), mood=mood, pose="both_up" if during(s, "paws") else None)
    if t >= su["t0"]:                                              # sweat drips from his paws, puddles grow
        n = int(clamp((t - su["t0"]) / 1.6) * 6)
        for i, (dx, dy) in enumerate(((-40, -6), (40, -6), (-92, -150), (92, -150), (-60, -6), (60, -6))[:n]):
            ph = ((T * 1.2 + i * 0.37) % 1)
            drop(c, BX + shiver + dx, GY + dy - 20 + 40 * ph, 0.7, a=1 - ph)
        pw = 40 * clamp((t - su["t0"]) / 3.0)
        if pw > 0:
            ell(c, BX, GY + 10, 60 + pw * 2, 10 + pw * 0.2); c.set_source_rgba(0.55, 0.80, 1.0, 0.6); c.fill()
    kiki(c, s, KX, look=(1, 0))

def sweat_overlay(c, s):
    t = s.t; T = s.T
    wh, cl = B_(s, "where"), B_(s, "clammy")
    if not (wh["t0"] <= t < cl["t1"] + 0.3): return
    a = win(s, "where", "clammy")
    x0, y0, w, h = 1180, 250, 660, 440
    if t < cl["t0"]:
        panel(c, x0, y0, w, h, a, tag="STRESS SWEAT")
        for i, (lab, x_) in enumerate((("PAW PADS", x0 + 150), ("HANDS", x0 + 330), ("FEET", x0 + 510))):
            c.arc(x_, y0 + 210, 70, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.85, 0.75, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
            for j in range(3):
                ph = (T * 0.9 + j * 0.33 + i * 0.2) % 1
                drop(c, x_ - 30 + 30 * j, y0 + 290 + 50 * ph, 0.55, a=a * (1 - ph))
            label(c, lab, x_, y0 + 130, 30, a=a)
        label(c, "NERVES SWITCH IT ON", x0 + w / 2, y0 + 410, 38, a=a, col=IZ.TEAL)
    else:
        panel(c, x0, y0, w, h, a, tag="COLD AND CLAMMY")
        q = ease(prog(t, cl["t0"] + 0.3, cl["t0"] + 2.0))
        c.rectangle(x0 + 60, y0 + 160, w - 120, 160)
        c.set_source_rgba(lerp(1.0, 0.80, q), lerp(0.75, 0.88, q), lerp(0.66, 1.0, q), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        for j in range(7): drop(c, x0 + 110 + 75 * j, y0 + 150, 0.5, a=a)
        label(c, "BLOOD LEAVES", x0 + 200, y0 + 380, 32, a=a, col=RED)
        label(c, "SWEAT COOLS", x0 + 470, y0 + 380, 32, a=a, col=(0.20, 0.45, 0.85))
        big_text(c, "BRRR", x0 + w / 2, y0 + 120, 70, a=a * q, fill=(0.60, 0.85, 1.0), sw=8)

# ---------- 6 sleepwalker (room, night)
BEDX = 1560
def w_sleep(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_sleep(c, s)

def sleep_x(s):
    t = s.t; wk, tb = B_(s, "walk"), B_(s, "tobed")
    if t < wk["t0"]: return BEDX - 60
    if t < tb["t0"]: return lerp(BEDX - 60, BX - 140, ease(prog(t, wk["t0"], wk["t0"] + 6.0)))
    return lerp(BX - 140 + (BEDX - 60 - BX + 140) * ease(prog(t, wk["t0"], wk["t0"] + 6.0)) - 0, BEDX - 60, ease(prog(t, tb["t0"], tb["t1"] - 0.3)))

def _w_sleep(c, s):
    t = s.t; T = s.T
    nt, wk, tb, wa = B_(s, "night"), B_(s, "walk"), B_(s, "tobed"), B_(s, "wake")
    bed(c, BEDX)
    asleep = nt["t0"] + 0.4 <= t < wa["t0"]
    walking = wk["t0"] <= t < tb["t1"]
    bx = sleep_x(s)
    bob = -10 * abs(math.sin(T * 3)) if walking else 0
    if asleep and not walking:                                      # dozing on his feet by the bed
        bruno(c, s, bx, look=(-1, 0.4), mood="sad")
        bruno_eyes_glow(c, s, bx, GY + dog_bob(s, 0), shut=True)
    else:
        mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("sad" if walking else None)
        bruno(c, s, bx, look=(-1, 0.4) if walking else (-1, 0), mood=mood, pose="up" if walking else None, jump=bob)
        if walking: bruno_eyes_glow(c, s, bx, GY + bob, shut=True)
    if asleep:
        for i in range(3):
            q = ((t * 0.5 + i / 3) % 1)
            zx, zy = bx + 120 + 40 * i, GY - 330 - 140 * q
            label(c, "Z", zx, zy, 50 + 15 * i, a=1 - q, col=(1, 1, 1))
            lit_later(c, s, lambda cc, d, zx=zx, zy=zy, i=i, q=q: label(cc, "Z", zx, zy, 50 + 15 * i, a=(1 - q) * d, col=(1, 1, 1)))
    kx = KX if t < tb["t0"] else lerp(KX, BEDX - 280, ease(prog(t, tb["t0"], tb["t1"] - 0.3)))
    kiki(c, s, kx, look=(1, 0))
    for sx in (-1, 1): eyes_glow(c, s, kx + sx * 40 * 0.95, GY - 210 * 0.95, 30 * 0.95, (1, 0))

def sleep_overlay(c, s):
    t = s.t
    dp, sf, gd = B_(s, "deep"), B_(s, "safe"), B_(s, "guide")
    if not (dp["t0"] <= t < gd["t1"] + 0.3): return
    a = win(s, "deep", "guide")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="A NIGHT OF SLEEP")
    # a simple hypnogram: deep sleep early in the night, where sleepwalking happens
    pts = [(0, 0.1), (0.08, 0.55), (0.16, 0.95), (0.26, 0.95), (0.33, 0.35), (0.40, 0.15), (0.48, 0.6), (0.56, 0.85),
           (0.63, 0.4), (0.72, 0.15), (0.80, 0.5), (0.88, 0.3), (1.0, 0.1)]
    gx0, gy0, gw, gh = x0 + 70, y0 + 100, w - 140, 220
    p = ease(prog(t, dp["t0"] + 0.3, dp["t0"] + 2.0))
    c.move_to(gx0, gy0 + gh * pts[0][1])
    for u, v in pts[1:]:
        if u > p: break
        c.line_to(gx0 + gw * u, gy0 + gh * v)
    c.set_source_rgba(*IZ.TEAL, a); c.set_line_width(7); c.stroke()
    c.rectangle(gx0 + gw * 0.14, gy0 + gh * 0.8, gw * 0.14, gh * 0.25); c.set_source_rgba(1, 0.86, 0.3, 0.6 * a * p); c.fill()
    label(c, "DEEP SLEEP", gx0 + gw * 0.21, gy0 + gh + 50, 30, a=a * p)
    label(c, "AWAKE", gx0 - 6, gy0 - 14, 24, a=a); label(c, "BEDTIME", gx0 + 50, y0 + h - 20, 24, a=a); label(c, "MORNING", gx0 + gw - 50, y0 + h - 20, 24, a=a)
    if t >= sf["t0"]:
        q = back(prog(t, sf["t0"] + 0.3, sf["t0"] + 0.7))
        c.save(); c.translate(x0 + w - 110, y0 + 120); c.scale(max(q, 1e-3), max(q, 1e-3))
        c.arc(0, 0, 48, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.62, 0.30, a); c.fill()
        c.move_to(-20, 2); c.line_to(-4, 18); c.line_to(22, -16); c.set_source_rgba(1, 1, 1, a); c.set_line_width(10); c.stroke(); c.restore()

# ---------- 7 white hair overnight (room, mirror + flour)
MIRX = 1600
def w_hair(c, s):
    t = s.t; mi = B_(s, "mirror")
    k = ease(prog(t, mi["t0"], mi["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "strand")["t0"], B_(s, "strand")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 180 * k, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_hair(c, s)

def _w_hair(c, s):
    t = s.t; T = s.T
    mi, fl, st = B_(s, "mirror"), B_(s, "flour"), B_(s, "stamp")
    mirror(c, MIRX, GY - 330)
    flour_bag(c, MIRX - 260, GY, tip=ease(prog(t, mi["t0"] + 0.1, mi["t0"] + 0.4)))
    if t >= mi["t0"] + 0.3: ell(c, MIRX - 150, GY + 4, 120, 16); c.set_source_rgb(0.97, 0.96, 0.93); c.fill()
    bx = BX + 220 * ease(prog(t, mi["t0"], mi["t0"] + 0.8))
    floured = 0.85 * ease(prog(t, mi["t0"] + 0.3, mi["t0"] + 0.6)) * (1 - ease(prog(t, st["t0"], st["t0"] + 1.0)))
    if mi["t0"] + 0.2 <= t < mi["t0"] + 1.6:
        burst(c, bx, GY - 200, t, mi["t0"] + 0.25, mi["t0"] + 0.55, 71, rate=70, col=(0.98, 0.97, 0.94), life=1.0, r=(8, 18))
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("shock" if mi["t0"] + 0.6 <= t < fl["t1"] else None)
    pose = "both_up" if during(s, "whitefur") else None
    look = (1, 0) if mi["t0"] <= t < fl["t0"] else (-1, 0)
    bruno(c, s, bx, look=look, mood=mood, pose=pose)
    tint_over(c, s, lambda cc, x=bx: bruno(cc, s, x, look=look, mood=mood, pose=pose, shadow=False), (0.98, 0.97, 0.94), floured)
    if t >= mi["t0"] + 0.4:                                        # his reflection, also white
        c.save(); ell(c, MIRX, GY - 330, 122, 182); c.clip()
        c.translate(MIRX, GY - 150); c.scale(-0.6, 0.6)
        IZ.dog(c, 0, 0, s=1.0, t=T, mood=mood or "shock", look=(1, 0), pose="rest")
        c.set_source_rgba(0.98, 0.97, 0.94, floured * 0.75); c.paint(); c.restore()
    kiki(c, s, KX, look=(1, 0))

def hair_overlay(c, s):
    t = s.t
    sd, mc = B_(s, "strand"), B_(s, "mice")
    if not (sd["t0"] <= t < mc["t1"] + 0.3): return
    a = win(s, "strand", "mice")
    x0, y0, w, h = 1180, 250, 660, 440
    if t < mc["t0"]:
        panel(c, x0, y0, w, h, a, tag="ONE HAIR")
        top = y0 + 270
        c.rectangle(x0 + 30, top, w - 60, h - (top - y0) - 30); c.set_source_rgba(1.0, 0.85, 0.75, a); c.fill()
        c.move_to(x0 + 30, top); c.line_to(x0 + w - 30, top); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.move_to(x0 + w / 2, top + 100); c.line_to(x0 + w / 2, y0 + 70); c.set_source_rgba(*IZ.BROWN, a); c.set_line_width(14); c.set_line_cap(1); c.stroke()
        ell(c, x0 + w / 2, top + 110, 26, 36); c.set_source_rgba(0.85, 0.55, 0.45, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        for dx in (-16, 16):
            c.arc(x0 + w / 2 + dx, top + 120, 9, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.22, 0.15, a); c.fill()
        label(c, "DEAD HAIR", x0 + w / 2 + 160, y0 + 160, 34, a=a)
        label(c, "COLOUR CELLS", x0 + w / 2 + 170, top + 130, 30, a=a, col=RED)
    else:
        panel(c, x0, y0, w, h, a, tag="2020: MICE AND STRESS")
        q = ease(prog(t, mc["t0"] + 0.5, mc["t0"] + 3.0))
        for i, (lab, gx) in enumerate((("BEFORE", x0 + 170), ("AFTER STRESS", x0 + 490))):
            g = q if i == 1 else 0.0
            ell(c, gx, y0 + 230, 110, 70); c.set_source_rgba(lerp(0.25, 0.72, g), lerp(0.22, 0.72, g), lerp(0.22, 0.74, g), a); c.fill_preserve()
            c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
            c.arc(gx + 80, y0 + 180, 26, 0, 2 * math.pi); c.set_source_rgba(lerp(0.25, 0.72, g), lerp(0.22, 0.72, g), lerp(0.22, 0.74, g), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
            c.arc(gx + 100, y0 + 215, 6, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
            label(c, lab, gx, y0 + 350, 32, a=a)
        label(c, "NEW HAIR GREW GREY", x0 + w / 2, y0 + 410, 36, a=a * q, col=IZ.TEAL)

# ---------- 8 hiccups (meadow)
BUSH2 = 1620
def w_hiccup(c, s):
    t = s.t; bo = B_(s, "boo")
    k = ease(prog(t, bo["t0"] + 0.4, bo["t0"] + 0.6)) * (1 - ease(prog(t, bo["t1"], bo["t1"] + 0.8)))
    camx, zoom = cam_base(s, 0, 1.0 + 0.10 * k)
    return camx, zoom, lambda: _w_hiccup(c, s)

def _w_hiccup(c, s):
    t = s.t; T = s.T
    hs, bo, h2, h3 = B_(s, "hics"), B_(s, "boo"), B_(s, "hic2"), B_(s, "hic3")
    bush(c, BUSH2, 10 * math.sin(T * 40) if bo["t0"] <= t < bo["t0"] + 0.5 else 0)
    hit = bo["t0"] + 0.6
    q = prog(t, hit, hit + 0.7)
    jump = -260 * math.sin(math.pi * q) if 0 < q < 1 else 0
    hicj = 0
    for t0 in (hs["t1"] - 0.4, h2["t0"] + 0.6, h3["t1"] - 0.4):
        hq = prog(t, t0, t0 + 0.25)
        if 0 < hq < 1: hicj = -30 * math.sin(math.pi * hq)
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if hit <= t < bo["t1"] else ("sad" if t >= h2["t0"] else None))
    bruno(c, s, BX, look=(1, 0), jump=jump + hicj, mood=mood, pose="both_up" if hit <= t < bo["t1"] else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    hics_at(c, s, (hs["t1"] - 0.4, h2["t0"] + 0.6, h3["t1"] - 0.4), BX + 80, GY - 360 + bob)
    if t < bo["t0"]:
        kiki(c, s, KX, look=(1, 0), pose="chin" if during(s, "hics") else None)
    elif t < bo["t1"] + 0.6:                                         # Kiki bursts out of the bush, wings wide
        pq = back(prog(t, bo["t0"] + 0.3, bo["t0"] + 0.6))
        kiki(c, s, BUSH2 - 60, y=GY - 120 * pq, look=(-1, 0), flip=True, pose="both_up", mood="excited")
    else:
        kx = lerp(BUSH2 - 60, KX, ease(prog(t, bo["t1"] + 0.6, bo["t1"] + 1.4)))
        kiki(c, s, kx, look=(1, 0))

def hiccup_overlay(c, s):
    t = s.t; T = s.T
    dg, sn, cu = B_(s, "diaphragm"), B_(s, "snap"), B_(s, "cures")
    if not (dg["t0"] <= t < sn["t1"] + 0.3) and not (cu["t0"] <= t < cu["t1"] + 0.3): return
    x0, y0, w, h = 1180, 250, 660, 440
    if t < cu["t0"]:
        a = win(s, "diaphragm", "snap")
        panel(c, x0, y0, w, h, a, tag="WHAT A HICCUP IS")
        tw = max(0, math.sin(T * 5)) ** 8                          # a twitch every so often
        for sx in (-1, 1):                                          # lungs
            ell(c, x0 + 200 + sx * 70, y0 + 210 + 10 * tw, 60, 100 + 10 * tw); c.set_source_rgba(1.0, 0.66, 0.70, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        c.move_to(x0 + 80, y0 + 330 - 30 * tw); c.curve_to(x0 + 150, y0 + 260 + 20 * tw, x0 + 250, y0 + 260 + 20 * tw, x0 + 320, y0 + 330 - 30 * tw)
        c.set_source_rgba(*RED, a); c.set_line_width(14); c.stroke()
        label(c, "DIAPHRAGM", x0 + 200, y0 + 400, 32, a=a, col=RED)
        if t >= sn["t0"]:                                           # the vocal cords snapping shut
            q = ease(prog(t, sn["t0"] + 0.3, sn["t0"] + 0.9)); cl = tw
            for sx in (-1, 1):
                c.move_to(x0 + 500, y0 + 120); c.line_to(x0 + 500 + sx * 70 * (1 - cl), y0 + 300)
                c.set_source_rgba(0.85, 0.40, 0.45, a * q); c.set_line_width(16); c.set_line_cap(1); c.stroke()
            label(c, "VOCAL CORDS", x0 + 500, y0 + 360, 30, a=a * q)
            if cl > 0.5: big_text(c, "HIC!", x0 + 500, y0 + 90, 60, a=a * q, fill=RED, sw=6)
    else:
        a = win(s, "cures")
        panel(c, x0, y0, w, h, a, tag="HICCUP CURES")
        for i, lab in enumerate(("A BIG SCARE", "HOLD YOUR BREATH", "SIP COLD WATER")):
            yy = y0 + 120 + 100 * i
            c.arc(x0 + 80, yy - 12, 30, 0, 2 * math.pi); c.set_source_rgba(0.98, 0.70, 0.25, a); c.fill()
            label(c, "?", x0 + 80, yy + 2, 40, a=a, col=(1, 1, 1))
            c.select_font_face("Anton"); c.set_font_size(44); c.move_to(x0 + 140, yy + 4); c.set_source_rgba(*INK, a); show(c, lab)
        label(c, "NO GOOD PROOF", x0 + w / 2, y0 + 420, 38, a=a, col=RED)

# ---------- 9 dogs smell fear (day)
def w_nose(c, s):
    t = s.t; sn = B_(s, "sniff")
    k = ease(prog(t, sn["t0"], sn["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "study")["t0"], B_(s, "study")["t0"] + 0.8)))
    camx, zoom = cam_base(s, -180 * k, 1.0 + 0.16 * k)
    return camx, zoom, lambda: _w_nose(c, s)

def _w_nose(c, s):
    t = s.t; T = s.T
    sn, ac, sw = B_(s, "sniff"), B_(s, "accuse"), B_(s, "sandwich")
    close = ease(prog(t, sn["t0"], sn["t0"] + 0.6)) * (1 - ease(prog(t, ac["t1"], ac["t1"] + 0.6)))
    bx = lerp(BX, KX + 260, close)
    bruno(c, s, bx, look=(-1, 0), pose="up" if during(s, "accuse") else None)
    if during(s, "sniff") or during(s, "sandwich"):                  # sniff lines
        for i in range(3):
            q = ((T * 2 + i / 3) % 1)
            c.move_to(bx - 150 - 60 * q, GY - 240 - 20 * i); c.curve_to(bx - 170 - 60 * q, GY - 260 - 20 * i, bx - 190 - 60 * q, GY - 220 - 20 * i, bx - 210 - 60 * q, GY - 240 - 20 * i)
            c.set_source_rgba(*INK, 1 - q); c.set_line_width(4); c.stroke()
    kiki(c, s, KX, look=(1, 0), mood="sly" if close > 0.5 and s.cur["who"] != "kiki" else None)
    if t >= sw["t0"] - 0.3: sandwich(c, KX + 120, GY - 140, 0.8)

def nose_overlay(c, s):
    t = s.t
    sd, pk = B_(s, "study"), B_(s, "pick")
    if not (sd["t0"] <= t < pk["t1"] + 0.3): return
    a = win(s, "study", "pick")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="2022: BELFAST STUDY")
    p = ease(prog(t, sd["t0"] + 0.5, sd["t0"] + 1.5))
    rrect(c, x0 + 60, y0 + 70, 220, 120, 14); c.set_source_rgba(1, 1, 1, a * p); c.fill_preserve(); c.set_source_rgba(*INK, a * p); c.set_line_width(4); c.stroke()
    label(c, "17 x 24 = ?", x0 + 170, y0 + 145, 40, a=a * p)
    label(c, "A HARD MATHS TEST", x0 + 170, y0 + 225, 26, a=a * p)
    glow = ease(prog(t, pk["t0"] + 1.0, pk["t0"] + 1.6)) if t >= pk["t0"] else 0
    sample_jar(c, x0 + 400, y0 + 220, "BEFORE", (0.55, 0.80, 1.0), a=a * p)
    sample_jar(c, x0 + 560, y0 + 220, "AFTER", (1.0, 0.55, 0.40), a=a * p, glow=glow)
    if t >= pk["t0"]:
        q = ease(prog(t, pk["t0"] + 0.3, pk["t0"] + 2.2))
        big_text(c, "%d%%" % round(94 * q), x0 + w / 2, y0 + 380, 96, a=a, fill=(1, 0.86, 0.3), sw=9)
        label(c, "OF THE TIME", x0 + w / 2, y0 + 420, 28, a=a)

# ---------- outro (meadow)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    nh = B_(s, "nohic")
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else None
    bruno(c, s, BX, look=(-1, 0), mood=mood, pose="both_up" if during(s, "nohic") else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    bf = B_(s, "board_fill"); cta = B_(s, "cta")
    hics_at(c, s, (bf["t0"] + 1.0, bf["t0"] + 3.4, cta["t0"] + 2.0), BX + 80, GY - 360 + bob)
    if t >= nh["t0"]:
        a = ease(prog(t, nh["t0"] + 0.2, nh["t0"] + 0.6))
        for i in range(6):
            ang = T * 2 + i * math.pi / 3
            c.arc(BX + 200 * math.cos(ang), GY - 220 + 120 * math.sin(ang), 8, 0, 2 * math.pi); c.set_source_rgba(1, 0.86, 0.3, a); c.fill()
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
    sub_text(c, NEXT_TEASE, W / 2, 580, 54, a=ease(prog(s.t, bt["t0"] + 1.0, bt["t0"] + 1.5)), fill=(1.0, 0.86, 0.3))

WORLD = {"intro": w_intro, "white": w_white, "frozen": w_frozen, "jump": w_jump, "heart": w_heart, "sweat": w_sweat,
         "sleep": w_sleep, "hair": w_hair, "hiccup": w_hiccup, "nose": w_nose, "outro": w_outro}

def scary_overlays(c, s):
    f = {"white": white_overlay, "frozen": frozen_overlay, "jump": jump_overlay, "heart": heart_overlay, "sweat": sweat_overlay,
         "sleep": sleep_overlay, "hair": hair_overlay, "hiccup": hiccup_overlay, "nose": nose_overlay}.get(s.seg["key"])
    if f: f(c, s)

# ================================================================== thumbnail
def thumbnail(env):
    """A pale-white Bruno, eyes huge, in front of a billowing 'ghost' sheet at dusk: WHITE AS A SHEET?"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "dusk", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    washing_line(c, 1150, 1850, 380, 0.7, flap=1.0)
    bx = 1180
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="panic", look=(1, -0.2), pose="both_up")
    m = c.get_matrix()
    c.restore()
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp); tc.set_matrix(m)
    IZ.dog(tc, bx, GY, s=1.0, t=T, mood="panic", look=(1, -0.2), pose="both_up")
    c.set_source_rgba(0.97, 0.97, 0.95, 0.72); c.mask_surface(tmp, 0, 0)
    E.paint_layer(c, "dusk", "front", camx, zoom)
    big_text(c, "WHITE AS", 520, 290, 180, fill=(1, 1, 1), sw=20)
    big_text(c, "A SHEET?!", 520, 480, 190, fill=(1, 0.86, 0.3), sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 SCARY SAYINGS TESTED", 0, 0, 60, fill=(0.60, 0.85, 1.0), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("AS WHITE AS A SHEET?", "sheet"), ("FROZEN WITH FEAR?", "hose"), ("HEART IN YOUR MOUTH?", "heart"),
             ("NEVER WAKE A SLEEPWALKER?", "sleep"), ("WHITE HAIR OVERNIGHT?", "hair"), ("DOGS SMELL FEAR?", "nose")]
E.MONTAGE_ART = montage_scary
E.TITLE_SUB = "Scary sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = scary_overlays
E.FRAME_FILTER = scary_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "hic1", "eyes", "lights", "montage", "title", "card", "guess", "flap", "pale", "fof", "vessels", "stamp",
             "idiom", "hose", "spot", "freeze", "hawk", "slow", "reveal", "sneak", "pop", "shortcut", "timer", "think", "creak",
             "pound", "xray", "bpm", "neck", "bath", "sweatup", "paws", "where", "clammy", "night", "walk", "deep", "safe", "guide",
             "tobed", "wake", "mirror", "whitefur", "flour", "strand", "mice", "hics", "boo", "hic2", "diaphragm", "snap", "cures",
             "sniff", "accuse", "study", "pick", "sandwich", "board_fill", "nohic", "end")
E.TEXTS = dict(
    title="Can Fear Really Turn You White as a Sheet? Scary Sayings Put to the Test 😱",
    hook=("Can a fright really turn you as white as a sheet? Is it dangerous to wake a sleepwalker? Can dogs smell fear? "
          "Kiki and Bruno put nine famous scary sayings to the test, and learn what each saying really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: the fight-or-flight response and pale skin, the freeze response and the brief slowing of the heart "
           "(Roelofs et al. 2010; Hagenaars et al. 2014), the acoustic startle reflex, heart rate under adrenaline, stress sweating "
           "(and dogs' paw-pad sweat glands), sleepwalking in deep sleep (NHS advice: gently guide the person back to bed), "
           "stress and grey hair in mice (Zhang et al., Nature 2020), what a hiccup is, and dogs telling stress samples apart "
           "(Wilson et al., PLOS ONE 2022)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #fear",
    tags=["idiom zoo", "scary sayings", "fear facts", "idioms", "english idioms", "learn english", "white as a sheet",
          "frozen with fear", "jump out of your skin", "heart in your mouth", "cold sweat", "wake a sleepwalker",
          "hair turned white overnight", "hiccup cures", "can dogs smell fear", "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
