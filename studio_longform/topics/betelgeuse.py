# -*- coding: utf-8 -*-
"""What If Lab: "What If Betelgeuse Exploded Tonight?" (long-form, ~9 min). Slot: Sun 11 Apr 2027.

Premise: tonight, the red giant star in Orion's shoulder explodes as a supernova, and its light reaches us. The film
walks through the night it happens (the neutrino alarm hours before the light, a point of light as bright as the half
Moon, shadows at night, a star you can see in daylight), checks whether we are in danger (no: it is far beyond the
danger distance), visits the "guest stars" people saw in 1006, 1054, 1572, 1604 and 1987, and ends with the twist that
it would really have happened about 550 years ago, and with the atoms in us that came from explosions like it.
Visuals: NASA footage (public domain) and lf_betel.py drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 2026; rounded on screen):
- Betelgeuse: red supergiant, alpha Orionis (Orion's shoulder). Distance ~550 light-years (Joyce et al., ApJ 2020:
  about 168 parsecs; other estimates 500-650). Radius ~750 times the Sun's (Joyce 2020: ~764): placed at the Sun it
  would reach past the orbit of Mars (1.52 AU ~ 330 solar radii) but not Jupiter (5.2 AU ~ 1,120). Mass ~15-20 Suns;
  age ~8-10 million years. Expected to explode as a core-collapse (type II) supernova; most estimates: within roughly
  the next 100,000 years.
- Great Dimming, late 2019 - early 2020: fell to roughly 40 % of its usual brightness; cause: a dust cloud from a
  large ejection of material from its surface (Montargès et al., Nature 2021; Hubble observations).
- Seen from Earth, the supernova would peak around magnitude -10 to -12 (about as bright as the quarter-to-half Moon,
  concentrated in a point), cast shadows at night and be visible in daylight for weeks to months, fading over a year
  or more; Orion would lose its shoulder star.
- Neutrinos escape the collapsing core first; light leaves hours later when the shock reaches the surface. For
  SN 1987A detectors recorded about two dozen neutrinos about 3 hours before the light was seen. Betelgeuse is about
  300 times closer, so detectors would record a flood of them; the Supernova Early Warning System (SNEWS) exists to
  alert astronomers.
- Danger distance for serious ozone damage from a supernova: roughly 25-50 light-years (Gehrels et al., ApJ 2003:
  ~8 parsecs). Betelgeuse is more than ten times farther.
- Historical supernovae seen by eye: 1006 (Lupus, brightest recorded, about magnitude -7.5), 1054 (Crab Nebula,
  Chinese records: visible in daylight for 23 days), 1572 (Tycho), 1604 (Kepler, the last one seen in our own galaxy),
  1987 (SN 1987A in the Large Magellanic Cloud, visible without a telescope).
- Light travel: if the light arrived tonight, the explosion happened ~550 years ago (around the 1470s).
- What is left: most likely a neutron star about 20 km across (possibly a black hole).
- Massive stars make and spread oxygen and many other elements; supernovae scatter them into space.
"""

TITLE = "What If Betelgeuse Exploded Tonight?"
SLUG = "WhatIfLab_If_Betelgeuse_Exploded_Tonight"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tonight"),
    ("hour",    "Meet Betelgeuse"),
    ("week",    "The Night It Blows"),
    ("year",    "Are We Safe?"),
    ("k1000",   "Guest Stars"),
    ("million", "It Already Happened"),
    ("payoff",  "Made of Exploded Stars"),
]

PAL = {   # (deep bg tint, accent, accent2): night violet, supernova white-blue, red giant orange
    "cold":    ("05060f", "9FD8FF", "FF8A4C"),
    "hour":    ("0c0606", "FF8A4C", "FFD36B"),
    "week":    ("05070f", "CFE8FF", "FF8A4C"),
    "year":    ("06090c", "7DE3A0", "9FD8FF"),
    "k1000":   ("0a0710", "FFD36B", "B9A0FF"),
    "million": ("0c0806", "FF6A8A", "FFD36B"),
    "payoff":  ("070a12", "B9A0FF", "9FD8FF"),
}

