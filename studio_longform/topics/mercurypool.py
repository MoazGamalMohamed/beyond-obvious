# -*- coding: utf-8 -*-
"""What If Lab long-form: "What If You Fell Into a Pool of Mercury?" (~8.5 min). Sun Mar 21 2027.

Liquid mercury is 13.5 times denser than water, so a person can't sink in it: you would land hard, lie on top of it,
and sink only to your shins if you stood up. The film escalates from the fall (the landing, floating, trying to swim
or go under), to how it feels (it won't wet you, it feels colder than water), to the real danger (the invisible
vapour, not the liquid), the history (felt hatters, the Almaden mine, Calder's mercury fountain), and what to do
with a real spill. All visuals are our own drawings; no real mercury handling is shown.

Facts (checked Dec 15 2026; rounded on screen):
- Density of mercury 13.53 g/cm3 at 20 C; human body about 1.01 g/cm3 -> about 7.5% of you below the surface when
  floating. Standing, about 5 L of a 70 kg person is submerged: roughly feet plus lower shins.
- Holding a 70 kg (70 L) person fully under needs about (13.5 - 1.0) x 70 kg = about 880 kg of force.
- Steel 7.9, lead 11.3 float on mercury; gold 19.3 sinks. Bowling balls and bricks float.
- Impact pressure on hitting a liquid scales with its density (~rho v^2): about 13 times a water belly flop.
- Viscosity of mercury about 1.5 mPa s (water 1.0): it flows almost like water.
- Surface tension about 0.49 N/m (water 0.072): about 6-7 times higher; mercury doesn't wet skin and beads up.
- Thermal effusivity (sqrt(k rho c)): mercury about 4,000, water about 1,600 W s^0.5 m^-2 K^-1 -> feels colder.
- Melts -38.8 C, boils 356.7 C. Saturated vapour at 20 C about 13 mg/m3; ACGIH TLV 0.025 mg/m3 (OSHA ceiling
  0.1 mg/m3): a closed room can reach hundreds of times the limit.
- Elemental mercury: under 0.01% absorbed when swallowed, little through skin, about 80% of inhaled vapour absorbed
  (WHO / ATSDR). Long exposure affects the nervous system and kidneys; very high vapour levels damage the lungs.
- 19th-century felt hat makers used mercury nitrate ("carroting"); erethism (tremor, shyness, irritability); the
  phrase "mad as a hatter" is often linked to it (origin debated).
- Almaden (Spain): mercury mined since Roman times, world's largest producer, mining ended 2003; UNESCO World
  Heritage "Heritage of Mercury. Almaden and Idrija" (2012).
- Alexander Calder's Mercury Fountain (1937, Paris), now behind glass at the Fundacio Joan Miro, Barcelona.
- A 2 m x 3 m x 1 m pool = 6 m3 x 13.5 t/m3 = about 81 tonnes, about 13 elephants of 6 t.
- Spills: US EPA advice: don't vacuum or sweep, keep people and pets away, ventilate, get advice.
"""

TITLE = "What If You Fell Into a Pool of Mercury?"
SLUG = "WhatIfLab_If_You_Fell_Into_a_Pool_of_Mercury"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Silver Pool"),
    ("hour",    "Thirteen Times Heavier"),
    ("week",    "The Landing"),
    ("year",    "Lying on a Liquid"),
    ("k1000",   "The Invisible Danger"),
    ("million", "Real Pools of Mercury"),
    ("payoff",  "Getting Out"),
]

PAL = {
    "cold":    ("06080f", "C9D2DE", "FFB347"),
    "hour":    ("07060f", "C9D2DE", "FFD36B"),
    "week":    ("0a0807", "FFB347", "C9D2DE"),
    "year":    ("050a12", "73E0FF", "C9D2DE"),
    "k1000":   ("07060f", "B9A0FF", "FF6B5A"),
    "million": ("0a0807", "FFD36B", "B9A0FF"),
    "payoff":  ("050a12", "7DE3A0", "FFD36B"),
}

CLIPS = {}

NEXT = dict(when="Next Sunday", title="WHAT IF HUMANS COULD HIBERNATE?",
            line="Next Sunday: what if humans could hibernate, and sleep straight through the winter?",
            card="Next Sunday: What If Humans Could Hibernate?")
