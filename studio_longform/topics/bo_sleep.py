# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You Wake Up and Can't Move. What Is Sleep Paralysis?" (~8.3 min). Fri Feb 26 2027.

You wake in the night, eyes open, and your body won't move. Sometimes there's a weight on your chest, or someone in
the doorway. The film explains it as one switch with bad timing: REM sleep turns the muscles off so we don't act out
our dreams, and sleep paralysis is waking up before the switch turns back on, with the dream still running over a
real room. From there: the cats that acted out their dreams, why the visitor and the weight show up, the names
cultures gave it (and the painting it inspired), who gets it, and how to break out. Not medical advice; it points
people to a doctor when episodes are frequent or come with sudden daytime sleep attacks.

Facts (checked Dec 15 2026; rounded on screen):
- Sleep paralysis = a brief inability to move or speak while falling asleep or waking, with full awareness; REM
  sleep muscle atonia carried into wakefulness. Episodes usually last seconds to a couple of minutes.
  (AASM ICSD-3 "recurrent isolated sleep paralysis"; Sharpless & Barber 2011; NHS.)
- Lifetime prevalence (Sharpless & Barber 2011, Sleep Medicine Reviews, 35 studies, ~36,500 people): 7.6 % of the
  general population, 28.3 % of students, 31.9 % of psychiatric patients.
- REM atonia: brainstem circuits inhibit the spinal motor neurons (GABA and glycine; Brooks & Peever 2012).
  The eye muscles and the diaphragm are spared, so you can move your eyes and you keep breathing.
- Sleep cycles last about 90 minutes; REM periods grow longer through the night, the last ones up to roughly an
  hour (typical adult hypnogram, drawn schematically).
- Michel Jouvet (Lyon), 1965: cats with lesions near the locus coeruleus in the pons showed "REM sleep without
  atonia": during REM they raised their heads, stalked and pounced, apparently acting out dreams. In humans the
  matching condition is REM sleep behaviour disorder (Schenck et al. 1986).
- Hallucinations: Cheyne, Rueffer & Newby-Clark 1999 grouped them into intruder (sensed presence, seen/heard
  figures), incubus (pressure on the chest, breathing difficulty) and vestibular-motor (floating, spinning,
  out-of-body). In REM breathing relies on the diaphragm with the chest-wall helper muscles quiet, so breathing
  feels shallow and effortful when you're aware of it.
