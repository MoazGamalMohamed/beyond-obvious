# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Your Brain Recorded Your First Years. So Where Did They Go?" (~10 min). Fri Jan 29 2027.

One mystery everyone shares: nobody remembers being a baby (infantile amnesia). For a century the easy answer
was that a baby's brain can't record memories. A 2025 Yale fMRI study of awake infants shows the hippocampus
does encode single moments from about the first birthday. So the question becomes where those memories go:
a rewiring brain (new neurons), no words, no sense of self yet, and maybe memories that are stored but locked.

Facts (checked; rounded on screen):
- Yates, Ellis, Turk-Browne et al., Science, 20 March 2025 ("Hippocampal encoding of memories in human infants"):
  26 awake infants, 4 months to 2 years, fMRI while viewing new faces, objects and scenes; later a seen image next
  to a new one; longer looking at the seen one = recognition. Greater hippocampal activity at encoding predicted
  later recognition; strongest in infants older than ~12 months (about half the sample); in the posterior
  hippocampus, the part most tied to episodic memory in adults. Turk-Browne: infantile amnesia looks like a
  retrieval problem; he suspects the memories persist but are inaccessible (Yale News, 20 Mar 2025).
- Earlier work from the same lab: statistical learning (patterns across events) in the anterior hippocampus in
  infants as young as 3 months (Yale News; Ellis et al. 2021).
- Earliest memories typically ~3 to 3.5 years (APS release on Akhtar et al. 2018).
- Bauer & Larkina 2014 (Memory): events discussed at age 3; at 5-7 children recalled over 60 %, at 8-9 under
  40 %; adult-like forgetting from about age 7.
- Knickmeyer et al. 2008 (J Neurosci): total brain volume +101 % in year 1, +15 % in year 2; ~36 % of adult
  volume at 2-4 weeks, ~72 % at 1 year, ~83 % at 2 years.
- Akers et al. 2014 (Science, Frankland lab, Toronto): high hippocampal neurogenesis in infancy drives forgetting;
  infant mice forgot within ~a day (adults kept the memory for weeks); suppressing neurogenesis after learning let
  infant mice keep it; exercise (running) in adults boosted neurogenesis and increased forgetting.
- Guskjolen et al. 2018 (Current Biology, SickKids Toronto): engram cells tagged during infant learning; weeks
  later optogenetic reactivation recovered the "forgotten" memory (recovery in adults incomplete).
