# -*- coding: utf-8 -*-
"""What If Lab: "What If Earth Had Rings Like Saturn?" (long-form, ~13 min).

Premise: tonight Earth gets a ring with Saturn's proportions, scaled to Earth, made of rock and dust
(an icy ring this close to the Sun would sublimate away, the way comets grow tails).

Built by build.py with LF_TOPIC=rings. Visuals: NASA footage/photos (public domain), free-licensed photos,
and lf_rings.py drawings with real geometry (viz=..., options in vopt={...}).

Fact notes (the figures the narration relies on):
- Saturn's main rings (C inner edge 74,658 km = 1.24 R_S; A outer edge 136,775 km = 2.27 R_S); the ring
  system spans ~280,000 km; main rings typically ~10 m thick (NASA); mostly water ice; particles from dust
  to house-sized. Scaled to Earth (R = 6,371 km): 7,900-14,460 km from the centre = ~1,500-8,100 km up.
- Visibility on the meridian: a ring point at radius r is above the horizon at latitude phi if
  r cos(phi) > R. Outer edge (2.27 R) never rises above ~64 deg latitude (so never above the Arctic Circle);
  inner edge (1.24 R) is hidden beyond ~36 deg. Outer-edge altitude: ~40 deg at Cairo (30 N),
  ~26 deg at New York (40.7 N), ~13 deg at London (51.5 N). From ~20 N the band spans ~21-56 deg altitude
  (~35 deg wide, ~70 full Moons). On the equator the observer is in the ring plane: edge-on line overhead.
- Earth's shadow: ring points on the anti-sun side within one Earth radius of the shadow axis are dark; at
  midnight the part of the arch on the meridian is eclipsed; the gap moves across the arch through the night.
- Ring shadow on the ground: tracing sunlight past the ring at the December solstice (noon) gives a band
  from ~6 deg N to ~41 deg N (winter hemisphere); mirror image in June. At the equinoxes the Sun is in the
  ring plane: shadow shrinks to the equator, ring lit edge-on and dim (as Cassini saw at Saturn, Aug 2009).
- Fawcett & Boslough, JGR 107 (2002), Sandia: an equatorial debris ring shades the tropics/subtropics,
  reflects sunlight to space, changes temperatures, circulation and precipitation.
- Roche limit (fluid body): d ~ 2.44 R (rho_planet/rho_body)^(1/3); ~3 R_E for rock. Moon at ~384,400 km.
- Low Earth orbit (ISS ~400 km, nearly all LEO < ~1,400 km) passes under a ring starting ~1,500 km up;
  GPS at ~20,200 km and geostationary at ~35,786 km are outside it.
- Tomkins, Martin & Cawood, Earth Planet. Sci. Lett. (Sept 2024), Monash: 21 Ordovician craters
  (~466 Ma), all within 30 deg of the paleo-equator although >70% of the exposed crust that could preserve
  them lay outside that band; hypothesis: an asteroid broke up inside the Roche limit into a ring that
  rained down over millions of years; it may have contributed to the Hirnantian icehouse.
- Giant impact (~4.5 Ga): a Mars-sized body hit the proto-Earth; a debris disc formed the Moon.
- Saturn ring rain (O'Donoghue et al. 2018/2019, NASA): enough to fill an Olympic pool in ~half an hour;
  rings could be gone in ~300 million years. Saturn's rings were edge-on to Earth on 23 March 2025.
- Phobos spirals inward (~1.8 cm/yr) and will be torn into a ring in ~30-50 Myr (Black & Mittal 2015).
"""

TITLE = "What If Earth Had Rings Like Saturn?"
SLUG = "WhatIfLab_If_Earth_Had_Rings"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tonight"),
    ("hour",    "A Ring for Earth"),
    ("week",    "Your New Sky"),
    ("year",    "Seasons in the Shadow"),
    ("k1000",   "Life Under the Ring"),
    ("million", "Earth Had Rings Before"),
    ("payoff",  "Will We Ever Get One?"),
]

