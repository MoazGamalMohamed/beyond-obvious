# -*- coding: utf-8 -*-
"""What If Lab: "What If You Fell Into a Black Hole?" (long-form, ~8.5 min). Slot: Sun 14 Feb 2027.

Premise: you fall into a black hole. Which one you pick decides everything: a small one tears you apart long
before its edge; a giant one lets you cross the edge without feeling a thing, and then there's no way back.
Visuals: NASA Goddard SVS public-domain visualizations (svs.gsfc.nasa.gov 14619, 14620, 14576), lf_hole.py drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 14 2026; computed from r_s = 2GM/c^2 and rounded on screen):
- Schwarzschild radius r_s = 2GM/c^2: about 2.95 km per solar mass. Earth's mass -> ~9 mm; the Sun -> ~3 km;
  10 Suns -> ~30 km.
- Sagittarius A*: about 4 million solar masses (EHT 2022: 4.0 million; other estimates ~4.3 million), horizon
  radius ~12 million km (~0.085 AU, about a fifth of Mercury's orbital radius of 0.39 AU). First image released
  May 12 2022 by the Event Horizon Telescope; about 27,000 light-years away.
- M87*: about 6.5 billion solar masses, horizon radius ~1.9e13 m (~130 AU, roughly four times Neptune's orbit of
  30 AU); first image of a black hole, released April 10 2019 (EHT).
- Tidal stretching: head-to-foot difference for a ~2 m person = 4GM/r^3. 10 Suns: reaches ~100 g at ~1,700 km
  (horizon 30 km). Sgr A* at its horizon: ~0.001 m/s^2, about a ten-thousandth of g. "Spaghettification" was
  popularized by Stephen Hawking's A Brief History of Time (1988).
- Seen from far away, an infalling object appears to slow, redden and dim as it approaches the horizon and
  never quite crosses (gravitational time dilation + redshift); the faller's own clock ticks normally and
  crosses in finite time.
- Inside the horizon every future path leads to the centre; the longest proper time from horizon to singularity
  is pi G M / c^3: ~0.15 ms for 10 Suns, ~1 min for Sgr A*, ~1 day (~28 h) for M87*.
- Light can orbit a black hole at 1.5 r_s (the photon sphere); the bright ring in the EHT images comes from light
  bent around the hole; the far side of the accretion disk is lensed into view above and below the shadow.
- Replacing the Sun with a black hole of the same mass would not change Earth's orbit (same mass, same gravity
  at 1 AU); its horizon would be ~6 km across.
- Escape velocity at the horizon equals the speed of light; nothing gets back out.
- Nearest known black hole: Gaia BH1, ~1,560 light-years away (El-Badry et al. 2022, from Gaia data), about 10
  solar masses, quiet (no disk).
- Hawking radiation (1974): black holes very slowly lose mass; a stellar-mass one would take vastly longer than
  the current age of the Universe (~10^67 years) to evaporate.
"""

TITLE = "What If You Fell Into a Black Hole?"
SLUG = "WhatIfLab_If_You_Fell_Into_a_Black_Hole"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Fall"),
    ("hour",    "Pick Your Black Hole"),
    ("week",    "Spaghetti"),
    ("year",    "The Gentle Giant"),
    ("k1000",   "Frozen at the Edge"),
    ("million", "Inside"),
    ("payoff",  "Should You Worry?"),
]

PAL = {   # (deep bg tint, accent, accent2): space black, disk orange, violet
    "cold":    ("06060c", "FFB347", "B9A0FF"),
    "hour":    ("07070f", "FFB347", "B9A0FF"),
    "week":    ("0a0608", "FF8A4C", "FFB347"),
    "year":    ("06070f", "B9A0FF", "FFB347"),
    "k1000":   ("0a0607", "FF6B5C", "FFB347"),
    "million": ("05050a", "FFD36B", "B9A0FF"),
    "payoff":  ("07080f", "FFD36B", "FFB347"),
}

NASAV = "https://images-assets.nasa.gov/video/"


SVS = "https://svs.gsfc.nasa.gov/vis/a010000/"
GSFC = "NASA Goddard Space Flight Center / J. Schnittman and B. Powell (public domain)"


def nasa(i, kind="~large", **kw):
    return dict(url=NASAV + i + "/" + i + kind + ".mp4", credit="NASA (public domain)", **kw)


