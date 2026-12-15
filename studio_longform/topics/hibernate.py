# -*- coding: utf-8 -*-
"""What If Lab long-form: "What If Humans Could Hibernate?" (~8.3 min). Sun Mar 28 2027.

What if you could lie down in November and wake up in March, like a bear? The film looks at how real hibernators do
it (black bear, arctic ground squirrel, the fat-tailed dwarf lemur, a primate), what "turning yourself down" means
(heartbeat, breathing, energy use, body temperature), the energy sum for a sleeping human, why a human body can't do
it today (the heart's rhythm fails when cold, bones and muscles waste, warm-ups cost energy, brain connections
shrink), how close medicine and lab science have come (cooling after cardiac arrest, deep cooling in heart surgery,
Anna Bagenholm's 13.7 C survival, mice put into torpor in 2020 and 2023), and what it could mean for a trip to Mars.
All visuals are our own drawings.

Facts (checked Dec 15 2026; rounded on screen):
- American black bears hibernate up to about 5-7 months; body temperature stays about 30-36 C and metabolism falls to
  about a quarter of normal (Toien et al., Science 2011). They lose little bone or muscle over the winter.
- Arctic ground squirrels hibernate about 7-8 months; body temperature can fall below freezing, to about -2.9 C
  (Barnes, Science 1989). Ground squirrels' hearts slow from about 200-300 beats a minute to under 10; energy use can
  fall to a few per cent of normal; they rewarm every 1-3 weeks and these arousals use most of the winter's energy.
- Fat-tailed dwarf lemur (Madagascar): the first primate shown to hibernate, up to about 7 months in tree holes
  (Dausmann et al., Nature 2004).
- Human resting energy use about 1,600 kcal a day; at a quarter about 400. Body fat holds about 7,700 kcal per kg;
  15 kg -> about 115,000 kcal -> about 290 days (rough upper bound; stated as best case).
- Human hypothermia: below about 28 C the risk of ventricular fibrillation rises sharply.
- Astronauts lose about 1-1.5 % of hip bone mass per month in orbit (NASA).
- Ground squirrel brain: synapses retract in torpor and regrow within hours of rewarming (Popov et al. 1992; von der
  Ohe et al., J. Neurosci. 2006).
- Medicine: targeted temperature management (about 32-36 C) after cardiac arrest; deep hypothermic circulatory arrest
  (about 18-20 C) in some heart and aortic surgery. Anna Bagenholm, Norway, 1999: recovered from a core temperature
  of 13.7 C (Gilbert et al., Lancet 2000).
- Mice: activating a group of hypothalamic neurons ("Q neurons") induced a torpor-like state for days, body temperature
  around 24-25 C, with recovery (Takahashi et al., Nature 2020; also Hrvatin et al., Nature 2020). Ultrasound aimed at
  the hypothalamus induced a reversible hypothermic, low-metabolism state in mice and rats (Yang et al., Nature
  Metabolism 2023), body temperature drop of a few degrees.
- Spaceflight: NASA-funded study of torpor for crews going to Mars (SpaceWorks, NIAC 2013-2014): less food, water,
  room and life support to carry. ESA has studied the same idea.
- Hibernating yellow-bellied marmots show slower epigenetic ageing during hibernation (Pinho et al. 2022).
"""

TITLE = "What If Humans Could Hibernate?"
SLUG = "WhatIfLab_If_Humans_Could_Hibernate"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Sleep Through Winter"),
    ("hour",    "The Masters of Winter"),
    ("week",    "Turning Yourself Down"),
    ("year",    "Why You Can't"),
    ("k1000",   "How Close We Are"),
    ("million", "Asleep to Mars"),
    ("payoff",  "Waking Up"),
]

PAL = {
    "cold":    ("06080f", "9FD8FF", "FFB347"),
    "hour":    ("07060f", "FFB347", "9FD8FF"),
    "week":    ("050a12", "9FD8FF", "FFD36B"),
    "year":    ("0a0807", "FF6B5A", "9FD8FF"),
    "k1000":   ("07060f", "7DE3A0", "FFD36B"),
    "million": ("050a12", "B9A0FF", "FFB347"),
    "payoff":  ("06080f", "FFD36B", "9FD8FF"),
}

CLIPS = {}

NEXT = dict(when="Next Sunday", title="SEE YOU NEXT SUNDAY",
            line="Next Sunday: a brand new what if. Follow so you don't miss it.",
            card="A new what if every Sunday")
