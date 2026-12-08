# -*- coding: utf-8 -*-
"""What If Lab: "What If the Moon Left Tonight?" (long-form, ~9 min). Slot: Sun 31 Jan 2027.

Premise: at midnight the Moon is simply gone (no explosion, no debris). We follow what changes on Earth, from the
first night to hundreds of millions of years later, then the twist: the real Moon really is leaving, 3.8 cm a year.
Visuals: real moving footage (NASA public domain, Wikimedia Commons PD / CC BY), two pinned photos (Apollo 11, the
Smithsonian's Apollo laser reflector) and lf_moon.py drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 2026; rounded on screen and in the narration):
- NASA Moon facts: mean distance 384,400 km; the Moon formed about 4.5 billion years ago.
- Brightness: full Moon about magnitude -12.7, Venus at its brightest about -4.9 -> over 1,000 times brighter.
- Dung beetles: Dacke, Nilsson, Scholtz, Byrne & Warrant, "Insect orientation to polarized moonlight", Nature 424, 33
  (2003): Scarabaeus zambesianus rolls its ball away in a straight line on moonlit nights; on moonless nights it
  cannot hold a course.
- Barycentre: ~4,670 km from Earth's centre, ~1,700 km below the surface (NASA / standard values).
- Tides: the Sun's tide-raising force is about 46 % of the Moon's (NOAA Tides & Currents). Spring tides at new and
  full Moon, neap tides at the quarters. Sun-only tide ~0.46 vs today's spring 1.46 -> about a third (AIP).
  The lunar day is about 24 h 50 min, so high tide comes ~50 min later each day; the main solar tide has a period of
  exactly 12 h, so with the Sun alone high tide would come at the same clock time each day.
  Mont-Saint-Michel bay: tidal range of more than 10 m (up to ~14 m).
- Eclipses: the Sun's diameter is ~400 times the Moon's and its distance ~390 times. Helium: found in the solar
  spectrum during the 18 Aug 1868 eclipse (Janssen); named by Lockyer and Frankland from Greek helios.
  1919: Dyson, Eddington & Davidson's eclipse plates showed starlight bent by the Sun as general relativity predicted.
  NASA: the last total solar eclipse will happen in about 650 million years.
- Tilt: today 22.1 to 24.5 deg over ~41,000 years. Laskar, Joutel & Robutel, Nature 361, 615 (1993): without the Moon
  the obliquity could vary chaotically from 0 to ~85 deg. Lissauer, Barnes & Chambers, Icarus 217, 77 (2012): a
  moonless Earth's obliquity varies more slowly, by tens of degrees over hundreds of millions of years. The Moon's
  torque on Earth's equatorial bulge makes the axis precess fast (~26,000 yr), away from resonances with planetary
  forcing; that is what keeps the tilt steady. Mars (no large moon): tilt varies far more (Laskar et al. 2004).
- Day length: ~21.9 h 620 million years ago (Williams, Rev. Geophys. 2000, tidal rhythmites); 372 days a year,
  ~23.5 h days, 70 million years ago (de Winter et al., Paleoceanography & Paleoclimatology 2020, rudist shell).
  The day lengthens by about 1.8 ms per century today (Stephenson et al. 2016) -> "almost two thousandths of a second".
- Recession: 3.8 cm per year from lunar laser ranging (NASA), "about as fast as fingernails grow". Apollo 11's
  reflector has 100 corner cubes. APOLLO (Apache Point): ~3e17 photons per pulse, ~1 detected back, ~2.5 s round
  trip, millimetre precision. 1969-2027 at 3.8 cm/yr -> ~2.2 m.
- Sun becomes a red giant in about 5 billion years; the recession slows as the Moon moves out.
"""

TITLE = "What If the Moon Left Tonight?"
SLUG = "WhatIfLab_If_the_Moon_Left_Tonight"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Midnight"),
    ("hour",    "The First Night"),
    ("week",    "The Tides"),
    ("year",    "No More Eclipses"),
    ("k1000",   "The Wobble"),
    ("million", "The Long Days"),
    ("payoff",  "It Really Is Leaving"),
]

