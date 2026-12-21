# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "The Fastest Thing Humans Ever Built Could Cross the US in 25 Seconds" (~8.5 min).
Fri Apr 16 2027. Record film.

On Christmas Eve 2024, NASA's Parker Solar Probe flew past the Sun at about 692,000 km/h, the fastest any human-made
object has ever moved. The film makes that speed feel real, then explains the twist: the probe is that fast because
it is falling toward the Sun, and getting there is the hardest trip in the solar system. Then the heat shield that
keeps it alive, the day it first flew through the Sun's atmosphere, and the man it is named after.

Facts (checked Dec 2026 against NASA / Johns Hopkins APL pages; rounded on screen):
- Dec 24 2024 perihelion: about 6.1 million km (3.8 million miles) from the Sun's surface, about 692,000 km/h
  (430,000 mph, ~192 km/s); repeated on later passes in 2025. Fastest human-made object. (NASA, Dec 2024 / Jan 2025)
- Comparisons computed from 192 km/s: New York to Los Angeles (~3,940 km) about 20 s; across the contiguous US
  (~4,500 km) under 25 s; around Earth's equator (40,075 km) about 3.5 min; Earth to the Moon (384,400 km) about 33 min.
  Rifle bullet ~900 m/s, so ~200 times faster. Fastest humans: Apollo 10, ~39,900 km/h (Guinness), so ~17 times.
  Earlier record: Helios 2 (1976), ~250,000 km/h.
- Scale: if the Earth-Sun distance (~150 million km) were a 100 m field, closest approach is about 4 m from the Sun.
- Getting there: Earth (and anything launched from it) moves ~30 km/s (~107,000 km/h) sideways around the Sun; to fall
  in, a spacecraft must cancel that. NASA: it takes 55 times more energy to go to the Sun than to Mars.
  Launch Aug 12 2018, Delta IV Heavy, Cape Canaveral; seven Venus flybys (2018-2024) shrink the orbit.
- Speed comes from falling: the closer an orbit dips toward the Sun, the faster it moves there (like a comet).
- Thermal Protection System: ~11.4 cm (4.5 in) carbon foam between carbon-composite sheets, white ceramic coating on
  the Sun side; foam is ~97 % air; front up to ~1,370 C (2,500 F); instruments behind near room temperature (~30 C).
  Sunlight up to ~475 times as intense as at Earth. Solar arrays cooled by ~3.7 L of water. Light takes ~8 min from
  Earth, so the spacecraft keeps itself pointed (solar limb sensors) without waiting for commands.
- Apr 28 2021: first spacecraft to fly through the corona (below the Alfven critical surface, ~13 million km up);
  announced Dec 2021. Surface ~5,500 C; corona over 1 million C (why is the coronal heating problem).
  Discovered "switchbacks": S-shaped kinks in the magnetic field of the solar wind.
- Eugene Parker (1927-2022) predicted the solar wind in 1958; many doubted it; Mariner 2 confirmed it in 1962. First
  NASA spacecraft named after a living person (2017); he watched the launch in 2018; died March 2022, aged 94.