COMMENT = "Be honest: knowing all this, would you still dip one finger in? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Picture a swimming pool. But instead of water, it's filled to the brim with liquid metal. Shiny, silver, perfectly still.",
      title="A POOL OF MERCURY", viz="hgpool", vopt={"stage": "float"}),
    S("cold", "shot",
      "Now imagine you trip, and fall in. Most people expect to sink into it, like falling into a strange, heavy water.",
      viz="hgpool", vopt={"stage": "fall"}),
    S("cold", "shot",
      "You won't. You'll bounce, roll, and end up lying on top of it, like a toy on a waterbed. You couldn't sink in it if you tried.",
      viz="hgpool", vopt={"stage": "float"}),
    S("cold", "shot",
      "But that's the fun part. The real danger here isn't the metal you're lying on. It's something you can't see at all. So what would actually happen? Let's find out.",
      viz="vapour"),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THIRTEEN TIMES HEAVIER ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Mercury is the only metal that stays liquid at normal room temperature. It stays liquid all the way down to almost minus thirty nine degrees, which is why it went into old thermometers.",
      viz="hgpool", vopt={"stage": "float"}),
    S("hour", "shot",
      "And it is heavy. A one litre bottle of water weighs one kilo. The same bottle full of mercury weighs thirteen and a half.",
      viz="densbar", vopt={"upto": 1}),
    S("hour", "shot",
      "You're about as dense as water. That's why you can just about float in a swimming pool. Steel is almost eight times denser. Lead, eleven.",
      viz="densbar", vopt={"upto": 4}),
    S("hour", "shot",
      "Mercury, thirteen and a half. Anything lighter than that floats on it. Even lead.",
      viz="densbar"),
    S("hour", "statement",
      "In a pool of mercury, a cannonball floats.",
      title="A CANNONBALL FLOATS", viz="floaters"),
    S("hour", "shot",
      "A bowling ball, a brick, a steel ball, a lump of lead. They all sit on the surface. Of the everyday metals, only something like gold, at over nineteen, sinks straight through.",
      viz="floaters"),
    S("hour", "shot",
      "Now let's size our pool. Even a small one, two metres by three, one metre deep, holds about eighty one tonnes of mercury.",
      viz="poolweight"),
    S("hour", "shot",
      "That's about as much as thirteen elephants. And unlike water, every bit of it is metal, sitting there, waiting for you to trip.",
      viz="poolweight"),

    # ==================== 2. THE LANDING ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So you fall. When you hit any liquid, it has to get out of your way. And the heavier the liquid, the harder it pushes back.",
      viz="flop"),
    S("week", "shot",
      "You know how much a belly flop into water stings. Mercury is thirteen and a half times heavier, so the same fall hits you with about thirteen times the push.",
      viz="flop"),
    S("week", "statement",
      "Falling into mercury is less like a splash, and more like landing on a trampoline made of metal.",
      title="A METAL TRAMPOLINE", viz="hgpool", vopt={"stage": "fall"}),
    S("week", "shot",
      "From a small slip, you'd get bruises. From a high diving board, it would be a very dangerous landing. There's no deep dive to slow you down, because you can't go deep.",
      viz="hgpool", vopt={"stage": "fall"}),
    S("week", "shot",
      "Mercury still flows almost as easily as water, so it does ripple and slosh around you. But any splash comes back as heavy, fast droplets that roll everywhere.",
      viz="beads"),
    S("week", "shot",
      "Then you settle. Your body is about one fourteenth as dense as mercury, so only about seven percent of you sinks below the surface. The rest stays on top.",
      viz="hgpool", vopt={"stage": "float"}),
    S("week", "shot",
      "If this is your kind of strange, follow What If Lab. There's a new what if every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", viz="densbar"),

    # ==================== 3. LYING ON A LIQUID ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So try to stand up. You push yourself onto your feet, and you sink to about your shins. Then you stop. You're standing on a liquid.",
      viz="hgpool", vopt={"stage": "stand"}),
    S("year", "shot",
      "But it's a wobbly stand. Like standing on a waterbed, it's very hard to balance, and the slightest lean tips you back over onto the surface.",
      viz="hgpool", vopt={"stage": "stand"}),
    S("year", "shot",
      "Walking is a workout. Every step means shoving your leg through a liquid thirteen times heavier than water. It's like wading through wet sand.",
      viz="hgpool", vopt={"stage": "stand"}),
    S("year", "shot",
      "Swimming doesn't work either. Your arms and legs can't dig in. You'd slap and slide across the top, like trying to swim on a mattress.",
      viz="hgpool", vopt={"stage": "float"}),
    S("year", "shot",
      "And going under? To hold a grown up below the surface, you'd need to push down with about nine hundred kilos. That's a small car sitting on your chest.",
      viz="hgpool", vopt={"stage": "push"}),
    S("year", "statement",
      "In a pool of mercury, you can't drown, and you can't dive.",
      title="YOU CAN'T DIVE", viz="hgpool", vopt={"stage": "push"}),
    S("year", "shot",
      "Here's another surprise. Mercury holds itself together very strongly, about six or seven times more than water does. It doesn't soak into your clothes or cling to your skin.",
      viz="beads"),
    S("year", "shot",
      "It forms beads and rolls off. When you climb out, you'd be almost dry. A few silver droplets would just roll away.",
      viz="beads"),
    S("year", "shot",
      "And it would feel cold. Even at room temperature, metal pulls heat out of your skin fast. Mercury does it about two and a half times as fast as water, so it feels far colder.",
      viz="coldtouch"),

    # ==================== 4. THE INVISIBLE DANGER ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So far, it sounds almost fun. But here's the catch. Mercury is poisonous. And the most dangerous thing about it isn't touching it.",
      viz="routes"),
    S("k1000", "shot",
      "If you touched it, very little would get through your skin. If you swallowed a bead of it, your gut would absorb almost none, and it would pass straight through.",
      viz="routes"),
    S("k1000", "shot",
      "The danger is in the air. Even at room temperature, liquid mercury slowly turns into an invisible vapour, with no smell and no colour.",
      viz="vapour", vopt={"stage": 1}),
    S("k1000", "shot",
      "Breathe it, and your lungs take in about eighty percent of it. From there it travels in your blood to your brain and your kidneys.",
      viz="routes"),
    S("k1000", "shot",
      "Now think about a whole pool of it, indoors. In a closed room, the vapour above it could climb to hundreds of times the safety limit.",
      viz="vapour"),
    S("k1000", "statement",
      "The metal won't hurt you. The air above it will.",
      title="THE AIR IS THE DANGER", viz="vapour"),
    S("k1000", "shot",
      "A short visit wouldn't poison you on the spot. But breathing that air for hours, or every day, slowly harms your nerves. Very high levels can damage your lungs within hours.",
      viz="vapour"),
    S("k1000", "shot",
      "People learned this the hard way. In the eighteen hundreds, hat makers used mercury to make felt, and breathed the fumes every day at work.",
      viz="hatter"),
    S("k1000", "shot",
      "Many developed shaking hands, became shy, nervous and irritable. It may be where the phrase mad as a hatter comes from.",
      viz="hatter"),

    # ==================== 5. REAL POOLS OF MERCURY ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Are there real pools of mercury? Sort of. For about two thousand years, the town of Almaden in Spain was the world's biggest source of it.",
      viz="almaden"),
    S("million", "shot",
      "Miners dug the red rock, heated it, and caught the mercury as it came off. Mining there finally stopped in two thousand and three. Today it's a museum.",
      viz="almaden"),
    S("million", "shot",
      "And in nineteen thirty seven, the artist Alexander Calder built a fountain that ran on mercury instead of water. Silver metal sliding down metal plates.",
      viz="fountain"),
    S("million", "shot",
      "It still exists, in a museum in Barcelona. But today it sits behind glass, so visitors don't breathe its vapour.",
      viz="fountain"),
    S("million", "statement",
      "Even the most beautiful mercury pool in the world is kept behind glass.",
      title="BEHIND GLASS", viz="fountain"),
    S("million", "shot",
      "That's why mercury thermometers have mostly disappeared. Most countries have agreed to phase out mercury in everyday products. A digital thermometer does the same job, with no vapour.",
      viz="densbar"),

    # ==================== 6. GETTING OUT ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So, back to our pool. How do you get out? Not by swimming. You roll and crawl across the surface, like a seal on ice, to the edge.",
      viz="hgpool", vopt={"stage": "float"}),
    S("payoff", "shot",
      "Then leave the room, get into fresh air, take off your clothes, and wash. The beads roll off you, but you don't want to carry any home in your pockets.",
      viz="beads"),
    S("payoff", "shot",
      "In real life, the mercury you might meet is tiny: a broken old thermometer. And the rules are simple. Don't touch it, and keep children and pets away.",
      viz="hgrules", vopt={"upto": 1}),
    S("payoff", "shot",
      "Never vacuum it or sweep it. That smashes it into tiny droplets, and spreads the vapour around the room.",
      viz="hgrules", vopt={"upto": 2}),
    S("payoff", "shot",
      "Open the windows, leave the room, close the door, and call for advice. A poison centre or your local health service will tell you what to do.",
      viz="hgrules"),
    S("payoff", "shot",
      "So, if you fell into a pool of mercury: you'd land hard, you'd float on top, and you couldn't dive if you tried.",
      viz="hgrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "You'd climb out dry and cold. And the thing to worry about wouldn't be the metal at all. It'd be the air you were breathing.",
      viz="hgrecap"),
    S("payoff", "statement",
      "The strangest pool in the world won't let you sink. It just doesn't want you to stay.",
      title="IT WON'T LET YOU SINK", viz="hgpool", vopt={"stage": "float"}),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if you fell into a swimming pool filled with liquid mercury? You wouldn't sink. You'd bounce, roll and end up lying on top of it. But the real danger is the part you can't see.

Inside: why mercury is 13.5 times denser than water, why a cannonball floats on it, how hard the landing would be, why you'd sink only to your shins if you stood up, why you couldn't swim or dive, why you'd climb out dry and cold, why the vapour (not the liquid) is the poison, the hatters of the 1800s, the Almaden mine, Alexander Calder's mercury fountain, and what to do if mercury ever spills at home.

Sources: CRC Handbook of Chemistry and Physics; WHO and US ATSDR toxicological profiles for mercury; ACGIH and OSHA exposure limits; US EPA guidance on mercury spills; UNESCO (Almaden and Idrija); Fundacio Joan Miro. Numbers are rounded. All visuals are our own drawings. Never handle mercury."""

TAGS = "#whatif #mercury #science #chemistry #whatiflab"

THUMB = {
    "viz": ("hgpool", {"stage": "float"}),
    "lines": [("A POOL OF", "F4F7FB"), ("MERCURY", "C9D2DE")],
    "sub": "What if you fell in?",
    "size": 120,
}
