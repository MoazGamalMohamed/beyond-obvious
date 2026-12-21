# -*- coding: utf-8 -*-
"""What If Lab: "What If Earth Lost Its Oxygen for 5 Seconds?" (long-form, ~9 min). Slot: Sun 4 Apr 2027.

Premise, escalating: first every molecule of oxygen GAS in the air (O2, and ozone) vanishes for five seconds and
then comes back exactly as it was. Then the bigger version: every oxygen ATOM on Earth vanishes, including the
oxygen locked in water, rock and people. The film also checks three viral claims about this scenario.
Visuals: NASA / Wikimedia Commons PD, CC0 and CC BY footage (already mirrored for earlier films) and lf_oxygen.py
drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 21 2026; rounded on screen):
- Dry air by volume: nitrogen ~78 %, oxygen ~21 %, argon ~0.9 %. Sea-level pressure ~1013 hPa; removing O2 leaves
  ~800 hPa, about the pressure ~2,000 m up. Water boils at about 93-94 C at 800 hPa.
- Time of useful consciousness after sudden loss of cabin pressure at airliner altitudes (35,000-40,000 ft) is on
  the order of 15-60 s (FAA advisory material); five seconds without oxygen in the lungs is survivable.
- Combustion needs an oxidiser: flames, petrol and diesel engines and jet engines stop (jet engines are designed
  to be relit in flight). Fossil fuels made roughly 6 in 10 units of the world's electricity in 2023 (Ember /
  IEA); large turbine-generators keep spinning on stored rotational energy for seconds.
- Ozone (O3) in the stratosphere absorbs all UV-C and most UV-B. A few seconds of unfiltered sunlight is far below
  the dose that causes sunburn (which takes minutes even at high UV).
- Viral claims checked: concrete would not crumble in the gas-only version (its oxygen is bound in minerals);
  metals would not "cold weld" (their oxide layers stay; cold welding needs clean metal in a vacuum); the sky would
  stay blue (nitrogen does most of the scattering; it would be a little dimmer).
- By mass: Earth's crust ~46 % oxygen (the most common element in the crust), water ~89 %, the human body ~65 %;
  quartz is SiO2. Hydrogen + oxygen is the propellant of hydrogen rocket engines (e.g. the Space Shuttle main
  engines, RS-25).
- Great Oxidation Event ~2.4 billion years ago: oxygen made by cyanobacteria began to build up in the air; before
  that the air had almost no free oxygen. Banded iron formations record that era.
"""

TITLE = "What If Earth Lost Its Oxygen for 5 Seconds?"
SLUG = "WhatIfLab_If_Earth_Lost_Oxygen_for_5_Seconds"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Five Seconds"),
    ("hour",    "The First Second"),
    ("week",    "Every Flame Goes Out"),
    ("year",    "Three Myths"),
    ("k1000",   "Every Oxygen Atom"),
    ("million", "Five Seconds Later"),
    ("payoff",  "Where the Air Came From"),
]

PAL = {   # (deep bg tint, accent, accent2): night blue, oxygen cyan, flame orange
    "cold":    ("06080f", "6FE3FF", "FF9A4C"),
    "hour":    ("070a12", "6FE3FF", "FFD36B"),
    "week":    ("0d0806", "FF9A4C", "6FE3FF"),
    "year":    ("080a10", "B9A0FF", "6FE3FF"),
    "k1000":   ("0a0710", "FF6A8A", "6FE3FF"),
    "million": ("0c0806", "FFB347", "FF6A8A"),
    "payoff":  ("06100c", "7DE3A0", "6FE3FF"),
}

