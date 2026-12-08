# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Your Kitchen Sponge Is as Crowded With Bacteria as Poop" (~9 min). Fri Jan 22 2027.

One self-relevant claim: the most crowded place in your home is the kitchen sponge. Why bacteria love it, who lives
there (a 2017 DNA census), how it compares with the bathroom, where the musty smell comes from, why cleaning it
can backfire (kill 99.99999 %, the survivors regrow), and the simple habit that works.

Facts (checked; rounded on screen):
- Cardinale, Kaiser, Lueders, Schnell & Egert, "Microbiome analysis and confocal microscopy of used kitchen sponges
  reveal massive colonization by Acinetobacter, Moraxella and Chryseobacterium species", Scientific Reports 7, 5791
  (2017), Furtwangen University / Giessen / Helmholtz Munich: 14 used sponges (28 samples), 454 pyrosequencing of
  16S rRNA genes + FISH-confocal microscopy; 362 OTUs; up to 5.4 x 10^10 cells per cm3 at heavily colonised spots;
  families Moraxellaceae 36.0 %, [Weeksellaceae] 21.9 %, Pseudomonadaceae 9.6 % of reads; second most abundant OTU
  (13.9 %) = Moraxella osloensis; 5 of the 10 most abundant OTUs closely related to risk-group-2 species
  (Acinetobacter johnsonii, A. pittii, A. ursingii, Chryseobacterium hominis, M. osloensis), 41.9 % of reads;
  regularly sanitised sponges (microwave / hot soapy water, as reported by users) did NOT have fewer bacteria
  (p = 0.78) and had relatively more of the M. osloensis- and C. hominis-related OTUs; the authors speculate
  M. osloensis may explain sponge odour (untested) and recommend replacing sponges regularly, e.g. weekly.
  Press release (idw, 19 Jul 2017): concentrations "one would normally only find in faecal samples".
- NSF International household germ study (2011): 22 families swabbed 30 items; coliform bacteria on more than 75 %
  of dish sponges/rags, 45 % of kitchen sinks, 32 % of countertops, 18 % of cutting boards; toothbrush holders 27 %,
  bathroom faucet handles 9 %. The kitchen, not the bathroom, was the germiest place.
- USDA ARS (Sharma, Mudd et al., 2007): sponges soaked 48 h in ground beef + growth medium (~20 million microbes per
  sponge). Microwave 1 min: 99.99999 % of bacteria killed; dishwasher with drying cycle: 99.9998 %; 10 % bleach
  (3 min), lemon juice or water: 37-87 %.
- University of Florida (Bitton et al., 2007): microwave sterilisation works, but sponges must be fully wet and
  contain no metal, or they can catch fire.
- Kubota et al., Applied and Environmental Microbiology 78:3317 (2012): Moraxella osloensis is primarily responsible
  for the malodour of laundry and can produce 4-methyl-3-hexenoic acid; it tolerates drying and UV better than
  E. coli in their tests.
- Sender, Fuchs & Milo, PLoS Biology (2016): ~3.8 x 10^13 bacteria in a reference adult; ~0.9 x 10^11 bacteria per
  gram of wet stool.
- World population ~8.2 billion (UN World Population Prospects 2024). 54 / 8.2 = 6.6 -> "more than six times", said
  only as "at that density, a sugar-cube-sized piece would hold..." (the paper measured local densities; it says an
  average over whole sponges remains to be assessed, and found ~10^7-10^9 culturable CFU per sponge).
- Paper abstract: bacteria concentrated "in internal cavities and on sponge surfaces, where biofilm-like structures
  occurred".
