# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Why Water on a Pan Fire Explodes" (~8.2 min). Fri Mar 12 2027.

One cup of water on a burning pan of oil throws a fireball to the ceiling. The film explains it in four steps: the
oil is far hotter than boiling water, water is heavier than oil so it sinks straight to the hottest place, it turns
to steam about 1,700 times bigger in a fraction of a second, and that blast shreds the burning oil into a cloud of
tiny droplets with far more surface to burn. Then: why water is perfect on a wood fire and terrible here, the same
physics in a dancing drop on a hot pan (Leidenfrost) and in oil-tank "boilovers", and what fire services say to do.
Dramatised only with our own drawings and NASA footage of steam clouds and flames; no real kitchen fires.

Facts (checked Dec 15 2026; rounded on screen):
- Deep frying runs at about 160-190 C; typical vegetable oils start to smoke around 200-230 C and can ignite on their
  own (autoignition) at roughly 400 C. Water boils at 100 C at sea level.
- Density: vegetable oil about 0.92 kg/L, water 1.00 kg/L, so water sinks through oil.
- Water to steam at 100 C, 1 atm: about 1,600-1,700 times the volume (1.04 L/kg liquid vs 1.67 m^3/kg vapour).
  A 250 mL cup -> about 400 L of steam.
- Latent heat of vaporisation 2,260 kJ/kg; warming 1 kg of water from 20 C to 100 C takes about 335 kJ.
- Breaking 1 mL of oil into droplets 10 micrometres across multiplies its surface roughly 1,000 times (area ratio =
  big radius / small radius = 6.2 mm / 5 um ~ 1,200).
- Fire triangle: heat, fuel, oxygen; remove one side and the fire goes out.
- Leidenfrost effect (J. G. Leidenfrost, 1756): above roughly 200 C a water drop floats on its own steam layer.
- Boilover: in a burning crude-oil tank a hot layer sinks to the water at the bottom, which flashes to steam and
  throws burning oil out of the tank (fire-service and industry literature).
- Wet-chemical extinguishers (Class K in the US, Class F in the UK) react with hot fat into a soapy foam layer
  (saponification) that seals and cools the surface.
- Advice (London Fire Brigade "pan fires"; US Fire Administration / NFPA cooking safety): never use water; don't take
  risks; if it is safe, turn off the heat and slide a metal lid or baking sheet over the pan, and leave it covered
  until it has cooled; don't carry the pan; otherwise get out, close the door and call the fire service.
  Cooking is the leading cause of home fires in the US (NFPA).