PAL = {   # (deep bg tint, accent, accent2): night blue, moon silver, sun gold, ocean cyan
    "cold":    ("05070f", "D8DEE9", "FFC24B"),
    "hour":    ("04060d", "B9C6FF", "FFD36B"),
    "week":    ("041018", "5FD8FF", "FFC24B"),
    "year":    ("0a0705", "FFC24B", "FF8A4C"),
    "k1000":   ("060a10", "6FE3C8", "FFC24B"),
    "million": ("0a0912", "B9A0FF", "5FD8FF"),
    "payoff":  ("05080f", "FFD36B", "5FD8FF"),
}

NASAV = "https://images-assets.nasa.gov/video/"
LRO = "GSFC_20080611_LRO_m10257_Return_short"
ECL = "GSFC_20170822_Total_m12690_Eclipse"
EPIC = "GSFC_20180927_EPIC_m13056_Products"
SDO = "GSFC_20160212_SDO_m12144_Year6"
ECROP = "iw*0.80:ih*0.80:iw*0.10:ih*0.10"     # EPIC clips: keeps the NASA logo bug (top right) out of frame


def nasa(i, kind="~large", **kw):
    return dict(url=NASAV + i + "/" + i + kind + ".mp4", credit="NASA (public domain)", **kw)


CLIPS = {
    # NASA (public domain). Windows checked frame by frame: no captions, titles or logos inside them.
    "lromoon":  nasa(LRO, "~orig", ss=4.6, t=7.0),             # the full Moon rising out of black
    "apollo":   nasa(LRO, "~orig", ss=21.6, t=12.0),           # Apollo 17 panorama, mountains, lunar module
    "epicecl":  nasa(ECL, ss=13.0, t=1.6, crop=ECROP),         # Moon's shadow on Earth from DSCOVR, 21 Aug 2017
    "epicecl2": nasa(ECL, ss=20.0, t=4.0, crop=ECROP),
    "epic":     nasa(EPIC, ss=15.0, t=8.5, crop=ECROP),        # the sunlit Earth from a million miles
    "sun":      nasa(SDO, ss=40, t=60),                        # SDO, 171 angstrom (label appears only after 3 min)
    # Wikimedia Commons (public domain / CC BY)
    "jtree":      dict(file="File:Moon rising over Joshua Trees (29952161293).webm"),
    "moonclouds": dict(file="File:Arising Moon and clouds.webm"),
    "grandview":  dict(file="File:Grand View Point - sunset to moonrise.webm"),
    "lasilla":    dict(file="File:La Silla Timelapse General view.ogv"),
    "orbit":      dict(file="File:Five Minutes in Orbit (154728).webm"),
    "artemis":    dict(file="File:Artemis II Full Moon and Sunrise at LC 39B - Timelapse (KSC-20260201-MH-JBS01-0001-Artemis II Full Moon Sunrise Timelapse-M18703).webm"),
    "lunarecl":   dict(file="File:Lunar eclipse - November 2021, Arizona.webm"),
    "awaroa":     dict(file="File:Awaroa Inlet - timelapse.webm", crop="iw*0.75:ih*0.75:iw*0.125:ih*0.125"),   # pillarboxed
    "msm":        dict(file="File:Tides in the Mont-Saint-Michel Bay, France (49983232718).webm", crop="iw:ih*0.5625:0:ih*0.22"),
    "marsh":      dict(file="File:Salt Marsh Tidal Creek Timelapse.webm"),
    "heron":      dict(file="File:Great blue heron at Yaquina Head (33033269288).webm"),
    "murre":      dict(file="File:Common murre colony at Yaquina Head (33132424368).webm"),
    "seasons":    dict(file="File:Year-Long Timelapse of Earth Throughout the Seasons (CIRA 2024-12-20 - 19 static-terminator).webm",
                       crop="iw*0.80:ih*0.80:iw*0.10:ih*0.10"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", title="SEE YOU NEXT SUNDAY",
            line="Next Sunday: another what if that sounds impossible, until you work it out.",
            card="A new what if every Sunday")
COMMENT = 'What would you miss most if the Moon left: the tides, eclipses, or moonlit nights? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, at the stroke of midnight, the Moon leaves. No explosion, no rain of rocks. It's simply gone.",
      title="TONIGHT, THE MOON IS GONE", imgs=["clip:lromoon@0"]),
    S("cold", "shot",
      "For four and a half billion years, it has hung over every ocean, every forest, and every person who ever looked up.",
      imgs=["clip:jtree@0*0.8"]),
    S("cold", "shot",
      "You might think losing it would just mean darker nights. But the Moon quietly holds a lot of our world together: the tides, the length of our days, even the tilt of the whole planet.",
      imgs=["clip:moonclouds@0"]),
    S("cold", "shot",
      "This is what would happen, from the first night to hundreds of millions of years later. And at the end, the twist: the real Moon is leaving, right now.",
      imgs=["clip:orbit@0"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST NIGHT ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "At first, almost nothing changes. Gravity still holds you down. The Sun still rises and sets. But once night falls, you'd notice how dark it is.",
      imgs=["clip:grandview@20"]),
    S("hour", "shot",
      "A full Moon is the brightest light of the night, more than a thousand times brighter than Venus. Without it, every night would be as dark as the darkest night of the month. Away from city lights, the Milky Way would take over the sky.",
      viz="nightsky"),
    S("hour", "shot",
      "Astronomers would be thrilled. Today, the faintest galaxies are studied on the darker nights of each month. Now every night would be a dark night.",
      cap="La Silla Observatory, Chile", imgs=["clip:lasilla@6"]),
    S("hour", "shot",
      "Some animals would be lost. One African dung beetle rolls its ball of dung away in a straight line by steering with the Moon's light. On nights without a Moon, scientists found, its path wanders all over the place.",
      viz="beetle"),
    S("hour", "shot",
      "And people would lose their oldest clock. The word month comes from the Moon, and calendars followed by billions of people, like the Islamic, Hebrew and Chinese calendars, are set by its phases.",
      imgs=["clip:moonclouds@8"]),
    S("hour", "shot",
      "Even the Earth itself would feel it. The Earth and the Moon both circle a shared balance point, about seventeen hundred kilometres under your feet. Every month, the whole planet wobbles around it.",
      viz="bary"),
    S("hour", "shot",
      "Without the Moon, that wobble stops, and the Earth follows its own smooth path around the Sun.",
      viz="bary", vopt={"gone": True}),

    # ==================== 2. THE TIDES ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "By morning, the biggest change would be on the coasts.",
      cap="Awaroa Inlet, New Zealand", imgs=["clip:awaroa@0"]),
    S("week", "shot",
      "The Moon's gravity pulls a little harder on the side of the Earth facing it, and a little less on the far side. That stretches the oceans into two bulges, one toward the Moon and one away from it. As the Earth spins through them, the sea rises and falls twice a day.",
      viz="bulge", vopt={"mode": "moon"}),
    S("week", "shot",
      "The Sun raises tides too, but less than half as strongly. With the Moon gone, the Sun would be the only one left pulling on the oceans.",
      viz="bulge", vopt={"mode": "sun"}),
    S("week", "shot",
      "Today the two work as a team. When the Sun and Moon line up, at new and full moon, we get extra high spring tides. When they pull at right angles, we get weak neap tides.",
      viz="tides", vopt={"mode": "today"}),
    S("week", "shot",
      "With only the Sun, there would be no spring tides and no neap tides. Just one small, steady tide, about a third as high as today's biggest ones.",
      viz="tides", vopt={"mode": "nomoon"}),
    S("week", "shot",
      "And it would keep perfect time. Today, high tide comes about fifty minutes later every day, because it follows the Moon. With only the Sun, high tide would come at the same time, every single day.",
      viz="tideclock"),
    S("week", "shot",
      "In places like Mont-Saint-Michel in France, where the sea can rise and fall by more than ten metres, the change would be dramatic.",
      cap="Mont-Saint-Michel, France", imgs=["clip:msm@0"]),
    S("week", "shot",
      "Tidal flats and salt marshes, flooded and drained twice a day, would shrink. The crabs, worms and shellfish that live there, and the birds that feed on them, would have far less shore to share.",
      imgs=["clip:marsh@0", "clip:heron@2"]),
    S("week", "shot",
      "Some of that life would adapt to the weaker tides. Some of it would not.",
      imgs=["clip:murre@0"]),

    # ==================== 3. NO MORE ECLIPSES ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Then there's something we would lose for good: total solar eclipses.",
      cap="The Moon's shadow on Earth, 21 August 2017", imgs=["clip:epicecl@0*0.35"]),
    S("year", "shot",
      "They only happen because of an amazing coincidence. The Sun is about four hundred times wider than the Moon, but it's also about four hundred times farther away. So from Earth, the two look almost exactly the same size.",
      viz="coinc"),
    S("year", "shot",
      "When the Moon slides perfectly in front of the Sun, day turns to night for a few minutes, and the Sun's faint outer atmosphere, the corona, glows around the black disk.",
      viz="eclipse", vopt={"mode": "total"}),
    S("year", "shot",
      "Eclipses have changed science. In 1868, astronomers watching an eclipse spotted a strange yellow line in the Sun's light. It came from an element no one had ever found on Earth. It was named helium, after the Greek word for the Sun.",
      imgs=["clip:sun@0"]),
    S("year", "shot",
      "And in 1919, photographs taken during an eclipse showed starlight bending around the Sun, just as Einstein had predicted. It made him world famous.",
      imgs=["clip:sun@30"]),
    S("year", "shot",
      "Lunar eclipses would be gone too. No more red Moon, because there would be no Moon to turn red.",
      cap="Lunar eclipse, November 2021", imgs=["clip:lunarecl@60"]),
    S("year", "statement",
      "The sky would never go dark in the middle of the day again.",
      title="NO MORE ECLIPSES", imgs=["clip:epicecl2@0*0.5"]),

    # ==================== 4. THE WOBBLE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Those are the changes you would see in the first days. The deeper ones take thousands of years.",
      imgs=["clip:epic@0"]),
    S("k1000", "shot",
      "The Earth spins on a tilted axis, about twenty-three and a half degrees. That tilt gives us our seasons. And today it barely moves: it nods between about twenty-two and twenty-four and a half degrees, once every forty-one thousand years.",
      viz="tilt", vopt={"mode": "now"}),
    S("k1000", "shot",
      "That steady tilt is why the seasons come back the same way, year after year.",
      cap="A year of sunlight on Earth, from space", imgs=["clip:seasons@0*0.5"]),
    S("k1000", "shot",
      "The Moon is a big part of the reason it's so steady. Its pull on the Earth's bulging middle makes our axis turn like a spinning top, fast enough that the small tugs from the other planets never build up.",
      imgs=["clip:lromoon@2"]),
    S("k1000", "shot",
      "Without the Moon, those tugs could add up. In the first computer models, in 1993, a moonless Earth's tilt swung wildly, anywhere from zero to eighty-five degrees.",
      viz="tilt", vopt={"mode": "chaos"}),
    S("k1000", "shot",
      "Newer, more detailed models are calmer. The tilt would drift more slowly, but over hundreds of millions of years it could still wander by tens of degrees. Today it moves by about two.",
      viz="tilt", vopt={"mode": "wander"}),
    S("k1000", "shot",
      "A big tilt means extreme seasons: months of nonstop sunlight, then months of darkness, over much of the planet. A tiny tilt means hardly any seasons at all. Either way, climates would shift, and life would have to keep up.",
      imgs=["clip:artemis@25"]),
    S("k1000", "shot",
      "Mars has no big moon, and its tilt swings far more than ours. Many scientists think that's one reason its climate has changed so much over time.",
      cap="Mars, seen by NASA's Curiosity rover", imgs=["antarctica mars surface"]),

    # ==================== 5. THE LONG DAYS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Over millions of years, losing the Moon would change something even more basic: the length of a day.",
      imgs=["clip:artemis@0"]),
    S("million", "shot",
      "Here's why. The Earth spins much faster than the Moon goes around it, so the spin drags the tidal bulge a little ahead of the Moon. The Moon pulls back on that bulge, like a hand on a spinning wheel. And the Earth's spin slows down.",
      viz="bulge", vopt={"mode": "lead"}),
    S("million", "shot",
      "We can read it in the rocks. Layers laid down by ancient tides show that six hundred and twenty million years ago, a day lasted only about twenty-two hours. A fossil shell from the time of the dinosaurs records a year of about three hundred and seventy-two days, each one half an hour shorter than ours.",
      viz="daylen"),
    S("million", "shot",
      "Today the day is still getting longer, by almost two thousandths of a second every century. It sounds like nothing, but over millions of years it adds up to hours.",
      imgs=["clip:orbit@10"]),
    S("million", "shot",
      "Without the Moon, that brake would mostly come off. The Sun's tides would keep slowing the Earth, but far more gently. Our days would stay close to twenty-four hours for a very long time.",
      imgs=["clip:epic@3"]),

    # ==================== 6. IT REALLY IS LEAVING ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Of course, the Moon isn't going anywhere tonight. But here's the twist: it really is leaving. Just very, very slowly.",
      imgs=["clip:jtree@3*0.8"]),
    S("payoff", "shot",
      "That same tidal bulge that brakes the Earth also tugs the Moon forward along its orbit, and that pushes it into a wider orbit. Every year, the Moon moves about three point eight centimetres farther away. About as fast as your fingernails grow.",
      viz="recede"),
    S("payoff", "shot",
      "We know this so precisely because of what the astronauts left behind. In July 1969, the crew of Apollo 11 set up a panel of mirrors on the Moon.",
      cap="Apollo 11, July 1969", imgs=["wl moon apollo11 aldrin"]),
    S("payoff", "shot",
      "Each one is a corner cube. Light that goes in is sent straight back to where it came from, at any angle.",
      cap="An Apollo laser reflector, Smithsonian", imgs=["wl moon reflector cubes"]),
    S("payoff", "shot",
      "Observatories fire laser pulses at them. Each pulse carries hundreds of millions of billions of particles of light. About two and a half seconds later, usually just one of them makes it back. Timing that round trip measures the distance to the Moon to about a millimetre.",
      viz="laser"),
    S("payoff", "shot",
      "Since Apollo 11 landed, the Moon has drifted about two metres farther away.",
      imgs=["clip:apollo@0"]),
    S("payoff", "shot",
      "And that means total eclipses won't last forever. As the Moon creeps away, it looks a little smaller. In about six hundred and fifty million years, it will be too small to cover the Sun, and the last total eclipse will sweep across the Earth.",
      viz="eclipse", vopt={"mode": "annular"}),
    S("payoff", "shot",
      "Will it ever break free? No. The drift slows as the Moon moves out, and in about five billion years the Sun will swell into a red giant, long before the Moon could ever escape.",
      imgs=["clip:sun@50"]),
    S("payoff", "statement",
      "So tonight, when you look up, remember: it's a little farther away than it was last night.",
      title="A LITTLE FARTHER EVERY NIGHT", imgs=["clip:moonclouds@4"]),
    S("payoff", "shot",
      "Our nights, our tides, our seasons and even the length of our days: all of them were shaped by the Moon. We owe it far more than we ever notice.",
      imgs=["clip:lromoon@3"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if the Moon left tonight? No explosion, no debris: at midnight it's simply gone. Nights turn darker than ever and the Milky Way takes over the sky. The tides shrink to about a third and lose their spring-neap rhythm. Total eclipses end for good. Over thousands of years Earth's tilt is free to wander, and over millions of years our days stop getting longer.

Then the twist: the real Moon really is leaving, about 3.8 cm every year, measured with lasers bounced off the mirrors the Apollo astronauts left behind.

Sources: NASA Moon facts and eclipse pages; NOAA Tides & Currents; Dacke et al., Nature 2003 (dung beetles and moonlight); Laskar, Joutel & Robutel, Nature 1993 and Lissauer, Barnes & Chambers, Icarus 2012 (Earth's tilt without the Moon); Williams, Reviews of Geophysics 2000 (ancient day length from tidal rhythmites); de Winter et al., Paleoceanography and Paleoclimatology 2020 (372-day years); Stephenson et al., Proc. R. Soc. A 2016 (day length today); the APOLLO lunar laser ranging project. Figures are rounded."""

TAGS = "#moon #whatif #space #science #tides #whatiflab"

THUMB = {
    "img": "clip:lromoon@6",
    "lines": [("THE MOON", "F4F7FB"), ("IS GONE", "FFC24B")],
    "sub": "What happens to Earth?",
    "size": 150,
}
