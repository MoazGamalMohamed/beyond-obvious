# -*- coding: utf-8 -*-
"""What If Lab: "What If Yellowstone Erupted Tomorrow?" (long-form, ~13 min). Slot: Sun 3 Jan 2027.

Built by build.py with LF_TOPIC=yellowstone. Visuals: real moving footage of Yellowstone (Commons CC BY / NPS public
domain), 3D fly-overs rendered from USGS elevation data and orthoimagery (terrain/, public domain data), USGS / NOAA /
NASA photos, and lf_volcano.py drawings made from real data (viz=..., options in vopt={...}).

Fact notes (the figures the narration relies on; all checked Dec 2026):
- Three caldera-forming eruptions: Huckleberry Ridge ~2.08 Ma (~2,500 km3), Mesa Falls ~1.3 Ma (~280 km3), Lava Creek
  ~631 ka (~1,000 km3). Mount St. Helens 1980 ~1 km3. VEI 8 = deposits > 1,000 km3 (USGS). 1,000 km3 spread over Texas
  (696,000 km2) = 1.4 m.
- Gaps 0.8 and 0.66 Myr, average ~0.73 Myr: "we are still about 90,000 years away" from even the average (USGS
  Questions about future volcanic activity). Annual probability "1 in 730,000 or 0.00014%", from three events only
  (USGS Questions about supervolcanoes). Most likely next eruption: a lava flow / hydrothermal explosion (USGS).
- Caldera ~45 x 70 km (30 x 45 miles). >10,000 hydrothermal features, >500 geysers, about half the world's (NPS).
  Steamboat = world's tallest active geyser (NPS). 1,500-2,500 earthquakes a year (USGS). Last lava flows ~70,000 years
  ago (Pitchstone Plateau, USGS).
- Ash model: Mastin, Van Eaton & Lowenstern, G3 2014 (USGS/AGU release): >1 m near the park; Billings, Casper:
  centimetres to >1 m; Minneapolis, Des Moines: centimetres; New York, Washington, LA, Miami: millimetres or less;
  Pacific NW up to a few cm. The umbrella cloud spreads ash in all directions, even 1,500 km upwind.
- Eyjafjallajokull 2010: European airspace shut for ~a week, ~100,000 flights cancelled. Pinatubo 1991: global
  cooling ~0.5 C for 1-2 years (NASA). Tambora 1815 (largest in recorded history) -> 1816 "Year Without a Summer":
  June snow in New England, crop failures and famine; Mary Shelley began Frankenstein at Lake Geneva that summer.
  Lava Creek (~1,000 km3) is several times Tambora (~150-180 km3 bulk).
- Hotspot track: caldera fields from ~16 Ma (McDermitt, NV/OR) to Yellowstone; North American plate moves SW over a
  fixed plume at a few cm/yr. Ashfall Fossil Beds (Nebraska): ~12 Ma, ~200 skeletons incl. >100 Teleoceras rhinos,
  ash from the hotspot's Bruneau-Jarbidge field in SW Idaho (~1,600 km away); ~30 cm of ash, deeper drifts at the
  watering hole; animals died over weeks, many with bone lesions from lung failure.
- Maguire et al., Science, 2 Dec 2022: peak melt fraction 16-20% in the upper-crustal reservoir. Bennington et al.,
  Nature 637 (Jan 2025, magnetotellurics): every chamber below ~20% melt, eruptions need roughly 40%+; only the
  northeast rhyolitic chambers could feed future eruptions, on geological timescales. Nature 640 (Apr 2025, Rice
  Univ.): a volatile-rich cap ~3.8 km down, imaged with a 53,000-lb (24 t) vibroseis truck run at night and 600+
  seismometers; gas venting through it acts like a pressure-release valve.
- Biscuit Basin hydrothermal explosion 23 July 2024: plume of steam, rock and mud several hundred feet high, boardwalk
  damaged, no serious injuries (USGS/NPS). Ear Spring, Sept 2018: up to ~30 ft, ejected ~100 coins, cans, a cement
  block and a 1930s baby pacifier (NPS via Smithsonian, LiveScience).
- JPL's Brian Wilcox (2017): a thought experiment to drill in and pump water to extract heat (and electricity);
  USGS: not practical, and drilling carries risks.
"""

