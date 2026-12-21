# -*- coding: utf-8 -*-
"""What If Lab: "What If the Amazon Rainforest Vanished?" (long-form, ~9 min). Slot: Sun 25 Apr 2027.

Premise: tonight, every tree in the Amazon disappears. The film follows what goes with it: the "flying rivers" of water
vapour the forest pumps into the sky, the rain that falls on farms and cities thousands of kilometres away, the forest's
habit of starting its own rainy season, the carbon it holds, the oxygen myth, and the real-world version of the
question (the tipping point scientists warn about), ending on why it is still here and what keeps it here.
Visuals: NASA footage (public domain) and lf_amazon.py drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 2026; rounded on screen):
- Size: the Amazon rainforest covers about 5.5 million km2 across nine countries (about 60 % in Brazil).
  Trees: about 390 billion, of about 16,000 species (ter Steege et al., Science 2013).
- Transpiration: a large tree can move about 1,000 litres of water into the air in a day; the whole forest releases
  up to ~20 billion tonnes of water vapour a day, more than the ~17 billion tonnes the Amazon River pours into the
  Atlantic each day (A. D. Nobre, "The Future Climate of Amazonia", 2014; TED Ideas summary).
- Recycling: moisture from the Atlantic rains out over the forest, is transpired back and rains again several times
  as it moves west; roughly a quarter to a half of the basin's rain is recycled forest water (Salati & Vose,
  Science 1984; later estimates similar).
- The Andes turn the low-level flow south ("South American low-level jet"), carrying the moisture to the
  Rio de la Plata basin. Van der Ent et al., Water Resources Research 2010: the Rio de la Plata basin gets about 70 %
  of its water resources from evaporation over the Amazon.
- Rainy-season onset: in the southern Amazon, rain begins 2-3 months before the ocean monsoon moisture arrives,
  triggered by forest transpiration in the late dry season (Wright et al., PNAS 2017; NASA JPL release).
- Air that passed over lots of forest gives at least twice as much rain as air that passed over little vegetation
  (Spracklen et al., Nature 2012).
- Forest particles (organic aerosols, spores, pollen) seed cloud droplets over the forest (Pöhlker et al., Science 2012).
- Sahara dust: ~28 million tonnes a year reach the Amazon basin, carrying ~22,000 tonnes of phosphorus, about what the
  forest loses to rain and floods (Yu et al., Geophysical Research Letters 2015, CALIPSO).
- Carbon: the forest holds roughly 150-200 billion tonnes of carbon (Flores et al., Nature 2024), more than ten
  years of humanity's fossil-fuel emissions (~10 billion tonnes of carbon a year).
- Oxygen: the forest makes a lot of oxygen by day but its plants, animals and microbes use about the same amount, so
  its net contribution to the air we breathe is close to zero (Malhi; the "20 % of the world's oxygen" claim is a myth;
  the air's oxygen comes from long-built reserves and the oceans' and land's balance).
- Clearing: about 17-18 % of the original Amazon forest has been cleared (MapBiomas / Lovejoy & Nobre).
  Tipping point warnings: 20-25 % deforestation (Lovejoy & Nobre, Science Advances 2018). More than three quarters
  of the forest has been losing resilience since the early 2000s (Boulton et al., Nature Climate Change 2022).
  By 2050, 10-47 % of the forest could face stresses that push it towards a different state (Flores et al. 2024).
- Part of the south-east Amazon now releases more carbon than it absorbs (Gatti et al., Nature 2021).
- Cleared land is hotter and drier than forest; models of total deforestation give much less rain over the basin
  (roughly a fifth or more) and a hotter, longer dry season; the forest would be replaced by degraded forest or
  savanna-like grassland in large areas.
- 2023 drought: the Rio Negro at Manaus reached its lowest level since records began in 1902 (Oct 2023); more than
  100 river dolphins died in Lake Tefé as the water overheated (Sept 2023).
- Brazil gets roughly 60 % of its electricity from hydropower (EPE, 2023), much of it from rivers fed by this rain.
- Brazil's Amazon deforestation fell sharply in 2023 and 2024 (INPE PRODES). Indigenous lands lose far less forest
  than similar land outside them. Cleared land left alone can regrow forest within decades.
"""

