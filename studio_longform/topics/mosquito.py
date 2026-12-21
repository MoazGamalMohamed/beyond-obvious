# -*- coding: utf-8 -*-
"""What If Lab: "What If We Wiped Out Every Mosquito?" (long-form, ~9 min). Slot: Sun 18 Apr 2027.

Premise: tonight, every mosquito on Earth disappears. The film starts with the good news (the deadliest animal to
humans is gone, and with it most malaria and dengue), then asks who would miss them: fish and dragonfly larvae, birds
and bats, the Arctic tundra where they hatch in vast clouds, the caribou whose routes they push around, the plants
they pollinate. Then it asks whether we could really do it, and why scientists would rather remove a few dangerous
species than all of them. Visuals: lf_mosq.py drawings (viz=..., options in vopt={...}) and two NASA / Commons clips.

Fact notes (checked Dec 2026; rounded on screen):
- About 3,500 mosquito species are described; only a small share bite people. Only females drink blood (protein for
  their eggs); males and females both drink nectar and plant juices. A female can take up to about two to three times
  her own weight in blood (Aedes aegypti).
- Mosquitoes find people by the carbon dioxide we breathe out (sensed from ten metres or more), then body heat and
  skin odour at close range. Mosquito fossils in amber are about 99 million years old.
- Malaria (spread by some Anopheles species): WHO World Malaria Report 2024: about 263 million cases and about
  597,000 deaths in 2023; most deaths are young children in Africa. Dengue, Zika, yellow fever and chikungunya are
  spread mainly by Aedes aegypti; dengue reached a record of more than 14 million reported cases in 2024 (WHO).
  Mosquitoes are widely called the deadliest animal to humans (they kill far more people than any other animal).
- Ecology (Fang, Nature 2010, "A world without mosquitoes", and later reviews): larvae are food for fish, dragonfly
  nymphs and other aquatic animals; adults are eaten by birds, bats, spiders and dragonflies, but few predators rely
  on them alone. In the Arctic, huge mosquito emergences are an important summer food for migrating birds, and caribou
  change their routes and behaviour to escape them. Some mosquitoes pollinate flowers (e.g. Aedes mosquitoes and the
  blunt-leaf orchid Platanthera obtusata; Lahondere et al., PNAS 2020). Many ecologists expect other insects to fill
  most of the gap, but nobody is certain.
- Tools: Wolbachia-carrying Aedes aegypti released in Yogyakarta, Indonesia: 77 % fewer dengue cases and 86 % fewer
  dengue hospital admissions (Utarini et al., NEJM 2021). Gene drive in caged Anopheles gambiae (doublesex target):
  populations collapsed within about 7 to 11 generations (Kyrou et al., Nature Biotechnology 2018). Malaria vaccines
  RTS,S (2021) and R21 (2023) recommended by WHO.
- Panama: the French canal attempt (1881-1889) lost more than 20,000 workers (estimates ~22,000), mostly to yellow
  fever and malaria; the US effort (1904-1914) used Gorgas's mosquito control (draining, oiling, screening,
  covering water); yellow fever was gone from the zone by 1906; the canal opened in 1914.
- Toxorhynchites ('elephant mosquitoes') are large non-biting mosquitoes whose larvae eat other mosquito larvae.
- Gene drives spread by mating within a species (some spill-over to close sibling species is studied).
- Removing the few dozen species that spread most human disease, rather than all ~3,500, is the approach most
  researchers discuss.
"""

TITLE = "What If We Wiped Out Every Mosquito?"
SLUG = "WhatIfLab_If_We_Wiped_Out_Every_Mosquito"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Tonight"),
    ("hour",    "Meet the Mosquito"),
    ("week",    "The Deadliest Animal"),
    ("year",    "The Morning After"),
    ("k1000",   "Who Would Miss Them?"),
    ("million", "Could We Really Do It?"),
    ("payoff",  "The Smarter Way"),
]