COMMENT = "If you could sleep through one month every year, which month would you skip? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "It's November. It's dark at five, it's cold, and you're tired. What if you could just lie down, and wake up in March?",
      title="SLEEP THROUGH WINTER", viz="hbbed"),
    S("cold", "shot",
      "No bills, no shovelling snow, no grey mornings. You'd barely eat, barely breathe, and your heart would hardly beat. Then spring comes, and you get up.",
      viz="hbbed"),
    S("cold", "shot",
      "Plenty of animals already do this. Bears, squirrels, bats, even one of our own primate cousins. So why can't we? And what would happen if we could?",
      viz="hbanimals"),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. MASTERS OF WINTER ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Start with the famous one. A black bear can spend up to seven months in its den, without eating, drinking or going to the toilet.",
      viz="hbanimals", vopt={"pick": 0}),
    S("hour", "shot",
      "Its body only cools a few degrees, to around thirty three. But its energy use drops to about a quarter of normal. It lives off its own fat.",
      viz="hbtemp", vopt={"upto": 2}),
    S("hour", "shot",
      "The arctic ground squirrel goes much further. It curls up underground for about eight months, and lets its body cool right down.",
      viz="hbanimals", vopt={"pick": 1}),
    S("hour", "statement",
      "Its body drops below the freezing point of water.",
      title="MINUS 3 C", viz="hbtemp"),
    S("hour", "shot",
      "Scientists measured it at nearly minus three degrees. Its blood doesn't freeze, because it stays perfectly still and very clean of anything ice could grow on. It's supercooled.",
      viz="hbtemp"),
    S("hour", "shot",
      "And here's the closest to home. In Madagascar, a small lemur called the fat-tailed dwarf lemur sleeps for up to seven months in a hollow tree.",
      viz="hbanimals", vopt={"pick": 2}),
    S("hour", "shot",
      "It's a primate, like us. So the ability to hibernate isn't something only distant animals have. It turned up in our own branch of the family tree.",
      viz="hbanimals", vopt={"pick": 2}),

    # ==================== 2. TURNING YOURSELF DOWN ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Hibernation isn't just a long sleep. Sleep is something your brain does every night, with your body still running at full power. Hibernation turns the power down.",
      viz="hbdials"),
    S("week", "shot",
      "Watch a ground squirrel do it. Its heart slows from about two hundred beats a minute, to fewer than ten. It takes just a few breaths a minute.",
      viz="hbdials"),
    S("week", "shot",
      "And its energy use falls to a few per cent of normal. It's like a house in winter with every light off, and the heating turned right down.",
      viz="hbdials"),
    S("week", "shot",
      "Now let's try it on you. Lying still, your body burns about sixteen hundred kilocalories a day, just to keep running. That's your engine idling.",
      viz="hbfuel"),
    S("week", "shot",
      "Turn that down to a quarter, like a bear, and you'd need only about four hundred a day. And you're already carrying a fuel tank: your body fat.",
      viz="hbfuel"),
    S("week", "shot",
      "Each kilogram of fat stores about seven thousand seven hundred kilocalories. Fifteen kilos of it is about a hundred and fifteen thousand.",
      viz="hbfuel"),
    S("week", "statement",
      "Divide one by the other, and you get close to three hundred days.",
      title="ABOUT 290 DAYS", viz="hbfuel"),
    S("week", "shot",
      "That's a rough, best case sum. But it means an ordinary adult already carries enough fuel to sleep through a whole winter, if the body knew how to save it.",
      viz="hbfuel"),
    S("week", "shot",
      "If you like big what ifs worked out with real numbers, follow What If Lab. There's a new one every Sunday.",
      title="FOLLOW: A NEW WHAT IF EVERY SUNDAY", viz="hbbed"),

    # ==================== 3. WHY YOU CAN'T ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "So what stops us? The first problem is your heart. A bear's or a squirrel's heart keeps beating steadily when it's cold. A human heart doesn't.",
      viz="hbheart"),
    S("year", "shot",
      "Cool a person's body below about twenty eight degrees, and the heart's electrical rhythm can fall apart. It starts to quiver instead of pump.",
      viz="hbheart"),
    S("year", "statement",
      "The cold that a squirrel shrugs off would stop a human heart.",
      title="THE HEART IS THE LIMIT", viz="hbheart"),
    S("year", "shot",
      "The second problem is your bones and muscles. Lie still for months, and your body starts taking them apart, because it thinks you don't need them.",
      viz="hbbone"),
    S("year", "shot",
      "Astronauts, floating with no weight on their legs, lose about one per cent of the bone in their hips every month. Six months in bed would leave you weak and fragile.",
      viz="hbbone"),
    S("year", "shot",
      "A bear comes out of its den in spring and simply walks off. It recycles its own waste into new protein, and keeps its bones almost untouched. We don't know how to do that yet.",
      viz="hbbone"),
    S("year", "shot",
      "And hibernation is stranger than it looks. Every week or two, a ground squirrel warms itself all the way back up to normal, for less than a day, then cools down again.",
      viz="hbarousal"),
    S("year", "shot",
      "Those short warm-ups burn most of its winter fuel. Nobody is completely sure why it does them. One idea is that the body needs to make repairs that can't happen in the cold.",
      viz="hbarousal"),
    S("year", "shot",
      "Because in the cold, even the brain changes. In hibernating squirrels, the connections between brain cells shrink back.",
      viz="hbsynapse"),
    S("year", "shot",
      "Then, within hours of warming up, they grow back again. If our brains did that, we'd have to hope everything reconnected the right way.",
      viz="hbsynapse"),

    # ==================== 4. HOW CLOSE WE ARE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Still, doctors already use a little of this. After someone's heart is restarted, hospitals sometimes cool them a few degrees for a day or so, to protect the brain.",
      viz="hbcool", vopt={"upto": 2}),
    S("k1000", "shot",
      "In some heart operations, surgeons cool patients to around twenty degrees. At that temperature, the brain needs so little oxygen that the blood flow can be stopped for a short time.",
      viz="hbcool", vopt={"upto": 3}),
    S("k1000", "shot",
      "And in nineteen ninety nine, in Norway, a young doctor named Anna Bagenholm was trapped under the ice of a frozen stream after a skiing accident.",
      viz="hbcool"),
    S("k1000", "statement",
      "When rescuers reached her, her body was at thirteen point seven degrees. She recovered.",
      title="13.7 C, AND SHE SURVIVED", viz="hbcool"),
    S("k1000", "shot",
      "Then in twenty twenty, two teams found a switch in the brains of mice. Turning on a small group of brain cells sent them into a deep, cold rest that lasted for days.",
      viz="hbmouse"),
    S("k1000", "shot",
      "Mice don't normally hibernate. Yet afterwards, they woke up and carried on as normal, apparently unharmed.",
      viz="hbmouse"),
    S("k1000", "shot",
      "In twenty twenty three, another team did something similar without surgery, by aiming ultrasound at that part of the brain. Their mice cooled a few degrees and slowed down, until the sound was switched off.",
      viz="hbmouse", vopt={"sound": True}),
    S("k1000", "shot",
      "Nobody has done this to a person. But it suggests the control panel for hibernation may already be in many mammal brains, just switched off.",
      viz="hbmouse", vopt={"sound": True}),

    # ==================== 5. ASLEEP TO MARS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So who would want to hibernate first? Probably astronauts. A trip to Mars takes the better part of a year, each way.",
      viz="hbship"),
    S("million", "shot",
      "A sleeping crew would need far less food, water and air. They'd need less room, so the ship could be smaller and lighter. NASA and the European Space Agency have both studied the idea.",
      viz="hbship"),
    S("million", "shot",
      "They'd also be spared months of boredom in a small metal can. Some scientists even hope a cooled body might be a little better at coping with radiation, though that's still unproven.",
      viz="hbship"),
    S("million", "shot",
      "And there's one more tantalising hint. In marmots, a kind of large ground squirrel, the body's own ageing clock seems to slow down while they hibernate.",
      viz="hbarousal"),
    S("million", "statement",
      "Sleep through the winter, and you might age a little slower.",
      title="A SLOWER CLOCK?", viz="hbbed"),
    S("million", "shot",
      "But there's a catch to that dream. You'd miss months of your life every year. The holidays, the snow days, your friends. Winter would happen without you.",
      viz="hbbed"),

    # ==================== 6. WAKING UP ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So, what if humans could hibernate? Here's what we know. Hibernating animals turn themselves down, until their heartbeat, breathing and energy use are a sliver of normal.",
      viz="hbrecap", vopt={"upto": 1}),
    S("payoff", "shot",
      "If your body could do the same, the fat you already carry could last you for months.",
      viz="hbrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "But a human heart loses its rhythm in the cold, and our bones and muscles waste away when we lie still. That's what stops us today.",
      viz="hbrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "And yet cooling already saves lives in hospitals, and mice have been switched into a hibernation-like rest and back. Science is creeping closer.",
      viz="hbrecap"),
    S("payoff", "statement",
      "Maybe one day, the first people to wake up on the way to Mars will say: good morning. It's spring.",
      title="GOOD MORNING. IT'S SPRING.", viz="hbship"),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if you could lie down in November and wake up in March, like a bear? Here's how real hibernators do it, and what stops us.

Inside: black bears, the arctic ground squirrel that cools below freezing, the fat-tailed dwarf lemur (a primate that hibernates), how a body turns itself down, the energy sum for a sleeping human, why a cold human heart fails, bone and muscle loss, the strange warm-ups of hibernators, brain connections that shrink and regrow, medical cooling and Anna Bagenholm's survival at 13.7 C, mice put into a hibernation-like state in 2020 and 2023, and sleeping crews for a trip to Mars.

Sources: Toien et al., Science (2011); Barnes, Science (1989); Dausmann et al., Nature (2004); von der Ohe et al., J. Neurosci. (2006); Gilbert et al., The Lancet (2000); Takahashi et al. and Hrvatin et al., Nature (2020); Yang et al., Nature Metabolism (2023); NASA; ESA; Pinho et al. (2022). Numbers are rounded; the energy sum is a rough best case. All visuals are our own drawings."""

TAGS = "#whatif #hibernation #science #biology #whatiflab"

THUMB = {
    "viz": ("hbbed", {"shift": 470}),
    "lines": [("SLEEP UNTIL", "F4F7FB"), ("SPRING?", "9FD8FF")],
    "sub": "What if humans could hibernate?",
    "size": 120,
}
