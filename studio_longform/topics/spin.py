# -*- coding: utf-8 -*-
"""What If Lab: "What If Earth Stopped Spinning?" (long-form, ~8.5 min). Slot: Sun 21 Feb 2027.

Premise: right now Earth stops turning, but keeps orbiting the Sun. The ground stops; the air, the oceans and you
don't. Then: supersonic winds, a day that lasts a year, storms that can't spin, oceans that run to the poles, and why
it can't actually happen (Earth is slowing, but far too slowly).
Visuals: NASA public-domain footage (Earth from space, storms, oceans) and lf_spin.py drawings (viz=..., vopt={...}).

Fact notes (checked Dec 14 2026; rounded on screen):
- Ground speed from rotation: v = 2 pi R cos(lat) / 23.93 h: ~1,670 km/h at the equator (Esri: ~1,667 km/h),
  ~1,180 km/h at 45 degrees, 0 at the poles.
- Wind: strong hurricanes ~250-300 km/h; record gust 408 km/h (Barrow Island, Australia, Tropical Cyclone Olivia,
  10 Apr 1996, WMO); speed of sound at sea level ~1,225 km/h.
- With rotation stopped but the orbit kept, a solar day lasts a year (Esri, Fraczek 2010): about six months of
  daylight, six months of night.
- Coriolis effect: rotation makes large-scale winds curve, so storms spin; hurricanes almost never form within about
  5 degrees of the equator, where the effect vanishes.
- Shape: Earth's equatorial radius is ~21.4 km larger than its polar radius (about 1/3 of 1 percent); the oceans
  bulge about 8 km at the equator relative to a non-spinning Earth (Esri, Fraczek 2010). Without spin the water
  migrates to the poles: two polar oceans and one continent around the equator; on the Esri model the highest point
  of the equatorial land would be about 12 km above the new sea level (Colombian Andes).
- Weight: at the equator rotation makes you ~0.3 % lighter (w^2 R = 0.034 m/s^2 vs g = 9.78 m/s^2).
- Earth is slowing: tides lengthen the day by about 1.8 ms per century (Stephenson, Morrison & Hohenkerk 2016);
  ~400 days a year in the Devonian, ~400 million years ago (day ~21.9 h); ~18.7 h 1.4 billion years ago (Meyers &
  Malinverno, PNAS 2018). The Moon moves away ~3.8 cm a year (lunar laser ranging).
- Geostationary satellites orbit at ~35,786 km with a 24 h period; over a non-rotating Earth they would cross the sky.
"""

TITLE = "What If Earth Stopped Spinning?"
SLUG = "WhatIfLab_If_Earth_Stopped_Spinning"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Full Stop"),
    ("hour",    "The First Second"),
    ("week",    "The Wind"),
    ("year",    "A Day That Lasts a Year"),
    ("k1000",   "The Oceans Move"),
    ("million", "It's Already Slowing Down"),
    ("payoff",  "Why It Won't Stop"),
]

PAL = {
    "cold":    ("06070d", "73E0FF", "FFB347"),
    "hour":    ("07080f", "FFB347", "73E0FF"),
    "week":    ("060a12", "9FD8FF", "FF8A4C"),
    "year":    ("0a0807", "FFD36B", "9FD8FF"),
    "k1000":   ("050a14", "73E0FF", "7DE3A0"),
    "million": ("07060f", "B9A0FF", "FFD36B"),
    "payoff":  ("0a0807", "FFD36B", "73E0FF"),
}