CLIPS = {
    # NASA Goddard Scientific Visualization Studio (public domain), fetched straight from svs.gsfc.nasa.gov;
    # visualizations by J. Schnittman and B. Powell. All frames checked Dec 14: no text, logos or title cards.
    "appr":   dict(url=SVS + "a014600/a014619/1-Approaching_a_black_hole-HD.mp4", credit=GSFC),      # 15 s
    "orbit":  dict(url=SVS + "a014600/a014619/2-Orbiting_a_black_hole-HD.mp4", credit=GSFC),         # 15 s
    "pull":   dict(url=SVS + "a014600/a014619/3-Pulling_back_from_a_black_hole-HD.mp4", credit=GSFC), # 23 s
    "close":  dict(url=SVS + "a014600/a014619/4-Black_hole_up_close-HD.mp4", credit=GSFC),           # 15 s
    "bare":   dict(url=SVS + "a014600/a014620/2-Approaching_a_bare_black_hole-HD.mp4", credit=GSFC), # 15 s, horizon fills frame
    "tde":    dict(url=SVS + "a014600/a014620/3-Tidal_disruption_by_black_hole-HD.mp4", credit=GSFC),# 20 s, a star torn apart
    "plunge": dict(url=SVS + "a014500/a014576/14576_BH_Plunge_Rectilinear_2160x1080_30.mp4", credit=GSFC,
                   crop="iw*0.8889:ih:iw*0.0556:0"),                                                  # 58 s, falling in
    "flyby":  dict(url=SVS + "a014500/a014576/14576_BH_FlyBy_Rectilinear_2160x1080_30.mp4", credit=GSFC,
                   crop="iw*0.8889:ih:iw*0.0556:0"),                                                  # 66 s
}

NEXT = dict(when="Next Sunday", title="WHAT IF EARTH STOPPED SPINNING?",
            line="Next Sunday: what if Earth suddenly stopped spinning? Spoiler: you'd keep going, at about sixteen hundred kilometres an hour.",
            card="Next Sunday: What If Earth Stopped Spinning?")
