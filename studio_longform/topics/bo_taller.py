# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You're Taller in the Morning. Where Does It Go?" (~8.5 min). Fri Apr 9 2027.

You are about a centimetre taller when you get out of bed than when you get into it. The film follows that height:
into the 23 discs between the bones of your back (jelly cores inside rings of fibre, with no blood vessels of their
own), out of them through the day as gravity squeezes water out, and back in at night. Then it goes to space, where
astronauts grow up to a few centimetres (and one thought he had grown nine), and to old age, when some of the height
never comes back. All visuals are our own drawings.

Facts (checked Dec 2026; rounded on screen):
- Daily height change: adults are typically about 1 cm (up to ~2 cm, roughly 1 % of stature) taller on rising than at
  night (De Puky 1935, 1,216 people; Reilly, Tyrrell & Troup, Ergonomics 1984; Tyrrell et al., Spine 1985). A large
  share of the loss happens in the first hour or so after getting up.
- 23 intervertebral discs; together roughly a quarter of the length of the spinal column above the sacrum. Each disc:
  a gel core (nucleus pulposus, mostly water: ~80-90 % in young people, less with age) inside 15-25 crossed fibre
  layers (annulus fibrosus). Adult discs have no blood vessels of their own; nutrients and water move by diffusion
  through the end plates.
- Under load, fluid is squeezed out of the discs (they lose height); lying down unloads them and they re-absorb fluid.
- Disc pressure measured with a sensor in one volunteer's L4-L5 disc (Wilke et al., Spine 1999): lying on the back
  about 0.1 MPa, relaxed standing about 0.5 MPa, sitting bent forward about 1.1 MPa, lifting 20 kg with a rounded back
  about 2.3 MPa.
- Space: NASA says astronauts can grow up to about 3 % taller in microgravity; height returns on Earth. Back pain is
  common early in flight; herniated discs were about 4 times more common in astronauts than in a matched population
  (Johnston et al., Aviat Space Environ Med 2010). Jan 2018: JAXA astronaut Norishige Kanai reported growing 9 cm in
  three weeks, worried about his Soyuz seat, then re-measured: about 2 cm.
- Ageing: discs lose water and height; Baltimore Longitudinal Study of Aging (Sorkin et al., Am J Epidemiol 1999):
  by age 80 men had lost about 5 cm and women about 8 cm from their peak height (discs, posture and bone all play a
  part).
