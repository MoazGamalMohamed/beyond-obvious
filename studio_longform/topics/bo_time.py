# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Why Time Speeds Up as You Get Older (and How to Slow It Down)" (~10 min).

One self-relevant claim: the years really do feel faster as you age, but no clock changed. The brain builds
the feeling of time, mostly from new memories, so routine makes years vanish and novelty makes them long.

Facts (checked; numbers rounded on screen):
- Gravitational time dilation dt/t ~ g h / c^2: head vs feet (h ~ 1.7 m) ~ 1.9e-16 -> < 1 microsecond over 80 years.
- Paul Janet (1877) ratio idea: a year is 1/age of the life so far (20% at 5, 2% at 50). If each year counts as
  1/age, felt length of ages t1..t2 is ln(t2/t1): each doubling feels the same.
- Wittmann & Lehnhoff, Psychol. Rep. 97 (2005): 499 people aged 14-94 (Germany/Austria). Everyone reported
  time passing quickly; no age effect for the last week/month; perceived speed of the LAST DECADE rose with
  age up to ~50, then plateaued. Adults 20-59 chose time-pressure metaphors most often.
- William James (Principles of Psychology, 1890): fewer novel events make adult years seem shorter in retrospect.
- Reminiscence bump: older adults recall a disproportionate share of memories from ~ages 10-30
  (Rubin, Wetzler & Nebes 1986). Holiday paradox (C. Hammond).
- Stetson, Fiesta & Eagleman, PLoS ONE 2(12) e1295 (2007): 31 m backward free fall into a net (~2.5 s);
  own-fall duration recalled ~36% longer; could not read the fast "perceptual chronometer" in flight.
- Hoagland (1933): his feverish wife's counted "minute" got shorter as her temperature rose; confirmed by
  later work (e.g. Wearden & Penton-Voak 1995): higher body temperature, faster inner clock.
