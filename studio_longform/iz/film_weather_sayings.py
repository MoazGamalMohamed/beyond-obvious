# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #3 - "It Really Rained Fish! Weather Sayings Put to the Test" (1920x1080, 30 fps).

Same engine and look as films #1 and #2 (film_animal_sayings.py); this file supplies the script, scenes, props and texts.
Shared props come from film_body_sayings.py.

Facts used (kept conservative):
 1 Animals can fall from the sky: strong winds such as waterspouts can lift small fish and frogs and drop them far away;
   small fish fell on Lajamanu in the Australian desert in 2010.                                     -> TRUE
 2 Lightning strikes the same place again: the Empire State Building is hit about 20-25 times a year;
   lightning favours tall, pointed objects (never shelter under a lone tree).                        -> MYTH
 3 Counting from flash to thunder: sound travels ~343 m/s, about 3 s per km (light arrives at once).  -> TRUE
 4 Clouds are not light: an ordinary cumulus cloud holds roughly 500 tonnes of water (USGS estimate), about the
   weight of 100 elephants; the droplets are tiny, spread out, and held up by rising air.             -> MYTH
 5 Silver lining: when the sun is behind a cloud, light through its thin edges lights them up.        -> MOSTLY TRUE
 6 Red sky at night: in the mid-latitudes weather usually moves west to east; a red sunset means clear air to the west,
   so fair weather often follows.                                                                     -> MOSTLY TRUE
 7 Frying an egg on the ground: hot pavement reaches about 60 C; egg white needs about 62-65 C to start setting and the
   cold egg cools the spot it sits on.                                                                -> MOSTLY MYTH
 8 The end of the rainbow: a rainbow is light bent and reflected in raindrops at about 42 degrees around the point
   opposite the sun; it moves with you, and from a plane it can be a full circle.                     -> MYTH
 9 No two snowflakes are alike: complex crystals grow along their own paths; in 1988 Nancy Knight found two simple
   crystals that looked identical.                                                                    -> MOSTLY TRUE

  python film_weather_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, P_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, drop, sun, ball, food

SLUG = "IdiomZoo_Weather_Sayings_Put_to_the_Test"