PAL = {   # (deep bg tint, accent, accent2): night indigo, ring silver-gold, dusk coral
    "cold":    ("070b1c", "F2D27A", "8FD3FF"),
    "hour":    ("080c20", "E8D9B0", "7FB8FF"),
    "week":    ("0e0a1e", "FFB86B", "F2D27A"),
    "year":    ("0a1020", "9FD8FF", "F2D27A"),
    "k1000":   ("0b0b1a", "8FE3D6", "F2D27A"),
    "million": ("140c0a", "FF9A6B", "F2C14E"),
    "payoff":  ("070b1c", "F2D27A", "8FD3FF"),
}

ISS = "https://images-assets.nasa.gov/video/"
SVS = "http://svs.gsfc.nasa.gov/vis/"
CLIPS = {
    "ringrain":   dict(url=ISS + "GSFC_20181217_Saturn_m12672_Rings/GSFC_20181217_Saturn_m12672_Rings~large.mp4",
                       credit='"Saturn\'s Rings Are Disappearing", NASA Goddard Space Flight Center (public domain)'),
    "earth_spin": dict(url=SVS + "a000000/a005500/a005570/Earth_wAtmos_spin_02_1080p60.mp4",
                       credit='"Spinning Earth with clouds, atmosphere, and night lights", NASA Scientific Visualization Studio (public domain)'),
    "iss_beryl":  dict(url="http://images-assets.nasa.gov/video/jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701/"
                       "jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701~large.mp4",
                       ss=20, t=240, credit="Hurricane Beryl from the International Space Station, NASA (public domain)"),
}