TITLE = "What If Yellowstone Erupted Tomorrow?"
SLUG = "WhatIfLab_If_Yellowstone_Erupted"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tomorrow"),
    ("hour",    "The First Hour"),
    ("week",    "The First Week"),
    ("year",    "The Year Without a Summer"),
    ("k1000",   "The Hotspot's Trail"),
    ("million", "Is It Overdue?"),
    ("payoff",  "What Will Really Happen"),
]

PAL = {   # (deep bg tint, accent, accent2): lava orange, sulphur gold, geyser blue
    "cold":    ("0b0806", "FF7A3C", "FFC24B"),
    "hour":    ("0c0705", "FF6B3C", "FFB347"),
    "week":    ("0a0a0b", "D9D4CC", "FF8A4C"),
    "year":    ("070b12", "9FC8FF", "E8E2D0"),
    "k1000":   ("0e0906", "FFA24C", "F2C14E"),
    "million": ("080c12", "7FD3FF", "FF8A4C"),
    "payoff":  ("0b0806", "FFC24B", "7FE0FF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
T3D = "3D fly-over rendered from USGS 3DEP elevation data and USGS National Map orthoimagery (public domain)"
NASAV = "https://images-assets.nasa.gov/video/"
CLIPS = {
    # 3D fly-overs (terrain/shots/*.json -> lf_terrain.yml -> release lf-3d)
    "caldera3d":  dict(url=LF3D + "yellowstone_caldera.mp4", credit=T3D),
    "prismatic3d": dict(url=LF3D + "grand_prismatic.mp4", credit=T3D),
    "snake3d":    dict(url=LF3D + "snake_river_plain.mp4", credit=T3D, ss=2.4, t=5.0),   # skip a mismatched tile (0-2 s) and the sky edge (8 s+)
    "ash3d":      dict(url=LF3D + "yellowstone_ash.mp4", credit=T3D + "; ash colouring is a simulation"),
    # Yellowstone, filmed: NPS Yellowstone video library b-roll (public domain). Commons clips were dropped Dec 8:
    # Wikimedia now rate-limits GitHub runners, so footage comes from NPS / USGS / NASA servers.
    "castle":     dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/7AD20D8E-155D-451F-6799DC8FF5C93BD3/yell-UGBasin341A4353MOV_1280x720.mp4",
                       credit="Castle Geyser, Yellowstone National Park, NPS (public domain)"),
    "castlesteam": dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/7C1B3B7B-155D-451F-67A0A46938AE547B/yell-UGBasin341A4294MOV_1280x720.mp4",
                       credit="Castle Geyser steam, Yellowstone National Park, NPS (public domain)"),
    "fountaingeyser": dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/FEF730F4-155D-451F-675352504BCD06D3/yell-AA140101MXF_1280x720.mp4",
                       credit="Fountain Geyser, Yellowstone National Park, NPS (public domain)"),
    "mudpot":     dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/793625B6-155D-451F-6765089EF7D095D1/yell-LGBasin00558MTS_1280x720.mp4",
                       credit="Mud pots, Yellowstone National Park, NPS (public domain)"),
    "norris":     dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/AE5CDB99-155D-451F-67D56CA7FFDC4C3D/yell-Norris00145MTS_1280x720.mp4",
                       credit="Norris Geyser Basin, Yellowstone National Park, NPS (public domain)"),
    "basin":      dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/7FA88D51-155D-451F-679C3AC98129553F/yell-LGBasin00568MTS_1280x720.mp4",
                       credit="Lower Geyser Basin, Yellowstone National Park, NPS (public domain)"),
    "sawmill":    dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/7D9426C2-155D-451F-67C4F10DB688CCF4/yell-UGBasin341A4357MOV_1280x720.mp4",
                       credit="Sawmill Geyser, Yellowstone National Park, NPS (public domain)"),
    "clepsydra":  dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/78AA8315-155D-451F-67E1FD5D77864E6A/yell-LGBasin00563MTS_1280x720.mp4",
                       credit="Clepsydra Geyser, Yellowstone National Park, NPS (public domain)"),
    "bison":      dict(url="https://www.nps.gov/nps-audiovideo/legacy/yell/FE0B0B54-155D-451F-6723D2C9538825F8/yell-341A2675_1280x720.mp4",
                       credit="Bison, Yellowstone National Park, NPS (public domain)"),
    "beryl":      dict(file="File:Beryl spring 20190715 135607 VID.webm"),   # already on our clip mirror
    # elsewhere
    "lava":       dict(url="https://usgs-ocapsv2-public-input-media.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/video/multimediaFile-2249.mp4",
                    ss=7.8, t=30, crop="iw*0.88:ih*0.88:iw*0.12:0",   # skip the title cards; crop drops the USGS corner bug
                    credit="Kilauea fissure 8 lava flows, 2018, U.S. Geological Survey / Hawaiian Volcano Observatory (public domain)"),
    "harvest":    dict(file="File:Harvest (20180715-FPAC-KLS-0001).webm"),   # USDA, public domain (same file as bo_newbody "wheat": mirrored)
    "snowleaf":   dict(url=NASAV + "GSFC_20120703_GPM_m11067_Snow_montage/GSFC_20120703_GPM_m11067_Snow_montage~large.mp4",
                       credit='"GPM: What We Don\'t Know About Snow: Snowfall B-Roll", NASA Goddard Space Flight Center (public domain)'),
    "ashglobe":   dict(url=NASAV + "GSFC_20160512_Volcanic_m12221_Ash/GSFC_20160512_Volcanic_m12221_Ash~large.mp4", crop="1120:630:400:230",
                       credit='"Tracking Volcanic Ash With Satellites", NASA Goddard Space Flight Center (public domain)'),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", topic="gravity", clip="iss", at="2", title="WHAT IF GRAVITY DOUBLED?",
            line="Next Sunday: what if Earth's gravity suddenly doubled tonight? The first problem would be your own body.",
            card="Next Sunday: What If Earth's Gravity Doubled?")