_NASA = "https://images-assets.nasa.gov/video/"
CLIPS = {   # NASA (public domain); clean windows picked from frame sheets (no captions, no logos)
    "boom":   dict(url=_NASA + "GSFC_20100126_Nova_m10547_SuperNova/GSFC_20100126_Nova_m10547_SuperNova~orig.mp4",
                   credit="Supernova with expanding shell, NASA Goddard Space Flight Center (public domain)"),
    "pulsar": dict(url=_NASA + "GSFC_20181010_FERMI_m13058_Pulsar4K/GSFC_20181010_FERMI_m13058_Pulsar4K~orig.mp4",
                   ss=15, t=30, credit="Pulsar simulation (Brambilla et al. 2018), NASA Goddard Space Flight Center (public domain)"),
    "orion":  dict(url=_NASA + "JPL-20221122-SOLSYSf-0001-Orion%20Dust%20and%20Death/JPL-20221122-SOLSYSf-0001-Orion%20Dust%20and%20Death~orig.mp4",
                   ss=0, t=118, crop="iw*0.6:ih*0.6:iw*0.4:0",     # top-right: the caption boxes sit bottom-left
                   credit="Orion Nebula in infrared, NASA/JPL-Caltech, ESA Herschel (public domain)"),
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),                               # NASA, PD
}

NEXT = dict(when="Next Sunday", title="WHAT IF WE WIPED OUT EVERY MOSQUITO?",
            line="Next Sunday: what if we wiped out every mosquito on Earth? It could save hundreds of thousands of lives a year. So what's the catch?",
            card="Next Sunday: What If We Wiped Out Every Mosquito?")