COMMENT = "Small black hole or giant one: which would you rather fall into, and why? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You're falling into a black hole. There's no rocket, no rope, no way to turn around. Just you, and the dark.",
      title="YOU'RE FALLING INTO A BLACK HOLE", imgs=["clip:appr@1*0.8"]),
    S("cold", "shot",
      "Ahead of you, a disk of gas glows white hot, swirling around a perfect circle of nothing.",
      viz="hole", vopt={"spin": True}),
    S("cold", "shot",
      "What happens next depends on one choice you made before you jumped. Not how fast you were going, not what you were wearing. Which black hole you picked.",
      imgs=["clip:appr@6*0.8"]),
    S("cold", "statement",
      "Pick a small one, and you die long before the edge. Pick a giant, and you won't feel a thing. At first.",
      title="SMALL OR GIANT?", imgs=["clip:orbit@2*0.8"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. PICK YOUR BLACK HOLE ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "A black hole is what you get when so much mass is squeezed into so little space that, close enough to it, even light can't climb back out.",
      viz="hole", vopt={"names": True}),
    S("hour", "shot",
      "The boundary where that happens is called the event horizon. It isn't a surface. There's nothing there to touch. It's just the line past which there's no way back.",
      viz="hole", vopt={"names": True}),
    S("hour", "shot",
      "And its size has a surprisingly simple formula. Double the mass, and you double the size of the edge. Every Sun's worth of mass adds about three kilometres.",
      viz="formula"),
    S("hour", "shot",
      "Squeeze the whole Earth into a black hole, and the edge would be the size of a marble. Squeeze the Sun, and the edge would sit just three kilometres from the centre, smaller than a small town.",
      viz="sizes", vopt={"upto": 2}),
    S("hour", "shot",
      "Most black holes that form from dying stars are a few to a few dozen times the Sun's mass. Ten Suns gives you an edge about thirty kilometres out. That's our small one.",
      viz="sizes", vopt={"upto": 3}),
    S("hour", "shot",
      "And then there are the giants. At the centre of our galaxy sits Sagittarius A star, about four million times the mass of the Sun. Its edge would reach about a fifth of the way to Mercury's orbit.",
      viz="sizes", vopt={"upto": 4}),
    S("hour", "shot",
      "In twenty twenty two, the Event Horizon Telescope, a network of radio dishes spread across the planet, released its picture: a glowing ring around a dark shadow.",
      viz="hole", vopt={"names": True}),
    S("hour", "shot",
      "Three years earlier, the same telescope had photographed an even bigger one, in the galaxy M eighty seven. Six and a half billion Suns. Its edge would reach about four times farther out than Neptune.",
      viz="sizes"),
    S("hour", "statement",
      "Same physics, very different fates. Let's start small.",
      title="SAME PHYSICS, DIFFERENT FATES", imgs=["clip:orbit@7*0.8"]),

    # ==================== 2. SPAGHETTI ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "You fall feet first toward the small black hole, ten times the mass of the Sun. Gravity gets stronger the closer you get, and that's the problem.",
      viz="tidal"),
    S("week", "shot",
      "Your feet are about two metres closer than your head, so they're pulled harder. Far away, the difference is nothing. Near a small black hole, it grows brutally fast.",
      viz="tidal"),
    S("week", "shot",
      "You're stretched head to toe and squeezed from the sides, like toothpaste through a tube. Physicists really do have a name for this. They call it spaghettification.",
      viz="tidal"),
    S("week", "shot",
      "By about seventeen hundred kilometres out, the pull on your feet beats the pull on your head by about a hundred times Earth's gravity. Nobody survives that.",
      viz="tear"),
    S("week", "shot",
      "And the edge of this black hole is only thirty kilometres out. You'd be torn apart more than a thousand kilometres before you ever reached it.",
      viz="tear"),
    S("week", "shot",
      "The same thing happens to whole stars that wander too close to a black hole. Astronomers see them ripped into long streams of gas that flare up as they swirl in.",
      imgs=["clip:tde@5*0.8"]),
    S("week", "statement",
      "A small black hole never lets you reach its edge in one piece.",
      title="NEVER IN ONE PIECE", imgs=["clip:tde@12*0.8"]),

    # ==================== 3. THE GENTLE GIANT ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Now try the giant, Sagittarius A star, four million Suns. Here's the twist: the bigger the black hole, the gentler its edge.",
      viz="sizes", vopt={"upto": 4}),
    S("year", "shot",
      "The edge is so far from the centre that, by the time you get there, the stretching force across your body is tiny. About a ten-thousandth of Earth's gravity.",
      viz="tidal", vopt={"big": True}),
    S("year", "shot",
      "Less than the difference you'd feel from leaning forward in your chair. You're falling at nearly the speed of light, and you feel weightless, perfectly fine.",
      viz="tidal", vopt={"big": True}),
    S("year", "shot",
      "On the way in, the light around you does strange things. Gravity bends it, so you can see the far side of the glowing disk wrapped up over the top of the hole.",
      viz="hole", vopt={"names": True}),
    S("year", "shot",
      "At one and a half times the radius of the edge, light itself can travel in a circle around the black hole. That thin ring is what made the bright circle in those famous pictures.",
      imgs=["clip:close@2*0.8"]),
    S("year", "shot",
      "And then you cross the event horizon. No bump, no flash, no warning sign. Locally, nothing marks the moment at all.",
      imgs=["clip:bare@3*0.8"]),
    S("year", "statement",
      "You've just crossed the point of no return, and you didn't even notice.",
      title="YOU DIDN'T EVEN NOTICE", imgs=["clip:bare@8*0.8"]),

    # ==================== 4. FROZEN AT THE EDGE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now imagine a friend watching you from a safe distance, far away. What they see is completely different.",
      viz="clocks"),
    S("k1000", "shot",
      "Near a black hole, time runs slower compared to time far away. So as you fall, your friend sees your watch tick slower, and slower, and slower.",
      viz="clocks"),
    S("k1000", "shot",
      "The light from you gets stretched too, sliding toward red, then dimming, until you fade out completely, hovering just above the edge.",
      viz="clocks"),
    S("k1000", "shot",
      "From their point of view, you never quite fall in. From yours, you crossed long ago. Both are right. That's relativity.",
      imgs=["clip:flyby@14*0.8"]),
    S("k1000", "shot",
      "If you like your end of the universe served with real science, follow What If Lab. There's a new what if every Sunday.",
      title="FOLLOW: A NEW WHAT IF EVERY SUNDAY", imgs=["clip:flyby@40*0.8"]),
    S("k1000", "statement",
      "To the outside world, you're frozen at the edge forever.",
      title="FROZEN AT THE EDGE", imgs=["clip:close@7*0.8"]),

    # ==================== 5. INSIDE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Inside the edge, something deeply strange has happened. Space and time have, in a sense, swapped roles.",
      imgs=["clip:plunge@20*0.8"]),
    S("million", "shot",
      "Out here, you can stand still, but you can't stop moving forward in time. In there, you can't stop moving toward the centre. The centre isn't a place in front of you. It's your future.",
      viz="hole", vopt={"spin": True}),
    S("million", "shot",
      "Fire your rockets in any direction, and you just get there sooner. Every path you could take ends in the same place.",
      imgs=["clip:plunge@33*0.8"]),
    S("million", "shot",
      "How long do you have? For the small black hole, less than a thousandth of a second. For Sagittarius A star, about a minute. For the true monster, M eighty seven star, six and a half billion Suns, about a day.",
      viz="inside"),
    S("million", "shot",
      "What happens at the very centre, nobody knows. Our best theory of gravity predicts infinite density there, which really means the theory has run out. That's one of the biggest open questions in physics.",
      imgs=["clip:plunge@44*0.8"]),
    S("million", "shot",
      "And even black holes don't last forever. In nineteen seventy four, Stephen Hawking showed they should leak a faint glow and very slowly shrink. For one the size of a dying star, that takes far, far longer than the universe has existed.",
      imgs=["clip:pull@2*0.8"]),
    S("million", "statement",
      "Inside a black hole, the centre isn't a place. It's a moment you can't avoid.",
      title="THE CENTRE IS A MOMENT", imgs=["clip:plunge@50*0.8"]),

    # ==================== 6. SHOULD YOU WORRY? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So should you worry about falling into one? Here's the good news. A black hole doesn't suck things in like a vacuum cleaner.",
      viz="swap"),
    S("payoff", "shot",
      "If the Sun were swapped for a black hole of exactly the same mass, Earth would keep the very same orbit. It would get dark and cold, as we saw last week, but nothing would get pulled in.",
      viz="swap"),
    S("payoff", "shot",
      "And the nearest black hole we know of, Gaia BH one, is about fifteen hundred and sixty light-years away. It's quiet, with no glowing disk, which is why it took until twenty twenty two to find.",
      viz="nearest"),
    S("payoff", "shot",
      "So, to sum it all up.",
      viz="recap", vopt={"upto": 1}),
    S("payoff", "shot",
      "A small black hole turns you into spaghetti long before its edge. A giant lets you cross the edge in perfect comfort.",
      viz="recap", vopt={"upto": 2}),
    S("payoff", "shot",
      "Your friend outside sees you freeze and fade at the edge. And inside, every path leads to the centre, in a minute, or a day, depending on which one you picked.",
      viz="recap"),
    S("payoff", "statement",
      "Choose your black hole wisely. It's the last choice you'll ever make.",
      title="CHOOSE WISELY", imgs=["clip:appr@8*0.8"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if you fell into a black hole? It depends on which one. A small one, ten times the Sun's mass, tears you into spaghetti more than a thousand kilometres before its edge. A giant one, like Sagittarius A* at the centre of our galaxy, lets you cross the edge without feeling a thing, and then there's no way back.

Inside: the simple formula for the size of a black hole, why the Earth would fit in a marble, spaghettification, why a friend watching from far away sees you freeze and fade at the edge, how long you'd last inside (a minute for Sgr A*, about a day for M87*), why the Sun turning into a black hole wouldn't pull Earth in, and the nearest known black hole, Gaia BH1.

Sources: Event Horizon Telescope (M87* 2019, Sgr A* 2022); El-Badry et al. 2022 (Gaia BH1); textbook general relativity (Schwarzschild radius, tidal forces, time dilation). Numbers are rounded."""

TAGS = "#blackhole #space #physics #whatif #whatiflab"

THUMB = {
    "img": "clip:appr@12",
    "lines": [("WHAT IF YOU FELL", "F4F7FB"), ("INTO A BLACK HOLE?", "FFB347")],
    "sub": "Pick the wrong one and you're spaghetti.",
    "size": 112,
}