CLIPS = {
    # NASA public domain: DSCOVR EPIC whole-Earth views (cropped past the corner logo), ISS views of Hurricane Helene,
    # a P-3 over the Atlantic, Operation IceBridge sea ice. clip:key@seconds
    # EPIC source has caption banners 6.4-15.0, 24-31.5, 37-53 s: earthA stops at 6.3 s
    "earthA": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=0.3, t=6.0, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "earthB": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=15.0, t=8.5, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "earthC": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=34.0, t=4.0, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "earthD": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=53.5, t=7.5, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
    "storm":  dict(url="http://images-assets.nasa.gov/video/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station~orig.mp4", credit="NASA Johnson Space Center, International Space Station (public domain)", ss=110.0, t=110.0),
    "limb":   dict(url="http://images-assets.nasa.gov/video/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station~orig.mp4", credit="NASA Johnson Space Center, International Space Station (public domain)", ss=0.0, t=58.0),
    "ocean":  dict(url="http://images-assets.nasa.gov/video/GSFC_20160913_ORACLES_m12372_broll06/GSFC_20160913_ORACLES_m12372_broll06~orig.mp4", credit="NASA Goddard, ORACLES campaign (public domain)", ss=5.0, t=34.0),
    "ice":    dict(url="http://images-assets.nasa.gov/video/GSFC_20140731_OIB_m11621_Across_the_Ross/GSFC_20140731_OIB_m11621_Across_the_Ross~orig.mov", credit="NASA Goddard, Operation IceBridge (public domain)", ss=70.0, t=14.0),
    "ice2":   dict(url="http://images-assets.nasa.gov/video/GSFC_20140731_OIB_m11621_Across_the_Ross/GSFC_20140731_OIB_m11621_Across_the_Ross~orig.mov", credit="NASA Goddard, Operation IceBridge (public domain)", ss=96.0, t=12.0),
}

NEXT = dict(when="Next Sunday", title="WHAT IF YOU DROVE INTO A FLOODED ROAD?",
            line="Next Sunday: what if you drove into a flooded road? How little water it takes to float a car, and how to get out.",
            card="Next Sunday: What If You Drove Into a Flooded Road?",
            imgs=["clip:limb@2*0.7"])
