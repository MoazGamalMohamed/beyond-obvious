# -*- coding: utf-8 -*-
"""What If Lab: "What If You Drove Into a Flooded Road?" (long-form, ~8.3 min). Slot: Sun 28 Feb 2027.

Premise: it's night, it's been raining for hours, and the road ahead disappears into dark water. It looks shallow.
What happens if you keep going? The film works it out with two lines of physics: Archimedes (water lifts the car)
and drag (moving water pushes it sideways), then the door you can't open and the escape sequence. Safety rule from
the US National Weather Service ("Turn Around Don't Drown"). Dramatised with our own drawings only: no real
accident footage, no cars or people in real floods.

Fact notes (checked Dec 15 2026; rounded on screen):
- NWS Turn Around Don't Drown: 6 in (15 cm) of fast-moving water can knock over an adult; 12 in (30 cm) of rushing
  water can carry away most cars; 2 ft (60 cm) can carry away SUVs and trucks. Over half of all flood-related
  drownings occur when a vehicle is driven into hazardous flood water. Flood water can hide a washed-out road.
- Rule of thumb (NWS/USGS flood-safety pages): for each foot (30 cm) the water rises up the side of a car, the car
  displaces about 1,500 lb (680 kg) of water, i.e. it effectively weighs that much less. Archimedes: F_b = rho g V.
- Grip: tyre-road friction on a wet road, mu about 0.5 (0.4-0.7). 1,500 kg car: 0 cm 1,500 kg on the tyres;
  30 cm about 820 kg (grip about 4,000 N); 60 cm about 140 kg.
- Drag of moving water F = 1/2 rho C_d A v^2, rho = 1,000 kg/m^3, C_d ~ 1 (bluff body side-on), A = 0.3 m x 4.5 m
  = 1.35 m^2: v = 2 m/s -> ~2,700 N; v = 3 m/s -> ~6,100 N; equals 4,000 N at ~2.4 m/s (a jog, ~9 km/h).
  Water is ~800 times denser than air (1,000 vs 1.2 kg/m^3). Order-of-magnitude estimates, said as such.
- Door: hydrostatic force F = rho g w d^2 / 2 (pressure grows with depth); w = 1.1 m, d = 0.6 m -> ~1,900 N,
  like holding up ~200 kg. Doors become very hard to open once water is well up the outside.
- Escape (Gordon Giesbrecht, University of Manitoba, cold-water/vehicle-submersion research): Seatbelts off, Windows
  open, Out, Children first (oldest first so they can help). A car usually floats for a short time (roughly 30 s to
  2 min) before it sinks; electric windows often keep working for a short while, so open them immediately.
  Don't wait for the car to fill to "equalise pressure".
"""

TITLE = "What If You Drove Into a Flooded Road?"
SLUG = "WhatIfLab_If_You_Drove_Into_a_Flooded_Road"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Road Disappears"),
    ("hour",    "How Deep Is Too Deep"),
    ("week",    "Water Lifts the Car"),
    ("year",    "Water Pushes the Car"),
    ("k1000",   "The Door Won't Open"),
    ("million", "Why People Drive In"),
    ("payoff",  "Turn Around"),
]

PAL = {
    "cold":    ("05070d", "73E0FF", "FFB347"),
    "hour":    ("060a12", "73E0FF", "FFB347"),
    "week":    ("07080f", "9FD8FF", "FF8A4C"),
    "year":    ("0a0807", "FFB347", "73E0FF"),
    "k1000":   ("050a14", "FFD36B", "73E0FF"),
    "million": ("07060f", "B9A0FF", "FFD36B"),
    "payoff":  ("0a0807", "FFD36B", "73E0FF"),
}

