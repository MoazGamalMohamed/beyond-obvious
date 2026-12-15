# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You Are Made of Dead Stars" (~8.3 min). Fri Mar 5 2027.

The calcium in your bones and the iron in your blood are older than the Earth. They were made inside stars that
lived and died before the Sun existed. The film follows the atoms: hydrogen from the Big Bang, fusion in a star's
core, the carbon and oxygen of giant stars, the iron wall that ends a giant star's life, the explosion, the
supernovas people actually saw, and how the debris became a new cloud, a new Sun, the Earth and you.

Facts (checked Dec 15 2026; rounded on screen):
- Body composition by mass (adult, standard reference values): O ~65 %, C ~18 %, H ~10 %, N ~3 %, Ca ~1.5 %,
  P ~1 %, the rest ~1.5 %. About 7 x 10^27 atoms in a 70 kg person, about 62 % of them hydrogen by number.
- Hydrogen and helium (with a trace of lithium) were made in the first minutes after the Big Bang (Big Bang
  nucleosynthesis); essentially all heavier elements were made later in stars (Burbidge, Burbidge, Fowler & Hoyle
  1957; Johnson 2019, "Populating the periodic table", Science 363:474).
- The Sun fuses about 600 million tonnes of hydrogen per second (about 4 million tonnes become energy);
  core about 15 million degrees C; age about 4.6 billion years (NASA).
- Helium burning (triple-alpha) needs about 100 million K, in red giant cores; carbon + helium -> oxygen.
- Massive stars (above ~8 solar masses) build shells H, He, C, O/Ne, Si and an iron core; iron-56 sits at the top
  of the binding-energy-per-nucleon curve (Ni-62 is marginally higher; the curve is drawn schematically), so fusing
  iron absorbs energy. The core (~Earth-sized, ~1.4 solar masses) collapses in well under a second to a
  proto-neutron star ~20 km across; the rebound and neutrino heating drive the supernova (Woosley & Janka 2005).
- SN 1054: recorded by Chinese astronomers, visible in daylight for 23 days; its remnant is the Crab Nebula.
  SN 1572 (Tycho), SN 1604 (Kepler: the last supernova seen in the Milky Way with the naked eye).
  SN 1987A in the Large Magellanic Cloud (~168,000 light-years): ~two dozen neutrinos detected by Kamiokande-II,
  IMB and Baksan a few hours before the light was seen.
- Origins (Johnson 2019): carbon and nitrogen largely from dying low-mass stars (AGB stars, which puff off their
  outer layers as planetary nebulae); oxygen and calcium mainly from core-collapse supernovae; iron from both
  core-collapse and white-dwarf (type Ia) supernovae; gold and other r-process elements probably mostly from
  neutron star mergers (GW170817 kilonova, 2017), with other sources still debated.
- Adult body iron about 3-5 g (about 4 g), about two thirds in haemoglobin; each haemoglobin carries four haem
  groups, each with one iron atom that binds one O2. Body calcium about 1 kg, 99 % in bones and teeth.
- Supernova danger distance: roughly 50 light-years for ozone damage (NASA; Gehrels et al. 2003 give ~8 pc).
  Betelgeuse is about 550 light-years away (estimates ~500-700) and may explode within roughly 100,000 years.
