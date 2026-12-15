# -*- coding: utf-8 -*-
"""What If Lab long-form: "What If a Solar Storm Like 1859 Hit Tonight?" (~8.5 min). Sun Mar 14 2027.

On 1 September 1859 two astronomers saw a white flash on the Sun; 17.6 hours later the storm hit Earth, auroras
reached the tropics and telegraph lines sparked. The film escalates from what you'd see tonight (auroras overhead)
to what you'd lose (GPS, radio, satellites, then the power grid), using the real near-misses and modern examples:
Quebec 1989, Starlink 2022, the July 2012 storm that missed us, May 2024. It ends on why it's survivable: the
warning chain from the Sun to L1, and what grid operators do.

Facts (checked Dec 15 2026; rounded on screen):
- Carrington Event: Richard Carrington and Richard Hodgson independently saw a white-light flare on 1 Sep 1859
  (about 11:18 local time, England). The storm (CME) arrived about 17.6 hours later; typical CMEs take 1-3 days.
  150 million km / 17.6 h ~ 2,400 km/s. Light takes about 8 minutes 20 seconds.
- Auroras in 1859 were reported in Cuba, Hawaii and the Caribbean; gold miners in the Rocky Mountains got up and
  made breakfast, thinking it was dawn. Telegraph operators reported sparks and shocks and some paper caught fire;
  operators between Boston and Portland disconnected their batteries and sent messages on the storm's current
  alone for about two hours (contemporary reports collected by Loomis 1860; NASA; Green & Boardsen 2006).
- CMEs: about a billion tonnes of magnetised plasma; the storm is strongest when the cloud's field points south,
  opposite Earth's (magnetic reconnection). Auroras: particles hitting oxygen (green, red) and nitrogen (blue/pink).
- Changing fields induce currents (geomagnetically induced currents, GICs) in long conductors: power lines,
  pipelines. GICs can saturate and overheat large transformers, which weigh hundreds of tonnes and can take a year
  or more to build.
- 13 March 1989: the Hydro-Quebec grid collapsed in about 90 seconds; about 6 million people lost power for about
  9 hours.
- Feb 2022: a minor geomagnetic storm raised atmospheric drag; SpaceX lost about 38 of 49 new Starlink satellites.
- 23 July 2012: a Carrington-class CME crossed Earth's orbit about a week after Earth had passed (STEREO-A; Baker et
  al. 2013, Space Weather).
- 10-11 May 2024 (the "Gannon" storm): the strongest since 2003 (G5); auroras seen far south; precision-GPS farm
  equipment lost accuracy during planting (NOAA SWPC).
- Odds of a Carrington-class storm: published estimates range from about 1 % to about 12 % per decade (Riley 2012;
  later studies lower). Worst-case cost estimates run to trillions of dollars (US National Academies 2008).
- Warning: coronagraphs (SOHO, GOES-19 CCOR-1) see a CME launch, giving 1-3 days' notice; DSCOVR/ACE at L1,
  1.5 million km out, measure the cloud's field about 15-60 minutes before it arrives (NOAA SWPC). Grid operators
  can then reduce loading and reconfigure the network.
"""

TITLE = "What If a Solar Storm Like 1859 Hit Tonight?"
SLUG = "WhatIfLab_If_a_Solar_Storm_Like_1859_Hit_Tonight"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Lights in the Wrong Sky"),
    ("hour",    "The Flash of 1859"),
    ("week",    "Seventeen Hours"),
    ("year",    "Tonight, the Sky"),
    ("k1000",   "Tonight, the Grid"),
    ("million", "The Ones That Missed"),
    ("payoff",  "Why We'd Be Ready"),
]

PAL = {
    "cold":    ("06080f", "7DE3A0", "FFB347"),
    "hour":    ("0a0807", "FFB347", "FFD36B"),
    "week":    ("07060f", "FF8A4C", "9FD8FF"),
    "year":    ("050a12", "7DE3A0", "B9A0FF"),
    "k1000":   ("0a0807", "FFD36B", "FF6B5A"),
    "million": ("07060f", "B9A0FF", "73E0FF"),
    "payoff":  ("0a0807", "FFD36B", "7DE3A0"),
}

NASAV = "https://images-assets.nasa.gov/video/"