COMMENT = 'Where do you live? How much Yellowstone ash do you think would reach you? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tomorrow morning, the most famous park in America tears itself apart. Because Yellowstone, home of Old Faithful, sits on top of one of the biggest volcanoes on Earth.",
      title="YELLOWSTONE ERUPTS", imgs=["clip:caldera3d@0*0.8"]),
    S("cold", "shot",
      "The last time it truly erupted, it blasted out about a thousand cubic kilometres of rock and ash. Enough to bury the whole of Texas more than a metre deep.",
      cap="1,000 km³ of rock and ash", imgs=["yellowstone mount st helens 1980 plume", "clip:ash3d@0*0.8"]),
    S("cold", "shot",
      "So what would really happen? In the first hour, the first week, the first year? And the question everyone asks: is Yellowstone overdue?",
      cap="Is it overdue?", imgs=["clip:fountaingeyser@4*0.7", "clip:mudpot@2"]),
    S("cold", "shot",
      "Let's find out. And the answer is stranger, and far more reassuring, than the internet would have you believe.",
      cap="Let's find out", imgs=["clip:sawmill@10*0.8"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST HOUR ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Most visitors never realise they're standing inside a volcano. Yellowstone has no towering cone. It's a caldera: a vast hollow about seventy kilometres long, left when the ground collapsed after its last super-eruption.",
      cap="The Yellowstone caldera · about 70 km long", imgs=["clip:caldera3d@1*0.75"]),
    S("hour", "shot",
      "The heat is still down there. It powers more than ten thousand hot springs, mud pots and steam vents, and about half of all the geysers on Earth.",
      cap="More than 10,000 hot springs and vents", imgs=["clip:prismatic3d@0*0.8", "clip:beryl@2"]),
    S("hour", "shot",
      "Castle Geyser. Fountain Geyser. Sawmill Geyser. And Steamboat, the tallest active geyser in the world. Every one is groundwater boiled by heat rising from far below.",
      cap="Castle · Fountain · Sawmill", imgs=["clip:castle@4*0.8", "clip:fountaingeyser@20", "clip:sawmill@4"]),
    S("hour", "shot",
      "An eruption this big wouldn't come out of nowhere. Scientists expect weeks or months of warnings: swarms of earthquakes, the ground bulging upward, new steam bursting from the ground.",
      cap="Weeks to months of warning signs", imgs=["clip:mudpot@8", "clip:norris@4"]),
    S("hour", "shot",
      "Then the ground splits along a giant ring of cracks, and gas-charged magma bursts out all at once, like a shaken bottle of soda opened in one go.",
      cap="Like a shaken bottle of soda", imgs=["clip:castle@14*0.6", "clip:lava@4*0.8"]),
    S("hour", "shot",
      "Columns of ash and gas would shoot more than thirty kilometres up, far above the height where airliners fly, and into the stratosphere.",
      cap="Ash columns more than 30 km high", imgs=["yellowstone pinatubo 1991 eruption column"]),
    S("hour", "shot",
      "Parts of those columns would collapse into pyroclastic flows: avalanches of scorching ash and gas that race across the land at hundreds of kilometres an hour, burying everything for dozens of kilometres around.",
      cap="Pyroclastic flows · hundreds of km/h", imgs=["yellowstone pinatubo pyroclastic flow deposits"]),
    S("hour", "shot",
      "Here's the scale. Mount St. Helens in 1980, one of the most famous eruptions of the last century, threw out about one cubic kilometre.",
      cap="Mount St. Helens, 1980 · about 1 km³", imgs=["yellowstone mount st helens before 1980", "yellowstone mount st helens 1980 plume"]),
    S("hour", "shot",
      "Yellowstone's last super-eruption: about a thousand. And its biggest, two point one million years ago: around two and a half thousand.",
      cap="1,000 times Mount St. Helens", viz="eruptsize"),
    S("hour", "shot",
      "That puts it at the very top of the scale volcanologists use, the Volcanic Explosivity Index. A level eight. A super-eruption.",
      cap="Volcanic Explosivity Index 8", imgs=["clip:caldera3d@4*0.7"]),

    # ==================== 2. THE FIRST WEEK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Next comes the ash. A super-eruption's cloud grows so large that it spreads in every direction at once, even upwind, as a giant umbrella cloud.",
      cap="An umbrella cloud", imgs=["clip:ashglobe@14*0.8"]),
    S("week", "shot",
      "In 2014, scientists at the US Geological Survey simulated exactly this. Towns close to the park, like Billings in Montana, could be buried under anything from centimetres to more than a metre of ash.",
      cap="USGS model, 2014", viz="ashmap", vopt=dict(upto=2)),
    S("week", "shot",
      "Farther out, Denver and Minneapolis would get centimetres. Even New York and Los Angeles would get a dusting of a few millimetres.",
      cap="Ash across the whole country", viz="ashmap", vopt=dict(upto=4)),
    S("week", "shot",
      "And volcanic ash isn't soft like ash from a fire. It's tiny shards of rock and glass, sharp, gritty, and it doesn't dissolve in water.",
      cap="Shards of rock and glass", imgs=["yellowstone volcanic ash layer hands"]),
    S("week", "shot",
      "Soaked by rain, it gets heavy enough to collapse roofs. It clogs engines and air filters, shorts out power lines, and blocks drains and water supplies.",
      cap="Heavy, gritty, everywhere", imgs=["clip:ash3d@3*0.8"]),
    S("week", "shot",
      "It also destroys jet engines. In 2010, a far smaller eruption in Iceland shut down European airspace for days. About a hundred thousand flights were cancelled. After Yellowstone, flights across North America would stop.",
      cap="2010: 100,000 flights cancelled", imgs=["yellowstone grounded planes parked", "clip:ashglobe@40*0.8"]),
    S("week", "shot",
      "Ash would smother farms across the Great Plains and the Midwest, where much of America's corn, wheat and beef comes from.",
      cap="America's breadbasket", imgs=["clip:harvest@20", "clip:bison@2"]),
    S("week", "shot",
      "And because the world buys American grain, food prices would jump far beyond the United States.",
      cap="A global food shock", imgs=["yellowstone empty supermarket shelves"]),
    S("week", "shot",
      "Yet most people would survive the ash. The deadliest zone is close to the volcano. Farther away, the danger is to the things we depend on: power, water, transport and food.",
      cap="Most people would survive", viz="ashmap", vopt=dict(upto=4, spread=False)),

    # ==================== 3. THE YEAR WITHOUT A SUMMER ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "The longest-lasting effect would be invisible. Along with the ash, the eruption blasts sulfur gas into the stratosphere. There it turns into a fine haze of droplets that reflects sunlight back into space.",
      cap="A haze that reflects sunlight", imgs=["yellowstone etna plume from space", "clip:ashglobe@26*0.8"]),
    S("year", "shot",
      "We've watched a small version of this happen. In 1991, Mount Pinatubo in the Philippines cooled the whole planet by about half a degree for more than a year.",
      cap="Pinatubo, 1991 · the planet cooled by ~0.5 °C", imgs=["yellowstone pinatubo 1991 eruption column"]),
    S("year", "shot",
      "And in 1815, Mount Tambora in Indonesia produced the largest eruption in recorded history.",
      cap="Tambora, 1815", imgs=["yellowstone tambora caldera from space"]),
    S("year", "shot",
      "The next year became known as the Year Without a Summer. In 1816, snow fell in New England in June. Frosts killed crops all summer long.",
      cap="1816: snow in June", imgs=["clip:snowleaf@20*0.8"]),
    S("year", "shot",
      "Harvests failed across Europe and North America. Food riots broke out, and famine followed.",
      cap="The Year Without a Summer", imgs=["yellowstone ulfsparre 1816", "yellowstone drought corn"]),
    S("year", "shot",
      "That cold, stormy summer, a young writer stuck indoors by Lake Geneva started a ghost story. Her name was Mary Shelley. The story became Frankenstein.",
      cap="Frankenstein was born in 1816", imgs=["yellowstone lake geneva storm"]),
    S("year", "shot",
      "Yellowstone's last super-eruption was several times bigger than Tambora. Climate models suggest global temperatures could fall by a few degrees, for several years.",
      cap="Several years of cold", imgs=["clip:snowleaf@65*0.8"]),
    S("year", "shot",
      "That means failed harvests across the Northern Hemisphere, year after year. Not the lava, not the ash, but hunger may be the most serious danger of all.",
      cap="The real danger: hunger", imgs=["yellowstone drought corn", "clip:harvest@60*0.8"]),

    # ==================== 4. THE HOTSPOT'S TRAIL ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "But why is there a supervolcano in the middle of America at all? Deep below Yellowstone, a plume of unusually hot rock rises from inside the Earth. Geologists call it a hotspot.",
      cap="The Yellowstone hotspot", viz="magma", vopt=dict(cap=False)),
    S("k1000", "shot",
      "The hotspot stays roughly in place. But the continent above it doesn't. North America drifts south-west by a few centimetres a year.",
      cap="A few centimetres a year", viz="hotspot"),
    S("k1000", "shot",
      "So over millions of years, the hotspot has burned a trail of giant volcanoes across the land: from Nevada and Oregon sixteen million years ago, across Idaho, to Yellowstone today.",
      cap="16 million years of eruptions", viz="hotspot"),
    S("k1000", "shot",
      "You can still see the trail from the air. It's the Snake River Plain: a broad, flat arc of old lava and ash cutting across southern Idaho.",
      cap="The Snake River Plain", imgs=["clip:snake3d@0*0.6"]),
    S("k1000", "shot",
      "Each of those old volcanoes had its own super-eruptions. And sixteen hundred kilometres away, in Nebraska, we can see exactly what one of them did.",
      cap="1,600 km from the eruption", viz="hotspot", vopt=dict(ashfall=True)),
    S("k1000", "shot",
      "Twelve million years ago, herds of rhinos gathered at a watering hole there. Then the sky filled with ash from an eruption in what is now Idaho.",
      cap="12 million years ago", imgs=["yellowstone teleoceras rhino life"]),
    S("k1000", "shot",
      "About thirty centimetres of ash settled over the land, and drifted far deeper at the watering hole. Over the following weeks, the animals breathed it in. Many died with bones damaged by lung failure.",
      cap="Killed by breathing ash", imgs=["yellowstone ashfall teleoceras adult"]),
    S("k1000", "shot",
      "They're still there: whole skeletons, mothers beside their calves, lying exactly where they fell. Today the site is called Ashfall Fossil Beds.",
      cap="Ashfall Fossil Beds, Nebraska", imgs=["yellowstone ashfall teleoceras calf"]),

    # ==================== 5. IS IT OVERDUE? ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Yellowstone itself has had three super-eruptions: two point one million years ago, one point three million, and six hundred and thirty-one thousand years ago.",
      cap="Three super-eruptions", viz="eruptline", vopt=dict(average=False)),
    S("million", "shot",
      "The gaps between them were about eight hundred thousand years, and about six hundred and sixty thousand. Since the last one: six hundred and thirty-one thousand years. So is it overdue?",
      cap="Is it overdue?", viz="eruptline", vopt=dict(average=False)),
    S("million", "shot",
      "Even if volcanoes kept time like clocks, we'd still be about ninety thousand years short of the average gap. But they don't. Three eruptions are far too few to set any kind of schedule.",
      cap="Volcanoes don't run on schedules", viz="eruptline"),
    S("million", "statement",
      "The US Geological Survey puts the chance of another super-eruption in any given year at about one in seven hundred and thirty thousand. And even that is only a rough average of three events.",
      title="1 IN 730,000 A YEAR", imgs=["clip:bison@8*0.8"]),
    S("million", "shot",
      "Meanwhile, Yellowstone is one of the most closely watched volcanoes on Earth. Seismometers record fifteen hundred to twenty-five hundred earthquakes there every year, almost all too small to feel.",
      cap="1,500 to 2,500 earthquakes a year", imgs=["clip:mudpot@12", "clip:beryl@10"]),
    S("million", "shot",
      "And GPS stations track the ground rising and falling by centimetres, as hot fluids move underneath. Yellowstone breathes.",
      cap="The ground rises and falls", imgs=["clip:caldera3d@5*0.6"]),
    S("million", "shot",
      "In the last few years, scientists have finally got a clear look inside. In 2022, a team mapped the magma reservoir using seismic waves. It's huge. But it's mostly solid.",
      cap="Science, 2022", viz="magma", vopt=dict(cap=False)),
    S("million", "shot",
      "At most, around a fifth of it is molten. The rest is hot, crystal-packed rock. Less a lake of lava, more a hot sponge with a little melt in its pores.",
      cap="Less a lake of lava, more a sponge", viz="magma", vopt=dict(cap=False, gauge=True)),
    S("million", "shot",
      "A 2025 study found that every chamber under the park is below twenty percent melt, while a giant explosive eruption seems to need roughly forty percent or more.",
      cap="Nature, January 2025", viz="magma", vopt=dict(cap=False, gauge=True)),
    S("million", "shot",
      "Another 2025 team drove a twenty-four-tonne vibrating truck through the park at night and recorded the echoes. Three point eight kilometres down, they found a lid of gas-rich magma.",
      cap="Nature, April 2025", viz="magma", vopt=dict(cap=True)),
    S("million", "shot",
      "Gas is leaking out through that lid steadily, like steam escaping from a pot. It works like a pressure-release valve.",
      cap="A pressure-release valve", viz="magma", vopt=dict(cap=True)),
    S("million", "shot",
      "That same January study found that the chambers most able to feed a future eruption lie under the north-east of the park. Not soon, its authors stress: on geological timescales.",
      cap="Not soon: geological timescales", imgs=["clip:caldera3d@6*0.6"]),

    # ==================== 6. WHAT WILL REALLY HAPPEN ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So if a super-eruption isn't coming, what is? The most likely next eruption at Yellowstone is a lava flow. The last ones oozed out about seventy thousand years ago.",
      cap="Last lava flow · about 70,000 years ago", viz="eruptline", vopt=dict(lava=True, average=False)),
    S("payoff", "shot",
      "It would be thick, sticky lava creeping slowly through the forest. Dramatic, and dangerous up close, but nothing like the end of the world.",
      cap="A lava flow, not the apocalypse", imgs=["clip:lava@14*0.8", "clip:lava@20*0.8"]),
    S("payoff", "shot",
      "The danger that actually shows up is smaller and more sudden: hydrothermal explosions, when superheated water underground flashes into steam.",
      cap="Hydrothermal explosions", imgs=["clip:clepsydra@2"]),
    S("payoff", "shot",
      "On the twenty-third of July 2024, one tore open Biscuit Basin. It blasted steam, mud and rocks hundreds of feet into the air and sent tourists running. Nobody was seriously hurt, but it shattered the boardwalk.",
      cap="Biscuit Basin, July 2024", imgs=["yellowstone biscuit basin boardwalk damage", "yellowstone biscuit basin after explosion"]),
    S("payoff", "shot",
      "In 2018, a hot spring called Ear Spring erupted and spat out decades of trash that visitors had thrown in: about a hundred coins, cans, a cement block, and a baby's pacifier from the 1930s.",
      cap="2018 · out came a 1930s pacifier", imgs=["clip:basin@4"]),
    S("payoff", "shot",
      "Blasts like these are why you must stay on the boardwalks.",
      cap="Stay on the boardwalk", imgs=["clip:castlesteam@10*0.8"]),
    S("payoff", "shot",
      "Engineers at NASA's Jet Propulsion Laboratory once even sketched a plan to drill into Yellowstone and pump water through it, cooling the magma while making electricity. It would take thousands of years, and drilling carries its own risks. For now, it's a thought experiment.",
      cap="Cool the volcano? A thought experiment", imgs=["clip:prismatic3d@4*0.7"]),
    S("payoff", "statement",
      "So if Yellowstone erupted tomorrow, it would change the whole world. But it almost certainly won't. It isn't a ticking time bomb. It's a living, breathing volcano, and one of the best places on Earth to watch our planet's heat rise to the surface.",
      title="IT ISN'T A TIME BOMB", imgs=["yellowstone old faithful sunset", "clip:caldera3d@0*0.6"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What would really happen if Yellowstone's supervolcano erupted tomorrow? The first hour, the first week, the first year, and the question everyone asks: is Yellowstone overdue?

The ash map follows the 2014 US Geological Survey model (Mastin, Van Eaton & Lowenstern); the eruption sizes, dates and odds come from the USGS Yellowstone Volcano Observatory; the look inside the volcano comes from studies in Science (2022) and Nature (January and April 2025). The 3D fly-overs were rendered from USGS elevation data and aerial imagery. Footage and photos: the National Park Service, USGS, NOAA and NASA (public domain), and free-licensed footage credited below. Figures are rounded."""

TAGS = "#whatif #yellowstone #supervolcano #volcano #science #documentary #geology"

THUMB = {
    "img": "clip:caldera3d@3",
    "lines": [("WHAT IF YELLOWSTONE", "F4F7FB"), ("ERUPTED TOMORROW?", "FF7A3C")],
    "sub": "And is it really overdue?",
    "size": 118,
}