"""

TITLE = "You Are Made of Dead Stars"
SLUG = "BeyondObvious_Made_of_Dead_Stars"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Older Than the Earth"),
    ("hour",    "What You're Made Of"),
    ("week",    "The Kitchen in a Star"),
    ("year",    "The Iron Wall"),
    ("k1000",   "The Explosion"),
    ("million", "From Stardust to You"),
    ("payoff",  "The Star in Your Blood"),
]

PAL = {   # Beyond Obvious: deep space, signal orange, signature yellow
    "cold":    ("07081a", "FF8A4C", "FFC23D"),
    "hour":    ("0a0c24", "73E0FF", "FFC23D"),
    "week":    ("140c14", "FFB347", "FF8A4C"),
    "year":    ("0e0e1e", "FFC23D", "73E0FF"),
    "k1000":   ("140a18", "FF6B5A", "FFC23D"),
    "million": ("0c1222", "C79BFF", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {
    # NASA public domain: SDO ultraviolet Sun (no on-screen text in this window) and a Goddard supernova animation.
    "sun": dict(url="http://images-assets.nasa.gov/video/GSFC_20160212_SDO_m12144_Year6/GSFC_20160212_SDO_m12144_Year6~orig.mp4", credit="NASA Goddard / Solar Dynamics Observatory (public domain)", ss=20.0, t=60.0),
    "nova": dict(url="http://images-assets.nasa.gov/video/GSFC_20100126_Nova_m10547_SuperNova/GSFC_20100126_Nova_m10547_SuperNova~orig.mp4", credit="NASA Goddard Space Flight Center (public domain)", ss=0.6, t=6.8),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: a pan of oil catches fire, and someone throws a cup of water on it. Why does it explode?",
            card="A new film every Friday")
COMMENT = "Which surprised you more: the iron in your blood or the gold in a ring? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Hold up your hand. The calcium in those bones, the iron in the blood moving through it. None of it was made on Earth. It's older than the Earth.",
      title="OLDER THAN THE EARTH", imgs=["clip:nova@4*0.5"]),
    S("cold", "shot",
      "It was made inside stars. Stars that lived for millions of years, ran out of fuel, and died, some of them in explosions you could see from the other side of a galaxy.",
      imgs=["stars crab nebula"]),
    S("cold", "shot",
      "Their ashes drifted through space for billions of years, until some of them ended up in a cloud of gas that collapsed into a new star, our Sun, and a little rocky planet next to it.",
      viz="newsun"),
    S("cold", "statement",
      "This isn't poetry. It's chemistry. You are made of dead stars, and today we're going to follow the atoms all the way.",
      title="YOU ARE MADE OF DEAD STARS", imgs=["clip:nova@1*0.4"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. WHAT YOU'RE MADE OF ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with you. If you sorted a human body into its elements, almost two thirds of the weight would be oxygen, most of it locked up in water.",
      viz="bodymix"),
    S("hour", "shot",
      "Then carbon, the backbone of every protein, fat and strand of DNA. Then hydrogen, nitrogen, calcium for your bones and phosphorus for your energy. Everything else together is just a pinch.",
      viz="bodymix"),
    S("hour", "shot",
      "Count the atoms instead of weighing them, and the number gets silly. A seven followed by twenty-seven zeros. That's more atoms in you than there are stars in the whole observable universe.",
      viz="atomcount"),
    S("hour", "shot",
      "Most of those atoms are hydrogen. And hydrogen is the one ingredient that didn't come from a star. It was made in the first few minutes after the Big Bang, about thirteen point eight billion years ago.",
      viz="atomcount"),
    S("hour", "shot",
      "So the hydrogen in the water you drank this morning is almost as old as the universe itself.",
      viz="bodymix", vopt={"origin": True}),
    S("hour", "shot",
      "But the Big Bang made almost nothing else. No carbon, no oxygen, no calcium, no iron. Every one of those had to be built later, one atom at a time.",
      viz="bodymix", vopt={"origin": True}),
    S("hour", "statement",
      "Leave out the hydrogen, and roughly nine tenths of your weight was made inside stars.",
      title="NINE TENTHS STARDUST", viz="bodymix", vopt={"origin": True}),

    # ==================== 2. THE KITCHEN IN A STAR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "A star is a giant ball of hydrogen, so heavy that its own gravity crushes the middle. At the centre of the Sun it's about fifteen million degrees.",
      imgs=["clip:sun@0*0.6"]),
    S("week", "shot",
      "At that heat and pressure, hydrogen nuclei slam into each other hard enough to stick. Four of them, through a few steps, become one helium nucleus. And a tiny bit of mass turns into a flash of energy.",
      viz="fusion"),
    S("week", "shot",
      "That's fusion, and it's what makes stars shine. The Sun does it on a scale that's hard to picture.",
      viz="fusion"),
    S("week", "shot",
      "Every single second, it turns about six hundred million tonnes of hydrogen into helium. It has been doing that for four point six billion years, and it's only about halfway through.",
      viz="sunburn"),
    S("week", "shot",
      "When a star runs low on hydrogen in its core, the core shrinks and heats up even more, to around a hundred million degrees. The star swells into a red giant. And now helium starts to fuse.",
      imgs=["clip:sun@30*0.6"]),
    S("week", "shot",
      "Three helium nuclei join to make carbon. Add one more helium, and you get oxygen. Those are the two heaviest ingredients in your body, made in the hearts of giant stars.",
      viz="triplealpha"),
    S("week", "statement",
      "A star is a kitchen. It starts with the simplest ingredient there is, and cooks it into the stuff of life.",
      title="A KITCHEN IN THE SKY", viz="triplealpha"),

    # ==================== 3. THE IRON WALL ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "A star like the Sun stops at carbon and oxygen. But stars more than about eight times heavier than the Sun keep going.",
      viz="onion", vopt={"upto": 3}),
    S("year", "shot",
      "Carbon fuses into neon and magnesium. Oxygen fuses into silicon. Silicon fuses into iron. The star ends up layered like an onion, with each shell burning a heavier fuel.",
      viz="onion"),
    S("year", "shot",
      "And each stage burns faster than the last. Hydrogen lasts millions of years. Silicon lasts about a day.",
      viz="onion"),
    S("year", "shot",
      "Then the star hits a wall. Here's why. Fusing light atoms together releases energy, and that energy is what holds the star up against its own gravity.",
      viz="ironwall"),
    S("year", "shot",
      "But iron's core is the most tightly bound there is, near the very top of this curve. Fusing iron doesn't release energy. It eats it.",
      viz="ironwall"),
    S("year", "shot",
      "So the iron piles up in the centre like ash. A ball of iron about the size of the Earth, but heavier than the Sun, with nothing left to hold it up.",
      viz="collapse", vopt={"stage": 1}),
    S("year", "statement",
      "Iron is the end of the line. When a giant star makes iron, it's already dying.",
      title="IRON IS THE END", viz="ironwall"),

    # ==================== 4. THE EXPLOSION ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "When the iron core gets too heavy, it gives way. In less than a second it falls in on itself, from the size of a planet to a ball about twenty kilometres across.",
      viz="collapse"),
    S("k1000", "shot",
      "The rest of the star comes crashing down onto that tiny, rock-hard core, and rebounds. A shock wave tears outward through all those layers, and the star explodes. A supernova.",
      imgs=["clip:nova@0*0.5"]),
    S("k1000", "shot",
      "For a few weeks, one dying star can outshine billions of ordinary ones. And the blast throws carbon, oxygen, calcium and iron out into space, at thousands of kilometres per second.",
      imgs=["stars cassiopeia a"]),
    S("k1000", "shot",
      "People have watched this happen. In the year ten fifty-four, Chinese astronomers recorded a new star so bright it was visible in daylight for twenty-three days. Its wreckage is still out there. We call it the Crab Nebula.",
      viz="sntimeline", vopt={"upto": 1}),
    S("k1000", "shot",
      "Tycho Brahe saw one in fifteen seventy-two, and Johannes Kepler saw another in sixteen oh four. That was the last one seen with the naked eye in our own galaxy.",
      viz="sntimeline", vopt={"upto": 3}),
    S("k1000", "shot",
      "Then in nineteen eighty-seven, a star blew up in a small galaxy next door to ours. Hours before anyone saw the light, detectors in Japan, the United States and Russia caught about two dozen ghostly particles called neutrinos, flying out of the collapsing core.",
      viz="sntimeline"),
    S("k1000", "shot",
      "That supernova is still glowing. Here it is today: a ring of gas lit up by the blast wave, one hundred and sixty-eight thousand light-years away.",
      imgs=["stars sn 1987a"]),
    S("k1000", "statement",
      "A supernova is how a giant star hands its atoms back to the galaxy.",
      title="THE GREAT GIVEAWAY", imgs=["stars crab nebula"]),

    # ==================== 5. FROM STARDUST TO YOU ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Not every star explodes. Stars like the Sun die gently. They puff off their outer layers into glowing shells of gas, and those shells carry carbon and nitrogen out into space.",
      imgs=["stars helix nebula"]),
    S("million", "shot",
      "So here's where your atoms came from. Hydrogen from the Big Bang. Carbon and nitrogen mostly from those gentle deaths. Oxygen and calcium mostly from exploding giant stars.",
      viz="origins", vopt={"upto": 3}),
    S("million", "shot",
      "Iron comes from explosions of both kinds, giant stars collapsing, and white dwarfs, the leftover cores of Sun-like stars, blowing themselves apart. And the gold in a ring probably came from something even wilder: two dead neutron stars smashing into each other.",
      viz="origins"),
    S("million", "shot",
      "All that debris mixes into the clouds of gas between the stars. Over billions of years, the galaxy gets a little richer in heavy atoms with every generation of stars that lives and dies.",
      imgs=["stars pillars of creation"]),
    S("million", "shot",
      "About four point six billion years ago, one of those clouds collapsed. Most of it became the Sun. A tiny bit of what was left over became the planets, including a small rocky one, made of the ashes of stars that died before it.",
      viz="newsun"),
    S("million", "shot",
      "If you like knowing where things really come from, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:sun@50*0.5"]),
    S("million", "statement",
      "Many different stars, from many different eras, went into the cloud that made you.",
      title="MANY STARS, ONE YOU", viz="origins"),

    # ==================== 6. THE STAR IN YOUR BLOOD ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Now look at your blood again. Each red blood cell is packed with a molecule called haemoglobin, and at the heart of each one sit four iron atoms. Each iron atom grabs one molecule of oxygen and carries it around your body.",
      viz="bloodiron"),
    S("payoff", "shot",
      "Altogether, an adult carries about four grams of iron, roughly the iron in one small nail. Every atom of it was made in an exploding star.",
      viz="bloodiron"),
    S("payoff", "shot",
      "And should we worry about the next explosion? A supernova would have to be within about fifty light-years to harm life on Earth. There's no star close enough that's about to go.",
      viz="safedist"),
    S("payoff", "shot",
      "The famous red star Betelgeuse, in Orion's shoulder, will explode some day, maybe within the next hundred thousand years. It's about ten times further away than the danger zone. When it goes, it'll be a show, bright enough to see in daylight, not a threat.",
      viz="safedist"),
    S("payoff", "shot",
      "So here's the whole story. Hydrogen from the Big Bang. Everything else cooked in the cores of stars, and scattered when they died.",
      viz="dsrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "Then gathered up again into a new star, a new planet, and eventually, into you. And one day, billions of years from now, your atoms will go back to space, and maybe into a star that hasn't been born yet.",
      viz="dsrecap"),
    S("payoff", "statement",
      "The iron in your blood once held up a star. Now it carries your next breath.",
      title="A STAR IN YOUR BLOOD", imgs=["clip:nova@3*0.4"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """The calcium in your bones and the iron in your blood are older than the Earth. They were made inside stars that died before the Sun was born.

Inside: what your body is made of (and why the hydrogen is from the Big Bang), how fusion in a star's core turns hydrogen into helium, carbon and oxygen, why iron is the end of the line for a giant star, what happens in the second the core collapses, the supernovas people actually saw (1054, 1572, 1604 and 1987A), where each kind of atom in you was made, how a cloud of star ashes became the Sun and the Earth, the four iron atoms in every haemoglobin molecule, and why Betelgeuse exploding would be a show, not a threat.

Sources: Burbidge, Burbidge, Fowler & Hoyle, Reviews of Modern Physics (1957); Johnson, "Populating the periodic table", Science (2019); Woosley & Janka, Nature Physics (2005); NASA (Sun, supernovas, SN 1987A); Gehrels et al., Astrophysical Journal (2003). Numbers are rounded. Footage and images: NASA, ESA, STScI and partners (Hubble, Chandra, Spitzer, SDO), public domain or used under their image-use policies."""

TAGS = "#space #stars #supernova #science #beyondobvious"

THUMB = {
    "img": "stars crab nebula",
    "lines": [("YOU ARE MADE", "F4F7FB"), ("OF DEAD STARS", "FFC23D")],
    "sub": "Where your atoms really came from.",
    "size": 112,
}