CLIPS = {
    # NASA public domain: GPM/IMERG rainfall over the Caribbean (Hurricane Matthew, no on-screen text) and the
    # GPM monsoon rainfall globe (cropped past its legend).
    "rainmap": dict(url="http://images-assets.nasa.gov/video/GSFC_20161007_IMERG_m12389_Matthew_WS/GSFC_20161007_IMERG_m12389_Matthew_WS~orig.mp4", credit="NASA Goddard / GPM IMERG (public domain)", ss=0.0, t=26.0),
    "rainglobe": dict(url="http://images-assets.nasa.gov/video/GSFC_20160623_GPM_m12255_Monsoon_4K/GSFC_20160623_GPM_m12255_Monsoon_4K~orig.mp4", credit="NASA Goddard / GPM (public domain)", ss=17.0, t=30.0, crop="iw*0.62:ih*0.62:iw*0.30:ih*0.12"),
}

NEXT = dict(when="Next Sunday", title="WHAT IF AN ASTEROID HIT THE OCEAN?",
            line="Next Sunday: what if an asteroid hit the ocean? Why a splash can be worse than a crater, and how big the wave would really get.",
            card="Next Sunday: What If an Asteroid Hit the Ocean?")
COMMENT = "Be honest: before this video, would you have driven through 30 cm of water? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "It's night. It's been raining for hours. You come round a bend, and the road ahead just disappears, into a sheet of dark, still water.",
      title="THE ROAD DISAPPEARS", viz="roadflood"),
    S("cold", "shot",
      "It doesn't look deep. Maybe up to the hubcaps. You can see the road coming back out on the other side. You're nearly home.",
      viz="roadflood", vopt={"level": 0.9}),
    S("cold", "shot",
      "What if you just keep going?",
      viz="floatcar", vopt={"depth": 0.5}),
    S("cold", "statement",
      "In the United States, more than half of all flood drownings happen exactly like this. Someone drives into water they thought was shallow.",
      title="MORE THAN HALF", viz="drownstat"),
    S("cold", "shot",
      "So let's work out what the water actually does to a car. It takes two pieces of physics you learned at school, and they explain why a puddle you could wade through can carry away a car.",
      imgs=["clip:rainmap@4*0.7"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. HOW DEEP IS TOO DEEP ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Heavy rain can drop more water in an hour than the drains can carry away, and it collects in the lowest place it can find. Very often, that's a road.",
      imgs=["clip:rainglobe@0*0.7"]),
    S("hour", "shot",
      "And it can happen fast. In a flash flood the water can rise in minutes, so a road that was dry when you left home can be under water when you drive back.",
      imgs=["clip:rainmap@10*0.7"]),
    S("hour", "shot",
      "The US National Weather Service has numbers for how much moving water it takes to be dangerous, and they're shockingly small.",
      viz="depthscale", vopt={"upto": 1}),
    S("hour", "shot",
      "Fifteen centimetres, about ankle deep, can knock an adult off their feet.",
      viz="depthscale", vopt={"upto": 1}),
    S("hour", "shot",
      "Thirty centimetres, not even knee deep, can carry away most cars.",
      viz="depthscale", vopt={"upto": 2}),
    S("hour", "shot",
      "And sixty centimetres can carry away big SUVs and pickup trucks. Two tonnes of metal, moved by water you could stand up in.",
      viz="depthscale"),
    S("hour", "statement",
      "A car weighs a tonne and a half. So how can a few centimetres of water move it?",
      title="HOW?", viz="depthscale"),

    # ==================== 2. WATER LIFTS THE CAR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "The first piece of physics is two thousand years old. Archimedes worked out that anything sitting in water gets pushed upward, with a force equal to the weight of the water it moves aside.",
      viz="archi"),
    S("week", "shot",
      "A car is basically a sealed metal box full of air. As the water rises up its sides, the box pushes more and more water out of the way, and the water pushes back up.",
      viz="floatcar", vopt={"depth": 1.0}),
    S("week", "shot",
      "The National Weather Service rule of thumb is that every thirty centimetres of water up the side takes about six hundred and eighty kilograms off a car's weight. That's fifteen hundred pounds for every foot.",
      viz="archi"),
    S("week", "shot",
      "So at thirty centimetres, a tonne-and-a-half car is only pressing on the road with about eight hundred kilos.",
      viz="floatcar", vopt={"depth": 1.0}),
    S("week", "shot",
      "At sixty centimetres, it's down to a hundred and forty. Less than two adults. The car is barely touching the ground. It's about to become a boat.",
      viz="floatcar", vopt={"depth": 2.0}),
    S("week", "shot",
      "That's the same reason ships float. A steel ship weighs thousands of tonnes, but it's a hollow shape that pushes aside more water than it weighs. A car is a small, leaky version of the same thing.",
      viz="archi"),
    S("week", "shot",
      "And that matters because everything that keeps a car on the road, braking, steering, simply staying put, comes from the tyres pressing down. Grip is roughly the weight on the tyres, times a number for how sticky the road is. On a wet road, about a half.",
      viz="gripbars", vopt={"upto": 2}),
    S("week", "statement",
      "Water doesn't have to sweep the car away. First, it quietly takes away its weight.",
      title="FIRST IT LIFTS", viz="gripbars"),

    # ==================== 3. WATER PUSHES THE CAR ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Now the second piece of physics. Flood water is rarely still. It's flowing across the road, and moving water pushes on anything in its way.",
      imgs=["clip:rainmap@14*0.7"]),
    S("year", "shot",
      "The push is called drag. It depends on how dense the fluid is, how much area faces the flow, and the speed of the water, squared.",
      viz="dragpush"),
    S("year", "shot",
      "Water is about eight hundred times denser than air. That's why a breeze barely nudges you, but a current of the same speed can knock you flat.",
      viz="dragpush"),
    S("year", "shot",
      "Take thirty centimetres of water flowing along the side of a car. At two metres a second, a brisk walk, it pushes with about two thousand seven hundred newtons. At three metres a second, over six thousand.",
      viz="pushcurve"),
    S("year", "shot",
      "Remember the grip we had left: about four thousand newtons. The two lines cross at around two and a half metres a second. A jogging pace.",
      viz="pushcurve"),
    S("year", "shot",
      "These are rough numbers for a typical car, but the shape is what matters. Because of that speed squared, a current twice as fast pushes four times as hard.",
      viz="pushcurve"),
    S("year", "shot",
      "And the water doesn't have to carry the car far. Slide it a metre or two off the edge of the road, into the deeper water beside it, and it's floating completely.",
      viz="floatcar", vopt={"depth": 2.0}),
    S("year", "statement",
      "Water lifts the car off its grip, then pushes it sideways. Thirty centimetres is enough.",
      title="THEN IT PUSHES", viz="floatcar", vopt={"depth": 2.0}),

    # ==================== 4. THE DOOR WON'T OPEN ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So the car starts to drift. Now what? Most people's first instinct is to open the door.",
      viz="doorpush"),
    S("k1000", "shot",
      "But water pressure grows with depth. The total push on a door grows with the depth squared. With sixty centimetres of water outside a normal door, the water presses in with about nineteen hundred newtons. Like trying to lift two hundred kilos.",
      viz="doorpush"),
    S("k1000", "shot",
      "And a drifting car doesn't float for long. Researchers who study cars sinking in water have found the floating stage often lasts only somewhere from half a minute to a couple of minutes.",
      viz="floatcar", vopt={"depth": 2.0}),
    S("k1000", "shot",
      "That short window is your chance. The researcher Gordon Giesbrecht, who has ridden sinking cars into the water himself to study this, teaches four words.",
      viz="swoc", vopt={"upto": 1}),
    S("k1000", "shot",
      "His tests showed that people lose precious time trying to call for help or waiting for the car to fill up so the door will open. The window is the way out, and the time to use it is right at the start.",
      viz="swoc", vopt={"upto": 2}),
    S("k1000", "shot",
      "Seatbelt off. Window open, right away, while the electrics still work. Out, through the window. And children first, oldest first, so they can help the younger ones.",
      viz="swoc"),
    S("k1000", "statement",
      "Don't wait for the door. Use the window, and go.",
      title="SEATBELT. WINDOW. OUT.", viz="swoc"),

    # ==================== 5. WHY PEOPLE DRIVE IN ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So why do so many people drive in? Partly because the danger is invisible. At night, flood water is a black mirror. You can't see how deep it is, or how fast it's moving underneath.",
      viz="roadflood", vopt={"level": 1.0}),
    S("million", "shot",
      "And you can't see the road. Fast water can strip the tarmac and dig out the ground beneath it. The surface looks the same, but the road may not even be there any more.",
      viz="washout"),
    S("million", "shot",
      "Even the surface lies. Smooth, glassy water can be moving at running pace, because the fastest current is often just below the surface.",
      viz="roadflood", vopt={"level": 1.0}),
    S("million", "shot",
      "Big vehicles make people feel safe. But the numbers barely change. An SUV is heavier, but it's also a bigger box, so it floats too, at just sixty centimetres.",
      viz="depthscale"),
    S("million", "shot",
      "If this changed how you'll look at the next flooded road, follow What If Lab. There's a new what if every Sunday.",
      title="FOLLOW: A NEW FILM EVERY SUNDAY", imgs=["clip:rainglobe@12*0.7"]),
    S("million", "statement",
      "The danger isn't the water you can see. It's the weight it takes and the push you can't.",
      title="INVISIBLE DANGER", viz="washout"),

    # ==================== 6. TURN AROUND ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So what should you actually do? The National Weather Service turned the answer into four words, and put them on road signs.",
      viz="turnaround"),
    S("payoff", "shot",
      "Turn around, don't drown. If water covers the road, you don't drive through it, and you don't walk through it. You find another way, or you wait.",
      viz="turnaround"),
    S("payoff", "shot",
      "Here's everything in one place. Thirty centimetres of water can float a car, because every thirty centimetres takes about six hundred and eighty kilograms off its weight.",
      viz="flrecap", vopt={"upto": 1}),
    S("payoff", "shot",
      "Moving water pushes with the speed squared, so a current at jogging pace can shove a light car off the road. And you can't see the road under the water. It may not be there at all.",
      viz="flrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "And if you're ever in the water: seatbelt, window, out, children first. Don't wait for the door.",
      viz="flrecap"),
    S("payoff", "statement",
      "It looked like a puddle. That's exactly why it's dangerous. Turn around.",
      title="TURN AROUND", viz="turnaround"),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """It's night, it's raining, and the road ahead disappears into dark water. It looks shallow. What if you keep driving?

Inside: why 30 cm of moving water can carry away most cars (US National Weather Service), Archimedes and the 680 kg that every 30 cm of water takes off a car's weight, the drag of moving water and why a jog-speed current can push a car off the road, why the door won't open, the escape sequence from vehicle-submersion research (Seatbelt, Window, Out, Children first), and why "Turn Around, Don't Drown" is the whole answer.

Sources: US National Weather Service, Turn Around Don't Drown; NWS/USGS flood-safety guidance (1,500 lb per foot of water); Gordon Giesbrecht, University of Manitoba (vehicle submersion research). The force numbers are rounded estimates for a typical car. All scenes are drawings: no real accidents are shown. Rainfall footage: NASA GPM (public domain)."""

TAGS = "#whatif #flood #physics #safety #whatiflab"

THUMB = {
    "viz": ("floatcar", {"depth": 2.0}),
    "lines": [("30 CM OF WATER", "F4F7FB"), ("FLOATS A CAR", "73E0FF")],
    "sub": "What if you drove into a flooded road?",
    "size": 112,
}
