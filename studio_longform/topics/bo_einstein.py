# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Einstein Is in Your Pocket" (~11 min).

One self-relevant claim: the blue dot on your phone's map only works because GPS corrects
for Einstein's relativity, every second of every day.

Physics (checked; numbers rounded on screen):
- GPS orbit radius r ~ 26,560 km (altitude ~20,200 km), speed v ~ 3.87 km/s (~14,000 km/h),
  two orbits per day. Earth radius R ~ 6,371 km, GM ~ 3.986e14 m^3/s^2, c = 2.998e8 m/s.
- Special relativity (moving clock): dtau/tau ~ -v^2/(2c^2) = -8.3e-11  ->  -7.2 us/day.
- General relativity (higher clock): dtau/tau ~ (GM/c^2)(1/R - 1/r) = +5.3e-10  ->  +45.7 us/day.
- Net: about +38 us/day. 38 us x c ~ 11 km of light travel per day (Ashby, Physics Today 2002).
- 1 ns x c ~ 30 cm (Grace Hopper's "nanosecond" wire, 29.98 cm).
- Satellite clocks are deliberately tuned low before launch: 10.23 MHz -> 10.22999999543 MHz
  (fractional offset -4.465e-10, IS-GPS-200).
- NTS-2 (1977): first caesium clock in orbit; run ~20 days without the correction; measured
  rate +442.5 parts in 10^12 vs predicted +446.5 (Ashby 2002).
- Hafele-Keating (1971): caesium clocks flown around the world on airliners; eastward -59 ns,
  westward +273 ns, matching predictions within errors.
- Chou et al. (NIST, Science 2010): optical clocks show time runs faster 33 cm higher.
  Bothwell et al. (JILA, Nature 2022): redshift measured across a millimetre-sized atom cloud.
- ISS (v ~ 7.66 km/s, 400 km): net ~ -2.9e-10 -> about 4.5 ms younger after six months.
- Galileo FOC-1/2 (sats 5 & 6) left in eccentric orbits by the 2014 launch anomaly; their clocks gave
  the best gravitational-redshift test to date (Delva et al. and Herrmann et al., PRL 121, 2018).
- Receivers solve for their own clock bias with the 4th satellite (position + time).
- Head vs feet (1.7 m, ~80 years standing): g h t / c^2 ~ 0.5 microseconds.
- Receivers also apply the small relativistic eccentricity correction themselves (IS-GPS-200).
- Gold's yellow colour, mercury being liquid at room temperature, and most of a lead-acid
  battery's voltage are relativistic effects (Pyykko; Calvo et al. 2013; Ahuja et al. 2011).
"""

TITLE = "Einstein Is in Your Pocket"
SLUG = "BeyondObvious_Einstein_In_Your_Pocket"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "The Blue Dot"),
    ("week",    "Clocks in the Sky"),
    ("year",    "Moving Clocks Run Slow"),
    ("k1000",   "Gravity Bends Time"),
    ("million", "The 38 Microseconds"),
    ("payoff",  "Einstein Everywhere"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "33D1BF", "FFC23D"),
    "week":    ("0f1030", "FFC23D", "7FE7FF"),
    "year":    ("101236", "7FB8FF", "FFC23D"),
    "k1000":   ("120e30", "C59BFF", "FFC23D"),
    "million": ("0f1030", "FFC23D", "FF7A5C"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

SVS = "http://svs.gsfc.nasa.gov/vis/"
CLIPS = {
    "gnss_usa":   dict(url=SVS + "a000000/a005600/a005627/gnss_02_usa_1080p60.mp4",
                       credit='"Global Navigation Satellite System (GNSS) Fleet", NASA Scientific Visualization Studio (public domain)'),
    "gnss_all":   dict(url=SVS + "a000000/a005600/a005627/gnss_2026_full_1080p60.mp4",
                       credit='"Global Navigation Satellite System (GNSS) Fleet", NASA Scientific Visualization Studio (public domain)'),
    "earth_spin": dict(url=SVS + "a000000/a005500/a005570/Earth_wAtmos_spin_02_1080p60.mp4",
                       credit='"Spinning Earth with clouds, atmosphere, and night lights", NASA Scientific Visualization Studio (public domain)'),
    "iss_beryl":  dict(url="http://images-assets.nasa.gov/video/jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701/"
                       "jsc2024m000130_Expedition_71_International_Space_Station_Flyover_of_Hurricane_Beryl_240701~large.mp4",
                       ss=600, t=120, credit="View from the International Space Station, NASA (public domain)"),
}


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "There is a piece of Albert Einstein in your pocket. Right now, the phone next to you is correcting for the fact that time runs faster in space.",
      title="TIME RUNS FASTER IN SPACE", imgs=["clip:gnss_usa@4"]),
    S("cold", "shot",
      "If it didn't, the blue dot on your map would slide away from you by kilometres every single day. Your taxi would go to the wrong street. Planes, ships and farm tractors would lose their way.",
      cap="Without relativity: kilometres off, every day", imgs=["smartphone map navigation in hand", "city street aerial view traffic"]),
    S("cold", "statement",
      "This isn't a theory you have to take on faith. It's an experiment you run every time you open a map. Let's open the box and see how deep it goes.",
      title="YOU RUN THIS EXPERIMENT DAILY", imgs=["albert einstein portrait 1921"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. THE BLUE DOT ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Twenty thousand kilometres above you, about thirty GPS satellites circle the Earth. Each one does just one job, over and over: it shouts the time.",
      cap="~31 GPS satellites · 20,200 km up", imgs=["clip:gnss_usa@12*0.6"]),
    S("hour", "shot",
      "Every message says: I am satellite number twelve, I am exactly here, and the time on my clock is exactly this.",
      imgs=["gps satellite in orbit"], src="nasa"),
    S("hour", "equation",
      "Your phone hears that message a tiny moment later, because the signal travels at the speed of light. Measure the delay, multiply by the speed of light, and you know how far away that satellite is.",
      tex=r"$d \;=\; c\,\Delta t$", sub="distance = speed of light × travel time", imgs=["clip:earth_spin@20"]),
    S("hour", "shot",
      "Hear four satellites at once, and there is only one spot on Earth that fits all four distances. That spot is you.",
      cap="4 satellites → your position and the exact time", imgs=["clip:gnss_usa@6"]),
    S("hour", "shot",
      "Why four, and not three? Because the clock inside your phone is cheap, and it's wrong. The fourth satellite lets your phone work out the exact time as well. So every time you open the map, your phone briefly knows the time almost as well as an atomic clock.",
      cap="The 4th satellite fixes your phone's clock", imgs=["clip:gnss_all@0*0.7"]),
    S("hour", "statement",
      "But here is the catch. Light is fast. Insanely fast. So the timing has to be insanely precise.",
      title="LIGHT IS FAST", imgs=["fiber optic light abstract"]),
    S("hour", "equation",
      "In one billionth of a second, a nanosecond, light travels about thirty centimetres. Hold your hands about a ruler apart. That is a nanosecond.",
      tex=r"$1\,\mathrm{ns}\times c \;\approx\; 30\,\mathrm{cm}$", sub="try it: hold your hands a ruler apart", imgs=["hands held apart measuring gesture"]),
    S("hour", "shot",
      "The computer pioneer Grace Hopper used to hand out pieces of wire exactly that long, so people could hold a nanosecond in their hands.",
      cap="Grace Hopper's nanosecond wire", imgs=["grace hopper portrait navy"]),
    S("hour", "stat",
      "So if a satellite's clock is wrong by just one millionth of a second, your position is wrong by three hundred metres.",
      num=300, suffix=" M", title="error from one microsecond", imgs=["clip:earth_spin@40"]),

    # ==================== 2. CLOCKS IN THE SKY ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "That is why every GPS satellite carries atomic clocks: clocks that count the vibrations of atoms, and would lose less than a second in hundreds of thousands of years.",
      cap="Atomic clocks on every satellite", imgs=["atomic clock nist", "cesium atomic clock"]),
    S("week", "shot",
      "And that is where Einstein walks in. Because Einstein said those perfect clocks, up there, cannot possibly agree with clocks down here.",
      imgs=["albert einstein blackboard"]),
    S("week", "shot",
      "Two of his ideas pull on them at once, in opposite directions. One slows the satellite's clock down. The other speeds it up.",
      imgs=["clip:iss_beryl@0"]),
    S("week", "statement",
      "Let's take them one at a time.",
      title="TWO EFFECTS. OPPOSITE DIRECTIONS.", imgs=["clip:gnss_all@10"]),

    # ==================== 3. MOVING CLOCKS RUN SLOW ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Effect number one: speed. A GPS satellite races around the Earth at almost fourteen thousand kilometres an hour, twice every day.",
      cap="~14,000 km/h · two orbits a day", imgs=["clip:iss_beryl@40"]),
    S("year", "equation",
      "Einstein's special relativity says a moving clock ticks slower than one standing still. The faster it goes, the slower it ticks. For a GPS satellite, the slowdown is tiny: less than one part in ten billion.",
      tex=r"$\frac{\Delta\tau}{\tau} \;\approx\; -\,\frac{v^{2}}{2c^{2}}$", sub="a moving clock runs slow", imgs=["clip:earth_spin@60"]),
    S("year", "stat",
      "But tiny adds up. Over one day, the satellite's clock falls about seven microseconds behind ours.",
      num=7, suffix=" μs", title="slower per day, from speed", imgs=["clip:iss_beryl@20"]),
    S("year", "shot",
      "Sound too strange to be real? In 1971, two physicists, Joseph Hafele and Richard Keating, bought round-the-world airline tickets for themselves and four atomic clocks.",
      cap="Hafele and Keating, 1971", imgs=["airliner in flight above clouds"]),
    S("year", "shot",
      "They flew east around the world, then west. When they came home and compared their clocks with the ones left behind, the clocks had drifted apart, by about the amount Einstein predicted.",
      cap="Eastward: −59 ns  ·  Westward: +273 ns", imgs=["airplane window view wing clouds"]),
    S("year", "shot",
      "Astronauts feel it too. The International Space Station moves so fast that, after six months on board, an astronaut comes home about five thousandths of a second younger than if they had stayed on the ground.",
      cap="6 months on the ISS → ~0.005 s younger", imgs=["clip:iss_beryl@80"]),

    # ==================== 4. GRAVITY BENDS TIME ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Effect number two is even stranger: gravity. Einstein's general relativity says time runs slower deep inside gravity, and faster the higher up you go.",
      imgs=["clip:earth_spin@75"]),
    S("k1000", "equation",
      "The satellites sit twenty thousand kilometres up, where Earth's gravity is weaker. So their clocks run fast, much faster than the speed effect slows them down.",
      tex=r"$\frac{\Delta\tau}{\tau} \;\approx\; \frac{GM}{c^{2}}\left(\frac{1}{R_{\oplus}}-\frac{1}{r}\right)$",
      sub="a higher clock runs fast", imgs=["clip:earth_spin@85"]),
    S("k1000", "stat",
      "About forty-five microseconds a day, faster.",
      num=45, suffix=" μs", title="faster per day, from weaker gravity", imgs=["clip:gnss_all@14"]),
    S("k1000", "statement",
      "And this works on Earth too. Try this: stand up. Right now, your head is ageing slightly faster than your feet.",
      title="STAND UP", sub="your head now ages faster than your feet", imgs=["person standing up from chair"]),
    S("k1000", "shot",
      "Over a whole lifetime standing up, the difference comes to about half a millionth of a second. Too small to notice. Not too small to measure.",
      cap="~0.5 μs over a lifetime", imgs=["feet standing on floor shoes"]),
    S("k1000", "shot",
      "In 2010, physicists at America's National Institute of Standards and Technology lifted one ultra-precise clock just thirty-three centimetres higher than another, and watched it run faster. In 2022, a team in Colorado measured the effect across a cloud of atoms one millimetre tall.",
      cap="33 cm higher → measurably faster", imgs=["optical atomic clock laser lab"]),

    # ==================== 5. THE 38 MICROSECONDS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "equation",
      "Now put the two together. Gravity speeds the satellite's clock up by about forty-five microseconds a day. Speed slows it down by about seven. The net result: the satellite's clock runs fast by about thirty-eight microseconds every day.",
      tex=r"$+45\,\mu\mathrm{s}\;-\;7\,\mu\mathrm{s}\;\approx\;+38\,\mu\mathrm{s}\ \mathrm{per\ day}$",
      imgs=["clip:gnss_usa@2*0.9"]),
    S("million", "equation",
      "And remember: every billionth of a second is thirty centimetres. Thirty-eight millionths of a second is about eleven kilometres of light travel. Every day.",
      tex=r"$38\,\mu\mathrm{s}\times c\;\approx\;11\,\mathrm{km}$", sub="of timing error, every day",
      imgs=["clip:earth_spin@30"]),
    S("million", "shot",
      "Left uncorrected, that error never stops growing. After an hour, your position is off by the length of a few football pitches. After a day, by the size of a city. GPS would be useless within hours.",
      cap="+38 μs/day → ~11 km/day of drift", imgs=["city aerial view from above"]),
    S("million", "statement",
      "So the engineers did something brilliant. They built the satellite clocks to tick wrong on purpose.",
      title="THEY BUILT THE CLOCKS WRONG", sub="on purpose", imgs=["satellite clean room engineers"]),
    S("million", "equation",
      "On the ground, before launch, each clock is tuned to run slightly slow, by four and a half parts in ten billion. Once it reaches orbit, Einstein's effects speed it up to exactly the right rate.",
      tex=r"$10.23\ \mathrm{MHz}\;\longrightarrow\;10.229\,999\,995\,43\ \mathrm{MHz}$", sub="tuned slow on the ground, right in orbit",
      imgs=["gps satellite launch rocket"]),
    S("million", "shot",
      "Not everyone believed it would be needed. When the first atomic clock went into orbit in 1977, on a test satellite called NTS-2, the correction was left switched off for about three weeks, just to see.",
      cap="NTS-2 launched from this pad · 1977", imgs=["rocket launch night"]),
    S("million", "shot",
      "The clock ran fast, by almost exactly what Einstein predicted. They switched the correction on, and it has been on ever since.",
      cap="Measured vs predicted: within 1%", imgs=["clip:gnss_all@4"]),
    S("million", "statement",
      "And then, in 2014, a mistake turned into one of the best tests of Einstein ever made.",
      title="A MISTAKE THAT TESTED EINSTEIN", imgs=["clip:gnss_all@12"]),
    S("million", "shot",
      "A rocket put two of Europe's Galileo navigation satellites into the wrong orbit: stretched ovals instead of circles. Useless for navigation. But as they swooped up and down, twice a day, their clocks sped up and slowed down, exactly in step with Einstein's prediction.",
      cap="Galileo 5 & 6: launched into the wrong orbit, 2014", imgs=["clip:gnss_all@0*0.9"]),
    S("million", "shot",
      "In 2018, two teams of physicists used those wayward clocks to measure gravity bending time more precisely than ever before. Today, every satellite navigation system on Earth, American, European, Russian and Chinese, has Einstein built in.",
      cap="GPS · Galileo · GLONASS · BeiDou", imgs=["clip:gnss_usa@1*0.9"]),
    S("million", "shot",
      "And your phone is part of the act. Satellite orbits are slightly oval, so their clocks speed up and slow down a little through each orbit. Your phone runs a small Einstein correction for that itself, every time it finds where you are.",
      imgs=["smartphone gps location screen"]),

    # ==================== 6. EINSTEIN EVERYWHERE ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "statement",
      "And Einstein isn't only in your pocket. He's in your jewellery box.",
      title="HE'S IN YOUR JEWELLERY BOX", imgs=["gold ring jewelry closeup"]),
    S("payoff", "shot",
      "Gold's electrons move so fast near its heavy nucleus that relativity changes how they absorb light. Without relativity, gold would look silvery, like most other metals.",
      cap="Gold is yellow because of relativity", imgs=["gold bars", "gold nugget"]),
    S("payoff", "shot",
      "Relativity is also why mercury is a liquid at room temperature. And why the lead-acid battery under the bonnet of a car can start the engine: most of its voltage comes from relativistic effects in lead.",
      imgs=["liquid mercury metal droplets", "car battery engine bay"]),
    S("payoff", "shot",
      "Einstein worked these ideas out with a pencil, more than a hundred years ago, long before there was any satellite to test them on.",
      imgs=["albert einstein portrait 1921"]),
    S("payoff", "shot",
      "Today they are quietly at work billions of times a second, in planes, ships, farms, stock exchanges and power grids that use GPS time to stay in step.",
      imgs=["clip:gnss_all@8", "power grid transmission lines sunset"]),
    S("payoff", "statement",
      "So the next time someone tells you relativity is just a theory, hand them your phone. Open the map. And show them the blue dot.",
      title="SHOW THEM THE BLUE DOT", imgs=["smartphone map navigation in hand"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Your phone's map only works because GPS corrects for Einstein's relativity, every single day. Clocks in orbit run faster than clocks on the ground, by about 38 microseconds a day. Left alone, that would push your blue dot about 11 km off by tomorrow.

How GPS really measures where you are, why moving clocks run slow and high clocks run fast, the 1971 round-the-world clock flight, astronauts who come home younger, the satellite clocks that are built to tick wrong on purpose, the launch mistake that became a test of Einstein, and three more places relativity hides in everyday life.

Satellite fleet visualisation and space footage: NASA (public domain). Equations are standard first-order formulas; figures are rounded."""

TAGS = "#physics #einstein #relativity #gps #science #beyondobvious"

THUMB = {
    "img": "smartphone map navigation in hand",
    "lines": [("EINSTEIN IS IN", "F4F7FB"), ("YOUR POCKET", "FFC23D")],
    "sub": "Your GPS is 11 km wrong without him",
    "size": 120,
}
