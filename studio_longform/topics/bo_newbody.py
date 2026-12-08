# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Atomic Bombs Left a Time Stamp in Your Cells" (~11 min). Publishes Fri Jan 1 2027.

One self-relevant claim: the popular line that you get a brand-new body every seven years is a myth.
Most of you is younger than you, but some of your cells are exactly as old as you are and are never
replaced, and we know because Cold War bomb tests left a time stamp in the DNA of every cell.

Facts (checked; rounded on screen):
- Turnover: ~330 billion cells replaced per day (~3.8 million per second, ~1% of all cells), ~80 g of cells a day; by number ~90%
  are blood cells, gut lining epithelium is replaced every few days (Sender & Milo, Nature Medicine 2021;
  Weizmann summary). Red blood cells live ~120 days. Outer skin layer turns over in roughly a month.
- Bomb pulse: above-ground nuclear tests (mostly 1955-1963) nearly doubled carbon-14 in the air of the
  northern hemisphere by 1963-64; the 1963 Limited Test Ban Treaty stopped them; since then the level has
  fallen back almost to the pre-test level as the carbon mixed into oceans and plants (Hua et al.).
- Living things take up carbon from the air through plants and food; a cell's DNA keeps the carbon-14 level
  of the year the cell was made (DNA is not replaced while the cell lives). Measured by accelerator mass
  spectrometry (Spalding, Bhardwaj, Buchholz, Druid, Frisen, Cell 2005, Karolinska Institute).
- Tooth enamel forms in childhood and is never renewed; its carbon-14 dates a person's birth year to within
  about 1.6 years (Spalding et al., Nature 2005) - used to identify unknown remains.
- Fat cells: ~10% renewed each year, average age ~10 years, whatever the body weight; losing weight shrinks
  fat cells, it doesn't remove them (Spalding et al., Nature 2008; PBS NOVA).
- Neocortex neurons are as old as the person (Bhardwaj et al., PNAS 2006). Olfactory bulb neurons are not
  replaced in adults (Bergmann et al., Neuron 2012). Cerebellum cells ~3 years younger than the person
  (Spalding 2005).
- Eye lens core: lens crystallin proteins made before birth, no carbon turnover through life (Lynnerup et al.,
  PLoS ONE 2008).
- Egg cells: a girl is born with all the egg cells she will ever have (formed before birth).
- Heart muscle cells: renewal ~1% a year at 25 falling to ~0.45% at 75; fewer than half are ever exchanged
  in a lifetime (Bergmann et al., Science 2009).
- Hippocampus: ~700 new neurons a day (Spalding et al., Cell 2013); still debated (Sorrells 2018 vs
  Boldrini 2018, Moreno-Jimenez 2019).