- Akhtar et al. 2018 (Psychological Science): 6,641 people; 38.6 % claimed a first memory from age 2 or
  younger, 893 from age 1 or younger; likely fictional, built from fragments plus photos / family stories
  (Conway's "large green pram" example).
- Simcock & Hayne 2002 (Psychological Science): 27-39-month-olds and the "magic shrinking machine"; 6 months to
  1 year later none used words they had not known at the time of the event.
- MacDonald, Uesiliana & Hayne 2000 (Memory): Maori adults (rich family oral tradition about the past) reported
  earlier earliest memories than Pakeha (NZ European) and Asian adults.
- Mirror self-recognition emerges around 18-24 months (classic rouge test).
- Hippocampus damage -> trouble forming new memories of events (patient H.M., textbook).
"""

TITLE = "Your Brain Recorded Your First Years. So Where Did They Go?"
SLUG = "BeyondObvious_Where_Did_Your_First_Years_Go"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Mystery"),
    ("hour",    "The Missing Years"),
    ("week",    "A Brain Under Construction"),
    ("year",    "Babies in the Scanner"),
    ("k1000",   "Lost or Locked?"),
    ("million", "Memories You Never Had"),
    ("payoff",  "What Stayed With You"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, soft rose for memory
    "cold":    ("0f1030", "FFC23D", "FF8FB1"),
    "hour":    ("0c1430", "7FC8FF", "FFC23D"),
    "week":    ("140e26", "FF8FB1", "FFC23D"),
    "year":    ("0f1030", "FFC23D", "7FC8FF"),
    "k1000":   ("101236", "8FE3B0", "FFC23D"),
    "million": ("120e2a", "C9A6FF", "FFC23D"),
    "payoff":  ("0c1430", "FFD24D", "FF8FB1"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "3D animation rendered in Blender for this film (procedural, no third-party assets)"
CLIPS = {
    # procedural Blender shot (terrain/bio.py -> lf_terrain.yml -> release lf-3d)
    "neurons":  dict(url=LF3D + "bio_neurons.mp4", credit=B3D),
    # babies (Wikimedia Commons)
    "baby":     dict(file="File:Serowe Baby-May2009.webm"),                               # CC BY 2.0, 26 s
    "newborn":  dict(file="File:New born baby - video.webm"),                             # CC BY 2.0, 29 s
    "sleep":    dict(file="File:Infantactivesleep.webm"),                                 # CC0, portrait 34 s
    "nicu":     dict(file="File:Neonatal Intensive Care Unit B-ROLL.ogv", ss=20, t=60),   # public domain
    # real brain MRI: 7 tesla scan of a human brain at 100 micron resolution (Edlow et al., CC0)
    "mri_cor":  dict(file="File:7 Tesla MRI of the ex vivo human brain at 100 micron resolution (100 micron MRI acquired FA25 coronal).webm", ss=10, t=60),
    "mri_ax":   dict(file="File:7 Tesla MRI of the ex vivo human brain at 100 micron resolution (100 micron MRI acquired FA25 axial).webm", ss=5, t=60),
    "mri_sag":  dict(file="File:7 Tesla MRI of the ex vivo human brain at 100 micron resolution (100 micron MRI acquired FA25 sagittal).webm", ss=5, t=60),
    # whole-brain wiring from diffusion MRI (PLoS ONE 2007, CC BY), cropped clear of the figure labels
    "brainnet": dict(file="File:Mapping-Human-Whole-Brain-Structural-Networks-with-Diffusion-MRI-pone.0000597.s005.ogv", crop="iw:ih*0.562:0:ih*0.219"),
    # children (Wikimedia Commons)
    "park":     dict(file="File:Dali-Girls-playing-20241229.webm"),                       # CC0, 31 s
    "beach":    dict(file="File:Playful Children with Sea Waves - New Digha Beach - East Midnapore 2015-05-03 9681.ogv"),  # CC BY 3.0
    "swing":    dict(file="File:Antique rope swing Kizhi 2022.webm"),                     # public domain, 17 s
    # the lab (Wikimedia Commons, CC BY 4.0)
    "mice":     dict(file="File:An-open-source-toolbox-for-automated-phenotyping-of-mice-in-behavioral-tasks-Movie3.ogv"),
    "calcium":  dict(file="File:Fast-Calcium-Imaging-with-Optical-Sectioning-via-HiLo-Microscopy-pone.0143681.s002.ogv"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: another everyday thing that isn't what it seems.",
            card="A new film every Friday")
COMMENT = "What's your earliest memory, and how old were you? Is there a photo of it? 👇"

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You were there for every second of your first three years. You learned to walk. You learned to talk. You learned your own name. And you remember none of it.",
      title="YOU REMEMBER NONE OF IT", imgs=["clip:baby@2*0.8"]),
    S("cold", "shot",
      "Think back as far as you can. For most people, the earliest memory lands somewhere around age three, maybe three and a half. Before that, a blank.",
      viz="missing"),
    S("cold", "shot",
      "Your first smile. Your first steps. Your first words. All of it happened, and all of it is gone.",
      viz="missing", vopt={"firsts": True}),
    S("cold", "shot",
      "For more than a century, the simplest explanation was that a baby's brain just couldn't record memories yet.",
      imgs=["clip:newborn@4*0.8"]),
    S("cold", "statement",
      "Then, in 2025, scientists at Yale put awake babies inside a brain scanner, and watched their memories form. Your brain did record those years. So where did they go?",
      title="SO WHERE DID THEY GO?", imgs=["clip:mri_sag@6*0.8"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE MISSING YEARS ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "This blank has a name: infantile amnesia. Sigmund Freud puzzled over it more than a hundred years ago, and it has puzzled scientists ever since.",
      imgs=["clip:sleep@4*0.8"]),
    S("hour", "shot",
      "Because babies are learning machines. In those first years they learn faces and voices, the sounds of a language, how things fall and roll, and how to get a laugh out of a grown-up.",
      imgs=["bo memory baby crawl"]),
    S("hour", "shot",
      "And toddlers clearly do remember things. A three-year-old can tell you all about a trip to the zoo.",
      imgs=["clip:park@3"]),
    S("hour", "shot",
      "Scientists followed this up. Mothers chatted with their three-year-olds about things they had done together, like a visit to the zoo, or the first day at preschool. Years later, the children were asked about those same events.",
      viz="recall"),
    S("hour", "shot",
      "At five to seven, they still recalled more than sixty percent of them. By eight or nine, fewer than forty percent were left.",
      viz="recall"),
    S("hour", "statement",
      "So toddlers do make memories. They just don't keep them. From around age seven, the earliest ones start slipping away for good.",
      title="THE BIG FORGETTING STARTS AROUND 7", imgs=["clip:swing@1"]),

    # ==================== 2. A BRAIN UNDER CONSTRUCTION ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "To see why, look at what a baby's brain is going through.",
      imgs=["clip:mri_cor@4*0.8"]),
    S("week", "shot",
      "In the first year of life, the brain doubles in size. By age two, it has reached more than four fifths of its adult volume.",
      viz="growth"),
    S("week", "shot",
      "Billions of nerve cells are wiring themselves up, making and pruning connections at a pace that never happens again.",
      imgs=["clip:neurons@2*0.8"]),
    S("week", "shot",
      "The key part for memory is the hippocampus, a curled structure tucked deep inside each side of the brain. Its name means seahorse, because of its shape.",
      viz="hippo"),
    S("week", "shot",
      "The hippocampus ties together the what, where and when of a moment, so it can be replayed later. People whose hippocampus is badly damaged struggle to form new memories of events.",
      viz="hippo"),
    S("week", "shot",
      "For a long time, many scientists suspected this part simply wasn't ready in babies, that a baby's brain couldn't save single moments at all.",
      imgs=["clip:brainnet@2*0.8"]),
    S("week", "statement",
      "But nobody could check. You can't ask a baby what it remembers. And getting a baby to lie still in a brain scanner seemed close to impossible.",
      title="HOW DO YOU ASK A BABY?", imgs=["clip:nicu@6"]),

    # ==================== 3. BABIES IN THE SCANNER ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "A team at Yale, led by neuroscientist Nick Turk-Browne, found a way. They scanned twenty-six babies, aged four months to two years, while they were wide awake.",
      viz="scanner"),
    S("year", "shot",
      "Each baby watched pictures on a screen, new faces, objects and scenes, one at a time, while the scanner tracked activity in the hippocampus.",
      viz="scanner"),
    S("year", "shot",
      "Then came the test. A little later, the baby saw one of those pictures again, next to a brand new one.",
      viz="scanner", vopt={"test": True}),
    S("year", "shot",
      "Babies tend to look longer at something they've seen before. So a longer look at the old picture means: I remember this.",
      viz="scanner", vopt={"test": True}),
    S("year", "shot",
      "Here's the result. When a baby's hippocampus was more active as it first saw a picture, the baby was more likely to recognise that picture later. Its brain was saving the moment.",
      viz="hippo", vopt={"part": "back"}),
    S("year", "shot",
      "And the activity was in the back of the hippocampus, the same part adults use to remember specific events.",
      viz="hippo", vopt={"part": "back"}),
    S("year", "shot",
      "The effect was clearest in babies older than about one. But it was there.",
      viz="ages"),
    S("year", "statement",
      "So by around their first birthday, babies are already recording single moments. The recorder works. The problem comes later.",
      title="THE RECORDER WORKS", imgs=["clip:baby@12*0.8"]),
    S("year", "shot",
      "The same lab had found something else. Babies as young as three months use the front of the hippocampus to pick up patterns, things that tend to go together, over and over.",
      viz="hippo", vopt={"part": "front"}),
    S("year", "shot",
      "That kind of learning doesn't need you to remember any single day. It's how a baby learns what a face looks like, or what a cup is for.",
      imgs=["bo memory baby crawl"]),

    # ==================== 4. LOST OR LOCKED? ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So if babies make memories, why can't we get them back? One big clue comes from mice.",
      imgs=["clip:mice@2"]),
    S("k1000", "shot",
      "Young mice forget fast, just like us. Teach an infant mouse something, and within about a day it's gone. An adult mouse would remember it for weeks.",
      imgs=["clip:mice@10"]),
    S("k1000", "shot",
      "In 2014, a team in Toronto showed one reason why. A young hippocampus keeps making brand new neurons. As those new cells wire into existing circuits, they can scramble the connections that held older memories.",
      viz="rewire"),
    S("k1000", "shot",
      "When the researchers slowed the birth of new neurons in infant mice, the mice held on to their memories longer. And when adult mice made more new neurons, from running on a wheel, they forgot more.",
      viz="rewire"),
    S("k1000", "shot",
      "So the memory may still be in there. It's the path to it that got rewired.",
      imgs=["clip:calcium@0*0.5"]),
    S("k1000", "shot",
      "In 2018, the same group went further. While infant mice learned something, the brain cells that were active got tagged, so that later they could be switched on with light.",
      viz="rewire", vopt={"light": True}),
    S("k1000", "shot",
      "Weeks later, long after the mice had forgotten, the team shone light on those cells. And the mice acted as if they remembered.",
      viz="rewire", vopt={"light": True}),
    S("k1000", "statement",
      "The memory hadn't vanished. It had lost its way back in.",
      title="FORGOTTEN, BUT NOT GONE", imgs=["clip:neurons@6*0.6"]),
    S("k1000", "shot",
      "That's what the Yale team suspects happens in us, too: the memories may persist, but we can no longer reach them. In people, that isn't proven yet. Some may never be saved for good, and some may be locked away.",
      viz="fates", vopt={"pick": "locked"}),
    S("k1000", "shot",
      "The Yale team is now testing that idea with home videos filmed from a baby's own point of view. Early, still unpublished hints suggest some baby memories last into the preschool years, before they fade.",
      imgs=["clip:park@20"]),

    # ==================== 5. MEMORIES YOU NEVER HAD ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "And then there are the people who say they do remember being a baby.",
      imgs=["clip:beach@2"]),
    S("million", "shot",
      "In a 2018 survey of more than six thousand people, about four in ten placed their first memory at age two or younger. Almost nine hundred said age one or younger.",
      viz="survey"),
    S("million", "shot",
      "Researchers think most of these are fiction. Not lies, but memories built later, from family photos, stories, and things we know about being little.",
      imgs=["bo memory goat cart"]),
    S("million", "shot",
      "Someone hears that their mother had a big green pram. Over time, a picture of that pram forms, and it starts to feel like a memory. It's really a story the brain put together.",
      imgs=["bo memory pram"]),
    S("million", "statement",
      "Try it: think of your earliest memory. Is there a photo of it? Have you heard the story told? Then you might be remembering the photo, not the moment.",
      title="TRY IT: TEST YOUR FIRST MEMORY", imgs=["bo memory goat cart"]),
    S("million", "shot",
      "Words matter too. In one study, two and three-year-olds played with a magic shrinking machine. Months later, they described it only with the words they had known at the time, even after learning new ones.",
      viz="words"),
    S("million", "shot",
      "A memory stored without words is hard to find again with words. And only at around eighteen months to two years do toddlers start to recognise themselves in a mirror, a sense of me that a life story can hang on.",
      imgs=["bo vision mirror"]),

    # ==================== 6. WHAT STAYED WITH YOU ====================
    S("million", "shot",
      "How a family talks about the past matters too. In New Zealand, adults from Maori families, where stories about the past are told often and in rich detail, tend to have earlier first memories than adults from other backgrounds.",
      cap="Family stories, earlier memories", imgs=["clip:park@8"]),
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So why can't you remember being a baby? Probably not for one single reason.",
      viz="reasons", vopt={"upto": 2}),
    S("payoff", "shot",
      "A brain still under construction, rewiring its hippocampus as it grows. No words to file memories under. No sense of me to hang them on. And maybe, no way back in.",
      viz="reasons"),
    S("payoff", "shot",
      "But those years weren't wasted. Your brain was recording. Every face, every voice, every fall and every try shaped the person you became.",
      imgs=["clip:park@14"]),
    S("payoff", "shot",
      "You don't remember learning to walk, or the first time a word made sense. But you still walk, and you still understand.",
      imgs=["clip:swing@6"]),
    S("payoff", "statement",
      "You forgot the moments. You kept everything they taught you.",
      title="YOU KEPT WHAT THEY TAUGHT YOU", imgs=["clip:newborn@14*0.8"]),
    S("payoff", "statement",
      "And somewhere in your brain, some of those first moments may still be there, waiting for a key.",
      title="WAITING FOR A KEY", imgs=["clip:neurons@4*0.6"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Nobody remembers being a baby. For a century the easy answer was that a baby's brain simply can't record memories. Then, in 2025, scientists at Yale scanned awake babies and watched the hippocampus save single moments from around the first birthday. So where do those memories go?

Inside: what infantile amnesia is and when the big forgetting starts, how fast a baby's brain grows, the Yale experiment step by step, why brand-new neurons can make old memories unreachable, the 2018 mouse study that switched "forgotten" memories back on with light, why 4 in 10 people claim memories they almost certainly don't have, and what your first years left you with.

Sources: Yates et al., Science (2025), "Hippocampal encoding of memories in human infants"; Bauer & Larkina, Memory (2014); Knickmeyer et al., J Neurosci (2008); Akers et al., Science (2014); Guskjolen et al., Current Biology (2018); Akhtar et al., Psychological Science (2018); Simcock & Hayne, Psychological Science (2002). Figures are rounded."""

TAGS = "#memory #brain #neuroscience #psychology #beyondobvious"

THUMB = {
    "img": "bo memory baby crawl",
    "lines": [("WHERE DID YOUR", "F4F7FB"), ("FIRST YEARS GO?", "FFC23D")],
    "sub": "Your brain recorded them. You can't play them back.",
    "size": 118,
}