COMMENT = "Betelgeuse explodes tonight and shines as bright as the half Moon for weeks. What's the first thing you'd do? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Look up at Orion tonight. Find the reddish star in his shoulder. That's Betelgeuse, and one day, it's going to explode.",
      title="ONE DAY, IT EXPLODES", viz="bg_orion", vopt={"stage": 0}),
    S("cold", "shot",
      "Now imagine that day is today. Tonight, that star suddenly becomes the brightest thing in the night sky after the Moon. Bright enough to cast shadows. Bright enough to see at noon.",
      imgs=["clip:boom@0.6*0.5"]),
    S("cold", "shot",
      "Would it hurt us? What would the night actually look like? And why would scientists know it was coming hours before anyone saw a thing?",
      viz="bg_orion", vopt={"stage": 2}),
    S("cold", "shot",
      "And here's the strangest part. If you saw it tonight, it wouldn't really be happening tonight at all.",
      viz="bg_light", vopt={"stage": 0}),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. MEET BETELGEUSE ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Betelgeuse is a red supergiant, one of the biggest stars you can see without a telescope. It's about fifteen to twenty times heavier than our Sun.",
      viz="bg_size", vopt={"stage": 0}),
    S("hour", "shot",
      "But it's enormous. Put it where our Sun is, and its surface would reach out past the orbits of Mercury, Venus, Earth, and even Mars.",
      viz="bg_size", vopt={"stage": 1}),
    S("hour", "shot",
      "It's young, too, only around ten million years old. Our Sun is four and a half billion. But big stars burn through their fuel ferociously fast, and Betelgeuse is near the end of its life.",
      viz="bg_core", vopt={"stage": 0}),
    S("hour", "shot",
      "Deep inside, it has been building heavier and heavier elements, layer upon layer, like an onion. Hydrogen, helium, carbon, oxygen. When the centre can't make anything more, it runs out of ways to hold itself up.",
      viz="bg_core", vopt={"stage": 1}),
    S("hour", "shot",
      "It's also about five hundred and fifty light years away. Light, the fastest thing there is, takes five and a half centuries to get here from there.",
      viz="bg_light", vopt={"stage": 1}),
    S("hour", "shot",
      "Astronomers think it will explode sometime in the next hundred thousand years or so. That could mean tomorrow. It almost certainly won't. But tonight, let's say it does.",
      viz="bg_orion", vopt={"stage": 1}),

    # ==================== 2. THE NIGHT IT BLOWS ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "It starts in the core, in less than a second. The centre of the star collapses under its own weight, and crushes down into a ball about twenty kilometres wide.",
      viz="bg_core", vopt={"stage": 2}),
    S("week", "shot",
      "That collapse releases a flood of ghostly particles called neutrinos. They fly straight out through the star, and through everything else, including the Earth and you.",
      viz="bg_neutrino", vopt={"stage": 0}),
    S("week", "shot",
      "The light is slower to escape. The blast takes hours to tear its way up through the star's huge outer layers. So the neutrinos win the race, by hours.",
      viz="bg_neutrino", vopt={"stage": 1}),
    S("week", "shot",
      "Underground detectors around the world would suddenly light up with them, and an alarm system called SNEWS would tell astronomers to point their telescopes at Orion. Before anyone sees a thing.",
      viz="bg_neutrino", vopt={"stage": 2}),
    S("week", "shot",
      "Then the light arrives. Within a few days, the point where Betelgeuse was shines about as bright as the half Moon. All of that light, squeezed into one tiny point.",
      imgs=["clip:boom@1.6*0.4"]),
    S("week", "shot",
      "It would cast shadows at night. You could read by it. It would be by far the brightest star anyone alive has ever seen, a hole of light punched in the sky.",
      viz="bg_bright", vopt={"upto": 3}),
    S("week", "shot",
      "And for weeks or even months, you could see it in broad daylight, a brilliant star hanging in the blue sky next to the Sun's glare.",
      viz="bg_day"),
    S("week", "shot",
      "Then, over a year or more, it would slowly fade, and leave a gap. Orion would lose his shoulder. A constellation people have watched for thousands of years would change forever. If you'd like to see what else could change the sky, follow What If Lab. There's a new film every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", viz="bg_orion", vopt={"stage": 3}),

    # ==================== 3. ARE WE SAFE? ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So, the big question. Would a supernova this close hurt us? The answer is no. Not even a little.",
      viz="bg_safe", vopt={"stage": 0}),
    S("year", "shot",
      "A supernova really is dangerous up close. It blasts out X-rays, gamma rays and fast particles that could strip away the ozone layer that protects us from the Sun's ultraviolet light.",
      viz="bg_safe", vopt={"stage": 1}),
    S("year", "shot",
      "But scientists have worked out how close one would have to be for that. The answer is roughly twenty five to fifty light years.",
      viz="bg_safe", vopt={"stage": 2}),
    S("year", "shot",
      "Betelgeuse is more than ten times farther away than that. By the time its blast spreads across five hundred and fifty light years, it's far too thin to harm us.",
      viz="bg_safe", vopt={"stage": 3}),
    S("year", "shot",
      "So the worst thing it would do to us is make the night strangely bright. The Moon would have a rival for a while. And astronomers would be the happiest people alive.",
      imgs=["clip:earthnight@20"]),

    # ==================== 4. GUEST STARS ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "We know what this looks like, because it has happened before. Astronomers in ancient China called them guest stars: a new star that appears, then slowly leaves.",
      viz="bg_history", vopt={"upto": 0}),
    S("k1000", "shot",
      "In the year ten oh six, a supernova appeared that was brighter than Venus, the brightest one ever recorded. People in China, Egypt and Europe all wrote about it.",
      viz="bg_history", vopt={"upto": 1}),
    S("k1000", "shot",
      "In ten fifty four, Chinese astronomers recorded another one, visible in daylight for twenty three days. What's left of it today is the Crab Nebula, still expanding.",
      viz="bg_history", vopt={"upto": 2}),
    S("k1000", "shot",
      "Then came Tycho's star in fifteen seventy two, and Kepler's star in sixteen oh four. Since then, not a single supernova in our own galaxy has been seen by eye. More than four hundred years.",
      viz="bg_history", vopt={"upto": 4}),
    S("k1000", "shot",
      "The closest we've come was in nineteen eighty seven, in a small galaxy next door to ours. It was visible without a telescope, and detectors caught about two dozen neutrinos from it, hours before the light.",
      viz="bg_history", vopt={"upto": 5}),
    S("k1000", "shot",
      "Betelgeuse is about three hundred times closer than that one. If it goes, our detectors won't catch two dozen neutrinos. They'll catch them by the millions.",
      imgs=["clip:pulsar@0*0.8"]),

    # ==================== 5. IT ALREADY HAPPENED ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Now for the twist. Remember, Betelgeuse is about five hundred and fifty light years away. Its light takes five and a half centuries to reach us.",
      viz="bg_light", vopt={"stage": 1}),
    S("million", "shot",
      "So if we saw it explode tonight, the explosion actually happened around the fourteen seventies. Back when Leonardo da Vinci was a young painter in Florence.",
      viz="bg_light", vopt={"stage": 2}),
    S("million", "shot",
      "Which means Betelgeuse might already be gone. It could have exploded centuries ago, and the news is still on its way to us. There's no way to know until the light arrives.",
      viz="bg_light", vopt={"stage": 3}),
    S("million", "shot",
      "In late twenty nineteen, people got excited. Betelgeuse suddenly faded to less than half its usual brightness. Was this the end?",
      viz="bg_dim", vopt={"stage": 0}),
    S("million", "shot",
      "It wasn't. Telescopes showed the star had burped out a huge cloud of gas, which cooled into dust and blocked some of its light. By spring, it was back.",
      viz="bg_dim", vopt={"stage": 1}),
    S("million", "shot",
      "And when it does go, what's left behind will most likely be a neutron star, a city-sized ball so dense that a teaspoon of it would weigh billions of tonnes, spinning many times a second.",
      imgs=["clip:pulsar@20*0.8"]),

    # ==================== 6. MADE OF EXPLODED STARS ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the part that makes it personal. The explosion won't just end a star. It will scatter everything the star made into space: oxygen, carbon, silicon, calcium and more.",
      viz="bg_elements", vopt={"stage": 0}),
    S("payoff", "shot",
      "That's exactly where much of the stuff in you came from. Oxygen you're breathing. Calcium in your bones. A lot of it was forged in giant stars like Betelgeuse, and scattered by explosions like this one, long before the Sun was born.",
      viz="bg_elements", vopt={"stage": 1}),
    S("payoff", "shot",
      "Clouds of that scattered dust collapse into new stars and planets. The Orion Nebula, in Orion's sword, in the very same constellation, is a place where that's happening right now.",
      imgs=["clip:orion@60"]),
    S("payoff", "shot",
      "So here's the whole story. Betelgeuse is a giant star near the end of its life. When it explodes, neutrinos arrive first, then a light as bright as the half Moon, visible even in daylight.",
      viz="bg_recap", vopt={"upto": 2}),
    S("payoff", "shot",
      "It's far too distant to hurt us, and the light we'd see left it centuries ago. And what it throws into space will become part of new stars, new planets, and maybe one day, new people.",
      viz="bg_recap"),
    S("payoff", "statement",
      "One night, the sky will gain a new star and lose an old one. And the atoms it throws out will build worlds no one has seen yet.",
      title="THE SKY WILL CHANGE", imgs=["clip:boom@3*0.5"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Tonight, the giant red star in Orion's shoulder explodes. What happens?

Inside: how big Betelgeuse really is, why its core collapses, the flood of neutrinos that would warn us hours before the light, a star as bright as the half Moon that casts shadows and shines in daylight, whether we are in any danger (we aren't, and here's why), the guest stars of 1006, 1054, 1572, 1604 and 1987, the twist that it would really have happened about 550 years ago, the 2019 Great Dimming, and the atoms in you that came from explosions like this.

Sources: Joyce et al., Astrophysical Journal (2020); Montargès et al., Nature (2021); Gehrels et al., Astrophysical Journal (2003); NASA and Hubble on the Great Dimming; SNEWS (Supernova Early Warning System); historical records of SN 1006, SN 1054, SN 1572, SN 1604 and SN 1987A. Footage: NASA (public domain), Wikimedia Commons. Figures are rounded."""

TAGS = "#whatif #betelgeuse #supernova #space #whatiflab"

THUMB = {
    "viz": ("bg_orion", {"stage": 2, "shift": 380}),
    "lines": [("BETELGEUSE", "F4F7FB"), ("EXPLODES", "FF8A4C")],
    "sub": "Bright enough to see at noon.",
    "size": 118,
}