CAIRO_DUSK = dict(lat=30.0, tod=18.9, decl=15.0)


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, Earth gets a ring. A vast band of rock and dust, just like Saturn's, wrapped around the equator. Step outside at sunset, and it arches right across the sky.",
      title="EARTH GETS A RING", viz="ringsky", vopt=dict(CAIRO_DUSK, fade_in=2.5)),
    S("cold", "shot",
      "From some cities it would tower over everything. From others it would hang low on the horizon. And from a few places on Earth, you would never see it at all.",
      cap="Same ring · a different sky everywhere", viz="ringsky", vopt=dict(lat=15.0, tod=19.2, decl=15.0)),
    S("cold", "shot",
      "It would change our seasons, our nights, and the way we fly into space. And here's the strangest part: scientists think Earth may really have had a ring, four hundred and sixty-six million years ago.",
      cap="466 million years ago", imgs=["trilobite fossil", "clip:ringrain@31"]),
    S("cold", "shot",
      "So let's build one, and see what it does to our world.",
      cap="Let's build one", viz="ringearth", vopt=dict(grow=True)),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. A RING FOR EARTH ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the most famous rings in the solar system. From one side to the other, Saturn's rings would stretch most of the way from Earth to the Moon.",
      cap="Saturn's rings · NASA", imgs=["clip:ringrain@12", "saturn cassini rings"], src="nasa"),
    S("hour", "shot",
      "Yet they are astonishingly thin. Most of the main rings are only about ten metres thick, the height of a three-storey building.",
      cap="Most of the rings: about 10 m thick", imgs=["clip:ringrain@84*0.75"]),   # ring turns edge-on (credits start ~92 s)
    S("hour", "shot",
      "And up close, they're not solid at all. They're billions of separate pieces, from specks of dust to chunks the size of a house, all orbiting together like a swarm.",
      cap="Billions of orbiting pieces", imgs=["clip:ringrain@31*0.8"]),
    S("hour", "shot",
      "Now, let's give Earth a ring with exactly Saturn's proportions.",
      cap="Saturn's ring, Earth-sized", viz="ringearth"),
    S("hour", "shot",
      "Scaled to our planet, it would begin about fifteen hundred kilometres above the ground and reach out to about eight thousand. A band more than six thousand kilometres wide, circling the equator.",
      cap="From 1,500 km to 8,000 km up", viz="ringearth"),
    S("hour", "shot",
      "There's one change we have to make. Saturn's rings are mostly ice. But this close to the Sun, ice doesn't last. Sunlight turns it straight into vapour, the same way a comet grows its tail. So Earth's ring would be rock and dust, the same grey as the Moon.",
      cap="Rock, not ice: ice boils off near the Sun", imgs=["comet neowise tail"], src="nasa"),
    S("hour", "shot",
      "And it would have to sit close. Near a planet, gravity pulls harder on the near side of a moon than on its far side. Come too close, inside a line called the Roche limit, and that stretching tears the moon apart.",
      cap="The Roche limit", viz="roche"),
    S("hour", "shot",
      "That's why rings live close to their planets, and moons live farther out. Our Moon, almost four hundred thousand kilometres away, is perfectly safe. And a ring this close could never clump back together into a moon.",
      cap="The Moon: far outside the limit", imgs=["full moon"], src="nasa"),

    # ==================== 2. YOUR NEW SKY ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So what would you actually see? That depends entirely on where you live. Picture Cairo, thirty degrees north of the equator. At sunset, a colossal silver arch rises out of the eastern horizon, climbs almost halfway up the southern sky, and sinks again in the west.",
      cap="From Cairo · 30° N", viz="ringsky", vopt=dict(CAIRO_DUSK, tod_rate=0.02)),
    S("week", "shot",
      "From New York, the arch sits lower, about a quarter of the way up the sky, and its inner edge stays hidden below the horizon.",
      cap="From New York · 41° N", viz="ringsky", vopt=dict(lat=40.7, tod=19.3, decl=15.0)),
    S("week", "shot",
      "From London, it's a low band that never climbs more than about thirteen degrees. And beyond the Arctic Circle, it would never rise at all.",
      cap="From London · 51° N", viz="ringsky", vopt=dict(lat=51.5, tod=20.4, decl=15.0)),
    S("week", "shot",
      "The most spectacular view would be in the tropics, in cities like Mumbai, Bangkok or Mexico City. There, the ring would be a glowing bridge from horizon to horizon, as wide as seventy full Moons laid side by side.",
      cap="From the tropics · 20° N", viz="ringsky", vopt=dict(lat=19.5, tod=19.1, decl=15.0)),
    S("week", "shot",
      "But the strangest view of all is right on the equator. There, you'd be standing exactly in the plane of the ring. So you'd see it perfectly edge-on: a razor-thin line straight overhead, running from east to west.",
      cap="On the equator: edge-on", viz="ringsky", vopt=dict(lat=0.3, tod=19.6, decl=15.0, proj="rect", hfov=95.0, pitch=80.0)),
    S("week", "shot",
      "At night, it would do something eerie. The part of the ring behind the planet falls into Earth's own shadow. So all night long, a dark gap would creep along the arch, like the hand of a giant clock.",
      cap="Earth's shadow on the ring", viz="ringsky", vopt=dict(lat=30.0, tod=21.0, tod_rate=0.12, decl=15.0)),
    S("week", "shot",
      "Away from that shadow, the ring would shine in full sunlight. At dusk and dawn it would light up the landscape far more brightly than a full Moon. Great for a midnight walk. Terrible for astronomers.",
      cap="Brighter than a full Moon", imgs=["observatory dome night sky stars"]),
    S("week", "shot",
      "It would even work as a compass. The ring always stands over the equator, so its highest point would always show you the way to it. And its height would tell you how far north or south you are, just as sailors once used the Pole Star.",
      cap="A compass in the sky", imgs=["sextant navigation at sea"]),

    # ==================== 3. SEASONS IN THE SHADOW ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "The ring would do more than decorate the sky. It would cast a shadow. Earth is tilted, so for half the year the Sun shines on the ring from the north, and for the other half from the south. Either way, the ring's shadow lands on the half of the planet that's in winter.",
      cap="The ring's shadow falls on winter", viz="ringshadow"),
    S("year", "shot",
      "In December, that shadow would stretch across the northern hemisphere, from just north of the equator up to the latitude of Madrid and New York.",
      cap="December: about 6° N to 41° N", viz="ringshadow"),
    S("year", "shot",
      "Cairo, Delhi, Miami and Hong Kong would spend their winters partly in the shade, with the Sun sliding behind the ring for part of each day. Then in June, the shadow would swing south, over Brazil, southern Africa and Australia.",
      cap="Winter under the ring", imgs=["city skyline winter haze sun"]),
    S("year", "shot",
      "Climate scientists at Sandia National Laboratories modelled exactly this kind of ring. Its shadow reflected tropical sunlight back into space before it reached the ground. The tropics cooled, and winds and rainfall shifted around the world.",
      cap="Climate model · Sandia, 2002", imgs=["clip:iss_beryl@60"]),
    S("year", "shot",
      "And twice a year, at the equinoxes, the Sun would line up exactly with the ring. Its shadow would shrink to a thin line on the equator, and the ring itself, lit only edge-on, would fade to a ghost.",
      cap="Equinox: the ring fades", viz="ringsky", vopt=dict(lat=30.0, tod=19.1, decl=0.5)),
    S("year", "shot",
      "We know this happens because we've seen it. When Saturn reached its equinox in 2009, NASA's Cassini spacecraft watched its rings go dark.",
      cap="Saturn at equinox · Cassini, 2009", imgs=["saturn equinox cassini"], src="nasa"),

    # ==================== 4. LIFE UNDER THE RING ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Every culture in history would have grown up under the ring. It would be in our oldest myths, our calendars, our flags. The equator wouldn't be an invisible line on a map. You could look up and see it.",
      cap="The equator, written in the sky", imgs=["ancient stone monument sunset"]),
    S("k1000", "shot",
      "Space travel would get trickier, but not impossible. The space station, and almost everything else in low orbit, flies below fifteen hundred kilometres. They would all pass safely underneath.",
      cap="Low orbit: under the ring", viz="ringearth", vopt=dict(orbits=True)),
    S("k1000", "shot",
      "Satellites far out, like GPS at twenty thousand kilometres, would be safe as well. But every rocket heading for them would need a carefully planned path that never crosses the ring.",
      cap="GPS: 20,000 km · outside the ring", viz="ringearth", vopt=dict(orbits=True)),
    S("k1000", "shot",
      "Because anything that did fly into it would be shredded. At orbital speeds, even a pebble hits with the force of an explosion.",
      cap="Orbital speed: even a pebble is a bomb", imgs=["space shuttle window impact damage"], src="nasa"),
    S("k1000", "shot",
      "The ring would also slowly rain down on us. Tiny grains would drift into the atmosphere and burn up, so the skies near the equator would flicker with shooting stars, night after night.",
      cap="Shooting stars over the equator", imgs=["meteor shower night sky"]),
    S("k1000", "shot",
      "And now and then, bigger chunks would make it to the ground. Over millions of years, impact craters would pile up in a belt around the middle of the planet.",
      cap="A belt of craters", imgs=["meteor crater arizona aerial"]),

    # ==================== 5. EARTH HAD RINGS BEFORE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "And that is exactly what geologists found. In 2024, a team at Monash University in Australia studied twenty-one impact craters, all from around four hundred and sixty-six million years ago.",
      cap="21 craters · about 466 million years old", imgs=["impact crater aerial view"]),
    S("million", "shot",
      "Back then, the continents sat in very different places. And when the team placed each crater where it was at the time, every single one lay within thirty degrees of the equator, even though most of the land that could have kept a crater lay farther away.",
      cap="All 21 within 30° of the equator", viz="craterbelt"),
    S("million", "shot",
      "Their explanation: a large asteroid strayed inside Earth's Roche limit, was torn apart, and became a ring. Over millions of years, its debris rained down along the equator.",
      cap="An asteroid torn into a ring", viz="roche"),
    S("million", "shot",
      "The timing is intriguing. Not long afterwards came the Hirnantian ice age, one of the coldest spells of the last five hundred million years. The team suggests a ring's shadow may have helped cool the planet. It's still a hypothesis, but a remarkable one.",
      cap="The Hirnantian ice age · a hypothesis", imgs=["glacier ice sheet aerial"]),
    S("million", "shot",
      "Life then was mostly in the sea. Trilobites crawled across the sea floor, under a sky that may have held a ring.",
      cap="Ordovician seas", imgs=["trilobite fossil"]),
    S("million", "shot",
      "And there was an even older ring. About four and a half billion years ago, a world the size of Mars smashed into the young Earth. The debris formed a glowing disc around our planet, and much of it gathered together into the Moon.",
      cap="The giant impact · 4.5 billion years ago", imgs=["planetary collision artist concept"], src="nasa"),
    S("million", "statement",
      "So the Moon you see tonight was born from a ring of debris. Earth has worn rings before.",
      title="EARTH HAS WORN RINGS BEFORE", imgs=["full moon"], src="nasa"),

    # ==================== 6. WILL WE EVER GET ONE? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Rings don't last forever. Saturn is losing its rings right now. Icy particles spiral down into the planet as ring rain, enough to fill an Olympic swimming pool every half an hour.",
      cap="Saturn's ring rain", imgs=["clip:ringrain@42"]),
    S("payoff", "shot",
      "At that rate, they could be gone in about three hundred million years. We just happen to live at a time when Saturn wears them.",
      cap="Gone in about 300 million years", imgs=["clip:ringrain@2"]),
    S("payoff", "shot",
      "They even play hide and seek. In March 2025, Saturn's rings turned exactly edge-on to Earth, and through a telescope they all but disappeared.",
      cap="March 2025: edge-on to Earth", imgs=["saturn rings edge on"], src="nasa"),
    S("payoff", "shot",
      "Meanwhile, Mars is getting a ring of its own. Its moon Phobos creeps a little closer every year. In thirty to fifty million years, the pull of Mars will tear it apart, and spread it into a ring.",
      cap="Phobos · a ring in 30 to 50 million years", imgs=["phobos mars moon"], src="nasa"),
    S("payoff", "shot",
      "And Earth? All it takes is a big enough asteroid straying inside the Roche limit. It has happened before. One day, it could happen again.",
      cap="It could happen again", imgs=["asteroid bennu osiris-rex"], src="nasa"),
    S("payoff", "statement",
      "So tonight, look up at the empty sky above the equator, and picture it there: a silver bridge from horizon to horizon. Earth may have worn one before. And someday, it might again.",
      title="IT MIGHT HAPPEN AGAIN", viz="ringsky", vopt=dict(CAIRO_DUSK, tod=19.0)),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Tonight, Earth gets a ring with Saturn's proportions. What would you see from your city, what would it do to our seasons and to space travel, and did Earth really have a ring 466 million years ago?

Every sky view in this film is computed from real geometry for the city's latitude, including Earth's shadow on the ring and the ring's own shadow on the winter hemisphere. The ring is rock and dust (an icy ring would boil away this close to the Sun) and has Saturn's proportions scaled to Earth: about 1,500 to 8,000 km above the ground.

Sources include NASA (Cassini, ring rain), the 2024 Monash University study of Ordovician craters (Tomkins, Martin & Cawood) and the 2002 Sandia climate study of an equatorial ring (Fawcett & Boslough). Footage and photos: NASA (public domain) and free-licensed images. Figures are rounded."""

TAGS = "#whatif #saturn #space #science #documentary #earth #rings"

THUMB = {
    "viz": ("ringsky", dict(CAIRO_DUSK)),
    "img": "clip:ringrain@12",
    "lines": [("EARTH WITH", "F4F7FB"), ("SATURN'S RINGS", "F2D27A")],
    "sub": "What would you see from your city?",
    "size": 120,
}
