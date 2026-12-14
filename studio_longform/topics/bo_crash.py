# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "A 50 km/h Crash Hits Like Falling 10 Metres" (~8.5 min). Fri Feb 19 2027.

Fifty feels slow: it's the speed limit in most towns. But the speed you hit something at is the speed you'd reach
falling from a height, h = v^2 / 2g, and for 50 km/h that height is about 10 m, a third-floor window. From there:
why the fall grows with the square of the speed, the tenth of a second a crash lasts, the three collisions in every
crash, the back-seat passenger, John Paul Stapp's rocket sled (and Murphy's law), and why every safety feature in a
car is really a way to buy centimetres. No real accident footage: test labs, diagrams and the maths only.

Facts (checked Dec 14 2026; rounded on screen):
- h = v^2 / 2g: v = 50 km/h = 13.9 m/s gives h = 9.8 m; 30 km/h 3.5 m; 100 km/h 39 m; 130 km/h 66 m (about 3 m
  a storey). Kinetic energy grows with the square of the speed.
- Average deceleration over a stopping distance d: a = v^2 / 2d. At 50 km/h: 0.6 m (crumple zone) 16 g;
  0.9 m (crumple zone + belt stretch + airbag) 11 g; 5 cm (unbelted head into a hard surface) about 200 g;
  25 cm for a 75 kg back-seat passenger stopped by the front seat: about 39 g, ~2.9 tonnes-force.
- A frontal crash is over in roughly a tenth of a second; airbags fill in a few hundredths of a second.
- "Three collisions": vehicle, human, internal (Montana DOT Vision Zero, "three collisions in every crash");
  Montana DOT also: a 30 mph crash unbelted is like falling from a 3-storey building.
- John Paul Stapp, USAF, 10 Dec 1954, rocket sled Sonic Wind No. 1 at Holloman AFB: 632 mph (1,017 km/h), stopped
  in about 1.4 s, peak about 46.2 g; temporary vision loss from burst blood vessels in his eyes. Earlier
  deceleration tests (Project MX981, Edwards AFB, 1949) gave us "Murphy's law" (Capt. Edward A. Murphy). Stapp then
  campaigned for seat belts in cars.
- Nils Bohlin (Volvo) three-point seat belt, 1959; Volvo left the patent open for all carmakers.
- WHO road traffic injuries fact sheet: seat belts cut the risk of death for vehicle occupants by up to 50%;
  pedestrian fatality risk from car fronts rises about 4.5 times from 50 to 65 km/h; every 1% increase in mean
  speed raises the risk of a fatal crash by about 4% (serious crash 3%).