SEGMENTS = [
    dict(key="intro", set="river", music="Monkeys_Spinning_Monkeys", chapter="Is it true?", beats=[
        A("open", 0.9),
        B("It's raining cats and dogs! Quick, Kiki, I'm going to catch a puppy!", "excited", act="catch", pad=0.1),
        A("fishfall", 1.5),
        K("Bruno. That's a fish.", "sly", pad=0.3),
        B("It's raining fish?", "shock", pad=0.3),
        K("Believe it or not, that has really happened. Today, we're putting nine famous weather sayings to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="animals", set="river", music="Monkeys_Spinning_Monkeys", n=1, chapter="1. It can rain animals",
         saying="IT CAN RAIN ANIMALS", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. Animals can fall from the sky like rain. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! A fish just landed on my head!", "excited", pad=0.2),
        K("And you're right. It has rained fish and frogs many times. Here's how.", "happy", act="spout_in", pad=0.1),
        A("spout", 2.6),
        K("A strong spinning wind over a lake or the sea, called a waterspout, can suck up water, and small fish or frogs with it.",
          "wise", act="lift", chip="WATERSPOUT"),
        K("The wind carries them a long way, and then drops them, sometimes on a town miles away.", "happy", act="carry"),
        K("In twenty ten, small fish fell from the sky onto a town in the middle of the Australian desert.", "wise",
          act="desert", chip="2010: FISH FELL ON A DESERT TOWN"),
        K("Some of the fish were still alive when they landed! And it wasn't even the first time it had happened there.", "happy",
          chip="SOME WERE STILL ALIVE"),
        B("So I really could catch a frog in my umbrella!", "excited", act="frog", pad=0.6),
        K("It's rare, but real. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("But cats and dogs? Never. When it's raining cats and dogs, it's just raining very, very hard.", "sly", act="idiom",
          idiom=("raining cats and dogs", "raining very hard")),
        A("out", 0.9),
    ]),
    dict(key="lightning", set="dusk", music="Investigations", n=2, chapter="2. Lightning never strikes twice",
         saying="LIGHTNING NEVER STRIKES THE SAME PLACE TWICE", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number two. Lightning never strikes the same place twice. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        A("strike1", 1.4),
        B("True! Lightning just hit that tree, so now it's the safest spot in the whole world!", "excited", act="hug", pad=0.2),
        K("Bruno, get away from that tree. Right now!", "panic", act="run", pad=0.2),
        A("strike2", 1.6),
        B("It hit the same tree again!", "shock"),
        K("And a bolt of lightning is about five times hotter than the surface of the Sun.", "wise",
          chip="5 TIMES HOTTER THAN THE SUN'S SURFACE"),
        K("Lightning loves tall, pointy things. The Empire State Building in New York gets hit about twenty times every year.",
          "wise", act="tower", chip="HIT ABOUT 20 TIMES A YEAR"),
        K("People can be hit more than once, too. A park ranger in America, Roy Sullivan, was struck seven times, and survived every one!",
          "happy", chip="ROY SULLIVAN: STRUCK 7 TIMES"),
        K("And in a storm, never shelter under a tree. Go inside a building, or a car.", "wise", act="safe",
          chip="IN A STORM: GO INSIDE"),
        B("Got it. No more hugging trees in storms.", "sad", pad=0.2),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("When people say lightning never strikes twice, they mean a rare bad thing won't happen to you again.", "wise",
          act="idiom", idiom=("lightning never strikes twice", "a rare bad thing won't happen again")),
        A("out", 0.9),
    ]),
    dict(key="thunder", set="dusk", music="Investigations", n=3, chapter="3. Count to the thunder",
         saying="COUNTING TO THE THUNDER TELLS YOU HOW FAR AWAY THE STORM IS", board="COUNTING TO THE THUNDER TELLS HOW FAR THE STORM IS",
         verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. Counting from the flash to the thunder tells you how far away the storm is. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Thunder and lightning happen at the same time. Everybody knows that.", "happy", pad=0.1),
        A("flash", 0.6),
        K("Count with me.", "happy", act="count_k", pad=0.1),
        B("One. Two. Three. Four. Five. Six.", "excited", act="count", pad=0.0),
        A("boom", 1.4),
        K("They do happen at the same time. But light reaches you almost instantly, and sound is slow.", "wise",
          act="race", chip="LIGHT IS FAST, SOUND IS SLOW"),
        K("Sound takes about three seconds to travel one kilometre. Six seconds means the storm is about two kilometres away.",
          "wise", act="km", chip="3 SECONDS = ABOUT 1 KILOMETRE"),
        K("If you use miles, it's about five seconds for every mile.", "happy", chip="5 SECONDS = ABOUT 1 MILE"),
        B("So I can measure a storm with my own ears!", "excited"),
        K("You can. Try it next time there's a storm. True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("And if the thunder comes very quickly after the flash, the storm is close, so stay indoors.", "wise", act="after"),
        A("out", 0.9),
    ]),
    dict(key="clouds", set="day", music="Quirky_Dog", n=4, chapter="4. Clouds are light as a feather",
         saying="CLOUDS ARE LIGHT AS A FEATHER", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. Clouds are as light as a feather. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! They're fluffy, like pillows. I'm going to bounce on that one.", "excited", act="jump", pad=0.1),
        A("fall", 1.6),
        B("I went right through it! And now I'm all wet.", "sad", act="wet"),
        K("That's because a cloud is made of tiny drops of water. And there are a lot of them.", "wise", act="drops",
          chip="CLOUDS ARE MADE OF WATER DROPS"),
        K("An ordinary fluffy cloud can hold about five hundred tonnes of water. That's as heavy as about a hundred elephants!",
          "wise", act="weigh", chip="ABOUT 500 TONNES = 100 ELEPHANTS"),
        B("Then why doesn't it fall on my head?", "shock"),
        K("The drops are tiny and spread out over a huge space, and rising warm air holds them up.", "happy", act="float",
          chip="RISING AIR HOLDS THEM UP"),
        K("But when the drops bump together and grow too big and heavy, the air can't hold them anymore. And that's rain!", "wise",
          chip="BIG DROPS FALL AS RAIN"),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So when someone has their head in the clouds, they're daydreaming, and not paying attention.", "wise",
          act="idiom", idiom=("head in the clouds", "daydreaming, not paying attention")),
        A("out", 0.9),
    ]),
    dict(key="silver", set="meadow", music="Wallpaper", n=5, chapter="5. Every cloud has a silver lining",
         saying="EVERY CLOUD HAS A SILVER LINING", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number five. Every cloud has a silver lining. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! That cloud just covered the sun, and ruined my sunbathing.", "sad", act="cover", pad=0.2),
        K("Look at its edges.", "sly", act="look", pad=0.3),
        A("glow", 1.6),
        B("It's glowing! Like it's made of silver!", "shock"),
        K("When the sun is right behind a cloud, sunlight shines through its thin edges, and lights them up.", "wise",
          act="explain", chip="SUNLIGHT THROUGH THE THIN EDGES"),
        K("So you see a bright, silvery line all around it.", "happy"),
        K("But only when the sun is behind it. Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("Every cloud has a silver lining means there's something good, even in a bad situation.", "wise", act="idiom",
          idiom=("every cloud has a silver lining", "there's something good in every bad situation")),
        B("The good part is, I'm not sunburnt.", "happy", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="redsky", set="dusk", music="Life_of_Riley", n=6, chapter="6. Red sky at night",
         saying="RED SKY AT NIGHT MEANS GOOD WEATHER TOMORROW", board="A RED SUNSET MEANS GOOD WEATHER TOMORROW",
         verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number six. Red sky at night, shepherd's delight. A red sunset means good weather tomorrow. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("The sky is red? Is it on fire? I'll get some water!", "panic", act="bucket", pad=0.1),
        A("splash", 1.3),
        K("It's not on fire, Bruno. The sun sets in the west, so its light shines through the air to the west of us.",
          "wise", act="west", chip="THE SUN SETS IN THE WEST"),
        K("A red sunset usually means that air is clear and dry. And in many places, the weather moves from west to east.",
          "wise", act="move", chip="WEATHER OFTEN MOVES WEST TO EAST"),
        K("So that clear, dry air is often coming our way tomorrow.", "happy", act="tomorrow"),
        B("So the sky is telling us the weather!", "excited"),
        K("Often, but not always, and not everywhere. Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("The old saying goes on: red sky in the morning, shepherd's warning. That one can mean rain is on the way.", "wise",
          act="idiom", idiom=("red sky at night, shepherd's delight", "a red sunset often means fine weather tomorrow", "PROVERB")),
        A("out", 0.9),
    ]),
    dict(key="egg", set="day", music="Fluffing_a_Duck", n=7, chapter="7. Hot enough to fry an egg",
         saying="IT CAN GET HOT ENOUGH TO FRY AN EGG ON THE GROUND", board="HOT ENOUGH TO FRY AN EGG ON THE GROUND",
         verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number seven. On a very hot day, you can fry an egg on the ground. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Today is so hot. Watch, breakfast is served!", "excited", act="crack", pad=0.1),
        A("wait", 2.4),
        B("It's just sitting there. Being runny.", "sad", act="runny"),
        K("On a very hot day, the ground can reach about sixty degrees. But egg white needs around sixty-five degrees to cook.",
          "wise", act="thermo", chip="GROUND: ABOUT 60 °C   EGG: ABOUT 65 °C"),
        K("And the cold egg cools down the spot it sits on.", "happy", act="cool", chip="THE EGG COOLS THE GROUND"),
        B("So I'd need a frying pan after all.", "sad"),
        K("Or a dark metal car bonnet in the sun, which can get hotter. But on the ground? Mostly myth!", "happy",
          act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So when it's hot enough to fry an egg, it's really, really hot.", "wise", act="idiom",
          idiom=("hot enough to fry an egg", "extremely hot")),
        A("out", 0.9),
    ]),
    dict(key="rainbow", set="meadow", music="Carefree", n=8, chapter="8. A pot of gold at the end of the rainbow",
         saying="THERE'S A POT OF GOLD AT THE END OF THE RAINBOW", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight. There's a pot of gold at the end of the rainbow. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! And I'm going to get there first. Wait for me, gold!", "excited", act="chase", pad=0.1),
        A("run", 2.4),
        B("Every time I run, the rainbow moves away!", "shock", act="puff"),
        K("A rainbow isn't a thing in one place. It's sunlight, bent and bounced around inside millions of raindrops.",
          "wise", act="drop", chip="SUNLIGHT INSIDE RAINDROPS"),
        K("You only see it at one special angle, with the sun behind you. So when you move, your rainbow moves with you.",
          "wise", act="angle", chip="IT MOVES WITH YOU"),
        K("That means the person standing next to you sees light from different raindrops. Everyone sees their very own rainbow!",
          "happy", chip="EVERYONE SEES THEIR OWN RAINBOW"),
        K("And from an aeroplane, you can sometimes see the whole thing. A rainbow is really a circle!", "happy",
          act="circle", chip="A RAINBOW IS A CIRCLE"),
        B("A circle has no end. So there's no pot of gold!", "sad"),
        K("Myth, busted!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("That's why chasing rainbows means trying to get something you can never reach.", "wise", act="idiom",
          idiom=("chasing rainbows", "trying to get something you can never reach")),
        A("out", 0.9),
    ]),
    dict(key="snow", set="snow", music="Carefree", n=9, chapter="9. No two snowflakes are alike",
         saying="NO TWO SNOWFLAKES ARE ALIKE", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. No two snowflakes are alike. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I've caught a hundred snowflakes on my tongue, and they all taste the same.", "happy", act="tongue", pad=0.2),
        K("Let's look closer.", "sly", act="lens", pad=0.3),
        A("zoom", 1.6),
        B("They're all different!", "shock"),
        K("Every snowflake grows its own way as it falls, through air that keeps changing, colder, warmer, wetter, drier.",
          "wise", act="grow", chip="EACH ONE GROWS ITS OWN WAY"),
        K("But they all have one thing in common. Every snowflake has six sides, because of the way water freezes.", "happy",
          chip="ALWAYS SIX SIDES"),
        K("So big, fancy snowflakes are almost never the same.", "happy"),
        K("But scientists once found two tiny, simple ones that looked like twins. Mostly true!", "happy",
          act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So the next snowflake you catch is almost certainly one of a kind.", "wise", act="after"),
        B("Then I'd better not eat this one.", "happy", pad=0.4),
        A("out", 0.9),
    ]),
    dict(key="outro", set="river", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's two true, three myths, three mostly true, and one mostly myth. How many did you guess right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all nine right!", "excited"),
        K("Bruno. You got one.", "sly", pad=0.3),
        B("One? At least it isn't raining fish anymore.", "sad", act="last", pad=0.2),
        A("fish_end", 1.6),
        A("end", 3.4),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("splash", 0.2, 0.7)], "catch": [("swish", -0.4, None)],
    "fishfall": [("whoosh", 0.0, 0.5), ("splat", 0.55, None), ("boing", 0.6, 0.5)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "spout": [("whoosh", 0.2, 1.2), ("whoosh", 1.2, 1.2)], "carry": [("whoosh", 0.3, 0.8)], "desert": [("plop", 0.6, None), ("plop", 1.0, None), ("plop", 1.3, None)],
    "frog": [("plop", -0.5, None), ("boing", -0.4, 0.4)],
    "strike1": [("thunder", 0.15, None)], "strike2": [("thunder", 0.4, None)], "run": [("whoosh", -0.6, 0.5)],
    "tower": [("pop", 0.3, 0.3)], "safe": [("pop", 0.3, 0.3)],
    "flash": [("ding", 0.0, None)], "count": [("tick2", 0.0, None)], "boom": [("thunder", 0.0, None)], "race": [("whoosh", 0.4, 0.6)],
    "jump": [("boing", -0.5, 0.5)], "fall": [("whoosh", 0.0, 0.6), ("splash", 1.1, 0.6)], "weigh": [("bump", 1.0, None)],
    "glow": [("sparkle", 0.2, 0.8)],
    "bucket": [("whoosh", -0.3, 0.4)], "splash": [("splash", 0.4, 0.8)],
    "crack": [("crunch", -0.3, None)], "wait": [("crickets", 0.3, None)],
    "chase": [("whoosh", -0.2, 0.4)], "run": [("gallop", 0.0, 2.2)], "circle": [("sparkle", 0.5, 0.8)],
    "zoom": [("sparkle", 0.2, 0.8)], "lens": [("pop", -0.3, 0.3)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "fish_end": [("whoosh", 0.3, 0.5), ("splat", 0.85, None), ("boing", 0.9, 0.5)], "end": [("ding", 0.2, None)],
}
# 'run' is used twice above (lightning + rainbow): keep both cue lists
CUES["run"] = [("whoosh", -0.6, 0.5), ("gallop", 0.0, 2.2)]

def sfx(kind, dur=None):
    SR = E.SR
    if kind == "thunder":                 # a soft rolling rumble (low-passed, no harsh noise)
        from scipy.signal import butter, lfilter
        d = dur or 2.2; n = int(SR * d); t = np.arange(n) / SR
        rng = np.random.default_rng(42)
        b, a = butter(2, 160 / (SR / 2)); x = lfilter(b, a, rng.normal(0, 1, n))
        env = np.minimum(1, t / 0.05) * np.exp(-t * 1.6) * (1 + 0.5 * np.sin(2 * np.pi * 3 * t))
        x = x / (np.abs(x).max() + 1e-9) * env * 0.9 + np.sin(2 * np.pi * 45 * t) * np.exp(-t * 3) * 0.3
        return x.astype(np.float32)
    return BS.sfx(kind, dur)

# ================================================================== weather layers (screen space)
CLOUD_PUFFS = [(-110, 10, 70), (-40, -30, 90), (50, -40, 80), (120, 5, 65), (0, 20, 80)]

def _cloud_path(c, x, y, s, grow=0.0):
    c.new_path()
    for px, py, r in CLOUD_PUFFS: c.new_sub_path(); c.arc(x + px * s, y + py * s, (r + grow) * s, 0, 2 * math.pi)

def cloud(c, x, y, s=1.0, col=(1, 1, 1), a=1.0, edge=None, edge_a=1.0):
    """Flat cartoon cloud with ONE clean outer outline. Drawn opaque into a clipped group and composited
    with alpha a, so a faded cloud never shows the inner arcs of its puffs. edge = a bright rim (silver lining)."""
    if a <= 0: return
    c.save(); c.rectangle(x - 230 * s, y - 165 * s, 460 * s, 300 * s); c.clip(); c.push_group()
    if edge and edge_a > 0:
        c.push_group(); _cloud_path(c, x, y, s); c.set_source_rgb(*edge); c.set_line_width(34 * s); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(edge_a)
    _cloud_path(c, x, y, s)
    c.set_source_rgb(*INK); c.set_line_width(12); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def bolt_icon(c, x, y, s=1.0, a=1.0, rot=0.0):
    """A flat cartoon lightning bolt (for the info panels)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pts = [(12, -70), (-30, 6), (-2, 6), (-16, 70), (34, -14), (6, -14), (26, -70)]
    c.move_to(*pts[0])
    for p_ in pts[1:]: c.line_to(*p_)
    c.close_path(); c.set_source_rgba(1.0, 0.85, 0.20, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.set_line_join(1); c.stroke(); c.restore()

def storm_amount(s):
    k = s.seg["key"]
    if k in ("lightning", "thunder"): return 1.0
    if k == "intro": return 1.0 - ease(prog(s.t, B_(s, "montage")["t0"] - 0.6, B_(s, "montage")["t0"]))
    if k == "animals": return 0.6
    if k == "outro": return ease(prog(s.t, B_(s, "fish_end")["t0"] - 0.6, B_(s, "fish_end")["t0"]))
    return 0.0

def rain(c, T, k, dens=90):
    if k <= 0: return
    c.set_source_rgba(0.85, 0.90, 1.0, 0.55 * k); c.set_line_width(3); c.set_line_cap(1)
    for i in range(dens):
        R = random.Random(i)
        x0 = R.uniform(-100, W + 100); sp = R.uniform(1300, 1800); ph = R.uniform(0, 1)
        y = ((T * sp / H + ph) % 1) * (H + 200) - 100
        x = x0 + (y / H) * 120
        c.move_to(x, y); c.line_to(x + 10, y + 46)
    c.stroke()

def storm_sky(c, s, k):
    if k <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H * 0.75)
    g.add_color_stop_rgba(0, 0.12, 0.14, 0.24, 0.65 * k); g.add_color_stop_rgba(1, 0.12, 0.14, 0.24, 0.0)
    c.set_source(g); c.paint()
    for i in range(7):
        x = (i * 330 + s.T * 18) % (W + 600) - 300
        cloud(c, x, 60 + 30 * (i % 2), 1.3, col=(0.38, 0.40, 0.50), a=k)

def flash_amount(s):
    """Lightning flashes: list of (time in segment, target screen x)."""
    k = s.seg["key"]; fl = []
    if k == "lightning": fl = [B_(s, "strike1")["t0"] + 0.1, B_(s, "strike2")["t0"] + 0.35]
    elif k == "thunder": fl = [B_(s, "flash")["t0"] + 0.05]
    elif k == "intro": fl = [0.25]
    for t0 in fl:
        d = s.t - t0
        if 0 <= d < 0.5: return t0, (1 - d / 0.5) if d > 0.08 else 1.0
    return None, 0.0

def bolt(c, x0, y0, x1, y1, seed, a=1.0, w=10):
    R = random.Random(seed); pts = [(x0, y0)]
    n = 9
    for i in range(1, n):
        q = i / n; pts.append((lerp(x0, x1, q) + R.uniform(-60, 60), lerp(y0, y1, q)))
    pts.append((x1, y1))
    for lw, col in ((w * 3, (0.7, 0.8, 1.0, 0.35 * a)), (w, (1, 1, 0.9, a))):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgba(*col); c.set_line_width(lw); c.set_line_join(1); c.stroke()

def winter_amount(s):
    return 1.0 if s.seg["key"] == "snow" else 0.0

def weather_filter(surf, c, s):
    k = storm_amount(s)
    if winter_amount(s) > 0:
        for i in range(70):                                             # falling snow
            R = random.Random(i + 500); x0 = R.uniform(0, W); sp = R.uniform(60, 140); ph = R.uniform(0, 1)
            y = ((s.T * sp / H + ph) % 1) * (H + 40) - 20; x = x0 + 30 * math.sin(s.T * 1.3 + i)
            c.arc(x, y, R.uniform(4, 9), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        return False
    if k > 0:
        storm_sky(c, s, k)
        rain(c, s.T, k)
    t0, fa = flash_amount(s)
    if fa > 0:
        c.set_source_rgba(1, 1, 1, 0.45 * fa); c.paint()
        tgt = getattr(s, "bolt_to", (W * 0.7, GY - 300))
        bolt(c, tgt[0] + 120, -20, tgt[0], tgt[1], int(t0 * 10), a=fa)
    return False

_plate0 = E.plate
def snow_plate(setname, layer):
    """'snow' = the meadow plates turned wintry (green ground -> snow, cooler light), built once per layer."""
    if setname != "snow": return _plate0(setname, layer)
    key = ("snow", layer)
    if key not in E._SURF:
        src = _plate0("meadow", layer)
        dst = cairo.ImageSurface(cairo.FORMAT_ARGB32, src.get_width(), src.get_height())
        cc = cairo.Context(dst); cc.set_source_surface(src, 0, 0); cc.paint(); dst.flush()
        arr = np.ndarray((dst.get_height(), dst.get_stride() // 4, 4), np.uint8, buffer=dst.get_data())
        al = arr[..., 3:4].astype(np.float32) / 255.0
        rgb = arr[..., 2::-1].astype(np.float32) / np.maximum(al, 1e-3)
        lum = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
        g = rgb[..., 1] - 0.5 * (rgb[..., 0] + rgb[..., 2])
        m = np.clip(g / 45.0, 0, 1)[..., None] * 0.9
        cool = rgb * 0.82 + np.array([24, 32, 50], np.float32)
        out = cool * (1 - m) + (np.array([236, 243, 252], np.float32) * (0.78 + 0.22 * lum[..., None] / 255)) * m
        arr[..., 2::-1] = np.clip(np.clip(out, 0, 255) * al, 0, 255).astype(np.uint8); dst.mark_dirty()
        E._SURF[key] = dst
    return E._SURF[key]
E.plate = snow_plate

# ================================================================== props
def umbrella(c, x, y, s=1.0, flip=False, col=(0.95, 0.30, 0.35)):
    """Upside-down umbrella (a bucket) when flip; handle end at (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, -s if flip else s)
    C.limb(c, [(0, 0), (0, -170)], (0.35, 0.30, 0.35), 10)
    c.move_to(-130, -170); c.curve_to(-120, -260, 120, -260, 130, -170)
    for i in range(4): c.curve_to(130 - 65 * i - 20, -190, 130 - 65 * (i + 1) + 20, -190, 130 - 65 * (i + 1), -170)
    c.close_path(); fill_stroke(c, col, lw=6)
    c.restore()

def frog(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -30, 50, 34); fill_stroke(c, (0.45, 0.78, 0.35), lw=5)
    for ex in (-24, 24):
        c.arc(ex, -62, 18, 0, 2 * math.pi); fill_stroke(c, (0.45, 0.78, 0.35), lw=5); C.eye(c, ex, -64, 10, look=(0, 0))
    c.move_to(-22, -24); c.curve_to(-8, -12, 8, -12, 22, -24); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def waterspout(c, x, wy, top, k, T):
    """A spinning funnel from the water line (wy) up to the cloud base (top); k 0..1 grows it."""
    if k <= 0: return
    h = (wy - top) * k
    for i in range(6):
        q = i / 6
        c.move_to(x - 30 - 10 * q, wy); c.curve_to(x - 60, wy - h * 0.5, x - 90 - 40 * q, wy - h * 0.8, x - 140 - 30 * q, wy - h)
        c.line_to(x + 140 + 30 * q, wy - h); c.curve_to(x + 90 + 40 * q, wy - h * 0.8, x + 60, wy - h * 0.5, x + 30 + 10 * q, wy); c.close_path()
    c.set_source_rgba(0.72, 0.78, 0.88, 0.34); c.fill()
    for i in range(10):                                                   # swirl bands
        yy = wy - h * ((i / 10 + T * 0.6) % 1); ww = lerp(40, 150, (wy - yy) / max(h, 1))
        c.save(); c.translate(x, yy); c.scale(ww, 12); c.arc(0, 0, 1, 0.2, math.pi - 0.2); c.restore()
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.stroke()

def egg(c, x, y, cooked=0.0, cracked=True, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if cracked:
        c.move_to(-90, 0); c.curve_to(-100, -30, -40, -40, 0, -32); c.curve_to(60, -44, 110, -20, 90, 4); c.curve_to(40, 20, -60, 16, -90, 0); c.close_path()
        c.set_source_rgba(*[lerp(a_, 1.0, cooked) for a_ in (0.92, 0.95, 0.90)], 0.85 + 0.15 * cooked); c.fill_preserve(); c.set_source_rgba(*INK, 0.7); c.set_line_width(4); c.stroke()
        c.arc(0, -14, 26, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.78, 0.15), lw=4)
        c.arc(-8, -22, 7, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    else:
        ell(c, 0, -40, 32, 42); fill_stroke(c, (0.98, 0.95, 0.88), lw=5)
    c.restore()

def thermometer(c, x, y, frac, lab, col, a=1.0):
    rrect(c, x - 22, y - 200, 44, 200, 22); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.arc(x, y + 10, 40, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    hh = 175 * frac; c.rectangle(x - 11, y - hh, 22, hh + 10); c.set_source_rgba(*col, a); c.fill()
    label(c, lab, x, y + 90, 34, a=a)

def rainbow(c, cx, cy, r, a=1.0, full=False, w=22):
    cols = [(0.90, 0.20, 0.20), (1.0, 0.55, 0.10), (1.0, 0.85, 0.15), (0.30, 0.75, 0.30), (0.20, 0.55, 0.95), (0.35, 0.30, 0.80), (0.60, 0.30, 0.75)]
    for i, col in enumerate(cols):
        c.arc(cx, cy, r - i * w, math.pi if not full else 0, 2 * math.pi)
        c.set_source_rgba(*col, a); c.set_line_width(w + 1); c.stroke()

def _hexagon(c, R):
    for i in range(6):
        ang = i * math.pi / 3
        (c.move_to if i == 0 else c.line_to)(R * math.sin(ang), -R * math.cos(ang))
    c.close_path()

def snowflake(c, x, y, r, kind=0, a=1.0, col=(0.85, 0.93, 1.0)):
    """Three clearly different crystal shapes: 0 = fern-like stellar dendrite, 1 = hexagonal plate,
    2 = star with plate tips and long side arms."""
    if r <= 1: return
    c.save(); c.translate(x, y)
    if kind % 3 == 1:                                              # plate: filled hexagon + ribs + short spikes
        _hexagon(c, 0.62 * r); c.set_source_rgba(*col, 0.45 * a); c.fill()
        _hexagon(c, 0.62 * r); _hexagon(c, 0.32 * r)
    for i in range(6):
        c.save(); c.rotate(i * math.pi / 3)
        if kind % 3 == 0:                                          # dendrite: arm with three pairs of side branches
            c.move_to(0, 0); c.line_to(0, -r)
            for yy, ln in ((0.32, 0.30), (0.56, 0.26), (0.78, 0.16)):
                for sg in (-1, 1):
                    c.move_to(0, -r * yy); c.line_to(sg * r * ln * math.sin(math.pi / 3), -r * yy - r * ln * math.cos(math.pi / 3))
        elif kind % 3 == 1:                                        # plate: spokes + short spikes beyond the rim
            c.move_to(0, 0); c.line_to(0, -r * 0.62); c.move_to(0, -r * 0.62); c.line_to(0, -r * 0.9)
            for sg in (-1, 1): c.move_to(0, -r * 0.78); c.line_to(sg * r * 0.08, -r * 0.88)
        else:                                                      # sectored star: one long pair + a small plate at the tip
            c.move_to(0, 0); c.line_to(0, -r * 0.8)
            for sg in (-1, 1): c.move_to(0, -r * 0.3); c.line_to(sg * r * 0.42 * math.sin(math.pi / 3), -r * 0.3 - r * 0.42 * math.cos(math.pi / 3))
            c.save(); c.translate(0, -r * 0.86); _hexagon(c, 0.14 * r); c.restore()
        c.restore()
    c.set_source_rgba(*INK, a); c.set_line_width(9); c.set_line_cap(1); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    c.restore()

def bucket(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-50, -90); c.line_to(50, -90); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fill_stroke(c, (0.55, 0.62, 0.75), lw=5)
    c.arc(0, -90, 50, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def mini_elephant(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 30, 20); c.set_source_rgba(0.62, 0.66, 0.76, a); c.fill()
    c.arc(-28, -8, 14, 0, 2 * math.pi); c.fill()
    c.move_to(-38, -4); c.curve_to(-48, 8, -46, 20, -40, 24); c.set_line_width(7); c.set_source_rgba(0.62, 0.66, 0.76, a); c.stroke()
    for lx in (-18, -6, 10, 22): c.rectangle(lx - 4, 12, 8, 14); c.fill()
    c.restore()

def tower(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for (w_, h_, y_) in ((120, 300, 0), (90, 120, -300), (60, 70, -420), (30, 40, -490)):
        c.rectangle(-w_ / 2, y_ - h_, w_, h_); c.set_source_rgba(0.55, 0.60, 0.72, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(0, -530); c.line_to(0, -600); c.set_line_width(6); c.stroke()
    for i in range(12):
        for j in range(3):
            c.rectangle(-45 + j * 35, -30 - i * 23, 18, 12); c.set_source_rgba(1, 0.92, 0.6, 0.8 * a); c.fill()
    c.restore()

# ================================================================== scenes
RIVER_Y = 760

# ---------- intro (river, stormy)
def w_intro(c, s):
    t = s.t; ff = B_(s, "fishfall")
    zoom = 1.12 - 0.12 * ease(prog(t, ff["t1"], ff["t1"] + 1.2)) + 0.08 * ease(prog(t, ff["t0"] + 0.5, ff["t0"] + 0.8)) * (1 - ease(prog(t, ff["t1"], ff["t1"] + 0.6)))
    camx, zoom = cam_base(s, 60 * (1 - ease(prog(t, ff["t1"], ff["t1"] + 1.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def fish_landing(c, s, x, y_head, t0, T, frog_=False):
    """A fish (or frog) falls from the sky onto Bruno's head at t0 + 0.55, then sits there."""
    t = s.t
    if t < t0: return
    q = prog(t, t0, t0 + 0.55)
    if q < 1:
        yy = lerp(-150, y_head, q * q)
        if frog_: frog(c, x, yy, 0.8)
        else: C.snack_fish(c, x, yy, 0.9, T * 8)
    else:
        if frog_: frog(c, x, y_head + 20, 0.8)
        else: C.snack_fish(c, x, y_head, 0.9, 0.25 * math.sin(T * 9) if t < t0 + 1.5 else 0.15)

def _w_intro(c, s):
    t = s.t; T = s.T
    ct, ff = B_(s, "catch"), B_(s, "fishfall")
    bx = BX + 40
    pose = "both_up" if during(s, "catch") or during(s, "fishfall") else None
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("shock" if t >= ff["t0"] + 0.55 else None)
    bruno(c, s, bx, look=(0.3, -1) if t < ff["t0"] + 0.55 else (-1, 0), pose=pose, mood=mood)
    bob = dog_bob(s, mouth(s, "bruno"))
    if t < B_(s, "montage")["t0"]:
        umbrella(c, bx + 150, GY - 220 + bob, 0.8, flip=True)
        fish_landing(c, s, bx, GY - 335 + bob, ff["t0"], T)
        if ff["t0"] + 0.55 <= t < ff["t0"] + 0.9:
            burst(c, bx, GY - 330, t, ff["t0"] + 0.55, ff["t0"] + 0.7, 77, rate=50, col=(0.75, 0.90, 1.0), life=0.6, r=(4, 9))
    kiki(c, s, KX, look=(1, 0))
    s.bolt_to = c.user_to_device(1500, RIVER_Y)

def montage_weather(c, who, T):
    if who == "fish":
        for i in range(5): C.snack_fish(c, W / 2 - 400 + 200 * i, 400 + ((T * 300 + i * 150) % 500), 1.3, T * 4 + i)
    elif who == "lightning": bolt(c, W / 2 + 80, 260, W / 2 - 40, 900, 3, w=16); cloud(c, W / 2 + 60, 300, 1.6, col=(0.4, 0.42, 0.52))
    elif who == "cloud":
        cloud(c, W / 2, 520, 2.2)
        for i in range(4): mini_elephant(c, W / 2 - 240 + 160 * i, 860, 1.6)
    elif who == "rainbow": rainbow(c, W / 2, 960, 520, w=40)
    elif who == "egg": egg(c, W / 2, 700, 0.2, s=3.0); sun(c, W / 2 + 420, 420, T)
    else:
        for i, (dx, k_) in enumerate(((-380, 0), (0, 1), (380, 2))): snowflake(c, W / 2 + dx, 620, 150, k_)

# ---------- 1 animals (river)
SPX = 1500
def w_animals(c, s):
    t = s.t; sp = B_(s, "spout")
    k = ease(prog(t, B_(s, "spout_in")["t0"], sp["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "desert")["t0"], B_(s, "desert")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 260 * k, 1.0 - 0.06 * k)
    return camx, zoom, lambda: _w_animals(c, s)

def _w_animals(c, s):
    t = s.t; T = s.T
    si, sp, li, ca, de, fr = (B_(s, a) for a in ("spout_in", "spout", "lift", "carry", "desert", "frog"))
    grow = ease(prog(t, sp["t0"], sp["t0"] + 1.6)) * (1 - ease(prog(t, de["t0"], de["t0"] + 1.0)))
    waterspout(c, SPX, RIVER_Y, 120, grow, T)
    if grow > 0.5:                                                    # fish and frogs spiral up the funnel
        for i in range(7):
            q = ((t - sp["t0"]) * 0.35 + i / 7) % 1; ang = T * 4 + i
            x = SPX + (40 + 100 * q) * math.cos(ang); y = RIVER_Y - (RIVER_Y - 160) * q
            (C.snack_fish(c, x, y, 0.55, ang) if i % 3 else frog(c, x, y, 0.45))
    if t >= ca["t0"] and t < de["t1"]:                                # carried off-screen to the left, then fall
        for i in range(5):
            q = prog(t, ca["t0"] + 0.2 * i, ca["t0"] + 2.5 + 0.2 * i)
            x = lerp(SPX, -200, q); y = 140 + 30 * math.sin(T * 3 + i)
            C.snack_fish(c, x, y, 0.5, 0.3 * math.sin(T * 5 + i))
    bx = BX + 40
    bruno(c, s, bx, look=(1, -0.4) if si["t0"] <= t < de["t0"] else (-1, 0), pose="up" if during(s, "frog") else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    umbrella(c, bx + 150, GY - 220 + bob, 0.8, flip=True)
    if t < si["t0"]: C.snack_fish(c, bx, GY - 335 + bob, 0.9, 0.15)            # still on his head
    if t >= fr["t1"] - 0.6: frog(c, bx + 150, GY - 330 + bob, 0.7)             # a frog lands in the umbrella
    kiki(c, s, KX, look=(1, 0))

def animals_overlay(c, s):
    t = s.t; de = B_(s, "desert")
    if not (de["t0"] <= t < de["t1"] + 0.3): return
    a = ease(prog(t, de["t0"], de["t0"] + 0.4)) * (1 - ease(prog(t, de["t1"] - 0.2, de["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="AUSTRALIA, 2010")
    c.save(); c.rectangle(x0 + 8, y0 + 8, w - 16, h - 16); c.clip()
    c.rectangle(x0, y0 + 300, w, 140); c.set_source_rgba(0.90, 0.55, 0.30, a); c.fill()           # red desert
    for i, hx in enumerate((x0 + 160, x0 + 330, x0 + 500)):                                       # little houses
        c.rectangle(hx - 50, y0 + 230, 100, 80); c.set_source_rgba(0.98, 0.92, 0.80, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.move_to(hx - 62, y0 + 232); c.line_to(hx, y0 + 180); c.line_to(hx + 62, y0 + 232); c.close_path(); c.set_source_rgba(0.80, 0.30, 0.25, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    for i in range(9):
        R = random.Random(i); q = ((t - de["t0"]) * 0.5 + R.uniform(0, 1)) % 1
        C.snack_fish(c, x0 + 60 + 65 * i, y0 + 30 + 300 * q, 0.35, 1.2)
    cloud(c, x0 + 330, y0 + 40, 0.9, col=(0.45, 0.48, 0.58), a=a)
    c.restore()

# ---------- 2 lightning (dusk, storm)
TREEX = 1560
def w_lightning(c, s):
    t = s.t; tw = B_(s, "tower")
    camx, zoom = cam_base(s, 120 * (1 - ease(prog(t, tw["t0"], tw["t0"] + 0.8))) if t > B_(s, "strike1")["t0"] else 0, 1.0)
    return camx, zoom, lambda: _w_lightning(c, s)

def _w_lightning(c, s):
    t = s.t; T = s.T
    s1, hug, run, s2 = B_(s, "strike1"), B_(s, "hug"), B_(s, "run"), B_(s, "strike2")
    E.tree(c, TREEX, GY - 520, TREEX - 200, TREEX + 150)
    scorch = ease(prog(t, s1["t0"] + 0.1, s1["t0"] + 0.4))
    if scorch > 0:
        ell(c, TREEX, GY - 2, 70, 12); c.set_source_rgba(0.15, 0.12, 0.12, 0.5 * scorch); c.fill()
        dust(c, TREEX, GY - 500, t, s1["t0"] + 0.2, s1["t0"] + 1.6, 81, rate=6, col=(0.45, 0.42, 0.45))
    if t >= s2["t0"] + 0.4: dust(c, TREEX, GY - 500, t, s2["t0"] + 0.45, s2["t0"] + 2.0, 82, rate=8, col=(0.45, 0.42, 0.45))
    if t < hug["t0"]: bx = BX
    elif t < run["t0"] + 0.5: bx = lerp(BX, TREEX - 150, ease(prog(t, hug["t0"], hug["t0"] + 1.0)))
    else: bx = lerp(TREEX - 150, BX - 40, ease(prog(t, run["t1"] - 0.9, run["t1"] - 0.2)))
    hugging = hug["t0"] + 1.0 <= t < run["t1"] - 0.9
    mood = s.cur["mood"] if s.cur["who"] == "bruno" else ("panic" if s2["t0"] <= t < s2["t1"] else None)
    bruno(c, s, bx, look=(1, 0) if t < run["t1"] - 0.9 else (1, 0), pose="present" if hugging else None, mood=mood)
    kpose = "both_up" if during(s, "run") else None
    kiki(c, s, KX, look=(1, 0), pose=kpose, mood="panic" if during(s, "run") else None)
    s.bolt_to = c.user_to_device(TREEX, GY - 560)

def lightning_overlay(c, s):
    t = s.t; tw, sf = B_(s, "tower"), B_(s, "safe")
    x0, y0, w, h = 1180, 250, 660, 440
    if tw["t0"] <= t < tw["t1"] + 0.3:
        a = ease(prog(t, tw["t0"], tw["t0"] + 0.4)) * (1 - ease(prog(t, tw["t1"] - 0.2, tw["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="EMPIRE STATE BUILDING", dark=True)
        tower(c, x0 + 220, y0 + 425, 0.55, a=a)
        cp = clamp(prog(t, tw["t0"] + 0.8, tw["t1"] - 0.6)); n = int(cp * 20)
        if 0 < cp < 1 and (cp * 20) % 1 < 0.45: bolt_icon(c, x0 + 262, y0 + 92, 0.62, a=a, rot=0.35)
        big_text(c, "%d" % n, x0 + 480, y0 + 240, 150, a=a, fill=(1, 0.86, 0.3), sw=10)
        label(c, "STRIKES A YEAR", x0 + 480, y0 + 320, 36, a=a, col=(1, 1, 1))
    if sf["t0"] <= t < sf["t1"] + 0.3:
        a = ease(prog(t, sf["t0"], sf["t0"] + 0.4)) * (1 - ease(prog(t, sf["t1"] - 0.2, sf["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="STORM SAFETY")
        for i, (lab, ok) in enumerate((("UNDER A TREE", False), ("INSIDE A BUILDING", True), ("INSIDE A CAR", True))):
            yy = y0 + 110 + 110 * i
            c.arc(x0 + 90, yy - 12, 34, 0, 2 * math.pi); c.set_source_rgba(*((0.10, 0.62, 0.30) if ok else (0.86, 0.12, 0.16)), a); c.fill()
            c.set_source_rgba(1, 1, 1, a); c.set_line_width(8)
            if ok: c.move_to(x0 + 74, yy - 12); c.line_to(x0 + 86, yy); c.line_to(x0 + 108, yy - 26)
            else: c.move_to(x0 + 76, yy - 26); c.line_to(x0 + 104, yy + 2); c.move_to(x0 + 104, yy - 26); c.line_to(x0 + 76, yy + 2)
            c.stroke()
            c.select_font_face("Anton"); c.set_font_size(44); c.move_to(x0 + 150, yy + 4); c.set_source_rgba(*INK, a); show(c, lab)

# ---------- 3 thunder (dusk, storm)
def w_thunder(c, s):
    t = s.t; ct = B_(s, "count")
    k = ease(prog(t, ct["t0"], ct["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "boom")["t1"], B_(s, "boom")["t1"] + 0.5)))
    camx, zoom = cam_base(s, 40 * k, 1.0 + 0.10 * k)
    bm = B_(s, "boom")
    if bm["t0"] <= t < bm["t0"] + 0.5: camx += 14 * math.sin(t * 70) * (1 - prog(t, bm["t0"], bm["t0"] + 0.5))
    return camx, zoom, lambda: _w_thunder(c, s)

def _w_thunder(c, s):
    t = s.t; T = s.T
    ct, bm = B_(s, "count"), B_(s, "boom")
    jump = -90 * math.sin(math.pi * prog(t, bm["t0"], bm["t0"] + 0.5)) if bm["t0"] <= t < bm["t0"] + 0.5 else 0
    bruno(c, s, BX, look=(1, -0.5) if during(s, "count") else (-1, 0), jump=jump, mood="shock" if during(s, "boom") else None,
          pose="up" if during(s, "count") else None)
    if during(s, "count"):                                              # finger count bubbles
        n = min(6, 1 + int((t - ct["t0"]) / max(0.1, (ct["talk1"] - ct["t0"]) / 6)))
        for i in range(n):
            c.arc(BX - 125 + 50 * i, GY - 420, 20, 0, 2 * math.pi); c.set_source_rgba(1, 0.86, 0.3, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        big_text(c, str(n), BX, GY - 470, 90, fill=(1, 1, 1), sw=10)
    kiki(c, s, KX, look=(1, -0.3), pose="up" if during(s, "count_k") else None)
    s.bolt_to = c.user_to_device(1700, GY - 650)

def thunder_overlay(c, s):
    t = s.t; T = s.T; ra, km = B_(s, "race"), B_(s, "km")
    if not (ra["t0"] <= t < km["t1"] + 0.3): return
    a = ease(prog(t, ra["t0"], ra["t0"] + 0.4)) * (1 - ease(prog(t, km["t1"] - 0.2, km["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE RACE")
    bolt_icon(c, x0 + 70, y0 + 150, 0.8, a=a)
    c.arc(x0 + 590, y0 + 150, 36, 0, 2 * math.pi); c.set_source_rgba(*IZ.TAN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    label(c, "YOU", x0 + 590, y0 + 225, 30, a=a)
    lp = prog(t, ra["t0"] + 1.0, ra["t0"] + 1.15); sp = prog(t, ra["t0"] + 1.0, ra["t1"])
    c.move_to(x0 + 110, y0 + 110); c.line_to(lerp(x0 + 110, x0 + 550, lp), y0 + 110); c.set_source_rgba(1.0, 0.80, 0.10, a); c.set_line_width(10); c.stroke()
    label(c, "LIGHT", x0 + 330, y0 + 90, 30, a=a * clamp(lp * 2), col=(0.85, 0.60, 0.05))
    sx = lerp(x0 + 110, x0 + 550, sp)
    for i in range(3): c.arc(sx - 22 * i, y0 + 160, 20 + 6 * i, -0.8, 0.8); c.set_source_rgba(0.30, 0.45, 0.90, a * (1 - 0.3 * i)); c.set_line_width(5); c.stroke()
    label(c, "SOUND", sx - 20, y0 + 205, 30, a=a, col=(0.30, 0.45, 0.90))
    if t >= km["t0"]:
        p = ease(prog(t, km["t0"] + 0.3, km["t0"] + 0.8))
        c.move_to(x0 + 70, y0 + 330); c.line_to(x0 + 590, y0 + 330); c.set_source_rgba(*INK, a * p); c.set_line_width(5); c.stroke()
        for i in range(3):
            xx = x0 + 70 + 260 * i; c.move_to(xx, y0 + 315); c.line_to(xx, y0 + 345); c.stroke()
        label(c, "0", x0 + 70, y0 + 385, 32, a=a * p); label(c, "1 KM", x0 + 330, y0 + 385, 32, a=a * p); label(c, "2 KM", x0 + 590, y0 + 385, 32, a=a * p)
        label(c, "3 S", x0 + 200, y0 + 310, 30, a=a * p, col=(0.30, 0.45, 0.90)); label(c, "6 S", x0 + 460, y0 + 310, 30, a=a * p, col=(0.30, 0.45, 0.90))

# ---------- 4 clouds (day)
CLX = 1640
def w_clouds(c, s):
    t = s.t; fl = B_(s, "fall")
    k = ease(prog(t, B_(s, "jump")["t0"], fl["t0"])) * (1 - ease(prog(t, fl["t1"] - 0.6, fl["t1"])))
    camx, zoom = cam_base(s, 200 * k, 1.0)
    return camx, zoom, lambda: _w_clouds(c, s)

def _w_clouds(c, s):
    t = s.t; T = s.T
    jp, fl, wt = B_(s, "jump"), B_(s, "fall"), B_(s, "wet")
    cl_y = GY - 460
    bx, jump = BX, 0.0
    if t >= jp["talk1"] - 0.6:
        q = prog(t, jp["talk1"] - 0.6, fl["t0"] + 0.5)
        bx = lerp(BX, CLX, ease(q)); jump = -(GY - cl_y + 60) * math.sin(math.pi * min(q, 1) * 0.5) if q < 1 else -(GY - cl_y + 60)
        if t >= fl["t0"] + 0.5:
            q2 = prog(t, fl["t0"] + 0.5, fl["t0"] + 1.1); jump = lerp(-(GY - cl_y + 60), 0, q2 * q2)
        if t >= fl["t1"]: bx = lerp(CLX, BX, ease(prog(t, fl["t1"], fl["t1"] + 0.8))); jump = 0
    wet = t >= fl["t0"] + 1.0 and t < B_(s, "stamp")["t0"]
    inside = fl["t0"] + 0.2 <= t < fl["t0"] + 0.8
    cloud(c, CLX, cl_y, 1.3, col=(1, 1, 1))
    bruno(c, s, bx, jump=jump, pose="both_up" if t >= jp["talk1"] - 0.6 and t < fl["t1"] else None,
          mood="shock" if during(s, "fall") else None)
    if inside: cloud(c, CLX, cl_y, 1.3, col=(1, 1, 1), a=0.85)
    if wet:
        bob = dog_bob(s, mouth(s, "bruno"))
        for i in range(5):
            q = ((t * 1.2) + i / 5) % 1; drop(c, bx - 90 + 45 * i, GY - 250 + bob + 220 * q, 0.9, a=1 - q)
    kiki(c, s, KX, look=(1, -0.3))

def clouds_overlay(c, s):
    t = s.t; T = s.T; dr, wg, fl = B_(s, "drops"), B_(s, "weigh"), B_(s, "float")
    x0, y0, w, h = 1180, 250, 660, 440
    if dr["t0"] <= t < dr["t1"] + 0.3:
        a = ease(prog(t, dr["t0"], dr["t0"] + 0.4)) * (1 - ease(prog(t, dr["t1"] - 0.2, dr["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="ZOOM IN")
        c.save(); c.arc(x0 + w / 2, y0 + 230, 170, 0, 2 * math.pi); c.clip()
        c.set_source_rgba(0.85, 0.92, 1.0, a); c.paint()
        for i in range(60):
            R = random.Random(i); px = x0 + w / 2 + R.uniform(-170, 170); py = y0 + 230 + R.uniform(-170, 170) + 4 * math.sin(T * 2 + i)
            c.arc(px, py, R.uniform(6, 12), 0, 2 * math.pi); c.set_source_rgba(0.35, 0.60, 0.95, 0.8 * a); c.fill()
        c.restore()
        c.arc(x0 + w / 2, y0 + 230, 170, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.set_line_width(7); c.stroke()
    elif wg["t0"] <= t < wg["t1"] + 0.3:
        a = ease(prog(t, wg["t0"], wg["t0"] + 0.4)) * (1 - ease(prog(t, wg["t1"] - 0.2, wg["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="ONE FLUFFY CLOUD")
        px_, py_ = x0 + w / 2, y0 + 250                                    # balance pivot
        c.move_to(px_, py_); c.line_to(px_, y0 + 395); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
        c.move_to(px_ - 70, y0 + 395); c.line_to(px_ + 70, y0 + 395); c.set_line_width(10); c.stroke()
        c.move_to(px_ - 18, py_ + 22); c.line_to(px_, py_); c.line_to(px_ + 18, py_ + 22); c.close_path(); c.fill()
        c.move_to(px_ - 265, py_); c.line_to(px_ + 265, py_); c.set_line_width(8); c.stroke()
        cloud(c, px_ - 160, py_ - 55, 0.5, a=a)
        n = int(clamp(prog(t, wg["t0"] + 3.0, wg["t1"] - 0.5)) * 100)
        k_ = 0                                                               # one icon per 10 elephants, piled 4-3-2-1
        for row, cnt in enumerate((4, 3, 2, 1)):
            for j in range(cnt):
                if k_ < n // 10:
                    mini_elephant(c, px_ + 160 + (j - (cnt - 1) / 2) * 54, py_ - 18 - row * 30, 0.62, a=a)
                k_ += 1
        label(c, "500 TONNES", px_ - 160, y0 + 330, 38, a=a)
        label(c, "%d ELEPHANTS" % n, px_ + 160, y0 + 330, 38, a=a)
    elif fl["t0"] <= t < fl["t1"] + 0.3:
        a = ease(prog(t, fl["t0"], fl["t0"] + 0.4)) * (1 - ease(prog(t, fl["t1"] - 0.2, fl["t1"] + 0.3)))
        panel(c, x0, y0, w, h, a, tag="WHY IT FLOATS")
        cloud(c, x0 + w / 2, y0 + 140, 0.9, a=a)
        for i in range(5):
            q = ((t * 0.7) + i / 5) % 1; xx = x0 + 160 + 85 * i
            arrow(c, xx, y0 + 370 - 110 * q, xx, y0 + 290 - 110 * q, a=a * (1 - q), col=(1.0, 0.55, 0.15), lw=7)
        label(c, "RISING WARM AIR", x0 + w / 2, y0 + 418, 34, a=a, col=(1.0, 0.45, 0.10))

# ---------- 5 silver lining (meadow)
SUNX, SUNY = 1620, 330
def w_silver(c, s):
    t = s.t; gl = B_(s, "glow")
    k = ease(prog(t, B_(s, "look")["t0"], gl["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "stamp")["t0"], B_(s, "stamp")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_silver(c, s)

def _w_silver(c, s):
    t = s.t
    cv = B_(s, "cover")
    bruno(c, s, BX, look=(1, -1) if t >= B_(s, "look")["t0"] else (-1, 0), mood=("sad" if during(s, "cover") else None))
    kiki(c, s, KX, look=(1, -1) if t >= B_(s, "look")["t0"] else (1, 0), pose="point" if during(s, "look") else None)
    # Bruno's towel + sunglasses
    c.save(); c.translate(BX - 40, GY + 6); c.rotate(0.05)
    rrect(c, -150, -16, 300, 26, 10); c.set_source_rgb(0.30, 0.65, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()

def silver_overlay(c, s):
    t = s.t; T = s.T
    cv, gl = B_(s, "cover"), B_(s, "glow")
    covered = ease(prog(t, cv["t0"] + 0.4, cv["t0"] + 1.8))
    glow = ease(prog(t, gl["t0"], gl["t0"] + 1.0)) * (1 - ease(prog(t, s.seg["dur"] - 2.0, s.seg["dur"] - 0.8)))
    sun_a = ease(prog(t, B_(s, "guess")["t1"] + 0.15, B_(s, "guess")["t1"] + 0.7))   # the sun comes out once the card has gone
    if sun_a <= 0: return
    sun(c, SUNX, SUNY, T, a=sun_a)
    cx = lerp(SUNX + 520, SUNX, covered)
    if glow > 0:                                                     # soft halo of sunlight around the cloud
        for gr, al in ((60, 0.22), (34, 0.40), (16, 0.75)):
            _cloud_path(c, cx, SUNY + 10, 1.35, gr / 1.35); c.set_source_rgba(1, 0.98, 0.85, al * glow); c.fill()
    grey = tuple(lerp(a_, b_, glow) for a_, b_ in zip((0.95, 0.95, 0.97), (0.74, 0.76, 0.84)))
    cloud(c, cx, SUNY + 10, 1.35, col=grey, edge=(1.0, 0.99, 0.90), edge_a=glow)

# ---------- 6 red sky (dusk)
def w_redsky(c, s):
    t = s.t
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_redsky(c, s)

def _w_redsky(c, s):
    t = s.t; T = s.T
    bk, sp = B_(s, "bucket"), B_(s, "splash")
    bx = BX
    if t >= bk["t0"]: bx = BX + 260 * ease(prog(t, bk["talk1"] - 0.8, sp["t0"] + 0.3)) * (1 - ease(prog(t, sp["t1"], sp["t1"] + 1.0)))
    pose = "both_up" if (bk["talk1"] - 0.8 <= t < sp["t1"]) else None
    bruno(c, s, bx, look=(1, -0.6) if bk["t0"] <= t < sp["t1"] else (-1, 0), pose=pose, mood="panic" if during(s, "bucket") else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    if bk["talk1"] - 0.8 <= t < sp["t1"]:
        q = prog(t, sp["t0"] + 0.2, sp["t0"] + 0.5)
        bucket(c, bx, GY - 380 + bob, 0.9, rot=lerp(0, 2.3, q))
        if sp["t0"] + 0.4 <= t < sp["t1"]:
            q2 = prog(t, sp["t0"] + 0.4, sp["t1"])
            for i in range(14):
                R = random.Random(i); px = bx + 60 + R.uniform(-40, 140) * (0.3 + q2); py = GY - 420 - 260 * q2 * R.uniform(0.6, 1.2) + 500 * q2 * q2
                c.arc(px, py, R.uniform(8, 14), 0, 2 * math.pi); c.set_source_rgba(0.55, 0.80, 1.0, 1 - q2); c.fill()
            if q2 > 0.5:
                for i in range(6):
                    drop(c, bx - 60 + 30 * i, GY - 330 + bob + 40 * (q2 - 0.5) * 2, 0.9, a=1)
    kiki(c, s, KX, look=(1, -0.5) if t >= B_(s, "west")["t0"] else (1, 0))

def redsky_overlay(c, s):
    t = s.t; T = s.T
    we, mv, tm = B_(s, "west"), B_(s, "move"), B_(s, "tomorrow")
    if not (we["t0"] <= t < tm["t1"] + 0.3): return
    a = ease(prog(t, we["t0"], we["t0"] + 0.4)) * (1 - ease(prog(t, tm["t1"] - 0.2, tm["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="TONIGHT'S SKY")
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgba(0, 0.98, 0.45, 0.25, a); g.add_color_stop_rgba(1, 0.30, 0.35, 0.65, a)
    rrect(c, x0 + 20, y0 + 40, w - 40, 260, 20); c.set_source(g); c.fill()
    c.arc(x0 + 90, y0 + 280, 46, math.pi, 2 * math.pi); c.set_source_rgba(1, 0.80, 0.30, a); c.fill()
    c.rectangle(x0 + 20, y0 + 280, w - 40, 20); c.set_source_rgba(0.35, 0.28, 0.30, a); c.fill()
    label(c, "WEST", x0 + 80, y0 + 350, 36, a=a); label(c, "EAST", x0 + w - 80, y0 + 350, 36, a=a)
    c.arc(x0 + w / 2, y0 + 270, 16, 0, 2 * math.pi); c.set_source_rgba(*IZ.TEAL, a); c.fill(); label(c, "US", x0 + w / 2, y0 + 245, 26, a=a, col=(1, 1, 1))
    if t >= mv["t0"]:
        p = ease(prog(t, mv["t0"] + 0.8, mv["t0"] + 1.6))
        for i in range(3):
            q = ((t - mv["t0"]) * 0.25 + i / 3) % 1
            cloud(c, x0 + 120 + 420 * q, y0 + 110 + 40 * i, 0.28, col=(1, 1, 1), a=a * p * (1 - abs(2 * q - 1) * 0.5))
        arrow(c, x0 + 150, y0 + 400, x0 + w - 150, y0 + 400, a=a * p, col=IZ.TEAL)
        label(c, "WEATHER MOVES", x0 + w / 2, y0 + 432, 26, a=a * p, col=IZ.TEAL)

# ---------- 7 egg (day)
ROCKX = 1420
def w_egg(c, s):
    t = s.t; wt = B_(s, "wait")
    k = ease(prog(t, B_(s, "crack")["talk1"] - 0.5, wt["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "thermo")["t0"], B_(s, "thermo")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 260 * k, 1.0 + 0.16 * k)
    return camx, zoom, lambda: _w_egg(c, s)

def _w_egg(c, s):
    t = s.t; T = s.T
    cr, wt = B_(s, "crack"), B_(s, "wait")
    c.move_to(ROCKX - 220, GY + 4); c.curve_to(ROCKX - 200, GY - 110, ROCKX + 190, GY - 120, ROCKX + 230, GY + 4); c.close_path()
    fill_stroke(c, (0.62, 0.56, 0.52), lw=7)                               # a flat sun-baked rock
    for i in range(3):                                                     # heat shimmer
        q = ((T * 0.8) + i / 3) % 1
        c.move_to(ROCKX - 120 + 110 * i, GY - 110 - 140 * q); c.curve_to(ROCKX - 100 + 110 * i, GY - 140 - 140 * q, ROCKX - 140 + 110 * i, GY - 160 - 140 * q, ROCKX - 120 + 110 * i, GY - 190 - 140 * q)
        c.set_source_rgba(1, 1, 1, 0.6 * (1 - q)); c.set_line_width(5); c.stroke()
    cracked = t >= cr["talk1"] - 0.3
    if cracked: egg(c, ROCKX - 10, GY - 102, cooked=0.0, s=1.1)
    bx = BX if t < cr["t0"] + 0.5 else lerp(BX, ROCKX - 300, ease(prog(t, cr["t0"] + 0.5, cr["talk1"] - 0.5)))
    if t >= B_(s, "thermo")["t0"]: bx = lerp(ROCKX - 300, BX, ease(prog(t, B_(s, "thermo")["t0"], B_(s, "thermo")["t0"] + 0.8)))
    bruno(c, s, bx, look=(1, 0.5) if t >= cr["talk1"] - 0.6 and t < B_(s, "thermo")["t0"] else (-1, 0),
          pose="present" if cr["talk1"] - 0.9 <= t < cr["talk1"] - 0.2 else None,
          mood="sad" if during(s, "runny") or (during(s, "wait") and t > wt["t0"] + 1.4) else None)
    if cr["t0"] + 0.5 <= t < cr["talk1"] - 0.3:
        egg(c, bx + 150, GY - 200 + dog_bob(s, mouth(s, "bruno")), cracked=False, s=0.9)
    kiki(c, s, KX, look=(1, 0))

def egg_overlay(c, s):
    t = s.t; th, co = B_(s, "thermo"), B_(s, "cool")
    if not (th["t0"] <= t < co["t1"] + 0.3): return
    a = ease(prog(t, th["t0"], th["t0"] + 0.4)) * (1 - ease(prog(t, co["t1"] - 0.2, co["t1"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW HOT?")
    p1 = ease(prog(t, th["t0"] + 0.6, th["t0"] + 2.0)); p2 = ease(prog(t, th["t0"] + 3.0, th["t0"] + 4.4))
    cool = ease(prog(t, co["t0"] + 0.3, co["t0"] + 1.5))
    thermometer(c, x0 + 190, y0 + 300, 0.60 * p1 - 0.06 * cool, "GROUND", (1.0, 0.55, 0.15), a=a)
    label(c, "ABOUT 60 °C", x0 + 190, y0 + 78, 32, a=a * p1)
    thermometer(c, x0 + 470, y0 + 300, 0.65 * p2, "EGG COOKS", (0.90, 0.20, 0.20), a=a)
    label(c, "ABOUT 65 °C", x0 + 470, y0 + 78, 32, a=a * p2)
    if cool > 0:
        arrow(c, x0 + 250, y0 + 170, x0 + 250, y0 + 225, a=a * cool, col=(0.30, 0.55, 0.95))

# ---------- 8 rainbow (meadow)
def w_rainbow(c, s):
    t = s.t; rn = B_(s, "run")
    k = ease(prog(t, rn["t0"], rn["t0"] + 0.6)) * (1 - ease(prog(t, B_(s, "drop")["t0"], B_(s, "drop")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 300 * k, 1.0)
    return camx, zoom, lambda: _w_rainbow(c, s)

def _w_rainbow(c, s):
    t = s.t; T = s.T
    ch, rn = B_(s, "chase"), B_(s, "run")
    bx = BX
    if t >= ch["talk1"] - 0.3:
        bx = lerp(BX, 1700, ease(prog(t, ch["talk1"] - 0.3, rn["t1"])))
        if t >= B_(s, "drop")["t0"]: bx = lerp(1700, BX, ease(prog(t, B_(s, "drop")["t0"], B_(s, "drop")["t0"] + 1.0)))
    running = ch["talk1"] - 0.3 <= t < rn["t1"]
    hop = -abs(math.sin(T * 9)) * 26 if running else 0
    bruno(c, s, bx, look=(1, 0) if t < B_(s, "drop")["t0"] else (-1, 0), jump=hop, pose="both_up" if running else None,
          mood="sad" if during(s, "puff") and s.cur["who"] != "bruno" else None)
    if during(s, "puff"):
        for i in range(3): drop(c, bx - 110 + 50 * i, GY - 300, 0.8)
    kiki(c, s, KX, look=(1, -0.4))
    s.rb_x = bx

def rainbow_overlay(c, s):
    t = s.t; T = s.T
    dr, an, ci = B_(s, "drop"), B_(s, "angle"), B_(s, "circle")
    # the rainbow over the meadow: its foot keeps sliding away from Bruno
    away = getattr(s, "rb_x", BX)
    foot = max(away + 520, 1500) if s.t < dr["t0"] else 1500 + 200 * math.sin(T * 0.3)
    a = 0.85 * (1 - ease(prog(t, s.seg["dur"] - 2.0, s.seg["dur"] - 0.8)))
    rainbow(c, foot - 620, 1080 + 260, 1000, a=a * 0.8, w=26)
    x0, y0, w, h = 1180, 250, 660, 440
    if dr["t0"] <= t < dr["t1"] + 0.3:
        pa = ease(prog(t, dr["t0"], dr["t0"] + 0.4)) * (1 - ease(prog(t, dr["t1"] - 0.2, dr["t1"] + 0.3)))
        panel(c, x0, y0, w, h, pa, tag="INSIDE A RAINDROP")
        cx, cy, R = x0 + 360, y0 + 230, 140
        c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0.80, 0.92, 1.0, pa); c.fill_preserve(); c.set_source_rgba(*INK, pa); c.set_line_width(6); c.stroke()
        c.move_to(x0 + 30, cy - 70); c.line_to(cx - 115, cy - 70); c.set_source_rgba(1, 0.9, 0.3, pa); c.set_line_width(10); c.stroke()
        cols = [(0.90, 0.20, 0.20), (1.0, 0.85, 0.15), (0.30, 0.75, 0.30), (0.20, 0.55, 0.95), (0.60, 0.30, 0.75)]
        for i, col in enumerate(cols):
            c.move_to(cx - 115, cy - 70); c.line_to(cx + 120, cy + 70 - 8 * i); c.line_to(cx - 70, cy + 118 - 4 * i); c.line_to(x0 + 40, cy + 200 - 18 * i)
            c.set_source_rgba(*col, pa); c.set_line_width(4); c.stroke()
        label(c, "SUNLIGHT", x0 + 110, cy - 90, 28, a=pa)
    elif an["t0"] <= t < an["t1"] + 0.3:
        pa = ease(prog(t, an["t0"], an["t0"] + 0.4)) * (1 - ease(prog(t, an["t1"] - 0.2, an["t1"] + 0.3)))
        panel(c, x0, y0, w, h, pa, tag="SUN BEHIND YOU")
        sun(c, x0 + 90, y0 + 110, T, a=pa) if False else None
        c.arc(x0 + 90, y0 + 110, 40, 0, 2 * math.pi); c.set_source_rgba(1, 0.86, 0.25, pa); c.fill()
        c.arc(x0 + 250, y0 + 330, 26, 0, 2 * math.pi); c.set_source_rgba(*IZ.TAN, pa); c.fill_preserve(); c.set_source_rgba(*INK, pa); c.set_line_width(4); c.stroke()
        label(c, "YOU", x0 + 250, y0 + 395, 28, a=pa)
        rainbow(c, x0 + 470, y0 + 360, 160, a=pa, w=14)
        c.set_dash([10, 10]); c.move_to(x0 + 250, y0 + 330); c.line_to(x0 + 400, y0 + 215); c.set_source_rgba(*INK, pa); c.set_line_width(3); c.stroke(); c.set_dash([])
        label(c, "42°", x0 + 360, y0 + 300, 30, a=pa)
    elif ci["t0"] <= t < ci["t1"] + 0.3:
        pa = ease(prog(t, ci["t0"], ci["t0"] + 0.4)) * (1 - ease(prog(t, ci["t1"] - 0.2, ci["t1"] + 0.3)))
        panel(c, x0, y0, w, h, pa, tag="FROM A PLANE")
        c.save(); rrect(c, x0 + 16, y0 + 40, w - 32, h - 56, 20); c.clip()
        c.set_source_rgba(0.80, 0.89, 0.98, pa); c.paint()                # the cloud deck below the plane
        for i in range(14):
            R = random.Random(i + 40); c.arc(x0 + R.uniform(0, w), y0 + R.uniform(40, h), R.uniform(40, 80), 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.55 * pa); c.fill()
        c.restore()
        rainbow(c, x0 + w / 2, y0 + 240, 165, a=pa, full=True, w=16)
        plane_shadow(c, x0 + w / 2, y0 + 240, 0.75, a=pa)

def plane_shadow(c, x, y, s=1.0, a=1.0):
    """Top-down silhouette of an airliner (its shadow on the cloud deck)."""
    c.save(); c.translate(x, y); c.rotate(-0.5); c.scale(s, s)
    c.move_to(0, -70); c.curve_to(10, -66, 10, -50, 10, -40); c.line_to(10, 50); c.curve_to(10, 62, 4, 70, 0, 72)
    c.curve_to(-4, 70, -10, 62, -10, 50); c.line_to(-10, -40); c.curve_to(-10, -50, -10, -66, 0, -70); c.close_path()
    for sg in (-1, 1):
        c.move_to(sg * 8, -12); c.line_to(sg * 82, 16); c.line_to(sg * 82, 28); c.line_to(sg * 8, 14); c.close_path()
        c.move_to(sg * 6, 48); c.line_to(sg * 30, 62); c.line_to(sg * 30, 69); c.line_to(sg * 6, 62); c.close_path()
    c.set_source_rgba(0.22, 0.25, 0.33, 0.85 * a); c.fill(); c.restore()

# ---------- 9 snow (meadow, winter)
def w_snow(c, s):
    t = s.t
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_snow(c, s)

def scarf(c, x, y, col):
    rrect(c, x - 70, y - 12, 140, 34, 14); fill_stroke(c, col, lw=4)
    rrect(c, x + 30, y + 10, 34, 80, 12); fill_stroke(c, col, lw=4)

def _w_snow(c, s):
    t = s.t; T = s.T
    tg = B_(s, "tongue")
    bruno(c, s, BX, look=(0.2, -1) if during(s, "tongue") else (-1, 0), mood="excited" if during(s, "tongue") else None)
    bob = dog_bob(s, mouth(s, "bruno"))
    scarf(c, BX, GY - 152 + bob, (0.90, 0.25, 0.30))
    if during(s, "tongue"):
        ell(c, BX, GY - 160 + bob, 16, 26); c.set_source_rgb(1.0, 0.5, 0.55); c.fill()
    kiki(c, s, KX, look=(1, 0), pose="up" if t >= B_(s, "lens")["t0"] and t < B_(s, "grow")["t0"] else None)
    scarf(c, KX, GY - 150 + 5 * math.sin(T * 2 * math.pi * 0.8), (0.25, 0.45, 0.90))

def snow_overlay(c, s):
    t = s.t; T = s.T; zm, gr = B_(s, "zoom"), B_(s, "grow")
    if not (zm["t0"] <= t < B_(s, "stamp")["t0"] + 0.3): return
    a = ease(prog(t, zm["t0"], zm["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "stamp")["t0"] - 0.2, B_(s, "stamp")["t0"] + 0.3)))
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="UNDER THE MAGNIFIER", dark=True)
    for i, k_ in enumerate((0, 1, 2)):
        p = back(prog(t, zm["t0"] + 0.3 + 0.3 * i, zm["t0"] + 0.7 + 0.3 * i))
        snowflake(c, x0 + 130 + 200 * i, y0 + 200, 85 * p, k_, a=a)
    if t >= gr["t0"]:
        p = ease(prog(t, gr["t0"] + 0.5, gr["t0"] + 1.2))
        for i, lab in enumerate(("COLDER", "WARMER", "WETTER", "DRIER")):
            label(c, lab, x0 + 105 + 150 * i, y0 + 390, 30, a=a * p * clamp((t - gr["t0"] - 0.8 - 0.6 * i) * 3), col=(0.75, 0.88, 1.0))

# ---------- outro (river)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T; fe = B_(s, "fish_end")
    bruno(c, s, BX + 40, look=(-1, 0) if t < fe["t0"] + 0.85 else (0.2, -1), mood="shock" if t >= fe["t0"] + 0.85 else None)
    fish_landing(c, s, BX + 40, GY - 335 + dog_bob(s, mouth(s, "bruno")), fe["t0"] + 0.3, T)
    kiki(c, s, KX, look=(1, 0))
    s.bolt_to = c.user_to_device(1500, RIVER_Y)

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]

WORLD = {"intro": w_intro, "animals": w_animals, "lightning": w_lightning, "thunder": w_thunder, "clouds": w_clouds,
         "silver": w_silver, "redsky": w_redsky, "egg": w_egg, "rainbow": w_rainbow, "snow": w_snow, "outro": w_outro}

def weather_overlays(c, s):
    k = s.seg["key"]
    f = {"animals": animals_overlay, "lightning": lightning_overlay, "thunder": thunder_overlay, "clouds": clouds_overlay,
         "silver": silver_overlay, "redsky": redsky_overlay, "egg": egg_overlay, "rainbow": rainbow_overlay, "snow": snow_overlay}.get(k)
    if f: f(c, s)

# ================================================================== thumbnail
def thumbnail(env):
    """Fish raining on Bruno under an upside-down umbrella: IT RAINED FISH?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 80.0, 1.2
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "river", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1240
    bruno(c, s, bx, look=(0.3, -1), pose="both_up", mood="shock")
    umbrella(c, bx + 150, GY - 220, 0.8, flip=True)
    C.snack_fish(c, bx, GY - 335, 0.9, 0.2)
    c.restore()
    E.paint_layer(c, "river", "front", camx, zoom)
    storm_sky(c, s, 0.8); rain(c, 0.3, 0.8)
    for i, (fx, fy, r) in enumerate(((1250, 200, 0.6), (1600, 330, -0.4), (1780, 120, 1.0), (1450, 470, 2.0), (1100, 380, -1.0))):
        C.snack_fish(c, fx, fy, 1.1, r)
    big_text(c, "IT RAINED", 560, 300, 190, fill=(1, 1, 1), sw=20)
    big_text(c, "FISH?!", 560, 500, 230, fill=(1, 0.86, 0.3), sw=22)
    c.save(); c.translate(560, 610); c.rotate(math.radians(-4))
    big_text(c, "9 WEATHER MYTHS TESTED", 0, 0, 60, fill=(0.55, 0.85, 1.0), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("RAINING FISH?", "fish"), ("LIGHTNING STRIKES TWICE?", "lightning"), ("CLOUDS WEIGH NOTHING?", "cloud"),
             ("A POT OF GOLD?", "rainbow"), ("FRY AN EGG OUTSIDE?", "egg"), ("NO TWO SNOWFLAKES ALIKE?", "snow")]
E.MONTAGE_ART = montage_weather
E.TITLE_SUB = "Weather sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = weather_overlays
E.FRAME_FILTER = weather_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "fishfall", "montage", "title", "card", "guess", "spout", "lift", "carry", "desert", "frog", "stamp", "idiom",
             "strike1", "hug", "run", "strike2", "tower", "safe", "flash", "count", "boom", "race", "km", "jump", "fall", "wet",
             "drops", "weigh", "float", "cover", "glow", "explain", "bucket", "splash", "west", "move", "crack", "wait", "runny",
             "thermo", "cool", "chase", "puff", "drop", "angle", "circle", "tongue", "zoom", "grow", "board_fill", "fish_end", "end")
E.TEXTS = dict(
    title="It Really Rained Fish! Weather Sayings Put to the Test 🐟",
    hook=("Can it really rain animals? Does lightning never strike twice? How heavy is a fluffy cloud? "
          "Kiki and Bruno put nine famous weather sayings to the test, and learn what each saying really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: fish falling on Lajamanu, Australia (2010) and waterspouts, lightning strikes on the "
           "Empire State Building, Roy Sullivan (struck seven times), lightning about five times hotter than the Sun's surface, the speed of sound (about 3 seconds per kilometre), the weight of a cumulus cloud (USGS), "
           "silver linings, red sky at night, pavement temperatures and egg proteins, how rainbows form (42 degrees), "
           "and snow crystal growth (Nancy Knight's twin crystals, 1988). In a storm, go inside a building or a car."),
    hashtags="#IdiomZoo #weather #idioms #learnenglish #mythbusting #funfacts",
    tags=["idiom zoo", "weather myths", "weather facts", "idioms", "english idioms", "learn english", "raining fish",
          "raining cats and dogs", "lightning never strikes twice", "how far away is the storm", "how heavy is a cloud",
          "silver lining", "red sky at night", "fry an egg on the sidewalk", "end of the rainbow", "no two snowflakes alike",
          "myth busting"])

if __name__ == "__main__":
    E.main(sys.argv)
