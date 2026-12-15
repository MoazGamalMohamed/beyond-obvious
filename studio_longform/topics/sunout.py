# -*- coding: utf-8 -*-
"""What If Lab: "What If the Sun Went Out Right Now?" (long-form, ~9 min). Slot: Sun 7 Feb 2027.

Premise: right now the Sun stops shining. It keeps its mass, so Earth stays in orbit; only the light and heat stop.
(One aside covers the other version, where the Sun vanishes completely.)
Visuals: NASA public-domain footage (SDO, Earth from space), Wikimedia Commons PD / CC0 / CC BY footage, and
lf_sunout.py drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 14 2026; rounded on screen):
- Sunlight takes about 8 min 20 s to reach Earth (1 AU / c = 499 s). The Moon goes dark ~1.3 s later than the Sun
  for us; Jupiter (5.2 AU from the Sun, 4.2-6.2 AU from Earth) ~1.3-1.6 h; Saturn ~2.5 h; Neptune ~8 h.
- If the Sun's mass vanished too, Earth would keep orbiting for ~8 min 20 s: changes in gravity travel at the
  speed of light (GW170817, 2017: gravitational waves and gamma rays from merging neutron stars ~130 million
  light years away arrived about 1.7 s apart).
- Cooling (David Stevenson, Caltech "Question of the Month", 1999; Popular Science 2013): surface below the freezing
  point of seawater within days to a week (average below 0 F / -18 C in a week), ~-100 F / 200 K (-73 C) after a
  year, oceans form a complete ice cap that insulates the water below; deepest water freezes after ~1,000 years
  (Stevenson) or much longer (other estimates); final steady state ~30 K after millions of years, when Earth's
  internal heat balances what it radiates. Our check: T = (q / sigma)^(1/4) with q ~ 0.09 W/m^2 -> ~35 K.
- Heat budget: Earth intercepts ~173,000 TW of sunlight; heat flow from the interior ~47 TW (Davies & Davies
  2010) -> ~3,700 to 1.
- Photosynthesis stops at once; most plants die within weeks; large trees could survive several decades on
  stored sugars and slow metabolism (Popular Science 2013, citing plant biologists). Food chain collapses.
- Survivors: microbes deep in the crust; hydrothermal-vent communities run on chemical energy (chemosynthesis),
  though many vent animals use oxygen made by photosynthesis; people with geothermal / nuclear power
  (Iceland heats about 9 in 10 homes with geothermal water; Orkustofnun ~90 %).
- Oxygen freezes at 54 K, nitrogen at 63 K: at ~35 K the atmosphere would end up frozen on the ground.
- Energy made in the Sun's core takes on the order of 100,000+ years to reach the surface (random walk;
  estimates run from tens of thousands to ~170,000 years). The Sun has about 5 billion years of fuel left.
- 1816, the "year without a summer" after the 1815 Tambora eruption: a small dimming of sunlight cut global
  temperatures by roughly half a degree C and caused crop failures and famine in Europe and North America.
"""

TITLE = "What If the Sun Went Out Right Now?"
SLUG = "WhatIfLab_If_the_Sun_Went_Out"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Lights Out"),
    ("hour",    "The Last 8 Minutes"),
    ("week",    "The First Week"),
    ("year",    "The Frozen Year"),
    ("k1000",   "Who Survives"),
    ("million", "A Million Years of Night"),
    ("payoff",  "Why It Can't Happen"),
]

PAL = {   # (deep bg tint, accent, accent2): night black, sun amber, ice blue
    "cold":    ("06070d", "FFB347", "9FD8FF"),
    "hour":    ("07080f", "FFB347", "9FD8FF"),
    "week":    ("060a12", "9FD8FF", "FFB347"),
    "year":    ("050a14", "BFE6FF", "FFB347"),
    "k1000":   ("0a0807", "FF8A4C", "9FD8FF"),
    "million": ("07060f", "B9A0FF", "9FD8FF"),
    "payoff":  ("0a0807", "FFD36B", "FFB347"),
}

NASAV = "https://images-assets.nasa.gov/video/"
NIGHT = "GSFC_20170412_Lights_m12573_EarthAtNight"
NCROP = "iw*0.86:ih*0.86:0:ih*0.14"        # keeps the NASA logo bug (top right) out of frame


