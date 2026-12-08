# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You're Radioactive. 7,000 Atoms Inside You Go Off Every Second." (~10 min). Fri Jan 15 2027.

One self-relevant claim: your own body is measurably radioactive, about 7,000 decays a second, mostly from
potassium-40 (older than the Earth, forged in stars) and carbon-14 (made by cosmic rays). Then the radiation
raining in from space (muons, kept alive by relativity), and the one natural source that really matters for
health: radon gas in homes. Ends with the doses in perspective.

Facts (checked; rounded on screen):
- Body activity: potassium-40 ~3,850-4,300 Bq in an adult (Wikipedia "Potassium-40"; Health Physics Society
  "Are our bodies naturally radioactive?": ~4,200-5,000 Bq for 70 kg); carbon-14 ~3,100 Bq for 70 kg (HPS).
  Total ~7,000 a second, ~100 per kg of body mass. Body potassium ~0.2 % of mass (~140 g), carbon ~23 % (~16 kg).
- K-40: 0.0117 % of natural potassium (~1 atom in 8,500); half-life 1.248 billion years; 89.6 % beta-minus to
  calcium-40 (electron, 1.31 MeV max), 10.3 % electron capture to argon-40 followed by a 1.46 MeV gamma ray
  (Wikipedia "Potassium-40"). ~500 gamma rays a second in the body (HPS). Beta range in tissue: a few mm.
  Earth ~4.54 billion years -> 3.6 half-lives -> 2^-3.64 = 0.08 -> Earth began with ~12x today's K-40. Not
  produced in any significant amount on Earth today: it was made in stars before the Solar System formed.
- K-Ar / Ar-Ar dating: argon escapes molten lava, radiogenic Ar-40 accumulates once the rock solidifies (used to
  date the volcanic layers around early hominin fossils, e.g. Olduvai Gorge, 1961).
- Astronauts report light flashes with eyes closed, caused by cosmic rays crossing the eye (NASA, Apollo/ISS).
- EPA: radon levels can vary greatly from home to home, even next door.
- Whole-body counters measure body potassium from the escaping K-40 gamma rays (used to estimate lean mass).
- Bananas: rich in potassium, but the body holds its potassium level steady (homeostasis), so eating one doesn't
  raise your own radioactivity (HPS).
- Carbon-14: made in the upper atmosphere when cosmic-ray neutrons hit nitrogen-14; half-life 5,730 years.
- Muons at sea level: about 1 per cm^2 per minute (HyperPhysics / PDG). Muon lifetime 2.2 microseconds ->
  ~660 m at light speed without time dilation; produced ~15 km up; reach the ground because of relativistic
  time dilation (classic Rossi-Hall / Frisch-Smith result).
- Flights: ~0.035 mSv for a US coast-to-coast flight; two such flights ~ one chest X-ray (CDC "Air travel").
  EU Directive 2013/59/Euratom (Art. 35): operators must assess aircrew exposure to cosmic radiation.
- Radon: from uranium decay in rocks and soil; EPA: ~21,000 US lung cancer deaths a year, second leading cause of
  lung cancer, first among never-smokers; test homes, fix at 4 pCi/L (150 Bq/m^3) or more; mitigation = sub-slab
  suction (a pipe and a fan venting outside).
- Doses (NRC "Doses in our daily lives", CDC, HPS): chest X-ray 0.1 mSv; chest CT 7 mSv; natural background
  ~3 mSv a year in the US (half of the 6.2 mSv average); the body's own radionuclides ~0.3 mSv a year.