- Skeleton is remodelled roughly every ten years.
- Average age of the cells in an adult body: perhaps seven to ten years (Frisen, 2005, as reported).
- Body water is swapped over in weeks (biological half-life of water ~7-14 days).
"""

TITLE = "Atomic Bombs Left a Time Stamp in Your Cells"
SLUG = "BeyondObvious_Atomic_Time_Stamp"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "Four Million a Second"),
    ("week",    "The Bomb Clock"),
    ("year",    "Dating Your Cells"),
    ("k1000",   "Cells as Old as You"),
    ("million", "The Slow Lane"),
    ("payoff",  "So, How Old Are You?"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "FF7A5C", "FFC23D"),
    "week":    ("120e2a", "FFC23D", "FF7A5C"),
    "year":    ("0f1030", "33D1BF", "FFC23D"),
    "k1000":   ("101236", "7FB8FF", "FFC23D"),
    "million": ("140e22", "FF9A7A", "FFC23D"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "3D animation rendered in Blender for this film (procedural, no third-party assets)"
CLIPS = {
    # atmospheric nuclear tests (US Department of Energy films, public domain)
    "bomb":     dict(file="File:Ivy Mike test.ogv"),
    "upshot":   dict(file="File:Operation Upshot test.ogv"),
    "baker":    dict(file="File:Baker Shot.ogv"),
    # inside the body: procedural Blender shots (terrain/bio.py -> lf_terrain.yml -> release lf-3d)
    "mitosis":  dict(url=LF3D + "bio_divide.mp4", credit=B3D),
    "dna":      dict(url=LF3D + "bio_dna.mp4", credit=B3D),
    "neurons":  dict(url=LF3D + "bio_neurons.mp4", credit=B3D),
    "flow":     dict(url=LF3D + "bio_blood.mp4", credit=B3D),
    # filmed
    "blood":    dict(file="File:Blood on 1000x Microscope HD 1080p.ogv", ss=20, t=60),
    # crowd/plants Commons clips dropped: Commons throttles the runners (429); street + wheat are mirrored on lf-clips
    "street":   dict(file="File:Walking in ALICANTE - Spain - 4K 60fps (UHD).webm", ss=600, t=90),   # Burger King sign 6-12 s, chemist logo 79 s+: use 13-35 / 40-60 / 62-76 only
    "wheat":    dict(file="File:Harvest (20180715-FPAC-KLS-0001).webm"),
    "river":    dict(file="File:Wallowa River (34433117525).webm"),
    # real cardiac MRI blood-flow (Lund, BMC Medical Imaging 2011, CC BY 2.0) - crops keep out the burned-in
    # time code (top-left), velocity legend (bottom-left) and lab caption (bottom)
    "heart":     dict(file="File:Volume-Tracking-A-new-method-for-quantitative-assessment-and-visualization-of-intracardiac-blood-1471-2342-11-10-S3.ogv", crop="iw*0.4255:ih*0.4406:iw*0.0665:ih*0.1469"),
    "heartflow": dict(file="File:Volume-Tracking-A-new-method-for-quantitative-assessment-and-visualization-of-intracardiac-blood-1471-2342-11-10-S3.ogv", crop="iw*0.4255:ih*0.4406:iw*0.5319:ih*0.1836"),
    # real diffusion-MRI whole-brain network (PLoS ONE 2007, CC BY)
    "brainnet":  dict(file="File:Mapping-Human-Whole-Brain-Structural-Networks-with-Diffusion-MRI-pone.0000597.s005.ogv", crop="iw:ih*0.562:0:ih*0.219"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", topic="bo_vision", clip="eye", at="2*0.8", title="YOU'RE BLIND FOR AN HOUR A DAY",
            line="Next Friday: you go blind for more than an hour every day, and your brain covers it up so well that you have never noticed.",
            card="Next Friday: You're Blind for an Hour Every Day")
COMMENT = 'Which surprised you more: that most of you is newer than you are, or that some of your cells are exactly as old as you? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "There is a time stamp inside almost every cell of your body. It was put there by atomic bombs.",
      title="A TIME STAMP FROM ATOMIC BOMBS", imgs=["clip:bomb@3"]),
    S("cold", "shot",
      "Cold War bomb tests changed the air your food grew in, and your cells kept a record of it. Scientists have learned to read that record, and it tells them exactly how old your cells are.",
      cap="Your cells kept a record", imgs=["clip:mitosis@1*0.8"]),
    S("cold", "shot",
      "And what they found busts one of the most repeated claims about your body: that every seven years, every cell in you is replaced and you get a brand new you.",
      cap="A new body every 7 years?", imgs=["clip:street@14*0.8"]),
    S("cold", "statement",
      "It isn't true. Some of your cells are exactly as old as you are. They were made before you were born, and they will never be replaced.",
      title="SOME OF YOUR CELLS ARE AS OLD AS YOU", imgs=["bo eye iris macro"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. FOUR MILLION A SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, let's give the myth its due. Your body really is rebuilding itself, all the time, at a speed that's hard to picture.",
      imgs=["clip:mitosis@0*0.8"]),
    S("hour", "stat",
      "Every single day, about three hundred and thirty billion of your cells die and are replaced. That's nearly four million every second.",
      num=330, suffix=" BILLION", title="cells replaced every day", sub="about 4 million every second", imgs=["clip:flow@0*0.8"]),
    S("hour", "shot",
      "Put them all on a scale and that's about eighty grams of brand new cells every day, roughly the weight of a small apple. Most of that weight is blood and gut lining.",
      cap="About 80 grams of new cells a day", imgs=["clip:blood@2*0.8"]),
    S("hour", "statement",
      "Try it now. Read this sentence slowly, out loud. In the time it took, more than ten million of your cells were replaced.",
      title="TRY IT: READ THIS OUT LOUD", imgs=["clip:mitosis@3*0.7"]),
    S("hour", "shot",
      "Most of them are blood cells. A red blood cell squeezes through your vessels for about four months, then it's broken down and recycled.",
      cap="Red blood cells: about 4 months", imgs=["clip:blood@6", "clip:flow@4*0.8"]),
    S("hour", "shot",
      "The lining of your gut takes a beating from everything you eat, so it's replaced every few days.",
      cap="Gut lining: every few days", imgs=["small intestine villi microscope"]),
    S("hour", "shot",
      "And the outer layer of your skin flakes away and grows back in roughly a month.",
      cap="Outer skin: about a month", imgs=["skin cells microscope"]),
    S("hour", "statement",
      "So the myth sounds reasonable. But nobody had ever actually measured how old your cells are. Because how would you even do that?",
      title="HOW OLD IS A CELL?", imgs=["clip:flow@2*0.7"]),

    # ==================== 2. THE BOMB CLOCK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "The answer begins in the nineteen fifties, in the middle of the Cold War, when the United States and the Soviet Union were testing nuclear weapons out in the open air.",
      cap="Above-ground tests, 1955 to 1963", imgs=["clip:upshot@0*0.8"]),
    S("week", "shot",
      "Hundreds of bombs were set off in the atmosphere. And every blast flooded the sky with neutrons, which turned ordinary nitrogen in the air into a rare kind of carbon: carbon fourteen.",
      cap="Neutrons turn nitrogen into carbon-14", imgs=["clip:baker@4*0.8"]),
    S("week", "shot",
      "By nineteen sixty-three, the amount of carbon fourteen in the air had nearly doubled. Then the Test Ban Treaty stopped the open-air tests, and the level began a slow fall that has lasted sixty years.",
      viz="pulse"),
    S("week", "shot",
      "That carbon didn't stay in the sky. The winds spread it around the planet in months, and plants breathed it in, the way they breathe in all carbon.",
      cap="Plants take in carbon from the air", imgs=["clip:wheat@20"]),
    S("week", "shot",
      "From the plants it went into the animals that ate them, and into the bread, the rice, the milk and the meat on your table. Which means it went into you.",
      imgs=["clip:wheat@0"]),
    S("week", "equation",
      "And here's the key. When a cell is born, it builds its DNA from that food, and then it keeps that DNA for its whole life. So the carbon fourteen in a cell's DNA matches the air in the year the cell was made.",
      tex=r"$^{14}\mathrm{C}_{\,\mathrm{DNA}} \;=\; {}^{14}\mathrm{C}_{\,\mathrm{air}}\left(\text{year the cell was born}\right)$",
      sub="every cell carries a time stamp", eqw=1500, imgs=["clip:dna@1*0.8"]),
    S("week", "shot",
      "Ordinary carbon dating works on things thousands of years old, and it can be off by decades. But the bomb spike was so sharp that it can date a cell to within a couple of years.",
      cap="Dated to within a couple of years", imgs=["clip:dna@4*0.8"]),
    S("week", "shot",
      "Every cell in your body is carrying a date stamp from the nuclear age. You just need a way to read it.",
      viz="pulse", vopt={"mark": 1985}),

    # ==================== 3. DATING YOUR CELLS ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "In two thousand and five, a team at the Karolinska Institute in Stockholm, led by the biologist Jonas Frisen, figured out how to read it.",
      cap="Karolinska Institute, Stockholm, 2005", imgs=["karolinska institute stockholm"]),
    S("year", "shot",
      "They pulled the DNA out of cells from different organs, and counted the carbon fourteen atoms in it, one by one, with a particle accelerator.",
      cap="Counting carbon-14 atoms in DNA", imgs=["accelerator mass spectrometer laboratory"]),
    S("year", "shot",
      "Then they read the date off the bomb curve. Too much carbon fourteen for the person's age, and the cell was young. Exactly the level from the year they were born, and the cell was as old as they were.",
      viz="pulse", vopt={"mark": 1972}),
    S("year", "shot",
      "The same trick even works on teeth. The enamel on your teeth forms in childhood and is never renewed, so it dates the year you were born to within about a year and a half. Forensic scientists now use it to identify unknown remains.",
      cap="Tooth enamel dates your birth year", imgs=["teeth dental x-ray"]),
    S("year", "shot",
      "Then came the surprises. Take fat. About one in ten of your fat cells is replaced each year, so the average fat cell in your body is around ten years old.",
      cap="Fat cells: about 10% replaced a year", viz="lifespans", vopt={"upto": 5}),
    S("year", "statement",
      "And here's the twist. When you lose weight, your fat cells don't go away. They shrink. The number stays almost the same, which is part of why weight comes back so easily.",
      title="FAT CELLS SHRINK. THEY DON'T LEAVE.", imgs=["clip:street@62*0.7"]),

    # ==================== 4. CELLS AS OLD AS YOU ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now the big one. The outer layer of your brain, the cortex, is where you think, plan and speak. When the team dated its neurons, the carbon matched the year each person was born.",
      cap="Cortex neurons: as old as you", imgs=["clip:neurons@0*0.8"]),
    S("k1000", "shot",
      "The neurons doing your thinking right now are the same ones you had as a baby. They are not replaced. They have to last you your whole life.",
      imgs=["clip:neurons@3*0.7"]),
    S("k1000", "shot",
      "The same goes for the part of your brain that handles smell. In adults, its neurons were not replaced at all.",
      cap="Smell neurons: not replaced", imgs=["clip:neurons@5*0.6"]),
    S("k1000", "statement",
      "Try it now. Look at something far away, then at your hand. The lens doing that focusing has a core that was made before you were born.",
      title="TRY IT: LOOK FAR, THEN NEAR", imgs=["human eye lens anatomy"]),
    S("k1000", "shot",
      "The proteins in the middle of your eye's lens are laid down in the womb, and they never get swapped out. In a very real sense, you are looking at this through something older than your birthday.",
      cap="Eye lens core: made before birth", imgs=["bo eye iris macro"]),
    S("k1000", "shot",
      "And if you were born female, every egg cell you will ever have was already there when you were born. Those cells are as old as you are, too.",
      cap="Egg cells: all present at birth", imgs=["bo newborn baby asleep"]),
    S("k1000", "stat",
      "So, seven years? For some of the most important cells you own, the honest answer is: never.",
      num=0, title="replacements in a lifetime", sub="cortex neurons and the core of your eye lens", imgs=["clip:neurons@2*0.6"]),

    # ==================== 5. THE SLOW LANE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Then there's the heart. For a long time, biologists believed heart muscle cells were never replaced either. The bomb clock showed they are. Just very, very slowly.",
      cap="Heart muscle: renewed, very slowly", imgs=["clip:heart@0*0.5"]),
    S("million", "equation",
      "At twenty-five, about one percent of your heart muscle cells are replaced each year. By seventy-five, it's less than half a percent. Over a whole life, fewer than half of them are ever exchanged.",
      tex=r"$\text{age }25:\ \approx 1\%\ \text{a year} \quad\longrightarrow\quad \text{age }75:\ \approx 0.45\%\ \text{a year}$",
      sub="fewer than half your heart cells are ever replaced", eqw=1600, imgs=["clip:heartflow@0*0.5"]),
    S("million", "shot",
      "So the heart beating in your chest right now is mostly the heart you were born with.",
      imgs=["clip:heart@2*0.6"]),
    S("million", "shot",
      "Your bones sit in the middle. Old bone is dissolved and new bone laid down all the time, and the whole skeleton is rebuilt roughly every ten years.",
      cap="Skeleton: rebuilt about every 10 years", imgs=["human skeleton x-ray"]),
    S("million", "shot",
      "And deep in the brain there's a part called the hippocampus, which helps form new memories. The bomb clock suggested it makes about seven hundred new neurons a day, even in old age.",
      cap="Hippocampus: ~700 new neurons a day?", imgs=["clip:neurons@6*0.6"]),
    S("million", "shot",
      "Other labs have looked for those new neurons and found very few, so scientists are still arguing about this one. It's a live question, and it matters for memory, ageing and disease.",
      imgs=["clip:brainnet@0*0.8"]),
    S("million", "shot",
      "Put it all together and the picture isn't one body renewed on a seven-year timer. It's a crowd of cells, living on completely different clocks.",
      viz="lifespans"),

    # ==================== 6. SO, HOW OLD ARE YOU? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "If you average every cell in an adult body, Frisen's team estimated the typical cell might be just seven to ten years old.",
      cap="Average adult cell: maybe 7 to 10 years old", imgs=["clip:street@24*0.8"]),
    S("payoff", "shot",
      "But an average hides everything interesting. Inside you, cells just a few days old sit right next to cells that are exactly as old as you are.",
      imgs=["clip:neurons@4*0.7"]),
    S("payoff", "statement",
      "So the myth gets the average roughly right, and everything else wrong. Most of you is younger than you. But not all of you.",
      title="MOSTLY YOUNGER THAN YOU. NOT ALL OF YOU.", imgs=["clip:mitosis@2*0.6"]),
    S("payoff", "shot",
      "Your atoms are a different story. Even your oldest cells swap their water and many of their molecules constantly. Most of the water in you right now wasn't in you a couple of months ago.",
      imgs=["clip:river@1"]),
    S("payoff", "shot",
      "You're a bit like a river. The water keeps changing, but the river keeps its shape and its name. Some of its stones, though, have been there from the very start.",
      imgs=["clip:river@8"]),
    S("payoff", "shot",
      "And here's the last twist. The bomb clock is running down. The carbon fourteen in the air has fallen almost back to where it was before the tests, so cells made today barely carry a stamp at all.",
      viz="pulse"),
    S("payoff", "shot",
      "Only the people alive in this window of history carry that time stamp so clearly in their cells. A scar from the most dangerous years of the twentieth century turned into one of biology's best clocks.",
      imgs=["clip:bomb@12"]),
    S("payoff", "statement",
      "So the next time someone says you get a whole new body every seven years, tell them to look you in the eye. Part of it is exactly as old as you.",
      title="LOOK THEM IN THE EYE", imgs=["human eye lens anatomy"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Cold War atomic bomb tests left a time stamp in the cells of your body, and reading it busted a famous myth: you do NOT get a brand-new body every seven years. Most of your cells are younger than you, but some are exactly as old as you are and are never replaced.

How fast your body really rebuilds itself (about 4 million cells a second), how the bomb pulse lets scientists date a cell, why tooth enamel can reveal your birth year, why fat cells shrink but don't leave, the brain cells and the eye-lens core that last your whole life, how slowly your heart renews, the open debate about new neurons, and why the bomb clock is running out.

Research: Spalding, Bhardwaj, Buchholz, Druid & Frisen (Cell 2005); Spalding et al. (Nature 2005, Nature 2008, Cell 2013); Bhardwaj et al. (PNAS 2006); Bergmann et al. (Science 2009; Neuron 2012); Lynnerup et al. (PLoS ONE 2008); Sender & Milo (Nature Medicine 2021). Figures are rounded."""

TAGS = "#biology #science #cells #nuclear #carbon14 #beyondobvious"

THUMB = {
    "img": "clip:bomb@3",
    "lines": [("A BOMB'S TIME STAMP", "F4F7FB"), ("IS IN YOUR CELLS", "FFC23D")],
    "sub": "And some of them are as old as you",
    "size": 120,
}