- Feet often swell slightly over the day (fluid pools with gravity).
"""

TITLE = "You're Taller in the Morning. Where Does It Go?"
SLUG = "BeyondObvious_Taller_in_the_Morning"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Taller at Breakfast"),
    ("hour",    "The Cushions in Your Back"),
    ("week",    "Discs That Drink"),
    ("year",    "The Daily Squeeze"),
    ("k1000",   "Growing in Space"),
    ("million", "The Height That Doesn't Come Back"),
    ("payoff",  "A Spine That Breathes"),
]

PAL = {   # Beyond Obvious: deep night, signature yellow, sky cyan
    "cold":    ("0c1226", "FFC23D", "73E0FF"),
    "hour":    ("0b1418", "73E0FF", "FFC23D"),
    "week":    ("0c1020", "8FD3FF", "FFC23D"),
    "year":    ("16100c", "FFC23D", "FF8A4C"),
    "k1000":   ("060a1e", "B9A6FF", "73E0FF"),
    "million": ("140c14", "FF8A9A", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "73E0FF"),
}

CLIPS = {}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: the fastest thing humans have ever built. It could cross the United States in about twenty five seconds.",
            card="Next Friday: The Fastest Thing Humans Ever Built")
COMMENT = ("Measure yourself tonight, then again the moment you get up. How much taller were you in the morning? 👇 "
           "(The disc-pressure study: Wilke et al., Spine, 1999.)")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Measure yourself the moment you get out of bed. Then measure again before you go to sleep. You'll be shorter.",
      title="YOU SHRINK EVERY DAY", viz="tl_ruler", vopt={"stage": 0}),
    S("cold", "shot",
      "Not by a hair. By around a centimetre, and for some people almost two. Every single day, you lose height, and every single night, you get it back.",
      viz="tl_ruler", vopt={"stage": 1}),
    S("cold", "shot",
      "Back in the nineteen thirties, a doctor measured more than twelve hundred people in the morning and again in the evening. On average, they lost about one percent of their height by the end of the day.",
      viz="tl_clock", vopt={"upto": 2}),
    S("cold", "shot",
      "In space, astronauts grow even more. One of them thought he'd grown nine centimetres in three weeks, and started to worry he wouldn't fit in his seat for the ride home.",
      viz="tl_space", vopt={"stage": 0}),
    S("cold", "shot",
      "So where does that height go during the day? And where does it come back from at night? The answer is hiding in your back.",
      viz="tl_spine", vopt={"glow": 1}),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE CUSHIONS IN YOUR BACK ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Your spine isn't one long bone. It's a stack of small bones called vertebrae, one on top of the other, from your skull down to your hips.",
      viz="tl_spine", vopt={"glow": 0}),
    S("hour", "shot",
      "Between them sit soft pads called discs. There are twenty three of them, and they act like cushions, letting your back bend and twist and soak up every step.",
      viz="tl_spine", vopt={"glow": 1}),
    S("hour", "shot",
      "The name vertebra comes from an old Latin word meaning to turn. And the discs aren't all the same size. The ones in your lower back are the thickest, because they carry the most weight.",
      viz="tl_spine", vopt={"glow": 1}),
    S("hour", "shot",
      "Those cushions are thicker than you might think. Stacked together, they make up about a quarter of the length of your spine.",
      viz="tl_spine", vopt={"glow": 1, "quarter": True}),
    S("hour", "shot",
      "Slice one open, and it looks like a jelly doughnut. In the middle is a soft, wet gel. Around it, tough rings of fibre, wrapped in layers, like the rings of an onion.",
      viz="tl_disc", vopt={"stage": 0}),
    S("hour", "shot",
      "The fibres in each layer run at an angle, and the next layer crosses the other way. That criss-cross lets the ring hold the jelly in, even when you twist.",
      viz="tl_disc", vopt={"stage": 1}),
    S("hour", "shot",
      "And that jelly is mostly water. In a young person, around four fifths of the core is water. Which turns out to be the whole secret.",
      viz="tl_disc", vopt={"stage": 2}),
    S("hour", "shot",
      "Because that water doesn't stay put. Scans of people's backs taken in the morning and again in the evening show it directly. By evening, the discs hold less water, and they sit a little lower.",
      viz="tl_water", vopt={"stage": 0}),

    # ==================== 2. DISCS THAT DRINK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Here's something strange about your discs. In an adult, they have no blood vessels of their own. Almost every other living part of you is fed by blood. Not these.",
      viz="tl_blood"),
    S("week", "shot",
      "Instead, water and food for the cells seep in and out slowly, through the bone above and below, a bit like water soaking through a sponge.",
      viz="tl_sponge", vopt={"night": 1}),
    S("week", "shot",
      "And what pushes water out of a sponge? Squeezing it. When you stand up, the weight of everything above each disc presses down on it.",
      viz="tl_sponge", vopt={"night": 0}),
    S("week", "shot",
      "All day, that pressure slowly forces water out of your discs. Each one gets a tiny bit thinner. Twenty three tiny bits add up to about a centimetre.",
      viz="tl_stack", vopt={"day": 1}),
    S("week", "shot",
      "It's not a leak, and it's not damage. It's how a disc is fed. Every squeeze pushes old fluid out, and every rest lets fresh fluid in, carrying what the cells inside need to stay alive.",
      viz="tl_sponge", vopt={"night": 1}),
    S("week", "shot",
      "That's one reason moving around matters for your back. Bending, walking and lying down work the discs like a slow pump. A disc that never gets squeezed and released doesn't get fed as well.",
      viz="tl_stack", vopt={"breathe": True}),
    S("week", "shot",
      "Then you lie down. The weight comes off, and the discs drink the water back in. By morning, they're plump again, and you're back to full height.",
      viz="tl_stack", vopt={"day": 0}),
    S("week", "shot",
      "So every night, your spine breathes in. Every day, it breathes out. You've been doing it your whole life without noticing. Follow Beyond Obvious for a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="tl_stack", vopt={"breathe": True}),

    # ==================== 3. THE DAILY SQUEEZE ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "How hard does gravity squeeze? In nineteen ninety nine, scientists in Germany placed a tiny pressure sensor inside a disc in the lower back of one volunteer, and asked him to go about his day.",
      viz="tl_gauge", vopt={"upto": 0}),
    S("year", "shot",
      "Lying on his back, the pressure was low. Just standing up made it about five times higher.",
      viz="tl_gauge", vopt={"upto": 2}),
    S("year", "shot",
      "Sitting and leaning forward, it was higher still, about eleven times the lying-down level. And lifting a heavy box with a rounded back pushed it past twenty times.",
      viz="tl_gauge", vopt={"upto": 4}),
    S("year", "shot",
      "That's why the shrinking happens fast at first. Your discs are fullest when you wake up, so a big share of the day's loss goes in the first hour or so after you get out of bed.",
      viz="tl_clock", vopt={"upto": 1}),
    S("year", "shot",
      "Think about what that means. Brushing your teeth, getting dressed, eating breakfast. By the time you walk out of the door, a good part of today's centimetre is already gone.",
      viz="tl_clock", vopt={"upto": 1}),
    S("year", "shot",
      "After that it slows down, and by bedtime you've reached the day's lowest point. Then the night refills you, and the curve starts again.",
      viz="tl_clock", vopt={"upto": 2}),
    S("year", "shot",
      "It happens to everyone, even the tallest man ever measured, Robert Wadlow, at two point seven two metres. Like everyone else, he would have been a little shorter by bedtime than at breakfast.",
      viz="tl_ruler", vopt={"stage": 1}),
    S("year", "shot",
      "Your feet do the opposite, by the way. Through the day, gravity pulls fluid down into them, so they're often a little bigger at night than in the morning.",
      viz="tl_feet"),

    # ==================== 4. GROWING IN SPACE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Now take gravity away completely. On the International Space Station, nothing presses down on an astronaut's spine, day or night.",
      viz="tl_space", vopt={"stage": 1}),
    S("k1000", "shot",
      "So the discs keep drinking, and never get squeezed. NASA says astronauts can grow up to about three percent taller. For a tall person, that's five centimetres or more.",
      viz="tl_space", vopt={"stage": 2}),
    S("k1000", "shot",
      "In twenty eighteen, a Japanese astronaut named Norishige Kanai measured himself after three weeks in orbit, and announced he'd grown nine centimetres.",
      viz="tl_kanai", vopt={"stage": 0}),
    S("k1000", "shot",
      "He was worried. The seats in the capsule that brings astronauts home are shaped to fit each body. What if he no longer fit?",
      viz="tl_kanai", vopt={"stage": 1}),
    S("k1000", "shot",
      "So he measured again, more carefully. The real answer was about two centimetres. Still real growth, just not the dramatic kind. He apologised for the fake news.",
      viz="tl_kanai", vopt={"stage": 2}),
    S("k1000", "shot",
      "The extra height doesn't come from longer bones. It's the same discs, swelling up with water they never get to squeeze out. The spine also loses some of its gentle S-shaped curve and straightens out a little.",
      viz="tl_spine", vopt={"glow": 1}),
    S("k1000", "shot",
      "Back on Earth, gravity squeezes the extra height out again within days. But space is hard on backs. Many astronauts get backache up there, and studies found slipped discs about four times more often in astronauts.",
      viz="tl_space", vopt={"stage": 3}),

    # ==================== 5. THE HEIGHT THAT DOESN'T COME BACK ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Here on the ground, the night always gives your height back. Almost always. Because over a lifetime, the discs slowly change.",
      viz="tl_water", vopt={"stage": 0}),
    S("million", "shot",
      "As we get older, the jelly in the middle holds less water. It gets drier and firmer, and it can't soak up as much at night.",
      viz="tl_water", vopt={"stage": 1}),
    S("million", "shot",
      "A long study in the United States measured the same people over decades. By age eighty, the men had lost about five centimetres from their tallest height, and the women about eight.",
      viz="tl_age"),
    S("million", "shot",
      "Thinner discs are part of it. So are changes in posture and in the bones themselves. The tiny loss you make every day slowly becomes a loss that stays.",
      viz="tl_age", vopt={"why": True}),
    S("million", "shot",
      "Which means right now, this morning, is close to the tallest you'll be for the rest of today. And for most of us, younger mornings are the tallest of all.",
      viz="tl_ruler", vopt={"stage": 1}),

    # ==================== 6. A SPINE THAT BREATHES ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So here's the whole story. Between the bones of your back sit twenty three discs, each a ring of fibre around a core of watery jelly.",
      viz="tl_recap", vopt={"upto": 1}),
    S("payoff", "shot",
      "With no blood supply of their own, they drink by soaking. All day, gravity squeezes water out, and you lose about a centimetre.",
      viz="tl_recap", vopt={"upto": 2}),
    S("payoff", "shot",
      "All night, lying down, they drink it back. In space they never get squeezed, and astronauts grow. And over a lifetime, a little of it never comes back.",
      viz="tl_recap", vopt={"upto": 3}),
    S("payoff", "shot",
      "Right now, as you watch this, gravity is pressing down on every disc in your back, and they're giving up a little water. Tonight, the moment you lie down, they'll start drinking it back.",
      viz="tl_sponge", vopt={"night": 0}),
    S("payoff", "shot",
      "Your height isn't one number. It's a tide that goes out every day and comes back every night, and it has been doing that since you were born.",
      viz="tl_stack", vopt={"breathe": True}),
    S("payoff", "shot",
      "So if you're ever measured for something where every centimetre counts, go first thing in the morning. And if you want to feel a little taller tonight, lie down. It's already working.",
      viz="tl_ruler", vopt={"stage": 1}),
    S("payoff", "statement",
      "You are tallest in the first minutes of every morning. By tonight, gravity will have taken a centimetre, and your sleep will quietly give it back.",
      title="YOUR SPINE BREATHES", viz="tl_ruler", vopt={"stage": 1}),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """You are about a centimetre taller when you wake up than when you go to bed. So where does that height go?

Inside: the 23 discs between the bones of your back, the jelly core and criss-cross fibre rings inside each one, why discs have no blood supply and drink like sponges, how much standing, sitting and lifting squeeze them (a sensor inside a living spine), why you shrink fastest in the first hour after you get up, astronauts who grow in space (and the one who thought he'd grown 9 cm), and the height that doesn't come back with age.

Sources: Wilke et al., Spine (1999); Reilly, Tyrrell & Troup, Ergonomics (1984); Tyrrell et al., Spine (1985); NASA on spinal lengthening in microgravity; Johnston et al., Aviation, Space, and Environmental Medicine (2010); Sorkin et al., American Journal of Epidemiology (1999). Figures are rounded. This film is general science, not medical advice."""

TAGS = "#science #humanbody #spine #space #beyondobvious"

THUMB = {
    "viz": ("tl_ruler", {"stage": 1, "shift": 380}),
    "lines": [("TALLER AT", "F4F7FB"), ("BREAKFAST", "FFC23D")],
    "sub": "So where does the height go every day?",
    "size": 120,
}