- Names: "nightmare" from Old English "mare", a spirit that sat on sleepers' chests; the Old Hag (Newfoundland);
  kanashibari (Japan, "bound in metal"); the Pisadeira (Brazil, "she who steps"); al-Jathoom (Arabic, "the one who
  sits on the chest"). Henry Fuseli, The Nightmare (1781, Detroit Institute of Arts).
- More likely with sleep deprivation, irregular schedules, jet lag/shift work, sleeping on the back (supine;
  Cheyne 2002) and stress (Denis, French & Gregory 2018 review). Common in narcolepsy, together with sudden daytime
  sleep attacks and cataplexy: a reason to see a doctor.
"""

TITLE = "You Wake Up and Can't Move. What Is Sleep Paralysis?"
SLUG = "BeyondObvious_Sleep_Paralysis"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Three in the Morning"),
    ("hour",    "The Switch in Your Brainstem"),
    ("week",    "Waking Up Too Early"),
    ("year",    "The Visitor and the Weight"),
    ("k1000",   "Every Culture's Monster"),
    ("million", "Who Gets It"),
    ("payoff",  "How to Break Out"),
]

PAL = {   # Beyond Obvious: deep night, signal orange, signature yellow
    "cold":    ("07081a", "FF8A4C", "FFC23D"),
    "hour":    ("0b0d26", "73E0FF", "FFC23D"),
    "week":    ("120e22", "FF8A4C", "73E0FF"),
    "year":    ("140c22", "FF85A8", "FFC23D"),
    "k1000":   ("100c1e", "FFC23D", "FF8A4C"),
    "million": ("0c1a1e", "7DE3A0", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {
    # NASA public domain: the night side of Earth from the ISS and the EPIC full-disc Earth (meatball cropped out).
    "night": dict(url="http://images-assets.nasa.gov/video/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station/jsc2024m000168-Additional_Views_of_Hurricane_Helene_from_the_International_Space_Station~orig.mp4", credit="NASA Johnson Space Center, International Space Station (public domain)", ss=0.0, t=58.0),
    "earth": dict(url="http://images-assets.nasa.gov/video/GSFC_20180927_EPIC_m13056_Products/GSFC_20180927_EPIC_m13056_Products~orig.mp4", credit="NASA Goddard / DSCOVR EPIC (public domain)", ss=15.0, t=8.5, crop="iw*0.7:ih*0.7:iw*0.15:ih*0.15"),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: the iron in your blood and the calcium in your bones were made inside stars that exploded. You are made of dead stars.",
            card="A new film every Friday")
COMMENT = "Has this ever happened to you? What did you see or feel? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "It's three in the morning. You open your eyes. You can see your room, the window, the door. And you can't move. Not an arm, not a finger. You try to shout, and nothing comes out.",
      title="YOU CAN'T MOVE", viz="bedroom"),
    S("cold", "shot",
      "Then it gets worse. There's a weight on your chest, pressing down, and every breath feels shallow.",
      viz="bedroom", vopt={"weight": True}),
    S("cold", "shot",
      "And in the doorway, there's someone standing there. Watching you.",
      viz="bedroom", vopt={"shadow": True}),
    S("cold", "statement",
      "About one person in every dozen or so has woken up like this at least once. It has a name: sleep paralysis.",
      title="SLEEP PARALYSIS", imgs=["clip:night@6*0.6"]),
    S("cold", "shot",
      "It feels supernatural, and for most of history people explained it that way. But it's actually a small timing glitch in one of the cleverest safety systems in your body. And once you understand it, the monster in the doorway loses most of its power.",
      imgs=["clip:earth@0*0.6"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE SWITCH IN YOUR BRAINSTEM ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Every night, about half the planet goes to sleep, and every one of those brains runs the same program.",
      imgs=["clip:night@20*0.5"]),
    S("hour", "shot",
      "Sleep isn't one state. You cycle through light sleep, deep sleep and a very strange stage called REM, short for rapid eye movement, about every ninety minutes.",
      viz="hypnogram"),
    S("hour", "shot",
      "REM is when most vivid dreams happen. Your brain becomes almost as active as when you're awake. And the REM stretches get longer as the night goes on, so the longest dreams come towards morning.",
      viz="hypnogram", vopt={"mark": "rem"}),
    S("hour", "shot",
      "Now here's the problem. In a dream you run, you fight, you fall. If your body followed along, you'd be leaping out of bed every night.",
      viz="atonia", vopt={"stage": 1}),
    S("hour", "shot",
      "So during REM, a small region at the base of your brain, the brainstem, sends a stop signal down your spinal cord to almost every muscle you control. Your body goes limp. It's called REM atonia.",
      viz="atonia", vopt={"stage": 1}),
    S("hour", "shot",
      "Two things are spared. Your eye muscles, which is why your eyes dart about under the lids. And your diaphragm, the muscle under your lungs, so you keep breathing.",
      viz="atonia"),
    S("hour", "statement",
      "Every night, without asking, your brain switches your body off, so your dreams can't hurt you.",
      title="A SAFETY SWITCH", viz="atonia"),

    # ==================== 2. WAKING UP TOO EARLY ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Normally the switch and waking up are perfectly timed. REM ends, the muscles come back on, and only then do you surface.",
      viz="hypnogram", vopt={"mark": "last"}),
    S("week", "shot",
      "Sleep paralysis is what happens when the timing slips. Your mind wakes up, but the REM switch is still holding your muscles off.",
      viz="overlap"),
    S("week", "shot",
      "So you're in two states at once. Awake enough to see the room and know where you are. Still in REM enough that your body won't answer, and the dream machinery is still running.",
      viz="overlap"),
    S("week", "shot",
      "And how do we know the switch is real? Because scientists have seen what happens when it breaks the other way.",
      viz="catdream"),
    S("week", "shot",
      "In 1965 the French scientist Michel Jouvet studied cats with damage near that brainstem switch. In REM sleep, eyes still closed, the cats lifted their heads, crouched, stalked, and pounced on nothing. They were acting out their dreams.",
      viz="catdream"),
    S("week", "shot",
      "People can have that too. It's called REM sleep behaviour disorder: the switch fails to turn the body off, and sleepers punch, kick and shout their way through their dreams.",
      viz="catdream"),
    S("week", "statement",
      "Switch fails, you act out the dream. Switch stays on too long, you wake up inside it.",
      title="ONE SWITCH, TWO GLITCHES", viz="overlap"),

    # ==================== 3. THE VISITOR AND THE WEIGHT ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Being unable to move is frightening enough. But what makes sleep paralysis unforgettable are the things people see and feel. Researchers who collected hundreds of reports found they fall into three kinds.",
      viz="threekinds", vopt={"upto": 1}),
    S("year", "shot",
      "The first is the intruder. A presence in the room, footsteps, a shadow by the door, sometimes a voice.",
      viz="threekinds", vopt={"upto": 1}),
    S("year", "shot",
      "Remember, the dream machinery is still running, and the brain's alarm system is on high alert because you can't move. A brain that senses danger looks for a source. And it projects a dream figure into the real room you're seeing.",
      viz="bedroom", vopt={"shadow": True}),
    S("year", "shot",
      "The second is the weight on the chest. And this one has a physical explanation. In REM, breathing runs on the diaphragm alone. The helper muscles in your chest wall are switched off with everything else.",
      viz="threekinds", vopt={"upto": 2}),
    S("year", "shot",
      "Asleep, you'd never notice. Awake, you try to take a deep breath, the chest won't expand the way it should, and your brain reads that as something pressing down on you.",
      viz="bedroom", vopt={"weight": True}),
    S("year", "shot",
      "The third kind is the strangest: floating, spinning, falling, even feeling you've left your body. That's the balance system getting mixed signals from a body that isn't moving.",
      viz="threekinds"),
    S("year", "statement",
      "The visitor is a dream with your eyes open. It's real to your brain, but it isn't in the room.",
      title="A DREAM, EYES OPEN", viz="threekinds"),

    # ==================== 4. EVERY CULTURE'S MONSTER ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Long before anyone knew about REM, people all over the world were waking up like this. And because the experience is so similar everywhere, almost every culture gave it a monster.",
      imgs=["clip:earth@4*0.6"]),
    S("k1000", "shot",
      "In Old English it was the mare, a spirit that sat on your chest at night. That's where the word nightmare comes from.",
      viz="sleepnames", vopt={"upto": 1}),
    S("k1000", "shot",
      "In Newfoundland it's the Old Hag. In Japan it's kanashibari, bound in metal. In Brazil, the Pisadeira, the woman who steps on sleepers' chests. In Arabic folklore, al-Jathoom, the one who sits.",
      viz="sleepnames"),
    S("k1000", "shot",
      "In 1781 the painter Henry Fuseli put it on canvas: a sleeping woman, and a creature crouched on her chest. It's called The Nightmare, and it's one of the most famous paintings of its century.",
      imgs=["sleep fuseli nightmare"]),
    S("k1000", "shot",
      "Look at what's in it. A sleeper who can't move. A weight on the chest. A presence in the room. Fuseli painted the three kinds of sleep paralysis two hundred years before scientists named them.",
      imgs=["sleep fuseli nightmare"]),
    S("k1000", "statement",
      "Different monsters, same brain. That's how you know it's biology, not a haunting.",
      title="SAME BRAIN EVERYWHERE", viz="sleepnames"),

    # ==================== 5. WHO GETS IT ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So how common is it? A review that pooled thirty-five studies and more than thirty-six thousand people found that about seven or eight people in every hundred have had it at least once.",
      viz="prevalence"),
    S("million", "shot",
      "Among students, it's more than one in four. And it's not because students are haunted. It's because of how they sleep.",
      viz="prevalence", vopt={"group": "students"}),
    S("million", "shot",
      "The biggest trigger is not getting enough sleep. A sleep-starved brain rushes into REM faster and harder, and REM spills over into the edges of waking.",
      viz="triggers", vopt={"upto": 1}),
    S("million", "shot",
      "Irregular hours, jet lag and night shifts do the same thing, by scrambling the timing of the cycles. Many people find it happens more when they sleep flat on their back. And stress makes all of it worse.",
      viz="triggers"),
    S("million", "shot",
      "Astronauts know this too. Living by an alarm clock in orbit, with sixteen sunrises a day, NASA works hard just to protect their sleep schedule.",
      imgs=["sleep iss crew quarters"]),
    S("million", "shot",
      "If this finally explained something that happened to you, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:night@32*0.5"]),
    S("million", "statement",
      "Sleep paralysis isn't a sign that something is after you. It's usually a sign you need more sleep.",
      title="SLEEP MORE, SEE LESS", viz="triggers"),

    # ==================== 6. HOW TO BREAK OUT ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So what do you do if it happens? First, remember the clock. An episode usually lasts seconds, rarely more than a couple of minutes. It always ends on its own.",
      viz="sptimer"),
    S("payoff", "shot",
      "Second, remember it's safe. Your breathing is automatic. The weight on your chest can't stop it. Panic is what makes episodes feel longer and the visitors scarier.",
      viz="breakfree", vopt={"upto": 1}),
    S("payoff", "shot",
      "Third, don't fight the whole body at once. Focus on one small thing: wiggle a toe, curl a finger, move your tongue. A small movement often breaks the switch, and the rest of you comes back with it.",
      viz="breakfree", vopt={"upto": 2}),
    S("payoff", "shot",
      "Slow your breathing, and use the muscles you still have: blink, and look around the room.",
      viz="breakfree"),
    S("payoff", "shot",
      "Sleep paralysis on its own is harmless. But if it happens often, or comes with falling asleep suddenly during the day, it's worth talking to a doctor, because it can be part of a sleep disorder called narcolepsy.",
      viz="breakfree"),
    S("payoff", "shot",
      "So here's the whole story. Every night, a switch in your brainstem turns your body off so you can dream safely. Sleep paralysis is waking up before it turns back on.",
      viz="slrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "The visitor and the weight are your dream and your quiet chest muscles, seen through open eyes. And the cure for most of it is simple: more sleep, at regular times.",
      viz="slrecap"),
    S("payoff", "statement",
      "The thing in the doorway was never a monster. It was your brain, keeping you safe, with slightly bad timing.",
      title="YOUR BRAIN, BAD TIMING", viz="bedroom"),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """You wake up at night, eyes open, and you can't move. Sometimes there's a weight on your chest, or someone standing in the doorway. This is sleep paralysis, and it's a timing glitch in one of the cleverest safety systems in your body.

Inside: REM sleep and the brainstem switch that turns your muscles off every night (REM atonia), why waking up before it turns back on leaves you awake in a dreaming body, Michel Jouvet's cats that acted out their dreams, the three kinds of experience (the intruder, the weight, the float) and why they happen, the names cultures gave it (the mare in "nightmare", the Old Hag, kanashibari, the Pisadeira, al-Jathoom) and Henry Fuseli's painting The Nightmare (1781), who gets it, and how to break out of an episode.

Sources: Sharpless & Barber, Sleep Medicine Reviews (2011); Cheyne, Rueffer & Newby-Clark, Consciousness and Cognition (1999); Brooks & Peever, Journal of Neuroscience (2012); Jouvet & Delorme (1965); Denis, French & Gregory, Sleep Medicine Reviews (2018); NHS. This film is for general interest, not medical advice: if episodes are frequent or come with sudden daytime sleep attacks, talk to a doctor. Footage and photos: NASA (public domain); Henry Fuseli, The Nightmare, 1781, Detroit Institute of Arts (public domain)."""

TAGS = "#sleep #sleepparalysis #brain #science #beyondobvious"

THUMB = {
    "img": "sleep fuseli nightmare",
    "lines": [("AWAKE BUT", "F4F7FB"), ("CAN'T MOVE", "FFC23D")],
    "sub": "What sleep paralysis really is.",
    "size": 118,
}