TITLE = "What If the Amazon Rainforest Vanished?"
SLUG = "WhatIfLab_If_the_Amazon_Rainforest_Vanished"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tonight"),
    ("hour",    "The Biggest Forest"),
    ("week",    "Rivers in the Sky"),
    ("year",    "The Forest Makes Its Own Rain"),
    ("k1000",   "Downwind"),
    ("million", "The Real Version"),
    ("payoff",  "Still Standing"),
]

PAL = {   # (deep bg tint, accent, accent2): forest green, vapour cyan, dry-land orange
    "cold":    ("040b07", "7DE3A0", "9FD8FF"),
    "hour":    ("050c06", "7DE3A0", "FFD36B"),
    "week":    ("040a10", "9FD8FF", "7DE3A0"),
    "year":    ("050b0c", "9FD8FF", "FFD36B"),
    "k1000":   ("0b0905", "FFD36B", "9FD8FF"),
    "million": ("0d0705", "FF8A4C", "FFD36B"),
    "payoff":  ("040b07", "7DE3A0", "9FD8FF"),
}

CLIPS = {   # NASA (public domain); the same specs as earlier films so they come from the lf-clips mirror
    "earth": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=15.0, t=8.5, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "rainglobe": dict(url="http://images-assets.nasa.gov/video/GSFC_20160623_GPM_m12255_Monsoon_4K/GSFC_20160623_GPM_m12255_Monsoon_4K~orig.mp4", credit="NASA Goddard / GPM (public domain)", ss=17.0, t=30.0, crop="iw*0.62:ih*0.62:iw*0.30:ih*0.12"),
    "clouds_rain": dict(file="File:Clouds 101 (SVS20383 - CloudsFormingRain ProRes 422LT).webm"),
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),                               # NASA, PD
}

NEXT = dict(when="Next Sunday", title="A BRAND NEW WHAT IF",
            line="Next Sunday: a brand new what if, to start the month of May.",
            card="Next Sunday: A Brand New What If")