- Ogden, PLoS ONE 15(7) e0235871 (2020): 604 UK adults in lockdown, >80% reported a changed passage of time.
- In-the-moment duration depends on attention to time (attentional-gate models; "a watched pot").
- Chronostasis / stopped-clock illusion: Yarrow et al., Nature 414, 302 (2001).
"""

TITLE = "Why Time Speeds Up as You Get Older"
SLUG = "BeyondObvious_Why_Time_Speeds_Up"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "The Clock Didn't Change"),
    ("week",    "A Smaller Slice of Life"),
    ("year",    "Your Brain Counts Memories"),
    ("k1000",   "When Seconds Stretch"),
    ("million", "Why Adult Years Vanish"),
    ("payoff",  "How to Make Time Slow Down"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "7FB8FF", "FFC23D"),
    "week":    ("120e2a", "FFC23D", "FF7A5C"),
    "year":    ("0f1030", "33D1BF", "FFC23D"),
    "k1000":   ("101236", "FF9A7A", "FFC23D"),
    "million": ("140e22", "FFB23D", "FF6B4A"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

CLIPS = {}


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "When you were a kid, one summer lasted forever. Now a whole year can vanish between one birthday and the next. You're not imagining it. Almost everyone feels it.",
      title="WHERE DID THE YEAR GO?", imgs=["children playing in summer sprinkler"]),
    S("cold", "shot",
      "But the clocks haven't changed. A year at forty is exactly as long as a year at eight. What changed is the way your brain measures time.",
      cap="Same clock. A different brain.", imgs=["old clock face closeup", "birthday cake candles"]),
    S("cold", "statement",
      "And once you know how it does that, you can make your years feel long again. By the end of this video, you'll know exactly how.",
      title="YOU CAN SLOW IT DOWN", imgs=["hourglass sand"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE CLOCK DIDN'T CHANGE ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, let's rule out physics. Time really can run at different speeds. A clock on a mountaintop ticks a tiny bit faster than one at sea level, because it sits higher in Earth's gravity.",
      cap="Higher up, clocks tick faster", imgs=["mountain summit observatory"]),
    S("hour", "equation",
      "That even happens across your own body. Your head is higher than your feet, so it ages faster. But over a whole lifetime, the difference adds up to less than a millionth of a second.",
      tex=r"$\frac{\Delta t}{t}\;\approx\;\frac{g\,h}{c^{2}}\;\approx\;2\times10^{-16}$",
      sub="your head vs. your feet: less than a millionth of a second in a lifetime"),
    S("hour", "shot",
      "So nothing out there is speeding up. And here's the strange part: you don't have a sense organ for time. There's no eye for it, no ear for it. Your brain has to build the feeling from scratch.",
      cap="There is no sense organ for time", imgs=["human brain model"]),
    S("hour", "shot",
      "It builds that feeling in two different ways. One is how time feels while you're living it. The other is how long it seems when you look back. And the two don't always agree.",
      cap="Living it vs. looking back", imgs=["person looking out window rain"]),
    S("hour", "shot",
      "In the moment, the rule is attention. Watch the clock and time drags. Get lost in a game or a film, and an hour disappears. A watched pot really does seem to take forever to boil.",
      cap="Living it: attention sets the speed", imgs=["pot of boiling water on stove"]),
    S("hour", "shot",
      "Looking back, the rule is different. Your brain doesn't replay the clock. It counts what happened. And that is where the years start to slip away.",
      cap="Looking back: the brain counts what happened", imgs=["old family photo album"]),

    # ==================== 2. A SMALLER SLICE OF LIFE ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "The oldest explanation goes back to 1877. The French philosopher Paul Janet noticed that every new year is a smaller slice of the life you've lived so far.",
      cap="Paul Janet, 1877", viz="slice"),
    S("week", "shot",
      "When you're five, one year is a fifth of your whole life. At fifty, it's just one fiftieth. Each year is a thinner slice than the last, so it feels shorter.",
      cap="Age 5: 20% of your life · Age 50: 2%", viz="slice"),
    S("week", "equation",
      "If that's how it works, then time feels logarithmic. Every time your age doubles, the stretch you just lived feels about the same length.",
      tex=r"$T_{\mathrm{felt}}\;\propto\;\ln\frac{\mathrm{age}_{2}}{\mathrm{age}_{1}}$",
      sub="if each year counts in proportion to your age", viz="logline"),
    S("week", "shot",
      "Which would mean the five years from five to ten feel as long as the ten years from ten to twenty, or the forty years from forty to eighty.",
      cap="Every doubling of your age feels the same", viz="logline"),
    S("week", "statement",
      "It's a neat idea. But when scientists actually asked people, it didn't fully hold up.",
      title="BUT IS IT TRUE?", imgs=["questionnaire survey form pen"]),
    S("week", "shot",
      "In 2005, researchers in Munich surveyed nearly five hundred people, aged from fourteen to ninety-four. How fast did the last week go by? The last month? The last ten years?",
      cap="499 people · ages 14 to 94", imgs=["crowd of people of different ages"]),
    S("week", "shot",
      "Almost everyone said time was flying. Teenagers too. And for the last week or the last month, age made no difference at all.",
      cap="Teenagers said time flies too", imgs=["teenagers laughing together"]),
    S("week", "shot",
      "Only one question showed a pattern. How fast did the last ten years go? The older people were, the faster that decade seemed, up to about the age of fifty. After that, it levelled off.",
      cap="Only the last decade sped up with age", imgs=["calendar pages"]),
    S("week", "statement",
      "So it isn't just the size of the slice. Something else makes the years disappear, and the clue is in your memory.",
      title="THE CLUE IS MEMORY", imgs=["old family photo album"]),

    # ==================== 3. YOUR BRAIN COUNTS MEMORIES ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "statement",
      "Try this. Think of last Tuesday. Not much there, is there? Now think of your first day at a new school. You can probably still see it.",
      title="TRY IT NOW", sub="last Tuesday vs. your first day at school", imgs=["school classroom desks"]),
    S("year", "shot",
      "When you look back, your brain judges how long a stretch of time was by how many new memories it holds. Lots of firsts, and it feels long. The same routine over and over, and it folds up into almost nothing.",
      cap="More new memories = a longer past", viz="memdots"),
    S("year", "shot",
      "The psychologist William James spotted this back in 1890. Youth is packed with firsts: first friends, first trips, first jobs. Adult years fill up with routine, and the days blur together.",
      cap="William James, 1890", imgs=["william james psychologist portrait"]),
    S("year", "shot",
      "You can see it in how we remember our lives. Ask older adults to recall the moments of their lives, and an outsized share come from roughly the ages of ten to thirty. Psychologists call it the reminiscence bump.",
      cap="The reminiscence bump", viz="memdots"),
    S("year", "shot",
      "And look at the very start of the line. Almost nothing. Most people can't remember anything from before the age of about three. It's called childhood amnesia, and it's why your first years seem to have happened to someone else.",
      cap="Childhood amnesia: almost nothing before 3", viz="memdots"),
    S("year", "shot",
      "It also explains a strange puzzle called the holiday paradox. A week away somewhere new flies by while you're there. But looking back, it feels huge, because it's crammed with new memories.",
      cap="The holiday paradox", imgs=["backpackers hiking mountain trail"]),
    S("year", "shot",
      "A boring afternoon in a waiting room is the opposite. It drags while you're stuck in it. But afterwards it shrinks to almost nothing, because nothing new got recorded.",
      cap="Boring: drags now, shrinks later", imgs=["empty waiting room chairs"]),

    # ==================== 4. WHEN SECONDS STRETCH ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Time can also seem to stretch in the moment. People in car crashes often say everything went into slow motion. So in 2007, the neuroscientist David Eagleman decided to test it, by dropping people off a tower.",
      cap="David Eagleman, 2007", imgs=["amusement park drop tower ride"]),
    S("k1000", "shot",
      "Volunteers fell thirty-one metres, backwards, into a safety net. The whole fall took about two and a half seconds.",
      cap="A 31 m free fall · about 2.5 seconds", imgs=["amusement park free fall ride"]),
    S("k1000", "stat",
      "Afterwards, they remembered their own fall as lasting about a third longer than other people's.",
      num=36, suffix="%", title="longer, in their memory", imgs=["amusement park drop tower ride"]),
    S("k1000", "shot",
      "But during the fall, they wore a wrist display flashing numbers too fast to read. If their brains had really switched to slow motion, they could have read them. They couldn't.",
      cap="No slow motion during the fall", imgs=["digital stopwatch display"]),
    S("k1000", "statement",
      "Fear doesn't slow time down. It makes your brain record more, so the memory comes out longer.",
      title="FEAR RECORDS MORE", imgs=["roller coaster riders screaming"]),
    S("k1000", "shot",
      "Your body temperature plays with your inner clock too. In the 1930s, the physiologist Hudson Hoagland asked his wife, who was in bed with a fever, to count off a minute. The higher her fever, the faster she counted. Later experiments backed him up: warm the body, and the inner clock runs faster.",
      cap="Hudson Hoagland, 1930s", imgs=["medical thermometer fever"]),
    S("k1000", "statement",
      "Try this one right now. Glance suddenly at a clock with a ticking second hand. The very first tick seems to hang there, a little longer than the ones after it.",
      title="TRY IT NOW", sub="glance suddenly at a ticking clock", imgs=["wall clock second hand"]),
    S("k1000", "shot",
      "It's called the stopped-clock illusion. While your eyes jump, your brain blanks out the blur. Then it fills the gap with the first thing you see, so that first second really does feel longer.",
      cap="The stopped-clock illusion", imgs=["clock face closeup"]),

    # ==================== 5. WHY ADULT YEARS VANISH ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So put it all together. When you're young, almost everything is new. Your brain records it all, and looking back, those years feel enormous.",
      cap="Young: everything is new", imgs=["children exploring forest"]),
    S("million", "shot",
      "As an adult, you take the same route to work, eat the same lunch, scroll the same feeds. Your brain stops taking notes. And days that leave no new memories leave no time behind.",
      cap="Routine leaves no memories", imgs=["commuters subway rush hour"]),
    S("million", "shot",
      "And you're busier. In that same survey, adults between twenty and sixty were the most likely to describe time as pressure: something that is always running out.",
      cap="Ages 20 to 59: time feels like pressure", imgs=["busy office desk"]),
    S("million", "shot",
      "When you're rushing, you're not noticing time, and you're not making memories. Then you look up, and the year is gone.",
      cap="Rushing: no attention, no memories", imgs=["calendar"]),
    S("million", "shot",
      "Millions of people felt this during the pandemic lockdowns. In one UK study of six hundred people, more than eight in ten said time had felt strange. For some it crawled, for others it raced, and the endless same-looking days later blurred into one.",
      cap="Lockdown: 8 in 10 felt time warp", imgs=["empty city street lockdown"]),
    S("million", "statement",
      "Time isn't speeding up. It's going unrecorded.",
      title="TIME ISN'T SPEEDING UP", sub="it's going unrecorded", imgs=["blank notebook pages"]),

    # ==================== 6. HOW TO MAKE TIME SLOW DOWN ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "statement",
      "So can you make your years feel longer? Yes. Give your brain something new to record.",
      title="GIVE YOUR BRAIN SOMETHING NEW", imgs=["sunrise over hills"]),
    S("payoff", "shot",
      "Go somewhere you've never been, even a street in your own town you've never walked down. New places force your brain to pay attention.",
      cap="1. Go somewhere new", imgs=["walking in a new city street"]),
    S("payoff", "shot",
      "Learn something hard. A language, an instrument, a sport. Every first is a new memory.",
      cap="2. Learn something hard", imgs=["learning to play guitar"]),
    S("payoff", "shot",
      "Meet new people, and say yes to the odd invitation. A new face and a new conversation are some of the strongest firsts your brain can get.",
      cap="3. Meet someone new", imgs=["friends talking at a cafe"]),
    S("payoff", "shot",
      "Break your routine on purpose. Take a different route home tonight. Eat somewhere new. Small changes leave marks.",
      cap="4. Break the routine", imgs=["fork in the road"]),
    S("payoff", "shot",
      "And notice your days. Write one line about each one, or take one photo. When you look back, there will be a lot more there.",
      cap="5. Notice your days", imgs=["writing in a journal"]),
    S("payoff", "statement",
      "You can't add hours to the day. But you can make sure each one leaves something behind. Make this the year that feels long.",
      title="MAKE THIS A LONG YEAR", imgs=["children playing in summer sprinkler"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Why did summers last forever when you were a kid, while a whole year now vanishes? No clock changed. Your brain did.

We rule out physics (your head really does age faster than your feet, by less than a millionth of a second in a lifetime), test the 1877 "smaller slice of life" idea against a survey of 499 people aged 14 to 94, see why your brain measures the past in new memories (the reminiscence bump and the holiday paradox), drop volunteers off a tower to find out whether fear slows time, try the stopped-clock illusion, see what lockdown did to millions of people's sense of time, and finish with five simple ways to make your years feel long again.

Survey: Wittmann & Lehnhoff (2005). Free-fall study: Stetson, Fiesta & Eagleman (2007)."""

TAGS = "#time #psychology #brain #memory #science #beyondobvious"

THUMB = {
    "img": "old clock face closeup",
    "lines": [("WHY TIME", "F4F7FB"), ("SPEEDS UP", "FFC23D")],
    "sub": "...and how to slow it down",
    "size": 120,
}