"""

TITLE = "Why Water on a Pan Fire Explodes"
SLUG = "BeyondObvious_Water_on_a_Pan_Fire"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "One Cup of Water"),
    ("hour",    "Hotter Than Boiling"),
    ("week",    "Water Sinks"),
    ("year",    "Seventeen Hundred Times Bigger"),
    ("k1000",   "A Cloud of Fuel"),
    ("million", "Same Physics, Elsewhere"),
    ("payoff",  "What Actually Works"),
]

PAL = {   # Beyond Obvious: deep night, signal orange, signature yellow
    "cold":    ("0e0a14", "FF8A4C", "FFC23D"),
    "hour":    ("120c18", "FFC23D", "FF8A4C"),
    "week":    ("0c1226", "73E0FF", "FFC23D"),
    "year":    ("0e1030", "73E0FF", "FF8A4C"),
    "k1000":   ("160c14", "FF8A4C", "FFC23D"),
    "million": ("0c1a1e", "7DE3A0", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {
    # NASA public domain: RS-25 engine test at Stennis (the white cloud is water turned to steam), a burning fuel
    # droplet on the ISS, and the Saffire-V flame-spread test inside a Cygnus cargo ship.
    "steamA": dict(url="http://images-assets.nasa.gov/video/SSC_2023-03-21_RS-25_Engine_Test/SSC_2023-03-21_RS-25_Engine_Test~orig.mp4", credit="NASA Stennis Space Center (public domain)", ss=100.0, t=30.0),
    "steamB": dict(url="http://images-assets.nasa.gov/video/SSC_2023-03-21_RS-25_Engine_Test/SSC_2023-03-21_RS-25_Engine_Test~orig.mp4", credit="NASA Stennis Space Center (public domain)", ss=188.0, t=26.0),
    "steamC": dict(url="http://images-assets.nasa.gov/video/SSC_2023-03-21_RS-25_Engine_Test/SSC_2023-03-21_RS-25_Engine_Test~orig.mp4", credit="NASA Stennis Space Center (public domain)", ss=372.0, t=20.0),
    "drop":   dict(url="http://images-assets.nasa.gov/video/jsc2021m000185_Cool_Flames_Created_Aboard_International_Space_Station/jsc2021m000185_Cool_Flames_Created_Aboard_International_Space_Station~orig.mp4", credit="NASA, International Space Station flame experiment (public domain)", ss=2.0, t=12.0),
    "spread": dict(url="http://images-assets.nasa.gov/video/GRC-2021-CN-00008/GRC-2021-CN-00008~orig.mp4", credit="NASA Glenn Research Center, Saffire-V (public domain)", ss=0.5, t=36.0),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: why does your own voice sound so weird on a recording? And which one is the real you?",
            card="Next Friday: Why Your Own Voice Sounds Weird on Recordings")
COMMENT = "Be honest: before this video, what would you have grabbed for a pan fire? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "A pan of oil catches fire. Your hand goes for the tap. It's the most natural thing in the world: fire, water.",
      title="FIRE. WATER.", viz="panfire"),
    S("cold", "shot",
      "Fire services show what happens next with one cup of water, poured from a long pole, from a safe distance.",
      viz="panfire", vopt={"cup": True}),
    S("cold", "statement",
      "In less than a second, a ball of fire as tall as a room. From one cup.",
      title="ONE CUP", viz="panfire", vopt={"cup": True, "blast": True}),
    S("cold", "shot",
      "Water puts out fires. Everybody knows that. So why does it turn this one into an explosion?",
      imgs=["clip:spread@2*0.5"]),
    S("cold", "shot",
      "The answer takes four steps, and every one of them is something you already know. Put them together, and you'll never look at a frying pan the same way again.",
      imgs=["clip:steamA@0*0.5"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. HOTTER THAN BOILING ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Step one: the oil is much, much hotter than you think. Water can never get hotter than about a hundred degrees before it boils away.",
      viz="temps", vopt={"upto": 1}),
    S("hour", "shot",
      "Frying oil works at around a hundred and eighty. That's why it can brown food, and water can't.",
      viz="temps", vopt={"upto": 2}),
    S("hour", "shot",
      "Leave it on the heat and it keeps climbing. At over two hundred degrees it starts to smoke. That smoke is your warning.",
      viz="temps", vopt={"upto": 3}),
    S("hour", "shot",
      "And at roughly four hundred degrees, a typical cooking oil can burst into flame all by itself. No spark, no match. It just goes.",
      viz="temps"),
    S("hour", "statement",
      "So a burning pan isn't at a hundred degrees. It's around four hundred. Four times the temperature at which water stops being water.",
      title="FOUR HUNDRED DEGREES", viz="temps"),
    S("hour", "shot",
      "Smoke is the oil starting to break apart. The light, broken pieces drift up as vapour, and it's that vapour, mixed with air above the pan, that catches fire first.",
      viz="temps", vopt={"upto": 3}),
    S("hour", "shot",
      "Most pan fires start the same way: a pan left on the heat for a few minutes too long, while someone answers the door or the phone.",
      viz="panfire"),

    # ==================== 2. WATER SINKS ====================
    S("hour", "shot",
      "And at that moment, there's a tap a few steps away, and a lifetime of being told that water beats fire. That's exactly why this mistake is so common.",
      imgs=["clip:spread@10*0.5"]),
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Step two. Pour water onto oil and you might expect it to sit on top, like oil sits on a puddle.",
      viz="sinks", vopt={"stage": 1}),
    S("week", "shot",
      "It does the opposite. A litre of water weighs a kilo. A litre of oil weighs about nine hundred and twenty grams. Water is heavier, so it sinks.",
      viz="sinks"),
    S("week", "shot",
      "Straight through the burning oil, straight to the bottom of the pan. The hottest place there is, right against the metal sitting on the flame.",
      viz="sinks"),
    S("week", "statement",
      "The water doesn't land on the fire. It dives under it.",
      title="IT DIVES UNDER", viz="sinks"),
    S("week", "shot",
      "It also can't mix in. Water molecules cling to each other, and oil molecules don't want to join them. So the water stays together as one heavy blob, and drops like a stone.",
      viz="sinks"),
    S("week", "shot",
      "And now it's trapped: a layer of water at four hundred degrees, under a lid of hot oil. Water can't stay liquid there for even a moment.",
      viz="burst", vopt={"stage": 1}),

    # ==================== 3. 1,700 TIMES BIGGER ====================
    S("week", "shot",
      "Normally boiling is gentle: small bubbles form one by one. But water touching metal this hot doesn't get the chance. It boils all at once, in one violent burst.",
      viz="burst", vopt={"stage": 1}),
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Step three. When water turns into steam, it doesn't just change. It grows. One litre of water makes about seventeen hundred litres of steam.",
      viz="expand", vopt={"upto": 1}),
    S("year", "shot",
      "So that one cup, a quarter of a litre, wants to become about four hundred litres of steam. More than a full bathtub.",
      viz="expand"),
    S("year", "shot",
      "You've seen that growth before. This is a rocket engine test. The huge white cloud is water turning into steam, thousands of litres of it every second.",
      imgs=["clip:steamA@4*0.7"]),
    S("year", "shot",
      "In the pan it happens in a fraction of a second, underneath the oil. The steam can't go sideways or down. It only has one way out: up, through the oil.",
      viz="burst"),
    S("year", "statement",
      "One cup of water becomes a bathtub of steam, and it leaves the pan the only way it can. Upward, carrying the oil with it.",
      title="A BATHTUB OF STEAM", viz="burst"),
    S("year", "shot",
      "You don't need a fire to see a small version of this. Drop wet food into hot oil and it spits and crackles. Every little crackle is a drop of water exploding into steam.",
      viz="burst"),
    S("year", "shot",
      "It's also why frying a frozen turkey goes so badly. The ice melts, sinks, boils, and the pan overflows onto the flame. Fire crews in America warn about it every Thanksgiving.",
      imgs=["clip:steamC@4*0.5"]),
    S("year", "shot",
      "If that just changed how you see your kitchen, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:steamB@0*0.5"]),

    # ==================== 4. A CLOUD OF FUEL ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Step four, and this is the one that makes the fireball. A pan of oil only burns at its surface, where the oil meets the air.",
      viz="surface", vopt={"stage": 1}),
    S("k1000", "shot",
      "The steam blast tears that oil into a spray of tiny droplets. Split one millilitre into drops a hundredth of a millimetre across, and its surface grows about a thousand times.",
      viz="surface"),
    S("k1000", "shot",
      "Every one of those droplets is wrapped in air, and every one is already hotter than it needs to be to burn. This is a single fuel droplet burning on the space station.",
      imgs=["clip:drop@0*0.7"]),
    S("k1000", "shot",
      "Now picture millions of them at once. That's the fireball: not the water burning, but the oil, suddenly given all the air it ever wanted.",
      viz="panfire", vopt={"blast": True}),
    S("k1000", "shot",
      "Engineers use exactly this trick on purpose. A diesel engine sprays its fuel into a fine mist, because a mist burns in a flash, and a puddle barely burns at all.",
      viz="surface"),
    S("k1000", "shot",
      "Fire needs three things: heat, fuel, and oxygen. Take any one away and it goes out. Water on a pan fire doesn't take any of them away. It hands the fire more oxygen.",
      viz="triangle"),
    S("k1000", "statement",
      "Water didn't fight the fire. It sprayed the fuel into the air.",
      title="IT SPRAYED THE FUEL", viz="triangle", vopt={"more": True}),

    # ==================== 5. SAME PHYSICS, ELSEWHERE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So why is water so good on every other fire? On burning wood, water soaks up heat. Boiling one kilo of water away swallows about two point three million joules.",
      viz="twofires", vopt={"upto": 1}),
    S("million", "shot",
      "That cools the wood below the temperature where it can burn, and the steam pushes the air away. Heat gone, fire gone. On oil, the same steam does the opposite.",
      viz="twofires"),
    S("million", "shot",
      "You can see the same physics on a dry, hot pan. Flick on a drop of water and it doesn't sizzle away. It skates around for seconds.",
      viz="leiden", vopt={"stage": 1}),
    S("million", "shot",
      "Underneath it, a thin layer of steam lifts it off the metal, like an air hockey puck. It's called the Leidenfrost effect, after a German doctor who described it in seventeen fifty six.",
      viz="leiden"),
    S("million", "shot",
      "And on a giant scale, it happens in burning oil tanks. Water collects at the bottom of the tank. A hot layer creeps down through the oil, until it reaches it.",
      viz="boilover", vopt={"stage": 1}),
    S("million", "shot",
      "Then the water flashes into steam all at once and throws burning oil far beyond the tank. Firefighters call it a boilover, and they train to be gone before it comes.",
      viz="boilover"),
    S("million", "statement",
      "A kitchen pan and an oil tank. Same four steps, different size.",
      title="SAME FOUR STEPS", imgs=["clip:steamC@0*0.5"]),

    # ==================== 6. WHAT ACTUALLY WORKS ====================
    S("million", "shot",
      "Four ordinary facts: oil gets very hot, water is heavy, steam is huge, and droplets burn fast. None of them is scary on its own. Together, in the wrong order, they make a fireball.",
      viz="pfrecap"),
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So what do you do? Fire services agree on this. First: never water. And don't take risks for a pan.",
      viz="pfrules", vopt={"upto": 1}),
    S("payoff", "shot",
      "If you can reach it safely, turn off the heat. Then take away the oxygen: slide a metal lid or a baking sheet over the pan.",
      viz="pfrules", vopt={"upto": 2}),
    S("payoff", "shot",
      "Leave it on, and leave the pan where it is until it's completely cool. Lift the lid early and fresh air can light it again. Never try to carry it outside.",
      viz="pfrules", vopt={"upto": 3}),
    S("payoff", "shot",
      "And if it's already too big, get out, close the door behind you, and call the fire service. A kitchen can be replaced.",
      viz="pfrules"),
    S("payoff", "shot",
      "Best of all, stop it before it starts. Stay with a pan of hot oil, keep a lid close by, and if the oil starts to smoke, turn the heat down. Smoke is the warning.",
      viz="panfire"),
    S("payoff", "shot",
      "Restaurant kitchens have a special extinguisher for exactly this. Its spray reacts with the hot fat and turns the surface into a layer of soapy foam, which seals in the oil and cools it.",
      viz="wetchem"),
    S("payoff", "shot",
      "So here's the whole story. The oil is at four hundred degrees. Water sinks straight under it and becomes seventeen hundred times bigger.",
      viz="pfrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "The steam blasts the oil into a cloud of tiny droplets, and the cloud burns all at once. Cut off the oxygen instead, with a lid.",
      viz="pfrecap"),
    S("payoff", "statement",
      "Water is the best fire fighter we have, just not for this fire. For this one, the answer was in your cupboard all along: a lid.",
      title="JUST A LID", viz="pfrules"),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """A pan of oil catches fire and you reach for water. One cup of it turns the pan into a fireball as tall as a room. Here's the physics, in four steps.

Inside: why a burning pan is around 400 C, why water sinks straight under the oil, how one cup becomes about 400 litres of steam (water grows about 1,700 times when it boils), why spraying oil into tiny droplets makes a fireball, the fire triangle, why water works so well on wood, the Leidenfrost effect, oil-tank boilovers, and what fire services say to do instead.

Safety: never use water on a pan fire. Don't take risks. If it's safe, turn off the heat, slide a metal lid or baking sheet over the pan and leave it until it has cooled. Otherwise get out, close the door and call the fire service.

Sources: London Fire Brigade (pan fires); US Fire Administration and NFPA cooking-fire safety; standard steam tables; J. G. Leidenfrost (1756). Figures are rounded and vary between oils. Footage: NASA Stennis Space Center RS-25 engine test, NASA ISS flame experiment and NASA Glenn Saffire-V (public domain); no real kitchen fires are shown."""

TAGS = "#physics #science #firesafety #kitchen #beyondobvious"

THUMB = {
    "img": "clip:steamA@4",
    "lines": [("ONE CUP OF WATER", "F4F7FB"), ("= FIREBALL", "FFC23D")],
    "sub": "The physics of a pan fire.",
    "size": 112,
}