- Doubling every ~20 minutes = ideal lab conditions for fast bacteria such as E. coli; 7 h = 21 doublings = 2 million.
- Regrowth sketch (labelled as an illustration on screen): 10^11 x 10^-7 = 10^4 survivors; 10^4 x 2^23 = 8 x 10^10.
"""

TITLE = "Your Kitchen Sponge Is as Crowded With Bacteria as Poop"
SLUG = "BeyondObvious_Kitchen_Sponge"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Next to Your Sink"),
    ("hour",    "A Perfect Home"),
    ("week",    "The Census"),
    ("year",    "Kitchen Versus Bathroom"),
    ("k1000",   "That Smell"),
    ("million", "Can You Clean It?"),
    ("payoff",  "What Actually Works"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "FFC23D", "33D1BF"),
    "week":    ("140e22", "FF9A5C", "FFC23D"),
    "year":    ("0f1030", "7BE08A", "FFC23D"),
    "k1000":   ("101236", "FFC23D", "7FB8FF"),
    "million": ("120e2a", "C9A2FF", "FFC23D"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "3D animation rendered in Blender for this film (procedural, no third-party assets)"
MICRO = "iw*0.88:ih*0.88:iw*0.12:0"          # the Klepnev microscope clips carry a scale label bottom-left
CLIPS = {
    # procedural Blender shot (terrain/bio.py "sponge" -> lf_terrain.yml -> release lf-3d)
    "sponge3d": dict(url=LF3D + "bio_sponge.mp4", credit=B3D),
    # real bacteria under the microscope (Wikimedia Commons, CC BY 4.0)
    "bodo":     dict(file="File:Bodo bacteria and testate amoeba DSC 0978.webm"),
    "goop":     dict(file="File:Bacteria in goop DSC 6898.webm"),
    "river":    dict(file="File:Коломенское москва река бактерии — копия.webm", crop=MICRO),
    "kumis":    dict(file="File:Кумыс.webm", crop=MICRO),
    "eaters":   dict(file="File:Бактерии поедают чей-то труп.webm", crop=MICRO),
    # bacteria swarming under the microscope (PLoS Genetics 2016 supplement, CC BY 4.0): crop drops the time/scale labels
    "swarm":    dict(file="File:Genetic-Analysis-of-Collective-Motility-of-Paenibacillus-sp.-NAIST15-1-pgen.1006387.s015.ogv",
                     crop="iw:ih*0.84:0:0"),
    # hand washing (San Francisco Dept. of Public Health, CC BY 3.0): crop drops the letterbox bars
    "handwash": dict(file="File:20200303 - SFGovTV - SFDPH WASH HANDS ENGLISH.webm", crop="iw:ih*0.75:0:ih*0.125"),
    # a real dishwasher at work (Wikimedia Commons, CC BY 3.0)
    "dishwasher": dict(file="File:A small Dishwasher för the small household washes dirty dishes clean.webm"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", topic="bo_babymemory", clip="neurons", at="2*0.7", title="WHERE DID YOUR FIRST YEARS GO?",
            line="Next Friday: your brain recorded your first years of life. So why can't you remember a single moment of them?",
            card="Next Friday: Where Did Your First Years Go?")
COMMENT = 'Be honest: how old is the sponge next to your sink right now? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Somewhere in your kitchen, probably right next to the sink, is the most crowded place in your whole home. And it isn't crowded with people.",
      title="THE MOST CROWDED PLACE IN YOUR HOME", imgs=["clip:sponge3d@0*0.8"]),
    S("cold", "shot",
      "It's your kitchen sponge. When scientists in Germany looked inside used sponges, they counted up to fifty-four billion bacteria in a single cubic centimetre, in the most crowded spots.",
      viz="cube"),
    S("cold", "shot",
      "At that density, a piece the size of a sugar cube would hold more than six times as many bacteria as there are people on Earth.",
      viz="cube"),
    S("cold", "shot",
      "And when families swabbed their homes for a germ study, the sponge beat everything in the bathroom.",
      cap="Germier than the bathroom", imgs=["bo sponge kitchen sponge"]),
    S("cold", "shot",
      "We scrub our toilets with bleach. But the thing we use to clean our plates? Most of us barely give it a thought.",
      imgs=["bo sponge sink dishes"]),
    S("cold", "statement",
      "Today: why bacteria love your sponge so much, who exactly lives in there, where that smell comes from, why cleaning it can backfire, and the simple habit that actually works.",
      title="SO WHAT'S LIVING IN THERE?", imgs=["clip:river@5*0.8"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. A PERFECT HOME ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Think about what a bacterium needs to thrive: water, food, warmth, and somewhere to hold on. Now think about what a kitchen sponge is.",
      viz="home"),
    S("hour", "shot",
      "It stays wet for most of the day. Every plate you wipe feeds it crumbs, fat, sugar and juices. And it sits at room temperature, around the clock.",
      viz="home"),
    S("hour", "shot",
      "Inside, it's a maze. All those pores add up to a huge inner surface, full of sheltered corners where water lingers and microbes can settle in.",
      cap="A maze of pores", imgs=["clip:sponge3d@2*0.7"]),
    S("hour", "shot",
      "A sponge is built to soak up water. That's its whole job. Which also means it stays damp for hours after you've finished the dishes.",
      imgs=["bo sponge washing dishes"]),
    S("hour", "shot",
      "For a bacterium, that's a warm, damp apartment block, with free food delivered several times a day.",
      imgs=["bo sponge pores"]),
    S("hour", "shot",
      "And bacteria multiply fast. In ideal lab conditions, some kinds divide every twenty minutes. One becomes two, two become four, four become eight.",
      viz="double"),
    S("hour", "shot",
      "Keep that up for seven hours, and a single cell has turned into about two million.",
      imgs=["clip:swarm@2*0.8"]),
    S("hour", "equation",
      "That's exponential growth. The number of bacteria after a time t is the number you started with, times two, raised to t divided by the doubling time.",
      tex=r"$N(t) \;=\; N_0 \times 2^{\,t\,/\,T_d}$",
      sub="the starting number, doubled once every doubling time", eqw=1100, viz="double"),

    # ==================== 2. THE CENSUS ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So who actually lives in there? To find out, microbiologist Markus Egert and his team collected fourteen used sponges from ordinary households in southern Germany.",
      imgs=["bo sponge colourful"]),
    S("week", "shot",
      "They read the bacterial DNA inside them, and used glowing stains and a powerful microscope to see exactly where the bacteria sat.",
      cap="Real bacteria under a microscope", imgs=["clip:goop@0*0.8"]),
    S("week", "shot",
      "The bacteria weren't just sitting on the outside. They were packed along the walls of the sponge's hidden cavities, in dense, slimy clusters, like the beginnings of a biofilm.",
      imgs=["clip:sponge3d@5*0.7"]),
    S("week", "shot",
      "They found three hundred and sixty-two different kinds of bacteria.",
      viz="census"),
    S("week", "shot",
      "Most of them are tiny rods. Line up about a thousand of them end to end, and they'd barely stretch across a millimetre.",
      imgs=["clip:bodo@4*0.8"]),
    S("week", "shot",
      "And a few families ruled the place. One family, called Moraxellaceae, made up more than a third of all the DNA they read.",
      viz="census"),
    S("week", "shot",
      "Most of these microbes are harmless. But five of the ten most common kinds were close relatives of species that can cause infections, mostly in people whose immune systems are already weak.",
      viz="census", vopt={"top10": True}),
    S("week", "shot",
      "One of those groups, Acinetobacter, includes a germ that hospitals worry about. The ones in sponges were its cousins, not that hospital germ. But it tells you what kind of neighbourhood this is.",
      cap="Acinetobacter baumannii, a hospital germ (CDC)", imgs=["bo sponge acinetobacter"]),
    S("week", "shot",
      "Then there's how tightly they're packed. In the busiest spots, the sponge was in the same league as human stool, which holds about ninety billion bacteria per gram.",
      viz="dense"),
    S("week", "statement",
      "As the researchers put it, these are concentrations you'd normally only find in faecal samples. In the thing you use to clean your plates.",
      title="AS CROWDED AS A STOOL SAMPLE", imgs=["bo sponge pseudomonas"]),

    # ==================== 3. KITCHEN VERSUS BATHROOM ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "It isn't just one lab's finding. In 2011, the public health organisation NSF International asked twenty-two families to swab thirty everyday things around their homes.",
      imgs=["bo sponge sink dishes"]),
    S("year", "shot",
      "Most people expected the bathroom to come out worst. It didn't.",
      viz="swabs"),
    S("year", "shot",
      "More than three quarters of the dish sponges and rags carried coliform bacteria, a group used as a warning sign of contamination. The worst thing in the bathroom, the toothbrush holder, came in at twenty-seven percent.",
      viz="swabs"),
    S("year", "shot",
      "Many coliforms come from the guts of animals. So in a kitchen, they usually hint that juices from raw meat, soil from vegetables, or unwashed hands got there first.",
      imgs=["clip:eaters@20*0.8"]),
    S("year", "shot",
      "Why the kitchen? The bathroom gets scrubbed with disinfectant. The sponge gets used, squeezed, and left wet beside the sink, again and again.",
      imgs=["bo sponge washing dishes"]),
    S("year", "shot",
      "And every time you wipe the counter with it, you can spread whatever is living in it, across the place where you make your food.",
      imgs=["clip:river@30*0.8"]),

    # ==================== 4. THAT SMELL ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Then there's the smell. That sour, musty whiff of an old sponge, or of a towel that took too long to dry.",
      imgs=["bo sponge washing machine"]),
    S("k1000", "shot",
      "In 2012, researchers in Japan traced the musty smell of damp laundry to one main culprit: a bacterium called Moraxella osloensis. It can make a smelly molecule called four-methyl-three-hexenoic acid.",
      viz="smell"),
    S("k1000", "shot",
      "And it's tough. In their tests, it survived drying, and ultraviolet light, better than E. coli. That's why a towel can start to smell again the moment it gets damp.",
      viz="smell"),
    S("k1000", "statement",
      "Now guess which bacterium was the second most common one in the sponge study. Moraxella osloensis.",
      title="THE SMELL HAS A NAME", imgs=["clip:kumis@10*0.8"]),
    S("k1000", "shot",
      "The sponge researchers suggest it may be behind the smell of sponges too, especially ones that get cleaned now and then. They're careful to say that still has to be tested.",
      imgs=["clip:sponge3d@7*0.6"]),

    # ==================== 5. CAN YOU CLEAN IT? ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So can't you just clean your sponge? Lots of people pop it in the microwave, or boil it.",
      imgs=["bo sponge microwave"]),
    S("million", "shot",
      "And in the lab, that works. In 2007, US Department of Agriculture scientists soaked sponges in a nasty mix of ground beef and microbes, then tested different ways to clean them.",
      imgs=["clip:eaters@2*0.8"]),
    S("million", "shot",
      "One minute in the microwave killed ninety-nine point nine nine nine nine nine percent of the bacteria. A dishwasher with a drying cycle did almost as well.",
      cap="Microwave 99.99999%, dishwasher 99.9998%", imgs=["clip:dishwasher@8*0.9"]),
    S("million", "shot",
      "Soaking it in bleach for three minutes, or in lemon juice, did much worse. Those left anywhere from about a tenth to nearly two thirds of the bacteria alive.",
      cap="Bleach or lemon juice: 37 to 87% killed", imgs=["clip:kumis@40*0.8"]),
    S("million", "shot",
      "But in real kitchens, the German team found something surprising. Sponges their owners cleaned regularly didn't have fewer bacteria. And they had more of the smelly, potentially troublesome kinds.",
      imgs=["clip:river@20*0.8"]),
    S("million", "shot",
      "How can both be true? Because killing nearly everything isn't the same as killing everything.",
      viz="regrow"),
    S("million", "shot",
      "Say a sponge holds a hundred billion bacteria. Kill all but one in ten million, and about ten thousand survivors are left, sitting in a wet sponge full of food.",
      viz="regrow"),
    S("million", "equation",
      "If they double about once an hour, twenty-three doublings bring them back to where they started. That takes about a day.",
      tex=r"$10^{4} \times 2^{23} \;\approx\; 10^{11}$",
      sub="an illustration: survivors doubling about once an hour", eqw=1000, viz="regrow"),
    S("million", "shot",
      "And the survivors are the toughest ones. So cleaning a sponge again and again may slowly tip it toward the bacteria that are hardest to kill.",
      cap="A biofilm: bacteria glued together", imgs=["bo sponge biofilm", "clip:swarm@10*0.8"]),

    # ==================== 6. WHAT ACTUALLY WORKS ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So what should you do? The researchers' own advice is simple: replace your kitchen sponge regularly. About once a week.",
      viz="fixes", vopt={"upto": 1}),
    S("payoff", "shot",
      "In between, squeeze it out and let it dry. Bacteria need water to grow, so a dry sponge is a far worse home.",
      viz="fixes", vopt={"upto": 2}),
    S("payoff", "shot",
      "If you do clean it, run it through the dishwasher with a drying cycle. And only ever microwave a sponge that's soaking wet, with no metal in it. A dry one can catch fire.",
      viz="fixes", vopt={"upto": 4}),
    S("payoff", "shot",
      "Wipe up raw meat juices with a paper towel, and don't use the sponge on your counters. You'd only be spreading it around.",
      viz="fixes"),
    S("payoff", "shot",
      "And wash your hands after handling raw meat, before you reach for the sponge. Whatever is on your hands ends up in there too.",
      imgs=["clip:handwash@20*0.9"]),
    S("payoff", "statement",
      "Try it tonight: smell your sponge. If it's musty, you now know who's making that smell. And it's probably time for a new one.",
      title="TRY IT: THE SNIFF TEST", imgs=["bo sponge kitchen sponge"]),
    S("payoff", "shot",
      "And keep it in perspective. Your own body carries about thirty-eight trillion bacteria, and most microbes are harmless, or even helpful. For most healthy people, the risk from a sponge is small. It's just easy to make it smaller.",
      imgs=["clip:bodo@20*0.8"]),
    S("payoff", "statement",
      "So the dirtiest thing in your kitchen isn't hiding. It's the thing you clean with.",
      title="IT'S THE THING YOU CLEAN WITH", imgs=["clip:sponge3d@4*0.7"]),
    S("payoff", "statement",
      "Swap it every week, and let it dry. Its billions of residents will have to find somewhere else to live.",
      title="SWAP IT. DRY IT.", imgs=["clip:sponge3d@8*0.6"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """In the most crowded spots of a used kitchen sponge, scientists counted up to 54 billion bacteria per cubic centimetre, concentrations they say you'd normally only find in faecal samples. At that density, a piece the size of a sugar cube would hold more than six times as many bacteria as there are people on Earth.

Inside: why a sponge is the perfect home for bacteria, the 2017 DNA census of 14 used sponges (362 kinds of bacteria), why the kitchen beat the bathroom in a household germ study, the bacterium behind the musty smell of sponges and damp towels, why microwaving a sponge kills 99.99999% of its bacteria and still doesn't keep it clean, and the simple habit that actually works.

Sources: Cardinale et al., Scientific Reports (2017); NSF International household germ study (2011); USDA Agricultural Research Service (2007); University of Florida (2007); Kubota et al., Applied and Environmental Microbiology (2012); Sender, Fuchs & Milo, PLoS Biology (2016). Figures are rounded."""

TAGS = "#microbiology #bacteria #science #kitchen #beyondobvious"

THUMB = {
    "img": "clip:sponge3d@3*0.8",
    "lines": [("AS CROWDED", "F4F7FB"), ("AS POOP", "FFC23D")],
    "sub": "what scientists found inside used kitchen sponges",
    "size": 130,
}
