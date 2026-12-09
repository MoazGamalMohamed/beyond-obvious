# -*- coding: utf-8 -*-
"""What If Lab: "What's Hiding Under Antarctica's Ice?" (long-form, ~12 min). Slot: Sun 17 Jan 2027.

Built by build.py with LF_TOPIC=antarctica. Visuals: 3D "ice off" scenes rendered from NOAA ETOPO 2022 bed and ice
surface (terrain/polar.py; bed under the ice from BedMachine Antarctica), NASA Goddard / Operation IceBridge / ICESat-2
field footage (public domain), licence-clean photos (PD / CC0 / CC BY), and lf_ice.py drawings made from real data
(a true cross-section of the continent, the 675 lakes, Lake Vostok, Denman canyon, deep time, sea level, ice loss).

Fact notes (the figures the narration relies on; all checked Dec 2026):
- Bedmap3 (Pritchard et al., Scientific Data, March 2025): 82 million data points from six decades of surveys; ice
  volume 27.17 million km3, area 13.63 million km2 incl. ice shelves (USA + Mexico = 11.8 million km2); mean thickness
  1,948 m; thickest 4,757 m in an unnamed Wilkes Land canyon; ~58 m of sea level if all of it melted.
- Ice-penetrating radar: radio waves pass through ice and echo off the bed (airborne surveys since the 1960s).
- Bentley Subglacial Trench: bed > 2 km below sea level (the transect crosses it at about -2,200 m).
- 675 known subglacial lakes (Livingstone et al., Nature Reviews Earth & Environment, 2022). Basal melting: geothermal
  heat + the insulating ice + pressure lowering the melting point.
- Lake Vostok: ~250 km long, ~50 km wide, up to ~900 m deep (similar in size to Lake Ontario), under ~3.7-4 km of ice;
  Vostok Station founded 1957, lake confirmed in the mid-1990s (radar + ERS-1 altimetry, Kapitsa et al., Nature 1996);
  Russian borehole reached the water on 5 Feb 2012 at 3,769 m. Sealed for perhaps millions of years.
- Lake Whillans (WISSARD, Jan 2013): ~800 m of ice; ~130,000 cells per mL; 3,931 kinds (phylotypes) of microbes;
  chemolithotrophs living off minerals (Christner et al., Nature 2014). Europa is the usual comparison.
- Blood Falls, Taylor Glacier: iron-rich, salty, ancient brine that turns red as the iron oxidises in air; holds a
  microbial community (Mikucki et al., Science 2009). First described in 1911 (Griffith Taylor).
- Gamburtsev Subglacial Mountains: detected in 1958 by a Soviet seismic traverse; ~1,200 km long (Alps-sized);
  peaks ~2.7-3 km high, summits still under hundreds of metres of ice; formed more than 500 million years ago and
  preserved under slow, frozen-bed ice.
- Denman Glacier trough: bed > 3,500 m below sea level, the deepest land canyon on Earth (Morlighem et al., Nature
  Geoscience 2019, BedMachine). Dead Sea shore ~430 m below sea level.
- Klages et al., Nature 2020: 2017 seabed drilling (MeBo70, RV Polarstern) in the Amundsen Sea Embayment found
  roots, pollen and spores of a temperate rainforest ~90 million years old, ~900 km from the South Pole; annual mean
  ~12 C; months of polar darkness.
- Ice sheet began ~34 million years ago as CO2 fell (Eocene-Oligocene transition).
- Jamieson et al., Nature Communications 2023: a river-carved landscape of ~32,000 km2 (about the size of Belgium)
  under East Antarctic ice, preserved for at least 14 million years.
- Beyond EPICA, January 2025: bedrock reached at ~2,800 m at Little Dome C, ice at least 1.2 million years old.
- Shackleton, Higgins et al., PNAS, Oct 2025: ice and trapped air ~6 million years old from the Allan Hills blue-ice
  area, drilled only 100-200 m down: the oldest directly dated ice.
- Meteorites: > 45,000 recovered from Antarctica; ALH84001 (Mars) found in the Allan Hills in Dec 1984; ~300,000 more
  estimated still on the ice (Tollenaar et al., Science Advances 2022). Ice flow brings them to blue-ice areas where
  wind strips the surface (stranding zones).
- Sea level: ~58 m (Bedmap3). Freed of the ice, the bed rises by hundreds of metres in places over thousands to tens of
  thousands of years (isostatic rebound; e.g. Paxman et al. 2022). A full melt would take thousands of years even
  in extreme warming scenarios (e.g. Winkelmann et al., Science Advances 2015).
- Thwaites ("Doomsday") Glacier: ~65 cm of potential sea-level rise. Marine ice sheet instability: ice grounded below
  sea level, warm ocean water reaching underneath.
- NASA GRACE / GRACE-FO (2002-2025): ~128-135 billion tonnes of ice lost per year -> ~4,000 t/s; an Olympic pool holds
  2,500 m3 (= 2,500 t of water) -> ~1.6 pools a second.
- Ockenden et al., Science, 15 Jan 2026: Ice Flow Perturbation Analysis of satellite surface data mapped the whole bed,
  incl. some 30,000 smaller hills and valleys; quote: "we know less about the landscape hidden beneath Antarctica than
  we do about the surface of Mars or Venus."
"""

