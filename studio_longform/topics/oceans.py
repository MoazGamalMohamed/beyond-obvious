# -*- coding: utf-8 -*-
"""What If Lab, week 2: "If the Oceans Vanished Tonight" (long-form, ~13 min).

Premise: at midnight every drop of SEAWATER vanishes. Rivers, lakes, ice and
groundwater stay. The dissolved salt stays behind on the sea floor.

Built by build.py with LF_TOPIC=oceans. Same beat schema as lf_script.py, plus:
  scene "shot"  = pure footage / photography (optional documentary lower third cap=)
  imgs=[...]    = several shots inside one narrated line; "clip:key@start*rate" = real
                  moving footage from CLIPS (fetched + normalised by fetch_clips.py)

Fact notes (the figures the narration relies on):
- Ocean volume ~1.33 billion km^3 (NOAA); 71% of Earth's surface; mean depth ~3.7 km;
  Challenger Deep ~10.9 km.
- Thinner air on land: an exponential atmosphere (scale height ~8 km) that now also fills
  basins ~3.7 km deep keeps its mass, so pressure at the old sea level falls to roughly 0.7
  of today's (about the pressure ~3 km up a mountain); roughly 30% of the air mass ends up
  below the old shoreline. Rough model estimate, said as "about a third".
- Lapse rate ~6.5 C per km (standard atmosphere): the abyssal plains (~4 km down) average
  ~25 C warmer than sea level, i.e. hotter on average than any desert today.
- Dissolved salt ~5x10^16 t (USGS); spread over ~3.6x10^8 km^2 of sea floor -> ~60-70 m.
- Water vapour residence time ~9 days; most evaporation is from the ocean.
- Ocean took up >90% of the excess heat of recent warming (IPCC AR6).
- ~80% of world trade by volume goes by sea (UNCTAD); >3 billion people get a large share of
  their animal protein from seafood (FAO); ~99% of intercontinental data rides submarine cables.
- O2: the atmosphere holds ~1.2x10^18 kg; losing the ocean's share of production would lower
  it by only ~1% per century, so no suffocation for thousands of years.
- Aral Sea: 4th-largest lake in 1960, mostly gone after river diversion (Moynaq ship graveyard).
- Messinian salinity crisis (~6 Ma) and Zanclean flood (~5.33 Ma, refill in months to ~2 yr).
- Isostatic rebound: unloading ~3.7 km of water lifts the floor up to ~1 km over 10^4 yr;
  Scandinavia still rises ~1 cm/yr after the ice age.
- Mauna Kea ~10.2 km from base; Everest 8.85 km. Mid-ocean ridge ~65,000 km.
- Moon recedes ~3.8 cm/yr; almost all tidal friction is in the oceans.
- Mars: ancient ocean over ~19% of the surface (NASA 2015), dry for >3 billion years.
- All the world's ice ~2% of the ocean volume. Mantle transition zone may hold about an
  ocean's worth of water in ringwoodite (Pearson et al. 2014): said as "may".
- Earth's spin does NOT change when the water vanishes: the water takes its own angular
  momentum with it (so no "shorter day" claim).
"""

TITLE = "If the Oceans Vanished Tonight"
SLUG = "WhatIfLab_If_The_Oceans_Vanished"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tonight"),
    ("hour",    "The First Minutes"),
    ("week",    "The First Weeks"),
    ("year",    "The First Year"),
    ("k1000",   "A Thousand Years"),
    ("million", "A Million Years"),
    ("payoff",  "Could They Come Back?"),
]

PAL = {   # (deep bg tint, accent, accent2): ocean blues turning to salt and rust
    "cold":    ("06111c", "4FD8F0", "F2C14E"),
    "hour":    ("061522", "56C8FF", "9BE7FF"),
    "week":    ("16100a", "FFB547", "FF7A3C"),
    "year":    ("140f0a", "F2C14E", "E8E2D0"),
    "k1000":   ("12100c", "E9D9B5", "F2C14E"),
    "million": ("170a08", "FF7B54", "F2A65A"),
    "payoff":  ("06111c", "5FE0F2", "FFD86B"),
}

