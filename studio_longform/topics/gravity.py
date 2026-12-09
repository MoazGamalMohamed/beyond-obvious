# -*- coding: utf-8 -*-
"""What If Lab: "What If Earth's Gravity Doubled Tonight?" (long-form, ~12 min). Slot: Sun 10 Jan 2027.

Premise: at midnight Earth's pull on everything doubles (g -> 2g); Earth's size, the Sun and the Moon stay as they are.
Visuals: real moving footage (NASA public domain, Wikimedia Commons PD / CC0 / CC BY), and lf_gravity.py drawings
computed from the numbers below (viz=..., options in vopt={...}).

Fact notes (all checked Dec 2026; orbital numbers integrated with GM -> 2 GM, see /root/work notes):
- Weight doubles. Fall from 1 m: 0.45 s today, 0.32 s at 2g; impact speed x1.41, impact energy x2.
- Same throw (speed, angle): max height and range both halve (h = v^2 sin^2/2g, R = v^2 sin 2a / g). A jump: the rise
  for the same take-off speed halves, and take-off speed is lower too -> less than half.
- Heart-to-brain hydrostatic pressure (rho g h, ~0.3 m) doubles from ~23 to ~46 mmHg -> dizziness / fainting on
  standing up (orthostatic), as pilots feel in turns (they black out at much higher g).
- Airliners: FAA 14 CFR 25.337 limit manoeuvring load factor 2.5 (ultimate 1.5x that) -> wings hold at 2g; but lift
  must double -> slower/higher planes must descend into denser air or speed up.
- ISS: ~400 km, ~7.66 km/s (~27,600 km/h). With GM doubled, the same speed gives an ellipse whose low point is deep
  inside Earth; it reaches 100 km altitude ~4.4 min later (numerical integration) -> "within about five minutes".
- GPS (26,560 km radius): new low point ~2,500 km altitude -> survives, orbits wrong. Geostationary (42,164 km): new
  orbit period ~9.2 h, low point ~7,700 km altitude -> dishes lose them.
- Moon: 384,400 km, 1.02 km/s. With GM doubled: e = 0.5, closest ~130,000 km (a third), period ~10.6 days. Looks 3x
  wider at closest. Equilibrium tide ~ (M_moon/d^3)/g -> x27/2 ~ 13x at closest.
- Atmosphere: same mass, double weight -> sea-level pressure 2 atm (an extra 10 m of water); isothermal scale height
  ~8.4 -> ~4.2 km (before heating). Water boils at ~120 C at 2 atm (steam tables: 120.2 C at 198.5 kPa).
  Collapse takes minutes -> adiabatic: each parcel's pressure doubles, T x 2^(R/cp) = x1.22: 15 C -> ~78 C;
  with the kinetic energy of the collapse dissipated, more (energy balance gives x1.29). "More than +50 C" is safe.
  Hottest reliably measured air temperature: 54.4 C (Death Valley 2020/2021).
- Tallest trees limited by lifting water against gravity: max ~122-130 m (Koch, Sillett, Jennings & Davis, Nature
  2004); the gravitational part of the water-potential gradient (0.01 MPa per metre) doubles.
- UC Davis chronic centrifugation (A. H. Smith et al., 1960s): chickens at 1.5-3 g for months grew less, lost much
  of their body fat, leg bones heavier (shank mass ~+40%). No human has lived long at 2g.
- Orbit speed at the surface ~7.9 -> ~11.2 km/s; escape 11.2 -> 15.8 km/s; chemical rockets struggle (Hippke 2018,
  "Spaceflight from super-Earths is difficult", Int. J. Astrobiology).
- Mountain height limited by rock strength ~ 1/g: Olympus Mons ~22 km on Mars (g = 0.38), ~2.5x Everest (8.85 km).
"""

TITLE = "What If Earth's Gravity Doubled Tonight?"
SLUG = "WhatIfLab_If_Gravity_Doubled"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Midnight"),
    ("hour",    "The First Second"),
    ("week",    "The First Hour"),
    ("year",    "The First Month"),
    ("k1000",   "A Thousand Years"),
    ("million", "A Million Years"),
    ("payoff",  "Why One G?"),
]