def nasa(i, kind="~large", **kw):
    return dict(url=NASAV + i + "/" + i + kind + ".mp4", credit="NASA (public domain)", **kw)


NL = "How%20Can%20I%20See%20the%20Northern%20Lights"

CLIPS = {
    # NASA (public domain): SDO views of the Sun (same windows as the Feb 7 film), the ISS night side with airglow,
    # and three NASA shots from "How Can I See the Northern Lights?": aurora from the ISS, a CME animation and the
    # magnetosphere animation (no people, no captions in these windows).
    "sunfull": nasa("GSFC_20160426_SDO_m12224_SolarFlare_4K", ss=2, t=40),
    "arch":    nasa("GSFC_20150630_SDO_m11908_ArchingEruption", ss=2, t=40),
    "trio":    nasa("GSFC_20170403_Trio_m12563_SolarFlares", ss=2, t=40),
    "night":   dict(url=NASAV + "GSFC_20180124_m12825_ISS_Airglow/GSFC_20180124_m12825_ISS_Airglow~orig.mp4", credit="NASA Goddard / ISS (public domain)", ss=0.5, t=12.0),
    "auroraiss": dict(url=NASAV + NL + "/" + NL + "~orig.mp4", credit="NASA (public domain)", ss=12.0, t=2.2),
    "cme":     dict(url=NASAV + NL + "/" + NL + "~orig.mp4", credit="NASA (public domain)", ss=14.8, t=2.0),
    "magneto": dict(url=NASAV + NL + "/" + NL + "~orig.mp4", credit="NASA (public domain)", ss=17.4, t=4.8),
}

NEXT = dict(when="Next Sunday", title="WHAT IF YOU SWAM IN A POOL OF MERCURY?",
            line="Next Sunday: what if you jumped into a swimming pool full of mercury? Spoiler: you wouldn't sink.",
            card="Next Sunday: What If You Swam in a Pool of Mercury?")
