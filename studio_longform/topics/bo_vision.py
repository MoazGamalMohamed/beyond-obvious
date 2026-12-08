# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You're Blind for an Hour Every Day. Your Brain Hides It." (~11 min). Fri Jan 8 2027.

One self-relevant claim: what you experience as seeing is not a live feed. Your eyes jump about three
times a second and your brain cuts out the blurred moments (saccadic masking), back-fills the gap in time
(chronostasis), paints over the hole where the optic nerve leaves (blind spot), invents most of the
sharp, colourful scene from a thumbnail-sized sharp spot (fovea), and mutes every blink. Added up, well over
an hour of each waking day is edited out, and you never notice.

Facts (checked; rounded on screen):
- About 3 saccades a second, more than 150,000 a day (MIT Schiller lab, "The neural control of visually
  guided eye movements"). In reading, fixations last roughly a quarter of a second.
- Saccade peak speed up to ~900 deg/s in humans; durations ~20-200 ms, typical small saccades a few
  hundredths of a second (standard textbook values; Wikipedia "Saccade").
- Saccadic suppression/masking: sensitivity drops around each saccade so the smeared image isn't seen.
  Idrees et al., Nature Communications 2020 (Tuebingen, Hafed and Muench labs): perceptual saccadic
  suppression starts in the retina (isolated mouse and pig retinas + human psychophysics).
- You can't see your own eyes move in a mirror (classic demonstration); a phone selfie camera shows the image
  with a delay longer than a saccade, so the movement becomes visible.
- Chronostasis / stopped-clock illusion: Yarrow, Haggard, Heal, Brown & Rothwell, Nature 2001 (UCL): the first
  interval after a saccade is overestimated, more for bigger saccades, consistent with the new image being
  backdated to about the start of the saccade; the stretch can reach about half a second.
- Blind spot: optic disc, no photoreceptors, ~12-15 deg from fixation toward the ear, ~7.5 deg high x 5.5 deg
  wide (Wikipedia "Blind spot (vision)") - at about 2 m that is a person's head. First documented by Edme
  Mariotte in the 1660s, who showed it at the court of Louis XIV. The brain fills it in.
- Fovea: the central ~2 deg of the visual field, about a thumbnail at arm's length; sharp, colour-rich
  vision falls off steeply outside it. Fovea area is well under 1% of the retina but is heavily over-represented
  in visual cortex (cortical magnification; Wikipedia "Fovea centralis").
- Cephalopod (octopus/squid) eyes are wired from behind the photoreceptors -> no blind spot (Wikipedia "Cephalopod eye").
- The two blind spots sit on the temporal side of each eye's field, so with both eyes open each covers the other's gap.
- Change blindness door study: Simons & Levin 1998 (Cornell campus): only 7 of 15 pedestrians noticed the
  person they were giving directions to had been swapped.
- Blinks: 10-15 a minute, 100-150 ms each (Bristow, Haynes, Sylvester, Frith & Rees, Current Biology 2005,
  UCL, which also showed blinks dim activity in visual and parietal cortex) -> about 20-30 min a waking day.
  150,000 saccades x a few hundredths of a second -> about an hour or more a day.
"""

TITLE = "You're Blind for an Hour Every Day. Your Brain Hides It."
SLUG = "BeyondObvious_Blind_Hour"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "Three Jumps a Second"),
    ("week",    "The Missing Frames"),
    ("year",    "The Stopped Clock"),
    ("k1000",   "The Hole in Your Eye"),
    ("million", "The Painted World"),
    ("payoff",  "So What Are You Seeing?"),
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
    # procedural Blender shots (terrain/bio.py -> lf_terrain.yml -> release lf-3d)
    "eye":     dict(url=LF3D + "bio_eye.mp4", credit=B3D),
    "retina":  dict(url=LF3D + "bio_retina.mp4", credit=B3D),
    # filmed (Wikimedia Commons, CC BY 3.0 / CC0)
    "clock":   dict(file="File:LAS MANECILLAS DEL RELOJ.webm"),
    "street":  dict(file="File:Walking in ALICANTE - Spain - 4K 60fps (UHD).webm", ss=600, t=90),
    "street2": dict(file="File:Walking in AO NANG - Thailand - 4K 60fps (UHD).webm", ss=300, t=90),
    "park":    dict(file="File:Walking in Brno, Czech Republic Summer Tour (08-2019).webm", ss=1200, t=60),
    "poi":     dict(file="File:Juggling with swing poi.webm"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", topic="bo_radioactive", clip="nucleus", at="2*0.8", title="YOU'RE RADIOACTIVE",
            line="Next Friday: thousands of atoms inside your body go off every single second. Right now. And it's perfectly normal.",
            card="Next Friday: You're Radioactive")
COMMENT = 'Did the dot vanish for you in the blind-spot test? How far from the screen were you? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SPICES = "bo vision spices market"
SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "In the time it takes me to say this sentence, you will go blind about ten times. And you won't notice a thing.",
      title="YOU'RE ABOUT TO GO BLIND. 10 TIMES.", imgs=["clip:eye@0*0.8"]),
    S("cold", "shot",
      "Your eyes are jumping right now, about three times a second. And during every jump, your brain throws away what you see, then stitches the pieces back together so smoothly that you never suspect a thing.",
      viz="gaze"),
    S("cold", "shot",
      "Add up those blackouts, from the jumps and from blinking, and it comes to well over an hour of every day that you never get to see.",
      cap="Over an hour a day, edited out", imgs=["clip:street@13*0.9"]),
    S("cold", "statement",
      "Today we're going to catch your brain doing it, with a mirror, a clock, and a dot on this screen.",
      title="LET'S CATCH YOUR BRAIN IN THE ACT", imgs=["bo vision eye closeup"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THREE JUMPS A SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with reading. It feels as if your eyes glide smoothly along each line. They don't.",
      viz="gaze"),
    S("hour", "shot",
      "They jump, stop on a word for about a quarter of a second, and jump again. Each of those jumps is called a saccade, from an old French word for a sudden jerk.",
      cap="Saccade: a sudden jerk", imgs=["clip:eye@3*0.8"]),
    S("hour", "stat",
      "You make about three of them every second you're awake. That's more than a hundred and fifty thousand a day.",
      num=150, suffix=",000", title="eye jumps every day", sub="about 3 every second", imgs=["clip:street2@6"]),
    S("hour", "shot",
      "And they're fast. At their peak, your eyes swing at up to nine hundred degrees a second, one of the fastest movements your body can make. Most jumps are over in a few hundredths of a second.",
      cap="Up to 900 degrees a second", imgs=["clip:eye@5*0.6"]),
    S("hour", "shot",
      "Even when you follow something with your eyes, like a ball in the air, they keep catching up with quick little jumps.",
      imgs=["clip:poi@2"]),
    S("hour", "statement",
      "Which leaves a problem. If your eyes whip around that fast, the picture landing at the back of your eye should smear, every single time. So why have you never seen the smear?",
      title="SO WHERE IS THE SMEAR?", imgs=["clip:eye@7*0.5"]),

    # ==================== 2. THE MISSING FRAMES ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Think of your eyes as a camera filming the world. During every jump, the footage is a blur. So your brain does what any good film editor would do. It cuts those frames out.",
      viz="blackout"),
    S("week", "shot",
      "Scientists call it saccadic masking, or saccadic suppression. Just before, during and just after each jump, your sensitivity to what's coming in drops sharply.",
      cap="Saccadic suppression", imgs=["clip:eye@1*0.7"]),
    S("week", "shot",
      "Then your brain joins up the sharp views on either side, so the world looks perfectly steady. You never see the cut.",
      viz="blackout"),
    S("week", "shot",
      "And the editing starts earlier than anyone expected. In twenty twenty, a team in Tuebingen showed that the retina itself, the thin layer of cells at the back of the eye, already starts muting the blur before the signal ever reaches the brain.",
      cap="Tuebingen, 2020: it starts in the retina", imgs=["clip:retina@1*0.8"]),
    S("week", "statement",
      "Try it now. Find a mirror. Look at your left eye, then at your right eye, back and forth. Can you see your eyes move?",
      title="TRY IT: FIND A MIRROR", imgs=["bo vision mirror"]),
    S("week", "shot",
      "You can't. However hard you try, your eyes look perfectly still. But a friend standing next to you would see them dart left and right, plain as day.",
      viz="mirror"),
    S("week", "shot",
      "Your brain deletes the movement as it happens, so you can never catch your own eyes moving.",
      viz="mirror"),
    S("week", "statement",
      "Now do the same thing with your phone's selfie camera. This time, you will see your eyes move.",
      title="NOW TRY YOUR SELFIE CAMERA", imgs=["bo vision eye closeup"]),
    S("week", "shot",
      "Why? The camera shows you the picture a split second late. By the time the jump appears on the screen, your own eyes have already landed, and your brain is watching again.",
      cap="The screen lags behind your eyes", imgs=["clip:eye@6*0.7"]),

    # ==================== 3. THE STOPPED CLOCK ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Your brain doesn't just delete the gap. It fills it. And there's a strange way to catch it in the act.",
      imgs=["clip:clock@1"]),
    S("year", "statement",
      "Next time you're near a clock with a ticking second hand, glance at it quickly. The first tick often seems to hang there, frozen, for longer than the ones after it.",
      title="TRY IT: GLANCE AT A CLOCK", imgs=["clip:clock@5"]),
    S("year", "shot",
      "It's called the stopped clock illusion, or chronostasis. Your brain takes the first sharp picture after the jump and stretches it back in time, to cover the moment you couldn't see.",
      viz="clock"),
    S("year", "shot",
      "In two thousand and one, researchers at University College London measured it. The first moment after an eye jump felt longer than it really was, and the bigger the jump, the bigger the stretch. It can add up to half a second.",
      cap="University College London, 2001", viz="clock"),
    S("year", "equation",
      "Their explanation: the brain backdates the new picture to the moment the jump began. So the time you spent not seeing is quietly added to whatever comes next.",
      tex=r"$t_{\mathrm{felt}} \;\approx\; t_{\mathrm{real}} \;+\; t_{\mathrm{jump}}$",
      sub="the blind moment is added to what you see next", eqw=1300, imgs=["clip:eye@12*0.6"]),
    S("year", "statement",
      "So your brain doesn't just hide the gaps. It rewrites the clock to cover its tracks.",
      title="IT REWRITES THE CLOCK", imgs=["clip:eye@8*0.6"]),

    # ==================== 4. THE HOLE IN YOUR EYE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "There's another gap, and this one never closes. Light comes in through the pupil and lands on the retina, a sheet of light-sensing cells lining the back of your eye.",
      viz="eyeball", vopt={"focus": "both"}),
    S("k1000", "shot",
      "But the wires from all those cells have to leave the eye somewhere. Where they bundle together into the optic nerve, there are no light sensors at all. That's your blind spot. Every eye has one.",
      viz="eyeball", vopt={"focus": "blind"}),
    S("k1000", "shot",
      "It's a quirk of how our eyes are built. The wiring runs in front of the light sensors, so it has to punch through them to get out. An octopus eye is wired from behind, so an octopus has no blind spot at all.",
      cap="Octopus eyes: no blind spot", imgs=["clip:retina@5*0.6"]),
    S("k1000", "shot",
      "Here it is in a real eye. That pale disc, where the blood vessels fan out, is the blind spot.",
      cap="The optic disc: the blind spot", imgs=["bo vision fundus"]),
    S("k1000", "shot",
      "And it isn't small. From across a room, it's big enough to swallow a person's head. A French scientist, Edme Mariotte, discovered it in the sixteen sixties, and showed it off at the court of King Louis the Fourteenth.",
      cap="Edme Mariotte, 1660s", imgs=["clip:retina@3*0.7"]),
    S("k1000", "shot",
      "Let's find yours. Close your left eye. Stare at the cross with your right eye, and slowly move closer to the screen, or farther away.",
      viz="blindtest"),
    S("k1000", "shot",
      "At some distance, the dot simply disappears. And it doesn't leave a black hole. The space fills in with the background, as if the dot had never been there.",
      viz="blindtest"),
    S("k1000", "statement",
      "That's the strangest part. Your brain doesn't show you a hole. It paints over it with whatever is around it, and it has done that your whole life.",
      title="IT PAINTS OVER THE HOLE", imgs=["clip:park@3"]),

    # ==================== 5. THE PAINTED WORLD ====================
    S("k1000", "shot",
      "So why don't you notice it with both eyes open? Because the two blind spots fall on different parts of the scene, and each eye covers the other's gap. Close one eye, and the hole is there all day. You still never see it.",
      cap="Each eye covers the other's gap", imgs=["clip:park@10"]),
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "statement",
      "One more test. Hold your thumb out at arm's length, and look at the nail.",
      title="TRY IT: THUMB AT ARM'S LENGTH", imgs=["bo vision veggie market"]),
    S("million", "shot",
      "That thumbnail is roughly the size of the only part of the world you see sharply at any moment. It lands on a tiny pit in the retina called the fovea, packed with colour-sensing cells.",
      viz="eyeball", vopt={"focus": "fovea"}),
    S("million", "shot",
      "That pit is less than one percent of your retina. Yet a huge share of the visual part of your brain is busy with the little it sends.",
      cap="Fovea: less than 1% of the retina", imgs=["clip:retina@2*0.7"]),
    S("million", "shot",
      "Everything outside it is blurry, and toward the edges, almost colourless. This is closer to what your eye actually takes in at one glance.",
      viz="fovea", vopt={"img": SPICES, "pts": [(0.30, 0.55), (0.62, 0.40)]}),
    S("million", "shot",
      "So why does the whole world look sharp and full of colour? Because your eyes keep jumping that sharp spot around, three times a second, and your brain builds one rich picture from the snapshots, filling in the rest with what it expects to be there.",
      viz="fovea", vopt={"img": SPICES, "pts": [(0.45, 0.35), (0.25, 0.65), (0.70, 0.55), (0.55, 0.30)]}),
    S("million", "shot",
      "Which means that much of what you think you see, right now, is your brain's best guess.",
      imgs=["clip:street@40"]),
    S("million", "shot",
      "And that guess can miss things in spectacular ways. In a famous experiment in nineteen ninety-eight, a researcher stopped strangers on a college campus to ask for directions.",
      cap="Cornell University, 1998", imgs=["clip:street2@30"]),
    S("million", "shot",
      "Mid-conversation, two men carrying a door walked between them, and behind the door, the researcher was swapped for a different person. More than half of the people kept giving directions, and never noticed.",
      cap="More than half never noticed", imgs=["clip:street@63*0.8"]),
    S("million", "statement",
      "It's called change blindness. Your brain doesn't record the world like a camera. It keeps a rough sketch, and fills in the details when you look.",
      title="YOUR BRAIN KEEPS A SKETCH, NOT A VIDEO", imgs=["clip:park@20"]),

    # ==================== 6. SO WHAT ARE YOU SEEING? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So let's add it up. Each blink shuts your eyes for about a tenth of a second, ten to fifteen times a minute. Over a waking day, that's twenty to thirty minutes.",
      viz="daybar"),
    S("payoff", "shot",
      "Your eye jumps, a hundred and fifty thousand of them, add an hour or more. Altogether, well over an hour of every day that your brain simply edits out.",
      viz="daybar"),
    S("payoff", "shot",
      "And you never notice the blinks either, because your brain mutes them too. Brain scans show activity in the visual areas dipping with every blink, so the world never seems to go dark.",
      cap="Blinks are muted too", imgs=["clip:eye@4*0.7"]),
    S("payoff", "statement",
      "What you experience as seeing isn't a live feed. It's an edit.",
      title="NOT A LIVE FEED. AN EDIT.", imgs=["clip:street2@50"]),
    S("payoff", "shot",
      "Your brain takes jumpy, blurry, gappy footage with a hole in the middle, and cuts it into a smooth, sharp, steady film. Then it hides the edit, even from you.",
      imgs=["clip:retina@4*0.7"]),
    S("payoff", "shot",
      "And that's not a flaw. If you saw every smear, every blink and every hole, the world would be an unwatchable mess. The edit is what lets you see at all.",
      imgs=["clip:park@40"]),
    S("payoff", "statement",
      "So the next time you look in a mirror and your eyes seem perfectly still, remember: they aren't. You're watching your brain's final cut.",
      title="YOU'RE WATCHING THE FINAL CUT", imgs=["bo vision eye closeup"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """You go blind about three times every second, and your brain hides it. Your eyes jump constantly, and during every jump your brain cuts out the blur, joins up the views on either side, and even rewrites the clock to cover the gap. Add the blinks, and well over an hour of each day is edited out.

Try it yourself: the mirror test (you can't see your own eyes move), the selfie-camera trick (now you can), the stopped clock illusion, finding your own blind spot, and the thumbnail that shows how little of the world you see sharply. Plus the experiment where people didn't notice the stranger they were talking to had been swapped.

Research: Idrees et al., Nature Communications 2020 (saccadic suppression starts in the retina); Yarrow, Haggard, Heal, Brown & Rothwell, Nature 2001 (chronostasis); Simons & Levin, Psychonomic Bulletin & Review 1998 (change blindness); Bristow et al., Current Biology 2005 (blinks); Mariotte (blind spot, 1660s). Figures are rounded."""

TAGS = "#brain #vision #eyes #illusion #science #beyondobvious"

THUMB = {
    "img": "clip:eye@0*0.8",
    "lines": [("YOU'RE BLIND", "F4F7FB"), ("AN HOUR A DAY", "FFC23D")],
    "sub": "And your brain hides it",
    "size": 130,
}
