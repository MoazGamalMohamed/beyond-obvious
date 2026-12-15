# -*- coding: utf-8 -*-
"""What If Lab long-form: "What If an Asteroid Hit the Ocean?" (~8.5 min). Sun Mar 7 2027.

You're on a beach and there's a flash on the horizon. Most impacts hit water, so this is the likeliest way an
asteroid meets Earth. The film escalates by size: small rocks explode in the air, a 100 m rock digs a hole in the
sea, and the surprise from recent research: impact waves are short and break far out on the continental shelf, so
they're less dangerous than earthquake tsunamis. Then the giants (Eltanin left no crater; Chicxulub sent a wave
round the world), the hidden danger (vapour in the stratosphere), and how we already moved an asteroid (DART).

Facts (checked Dec 15 2026; rounded on screen):
- About 71 % of Earth's surface is ocean (NOAA/USGS).
- Typical impact speed ~17-20 km/s. Rough impact rates (NASA CNEOS / Harris & Chodas 2021): ~20 m (Chelyabinsk
  2013, ~18 m, airburst ~500 kt) every few decades to a century; ~100 m about every 10,000 years; ~1 km roughly
  every 500,000 years; ~10 km roughly every 100 million years. Stony bodies smaller than ~50 m usually break up in
  the air (airburst).
- E = 1/2 m v^2: a 100 m stony asteroid (density ~3,000 kg/m^3, mass ~1.6 x 10^9 kg) at 17 km/s carries
  ~2.3 x 10^17 J, about 50 megatons of TNT; the largest bomb ever tested (Tsar Bomba, 1961) was ~50 Mt.
- Water impacts: the transient cavity is roughly an order of magnitude or more wider than the impactor (Gisler
  2011; Robertson & Gisler 2019, hydrocode runs for NASA); the collapsing cavity throws up a central jet.
- Impact-generated waves have short wavelengths (kilometres, vs hundreds of km for earthquake tsunamis), decay
  quickly with distance and tend to break at the edge of the continental shelf (the "Van Dorn effect"); NASA's 2016
  asteroid-tsunami workshop (Morrison & Venkatapathy 2017) concluded the tsunami hazard from small and mid-size
  impacts is lower than earlier estimates and lower than the blast hazard of a land impact.
- Eltanin impact, ~2.5 million years ago, Bellingshausen Sea: an asteroid of ~1-4 km in ~5 km deep water left no
  seafloor crater, only disturbed sediments and meteoritic debris (Gersonde et al. 1997).
- Chicxulub, 66 million years ago, ~10 km asteroid into a shallow sea: simulation gives an initial wave ~1.5 km
  high and waves reaching most coastlines within ~48 hours (Range et al. 2022, AGU Advances).
- Deep-water impacts loft large amounts of water vapour (and sea salt) into the stratosphere (Pierazzo et al. 2010).
- DART (Sept 26 2022) hit Dimorphos (~150 m), shortening its orbit around Didymos from 11 h 55 min to about
  11 h 23 min (-32 min). NEO Surveyor is planned for launch in 2027.
- Tsunami safety (NOAA / US NWS TsunamiReady): if the sea suddenly withdraws or you get a warning, go inland and to
  high ground; waves come in a series and the first is often not the largest; wait for officials' all-clear.
"""

TITLE = "What If an Asteroid Hit the Ocean?"
SLUG = "WhatIfLab_If_an_Asteroid_Hit_the_Ocean"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "A Flash on the Horizon"),
    ("hour",    "Most of Them Hit Water"),
    ("week",    "A Hole in the Sea"),
    ("year",    "The Wave That Breaks Too Soon"),
    ("k1000",   "When Giants Fall"),
    ("million", "The Danger You Can't See"),
    ("payoff",  "We Can Push Back"),
]

PAL = {
    "cold":    ("07080f", "FFB347", "73E0FF"),
    "hour":    ("060a12", "73E0FF", "FFB347"),
    "week":    ("050a14", "9FD8FF", "FF8A4C"),
    "year":    ("060c12", "FFB347", "73E0FF"),
    "k1000":   ("0e0808", "FF6B5A", "FFD36B"),
    "million": ("07060f", "B9A0FF", "73E0FF"),
    "payoff":  ("0a0807", "FFD36B", "73E0FF"),
}