SVS = "http://svs.gsfc.nasa.gov/vis/"
ISS = "http://images-assets.nasa.gov/video/"
CLIPS = {
    # NASA (public domain)
    "drain":      dict(url=SVS + "a000000/a004800/a004823/OceanDrain_1920x1080_30fps.mp4", crop="1920:960:0:60",
                       credit='"Draining the Oceans", NASA Scientific Visualization Studio (public domain)'),
    "earth_spin": dict(url=SVS + "a000000/a005500/a005570/Earth_wAtmos_spin_02_1080p60.mp4",
                       credit='"Spinning Earth with clouds, atmosphere, and night lights", NASA Scientific Visualization Studio (public domain)'),
    "mars":       dict(url=SVS + "a010000/a013000/a013016/Wet_to_Dry_Mars.mp4",
                       credit='"Mars Evolution from Wet to Dry", NASA Goddard Space Flight Center (public domain)'),
    "aral":       dict(url=SVS + "a030000/a030100/a030165/aral_sea_animation_woc_1080p.mp4", crop="1920:930:0:0",
                       credit='"Shrinking Aral Sea", NASA Scientific Visualization Studio / Landsat (public domain)'),
    "iss_beryl":  dict(url=ISS + "jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701/"
                       "jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701~large.mp4",
                       ss=20, t=240, credit="Hurricane Beryl from the International Space Station, NASA (public domain)"),
    "iss_dorian": dict(url=ISS + "jsc2019m000804_Hurricane_Dorian_190831/jsc2019m000804_Hurricane_Dorian_190831~large.mp4",
                       ss=120, t=240, credit="Hurricane Dorian from the International Space Station, NASA (public domain)"),
    # Wikimedia Commons (license checked by fetch_clips.py: public domain / CC0 / CC BY only)
    "bloom":       dict(file="File:An Ocean in Bloom (SVS14648 - NHQ 2024 0724 AnOceanInBloom PROMO3).webm"),
    "gulfstream":  dict(file="File:Earth Day 2020 - Gulf Stream ocean current pull out to Earth observing fleet.webm"),
    "clouds_rain": dict(file="File:Clouds 101 (SVS20383 - CloudsFormingRain ProRes 422LT).webm"),
    "blue_whale":  dict(file="File:Antarctic Blue Whales.webm"),
    "orcas":       dict(file="File:Killer whales swimming in the wild.webm"),
    "humpback":    dict(file="File:Humpback whale Tail Sailing behaviour.webm"),
    "beach_drone": dict(file="File:Aerial view of sand beach. Top view sea waves. Drone footage.webm"),
    "arena_cove":  dict(file="File:Pacific Ocean at Arena Cove - April 2023 - Sarah Stierch.webm"),
    "blue_holes":  dict(file="File:Blue Holes auf den Bahamas (CC BY 4.0).webm"),
    "ship_dash":   dict(file="File:Container Ship Dashcam Around The World In 70 Days Timelapse, 4k, 60fps.webm", t=150),
    "mojave":      dict(file="File:Mojave Desert Sunset (40480403760).webm"),
    "lava":        dict(file="File:April 22, 2025 — Kīlauea Episode 18 Lava Fountaining Video.webm"),
    "greenland":   dict(file="File:Measuring Elevation Changes on the Greenland Ice Sheet.webm", t=150),
    "gobi_dust":   dict(file="File:Dust Plume Kicked up Over the Gobi Desert (CIRA 2024-06-22 - nolabels).webm"),
}


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, at midnight, every drop of seawater on Earth vanishes. All one point three billion cubic kilometres of it. Gone, in an instant.",
      title="THE OCEANS ARE GONE", imgs=["clip:drain@7*1.5"]),
    S("cold", "shot",
      "By sunrise, the air outside your window will be as thin as the air on a mountain top.",
      cap="Air as thin as on a mountain", imgs=["la paz bolivia city high altitude mountains"]),
    S("cold", "shot",
      "Ships will be lying on a desert floor four kilometres down. And the Titanic will stand in the open air for the first time in over a century.",
      cap="Titanic · 3.8 km down", imgs=["titanic wreck bow", "ship stranded in desert sand"]),
    S("cold", "statement",
      "And the strangest part? Our planet has done a small version of this before. And one of our neighbours lost its oceans completely, and never got them back.",
      title="IT HAS HAPPENED BEFORE", imgs=["clip:mars@3"]),
    S("cold", "statement",
      "This is what happens to Earth when the oceans disappear. Minute by minute. Century by century.",
      title="MINUTE BY MINUTE", sub="century by century", imgs=["clip:earth_spin@30"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST MINUTES ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the view from space. Earth has always been the blue planet. Seventy-one percent of its surface is ocean.",
      cap="71% of Earth's surface", imgs=["clip:earth_spin@50"]),
    S("hour", "shot",
      "In one instant, that blue is replaced by something no human being has ever seen. The true face of our planet.",
      cap="NASA simulation · the oceans drained", imgs=["clip:drain@11"]),
    S("hour", "shot",
      "The longest mountain range on Earth, sixty-five thousand kilometres of it, that almost nobody has ever laid eyes on. Canyons deeper than the Grand Canyon. Trenches that plunge almost eleven kilometres down.",
      cap="Mid-ocean ridge · 65,000 km", imgs=["clip:drain@24*0.6", "thingvellir rift valley iceland mid atlantic ridge", "grand canyon aerial view"]),
    S("hour", "statement",
      "But the first thing you would notice isn't the view. It's the sky.",
      title="THE SKY FALLS", imgs=["dramatic storm clouds sky"]),
    S("hour", "shot",
      "The air that was resting on top of the ocean suddenly has nothing underneath it. So it falls. It pours down into the empty basins, a wind more violent than any hurricane ever recorded, roaring across the dry sea floor.",
      imgs=["clip:iss_beryl@20", "clip:iss_beryl@130"]),
    S("hour", "statement",
      "By the time it settles, roughly a third of all the air on Earth has sunk below the old shoreline. And that leaves less air above everyone else.",
      title="A THIRD OF THE SKY", sub="sinks into the empty basins", imgs=["earth atmosphere limb from space station"], src="nasa"),
    S("hour", "shot",
      "In every coastal city on Earth, the air pressure drops by about a third. It is as if the whole city had been lifted three kilometres up a mountain. Ears pop. Hearts race. A flight of stairs leaves you out of breath.",
      cap="Like living 3 km up", imgs=["new york city skyline aerial", "mountain climber high altitude"]),
    S("hour", "shot",
      "Out at sea, tens of thousands of cargo ships, tankers and cruise liners drop onto the mud and salt of the sea floor.",
      imgs=["clip:ship_dash@40", "container ship at sea aerial"]),
    S("hour", "shot",
      "Submarines that were cruising through the dark find themselves lying in the open, under the stars.",
      imgs=["submarine surfaced navy"]),
    S("hour", "shot",
      "And the creatures of the sea, from drifting plankton to blue whales, are left with nowhere to swim. Most of the living space on our planet was ocean. In a single night, it is gone.",
      imgs=["clip:blue_whale@20", "clip:orcas@10"]),
    S("hour", "statement",
      "What is left behind is the strangest sight of all. Salt.",
      title="THE SALT STAYS", imgs=["bonneville salt flats utah"]),
    S("hour", "statement",
      "The water vanishes, but the salt it carried does not. Fifty quadrillion tonnes of it settle onto the sea floor, a brilliant white crust about as thick as a twenty-storey building is tall.",
      title="A SALT DESERT", sub="about 60 metres thick, across the old sea floor", imgs=["salar de uyuni salt flat"]),

    # ==================== 2. THE FIRST WEEKS ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Within days, the planet's weather starts to break down. Because almost every drop of rain you have ever felt began as ocean.",
      imgs=["clip:clouds_rain@4", "rain storm clouds over land"]),
    S("week", "stat",
      "Most of the water vapour in our sky evaporates from the sea, and a molecule of it only stays up there for about nine days before it falls back down as rain or snow.",
      num=9, suffix=" DAYS", title="water vapour's stay in the sky", imgs=["clouds from above airplane window"]),
    S("week", "shot",
      "So within a couple of weeks, the clouds thin out. Over most of the land, rain becomes rare.",
      imgs=["clip:mojave@2", "dry cracked earth drought"]),
    S("week", "shot",
      "Hurricanes, which feed on warm ocean water, simply stop being born. The great storms of the tropics are over.",
      cap="No ocean, no hurricanes", imgs=["clip:iss_dorian@60"]),
    S("week", "shot",
      "That is not good news. The ocean was Earth's thermostat. It soaked up the Sun's heat by day and gave it back at night, and its currents carried warmth from the tropics to the poles.",
      imgs=["clip:gulfstream@5", "clip:earth_spin@70"]),
    S("week", "stat",
      "It even absorbed more than ninety percent of the extra heat that our greenhouse gases have trapped. Without it, temperatures swing like a desert's. Baking days. Freezing nights.",
      num=90, suffix="%", title="of the extra heat went into the ocean", imgs=["desert heat haze sand dunes"]),
    S("week", "shot",
      "And down in the basins, it gets hot. Air warms as it sinks and gets squeezed: about six and a half degrees for every kilometre you go down.",
      cap="+6.5 °C for every kilometre down", imgs=["death valley badwater basin"]),
    S("week", "statement",
      "Four kilometres down, on the old abyssal plains, the average temperature would beat any desert on Earth today. And the deepest trenches would become the hottest places on the planet.",
      title="THE HOTTEST PLACE ON EARTH", sub="the bottom of the Mariana Trench", imgs=["clip:drain@30*0.5"]),
    S("week", "shot",
      "Coastal towns wake up to a horizon that is just wrong. The harbour is empty. The beach keeps going, down and down, into a white wasteland.",
      imgs=["clip:beach_drone@5", "boats stranded on mud low tide harbour"]),

    # ==================== 3. THE FIRST YEAR ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "We have actually watched a small version of this happen. In 1960, the Aral Sea in Central Asia was one of the four largest lakes on Earth. Then the rivers that fed it were diverted to grow cotton.",
      cap="Aral Sea · seen by Landsat", imgs=["clip:aral@0"]),
    S("year", "shot",
      "Within a few decades, most of it was gone. Fishing towns found their boats stranded in the desert, and storms blew salt and dust from the dry lakebed across the whole region.",
      cap="Moynaq, Uzbekistan · once a fishing port", imgs=["aral sea ship graveyard moynaq", "abandoned ship rusting in desert"]),
    S("year", "statement",
      "Now imagine that, everywhere at once.",
      title="NOW MAKE IT GLOBAL", imgs=["clip:drain@32*0.5"]),
    S("year", "stat",
      "More than three billion people rely on fish and seafood for a large share of their protein. That food is gone overnight.",
      num=3, suffix=" BILLION", title="people who rely on seafood", imgs=["fish market seafood stall"]),
    S("year", "stat",
      "Around eighty percent of everything the world trades travels by ship. Every one of those routes is now a desert.",
      num=80, suffix="%", title="of world trade moves by sea", imgs=["container port cranes ships"]),
    S("year", "shot",
      "With so little rain, rivers shrink, harvests fail, and the great farming belts of the world begin to look like the edges of the Sahara.",
      imgs=["drought dry farmland crops", "dry riverbed drought"]),
    S("year", "shot",
      "The rivers that still flow never reach a sea. They run down the continental slopes and pool in the deepest basins, as hot and salty lakes. Like the Dead Sea, but everywhere.",
      imgs=["dead sea salt formations shore"]),
    S("year", "statement",
      "Here is a myth worth busting. You have probably heard that the ocean makes half of our oxygen. That is roughly true. But losing it would not suffocate us.",
      title="WOULD WE SUFFOCATE?", imgs=["clip:bloom@10"]),
    S("year", "shot",
      "The sky already holds an enormous store of oxygen. Without the ocean's supply, it would drop by only about one percent per century. You would not notice for thousands of years.",
      cap="Oxygen: down ~1% per century", imgs=["blue sky clouds"]),
    S("year", "shot",
      "And here is a stranger twist. The internet survives. Almost all the data that travels between continents runs through cables on the sea floor. Those cables are still there, lying on the salt, still carrying your messages.",
      cap="~99% of data between continents", imgs=["submarine communications cable"]),
    S("year", "shot",
      "And people do what people do. Within months there are roads winding down the continental slopes, and the first tourists drive out to visit the Titanic.",
      imgs=["desert road winding", "titanic wreck bow"]),

    # ==================== 4. A THOUSAND YEARS ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "A thousand years on, the old ocean floor is the largest desert our planet has ever known. Salt pans, dunes and dust, with the continents standing above it like enormous islands.",
      imgs=["clip:gobi_dust@1", "salt flat aerial view"]),
    S("k1000", "shot",
      "And the ground itself is moving. Freed from the weight of all that water, the sea floor slowly rises, springing back like a mattress when you get out of bed. Over thousands of years, by as much as a kilometre.",
      cap="Scandinavia still rises ~1 cm a year after the ice age", imgs=["norway fjord coast aerial"]),
    S("k1000", "shot",
      "Mauna Kea, in Hawaii, measured from its base on the sea floor, is more than ten thousand metres tall. Over a kilometre taller than Everest. Now you can finally see all of it.",
      cap="Mauna Kea · over 10,000 m from base", imgs=["mauna kea volcano"]),
    S("k1000", "statement",
      "And this has happened before. About six million years ago, the Mediterranean Sea was cut off from the Atlantic Ocean, and it largely dried up.",
      title="THE MEDITERRANEAN DRIED UP", imgs=["mediterranean sea from space"], src="nasa"),
    S("k1000", "shot",
      "It left behind layers of salt more than a kilometre thick. We still drill into them beneath the Mediterranean sea floor today.",
      cap="Messinian salt · up to kilometres thick", imgs=["rock salt mine layers"]),
    S("k1000", "shot",
      "Then, about five and a third million years ago, the Atlantic broke back in through the Strait of Gibraltar and refilled the whole basin, possibly in less than two years.",
      cap="The Zanclean flood", imgs=["strait of gibraltar from space"], src="nasa"),
    S("k1000", "statement",
      "But for our missing oceans, there is no Atlantic left to come to the rescue.",
      title="NOTHING LEFT TO REFILL IT", imgs=["clip:drain@34*0.4"]),

    # ==================== 5. A MILLION YEARS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "stat",
      "Look up at the Moon. Every year it drifts about four centimetres further away from us, pushed by the tides. And almost all of that tidal push comes from the oceans.",
      num=3.8, numfmt="dec1", suffix=" CM", title="the moon drifts away every year", imgs=["full moon night sky"], src="nasa"),
    S("million", "shot",
      "With no oceans, there are no ocean tides. The Moon's slow escape nearly stops, and Earth's days stop stretching out as fast as they used to.",
      imgs=["moon rising over desert"]),
    S("million", "shot",
      "Deep underground, something even bigger may be grinding to a halt. Many geologists think water is what keeps Earth's tectonic plates moving. It softens the rock where one plate slides beneath another.",
      imgs=["clip:lava@10", "san andreas fault aerial"]),
    S("million", "shot",
      "Look at Venus. Almost exactly Earth's size, but bone dry, and it has no moving plates like ours.",
      cap="Venus · no oceans, no plate tectonics", imgs=["venus planet"], src="nasa"),
    S("million", "shot",
      "Without oceans, the slow planetary thermostat that moves carbon between the air, the rain, the sea and the rocks, the one that has kept Earth habitable for billions of years, is broken. Earth begins to drift toward a very different kind of world.",
      imgs=["clip:earth_spin@85"]),
    S("million", "statement",
      "We have seen that world. It is red. Mars once had rivers, lakes, and perhaps an ocean covering a fifth of its surface.",
      title="WE HAVE SEEN THAT WORLD", imgs=["clip:mars@8*0.8"]),
    S("million", "shot",
      "Then it lost its magnetic shield. The solar wind stripped its air away, and its water escaped into space. It has been a desert for more than three billion years.",
      imgs=["clip:mars@45"]),
    S("million", "shot",
      "Today our robots drive across its dried-up river deltas, looking for signs that something once lived there.",
      cap="Jezero Crater, Mars", imgs=["jezero crater delta perseverance rover"], src="nasa"),

    # ==================== 6. COULD THEY COME BACK? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "statement",
      "So, could Earth's oceans ever come back?",
      title="COULD THEY COME BACK?", imgs=["clip:earth_spin@10"]),
    S("payoff", "stat",
      "Not from the ice. If every glacier on the planet melted, it would refill the oceans by only about two percent.",
      num=2, suffix="%", title="all the world's ice, as ocean", imgs=["clip:greenland@20", "antarctica ice sheet"]),
    S("payoff", "shot",
      "Volcanoes do breathe out steam. But so slowly that refilling the seas that way would take something like a billion years.",
      imgs=["clip:lava@30"]),
    S("payoff", "statement",
      "But here is the twist. Hundreds of kilometres beneath your feet, locked inside crystals deep in the mantle, there may be as much water as in all the oceans combined.",
      title="THE HIDDEN OCEAN", sub="locked inside the rock beneath your feet", imgs=["blue crystal mineral macro"]),
    S("payoff", "shot",
      "Not liquid. Trapped inside the rock itself. And it is not coming up any time soon.",
      imgs=["earth layers cutaway diagram"]),
    S("payoff", "shot",
      "The oceans we have, a thin blue film just a few kilometres deep on a planet almost thirteen thousand kilometres wide, are the reason anything lives here at all.",
      imgs=["clip:earth_spin@20"]),
    S("payoff", "shot",
      "They make the rain. They steady the climate. They feed billions of people, and they make about half of all the oxygen produced on Earth.",
      imgs=["clip:bloom@30", "clip:humpback@5", "clip:blue_holes@20"]),
    S("payoff", "shot",
      "Mars shows us what a planet looks like when its oceans don't come back.",
      imgs=["clip:mars@70"]),
    S("payoff", "statement",
      "So the next time you stand on a beach and look out at the water, remember. You are not looking at the edge of the world. You are looking at the thing that makes it a world.",
      title="THE OCEAN IS THE PLANET", imgs=["clip:arena_cove@1", "clip:beach_drone@20"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Tonight, at midnight, every drop of seawater on Earth vanishes. Rivers, lakes and ice stay. The salt stays too. What happens next, from the first minutes to a million years later?

The sky falls into the empty basins. The air over every coastal city thins out like a mountain top. The Titanic stands in the open air. And Earth starts drifting toward a world we have already seen: Mars.

Real footage and visualisations from NASA (public domain) plus free-licensed nature footage and photography. Figures are rounded; the thin-air and basin-heat numbers are simple physics estimates."""

TAGS = "#whatif #ocean #science #documentary #earth #mars #space"

THUMB = {
    "img": "clip:drain@36",
    "lines": [("THE OCEANS", "F4F7FB"), ("ARE GONE", "4FD8F0")],
    "sub": "What happens to Earth next",
    "size": 132,
}