PAL = {   # (deep bg tint, accent, accent2): night blue, signal orange, moon white
    "cold":    ("070a12", "FF8A3C", "9FC8FF"),
    "hour":    ("080b14", "4FD8FF", "FF8A3C"),
    "week":    ("0b0806", "FF7A3C", "FFC24B"),
    "year":    ("070b12", "D9E4FF", "FF8A3C"),
    "k1000":   ("0a0a10", "FFC24B", "7FD3FF"),
    "million": ("0d0a14", "C9A0FF", "FFC24B"),
    "payoff":  ("070a12", "FFC24B", "7FE0FF"),
}

NASAV = "https://images-assets.nasa.gov/video/"


def nasa(i, **kw):
    return dict(url=NASAV + i + "/" + i + "~large.mp4", credit="NASA (public domain)", **kw)


CLIPS = {
    # NASA (public domain)
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),
    "reentry":    nasa("art001m1203451716", t=30),
    "centrifuge": dict(url=NASAV + "HD 049 Mercury_Gemini_Apollo_Resource Reel 1/HD 049 Mercury_Gemini_Apollo_Resource Reel 1~large.mp4",
                       ss=3127.3, t=11.5, crop="iw*0.75:ih*0.75:iw*0.125:ih*0.125",   # 4:3 film, pillarboxed
                       credit="Mercury, Gemini and Apollo resource reel: astronaut centrifuge, NASA (public domain)"),
    "saturn":     nasa("Ultimate Saturn V Launch w Enhanced Sound", ss=136, t=28),   # launch and climb only (no interview, no black tail)
    "plane":      dict(url=NASAV + "GSFC_20151113_OLYMPEX_m12060_DC8_Chase/GSFC_20151113_OLYMPEX_m12060_DC8_Chase~orig.mp4",
                       credit="NASA (public domain)"),   # NASA DC-8 airliner in flight (279 s)
    "iss":        nasa("iss065m262900054-Soyuz_MS-18_Undocking_from_International_Space_Station_211016_1544573", ss=595, t=30, crop="1248:702:6:9"),     # station + docked Soyuz over Earth
    "soyuz":      nasa("iss065m262900054-Soyuz_MS-18_Undocking_from_International_Space_Station_211016_1544573", ss=1295, t=30, crop="1248:702:6:9"),    # Soyuz drifting away over Earth
    # Wikimedia Commons (public domain / CC0 / CC BY)
    "moon":       dict(file="File:Mond Nacht Zeitraffer - Moon Night 2 Timelapse (Royalty Free) (Kostenlos) 3840x2160p 60FPS.webm"),
    "moonrise":   dict(file="File:Arising Moon and clouds.webm"),
    "tide":       dict(file="File:Awaroa Inlet - timelapse.webm", crop="iw*0.8333:ih*0.8333:iw*0.0833:ih*0.0833"),   # source is pillarboxed
    "redwood":    dict(file="File:Fife Creek - January 2023 - Sarah Stierch.webm"),
    "chicken":    dict(file="File:Gallus gallus domesticus - Kanagawa 2025 2 15.webm"),
    "rooster":    dict(file="File:2022-06-15 ŠMARJE GALLIFORMES Gallus gallus domesticus DOMAČA KOKOŠ.webm"),
    "boil":       dict(file="File:Boiling water - 2025 jan 9.webm"),
    "mountains":  dict(file="File:The Himalayan - Mt.Everest Base Camp trek HD Time Lapse.webm", ss=10, t=90),
    # (Commons powerlifting clip dropped: burned-in "TOKYO" mark + brand logos on clothing)
    "bridge":     dict(file="File:Golden Gate Bridge Timelapse.webm"),
    "highjump":   dict(file="File:Saut en hauteur par un athlète américain (Schonfield) (1900).webm"),
    "albatross":  dict(file="File:Laysan albatross takes off (54765778696).webm"),
    "elephants":  dict(file="File:A herd of elephant of Hoollongapar Gibbon Sanctuary, Jorhat - Assam.webm"),
    "skydive":    dict(file="File:Parachuting with Finnish flag Tour de Sky Oulu 2014-08-10.webm"),
    "jet":        dict(file="File:Blue Angels US Navy 2025.webm", ss=288, t=40),   # pilot under g (PD, US Navy)
    "city":       dict(file="File:Time-lapse of New York City skyline July 2023.webm", ss=0, t=60),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", topic="antarctica", clip="gamburtsev", at="2*0.8", title="WHAT'S UNDER ANTARCTICA?",
            line="Next Sunday: buried under more than a mile of ice, there are mountains, valleys and hidden lakes that nobody has ever seen. So what's down there?",
            card="Next Sunday: What's Hiding Under Antarctica's Ice?")