CLIPS = {
    # NASA public domain: OSIRIS-REx global model of asteroid Bennu turning, the EPIC full Earth (cropped) and
    # the night side of Earth over the ocean from the ISS.
    "bennu": dict(url="http://images-assets.nasa.gov/video/GSFC_20200226_M4795_BennuGlobal/GSFC_20200226_M4795_BennuGlobal~orig.mp4", credit="NASA Goddard / University of Arizona, OSIRIS-REx (public domain)", ss=3.0, t=60.0),
    "earth": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=15.0, t=8.5, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "ocean": dict(url="http://images-assets.nasa.gov/video/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station~orig.mp4", credit="NASA Johnson Space Center, International Space Station (public domain)", ss=0.0, t=58.0),
}

NEXT = dict(when="Next Sunday", title="WHAT IF A SOLAR STORM LIKE 1859 HIT TONIGHT?",
            line="Next Sunday: in 1859 the Sun hit Earth so hard that telegraph wires sparked. What if that storm hit tonight?",
            card="Next Sunday: What If a Solar Storm Like 1859 Hit Tonight?")
COMMENT = "Would you go down to the beach to watch the sea pull back? Be honest 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You're on a beach at sunset. The sea is calm. Then, far out on the horizon, there's a flash, brighter than the Sun.",
      title="A FLASH ON THE HORIZON", viz="beachflash"),
    S("cold", "shot",
      "A few seconds later, a white column climbs into the sky, towering above the clouds. Water and steam, thrown up from the sea.",
      viz="beachflash", vopt={"plume": True}),
    S("cold", "shot",
      "An asteroid has just hit the ocean. And now everyone on that beach has the same question: how big is the wave, and how long until it gets here?",
      imgs=["clip:bennu@0*0.6"]),
    S("cold", "statement",
      "The answer surprised the scientists who worked it out. What if an asteroid hit the ocean?",
      title="WHAT IF IT HIT THE OCEAN?", imgs=["clip:earth@0*0.6"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. MOST OF THEM HIT WATER ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, this isn't a strange scenario. It's the normal one. Seventy-one percent of Earth's surface is ocean, so seven out of every ten rocks that make it down land in water.",
      viz="oceanshare"),
    S("hour", "shot",
      "And rocks do come down. Little ones every day. A twenty-metre rock arrives every few decades or so. That's the size that blew up over Chelyabinsk in Russia in twenty thirteen.",
      viz="sizefreq", vopt={"upto": 1}),
    S("hour", "shot",
      "A hundred-metre rock hits about once every ten thousand years. A one-kilometre rock, roughly every half a million years. And a ten-kilometre monster, like the one that ended the dinosaurs, about once every hundred million years.",
      viz="sizefreq"),
    S("hour", "shot",
      "What makes them so dangerous isn't their size. It's their speed. A typical asteroid hits at around seventeen kilometres per second. That's about twenty times faster than a rifle bullet.",
      imgs=["clip:bennu@20*0.6"]),
    S("hour", "shot",
      "The energy of anything moving is half its mass times its speed squared. Double the speed, and you get four times the energy.",
      viz="impactenergy"),
    S("hour", "shot",
      "So a rock a hundred metres across, at seventeen kilometres a second, hits with about fifty megatons. That's about as much as the biggest bomb ever tested, all delivered in one instant.",
      viz="impactenergy"),
    S("hour", "statement",
      "Small rocks are stopped by the air. The big ones don't even notice it.",
      title="SPEED IS EVERYTHING", viz="sizefreq"),

    # ==================== 2. A HOLE IN THE SEA ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "The small ones never reach the sea at all. A stony rock smaller than about fifty metres usually breaks apart and explodes high in the air, like Chelyabinsk did, and the ocean barely ripples.",
      viz="sizefreq", vopt={"upto": 2}),
    S("week", "shot",
      "But a hundred-metre rock goes all the way down. And at that speed, water doesn't behave like water. It behaves more like a wall.",
      viz="splash", vopt={"stage": 1}),
    S("week", "shot",
      "In a fraction of a second, the rock blasts a hole in the ocean, something like twenty times wider than itself, kilometres across. The water is shoved outwards and upwards into a towering ring.",
      viz="splash", vopt={"stage": 1}),
    S("week", "shot",
      "Then gravity takes over. The hole slams shut from all sides, and the water that meets in the middle shoots straight up in a giant jet. That's the white column you saw from the beach.",
      viz="splash"),
    S("week", "shot",
      "And all that heaving water, the ring, the collapse, the jet, sends waves racing out in every direction.",
      viz="splash"),
    S("week", "statement",
      "For a few seconds, there's a hole in the sea.",
      title="A HOLE IN THE SEA", viz="splash"),

    # ==================== 3. THE WAVE THAT BREAKS TOO SOON ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "For years, scientists feared those waves would be the worst part, giant tsunamis wiping out coasts thousands of kilometres away. Then they ran much better computer simulations, and found something reassuring.",
      viz="wavelength"),
    S("year", "shot",
      "An earthquake tsunami is made by the sea floor itself jumping. The wave is hundreds of kilometres long, and it moves the whole ocean, top to bottom. That's why it can cross an ocean and still be deadly.",
      viz="wavelength"),
    S("year", "shot",
      "An impact makes a splash, not a jump. Its waves are short, just a few kilometres long. They spread out, and they lose energy much faster.",
      viz="wavelength"),
    S("year", "shot",
      "And when short waves like that reach shallow water at the edge of a continent, they steepen and break far out at sea, on the continental shelf. Most of their energy is spent before they reach the beach.",
      viz="shelfbreak"),
    S("year", "shot",
      "A NASA workshop that studied this concluded that for small and medium asteroids, the tsunami is less of a danger than people thought, and less dangerous than the same rock hitting land.",
      viz="shelfbreak"),
    S("year", "shot",
      "Close to the impact, it's still devastating. Anyone on a nearby coast would be in serious danger. But the idea of one splash drowning a whole ocean's coastline doesn't hold up for rocks this size.",
      imgs=["clip:ocean@10*0.6"]),
    S("year", "statement",
      "The ocean is a shield. It soaks up a hit that would flatten a city on land.",
      title="THE OCEAN IS A SHIELD", viz="shelfbreak"),

    # ==================== 4. WHEN GIANTS FALL ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "But the shield has limits. About two and a half million years ago, a rock at least a kilometre wide fell into the Southern Ocean, near Antarctica. It's called the Eltanin impact.",
      viz="eltanin"),
    S("k1000", "shot",
      "The water there is five kilometres deep. And here's the strange part. When scientists went looking, they found no crater on the sea floor. The ocean took the hit. All that's left is a churned-up layer of mud and bits of the asteroid.",
      viz="eltanin"),
    S("k1000", "shot",
      "Sixty-six million years ago, the shield failed. A rock about ten kilometres across slammed into a shallow sea off what's now Mexico. The water there wasn't deep enough to absorb anything.",
      viz="chicxulub", vopt={"stage": 1}),
    S("k1000", "shot",
      "A study in twenty twenty-two simulated what happened next. The first wave was about one and a half kilometres high. Within forty-eight hours, waves had reached most of the coastlines on Earth.",
      viz="chicxulub"),
    S("k1000", "shot",
      "Geologists have even found the fossil ripples it left behind, giant ripples in the rocks beneath Louisiana, sixteen metres tall, made by waves rolling across the sea floor.",
      viz="chicxulub"),
    S("k1000", "statement",
      "A kilometre rock in deep water leaves no crater. A ten-kilometre rock in a shallow sea reshaped the world.",
      title="DEPTH CHANGES EVERYTHING", imgs=["clip:earth@4*0.6"]),

    # ==================== 5. THE DANGER YOU CAN'T SEE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "There's another danger from an ocean impact, and it's one you can't see from the beach. The heat of the blast turns huge amounts of seawater straight into vapour.",
      viz="steamplume"),
    S("million", "shot",
      "For a big enough rock, that vapour shoots up past where planes fly, into the stratosphere, along with salt from the sea. Up there, water and salt can linger, and damage the ozone layer that shields us from ultraviolet light.",
      viz="steamplume"),
    S("million", "shot",
      "So a big ocean impact doesn't just make waves. It can change the sky over half the planet, for years.",
      imgs=["clip:ocean@30*0.5"]),
    S("million", "shot",
      "If you like following a what if all the way to the end, follow What If Lab. There's a new film every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", imgs=["clip:earth@2*0.5"]),
    S("million", "statement",
      "The wave is what we imagine. The sky is what we should worry about.",
      title="WATCH THE SKY", viz="steamplume"),

    # ==================== 6. WE CAN PUSH BACK ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the good news. We're the first species that can do something about this. Telescopes have already found almost all the near-Earth asteroids a kilometre or bigger, and none of them is on course to hit us.",
      imgs=["clip:bennu@40*0.6"]),
    S("payoff", "shot",
      "And in twenty twenty-two, we tested a way to push one. NASA flew a spacecraft called DART straight into a small asteroid named Dimorphos, which circles a bigger one.",
      imgs=["asteroid dart didymos"]),
    S("payoff", "shot",
      "Before the hit, Dimorphos took eleven hours and fifty-five minutes to go round. Afterwards, thirty-two minutes less. A spacecraft the size of a golf cart nudged a rock the size of a stadium.",
      viz="dartorbit"),
    S("payoff", "shot",
      "Find them early enough, years ahead, and a small nudge is all it takes to make one miss. A new space telescope, NEO Surveyor, is planned for launch in twenty twenty-seven to find the ones we're still missing.",
      viz="dartorbit"),
    S("payoff", "shot",
      "And if you're ever on a coast when a tsunami warning goes out, for any reason, the rules are the same. If the sea suddenly pulls back, don't go and look. Go inland and uphill.",
      viz="coastrules", vopt={"upto": 2}),
    S("payoff", "shot",
      "Waves come in a series, and the first one often isn't the biggest. Stay up there until officials say it's safe.",
      viz="coastrules"),
    S("payoff", "shot",
      "So, what if an asteroid hit the ocean? Small rocks would explode in the air. A big one would punch a hole in the sea, but its waves would break far out on the shelf.",
      viz="asrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "Only the true giants go global. And for the first time in the history of the planet, something living on it is learning how to stop them.",
      viz="asrecap"),
    S("payoff", "statement",
      "The ocean is Earth's shield. Now we're building a second one.",
      title="A SECOND SHIELD", viz="dartorbit"),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """You're on a beach at sunset and there's a flash on the horizon. Seven out of ten asteroids that reach the ground land in water, so what really happens when one hits the ocean?

Inside: how often rocks of each size hit Earth, why speed matters more than size (E = 1/2 m v^2), why small rocks explode in the air, the hole a 100 m asteroid punches in the sea, why impact waves are short and break far out on the continental shelf (and why that made scientists less worried), the Eltanin impact that left no crater, the Chicxulub tsunami that crossed the world, the water vapour that reaches the stratosphere, how DART shortened an asteroid's orbit by 32 minutes, and what to do if a tsunami warning ever reaches your beach.

Sources: NASA CNEOS and Planetary Defense Coordination Office; Morrison & Venkatapathy, NASA asteroid-tsunami workshop report (2017); Robertson & Gisler (2019); Gersonde et al., Nature (1997); Range et al., AGU Advances (2022); Pierazzo et al. (2010); NASA/Johns Hopkins APL (DART); NOAA tsunami safety. Numbers are rounded estimates. All impact scenes are drawings. Footage: NASA (public domain)."""

TAGS = "#whatif #asteroid #tsunami #space #whatiflab"

THUMB = {
    "viz": ("splash", {"stage": 1}),
    "lines": [("A HOLE", "F4F7FB"), ("IN THE SEA", "73E0FF")],
    "sub": "What if an asteroid hit the ocean?",
    "size": 120,
}