"""

TITLE = "A 50 km/h Crash Hits Like Falling 10 Metres"
SLUG = "BeyondObvious_50kmh_Crash_Falling_10_Metres"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Fifty Feels Slow"),
    ("hour",    "The Fall Hiding in Your Speed"),
    ("week",    "A Tenth of a Second"),
    ("year",    "Three Crashes, Not One"),
    ("k1000",   "The Fastest Man to Stop"),
    ("million", "Buying Centimetres"),
    ("payoff",  "Why Thirty Beats Fifty"),
]

PAL = {   # Beyond Obvious: deep night, signal orange, signature yellow
    "cold":    ("0c0a18", "FF8A4C", "FFC23D"),
    "hour":    ("0e1030", "73E0FF", "FFC23D"),
    "week":    ("120e22", "FF8A4C", "73E0FF"),
    "year":    ("16102a", "FF85A8", "FFC23D"),
    "k1000":   ("100c26", "FFC23D", "FF8A4C"),
    "million": ("0c1a1e", "7DE3A0", "FFC23D"),
    "payoff":  ("0e1030", "FFD24D", "FF8A4C"),
}

CLIPS = {
    # NASA public domain only (no real accidents): Langley crash tests, Glenn drop tower. Short windows, slowed in use.
    "crash":      dict(url="http://images-assets.nasa.gov/video/LRC_2018_B701_V_LATL_Ep02_8973_033018_720/LRC_2018_B701_V_LATL_Ep02_8973_033018_720~orig.mp4", credit="NASA Langley Research Center, Landing and Impact Research Facility (public domain)", ss=9.5, t=2.8),
    "plane":      dict(url="http://images-assets.nasa.gov/video/LRC_2018_B701_V_LATL_Ep02_8973_033018_720/LRC_2018_B701_V_LATL_Ep02_8973_033018_720~orig.mp4", credit="NASA Langley Research Center, Landing and Impact Research Facility (public domain)", ss=0.0, t=1.6),
    "cabin":      dict(url="http://images-assets.nasa.gov/video/LRC_2018_B701_V_LATL_Ep02_8973_033018_720/LRC_2018_B701_V_LATL_Ep02_8973_033018_720~orig.mp4", credit="NASA Langley Research Center, Landing and Impact Research Facility (public domain)", ss=108.6, t=1.6),
    "heli":       dict(url="http://images-assets.nasa.gov/video/LRC_2018_B701_V_LATL_Ep02_8973_033018_720/LRC_2018_B701_V_LATL_Ep02_8973_033018_720~orig.mp4", credit="NASA Langley Research Center, Landing and Impact Research Facility (public domain)", ss=110.4, t=2.6),
    "dummy":      dict(url="http://images-assets.nasa.gov/video/LRC_2018_B701_V_LATL_Ep02_8973_033018_720/LRC_2018_B701_V_LATL_Ep02_8973_033018_720~orig.mp4", credit="NASA Langley Research Center, Landing and Impact Research Facility (public domain)", ss=76.6, t=2.3),
    "dropshaft":  dict(url="http://images-assets.nasa.gov/video/GRC-2024-CM-0121.1/GRC-2024-CM-0121.1~orig.mp4", credit="NASA Glenn Research Center, Zero Gravity Research Facility (public domain)", ss=136.2, t=3.6, crop="iw*0.84:ih*0.84:iw*0.08:ih*0.08"),
    "dropsplash": dict(url="http://images-assets.nasa.gov/video/GRC-2024-CM-0121.1/GRC-2024-CM-0121.1~orig.mp4", credit="NASA Glenn Research Center, Zero Gravity Research Facility (public domain)", ss=142.8, t=3.4, crop="iw*0.84:ih*0.84:iw*0.08:ih*0.08"),
}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: you wake up, you can't move, and something is standing in the room. What sleep paralysis really is.",
            card="A new film every Friday")
COMMENT = "What's the speed limit on your street? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Fifty kilometres an hour. Thirty miles an hour. It's the speed limit through most towns on Earth, and it feels slow. Bikes do it downhill.",
      title="FIFTY FEELS SLOW", imgs=["clip:crash@0*0.35"]),
    S("cold", "shot",
      "Now imagine standing at a third-floor window, and stepping out.",
      viz="drop10"),
    S("cold", "statement",
      "Hitting a wall at fifty is the same hit as falling about ten metres. Same speed, same stop, same damage.",
      title="SAME HIT", viz="drop10"),
    S("cold", "shot",
      "That's not a scare slogan. It falls straight out of one line of school physics, and once you see it, you'll never look at a speedometer the same way.",
      imgs=["clip:heli@0*0.4"]),
    S("cold", "shot",
      "And the same physics explains the rest of the story: why a crash is really three crashes, why the fastest stop ever survived was on a rocket sled, and why every safety feature in your car is quietly buying you centimetres.",
      imgs=["clip:dropsplash@0*0.5"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE FALL HIDING IN YOUR SPEED ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Drop something and gravity speeds it up by about ten metres per second, every second. The higher you drop it from, the faster it's going when it lands.",
      imgs=["clip:dropshaft@0*0.6"]),
    S("hour", "shot",
      "Flip that around and every speed has a height hiding inside it: the height you'd have to fall from to be going that fast when you hit the ground.",
      viz="vsquare"),
    S("hour", "shot",
      "The height is the speed squared, divided by twice gravity. Fifty kilometres an hour is about fourteen metres per second. Square it, divide by twenty, and you get almost exactly ten metres.",
      viz="vsquare"),
    S("hour", "shot",
      "When the car stops dead, your body has to lose all of that speed, just like a body landing on the pavement. Physics doesn't care whether the speed came from an engine or from gravity.",
      imgs=["clip:cabin@0*0.35"]),
    S("hour", "shot",
      "Here's the part that surprises people. Because the speed is squared, the height doesn't grow evenly. Thirty kilometres an hour is a fall of about three and a half metres. One storey.",
      viz="storeys", vopt={"upto": 1}),
    S("hour", "shot",
      "Fifty is ten metres, three storeys. A hundred, the motorway speed that feels calm with the radio on, is almost forty metres. Thirteen storeys.",
      viz="storeys", vopt={"upto": 3}),
    S("hour", "shot",
      "And a hundred and thirty, normal on a lot of highways, is a fall of sixty-six metres. Twice the speed is four times the fall.",
      viz="storeys"),
    S("hour", "statement",
      "Speed feels like a straight line. The danger is a curve.",
      title="DOUBLE THE SPEED, FOUR TIMES THE FALL", viz="storeys"),

    # ==================== 2. A TENTH OF A SECOND ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So how long does a crash last? Test labs like this one at NASA, which crashes aircraft on purpose, time it in thousandths of a second. In a car crash test at fifty, the car goes from full speed to standing still in about a tenth of a second. Less time than a blink.",
      imgs=["clip:crash@0*0.25"]),
    S("week", "shot",
      "Slow it down and you can watch it happen. The bumper touches the wall, and the front of the car folds up like an accordion, maybe sixty centimetres of it.",
      viz="crumple"),
    S("week", "shot",
      "That folding isn't the car failing. It's the car working. Those sixty centimetres are the distance the passenger cabin gets to stop over.",
      viz="crumple"),
    S("week", "shot",
      "And distance is everything. The force you feel depends on how quickly you lose your speed, and there's a second line of physics for that: the speed squared, divided by twice the stopping distance.",
      viz="gscale", vopt={"upto": 1}),
    S("week", "shot",
      "Stop from fifty over sixty centimetres and the car body feels about sixteen g, sixteen times the pull of gravity. A belted person stops over a bit more, as the belt stretches, and feels around eleven.",
      viz="gscale", vopt={"upto": 3}),
    S("week", "shot",
      "A fighter pilot in a hard turn pulls about nine g, for seconds at a time, with a special suit. So eleven g for a tenth of a second is survivable.",
      viz="gscale", vopt={"upto": 3}),
    S("week", "shot",
      "But if nothing holds you, your head keeps going until it meets the steering wheel or the windscreen, and stops over maybe five centimetres. That's about two hundred g.",
      viz="gscale"),
    S("week", "statement",
      "Same speed. Same crash. The only difference is how many centimetres you get to stop in.",
      title="IT'S NOT THE SPEED, IT'S THE STOP", imgs=["clip:dummy@0*0.4"]),

    # ==================== 3. THREE CRASHES, NOT ONE ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Road safety engineers like to say that every crash is actually three crashes.",
      viz="threehits", vopt={"upto": 1}),
    S("year", "shot",
      "The first is the car hitting the wall. The second comes a moment later: you hitting the car. Because when the car stops, you don't. You're still doing fifty, exactly as Newton said you would.",
      viz="threehits", vopt={"upto": 2}),
    S("year", "shot",
      "And the third is inside you. Your brain is still moving when your skull stops, and it hits the inside of it. Your heart and organs swing forward against your ribs and the things that hold them in place.",
      viz="threehits"),
    S("year", "shot",
      "Everything in crash safety is about the second and third crashes. You can't stop the car hitting the wall. You can change how you meet the car.",
      imgs=["clip:cabin@0.3*0.3"]),
    S("year", "shot",
      "Which brings us to the back seat. Plenty of people buckle up in front and don't bother in the back. It feels safer back there, behind a whole row of seats.",
      viz="backseat"),
    S("year", "shot",
      "But an unbelted seventy-five kilo passenger at fifty gets stopped by the seat in front of them, over maybe twenty-five centimetres. That's around forty g, roughly forty times their body weight.",
      viz="backseat"),
    S("year", "shot",
      "About three tonnes, the weight of a small elephant, driven into the back of the person sitting in front. Often that's the person who did buckle up.",
      viz="backseat"),
    S("year", "statement",
      "Your seat belt isn't only for you. It's for whoever is sitting in front of you.",
      title="THE BELT PROTECTS THEM TOO", imgs=["clip:dummy@1*0.4"]),

    # ==================== 4. THE FASTEST MAN TO STOP ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So how much can a human body take, if it's held properly? In the nineteen fifties, one man decided to find out on himself.",
      imgs=["clip:dummy@0.4*0.3"]),
    S("k1000", "shot",
      "John Paul Stapp was a United States Air Force doctor. Pilots were dying in crashes that the planes survived, and nobody knew how hard a stop a strapped-in person could live through.",
      imgs=["clip:plane@0*0.35"]),
    S("k1000", "shot",
      "On the tenth of December, nineteen fifty-four, Stapp strapped himself into a rocket sled in New Mexico. Nine rockets pushed him to one thousand and seventeen kilometres an hour, faster than a bullet from a pistol.",
      viz="sledrun"),
    S("k1000", "shot",
      "Then water brakes stopped him in about a second and a half. At the peak, his body felt about forty-six g. His eyes filled with blood and he couldn't see for a while. But he walked away, and his sight came back.",
      viz="sledrun"),
    S("k1000", "shot",
      "Think about that. Forty-six g from over a thousand kilometres an hour, survived, because he was strapped in and the stop was spread out. Two hundred g from fifty, in a dashboard, is what kills.",
      viz="gscale"),
    S("k1000", "shot",
      "And one more thing came out of those sled tests. A few years earlier, an engineer on the project, Captain Edward Murphy, grumbled about a sensor that had been wired wrong. Stapp turned his complaint into a rule: anything that can go wrong, will go wrong.",
      imgs=["clip:cabin@0*0.3"]),
    S("k1000", "statement",
      "Murphy's law was born on a crash-test track. Stapp spent the rest of his life asking carmakers to put seat belts in every car.",
      title="MURPHY'S LAW", imgs=["clip:dropsplash@0*0.4"]),

    # ==================== 5. BUYING CENTIMETRES ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Once you see crashes as a fight for centimetres, every safety feature in a car suddenly makes sense.",
      viz="stretch"),
    S("million", "shot",
      "The crumple zone gives the cabin a long stop. The seat belt ties you to the cabin, so you share that long stop instead of flying into the dashboard, and it stretches a little to add a few more centimetres.",
      viz="stretch"),
    S("million", "shot",
      "In nineteen fifty-nine a Volvo engineer, Nils Bohlin, designed the three-point belt you still use today. Volvo left the patent open, so every carmaker could use it for free.",
      imgs=["clip:cabin@0.5*0.35"]),
    S("million", "shot",
      "The airbag fills in a few hundredths of a second, faster than you can blink, and catches your head over a soft cushion instead of a hard wheel.",
      imgs=["clip:dummy@0.8*0.35"]),
    S("million", "shot",
      "Put together, the World Health Organization says seat belts alone cut the risk of dying in a crash by up to half.",
      viz="stretch"),
    S("million", "shot",
      "If this changed how you think about fifty, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:heli@0*0.35"]),
    S("million", "statement",
      "A car can't make the crash softer. It can only make the stop longer.",
      title="SAFETY IS DISTANCE", imgs=["clip:crash@0.5*0.3"]),

    # ==================== 6. WHY THIRTY BEATS FIFTY ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Now think about the person outside the car. A pedestrian has no crumple zone, no belt, no airbag. Just the front of the car.",
      imgs=["clip:dropshaft@0*0.5"]),
    S("payoff", "shot",
      "The World Health Organization says that between fifty and sixty-five kilometres an hour, a pedestrian's risk of being killed by a car front goes up about four and a half times.",
      viz="pedrisk"),
    S("payoff", "shot",
      "And across whole countries, every one percent increase in average speed raises the number of fatal crashes by about four percent. Small speeds, big falls.",
      viz="pedrisk"),
    S("payoff", "shot",
      "That's why so many cities are moving to thirty in busy streets. Thirty is a one-storey fall. Fifty is three.",
      viz="storeys", vopt={"upto": 2}),
    S("payoff", "shot",
      "So here's everything in one place. Fifty is a ten-metre fall. A crash lasts a tenth of a second, and it's three crashes, not one.",
      viz="crecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "Safety is distance, centimetres bought by crumple zones, belts and airbags. And because the fall grows with the square of the speed, a little less speed takes off a lot of height.",
      viz="crecap"),
    S("payoff", "statement",
      "Next time fifty feels slow, picture the third-floor window. Then buckle up, and ease off a little.",
      title="PICTURE THE WINDOW", imgs=["clip:crash@0*0.3"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Fifty kilometres an hour feels slow. But the speed you hit something at is the speed you'd reach falling from a height, and for 50 km/h that height is about 10 metres: a third-floor window.

Inside: the one line of physics behind it (h = v^2/2g), why double the speed means four times the fall, the tenth of a second a crash lasts, the three collisions in every crash, why the unbelted back-seat passenger hits with about three tonnes, John Paul Stapp's 1,017 km/h rocket-sled stop (and how Murphy's law was born), and why every safety feature is really a way to buy centimetres.

Sources: WHO road traffic injuries fact sheet; Montana DOT Vision Zero ("three collisions"); US Air Force history of John Paul Stapp (Sonic Wind No. 1, 1954); Volvo (Nils Bohlin, 1959). Figures are rounded; g values are averages from a = v^2/2d. Footage: NASA Langley Landing and Impact Research Facility and NASA Glenn Zero Gravity Research Facility test drops (public domain); no real accidents are shown."""

TAGS = "#physics #science #carsafety #seatbelt #beyondobvious"

THUMB = {
    "img": "clip:crash@1.6",
    "lines": [("50 KM/H =", "F4F7FB"), ("A 10 M FALL", "FFC23D")],
    "sub": "One line of physics.",
    "size": 118,
}