COMMENT = "If the auroras showed up over your town tonight, would you wake everyone up or keep them to yourself? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, you look up, and the sky over your town is glowing green and red. Not in Norway. Not in Alaska. Right where you live.",
      title="THE WRONG SKY", viz="ovalmap", vopt={"wide": True}),
    S("cold", "shot",
      "It's beautiful. It's also a warning. Because the last time the sky looked like this, telegraph wires across the world began to spark.",
      viz="telegraph"),
    S("cold", "shot",
      "That was September eighteen fifty nine, the biggest solar storm ever recorded. Back then, the most advanced machine on the network was a telegraph key.",
      imgs=["clip:arch@4*0.5"]),
    S("cold", "statement",
      "So what if the same storm hit tonight, on a planet that runs on electricity?",
      title="WHAT IF IT HIT TONIGHT?", imgs=["clip:night@0*0.5"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FLASH OF 1859 ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "The first of September, eighteen fifty nine, late morning in England. A young astronomer called Richard Carrington is drawing sunspots, projected onto a screen.",
      viz="carrington"),
    S("hour", "shot",
      "Suddenly, two points of blinding white light burst out of the spots. He runs to find someone to see it too. By the time he's back, it's almost gone. Five minutes, start to finish.",
      viz="carrington", vopt={"flare": True}),
    S("hour", "shot",
      "Carrington had seen a solar flare, the first one anyone ever saw. Another astronomer, Richard Hodgson, saw the same flash from his own telescope.",
      imgs=["clip:trio@2*0.5"]),
    S("hour", "shot",
      "And at the same moment, at Kew Observatory near London, the needles of the instruments that record Earth's magnetic field gave a sudden jump. Nobody yet knew why.",
      viz="carrington", vopt={"flare": True}),
    S("hour", "shot",
      "A flare is an explosion on the Sun, where tangled magnetic fields snap and release their energy all at once. The light from it reaches Earth in about eight minutes.",
      viz="arrivals", vopt={"upto": 1}),
    S("hour", "statement",
      "But the light was only the flash. The real storm was still on its way.",
      title="ONLY THE FLASH", imgs=["clip:sunfull@6*0.5"]),

    # ==================== 2. SEVENTEEN HOURS ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Big flares often come with something much heavier: a coronal mass ejection. A cloud of electrified gas from the Sun's outer layer, weighing around a billion tonnes, carrying its own magnetic field.",
      imgs=["clip:cme@0*0.6"]),
    S("week", "shot",
      "Most of these clouds take one to three days to cross the hundred and fifty million kilometres to Earth.",
      viz="arrivals", vopt={"upto": 2}),
    S("week", "shot",
      "The eighteen fifty nine cloud took about seventeen and a half hours. That's an average of about two thousand four hundred kilometres every second.",
      viz="arrivals"),
    S("week", "shot",
      "At that speed you could cross from London to New York in under three seconds.",
      viz="cmespeed"),
    S("week", "shot",
      "Then it hit. Auroras, normally a polar light, filled the sky over Cuba, over Hawaii, over the Caribbean. In the Rocky Mountains, gold miners woke up and started making breakfast. They thought it was dawn.",
      viz="ovalmap"),
    S("week", "shot",
      "In some cities the sky was bright enough at midnight to read a newspaper. Newspapers printed letters from readers for weeks, trying to describe the colours.",
      viz="ovalmap", vopt={"wide": True}),
    S("week", "shot",
      "And all along the telegraph lines, the storm pushed currents through the wires. Operators got shocks. Sparks jumped from the equipment, and some of the paper caught fire.",
      viz="telegraph"),
    S("week", "shot",
      "Between Boston and Portland, two operators unplugged their batteries completely, and kept sending messages for about two hours, powered only by the sky.",
      viz="telegraph", vopt={"sky": True}),
    S("week", "statement",
      "In eighteen fifty nine, the storm ran the telegraph for free. Tonight, it would meet a lot more wire.",
      title="POWERED BY THE SKY", viz="telegraph", vopt={"sky": True}),

    # ==================== 3. TONIGHT, THE SKY ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So let's run it tonight. First, Earth's shield. Our planet's magnetic field wraps us in a bubble that turns most of the solar wind aside.",
      viz="shield"),
    S("year", "shot",
      "But when a storm cloud arrives with its own field pointing south, the opposite way to ours, the two fields join up, and the door opens. Energy pours in.",
      viz="shield", vopt={"south": True}),
    S("year", "shot",
      "That energy drives particles down into the upper air, where they hit oxygen and nitrogen and make them glow. Green and red from oxygen, blue and pink from nitrogen.",
      imgs=["clip:auroraiss@0*0.3"]),
    S("year", "shot",
      "Normally that glow stays in a ring around the poles. In a storm this size, the ring grows until much of the world can look straight up into it.",
      viz="ovalmap", vopt={"wide": True}),
    S("year", "shot",
      "The same storm scrambles the upper atmosphere. Satellite navigation signals pass through it, so your map might put you in the wrong street, and long-distance radio fades out.",
      viz="tonight", vopt={"upto": 2}),
    S("year", "shot",
      "Even a small storm heats the upper air and makes it swell. In twenty twenty two, a minor one added so much drag that about thirty eight brand new satellites fell back and burned up.",
      viz="tonight", vopt={"upto": 3}),
    S("year", "statement",
      "A small storm took down thirty eight satellites. We're talking about the biggest one ever recorded.",
      title="38 SATELLITES", imgs=["clip:magneto@0*0.4"]),
    S("year", "shot",
      "If you like your what ifs with real science behind them, follow What If Lab. There's a new one every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", imgs=["clip:night@3*0.5"]),

    # ==================== 4. TONIGHT, THE GRID ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now the part engineers lose sleep over. When Earth's magnetic field shakes, it pushes currents through anything long that conducts electricity. The longer the wire, the bigger the push.",
      viz="gic", vopt={"upto": 1}),
    S("k1000", "shot",
      "The longest wires we've ever built are power lines, running hundreds of kilometres across the land. The storm current sneaks in through the ground, and flows into the transformers.",
      viz="gic"),
    S("k1000", "shot",
      "Big transformers aren't built for that. Their iron cores saturate, they hum, they heat up, and protective systems start tripping lines off.",
      viz="transformer", vopt={"upto": 1}),
    S("k1000", "shot",
      "And it isn't only power lines. Long pipelines and railway signal wires feel the same push, and engineers in places like Sweden and Canada already watch the Sun to protect them.",
      viz="gic"),
    S("k1000", "shot",
      "We've watched it happen. On the thirteenth of March, nineteen eighty nine, a much smaller storm hit Quebec. The grid collapsed in about ninety seconds. Six million people lost power, for about nine hours.",
      viz="quebec"),
    S("k1000", "shot",
      "Nine hours is survivable. The fear is the worst case: transformers actually burning out. The biggest ones weigh hundreds of tonnes, and building a new one can take more than a year.",
      viz="transformer"),
    S("k1000", "statement",
      "Lights out isn't the danger. Lights out for months would be.",
      title="FOR MONTHS", imgs=["clip:night@6*0.5"]),

    # ==================== 5. THE ONES THAT MISSED ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So how likely is this? We nearly found out. On the twenty third of July, twenty twelve, the Sun launched a storm cloud as strong as eighteen fifty nine's.",
      viz="nearmiss", vopt={"stage": 1}),
    S("million", "shot",
      "It crossed Earth's orbit about a week after Earth had passed that spot. A NASA spacecraft out there measured it. One week earlier, it would have hit us.",
      viz="nearmiss"),
    S("million", "shot",
      "And in May twenty twenty four, a much weaker storm still brought auroras far south of where most people had ever seen them, and threw off the satellite guidance of farm tractors in the middle of planting.",
      imgs=["clip:auroraiss@0.6*0.3"]),
    S("million", "shot",
      "Scientists have tried to put odds on another eighteen fifty nine. Their estimates range from about one in a hundred to about one in ten, every decade.",
      viz="stodds"),
    S("million", "statement",
      "Not if. When.",
      title="NOT IF, WHEN", imgs=["clip:sunfull@14*0.5"]),

    # ==================== 6. WHY WE'D BE READY ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the good news. Unlike eighteen fifty nine, we'd see it coming. Telescopes that block out the Sun's disc watch every storm cloud leave, giving one to three days of notice.",
      viz="warning", vopt={"upto": 1}),
    S("payoff", "shot",
      "Then, a million and a half kilometres out, spacecraft sit between us and the Sun, and measure the cloud as it passes. They can tell if its field points south, fifteen to sixty minutes before it arrives.",
      viz="warning"),
    S("payoff", "shot",
      "With that warning, grid operators spread the load, switch lines, and keep spare capacity ready. Satellite operators raise orbits. Airlines move flights away from the poles.",
      viz="tonight"),
    S("payoff", "shot",
      "So, what if eighteen fifty nine hit tonight? The sky would put on the greatest show of your life. Maps and radios would stumble. Satellites would sink.",
      viz="ssrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "And the power grid would be in a race against the Sun, a race it has a real chance of winning, as long as we keep watching.",
      viz="ssrecap"),
    S("payoff", "statement",
      "If you ever see auroras where they don't belong, enjoy the view. Then charge your phone.",
      title="ENJOY THE VIEW", viz="ovalmap", vopt={"wide": True}),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """In September 1859 a storm from the Sun hit Earth so hard that auroras lit up the tropics and telegraph wires sparked. What if the same storm hit tonight, on a planet that runs on electricity?

Inside: Richard Carrington's flash (the first solar flare ever seen), the coronal mass ejection that crossed to Earth in 17.6 hours, the gold miners who made breakfast at midnight, the telegraph operators who sent messages on storm power alone, how Earth's magnetic shield opens, why GPS and radio stumble, the 38 Starlink satellites a small storm brought down in 2022, how storm currents reach transformers, the 1989 Quebec blackout, the July 2012 storm that missed us by about a week, the odds of the next one, and the warning chain from the Sun to L1 that gives us time to prepare.

Sources: NASA and NOAA Space Weather Prediction Center; Carrington (1859) and Hodgson (1859), Monthly Notices of the Royal Astronomical Society; Green & Boardsen (2006); Baker et al., Space Weather (2013); Riley, Space Weather (2012); US National Academies, "Severe Space Weather Events" (2008); Hydro-Quebec; SpaceX (Feb 2022). Numbers are rounded estimates. Footage: NASA (public domain)."""

TAGS = "#whatif #solarstorm #carrington #space #whatiflab"

THUMB = {
    "viz": ("ovalmap", {"wide": True}),
    "lines": [("THE 1859", "F4F7FB"), ("SOLAR STORM", "7DE3A0")],
    "sub": "What if it hit tonight?",
    "size": 120,
}