"""

TITLE = "You're Radioactive. 7,000 Atoms Inside You Go Off Every Second."
SLUG = "BeyondObvious_Youre_Radioactive"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "Seven Thousand a Second"),
    ("week",    "Made in a Dying Star"),
    ("year",    "The Rays That Leave You"),
    ("k1000",   "Rain from Space"),
    ("million", "The Gas Under Your Floor"),
    ("payoff",  "Should You Worry?"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "FFC23D", "33D1BF"),
    "week":    ("140e22", "FF9A5C", "FFC23D"),
    "year":    ("0f1030", "33D1BF", "FFC23D"),
    "k1000":   ("101236", "7FB8FF", "FFC23D"),
    "million": ("120e2a", "9CFFB0", "FFC23D"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "3D animation rendered in Blender for this film (procedural, no third-party assets)"
NASAV = "https://images-assets.nasa.gov/video/"
CLIPS = {
    # procedural Blender shots (terrain/bio.py -> lf_terrain.yml -> release lf-3d)
    "nucleus":  dict(url=LF3D + "bio_nucleus.mp4", credit=B3D),
    # NASA Goddard animation (public domain): a star explodes, its shell expands
    "supernova": dict(url=NASAV + "GSFC_20100126_Nova_m10547_SuperNova/GSFC_20100126_Nova_m10547_SuperNova~orig.mp4",
                      credit="NASA Goddard Space Flight Center (public domain)"),
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),   # NASA (public domain): the ISS over Earth at night
    "lava":    dict(url="https://usgs-ocapsv2-public-input-media.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/video/multimediaFile-2249.mp4",
                    ss=7.8, t=30, crop="iw*0.88:ih*0.88:iw*0.12:0",   # skip the title cards; crop drops the USGS corner bug
                    credit="Kilauea fissure 8 lava flows, 2018, U.S. Geological Survey / Hawaiian Volcano Observatory (public domain)"),
    "plane":    dict(url=NASAV + "GSFC_20151113_OLYMPEX_m12060_DC8_Chase/GSFC_20151113_OLYMPEX_m12060_DC8_Chase~orig.mp4",
                     credit="NASA (public domain)"),
    # filmed cloud chambers (Wikimedia Commons). Cloud Chamber.ogv (CC BY 3.0) carries burned-in captions along the
    # bottom and a letterbox: the crop keeps only the clean upper picture.
    "chamber":  dict(file="File:Cloud Chamber.ogv", ss=10, t=75, crop="iw*0.722:ih*0.722:iw*0.139:ih*0.108"),
    "wsetup":   dict(file="File:Wilson chamber.webm", ss=0, t=4),          # CC BY 4.0: the tank being set up
    "walpha":   dict(file="File:Wilson chamber.webm", ss=46, t=14),        # alpha tracks from a source, no caption
    # people (Wikimedia Commons, CC BY)
    "street":   dict(file="File:Walking in ALICANTE - Spain - 4K 60fps (UHD).webm", ss=600, t=90),
    # real cardiac MRI blood flow (Lund, BMC Medical Imaging 2011, CC BY 2.0), cropped clear of burned-in text
    "heart":    dict(file="File:Volume-Tracking-A-new-method-for-quantitative-assessment-and-visualization-of-intracardiac-blood-1471-2342-11-10-S3.ogv", crop="iw*0.4255:ih*0.4406:iw*0.0665:ih*0.1469"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", topic="bo_sponge", clip="sponge3d", at="2*0.8", title="THE MOST CROWDED PLACE IN YOUR HOME",
            line="Next Friday: the most crowded place in your home. It sits right next to your sink, and in places it's as packed with bacteria as poop.",
            card="Next Friday: The Most Crowded Place in Your Home")
COMMENT = "Your weight in kilograms times about a hundred: that's roughly how many atoms go off inside you every second. What's your number? 👇"

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Right now, inside your body, about seven thousand atoms are going off. Every single second. You are radioactive.",
      title="YOU ARE RADIOACTIVE", imgs=["clip:nucleus@3*0.8"]),
    S("cold", "shot",
      "Not in a science fiction way. Measurably. Put a sensitive enough detector next to you, and it will pick up rays coming out of your body.",
      viz="counter"),
    S("cold", "shot",
      "So is everyone around you. Your family, your friends, every person in this street.",
      imgs=["clip:street@14*0.8"]),
    S("cold", "statement",
      "Today: where it comes from, the part of you that was made in an exploding star, the radiation falling from the sky as you watch this, and the one source that really matters for your health.",
      title="SO WHERE DOES IT COME FROM?", imgs=["clip:chamber@4"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. SEVEN THOUSAND A SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with something you need for every heartbeat and every nerve signal: potassium. An adult body holds about a hundred and forty grams of it.",
      cap="About 140 g of potassium", imgs=["clip:heart@1"]),
    S("hour", "shot",
      "A tiny share of that potassium, about one atom in every eight and a half thousand, is a radioactive kind called potassium forty. Even so, that's enough for around four thousand of them to go off inside you every second.",
      viz="counter", vopt={"split": True}),
    S("hour", "shot",
      "Then there's carbon. You're almost a quarter carbon, around sixteen kilograms of it. A sliver of that is carbon fourteen, and it adds roughly three thousand more.",
      viz="counter", vopt={"split": True}),
    S("hour", "stat",
      "Together, about seven thousand radioactive atoms decaying inside you every second. That's more than half a billion a day.",
      num=7000, suffix="", title="atoms going off inside you every second", sub="more than half a billion a day",
      imgs=["clip:nucleus@6*0.7"]),
    S("hour", "equation",
      "Want your own number? Take your weight in kilograms, and multiply by a hundred. That's roughly how many atoms in you go off every second.",
      tex=r"$\mathrm{decays\ per\ second} \;\approx\; 100 \times \mathrm{your\ mass\ in\ kg}$",
      sub="try it: 70 kg is about 7,000 a second", eqw=1400, imgs=["clip:street@20*0.9"]),

    # ==================== 2. MADE IN A DYING STAR ====================
    S("hour", "shot",
      "By that rule, a newborn baby gives off a few hundred a second. A blue whale, well over ten million.",
      cap="About 100 a second per kilogram", imgs=["clip:street@44"]),
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So where did your potassium forty come from? Not from anything on Earth. Our planet isn't making any new potassium forty to speak of.",
      imgs=["clip:supernova@0*0.8"]),
    S("week", "shot",
      "It was forged inside giant stars, and blasted out when they exploded, long before the Sun was born. That dust ended up in the cloud that became our Solar System, and eventually, in you.",
      cap="Forged in stars that exploded before the Sun", imgs=["clip:supernova@2*0.6"]),
    S("week", "shot",
      "And it has been ticking down ever since. Potassium forty has a half-life of one and a quarter billion years. Every one and a quarter billion years, half of it is gone.",
      viz="halflife"),
    S("week", "shot",
      "Earth is about four and a half billion years old. That's more than three half-lives. So when Earth formed, it had about twelve times as much potassium forty as it does today.",
      viz="halflife"),
    S("week", "statement",
      "Which means every one of those four thousand flashes inside you, every second, is an atom older than the Earth, finally letting go.",
      title="EACH ONE IS OLDER THAN THE EARTH", imgs=["clip:nucleus@1*0.7"]),

    # ==================== 3. THE RAYS THAT LEAVE YOU ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So what actually happens when one of those atoms goes off? About nine times out of ten, a neutron in its nucleus turns into a proton and fires out an electron.",
      viz="decay", vopt={"branch": "beta"}),
    S("year", "shot",
      "That electron is called a beta particle. It's fast, but it only gets a few millimetres through your body before it stops, and its energy ends up as a tiny bit of warmth. The atom is now calcium.",
      viz="decay", vopt={"branch": "beta"}),
    S("year", "shot",
      "The other time in ten, the nucleus swallows one of its own electrons instead, becomes argon, and gives off a gamma ray. A gamma ray is light, far too energetic for your eyes to see, and it can fly straight out of your body.",
      viz="decay", vopt={"branch": "gamma"}),
    S("year", "shot",
      "About five hundred gamma rays are made inside you every second, and many of them escape. In a very real sense, you are glowing, in a kind of light no eye can see.",
      cap="About 500 gamma rays a second", imgs=["clip:nucleus@4*0.6"]),
    S("year", "shot",
      "Scientists use this. A whole-body counter, a sensitive detector in a shielded room, can measure the potassium inside you from the outside, just by catching the gamma rays you give off. It's one way to estimate how much muscle you have.",
      cap="Whole-body counters read your potassium", viz="counter"),
    S("year", "shot",
      "Geologists use potassium forty too. The argon it turns into is a gas, so it bubbles out of molten lava. Once the rock sets, the argon made by decaying potassium is trapped inside, building up like sand in an hourglass. It's how the fossils of some of our earliest human ancestors were dated.",
      cap="Potassium-argon dating", imgs=["clip:lava@2"]),
    S("year", "shot",
      "Those escaping gamma rays also mean the people next to you get a tiny dose from you, and you get one from them. Far too small to matter, but real.",
      imgs=["clip:street@40"]),
    S("year", "statement",
      "And bananas? They're famous for being radioactive, because they're rich in potassium. But eating one doesn't make you more radioactive. Your body keeps its potassium level steady, and simply gets rid of the extra.",
      title="BANANAS AREN'T THE PROBLEM", imgs=["bo radio bananas"]),

    # ==================== 4. RAIN FROM SPACE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Not all of your radiation comes from inside you. Some of it is falling from space, right now.",
      imgs=["clip:earthnight@20"]),
    S("k1000", "shot",
      "Cosmic rays, mostly protons flung across the galaxy by exploding stars and other violent events, slam into the top of our atmosphere and smash into atoms there, setting off showers of particles.",
      viz="shower"),
    S("k1000", "shot",
      "That's also where your carbon fourteen comes from. Particles from those showers turn nitrogen in the air into carbon fourteen. Plants take it in, and you eat it.",
      viz="c14"),
    S("k1000", "shot",
      "Some of the shower reaches the ground, as particles called muons. About one of them passes through every square centimetre each minute. That's roughly one through your thumbnail, every minute of your life.",
      viz="muons"),
    S("k1000", "shot",
      "Here's the strange part. A muon lives for only about two millionths of a second. Even at nearly the speed of light, that should carry it less than a kilometre. But they're made about fifteen kilometres up.",
      viz="muonrace"),
    S("k1000", "equation",
      "They make it because of Einstein. Moving that fast, a muon's clock runs slow, so from where we stand it lives long enough to reach the ground. Every muon passing through you is a small proof of relativity.",
      tex=r"$t_{\mathrm{ours}} \;=\; \gamma\, t_{\mathrm{muon}}$",
      sub="a fast muon's clock runs slow: it lives long enough to reach us", eqw=1100, viz="muonrace"),
    S("k1000", "shot",
      "You can even see them. In a cloud chamber, a box of chilled alcohol mist, every passing particle leaves a thin trail, like the contrail of a jet.",
      cap="A cloud chamber: real particle tracks", imgs=["clip:chamber@20"]),
    S("k1000", "statement",
      "You can build one yourself, with a clear box, dry ice and rubbing alcohol. Get an adult's help and wear gloves: dry ice is cold enough to burn.",
      title="TRY IT: BUILD A CLOUD CHAMBER", imgs=["clip:wsetup@0*0.8"]),
    S("k1000", "shot",
      "Up in space, astronauts don't even need a detector. Many have reported tiny flashes of light with their eyes closed: cosmic rays passing straight through their eyeballs.",
      cap="Astronauts see flashes", imgs=["clip:earthnight@6"]),
    S("k1000", "shot",
      "The higher you go, the less air there is above you to block cosmic rays. A flight across the United States gives you about a third of the dose of a chest X-ray.",
      cap="Coast to coast: about 0.035 mSv", imgs=["clip:plane@16"]),
    S("k1000", "shot",
      "That's why, in Europe, airlines have to keep track of how much cosmic radiation their pilots and cabin crew receive.",
      imgs=["clip:plane@30"]),

    # ==================== 5. THE GAS UNDER YOUR FLOOR ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "statement",
      "So far, nothing here is worth worrying about. But there is one natural source that really does matter.",
      title="THE ONE THAT MATTERS", imgs=["bo radio basement"]),
    S("million", "shot",
      "Rocks and soil everywhere contain traces of uranium. As it slowly decays, one of the things it turns into is a radioactive gas called radon. Radon seeps up out of the ground, and into buildings through cracks in floors and gaps around pipes.",
      viz="radon"),
    S("million", "shot",
      "Outdoors, it blows away. But in a closed-up basement or ground floor, it can build up. You can't see it, smell it, or taste it.",
      viz="radon"),
    S("million", "shot",
      "Breathe it in, and radon, and the atoms it decays into, can damage the cells lining your lungs.",
      cap="Radon decays inside the lungs", imgs=["clip:walpha@2*0.8"]),
    S("million", "stat",
      "In the United States, the Environmental Protection Agency estimates that radon causes about twenty-one thousand lung cancer deaths a year. It's the second biggest cause of lung cancer after smoking, and the biggest for people who have never smoked.",
      num=21000, suffix="", title="lung cancer deaths a year in the US", sub="US EPA estimate for radon",
      imgs=["bo radio basement"]),
    S("million", "shot",
      "Radon levels can be very different from one house to the next, even between next-door neighbours, because they depend on the ground right under each home. So the only way to know is to test.",
      cap="Even neighbours can differ", imgs=["bo radio basement"]),
    S("million", "statement",
      "Here's the good news: it's easy to check. A cheap radon test kit tells you the level in your home, and if it's high, it can be fixed.",
      title="TRY IT: TEST YOUR HOME FOR RADON", imgs=["bo radio test kit"]),
    S("million", "shot",
      "The usual fix is a pipe under the floor and a small fan that pulls the gas out and vents it above the roof.",
      viz="radon", vopt={"fix": True}),

    # ==================== 6. SHOULD YOU WORRY? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So let's put it all in perspective. Radiation dose is measured in millisieverts. The radiation from your own body gives you about a third of a millisievert a year.",
      viz="doses", vopt={"upto": 3}),
    S("payoff", "shot",
      "A chest X-ray is about a tenth of a millisievert. Natural background, from the ground, the air, space and your food, is about three a year. A chest CT scan, around seven.",
      viz="doses"),
    S("payoff", "shot",
      "Life on Earth has always been bathed in this, and your cells repair small amounts of damage all the time. Your own radioactivity is a faint, steady hum, not a hazard.",
      imgs=["clip:street@63*0.8"]),
    S("payoff", "statement",
      "So, are you radioactive? Absolutely. About seven thousand times a second.",
      title="7,000 TIMES A SECOND", imgs=["clip:nucleus@3*0.6"]),
    S("payoff", "shot",
      "And every time one of those potassium atoms lets go, it finishes a story that began in a star that exploded before the Sun was born.",
      imgs=["clip:supernova@1*0.7"]),
    S("payoff", "statement",
      "You're not just made of star stuff. Some of it is still going off.",
      title="SOME OF YOU IS STILL GOING OFF", imgs=["clip:nucleus@5*0.6"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """About 7,000 atoms inside your body decay every second. You are radioactive, and so is everyone around you. Most of it comes from potassium-40, atoms forged in stars that exploded before the Sun was born, and carbon-14, made by cosmic rays in the air.

Inside: why each decay inside you is older than the Earth, the gamma rays that leave your body (and how whole-body counters use them), why bananas aren't the problem, the muons raining through your thumbnail every minute and why they only reach us thanks to Einstein, how to see particle tracks in a cloud chamber, and the one natural source that really matters for your health: radon gas in homes, and how to test for it.

Sources: Health Physics Society ("Are our bodies naturally radioactive?"); US NRC ("Doses in our daily lives"); CDC (radiation and air travel); US EPA (health risk of radon); potassium-40 decay data. Figures are rounded."""

TAGS = "#radiation #physics #science #space #beyondobvious"

THUMB = {
    "img": "clip:nucleus@3*0.8",
    "lines": [("YOU'RE", "F4F7FB"), ("RADIOACTIVE", "FFC23D")],
    "sub": "7,000 atoms go off inside you every second",
    "size": 130,
}