COMMENT = "Earth stops for one second, then starts again. Where on Earth would you want to be standing? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Right now, as you watch this, you are moving faster than a jet airliner. You can't feel it, because everything around you is moving with you.",
      title="YOU'RE MOVING RIGHT NOW", imgs=["clip:earthA@0*0.6"]),
    S("cold", "shot",
      "The ground, the air, the oceans, all of it is riding along on a planet that turns once a day.",
      imgs=["clip:limb@4"]),
    S("cold", "shot",
      "So what if, right now, the planet stopped? Not slowed down. Stopped. The ground stands still, and Earth keeps circling the Sun as usual.",
      viz="spinspeed"),
    S("cold", "statement",
      "The ground stops. You don't. Neither does the air. Neither does the ocean.",
      title="WHAT IF EARTH STOPPED SPINNING?", viz="flyeast"),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, how fast are you actually going? Earth is about forty thousand kilometres around at the equator, and it turns once a day.",
      viz="spinspeed"),
    S("hour", "shot",
      "That makes the ground at the equator move at about one thousand six hundred and seventy kilometres an hour. Further north or south, the circle you ride on gets smaller, so you go slower.",
      viz="spinspeed"),
    S("hour", "shot",
      "At forty-five degrees, about the latitude of Paris or Minneapolis, you're doing around eleven hundred and eighty. At the poles, you just turn on the spot.",
      viz="spinspeed"),
    S("hour", "shot",
      "Now stop the ground. Everything that isn't bolted down keeps going east at the speed it had. People, cars, trees, loose rocks, the water in every lake.",
      viz="flyeast"),
    S("hour", "shot",
      "It's the same thing that happens on a bus that brakes hard, except the bus was doing over a thousand kilometres an hour, and it stopped instantly.",
      viz="flyeast"),
    S("hour", "shot",
      "We've only been able to watch this spin directly since eighteen fifty-one. Léon Foucault hung a heavy pendulum from the dome of the Panthéon in Paris, and as the hours passed, the line of its swing slowly turned. The pendulum wasn't turning. The floor was.",
      imgs=["clip:earthC@0"]),
    S("hour", "statement",
      "The safest place on Earth in that first second would be standing right on the North or South Pole.",
      title="BEST SEAT: THE POLES", imgs=["clip:ice@0"]),

    # ==================== 2. THE WIND ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "But the ground isn't the only thing that was moving. The whole atmosphere was turning with it. And air isn't bolted to anything.",
      imgs=["clip:storm@0"]),
    S("week", "shot",
      "A strong hurricane has winds of about three hundred kilometres an hour. The fastest gust ever measured on Earth, during a cyclone in Australia in nineteen ninety-six, was four hundred and eight.",
      viz="windbar", vopt={"upto": 2}),
    S("week", "shot",
      "The wind on a stopped Earth, at the equator, would be about one thousand six hundred and seventy. That's faster than the speed of sound.",
      viz="windbar"),
    S("week", "shot",
      "A wall of air sweeping the whole planet, eastward, faster than sound. Buildings, forests and topsoil would be scoured away, and friction with the ground would heat the air as it slowed down.",
      imgs=["clip:storm@20"]),
    S("week", "shot",
      "The oceans would do the same. Water piling up against every coastline that faces east, in surges far bigger than any tsunami.",
      imgs=["clip:ocean@0"]),
    S("week", "statement",
      "In the first day, the wind and the water would do more damage than any disaster in human history.",
      title="THE WHOLE PLANET, ONE STORM", imgs=["clip:storm@40"]),

    # ==================== 3. A DAY THAT LASTS A YEAR ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Let's say the air finally calms down. What's life like on a planet that doesn't turn?",
      imgs=["clip:limb@10"]),
    S("year", "shot",
      "Earth still goes around the Sun, so the Sun still moves across your sky. But now it takes a whole year to do it. One day lasts a year.",
      viz="yearday"),
    S("year", "shot",
      "That means about six months of daylight, with the Sun crawling across the sky, and then six months of night.",
      viz="yearday"),
    S("year", "shot",
      "The day side would bake for months on end. The night side would get colder and colder, like the long polar winter, but everywhere.",
      imgs=["clip:ice2@0"]),
    S("year", "shot",
      "Life would be thrown off too. Flowers that open every morning, birds that sing at dawn, your own sleep: almost every living clock on Earth is set to a twenty-four hour day. Now the morning comes once a year.",
      imgs=["clip:limb@44"]),
    S("year", "shot",
      "And the weather would change completely. Today, Earth's spin bends every big wind into a curve. That's why storms spin.",
      viz="nocyclone"),
    S("year", "shot",
      "You can already see it. Hurricanes almost never form right on the equator, because that's where the bending effect drops to zero.",
      viz="nocyclone"),
    S("year", "shot",
      "On a stopped Earth, air would simply flow from the hot day side to the cold night side. No hurricanes. No typhoons. Just one huge, steady circulation.",
      viz="nocyclone", vopt={"off": True}),
    S("year", "statement",
      "No spin, no hurricanes. Every storm you've ever seen on a weather map is Earth's rotation, made visible.",
      title="STORMS SPIN BECAUSE EARTH SPINS", imgs=["clip:storm@60"]),

    # ==================== 4. THE OCEANS MOVE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Then comes the slowest change, and the strangest. Earth isn't actually a perfect ball. Spinning has flattened it a little.",
      viz="eqbulge"),
    S("k1000", "shot",
      "Its radius is about twenty-one kilometres bigger at the equator than at the poles, and the oceans bulge out there too, by about eight kilometres.",
      viz="eqbulge"),
    S("k1000", "shot",
      "Take the spin away and nothing holds that bulge of water in place. Slowly, the oceans would run downhill, towards the poles.",
      viz="eqbulge", vopt={"drain": True}),
    S("k1000", "shot",
      "Mapmakers at the company Esri actually worked this out. You'd end up with two great oceans, one over the north and one over the south.",
      viz="newmap"),
    S("k1000", "shot",
      "And in between, one enormous continent wrapped right around the middle of the planet. The Amazon, the Congo, Indonesia, all high and dry, joined into one ring of land.",
      viz="newmap"),
    S("k1000", "shot",
      "On that model, the highest ground, in the Andes, would stand about twelve kilometres above the new sea level, higher than Everest stands today.",
      imgs=["clip:earthB@0"]),
    S("k1000", "statement",
      "Earth's spin decides where its oceans are. Stop it, and the map of the world redraws itself.",
      title="A NEW MAP OF THE WORLD", viz="newmap"),

    # ==================== 5. IT'S ALREADY SLOWING DOWN ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Here's the part that sounds like science fiction but isn't. Earth really is slowing down, right now.",
      imgs=["clip:earthA@1*0.7"]),
    S("million", "shot",
      "The Moon pulls the oceans into tides, and the tides rub against the sea floor like a brake. Every century, the day gets about two thousandths of a second longer.",
      viz="daygrow"),
    S("million", "shot",
      "That adds up. Four hundred million years ago, when the first forests were growing, a year had about four hundred days, each one about twenty-two hours long.",
      viz="daygrow"),
    S("million", "shot",
      "Go back one point four billion years and a day lasted under nineteen hours. And the energy the Moon steals from Earth's spin pushes it further away, by about four centimetres every year.",
      viz="daygrow"),
    S("million", "shot",
      "If you like this kind of what-if, follow What If Lab. There's a new film like this every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", imgs=["clip:earthD@0"]),
    S("million", "statement",
      "Earth is stopping. Just not today. And not for a very, very long time.",
      title="IT'S ALREADY HAPPENING", imgs=["clip:ocean@14"]),

    # ==================== 6. WHY IT WON'T STOP ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So could Earth ever stop the way we imagined? No. A spinning planet keeps spinning unless something pushes back on it, and there's nothing out there that could stop it in a second.",
      imgs=["clip:earthB@2"]),
    S("payoff", "shot",
      "At the rate the tides work, Earth would need far longer than the Sun has left to slow to a stop. The Sun will swell into a red giant long before that.",
      imgs=["clip:limb@30"]),
    S("payoff", "shot",
      "And some things we never think about depend on that spin. Weather satellites hang over one spot because they circle once a day, exactly as fast as the ground turns. On a stopped Earth, they'd sweep across the sky.",
      viz="geosat"),
    S("payoff", "shot",
      "You'd even weigh a tiny bit more. Right now, at the equator, the spin makes you about a third of a percent lighter.",
      viz="spinspeed"),
    S("payoff", "shot",
      "So here's the whole story. In the first second, everything loose flies east. In the first day, winds faster than sound.",
      viz="spinrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "Then a day that lasts a year with no hurricanes, and finally, two polar oceans and one ring-shaped continent.",
      viz="spinrecap"),
    S("payoff", "statement",
      "You're riding a planet at over a thousand kilometres an hour. The best thing about it is that it never, ever stops.",
      title="ENJOY THE RIDE", imgs=["clip:earthD@0*0.6"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Right now you're moving faster than a jet airliner, and you can't feel it. What if Earth suddenly stopped spinning, but kept orbiting the Sun?

Inside: how fast the ground under you really moves (about 1,670 km/h at the equator), winds faster than the speed of sound, a day that lasts a whole year, why storms couldn't spin any more, oceans running to the poles to leave one continent wrapped around the equator, and the slow brake the Moon is already putting on our planet.

Sources: Esri (W. Fraczek, 2010, "Why the Earth would be a different place if it stopped spinning"); WMO record gust (Barrow Island, 1996); Stephenson, Morrison & Hohenkerk 2016; Meyers & Malinverno, PNAS 2018. Figures are rounded. Footage: NASA (public domain)."""

TAGS = "#whatif #earth #science #physics #whatiflab"

THUMB = {
    "img": "clip:earthA@2",
    "lines": [("WHAT IF EARTH", "F4F7FB"), ("STOPPED SPINNING?", "FFB347")],
    "sub": "You'd keep going east at 1,670 km/h.",
    "size": 112,
}