COMMENT = ("If the Amazon vanished tonight, which do you think we'd notice first: the rain, the food prices, or the "
           "heat? 👇")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, every tree in the Amazon disappears. The biggest rainforest on Earth, gone in one night.",
      title="THE AMAZON, GONE", viz="az_map", vopt={"stage": 1}),
    S("cold", "shot",
      "You might think this is a problem for South America. A sad one, but far away. Thousands of kilometres from the forest, though, cities would start running short of water.",
      viz="az_cities", vopt={"stage": 0}),
    S("cold", "shot",
      "Because the Amazon isn't just a forest. It's a machine that pumps water into the sky, and sends it, as invisible rivers, to farms and cities far away.",
      viz="az_map", vopt={"stage": 2}),
    S("cold", "shot",
      "So what would really happen? Would we run out of oxygen? Would the rain stop? And how close are we to finding out for real?",
      imgs=["clip:earth@0*0.6"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE BIGGEST FOREST ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, the size of what we just lost. The Amazon rainforest covers about five and a half million square kilometres, across nine countries. That's bigger than the whole European Union.",
      viz="az_map", vopt={"stage": 0}),
    S("hour", "shot",
      "Scientists estimate it holds about three hundred and ninety billion trees. That's around fifty trees for every person alive. And they belong to about sixteen thousand different species.",
      viz="az_count"),
    S("hour", "shot",
      "It's home to roughly one in ten of all the kinds of plants and animals we know. Jaguars, river dolphins, poison frogs, and insects nobody has even named yet.",
      viz="az_life"),
    S("hour", "shot",
      "But the strangest thing about the Amazon isn't what lives in it. It's what it does to the sky above it. And to see that, we need to follow a single tree.",
      viz="az_tree", vopt={"stage": 0}),

    # ==================== 2. RIVERS IN THE SKY ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "A tree drinks water through its roots, lifts it all the way up its trunk, and lets it escape from tiny pores in its leaves, as vapour. It's called transpiration.",
      viz="az_tree", vopt={"stage": 1}),
    S("week", "shot",
      "A big rainforest tree can push around a thousand litres of water into the air in a single day. That's enough to fill about five bathtubs.",
      viz="az_tree", vopt={"stage": 2}),
    S("week", "shot",
      "Now multiply that by hundreds of billions of trees. On a typical day, the forest breathes out up to twenty billion tonnes of water vapour.",
      viz="az_rivers", vopt={"stage": 0}),
    S("week", "shot",
      "The Amazon River, the biggest river on Earth, pours about seventeen billion tonnes into the Atlantic each day. The river in the sky can carry even more than the river on the ground.",
      viz="az_rivers", vopt={"stage": 1}),
    S("week", "shot",
      "Scientists call these streams of vapour flying rivers. You can't see them. But you can see where they go.",
      imgs=["clip:rainglobe@0*0.7"]),
    S("week", "shot",
      "Winds blow moist air in from the Atlantic. It rains over the forest. The trees drink that rain, and breathe it back out. It rains again further west. Then again.",
      viz="az_recycle", vopt={"stage": 0}),
    S("week", "shot",
      "The same water can fall as rain, and rise again, several times as it crosses the continent. A quarter to a half of the rain over the Amazon comes from the forest itself.",
      viz="az_recycle", vopt={"stage": 1}),
    S("week", "shot",
      "Then the moist air hits a wall: the Andes, the longest mountain range on land. It can't climb over, so it turns south, towards the farms and cities of southern South America.",
      viz="az_map", vopt={"stage": 2}),

    # ==================== 3. THE FOREST MAKES ITS OWN RAIN ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Here's something even scientists didn't expect. In the southern Amazon, the rainy season starts two to three months before the wet ocean winds arrive.",
      viz="az_season", vopt={"stage": 0}),
    S("year", "shot",
      "In twenty seventeen, a NASA team found out why. At the end of the dry season, the trees pump out so much vapour that it builds its own clouds, and those clouds start the rains early. The forest switches on its own rainy season.",
      viz="az_season", vopt={"stage": 1}),
    S("year", "shot",
      "It even makes the seeds for its raindrops. Cloud droplets need a tiny speck to form on. Over the forest, many of those specks come from the trees themselves: scents, spores and pollen.",
      viz="az_seeds"),
    S("year", "shot",
      "Studies of satellite data found that air which has passed over lots of forest gives at least twice as much rain as air that has passed over bare land.",
      imgs=["clip:clouds_rain@4"]),
    S("year", "shot",
      "And here's a strange twist. The Amazon is fed by a desert. Every year, winds carry about twenty eight million tonnes of Sahara dust across the Atlantic and drop it on the forest.",
      viz="az_dust", vopt={"stage": 0}),
    S("year", "shot",
      "That dust carries phosphorus, a nutrient the forest's poor soils are always losing to rain. The Sahara tops it up, about as fast as it washes away.",
      viz="az_dust", vopt={"stage": 1}),

    # ==================== 4. DOWNWIND ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So back to our empty night. With no trees, the rain that falls on the old forest drains away in rivers, or dries off hot bare ground. Very little goes back into the sky.",
      viz="az_heat", vopt={"stage": 0}),
    S("k1000", "shot",
      "Climate models that remove the whole forest agree on the direction: much less rain over the region, a longer dry season, and land that's several degrees hotter.",
      viz="az_heat", vopt={"stage": 1}),
    S("k1000", "shot",
      "Then the flying rivers start running dry. One study found that the river basin around Buenos Aires, Asunción and southern Brazil gets about seventy percent of its water from Amazon vapour.",
      viz="az_cities", vopt={"stage": 1}),
    S("k1000", "shot",
      "That's one of the biggest farming regions on Earth. Soybeans, maize, coffee, cattle. Food that ends up in supermarkets all over the world.",
      viz="az_farm", vopt={"upto": 3}),
    S("k1000", "shot",
      "It's also electricity. Brazil gets roughly sixty percent of its power from dams on rivers, and much of their water starts as Amazon rain. Less rain means emptier dams.",
      viz="az_farm", vopt={"upto": 4}),
    S("k1000", "shot",
      "And it's carbon. The forest holds roughly a hundred and fifty to two hundred billion tonnes of carbon in its wood and soil. That's more than ten years of all the carbon humans release from fossil fuels.",
      viz="az_carbon"),
    S("k1000", "shot",
      "But what about oxygen? You may have heard that the Amazon makes twenty percent of the world's oxygen. It doesn't. Its plants make a lot by day, but its plants, animals and microbes use almost all of it. You'd still breathe just fine. If you like finding out what really happens, follow What If Lab. There's a new film every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", viz="az_oxygen"),

    # ==================== 5. THE REAL VERSION ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "The Amazon won't vanish in one night. But it's being cut down a piece at a time. Roughly a sixth of the original forest has already been cleared, mostly for cattle pasture and crops.",
      viz="az_tip", vopt={"stage": 0}),
    S("million", "shot",
      "Scientists warn there may be a tipping point. Cut down too much, maybe a fifth to a quarter of the forest, and there are too few trees left to keep making enough rain.",
      viz="az_tip", vopt={"stage": 1}),
    S("million", "shot",
      "Then the forest starts drying itself out. Longer dry seasons, more fires, more trees dying. Large parts could slowly turn into dry, scrubby grassland, and stay that way.",
      viz="az_savanna"),
    S("million", "shot",
      "We've already had a taste. In late twenty twenty three, a record drought hit the Amazon. The Rio Negro at Manaus fell to its lowest level in more than a hundred and twenty years of records, and river dolphins died in overheated lakes.",
      viz="az_heat", vopt={"stage": 2}),
    S("million", "shot",
      "There are worrying signs. In twenty twenty two, a study of satellite data found that more than three quarters of the forest has been losing its ability to recover from droughts since the early two thousands.",
      viz="az_tip", vopt={"stage": 2}),
    S("million", "shot",
      "And in the south east, where clearing is heaviest, scientists flying small planes over the forest found it now releases more carbon than it absorbs.",
      viz="az_source"),

    # ==================== 6. STILL STANDING ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "But here's the thing. Most of the Amazon is still standing, still breathing, still raining. In twenty twenty three and twenty twenty four, forest clearing in Brazil's Amazon fell sharply.",
      viz="az_hope", vopt={"stage": 0}),
    S("payoff", "shot",
      "Forests on Indigenous lands lose far fewer trees than the land around them. And cleared land, left alone, can grow back into forest within a few decades.",
      viz="az_hope", vopt={"stage": 1}),
    S("payoff", "shot",
      "So here's the whole story. The Amazon pumps rivers of water into the sky. It starts its own rainy season. Its rain feeds farms, cities and dams thousands of kilometres away.",
      viz="az_recap", vopt={"upto": 3}),
    S("payoff", "shot",
      "Losing it wouldn't take away your oxygen. It would take away rain, food, power, and a huge store of carbon. And we don't have to lose it all to start losing that.",
      viz="az_recap"),
    S("payoff", "statement",
      "The biggest river in South America isn't on any map. It flows through the sky, and every drop of it starts in a tree.",
      title="A RIVER THAT STARTS IN A TREE", imgs=["clip:earth@4*0.6"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Tonight, every tree in the Amazon disappears. What happens next?

Inside: the "flying rivers" of water vapour the forest pumps into the sky (more water than the Amazon River itself), how the same rain falls again and again as it crosses the continent, why the Andes send it south to farms and cities thousands of kilometres away, how the forest starts its own rainy season and even makes the seeds for its raindrops, the Sahara dust that feeds it, what its loss would mean for food, power and carbon, the 20 % oxygen myth, the real-world tipping point scientists warn about, and why most of it is still standing.

Sources: ter Steege et al., Science (2013); A. D. Nobre, The Future Climate of Amazonia (2014); Salati & Vose, Science (1984); van der Ent et al., Water Resources Research (2010); Wright et al., PNAS (2017); Spracklen et al., Nature (2012); Pöhlker et al., Science (2012); Yu et al., Geophysical Research Letters (2015); Lovejoy & Nobre, Science Advances (2018); Boulton et al., Nature Climate Change (2022); Gatti et al., Nature (2021); Flores et al., Nature (2024); INPE PRODES; EPE (Brazil energy data). Footage: NASA (public domain), Wikimedia Commons. Figures are rounded."""

TAGS = "#whatif #amazon #rainforest #flyingrivers #whatiflab"

THUMB = {
    "viz": ("az_map", {"stage": 1, "shift": 420, "labels": False}),
    "lines": [("THE AMAZON", "F4F7FB"), ("VANISHES", "FF8A4C")],
    "sub": "The rain goes with it.",
    "size": 118,
}