PAL = {   # (deep bg tint, accent, accent2): night teal, warning red, leaf green
    "cold":    ("05090c", "FF6A5C", "9FE3C0"),
    "hour":    ("070b08", "9FE3C0", "FFD36B"),
    "week":    ("0c0606", "FF6A5C", "FFD36B"),
    "year":    ("05090c", "7DE3A0", "9FD8FF"),
    "k1000":   ("060a06", "B6E07A", "9FD8FF"),
    "million": ("0a0710", "B9A0FF", "FFD36B"),
    "payoff":  ("070a12", "9FD8FF", "7DE3A0"),
}

CLIPS = {   # public domain / CC0 only; same specs as earlier films so they come from the lf-clips mirror
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),                               # NASA, PD
    "marsh":      dict(file="File:Salt Marsh Tidal Creek Timelapse.webm"),
}

NEXT = dict(when="Next Sunday", title="WHAT IF THE AMAZON RAINFOREST VANISHED?",
            line="Next Sunday: what if the Amazon rainforest vanished? Its rain falls on farms thousands of kilometres away.",
            card="Next Sunday: What If the Amazon Rainforest Vanished?")
COMMENT = ("If you could remove just ONE animal species from Earth, which would you pick, and what do you think would "
           "go wrong? 👇")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, at midnight, every mosquito on Earth disappears. All of them. Every species, everywhere, at once.",
      title="EVERY MOSQUITO, GONE", viz="mq_swarm", vopt={"stage": 0}),
    S("cold", "shot",
      "No more buzzing in your ear at night. No more itchy bites. Sounds perfect, right?",
      viz="mq_swarm", vopt={"stage": 1}),
    S("cold", "shot",
      "And it would save hundreds of thousands of human lives every single year. Through the diseases they carry, mosquitoes kill more people than any other animal on the planet.",
      viz="mq_deadly", vopt={"upto": 1}),
    S("cold", "shot",
      "But mosquitoes have been here for around a hundred million years. They're tangled into the world in ways most of us never notice. So what would really happen?",
      imgs=["clip:earthnight@40"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. MEET THE MOSQUITO ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, there isn't one mosquito. There are about three and a half thousand species. And most of them never bite a human at all.",
      viz="mq_species"),
    S("hour", "shot",
      "Here's something most people don't know. Only the females bite. They need the protein in blood to make their eggs. The rest of the time, males and females both sip nectar from flowers.",
      viz="mq_female", vopt={"stage": 0}),
    S("hour", "shot",
      "A female can drink two or three times her own weight in blood. Imagine finishing a meal and weighing three times as much. And the itch afterwards? That's your body reacting to her spit, which stops your blood from clotting while she drinks.",
      viz="mq_female", vopt={"stage": 1}),
    S("hour", "shot",
      "And she finds you like a heat-seeking missile. She follows the carbon dioxide you breathe out from ten metres away or more, then homes in on your body heat and the smell of your skin.",
      viz="mq_hunt"),
    S("hour", "shot",
      "That high whine in your ear is her wings, beating hundreds of times every second. Males and females even adjust their buzz to match each other's before they mate. A love song, in a tiny buzz.",
      viz="mq_buzz"),

    # ==================== 2. THE DEADLIEST ANIMAL ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "The bite isn't the problem. The problem is what can ride along with it. Some mosquitoes carry tiny parasites and viruses from one person to the next.",
      viz="mq_carry"),
    S("week", "shot",
      "And they're perfect at spreading it, because a female bites again and again, every few days, for her whole life. Each bite can pick up a germ from one person and pass it to the next.",
      viz="mq_carry", vopt={"chain": True}),
    S("week", "shot",
      "The worst is malaria. Every year, there are about a quarter of a billion cases, and around six hundred thousand people die. Most of them are young children in Africa.",
      viz="mq_deadly", vopt={"upto": 2}),
    S("week", "shot",
      "Then there's dengue, sometimes called breakbone fever, plus Zika, yellow fever and more. In twenty twenty four, dengue hit a record, with more than fourteen million reported cases.",
      viz="mq_deadly", vopt={"upto": 3}),
    S("week", "shot",
      "Sharks kill about ten people a year. Snakes, around a hundred thousand. Mosquitoes, by carrying disease, kill far more than any other animal.",
      viz="mq_rank"),
    S("week", "shot",
      "Mosquitoes have even changed history. When France tried to dig the Panama Canal in the eighteen eighties, more than twenty thousand workers died, most of them from disease, much of it yellow fever and malaria. The project collapsed.",
      viz="mq_canal", vopt={"stage": 0}),
    S("week", "shot",
      "Years later, the United States tried again. This time, teams drained standing water, covered water barrels and screened windows. Yellow fever vanished from the canal zone, and the canal was finished in nineteen fourteen.",
      viz="mq_canal", vopt={"stage": 1}),

    # ==================== 3. THE MORNING AFTER ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So, back to midnight. Every mosquito vanishes. The first change you'd notice is quiet. Summer evenings outside without slapping your arms.",
      viz="mq_swarm", vopt={"stage": 2}),
    S("year", "shot",
      "The big change would come over the next months. Malaria spreads almost only through mosquito bites. With no mosquitoes, new infections would stop.",
      viz="mq_drop", vopt={"stage": 0}),
    S("year", "shot",
      "Within a few years, malaria could be almost gone, along with dengue, Zika and yellow fever. Hospitals in many tropical countries would suddenly have room to breathe.",
      viz="mq_drop", vopt={"stage": 1}),
    S("year", "shot",
      "Families who sleep under nets every night could finally put them away. Billions of dollars spent fighting these diseases each year could go to schools, roads and other medicine.",
      viz="mq_drop", vopt={"stage": 1}),
    S("year", "shot",
      "Over a decade, that could add up to millions of lives, many of them children who would grow up. That's the strongest argument for doing it. If you like big what-ifs, follow What If Lab. There's a new film every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", viz="mq_drop", vopt={"stage": 2}),

    # ==================== 4. WHO WOULD MISS THEM? ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now for the other side. Mosquitoes spend the first part of their lives as wriggling larvae in water. Ponds, marshes, puddles, even old tyres.",
      imgs=["clip:marsh@0"]),
    S("k1000", "shot",
      "Those larvae are food. Fish eat them. Dragonfly nymphs eat them. Frogs and their tadpoles eat them. One kind of fish is even called the mosquitofish.",
      viz="mq_food", vopt={"stage": 0}),
    S("k1000", "shot",
      "The adults are food too, for birds, bats, spiders and dragonflies. But for most of these hunters, mosquitoes are a snack, not the whole menu. They'd mostly switch to other insects.",
      viz="mq_food", vopt={"stage": 1}),
    S("k1000", "shot",
      "The place that would feel it most is the Arctic. Each summer, mosquitoes hatch from the melting tundra in clouds so thick they can darken the air.",
      viz="mq_arctic", vopt={"stage": 0}),
    S("k1000", "shot",
      "Millions of migrating birds fly north to raise their chicks on that feast. And herds of caribou change their routes to escape the biting swarms, which shapes where they trample and graze.",
      viz="mq_arctic", vopt={"stage": 1}),
    S("k1000", "shot",
      "Mosquitoes even pollinate flowers. Scientists have filmed them carrying pollen between orchids in northern forests, while they sip nectar.",
      viz="mq_orchid"),
    S("k1000", "shot",
      "And some mosquito larvae live only inside the water trapped in carnivorous pitcher plants, where they help break down the insects the plant has caught.",
      viz="mq_orchid", vopt={"pitcher": True}),
    S("k1000", "shot",
      "So would nature collapse? Many ecologists think other insects would fill most of the gap. But nobody knows for sure, and that uncertainty is the real danger.",
      viz="mq_web"),

    # ==================== 5. COULD WE REALLY DO IT? ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Spraying every swamp on Earth with poison is impossible, and it would kill plenty of other insects too.",
      viz="mq_tools", vopt={"upto": 0}),
    S("million", "shot",
      "Nature already has a mosquito hunter of its own: a giant mosquito that never bites anyone. Its larvae eat the larvae of other mosquitoes, including the ones that spread dengue. But it can't be everywhere. So scientists have been working on cleverer tools.",
      viz="mq_food", vopt={"stage": 2}),
    S("million", "shot",
      "One is a bacterium called Wolbachia. Put it inside the mosquito that spreads dengue, and the mosquito struggles to pass the virus on.",
      viz="mq_tools", vopt={"upto": 1}),
    S("million", "shot",
      "In a big trial in the city of Yogyakarta, in Indonesia, areas that got those mosquitoes had seventy seven percent fewer dengue cases, and eighty six percent fewer people in hospital.",
      viz="mq_trial"),
    S("million", "shot",
      "Another is a gene drive. It's a genetic change that spreads through a whole population, much faster than normal. One version stops female malaria mosquitoes from laying eggs.",
      viz="mq_tools", vopt={"upto": 2}),
    S("million", "shot",
      "In a lab, scientists released it into cages of malaria mosquitoes. Within about seven to eleven generations, the cage populations collapsed completely.",
      viz="mq_cage"),
    S("million", "shot",
      "And a gene drive spreads only through mating, so it mostly stays inside the one species it was built for. The other three thousand or so species would never even notice.",
      viz="mq_tools", vopt={"upto": 2}),
    S("million", "shot",
      "So the dream isn't fantasy anymore. But a gene drive released into the wild can't easily be called back. That's why it's being tested slowly, step by step.",
      viz="mq_tools", vopt={"upto": 3}),

    # ==================== 6. THE SMARTER WAY ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Here's the twist. We don't need to wipe out all three and a half thousand species. Most of the deaths come from a few dozen of them.",
      viz="mq_species", vopt={"few": True}),
    S("payoff", "shot",
      "Remove or tame just those, and you could stop most of the disease, while the harmless mosquitoes keep feeding fish, birds and Arctic chicks.",
      viz="mq_web", vopt={"few": True}),
    S("payoff", "shot",
      "Add vaccines, bed nets and medicines, and malaria could one day go the way of smallpox. Gone, not because we destroyed nature, but because we understood it.",
      imgs=["clip:earthnight@100"]),
    S("payoff", "shot",
      "So here's the whole story. Wipe out every mosquito, and you'd save hundreds of thousands of lives a year, and make life harder for fish, birds and the Arctic.",
      viz="mq_recap", vopt={"upto": 2}),
    S("payoff", "shot",
      "Most hunters would adapt, but nobody can promise it. The smarter plan is to target the handful of species that kill, and leave the rest alone.",
      viz="mq_recap"),
    S("payoff", "statement",
      "The deadliest animal on Earth weighs less than a grain of rice. Beating it doesn't take wiping out a whole family of insects. It takes knowing exactly which ones to stop.",
      title="TARGET THE KILLERS", viz="mq_swarm", vopt={"stage": 3}),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """Tonight, every mosquito on Earth disappears. Would that be wonderful, or a disaster?

Inside: the 3,500 species of mosquito and the few that bite us, why only females drink blood, how they find you, malaria and dengue (why mosquitoes are the deadliest animal to humans), what would happen to disease the morning after, who would miss them (fish, dragonflies, birds, bats, the Arctic tundra and its caribou, and the orchids they pollinate), the new tools that could get rid of the dangerous ones (Wolbachia and gene drives), and why targeting a few species beats wiping out all of them.

Sources: WHO World Malaria Report 2024; WHO dengue updates (2024); Fang, Nature (2010); Lahondere et al., PNAS (2020); Utarini et al., New England Journal of Medicine (2021); Kyrou et al., Nature Biotechnology (2018). Figures are rounded. Footage: NASA (public domain), Wikimedia Commons."""

TAGS = "#whatif #mosquito #malaria #nature #whatiflab"

THUMB = {
    "viz": ("mq_swarm", {"stage": 1, "shift": 380}),
    "lines": [("EVERY MOSQUITO", "F4F7FB"), ("GONE", "FF6A5C")],
    "sub": "Paradise, or disaster?",
    "size": 112,
}