def nasa(i, kind="~large", **kw):
    return dict(url=NASAV + i + "/" + i + kind + ".mp4", credit="NASA (public domain)", **kw)


CLIPS = {
    # NASA (public domain): Solar Dynamics Observatory, picked from the lf-candidates sheets (no title cards used)
    "sunfull":    nasa("GSFC_20160426_SDO_m12224_SolarFlare_4K", ss=2, t=40),
    "arch":       nasa("GSFC_20150630_SDO_m11908_ArchingEruption", ss=2, t=40),
    "trio":       nasa("GSFC_20170403_Trio_m12563_SolarFlares", ss=12, t=40),
    "flare":      nasa("GSFC_20140404_SDO_m11517_Flare", ss=2, t=30),
    "flake":      nasa("GSFC_20170217_GPM_m12507_Snowflake_Formation", ss=1, t=12),
    "nightglobe": nasa(NIGHT, ss=14.0, t=2.8, crop=NCROP),         # Earth at night (logo bug cropped)
    "meadow":     nasa("GSFC_20150915_Greenland_m11994_SLR_teaser", ss=1, t=10),
    # Wikimedia Commons (CC BY)
    "ross":       dict(file="File:Ross Ice Shelf, Antarctica 2.webm", ss=0, t=120),                    # CC BY 3.0
    "drop":       dict(file="File:Frozen drop.webm"),                                                   # CC BY 4.0
    "vent1":      dict(file="File:Cheminées hydrothermales sur le site Lucky Strike durant la campagne MOMARSAT 2026 (Ifremer 01096-120768 - 518760).webm"),  # CC BY 4.0
    "vent2":      dict(file="File:Cheminées hydrothermales sur le site Lucky Strike durant la campagne MOMARSAT 2026 (Ifremer 01096-120768 - 518752).webm"),  # CC BY 4.0
}

# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", title="WHAT IF YOU FELL INTO A BLACK HOLE?",
            line="Next Sunday: what if you fell into a black hole? Which way down, how long it takes, and what you'd see on the way.",
            card="Next Sunday: What If You Fell Into a Black Hole?")
