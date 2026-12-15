# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "A Coin From a Skyscraper Won't Kill You. Here's Why" (~8.3 min). Fri Mar 26 2027.

The myth: a coin dropped from the top of a skyscraper would hit someone on the street like a bullet. The film works
it out. With no air, a fall from about 380 m ends at about 86 m/s (310 km/h). With air, drag grows with the square of
speed until it balances the coin's weight (terminal velocity); a light, flat, tumbling US cent tops out at about
40 km/h after only about 15 m, and arrives with roughly the energy of an apple dropped from 15 cm. Then why size
decides (the square-cube rule, raindrops, hail, skydivers, Haldane's mouse), the Apollo 15 hammer-and-feather test,
what really makes a falling object dangerous (heavy, compact, pointed), and a safety close: never drop anything.
All visuals are our own drawings.

Facts (checked Dec 15 2026; rounded on screen):
- US one-cent coin: 2.5 g, 19.05 mm diameter (US Mint). Face area about 2.85 cm^2.
- Empire State Building: roof about 380 m (1,250 ft) above the street; 86th-floor deck about 320 m.
- No air: v = sqrt(2 g h) = sqrt(2 x 9.81 x 380) = 86 m/s = 311 km/h; fall time sqrt(2h/g) = 8.8 s.
- Bloomfield (University of Virginia; wind tunnel + balloon drops, reported by Live Science / Scientific American,
  2012): a penny tumbles and flutters, reaches terminal velocity after about 15 m (50 ft), then falls at about
  40 km/h (25 mph); being hit "would feel like being flicked".
- Terminal velocity v_t = sqrt(2 m g / (rho C_d A)); with m = 2.5 g, A = 2.85e-4 m^2, rho = 1.2 kg/m^3 and C_d = 1.2
  (tumbling flat disc): v_t = 11.6 m/s, about 40 km/h, consistent with the measurement.
- Quadratic-drag fall: v(h) = v_t sqrt(1 - exp(-2 g h / v_t^2)); with v_t = 11.1 m/s, 95 % of v_t after about 15 m.
- Energy: no air 0.5 x 0.0025 x 86^2 = 9.3 J (a 1 kg bag dropped from 1 m = 9.8 J); with air 0.5 x 0.0025 x 11.1^2
  = 0.15 J (a 100 g apple dropped from 15 cm = 0.15 J).
- Edge-first estimate: edge area about 19 mm x 1.5 mm, about 10 x smaller -> sqrt(10) = about 3 x faster; an
  edge-on disc is unstable and flips (stated as a rough estimate).
- Big raindrops fall at about 9 m/s, about 30 km/h (Gunn & Kinzer 1949). Belly-down skydiver about 200 km/h
  (55 m/s). Large (softball-size) hail can fall at over 100 km/h (US National Weather Service).
- Ant: terminal speed only a few km/h (light for its size). Head-down skydiver about 250-300 km/h.
- Air density about 1.2 kg/m^3 at sea level. Thrown faster than v_t, drag exceeds weight and the coin slows to v_t.
- Bloomfield: a ballpoint pen falling point first could be dangerous (Scientific American, 2012).
- Apollo 15, 2 August 1971: astronaut David Scott dropped a hammer and a falcon feather on the Moon; they landed
  together (NASA).
- J. B. S. Haldane, "On Being the Right Size" (1926): a mouse dropped down a deep mine shaft walks away; larger
  animals do not (paraphrased on screen).
- Updrafts along a skyscraper's wall can carry light objects sideways or upwards (Bloomfield): stated as "can".
"""

TITLE = "A Coin From a Skyscraper Won't Kill You. Here's Why"
SLUG = "BeyondObvious_Coin_From_a_Skyscraper"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "The Deadly Coin"),
    ("hour",    "A World Without Air"),
    ("week",    "The Air Pushes Back"),
    ("year",    "A Coin Is a Leaf"),
    ("k1000",   "Size Decides"),
    ("million", "What Really Hurts"),
    ("payoff",  "The Verdict"),
]

PAL = {   # Beyond Obvious: deep night, signal orange, signature yellow
    "cold":    ("0e0a14", "FF8A4C", "FFC23D"),
    "hour":    ("0c1226", "73E0FF", "FFC23D"),
    "week":    ("120c18", "FFC23D", "73E0FF"),
    "year":    ("160c14", "FF8A4C", "FFC23D"),
    "k1000":   ("0e1030", "73E0FF", "FF8A4C"),
    "million": ("0c1a1e", "7DE3A0", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: another everyday thing that isn't what it seems. See you then.",
            card="A new film every Friday")
COMMENT = "Did you believe the coin myth before today? Be honest 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You've probably heard it. Drop a coin from the top of a skyscraper, and it could kill someone on the street below.",
      title="A DEADLY COIN?", viz="tower", vopt={"mode": "vacuum"}),
    S("cold", "shot",
      "It sounds right. The building is hundreds of metres tall, the coin has a long way to speed up, and it lands on someone's head.",
      viz="tower", vopt={"mode": "vacuum"}),
    S("cold", "shot",
      "But a physicist actually tested it, with wind tunnels and coins dropped from balloons. And when the coins hit him, he barely felt them.",
      viz="tower", vopt={"mode": "air"}),
    S("cold", "shot",
      "So something is slowing that coin down, a lot. It's invisible, it's all around you, and it's the reason raindrops don't hurt.",
      viz="tumble"),
    S("cold", "shot",
      "Let's work out what really happens on the way down, and what the real danger is.",
      viz="tower", vopt={"mode": "air"}),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. A WORLD WITHOUT AIR ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "First, the scary version. Imagine the Empire State Building, about three hundred and eighty metres to the roof, with all the air taken away.",
      viz="tower", vopt={"mode": "vacuum"}),
    S("hour", "shot",
      "With no air, nothing slows the coin. Gravity speeds it up by almost ten metres a second, every second, the whole way down.",
      viz="tower", vopt={"mode": "vacuum"}),
    S("hour", "shot",
      "The speed at the bottom depends only on the height. Two times gravity times the height, then the square root. For three hundred and eighty metres, that's about eighty six metres a second.",
      viz="vacfall"),
    S("hour", "shot",
      "That's about three hundred and ten kilometres an hour. Faster than a racing car on a straight. The fall would take under nine seconds.",
      viz="vacfall"),
    S("hour", "statement",
      "In a world without air, the myth would be right.",
      title="NO AIR: 310 KM/H", viz="tower", vopt={"mode": "vacuum"}),
    S("hour", "shot",
      "And with no air, everything falls the same way. A coin, a brick, a feather. Weight doesn't matter at all.",
      viz="moonfeather"),
    S("hour", "shot",
      "In nineteen seventy one, on the Moon, where there's no air, astronaut David Scott held up a hammer and a feather and let go of both.",
      viz="moonfeather"),
    S("hour", "shot",
      "They hit the ground at exactly the same moment. Galileo had predicted it more than three hundred years earlier.",
      viz="moonfeather"),

    # ==================== 2. THE AIR PUSHES BACK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "But we don't live on the Moon. Our coin falls through air, and air is not empty. It's a crowd of molecules, and the coin has to shove them out of the way.",
      viz="forces"),
    S("week", "shot",
      "And air isn't as light as it feels. A cubic metre of it has a mass of about one point two kilograms, about the same as a big bottle of water.",
      viz="forces"),
    S("week", "shot",
      "Every molecule it hits pushes back a tiny bit. The faster the coin goes, the more it hits, and the harder each one pushes. Go twice as fast, and the push gets four times stronger.",
      viz="forces"),
    S("week", "shot",
      "Meanwhile, the coin's weight stays the same. So as it speeds up, the push of the air climbs, and climbs, until it's exactly as strong as the weight.",
      viz="forces"),
    S("week", "statement",
      "At that point the coin stops speeding up. It just falls, at the same speed, all the way down.",
      title="TERMINAL VELOCITY", viz="forces"),
    S("week", "shot",
      "Physicists call it terminal velocity, and you can work it out. It depends on the weight, and on how much air the coin has to push aside.",
      viz="dragtex"),
    S("week", "shot",
      "Put in a United States one cent coin. It weighs two and a half grams, and its flat face is big for something so light. The answer comes out at about eleven metres a second.",
      viz="dragtex"),
    S("week", "shot",
      "The shape factor matters too. A flat face square to the air is one of the worst shapes for falling fast. A tumbling coin keeps showing its flat face.",
      viz="dragtex"),
    S("week", "shot",
      "That's about forty kilometres an hour. And the physicist who tested it, Louis Bloomfield, measured just that.",
      viz="speedcurve"),
    S("week", "shot",
      "Here's the part that surprises people. The coin reaches that top speed after falling only about fifteen metres. That's about five floors.",
      viz="speedcurve"),
    S("week", "shot",
      "So dropping it from the eightieth floor is no worse than dropping it from the fifth. The other three hundred and sixty metres add nothing at all.",
      viz="speedcurve"),
    S("week", "shot",
      "Even if you threw the coin down hard, the air would brake it back to the same top speed. Faster than forty, and the push of the air beats the weight.",
      viz="speedcurve"),
    S("week", "shot",
      "You've felt this force yourself. Hold your hand flat out of a car window at forty kilometres an hour. That shove on your palm is the same air that holds the coin back.",
      viz="forces"),

    # ==================== 3. A COIN IS A LEAF ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "And a coin doesn't even fall neatly. It's flat, so it wobbles, flips over, and flutters down, a bit like a leaf.",
      viz="tumble"),
    S("year", "shot",
      "If it could fall perfectly edge first, slicing through the air, it would go roughly three times faster. But it can't stay that way. The air tips it over, again and again.",
      viz="tumble", vopt={"edge": True}),
    S("year", "shot",
      "So how hard does it hit? Think in energy. With no air, the coin would land with about nine joules. Like a bag of sugar dropped on your head from a metre up. That would really hurt.",
      viz="energy"),
    S("year", "shot",
      "With air, it lands with about point one five joules. About sixty times less. Like an apple dropped on your head from the height of your hand.",
      viz="energy"),
    S("year", "statement",
      "A coin from a skyscraper stings. It doesn't kill.",
      title="IT STINGS. IT DOESN'T KILL.", viz="energy"),
    S("year", "shot",
      "Bloomfield said being hit felt like a flick on the forehead, and not even a hard one. A coin once bounced right off his face.",
      viz="tumble"),
    S("year", "shot",
      "If you like finding out the real answer behind things like this, follow Beyond Obvious. There's a new film every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="tumble"),

    # ==================== 4. SIZE DECIDES ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So why do some things fall gently, and others fall hard? The secret is size, and a simple rule about shapes.",
      viz="cubes"),
    S("k1000", "shot",
      "Make something twice as big in every direction. The area the air pushes on grows four times. But the weight grows eight times, because there's more inside it, in every direction.",
      viz="cubes"),
    S("k1000", "shot",
      "So the bigger something is, the more weight each bit of its surface has to hold up against the air, and the faster it falls. Small things are light for their size.",
      viz="cubes"),
    S("k1000", "shot",
      "An ant is so light for its size that its top speed is only a few kilometres an hour. It can fall from any height you like, and walk away.",
      viz="cubes"),
    S("k1000", "shot",
      "Look at the numbers. A big raindrop falls at about thirty kilometres an hour. That's why rain patters, instead of pelting you like gravel.",
      viz="terminals", vopt={"upto": 1}),
    S("k1000", "shot",
      "A coin, about forty. But a large hailstone, heavy and round, can fall at over a hundred. That's why big hail dents cars.",
      viz="terminals", vopt={"upto": 3}),
    S("k1000", "shot",
      "And a skydiver, lying flat, tops out at about two hundred kilometres an hour. Heavy enough to fall fast, and big enough not to fall faster.",
      viz="terminals"),
    S("k1000", "shot",
      "Tuck into a dive, head first, and a skydiver can get close to three hundred. Same person, same weight. They've just made themselves smaller to the air.",
      viz="terminals"),
    S("k1000", "shot",
      "The biologist J. B. S. Haldane put it vividly in nineteen twenty six. Drop a mouse down a deep mine shaft, he wrote, and it lands with a slight shock, and walks away.",
      viz="haldane"),
    S("k1000", "statement",
      "For something small enough, air is a parachute that's always open.",
      title="AIR IS A PARACHUTE", viz="cubes"),

    # ==================== 5. WHAT REALLY HURTS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "So is it safe to drop things off tall buildings? Absolutely not. The coin is harmless because it's light, flat and tumbles. Change any of that, and the story changes.",
      viz="hazards"),
    S("million", "shot",
      "Something heavy and compact, like a steel bolt or a tool, has a lot of weight and very little surface. The air barely slows it, and it keeps speeding up far longer.",
      viz="hazards"),
    S("million", "shot",
      "Something pointed hits on a tiny area, so all its energy goes into one spot. That's what makes falling objects dangerous, not the height alone.",
      viz="hazards"),
    S("million", "shot",
      "Bloomfield pointed out that even a ballpoint pen, falling point first, could be far more dangerous than any coin.",
      viz="hazards"),
    S("million", "shot",
      "It's why workers on building sites wear hard hats, and why tools up high are tied on. A dropped spanner is a real danger. A dropped coin isn't.",
      viz="hazards", vopt={"hat": True}),
    S("million", "statement",
      "It's not how far something falls. It's what's falling.",
      title="IT'S WHAT'S FALLING", viz="hazards", vopt={"hat": True}),
    S("million", "shot",
      "And on a real skyscraper there's one more twist. Wind hitting the building often rushes up its walls.",
      viz="updraft"),
    S("million", "shot",
      "A light, fluttering coin can be pushed sideways, and end up on a ledge or a lower roof. It may never reach the street at all.",
      viz="updraft"),

    # ==================== 6. THE VERDICT ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So here's the whole story. With no air, a coin from a skyscraper would land at about three hundred and ten kilometres an hour.",
      viz="coinrecap", vopt={"upto": 1}),
    S("payoff", "shot",
      "But air pushes back, harder the faster it goes, until the push balances the coin's weight.",
      viz="coinrecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "A light, flat coin reaches that balance after about fifteen metres, at about forty kilometres an hour, and then just flutters.",
      viz="coinrecap", vopt={"upto": 3}),
    S("payoff", "shot",
      "It lands with about as much energy as a flick. The myth gets the height right, and the air completely wrong.",
      viz="coinrecap"),
    S("payoff", "shot",
      "And the rule behind it all: the heavier something is for its size, the faster it falls through air. A thin coin is very light for the face it shows the air.",
      viz="terminals"),
    S("payoff", "statement",
      "Please don't test it, though. Never drop anything from a height where people walk. Just know the air has your back.",
      title="THE AIR HAS YOUR BACK", viz="tumble"),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """You've heard it: a coin dropped from the top of a skyscraper could kill someone on the street. Here's the real physics.

Inside: what a fall from about 380 m would do with no air (v = sqrt(2gh), about 310 km/h), the Apollo 15 hammer and feather on the Moon, how air pushes back until it balances a coin's weight (terminal velocity), why a US cent tops out at about 40 km/h after only about 15 m, why it flips and flutters like a leaf, the energy it lands with, the square-cube rule (raindrops, hail, skydivers, Haldane's mouse), what really makes falling objects dangerous, and why you should still never drop anything from a height.

Sources: L. Bloomfield (University of Virginia) wind-tunnel and balloon tests, reported by Live Science / Scientific American (2012); US Mint coin specifications; NASA (Apollo 15, 1971); R. Gunn & G. D. Kinzer (1949); US National Weather Service (hail); J. B. S. Haldane, "On Being the Right Size" (1926). Figures are rounded. All visuals are our own drawings."""

TAGS = "#physics #science #mythbusting #terminalvelocity #beyondobvious"

THUMB = {
    "viz": ("tower", {"mode": "air", "shift": 560}),
    "lines": [("DEADLY", "F4F7FB"), ("COIN?!", "FFC23D")],
    "sub": "What really happens when a coin falls from a skyscraper.",
    "size": 120,
}