CLIPS = {   # Wikimedia files used by earlier films + a USGS public-domain lava clip (not throttled)
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),                                  # NASA, PD
    "mountains":  dict(file="File:The Himalayan - Mt.Everest Base Camp trek HD Time Lapse.webm", ss=10, t=90),
    "plane":      dict(file="File:Takeoff From Oakland International Airport (OAK).webm"),                 # CC0
    "bloom":      dict(file="File:An Ocean in Bloom (SVS14648 - NHQ 2024 0724 AnOceanInBloom PROMO3).webm"), # NASA, PD
    "city":       dict(file="File:Time-lapse of New York City skyline July 2023.webm", ss=0, t=60),
    "boil":       dict(file="File:Boiling water - 2025 jan 9.webm"),
    "lava":       dict(url="https://usgs-ocapsv2-public-input-media.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/video/multimediaFile-2249.mp4",
                       ss=7.8, t=30, crop="iw*0.88:ih*0.88:iw*0.12:0",   # skip the title cards; crop drops the USGS corner bug
                       credit="Kilauea fissure 8 lava flows, 2018, U.S. Geological Survey / Hawaiian Volcano Observatory (public domain)"),
}

NEXT = dict(when="Next Sunday", title="WHAT IF BETELGEUSE EXPLODED TONIGHT?",
            line="Next Sunday: what if the giant star Betelgeuse exploded tonight? A second moon in the sky, and the question of whether we're safe.",
            card="Next Sunday: What If Betelgeuse Exploded Tonight?")