COMMENT = "The Sun goes dark. Where are you heading first, and what are you bringing? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Right now, the Sun goes out. No explosion, no warning. It just stops shining.",
      title="RIGHT NOW, THE SUN GOES OUT", imgs=["clip:sunfull@2*0.8"]),
    S("cold", "shot",
      "And for the next eight minutes, nobody on Earth has any idea. The sky stays blue. The sunshine on your face feels exactly the same.",
      viz="delay"),
    S("cold", "shot",
      "Then the lights go out. Within a week, the whole planet is colder than a winter night in Siberia. Within a year, colder than anywhere on Earth today.",
      viz="cool", vopt={"upto": 3}),
    S("cold", "shot",
      "But not everything dies. Some life keeps going in the dark, and so, maybe, could a few of us. Here's what would happen, minute by minute, and then year by year.",
      imgs=["clip:arch@4*0.8"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE LAST 8 MINUTES ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "The Sun is about a hundred and fifty million kilometres away. Even light needs time to cross that gap: eight minutes and twenty seconds.",
      viz="delay"),
    S("hour", "shot",
      "So when the Sun goes dark, the last of its light is still on the way, a shell of sunshine eight light minutes thick, racing towards us. Until it passes, life carries on as normal.",
      viz="delay"),
    S("hour", "shot",
      "Then, for everyone on the day side, the sky goes black in an instant. No sunset, no glow on the horizon. Just a switch.",
      imgs=["clip:trio@3*0.8"]),
    S("hour", "shot",
      "On the night side, the first sign is the Moon. It has no light of its own. It's only a mirror for the Sun, and a moment later, it simply vanishes from the sky.",
      viz="delay", vopt={"planets": True}),
    S("hour", "shot",
      "The planets go next, one by one, as the last of their sunlight reaches us. Jupiter keeps glowing for about an hour and a half. Saturn, about two and a half. Neptune, about eight hours.",
      viz="delay", vopt={"planets": True}),
    S("hour", "shot",
      "Here's the good news. In our version, the Sun stops shining, but it doesn't disappear. Its mass is still there, so its gravity is still there. Earth keeps circling a dark Sun, just as before.",
      viz="orbit"),
    S("hour", "shot",
      "If the Sun vanished completely, Earth would still circle it for eight minutes and twenty seconds, because gravity travels at the speed of light too. Then we'd fly off in a straight line, into the dark.",
      viz="orbit", vopt={"vanish": True}),
    S("hour", "statement",
      "But we stay. Same orbit, same day and night spin. Just no Sun.",
      title="SAME ORBIT. NO SUN.", imgs=["clip:arch@12*0.8"]),
    S("hour", "statement",
      "If you like your end of the world served with real science, follow What If Lab. There's a new what if every Sunday.",
      title="FOLLOW: A NEW WHAT IF EVERY SUNDAY", imgs=["clip:arch@20*0.8"]),

    # ==================== 2. THE FIRST WEEK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "To feel what's coming, look at where Earth's warmth actually comes from.",
      imgs=["clip:sunfull@10*0.8"]),
    S("week", "shot",
      "Earth makes some heat of its own, deep inside, from the rock and metal of the planet. But for every unit of heat that leaks up from below, the Sun delivers about three thousand seven hundred.",
      viz="budget"),
    S("week", "shot",
      "Take the Sun away and the planet is running on a candle.",
      viz="budget"),
    S("week", "shot",
      "The first night just feels like a very long night. The air cools, then keeps cooling. With no sunrise, there's nothing to stop it.",
      imgs=["clip:flake@1"]),
    S("week", "shot",
      "Within days, the land is below freezing everywhere. Within a week, the average surface temperature has dropped from about fifteen degrees Celsius to below minus eighteen.",
      viz="cool", vopt={"upto": 2}),
    S("week", "shot",
      "And with no sunlight, photosynthesis stops at once. Every plant, every tree, every scrap of algae in the sea loses its only source of food. Most plants are dead within weeks.",
      viz="food"),
    S("week", "shot",
      "We've had a tiny taste of this before. In 1815, the Tambora volcano filled the sky with ash and dimmed the sunlight just a little. The next year was called the year without a summer. Crops failed, and people starved.",
      imgs=["clip:meadow@2"]),
    S("week", "statement",
      "That was a slight dimming. This is the whole Sun.",
      title="THIS IS THE WHOLE SUN", imgs=["clip:flare@6*0.8"]),

    # ==================== 3. THE FROZEN YEAR ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Now the food chain falls like dominoes. Plants first. Then the animals that eat plants. Then the hunters that eat them. Scavengers last longest, until the cold gets them too.",
      viz="food"),
    S("year", "shot",
      "A few giants hold on. Big trees grow slowly and store a lot of sugar. Some could stay alive for decades, standing in the dark, waiting for a sunrise that never comes.",
      viz="food", vopt={"trees": True}),
    S("year", "shot",
      "The oceans freeze from the top down. But that first layer of ice does something surprising: it acts like a lid, holding the heat in the water below.",
      viz="ice"),
    S("year", "shot",
      "So under a sky colder than any winter on record, there's still a liquid ocean. One estimate says the deepest water would stay liquid for around a thousand years. Others say far longer.",
      viz="ice"),
    S("year", "shot",
      "After a year, the average temperature at the surface is about minus seventy-three degrees Celsius. That's colder than almost anywhere on Earth today, all over the world, all the time.",
      viz="cool", vopt={"upto": 3}),
    S("year", "statement",
      "Earth has become an ice world. But it isn't empty yet.",
      title="AN ICE WORLD", imgs=["clip:ross@20"]),

    # ==================== 4. WHO SURVIVES ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Some life never needed the Sun in the first place. Deep inside the rock, kilometres down, there are microbes living on chemicals and the planet's own warmth.",
      viz="refuge", vopt={"upto": 1}),
    S("k1000", "shot",
      "On the ocean floor, hot springs called hydrothermal vents pour out mineral-rich water. Bacteria there turn those chemicals into food, and whole communities of animals feed on them.",
      imgs=["clip:vent2@0*0.5"]),   # vent1 never fetched (Commons throttle); vent2 clean 0-9.5 s (arm enters ~10 s)
    S("k1000", "shot",
      "Not all of it would last. Many vent animals still breathe oxygen that was made by sunlight. But the microbes at the base of that food chain could keep going for a very long time.",
      viz="refuge", vopt={"upto": 1}),
    S("k1000", "shot",
      "And people? It would be brutal, but not quite hopeless. We'd need two things: heat and food. And the only big source of heat left is the Earth itself.",
      imgs=["clip:nightglobe@1"]),
    S("k1000", "shot",
      "Iceland already heats about nine in ten of its homes with hot water from underground. Places like that could keep shelters warm, and power lights for growing food indoors.",
      viz="refuge"),
    S("k1000", "shot",
      "Nuclear power plants could help, for as long as their fuel lasted. Submarines could shelter in the deep ocean, under the ice, where the water stays above freezing.",
      viz="ice"),
    S("k1000", "statement",
      "A small number of people, maybe, living like astronauts on their own planet.",
      title="ASTRONAUTS ON THEIR OWN PLANET", imgs=["clip:nightglobe@0"]),

    # ==================== 5. A MILLION YEARS OF NIGHT ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "And the planet keeps cooling. Over thousands of years, the cold creeps down through the ice and into the oceans.",
      viz="cool"),
    S("million", "shot",
      "Then even the air gives up. Nitrogen freezes at sixty-three kelvin, oxygen at fifty-four. As Earth drops below that, the atmosphere itself falls out of the sky as snow.",
      viz="freeze"),
    S("million", "shot",
      "Where does it stop? When the trickle of heat from inside the Earth balances the heat the surface radiates into space. You can work it out on a napkin, and the answer comes to about thirty-five kelvin. Minus two hundred and forty Celsius.",
      viz="freeze", vopt={"calc": True}),
    S("million", "shot",
      "That's where Earth settles after millions of years. A dark ball of rock and ice, drifting around a dead star, with a frozen atmosphere lying on its surface.",
      imgs=["clip:drop@2"]),
    S("million", "shot",
      "If that sounds like science fiction, it isn't, quite. Astronomers think our galaxy may hold huge numbers of rogue planets, worlds with no sun at all, wandering in the dark.",
      imgs=["clip:arch@24*0.6"]),
    S("million", "statement",
      "Some of them might even have warm oceans under the ice.",
      title="WARM OCEANS UNDER THE ICE", imgs=["clip:ross@100"]),

    # ==================== 6. WHY IT CAN'T HAPPEN ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the twist. The Sun can't actually switch off like that, even if its core stopped right now.",
      imgs=["clip:sunfull@4*0.8"]),
    S("payoff", "shot",
      "The energy made in the core doesn't fly straight out. It bounces around inside the Sun, absorbed and given off again, over and over, for more than a hundred thousand years before it reaches the surface.",
      viz="photon"),
    S("payoff", "shot",
      "Then it takes just eight minutes to reach you. So the sunlight on your skin today started its journey before there were farms, or cities, or writing.",
      viz="photon"),
    S("payoff", "shot",
      "Even if the fire at the centre went out tonight, the Sun would keep shining for a very, very long time. And it has about five billion years of fuel left.",
      imgs=["clip:flare@10*0.8"]),
    S("payoff", "shot",
      "So the next time you step into the sunshine, remember what you're standing in. The only thing between our planet and minus two hundred and forty degrees.",
      viz="cool"),
    S("payoff", "statement",
      "Eight minutes old on the outside. A hundred thousand years old on the inside.",
      title="100,000 YEARS IN THE MAKING", imgs=["clip:arch@8*0.8"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Right now, the Sun stops shining. For eight minutes, nobody on Earth knows. Then the sky goes black.

Inside: why the last sunlight keeps arriving for 8 minutes and 20 seconds, the order the Moon and planets go dark, what happens to Earth's orbit, how fast the planet freezes, why the oceans stay liquid under the ice, who and what could survive, why the air itself would end up as snow, and why the real Sun can't switch off overnight.

Sources: D. Stevenson (Caltech), "If the Sun ceased to exist" (1999); Popular Science (2013); Davies & Davies, Solid Earth (2010); LIGO/Virgo GW170817 (2017); Orkustofnun (Iceland geothermal); NASA Solar Dynamics Observatory footage (public domain). Figures are rounded."""

TAGS = "#whatif #sun #space #science #whatiflab"

THUMB = {
    "img": "clip:sunfull@2",
    "lines": [("WHAT IF THE SUN", "F4F7FB"), ("WENT OUT?", "FFB347")],
    "sub": "8 minutes later, the sky goes black.",
    "size": 118,
}