TITLE = "What's Hiding Under Antarctica's Ice?"
SLUG = "WhatIfLab_Under_Antarcticas_Ice"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Under the Ice"),
    ("hour",    "A Continent Buried"),
    ("week",    "Lakes in the Dark"),
    ("year",    "Mountains and Canyons"),
    ("k1000",   "A Lost World"),
    ("million", "If It All Melted"),
    ("payoff",  "Still Waiting to Be Found"),
]

PAL = {   # (deep bg tint, accent, accent2): glacier blue, ice white, aurora green, a warm accent for the deep past
    "cold":    ("060a12", "7FD3FF", "E8F4FF"),
    "hour":    ("070b14", "8FCBFF", "E8F4FF"),
    "week":    ("05090f", "4FC3FF", "FF6B5A"),
    "year":    ("0a0b10", "B9C8E0", "7FD3FF"),
    "k1000":   ("0b0a06", "8FE08A", "F0C060"),
    "million": ("060b14", "5AB0FF", "FFC24B"),
    "payoff":  ("070a12", "FFC24B", "7FE0FF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
T3D = ("3D scene rendered from NOAA ETOPO 2022 elevation data (public domain; bedrock under the ice from "
       "BedMachine Antarctica); the melting is a visualisation")
NASAV = "https://images-assets.nasa.gov/video/"


def nasa(i, kind="~large", title="", **kw):
    return dict(url=NASAV + i + "/" + i + kind + ".mp4",
                credit=('"%s", NASA Goddard Space Flight Center (public domain)' % title) if title else "NASA (public domain)", **kw)


SCENIC = "GSFC_20161208_Larsen_m12449_Scenic_nadirs"
TRAV1 = "GSFC_20180330_ICESat2_m12905_Traverse_Selects_1"
TRAV2 = "GSFC_20180330_ICESat2_m12905_Traverse_Selects_2"
MCM = "GSFC_20141027_McMurdo_Punta_m10028"
ROSS = "GSFC_20140731_OIB_m11621_Across_the_Ross"
PIG = "GSFC_20181108_PIG_m13110_Iceberg"
LARSEN = "GSFC_20161208_Larsen_m12449_First_Pass"
IS2 = "GSFC_20180926_ICESat2_m12977_Antarctica"

CLIPS = {
    # 3D "ice off" scenes (terrain/shots/ant_*.json -> lf_terrain.yml -> release lf-3d)
    "antmelt":    dict(url=LF3D + "ant_melt.mp4", credit=T3D),
    "gamburtsev": dict(url=LF3D + "ant_gamburtsev.mp4", credit=T3D),
    "denman":     dict(url=LF3D + "ant_denman.mp4", credit=T3D, crop="iw*0.84:ih*0.84:iw*0.08:ih*0.16"),   # top edge = end of the data
    # NASA field footage (public domain); windows chosen frame by frame from contact sheets
    "nunatak":    nasa(SCENIC, title="Larsen C: scenic nadir views", ss=6, t=14),
    "peaks":      nasa(SCENIC, title="Larsen C: scenic nadir views", ss=52, t=22),
    "crevasses":  nasa(SCENIC, title="Larsen C: scenic nadir views", ss=92, t=14),
    "seaice":     nasa(SCENIC, title="Larsen C: scenic nadir views", ss=238, t=16),
    "plateau":    nasa(TRAV1, title="ICESat-2 Antarctic traverse", ss=20, t=40),
    "whiteout":   nasa(TRAV1, title="ICESat-2 Antarctic traverse", ss=124, t=20),
    "traverse":   nasa(TRAV2, title="ICESat-2 Antarctic traverse", ss=131, t=28),
    "mcmair":     nasa(MCM, kind="~medium", title="Operation IceBridge: McMurdo to Punta Arenas", ss=1, t=12),
    "window":     nasa(MCM, kind="~medium", title="Operation IceBridge: McMurdo to Punta Arenas", ss=92.2, t=7.8),
    "halo":       nasa(ROSS, kind="~medium", title="Operation IceBridge: across the Ross Ice Shelf", ss=4.9, t=2.7),   # logo card < 4.5 s, captions from 7.8 s
    "pig1":       nasa(PIG, title="Iceberg B-46 from Pine Island Glacier", ss=0, t=5.5, crop="iw*0.72:ih*0.72:0:ih*0.28"),
    "pig2":       nasa(PIG, title="Iceberg B-46 from Pine Island Glacier", ss=21.4, t=4.6, crop="iw*0.72:ih*0.72:0:ih*0.28"),
    "drift":      nasa(IS2, title="ICESat-2: Antarctica", ss=133, t=9),
    "rema":       dict(url="https://svs.gsfc.nasa.gov/vis/a000000/a004400/a004478/REMA_comp_04_4k_1080p30_2.mp4",
                       credit="The Reference Elevation Model of Antarctica (REMA), NASA Scientific Visualization Studio (public domain)"),
    # (Wikimedia Commons drone clips gullet / rossmist / pibay dropped Dec 8: Commons now rate-limits GitHub runners,
    #  so every shot here comes from NASA servers or our own renders)
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", topic="cables", clip="seabed", at="2*0.8", title="WHAT IF THE CABLES SNAPPED?",
            line="Next Sunday: almost everything you do online travels through cables on the sea floor, about as thick as a garden hose. What if they all snapped tonight?",
            card="Next Sunday: What If the Internet Cables Snapped?")
COMMENT = 'Which would you explore first: the buried mountains, the hidden lakes, or the oldest ice on Earth? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Antarctica is hiding something. Under ice more than four kilometres thick lie mountains the size of the Alps, lakes no one has ever seen, a canyon deeper than any other on land, and the traces of a rainforest.",
      title="WHAT'S UNDER THE ICE?", imgs=["clip:antmelt@0*0.8"]),
    S("cold", "shot",
      "No human has ever stood on any of it. Most of it has not seen daylight for millions of years.",
      cap="Unseen for millions of years", imgs=["clip:peaks@14*0.8"]),
    S("cold", "shot",
      "But we can see it. Planes carrying radar have mapped the rock beneath the ice, one flight line at a time.",
      cap="Mapped by radar, from the air", imgs=["clip:mcmair@0*0.9", "clip:window@1*0.8"]),
    S("cold", "shot",
      "So today we're going to do something impossible. We'll strip the ice off an entire continent, and look at what's underneath.",
      cap="Let's take the ice away", imgs=["clip:antmelt@2*1.0"]),
    S("cold", "shot",
      "And the strangest thing of all is not what scientists have found down there. It's how much is still waiting to be found.",
      cap="Still waiting to be found", imgs=["clip:halo@0*0.75", "clip:seaice@8*0.8"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. A CONTINENT BURIED ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the size. Antarctica is bigger than the United States and Mexico put together, and almost all of it lies under a single sheet of ice.",
      cap="Bigger than the USA and Mexico combined", imgs=["clip:traverse@0*0.8"]),
    S("hour", "shot",
      "On average that ice is almost two kilometres thick. In the thickest place ever measured, it reaches 4,757 metres. Stand Mount Fuji inside it, and Fuji vanishes.",
      cap="Thickest ice: 4,757 m", viz="thick"),
    S("hour", "shot",
      "Altogether that's about 27 million cubic kilometres of ice. It is so heavy that it presses the rock beneath it down into the Earth.",
      cap="27 million km³ of ice", imgs=["clip:peaks@0*0.8", "clip:nunatak@2*0.8"]),
    S("hour", "shot",
      "So how do you see through four kilometres of ice? You fly over it with radar. Radio waves pass through ice, bounce off the rock below, and the echo tells you how deep the floor is.",
      cap="Ice-penetrating radar", imgs=["antarctica icebridge aircraft over ice", "clip:window@0*0.8"]),
    S("hour", "shot",
      "Teams have flown that pattern for more than sixty years. In 2025, a project called Bedmap3 combined 82 million measurements into the sharpest map yet of the land under the ice.",
      cap="Bedmap3 · 82 million measurements", imgs=["clip:rema@20*0.8", "antarctica ellsworth range aerial"]),
    S("hour", "shot",
      "Cut a straight line across the continent with it, and this is what you see. A real slice through Antarctica, from one ocean to the other.",
      cap="A real slice through Antarctica", viz="section", vopt=dict(mode="ice")),
    S("hour", "shot",
      "On the left is West Antarctica. Much of its ice rests on rock far below sea level. In the Bentley Trench, the floor sits more than two kilometres below the sea.",
      cap="Ice resting below sea level", viz="section", vopt=dict(mode="below")),
    S("hour", "shot",
      "On the right is East Antarctica: higher, older and thicker. And under both halves are things nobody expected to find.",
      cap="East Antarctica", imgs=["clip:antmelt@4*0.8"]),

    # ==================== 2. LAKES IN THE DARK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Here is the first surprise. Under all that ice, there is liquid water.",
      cap="Liquid water under the ice", imgs=["clip:crevasses@6*0.8"]),
    S("week", "shot",
      "The rock is warmed from below by the Earth's own heat. The thick ice above traps that heat like a blanket, and the enormous pressure lets the bottom of the ice melt.",
      cap="Warmed from below, pressed from above", imgs=["clip:plateau@14*0.8"]),
    S("week", "shot",
      "So far, scientists have found 675 lakes hidden under the ice.",
      cap="675 lakes under the ice", viz="lakes"),
    S("week", "shot",
      "The biggest is Lake Vostok. It is about 250 kilometres long, up to around 900 metres deep, and buried under nearly four kilometres of ice.",
      cap="Lake Vostok", viz="vostok"),
    S("week", "shot",
      "The Soviet Union built a research station right on top of it in 1957. It took until the 1990s for scientists to confirm that a lake almost the size of Lake Ontario lay underneath.",
      cap="Vostok Station", imgs=["antarctica vostok station"]),   # photo is a later NSF shot (Russian, French + US flags: the joint ice-core era), not 1957
    S("week", "shot",
      "In February 2012, after decades of drilling, the Russian team finally broke through to the water, 3,769 metres down.",
      cap="February 2012 · 3,769 m down", viz="vostok"),
    S("week", "shot",
      "That lake may have been sealed under the ice for millions of years. A time capsule, in total darkness.",
      cap="Sealed for perhaps millions of years", imgs=["clip:whiteout@4*0.7"]),
    S("week", "shot",
      "Is anything alive down there? In 2013, an American team drilled through 800 metres of ice into a smaller lake called Whillans, and brought up the water.",
      cap="Lake Whillans, 2013", imgs=["clip:traverse@14*0.8"]),
    S("week", "shot",
      "It was full of life. About 130,000 cells in every millilitre, and nearly 4,000 different kinds of microbes, living in the dark with no sunlight at all.",
      cap="Nearly 4,000 kinds of microbes", imgs=["antarctica microbes microscope"]),
    S("week", "shot",
      "They live by eating rock, pulling energy out of minerals in the mud. It's the same trick that life might use on icy moons like Jupiter's Europa.",
      cap="Living on rock", imgs=["antarctica europa ice moon"]),
    S("week", "shot",
      "And sometimes this hidden water escapes. At the end of the Taylor Glacier, a waterfall the colour of blood pours out of the ice.",
      cap="Blood Falls", imgs=["antarctica blood falls"]),
    S("week", "shot",
      "It isn't blood. It's ancient, salty water loaded with iron, which rusts red the moment it meets the air. And it, too, is full of microbes.",
      cap="Iron that rusts on contact with air", imgs=["antarctica blood falls close", "antarctica taylor valley"]),

    # ==================== 3. MOUNTAINS AND CANYONS ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Now let's take the ice away completely.",
      cap="Ice off", imgs=["clip:antmelt@3*1.0"]),
    S("year", "shot",
      "In the middle of East Antarctica, a mountain range appears. The Gamburtsev Mountains run for about 1,200 kilometres, as big as the Alps, with peaks close to 3,000 metres high.",
      cap="The Gamburtsev Mountains", imgs=["clip:gamburtsev@0*0.8"]),
    S("year", "shot",
      "And they are completely buried. Even their highest summits lie under hundreds of metres of ice.",
      cap="Buried peaks", imgs=["clip:gamburtsev@5*0.7"]),
    S("year", "shot",
      "Soviet scientists first detected them in 1958, by setting off explosions on the ice and listening to the echoes.",
      cap="Discovered in 1958", imgs=["clip:traverse@10*0.8"]),
    S("year", "shot",
      "They have sharp peaks and deep valleys, like young mountains. Yet they formed more than 500 million years ago. Mountains that old are usually worn down to stumps. These were frozen in time under the ice.",
      cap="More than 500 million years old", imgs=["clip:gamburtsev@2*0.6"]),
    S("year", "shot",
      "Head towards the coast and the floor falls away. Under the Denman Glacier lies the deepest canyon on land anywhere on Earth.",
      cap="The Denman canyon", imgs=["clip:denman@0*0.8"]),
    S("year", "shot",
      "Its floor is more than 3,500 metres below sea level. The shore of the Dead Sea, the lowest dry land you can stand on, is about 430 metres below.",
      cap="Deeper than anywhere else on land", viz="depths"),
    S("year", "shot",
      "And the whole canyon is filled to the brim with ice.",
      cap="Filled with ice", imgs=["clip:denman@5*0.7"]),
    S("year", "shot",
      "Back in the west, it's even stranger. Here's our slice again, with the ice that sits below sea level marked in red.",
      cap="Below sea level", viz="section", vopt=dict(mode="below")),
    S("year", "shot",
      "Take the ice away, and much of West Antarctica would not be land at all. It would be open sea, dotted with islands.",
      cap="West Antarctica: open sea", imgs=["clip:antmelt@6*0.8"]),

    # ==================== 4. A LOST WORLD ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Antarctica was not always frozen. In 2017, a German and British team drilled into the seabed off West Antarctica and pulled up a core of ancient mud.",
      cap="2017: a core from the seabed", imgs=["clip:seaice@0*0.8"]),
    S("k1000", "shot",
      "Inside it were roots, pollen and spores from a rainforest. Ninety million years ago, about 900 kilometres from the South Pole, there was a forest.",
      cap="90 million years ago", viz="timeline", vopt=dict(upto=1)),
    S("k1000", "shot",
      "It was mild there, about 12 degrees on average, even though the forest spent months of every year in darkness.",
      cap="A rainforest near the pole", imgs=["antarctica temperate rainforest"]),
    S("k1000", "shot",
      "Then, about 34 million years ago, as carbon dioxide in the air fell, the ice began to grow. It has covered the continent ever since.",
      cap="34 million years ago: the ice arrives", viz="timeline", vopt=dict(upto=2)),
    S("k1000", "shot",
      "Under East Antarctica, scientists have found a whole landscape of river valleys and ridges, about the size of Belgium, frozen in place for at least 14 million years.",
      cap="A landscape the size of Belgium", viz="timeline", vopt=dict(upto=3)),
    S("k1000", "shot",
      "Rivers carved it before the ice arrived. Then the ice sealed it, like a museum under glass.",
      cap="Carved by rivers, sealed by ice", imgs=["antarctica dry valleys", "clip:peaks@8*0.8"]),
    S("k1000", "shot",
      "The ice itself is a time machine. Each year's snow traps a little air, and when it turns to ice, those bubbles keep a sample of the ancient sky.",
      cap="Bubbles of ancient air", imgs=["antarctica ice core"]),
    S("k1000", "shot",
      "In January 2025, a European team drilled 2,800 metres down to bedrock and brought up ice at least 1.2 million years old.",
      cap="2025: 1.2 million-year-old ice", imgs=["antarctica ice core drilling"]),
    S("k1000", "shot",
      "And later that year, in the Allan Hills, where old ice is pushed up close to the surface, scientists dated ice and trapped air from six million years ago. The oldest ever found.",
      cap="Six million years old", viz="timeline"),
    S("k1000", "shot",
      "The ice keeps something else, too: rocks from space. The moving ice carries meteorites to places where the wind strips the surface away, and they collect on fields of blue ice.",
      cap="Meteorites on blue ice", imgs=["antarctica blue ice meteorite"]),
    S("k1000", "shot",
      "More than 45,000 have been picked up in Antarctica. One, found in the Allan Hills in 1984, came from Mars.",
      cap="ALH84001: a rock from Mars", imgs=["antarctica meteorite search", "antarctica alh84001"]),
    S("k1000", "shot",
      "And a 2022 study estimated that about 300,000 more are still out there on the ice, waiting to be found.",
      cap="~300,000 still waiting", imgs=["clip:drift@0*0.8"]),

    # ==================== 5. IF IT ALL MELTED ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Which brings us to the question everyone asks. What if all of this ice really did melt?",
      cap="What if it all melted?", imgs=["clip:plateau@30*0.8"]),
    S("million", "shot",
      "There is enough water locked up here to raise the world's oceans by about 58 metres. That's higher than a 20-storey building, along every coast on Earth.",
      cap="+58 m of sea level", viz="sealevel"),
    S("million", "shot",
      "The land would change too. Freed from the weight, the rock would slowly spring back up, by hundreds of metres in places, over thousands of years.",
      cap="The land springs back", viz="section", vopt=dict(mode="rebound")),
    S("million", "shot",
      "But that is not about to happen. Most of the ice sits high on East Antarctica, and melting all of it would take thousands of years, even with extreme warming.",
      cap="Not any time soon", imgs=["clip:plateau@24*0.8"]),
    S("million", "shot",
      "The part to watch is the west. There, the ice rests on rock below sea level, and warmer ocean water can creep in underneath it.",
      cap="Warm water from below", viz="section", vopt=dict(mode="below")),
    S("million", "shot",
      "Thwaites Glacier, nicknamed the Doomsday Glacier, holds enough ice on its own to raise the seas by about 65 centimetres.",
      cap="Thwaites: the Doomsday Glacier", imgs=["clip:pig1@0*0.8", "antarctica thwaites glacier"]),
    S("million", "shot",
      "Its neighbour, Pine Island Glacier, keeps shedding icebergs. This one broke away in 2018.",
      cap="Pine Island Glacier, 2018", imgs=["clip:pig2@0*0.8", "clip:pig1@1*0.8"]),
    S("million", "shot",
      "Satellites that weigh the ice from orbit show Antarctica losing about 130 billion tonnes of it every year.",
      cap="~130 billion tonnes a year", imgs=["clip:crevasses@0*0.8"]),
    S("million", "shot",
      "That's about 4,000 tonnes every second. Weight for weight, more than an Olympic swimming pool of water, every second, day and night.",
      cap="4,000 tonnes every second", viz="loss"),

    # ==================== 6. STILL WAITING TO BE FOUND ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the most surprising part of all. For all the planes, ships and satellites, we still barely know this place.",
      cap="We still barely know it", imgs=["clip:rema@60*0.8"]),
    S("payoff", "shot",
      "In January 2026, a team used satellite images of the ice surface, which ripples over the hills buried far below, to map the whole continent's floor. They found some 30,000 hills and valleys nobody had charted.",
      cap="Science, January 2026", imgs=["clip:drift@2*0.7", "clip:nunatak@6*0.8"]),
    S("payoff", "shot",
      "And yet the lead scientist said we know less about the landscape under Antarctica than we do about the surface of Mars.",
      cap="Less known than the surface of Mars", imgs=["antarctica mars surface"]),
    S("payoff", "shot",
      "Lakes still unsampled. Older ice still undrilled. Canyons and mountains seen only by radio waves.",
      cap="Still unexplored", imgs=["clip:gamburtsev@8*0.6", "clip:denman@8*0.6"]),
    S("payoff", "shot",
      "Antarctica is the last great unexplored landscape on our planet. It's been hiding in plain sight, under the ice.",
      cap="The last unexplored landscape", imgs=["clip:traverse@20*0.8"]),
    S("payoff", "statement",
      "So the next time you see that big white shape at the bottom of the map, remember. It isn't empty. It's covered.",
      title="IT ISN'T EMPTY. IT'S COVERED.", imgs=["clip:antmelt@6*0.6"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What's really under Antarctica's ice? Mountains the size of the Alps, 675 hidden lakes, the deepest canyon on land, a frozen river landscape, the remains of a 90-million-year-old rainforest, and meteorites from Mars. We strip the ice off an entire continent and look.

The 3D scenes and the cross-section were made from NOAA's ETOPO 2022 elevation data (bedrock under the ice from BedMachine Antarctica). Ice figures come from Bedmap3 (Scientific Data, 2025); the lakes from Livingstone et al. (2022); Lake Whillans from Christner et al. (Nature, 2014); the Denman canyon from Morlighem et al. (Nature Geoscience, 2019); the rainforest from Klages et al. (Nature, 2020); the river landscape from Jamieson et al. (Nature Communications, 2023); the oldest ice from Beyond EPICA (2025) and Shackleton et al. (PNAS, 2025); meteorites from Tollenaar et al. (Science Advances, 2022); ice loss from NASA's GRACE and GRACE-FO satellites; the new bed map from Ockenden et al. (Science, 2026). Footage: NASA Goddard Space Flight Center, Operation IceBridge, ICESat-2 and the NASA Scientific Visualization Studio (public domain) and free-licensed drone footage credited below; photos credited below. Figures are rounded."""

TAGS = "#whatif #antarctica #science #documentary #geology #ice #mystery"

THUMB = {
    "img": "clip:antmelt@8",
    "lines": [("WHAT'S HIDING UNDER", "F4F7FB"), ("ANTARCTICA'S ICE?", "7FD3FF")],
    "sub": "Mountains, lakes and a lost rainforest",
    "size": 118,
}