COMMENT = "Oxygen vanishes for five seconds. Where would you most want to be standing? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Right now, every bit of oxygen in the air disappears. Not for a day. Not for an hour. For five seconds. Then it comes back.",
      title="FIVE SECONDS WITHOUT OXYGEN", imgs=["clip:earthnight@20"]),
    S("cold", "shot",
      "Five seconds sounds like nothing. You can hold your breath for longer than that. So surely nothing much would happen?",
      viz="clock5"),
    S("cold", "shot",
      "In fact, the whole planet would feel it. Every flame on Earth would go out at once. Your ears would pop. And the internet is full of wild claims about what else would happen.",
      viz="flames", vopt={"out": True}),
    S("cold", "shot",
      "So let's test them. First the gentle version, where only the oxygen in the air vanishes. Then the terrifying one, where every single oxygen atom on Earth goes with it.",
      viz="atoms", vopt={"tease": True}),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the air itself. It's mostly nitrogen, about seventy eight percent. Oxygen is about twenty one percent. The last one percent is mostly argon.",
      viz="airmix"),
    S("hour", "shot",
      "So when the oxygen vanishes, about a fifth of the air is suddenly gone, everywhere at once. The air pressure drops by a fifth in an instant.",
      viz="airmix", vopt={"gone": True}),
    S("hour", "statement",
      "In one second, the whole planet jumps two kilometres up a mountain.",
      title="TWO KILOMETRES UP, INSTANTLY", imgs=["clip:mountains@12"]),
    S("hour", "shot",
      "That's the air pressure you'd find about two thousand metres up. Except nobody climbed. Every person on Earth gets there at the same moment, and every ear on the planet pops.",
      viz="ear"),
    S("hour", "shot",
      "It's the feeling you get in a plane as it climbs, squeezed into a single second. The air trapped behind your eardrums pushes outwards, hard.",
      imgs=["clip:plane@10"]),
    S("hour", "shot",
      "Even a pot on the stove notices. At that lower pressure, water boils at around ninety three degrees instead of a hundred, so for five seconds every boiling pot bubbles up harder.",
      imgs=["clip:boil@2"]),
    S("hour", "shot",
      "And what about breathing? The air in your lungs loses its oxygen too. But your blood is still carrying plenty, and five seconds is far shorter than you can hold your breath.",
      viz="lungs"),
    S("hour", "shot",
      "Pilots train for losing cabin pressure at cruising height, where there's almost no oxygen to breathe. They get around fifteen seconds or more before they're in trouble. Five seconds, you'd get through.",
      viz="lungs", vopt={"timer": True}),

    # ==================== 2. EVERY FLAME GOES OUT ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Fire is the big one. A flame is fuel joining with oxygen, fast, and giving out heat and light. Take the oxygen away and there is nothing to burn with.",
      viz="flames"),
    S("week", "shot",
      "So at the same moment, every candle, every campfire, every gas stove, every forest fire on the planet goes out. All of them, together.",
      viz="flames", vopt={"out": True}),
    S("week", "statement",
      "For the first time in hundreds of millions of years, there is no fire anywhere on Earth.",
      title="NO FIRE ANYWHERE", viz="flames", vopt={"out": True}),
    S("week", "shot",
      "Every engine that burns fuel stalls. Cars cough to a stop in the middle of the road. And high above, the jet engines on tens of thousands of planes flame out.",
      viz="engines"),
    S("week", "shot",
      "That sounds like a disaster, but jet engines are built to be restarted in the air. When the oxygen returns five seconds later, pilots go through their relight checklist, and the planes glide while they do.",
      viz="engines", vopt={"relight": True}),
    S("week", "shot",
      "Then there's electricity. Around six in every ten units of the world's power come from burning coal, gas or oil. Every one of those burners goes out.",
      viz="grid"),
    S("week", "shot",
      "But the giant turbines in power stations weigh hundreds of tonnes, and they keep spinning on their own momentum for those few seconds. In most places the lights would probably just flicker.",
      viz="grid", vopt={"spin": True}),
    S("week", "shot",
      "And even volcanoes would change. The glowing lava doesn't need oxygen to stay hot. But the flames dancing on top, where gases burn in the air, would wink out.",
      imgs=["clip:lava@8"]),

    # ==================== 3. THREE MYTHS ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Search for this online, and you'll find some dramatic claims. Let's put three of them to the test.",
      viz="myths", vopt={"upto": 0}),
    S("year", "shot",
      "Claim one: every concrete building crumbles, because concrete is held together by oxygen. But that oxygen isn't gas. It's locked inside the minerals, bonded tight. Losing the air doesn't touch it.",
      viz="myths", vopt={"upto": 1}),
    S("year", "shot",
      "Claim two: metal parts would weld themselves together. That can happen in space, with perfectly clean metal. But on Earth every metal is coated in a thin skin of oxide, and that skin stays put.",
      viz="myths", vopt={"upto": 2}),
    S("year", "shot",
      "Claim three: the sky goes black. It doesn't. The blue of the sky comes mostly from light bouncing off nitrogen. With a fifth of the air gone, the sky would just be a little paler for five seconds.",
      viz="myths", vopt={"upto": 3}),
    S("year", "shot",
      "But one thing really would change up there. High above us, a thin layer of ozone, a special form of oxygen, soaks up the Sun's most dangerous ultraviolet light.",
      viz="ozone"),
    S("year", "shot",
      "For five seconds, that shield is gone, and harsh ultraviolet pours straight down to the ground. It sounds terrifying. But a sunburn takes minutes of exposure, even on the brightest day. Five seconds isn't enough.",
      viz="ozone", vopt={"open": True}),
    S("year", "shot",
      "So in the gentle version, the world gets a fright, a pop in every ear, and a few seconds of darkness where the flames used to be. If you're enjoying this, follow What If Lab. There's a new film every Sunday.",
      title="FOLLOW: A NEW WHAT IF EVERY SUNDAY", imgs=["clip:city@4"]),

    # ==================== 4. EVERY OXYGEN ATOM ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now the terrifying version. This time it isn't just the gas. Every oxygen atom on Earth disappears, wherever it is, whatever it's part of.",
      viz="atoms"),
    S("k1000", "shot",
      "Oxygen is hiding almost everywhere. It's the most common element in the ground under your feet. Nearly half the weight of Earth's crust is oxygen.",
      viz="pies", vopt={"upto": 1}),
    S("k1000", "shot",
      "Water is two hydrogen atoms stuck to one oxygen. By weight, water is almost nine tenths oxygen. And your body is about two thirds oxygen, mostly in the water inside you.",
      viz="pies", vopt={"upto": 3}),
    S("k1000", "statement",
      "Take away the oxygen, and two thirds of you is gone.",
      title="TWO THIRDS OF YOU, GONE", viz="pies", vopt={"upto": 3}),
    S("k1000", "shot",
      "Every ocean, lake and raindrop loses its oxygen in the same instant. What's left is hydrogen, the lightest gas there is. The seas stop being water and burst into a vast cloud of gas.",
      viz="seagas"),
    S("k1000", "shot",
      "Rocks are mostly oxygen bonded to silicon and metals. Sand is silicon and oxygen. Without the oxygen, solid rock falls apart into loose dust, and the ground beneath every city gives way.",
      viz="crumble"),
    S("k1000", "shot",
      "In this version, concrete really would crumble, along with everything else. Nothing alive could survive even the first of those five seconds.",
      viz="crumble", vopt={"city": True}),

    # ==================== 5. FIVE SECONDS LATER ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "And then the five seconds are up, and the oxygen comes back. But it comes back into a world that's completely changed.",
      viz="clock5", vopt={"done": True}),
    S("million", "shot",
      "Remember the oceans that turned into hydrogen? That gas is now mixed with all the returning oxygen. Hydrogen and oxygen together is rocket fuel. It's exactly what fed the main engines of the Space Shuttle.",
      viz="rocketmix"),
    S("million", "statement",
      "In the worst version, the planet is covered in rocket fuel.",
      title="A PLANET OF ROCKET FUEL", viz="rocketmix"),
    S("million", "shot",
      "Given a spark, a mix like that burns back into water in a flash. What was once the ocean could reform in one enormous blast of heat and steam.",
      viz="rocketmix", vopt={"flash": True}),
    S("million", "shot",
      "So the gentle version is a strange five seconds that we'd all talk about for the rest of our lives. The atom version is the end of the world as we know it. The difference is one word: gas.",
      viz="versus"),

    # ==================== 6. WHERE THE AIR CAME FROM ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the strangest part. For about half of Earth's history, our planet had almost no oxygen in the air at all. You couldn't have breathed it.",
      viz="history", vopt={"upto": 1}),
    S("payoff", "shot",
      "Then, around two point four billion years ago, tiny ocean microbes called cyanobacteria started making oxygen from sunlight and water, and it began to build up in the air.",
      imgs=["clip:bloom@10"]),
    S("payoff", "shot",
      "Scientists call it the Great Oxidation Event. The oxygen rusted the iron dissolved in the seas, leaving red stripes in the rocks that we can still see today.",
      viz="history", vopt={"upto": 2}),
    S("payoff", "shot",
      "Today, plants on land and drifting plankton in the oceans keep topping it up, every day. The air you're breathing right now is a gift from billions of years of living things.",
      imgs=["clip:bloom@40"]),
    S("payoff", "shot",
      "So here's the whole story. Lose the oxygen gas for five seconds, and every ear pops, every flame goes out, and the ozone shield flickers. Scary, but survivable.",
      viz="orecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "Lose every oxygen atom, and the oceans, the rocks and two thirds of your own body go with it. Oxygen isn't just something we breathe. It's what most of our world is made of.",
      viz="orecap"),
    S("payoff", "statement",
      "It took life two billion years to fill the sky with oxygen. Five seconds without it would change everything.",
      title="TWO BILLION YEARS TO MAKE", imgs=["clip:earthnight@6"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Right now, every bit of oxygen on Earth vanishes, for just five seconds. What happens?

Inside: why every ear on the planet pops at once, why every flame and engine goes out, what happens to planes and the power grid, three viral claims put to the test (crumbling concrete, welding metal, a black sky), the ozone shield, and the terrifying version where every oxygen ATOM vanishes, from the oceans to the rocks to two thirds of your body. Plus: where Earth's oxygen came from in the first place.

Sources: NOAA / NASA atmospheric composition; FAA time of useful consciousness guidance; Ember Global Electricity Review (2024); USGS crustal abundance of elements; NASA Earth Observatory on the Great Oxidation Event. Footage: NASA and USGS (public domain), Wikimedia Commons (CC0 / CC BY). Figures are rounded."""

TAGS = "#whatif #oxygen #science #earth #whatiflab"

THUMB = {
    "img": "clip:earthnight@20",
    "lines": [("NO OXYGEN", "F4F7FB"), ("FOR 5 SECONDS", "6FE3FF")],
    "sub": "Every ear pops. Every flame goes out.",
    "size": 118,
}