COMMENT = "What's the first thing you'd notice if gravity doubled tonight? 👇"

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, at the stroke of midnight, Earth's pull on everything doubles. Nothing else changes. Just gravity, times two.",
      title="TONIGHT, GRAVITY DOUBLES", imgs=["clip:earthnight@2*0.8"]),
    S("cold", "shot",
      "Within five minutes, the Space Station falls out of the sky. Within the hour, the air around you is hotter than any desert on Earth. And within ten days, the Moon comes swinging in to a third of its distance.",
      viz="orbits", vopt={"mode": "iss"}),
    S("cold", "shot",
      "This is what would happen to you, to the sky, to the oceans and to the Moon, from the first second to a million years from now.",
      imgs=["clip:moon@2"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "You'd feel it instantly. Every part of you suddenly weighs twice as much: your arms, your head, the blood in your veins.",
      cap="A NASA centrifuge, 1960s", imgs=["clip:centrifuge@0*0.6"]),
    S("hour", "stat",
      "If you weigh seventy kilos today, you'd feel like a hundred and forty. Getting up from a chair would be like standing up with another person on your back.",
      num=2, suffix="x", title="your weight", sub="70 kg feels like 140 kg", imgs=["clip:centrifuge@5.5*0.55"]),
    S("hour", "shot",
      "Your heart would have to push blood up to your brain against twice the pull. Stand up too fast, and the world would go grey. Some people would faint, the way fighter pilots can black out in hard turns.",
      cap="Twice the pull on your blood", imgs=["clip:jet@2"]),
    S("hour", "shot",
      "Everything falls faster. A phone slipping from your hand would hit the floor in a third of a second instead of almost half, and land with twice the energy.",
      cap="Falls hit twice as hard", imgs=["clip:skydive@3"]),
    S("hour", "shot",
      "Throw a ball, and it goes half as high and half as far, and comes back down sooner.",
      viz="arcs"),
    S("hour", "shot",
      "Every sport on Earth would have to be reinvented. A high jumper's leap would be cut by more than half.",
      cap="More than half the height", imgs=["clip:highjump@1"]),
    S("hour", "shot",
      "Around you, buildings and bridges would groan under their own doubled weight. Engineers build in safety margins, but most structures were never meant to carry twice their own weight all the time. Some would crack, and some would fall.",
      imgs=["clip:bridge@4"]),
    S("hour", "shot",
      "Airliners are built to survive two and a half times their normal load, so their wings would hold. But every plane in the sky would suddenly be far too heavy for the air holding it up. Pilots would have to dive into thicker air just to keep flying.",
      cap="Built for 2.5 times their weight", imgs=["clip:plane@16"]),

    # ==================== 2. THE FIRST HOUR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Now look up. Four hundred kilometres above you, the Space Station is racing around Earth at about twenty-eight thousand kilometres an hour. That's exactly fast enough to keep falling around the planet, without ever hitting it.",
      cap="About 28,000 km per hour", imgs=["clip:iss@5"]),
    S("week", "shot",
      "With twice the pull, that speed isn't nearly enough. The station would dive into the thick air within about five minutes, and break apart in a streak of fire.",
      viz="orbits", vopt={"mode": "iss"}),
    S("week", "shot",
      "Every satellite in low orbit would follow it down. The GPS satellites fly much higher, so they'd survive, but on wildly stretched orbits. The map on your phone would stop telling you where you are.",
      cap="GPS: orbits thrown off", imgs=["clip:reentry@1"]),
    S("week", "shot",
      "TV satellites, parked high above the equator, would drift off their spots and race around a new orbit every nine hours. Satellite dishes would go blank.",
      imgs=["clip:earthnight@10*0.8"]),
    S("week", "shot",
      "Then the sky itself starts to fall. The air above you is held up by its own pressure. With twice the weight, the whole atmosphere sinks to about half its height.",
      viz="sky"),
    S("week", "shot",
      "At ground level, the air pressure doubles. It's like living ten metres under water. Every breath would feel thick.",
      viz="sky"),
    S("week", "stat",
      "Water would no longer boil at a hundred degrees. Under twice the pressure, it boils at about a hundred and twenty. The whole planet becomes a pressure cooker.",
      num=120, suffix=" °C", title="water's new boiling point", sub="at twice today's air pressure", imgs=["clip:boil@2"]),
    S("week", "shot",
      "And there's a nastier surprise. Squeeze air, and it heats up. You can feel it in a bike pump. A simple physics estimate says the air near the ground would warm by more than fifty degrees Celsius, in the first hour.",
      viz="sky", vopt={"stage": "heat"}),
    S("week", "statement",
      "Across much of the planet, it would be hotter than the hottest day ever recorded.",
      title="THE SKY FALLS, AND HEATS UP", imgs=["desert heat haze sand dunes"]),

    # ==================== 3. THE FIRST MONTH ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Over the next days, that heat would slowly drain away into the oceans and out into space. But up in the night sky, something bigger is happening.",
      imgs=["clip:moon@8"]),
    S("year", "shot",
      "The Moon circles us at just the right speed for its distance. With Earth's pull doubled, it's suddenly far too slow. It starts to fall toward us.",
      viz="orbits"),
    S("year", "shot",
      "It won't hit us. It swings into a stretched orbit that brings it in to a third of its distance, then flings it back out again. One lap now takes about ten days, not twenty-seven.",
      viz="orbits"),
    S("year", "shot",
      "At its closest, the full Moon would look three times wider than it does tonight.",
      cap="Three times wider", imgs=["clip:moonrise@4"]),
    S("year", "stat",
      "And the Moon pulls the tides. Even with Earth's stronger grip on the oceans, the tides it raises at its closest would be roughly thirteen times bigger than today's.",
      num=13, suffix="x", title="bigger tides", sub="each time the Moon swings closest", imgs=["clip:tide@3"]),
    S("year", "shot",
      "Every ten days, low-lying coasts all over the world would flood, and then drain again.",
      imgs=["clip:tide@14"]),
    S("year", "shot",
      "Life would be in trouble too. The tallest trees on Earth, the redwoods, already struggle to lift water more than a hundred metres. With twice the pull, their tops would dry out and die.",
      cap="Redwoods: up to about 115 m", imgs=["clip:redwood@0*0.85"]),
    S("year", "shot",
      "Big birds like albatrosses, which already need a long run to take off, would struggle to get off the ground. Small birds would cope better.",
      imgs=["clip:albatross@0"]),
    S("year", "shot",
      "And our bodies would start to change. In the nineteen sixties, scientists at the University of California, Davis raised chickens in giant centrifuges at up to three times normal gravity, for months.",
      cap="UC Davis, 1960s", imgs=["clip:chicken@2"]),
    S("year", "shot",
      "The birds grew smaller, lost much of their fat, and their leg bones got heavier. No human has ever lived at double gravity for long. Nobody knows how we'd cope for a lifetime.",
      imgs=["clip:rooster@0*0.9"]),

    # ==================== 4. A THOUSAND YEARS ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "Over the centuries, we'd rebuild the world for heavy living: lower buildings, thicker beams, gentler stairs.",
      imgs=["clip:city@4"]),
    S("k1000", "shot",
      "And space would almost slip out of reach. To stay in orbit, a spacecraft would have to fly at about eleven kilometres a second instead of eight. Most of today's rockets couldn't get there at all.",
      cap="Orbit: about 11 km/s, not 8", imgs=["clip:saturn@6"]),
    S("k1000", "equation",
      "It comes straight from Newton. The speed you need to circle a planet grows with the square root of its pull. Double the pull, and you need about forty percent more speed, and far more fuel.",
      tex=r"$v_{\mathrm{orbit}} = \sqrt{g\,R} \quad\Rightarrow\quad v_{2g} = \sqrt{2}\;v_{1g} \approx 1.4\;v_{1g}$",
      sub="double the pull, about 40% more speed", eqw=1500, imgs=["clip:saturn@21*0.7"]),
    S("k1000", "shot",
      "Astronomers have found many planets bigger than Earth, called super-Earths, where gravity is stronger. If anyone lives on one, they may find it very hard to ever leave.",
      cap="Super-Earths", imgs=["clip:earthnight@16*0.8"]),
    S("k1000", "shot",
      "Over many generations, animals would change shape: shorter, stockier, with thicker legs, the way an elephant's legs are thicker than a deer's.",
      imgs=["clip:elephants@3"]),

    # ==================== 5. A MILLION YEARS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Even the mountains would give way. Rock can only hold up so much weight.",
      imgs=["clip:mountains@2"]),
    S("million", "shot",
      "That's why Mars, with about a third of Earth's gravity, has a volcano two and a half times taller than Everest. With double gravity, the tallest peaks would slowly sag and spread, and new mountains would never rise as high.",
      viz="peaks"),
    S("million", "shot",
      "The planet would grow flatter. The trees shorter. The animals sturdier. Earth would still be alive, but it would look like a different world.",
      imgs=["clip:mountains@12"]),

    # ==================== 6. WHY ONE G? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So what does all this tell us? Almost everything about our world is tuned to exactly one g: the height of our trees, the size of our mountains, the way our hearts pump and how fast our rockets have to fly.",
      imgs=["clip:mountains@73*0.6"]),
    S("payoff", "shot",
      "Gravity is the force you never notice, because it never changes. Double it, and within minutes we'd lose our satellites, within the hour, our sky as we know it, and within days, our Moon as we know it.",
      imgs=["clip:soyuz@5"]),
    S("payoff", "statement",
      "The pull that keeps your feet on the ground is set just right. We only see how right when we imagine it twice as strong.",
      title="ONE G IS JUST RIGHT", imgs=["clip:moon@4"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if Earth's gravity suddenly doubled tonight? Within five minutes the Space Station falls out of the sky. Within the hour the sky itself sinks to half its height, the air pressure doubles and the squeezed air heats up. Within ten days the Moon swings in to a third of its distance, raising tides about thirteen times bigger.

From the first second (your weight, your heart, falls and throws) to a million years (lower mountains, shorter trees, sturdier animals): what double gravity would do to you, the sky, the oceans, the Moon and life on Earth, and why our world is tuned to exactly one g.

Physics notes: orbits computed with Newton's law for twice Earth's pull; atmosphere from hydrostatic balance and adiabatic compression (a simple estimate); airliner load limits from FAA rules (14 CFR 25.337); tree height limits from Koch et al., Nature 2004; centrifuge chickens from A. H. Smith et al., UC Davis (1960s); super-Earth launches from Hippke, Int. J. Astrobiology 2018. Figures are rounded."""

TAGS = "#gravity #whatif #space #physics #moon #whatiflab"

THUMB = {
    "img": "clip:moon@2",
    "lines": [("GRAVITY x2", "F4F7FB"), ("TONIGHT", "FF8A3C")],
    "sub": "The Moon swings in to a third of its distance",
    "size": 150,
}