All visuals are our own drawings plus NASA footage (public domain).
"""

TITLE = "The Fastest Thing Humans Ever Built Could Cross the US in 25 Seconds"
SLUG = "BeyondObvious_Fastest_Thing_Humans_Ever_Built"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "192 Kilometres a Second"),
    ("hour",    "How Fast Is That?"),
    ("week",    "The Hardest Trip"),
    ("year",    "Falling Toward the Sun"),
    ("k1000",   "The Shield"),
    ("million", "Touching the Sun"),
    ("payoff",  "The Man Who Predicted the Wind"),
]

PAL = {   # Beyond Obvious: deep night, signature yellow, sun orange
    "cold":    ("0c1226", "FFC23D", "73E0FF"),
    "hour":    ("0b1418", "73E0FF", "FFC23D"),
    "week":    ("0c1020", "8FD3FF", "FFC23D"),
    "year":    ("16100c", "FFC23D", "FF8A4C"),
    "k1000":   ("180c08", "FF8A4C", "FFD24D"),
    "million": ("140c14", "FF8A9A", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "73E0FF"),
}

_NASA = "https://images-assets.nasa.gov/video/"
CLIPS = {   # NASA (public domain); clean windows between the trailer's dips to black (blackdetect), no captions/logos/slates;
            # short windows are slowed (*rate) so every shot outlasts its share of the beat
    "probe":  dict(url=_NASA + "GSFC_20180720_Parker_m12911_trailer.en_US/GSFC_20180720_Parker_m12911_trailer.en_US~large.mp4",
                   ss=20, t=13, credit="Parker Solar Probe animation, NASA Goddard Space Flight Center (public domain)"),
    "sunA":   dict(url=_NASA + "GSFC_20180720_Parker_m12911_trailer.en_US/GSFC_20180720_Parker_m12911_trailer.en_US~large.mp4",
                   ss=37.9, t=2.2, credit="Parker Solar Probe animation, NASA Goddard Space Flight Center (public domain)"),
    "sunB":   dict(url=_NASA + "GSFC_20180720_Parker_m12911_trailer.en_US/GSFC_20180720_Parker_m12911_trailer.en_US~large.mp4",
                   ss=43.2, t=3.9, credit="Parker Solar Probe animation, NASA Goddard Space Flight Center (public domain)"),
    "launch": dict(url=_NASA + "GSFC_20180720_Parker_m12911_trailer.en_US/GSFC_20180720_Parker_m12911_trailer.en_US~large.mp4",
                   ss=3.2, t=3.1, credit="Parker Solar Probe animation, NASA Goddard Space Flight Center (public domain)"),
    "orbit":  dict(url=_NASA + "GSFC_20180720_Parker_m12911_trailer.en_US/GSFC_20180720_Parker_m12911_trailer.en_US~large.mp4",
                   ss=6.7, t=2.3, credit="Parker Solar Probe animation, NASA Goddard Space Flight Center (public domain)"),
    "torch":  dict(url=_NASA + "GSFC_20180719_Parker_m12866_torchtest/GSFC_20180719_Parker_m12866_torchtest~large.mp4",
                   ss=55, t=8, crop="iw*0.5:ih:iw*0.5:0",          # right half: flame on the shield, no lab signs
                   credit="Heat shield blowtorch test, Johns Hopkins APL / NASA Goddard (public domain)"),
    "touch":  dict(url=_NASA + "GSFC_20180719_Parker_m12866_torchtest/GSFC_20180719_Parker_m12866_torchtest~large.mp4",
                   ss=76.6, t=4.5, credit="Heat shield blowtorch test, Johns Hopkins APL / NASA Goddard (public domain)"),
    "flare":  dict(url=_NASA + "GSFC_20160426_SDO_m12224_SolarFlare_4K/GSFC_20160426_SDO_m12224_SolarFlare_4K~large.mp4",
                   ss=24.5, t=15, credit="Solar flare, NASA Solar Dynamics Observatory (public domain)"),
    "flare2": dict(url=_NASA + "GSFC_20160426_SDO_m12224_SolarFlare_4K/GSFC_20160426_SDO_m12224_SolarFlare_4K~large.mp4",
                   ss=43.2, t=4.2, credit="Solar flare, NASA Solar Dynamics Observatory (public domain)"),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: why glass floors terrify you, even when you know they're perfectly safe.",
            card="Next Friday: Why Glass Floors Terrify You")
COMMENT = ("Parker could get from New York to Los Angeles in about 20 seconds. If you could move that fast for one minute, "
           "where would you go? 👇 (Speed: NASA, closest pass of Dec 24, 2024.)")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "On Christmas Eve, twenty twenty four, a machine built by people flew past the Sun faster than anything we have ever made.",
      title="THE FASTEST THING EVER BUILT", viz="pk_speedo", vopt={"stage": 0}),
    S("cold", "shot",
      "Six hundred and ninety two thousand kilometres an hour. That's a hundred and ninety two kilometres every second.",
      viz="pk_speedo", vopt={"stage": 1}),
    S("cold", "shot",
      "At that speed, you could cross the whole United States in under twenty five seconds.",
      viz="pk_usa"),
    S("cold", "shot",
      "Its name is Parker Solar Probe. And the strangest part isn't how fast it goes. It's where it gets that speed from, and how it survives the place it goes.",
      imgs=["clip:probe@0"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. HOW FAST IS THAT? ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Numbers this big stop meaning anything, so let's make it real. A rifle bullet flies at about a kilometre a second. Parker is around two hundred times faster.",
      viz="pk_race", vopt={"upto": 1}),
    S("hour", "shot",
      "The fastest any human has ever travelled was the crew of Apollo ten, coming home from the Moon in nineteen sixty nine. Parker is about seventeen times faster than them.",
      viz="pk_race", vopt={"upto": 2}),
    S("hour", "shot",
      "New York to Los Angeles: about twenty seconds. All the way around the Earth: about three and a half minutes.",
      viz="pk_trips", vopt={"upto": 2}),
    S("hour", "shot",
      "From the Earth to the Moon, a trip that took the Apollo astronauts three days: about thirty three minutes.",
      viz="pk_trips", vopt={"upto": 3}),
    S("hour", "shot",
      "And yet, light is still more than fifteen hundred times faster. Parker reaches about six hundredths of one percent of the speed of light. Unbelievably fast for us. A slow crawl for the universe.",
      viz="pk_race", vopt={"upto": 3}),
    S("hour", "shot",
      "And it gets incredibly close. If the distance from the Earth to the Sun were a hundred metre running track, Parker would pass about four metres from the Sun.",
      viz="pk_track"),
    S("hour", "shot",
      "About six million kilometres above the Sun's surface. Closer than any spacecraft has ever been. Closer than Mercury, by a long way.",
      imgs=["clip:sunA@0*0.45", "clip:sunB@0*0.85"]),

    # ==================== 2. THE HARDEST TRIP ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "You might think getting to the Sun is easy. It's huge, it's bright, and its gravity pulls on everything. Just aim and let go.",
      viz="pk_orbit", vopt={"stage": 0}),
    S("week", "shot",
      "But here's the catch. The Earth is racing around the Sun at about thirty kilometres a second. Everything we launch starts out with that same sideways speed.",
      viz="pk_orbit", vopt={"stage": 1}),
    S("week", "shot",
      "And sideways speed is exactly what keeps a planet from falling in. It's always falling toward the Sun, and always missing.",
      viz="pk_orbit", vopt={"stage": 2}),
    S("week", "shot",
      "To fall toward the Sun, you have to get rid of that sideways speed. NASA says it takes fifty five times more energy to get to the Sun than to get to Mars.",
      viz="pk_energy"),
    S("week", "shot",
      "So in August twenty eighteen, Parker left on one of the most powerful rockets of its time, the Delta four Heavy. And even that wasn't enough on its own.",
      imgs=["clip:launch@0*0.55", "clip:orbit@0*0.42"]),
    S("week", "shot",
      "It needed help from Venus. Seven times, Parker swung past Venus, and each pass stole a little of its sideways speed and let it fall closer to the Sun.",
      viz="pk_venus", vopt={"upto": 7}),
    S("week", "shot",
      "On its first pass, in twenty eighteen, Parker came within about twenty four million kilometres of the Sun. With every Venus flyby, the gap shrank, until in twenty twenty four it reached six point one million.",
      viz="pk_perihelia"),
    S("week", "shot",
      "The old speed record belonged to Helios two, a German and American probe launched in nineteen seventy six, at about two hundred and fifty thousand kilometres an hour. Parker broke it in its first few months, and has kept breaking its own record since.",
      viz="pk_records"),

    # ==================== 3. FALLING TOWARD THE SUN ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So where does the record speed come from? Not from rockets. It comes from falling.",
      viz="pk_fall", vopt={"stage": 0}),
    S("year", "shot",
      "Drop a ball, and it speeds up all the way down. Parker's path is a long, stretched loop, and every time it swoops in toward the Sun, it's falling, faster and faster. It doesn't need its engines for this. Gravity does all the work.",
      viz="pk_fall", vopt={"stage": 1}),
    S("year", "shot",
      "At the far end of the loop, near Venus, it drifts slowly. At the near end, it whips past the Sun at record speed, then climbs back out and slows down again.",
      viz="pk_fall", vopt={"stage": 2}),
    S("year", "shot",
      "Comets do the same thing. It's the same rule that makes Mercury, the planet closest to the Sun, the fastest planet of all.",
      viz="pk_fall", vopt={"stage": 3}),
    S("year", "shot",
      "Each pass lasts only a few days. Then Parker swings back out, and does it again about every three months.",
      imgs=["clip:probe@6"]),

    # ==================== 4. THE SHIELD ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now the problem. At its closest, Parker gets sunlight up to about four hundred and seventy five times stronger than we get on Earth. From there, the Sun would look about twenty times wider than it does from your back garden.",
      viz="pk_heat", vopt={"stage": 0}),
    S("k1000", "shot",
      "The front of its shield can reach about one thousand three hundred and seventy degrees Celsius. Hot enough to melt many metals.",
      viz="pk_heat", vopt={"stage": 1}),
    S("k1000", "shot",
      "The shield is only about eleven centimetres thick. It's a layer of carbon foam, sandwiched between thin carbon sheets, and painted bright white on the Sun side to bounce light away.",
      viz="pk_shield", vopt={"stage": 0}),
    S("k1000", "shot",
      "Here's the surprise. That foam is about ninety seven percent air. Heat struggles to cross it, so it can't reach what's behind.",
      viz="pk_shield", vopt={"stage": 1}),
    S("k1000", "shot",
      "Engineers showed this with a blowtorch. Flame on one side of a test piece.",
      imgs=["clip:torch@0"]),
    S("k1000", "shot",
      "And a bare hand on the other side. Behind the real shield, Parker's instruments sit at about thirty degrees. Roughly room temperature.",
      imgs=["clip:touch@0"]),
    S("k1000", "shot",
      "There's one more problem. Radio signals take about eight minutes to reach Parker. Far too slow to steer it. So Parker steers itself, and if a sensor peeks past the shield's edge and sees sunlight, it turns back into the shadow on its own.",
      viz="pk_shadow"),
    S("k1000", "shot",
      "Even its solar panels have their own cooling system, with about four litres of water pumping through them. That's how a spacecraft survives next to the Sun. Follow Beyond Obvious for a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="pk_shield", vopt={"stage": 2}),

    # ==================== 5. TOUCHING THE SUN ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "The Sun has no solid surface. What we see is a glowing layer at about five thousand five hundred degrees. But above it is a thin, wispy atmosphere called the corona.",
      viz="pk_corona", vopt={"stage": 0}),
    S("million", "shot",
      "And here's one of the biggest puzzles in astronomy. The corona is hotter than the surface below it. More than a million degrees.",
      viz="pk_corona", vopt={"stage": 1}),
    S("million", "shot",
      "Imagine walking away from a campfire and getting hotter instead of colder. Nobody has fully explained it. That's the mystery Parker was built to solve.",
      imgs=["clip:flare@0"]),
    S("million", "shot",
      "On April the twenty eighth, twenty twenty one, Parker became the first spacecraft ever to fly through the corona. Scientists called it touching the Sun.",
      viz="pk_corona", vopt={"stage": 2}),
    S("million", "shot",
      "There's an invisible boundary around the Sun. Below it, the Sun's magnetic field still grips the gas, and the wind can't escape. Parker crossed it about thirteen million kilometres above the surface, and became the first spacecraft inside the Sun's atmosphere.",
      viz="pk_corona", vopt={"stage": 3}),
    S("million", "shot",
      "Inside, it found something strange. The stream of particles flowing off the Sun, called the solar wind, is full of sudden S-shaped kinks in its magnetic field. Scientists named them switchbacks.",
      viz="pk_switch"),
    S("million", "shot",
      "Those kinks may be one of the clues to how the corona gets so hot, and how the solar wind gets its push. The puzzle isn't solved yet. But for the first time, we're measuring it from the inside.",
      imgs=["clip:flare@8"]),

    # ==================== 6. THE MAN WHO PREDICTED THE WIND ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "That solar wind has a story. In nineteen fifty eight, a young scientist called Eugene Parker said the Sun must be blowing a constant wind of particles out into space. He worked it out with pencil and paper, at the University of Chicago.",
      viz="pk_parker", vopt={"upto": 1}),
    S("payoff", "shot",
      "Many experts thought he was wrong. Four years later, the spacecraft Mariner two measured that wind on its way to Venus. He was right.",
      viz="pk_parker", vopt={"upto": 2}),
    S("payoff", "shot",
      "In twenty seventeen, NASA named this probe after him, the first time it had named a spacecraft after a living person. At ninety one, he watched it launch.",
      viz="pk_parker", vopt={"upto": 3}),
    S("payoff", "shot",
      "He died in twenty twenty two, aged ninety four. The probe carrying his name is still flying through the wind he predicted.",
      imgs=["clip:probe@9"]),
    S("payoff", "shot",
      "So here's the whole story. Parker is the fastest thing humans have ever built, a hundred and ninety two kilometres every second, and it got that speed by falling toward the Sun.",
      viz="pk_recap", vopt={"upto": 2}),
    S("payoff", "shot",
      "It survives behind eleven centimetres of mostly air, steers itself, and flies through the Sun's own atmosphere. The hardest place to reach in the solar system turned out to be our own star.",
      viz="pk_recap"),
    S("payoff", "statement",
      "The fastest thing we ever built isn't racing away from home. It's falling, over and over, toward the star that keeps us alive.",
      title="FALLING TOWARD THE SUN", imgs=["clip:flare2@0"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """On Christmas Eve 2024, NASA's Parker Solar Probe flew past the Sun at about 692,000 km/h: the fastest thing humans have ever built.

Inside: how fast that really is (New York to Los Angeles in about 20 seconds), why the Sun is the hardest place in the solar system to reach, how seven Venus flybys and pure falling built up the record speed, the 11-centimetre heat shield that is mostly air, the spacecraft that steers itself, the day it first flew through the Sun's atmosphere, the switchbacks it discovered, and Eugene Parker, who predicted the solar wind in 1958 and lived to see the probe launch.

Sources: NASA and Johns Hopkins Applied Physics Laboratory (Parker Solar Probe mission pages, Dec 2024 closest approach, Dec 2021 corona announcement); Parker, Astrophysical Journal (1958); Neugebauer & Snyder on Mariner 2 (1962); Bale et al. and Kasper et al., Nature (2019). Comparisons are computed from 192 km/s and rounded. Footage: NASA (public domain)."""

TAGS = "#science #space #sun #parkersolarprobe #beyondobvious"

THUMB = {
    "viz": ("pk_speedo", {"stage": 1, "shift": 380}),
    "lines": [("692,000", "FFC23D"), ("KM/H", "F4F7FB")],
    "sub": "The fastest thing humans ever built.",
    "size": 130,
}
