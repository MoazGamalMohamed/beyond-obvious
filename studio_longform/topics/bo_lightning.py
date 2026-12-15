# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Lightning Hits Your Car. Why Do You Live? (It's Not the Tires)" (~9 min). Fri Feb 5 2027.

One everyday belief almost everyone holds: the rubber tires protect you from lightning in a car. They don't. The
metal shell carries the current around you and into the ground (the Faraday-cage idea). From there: what a bolt
really is, why planes survive it, where lightning actually gets people, and the few rules that keep you alive.

Facts (checked Dec 14 2026; rounded on screen):
- NWS "Lightning and cars" (weather.gov/safety/lightning-cars): the outer metal shell of hard-topped metal vehicles
  protects people inside with the windows closed; rubber tires give no protection. Lightning usually hits the
  antenna or roofline, passes through the outer metal shell, then through the tires to the ground; damage to
  antenna, electrical system, rear windshield and tires is common; the car can be left inoperable; fire possible.
- Soft-top convertibles, motorcycles, bicycles: no metal shell -> no protection (NWS safety guidance).
- NWS (weather.gov/abq): air near a strike heated to about 50,000 F, hotter than the Sun's surface (~10,000 F).
- NOAA JetStream "Lightning safety": 20-30 US deaths a year on average, hundreds injured; can strike more than
  10 miles from the rain; flash-to-bang: seconds / 3 = km (seconds / 5 = miles); stay inside 30 minutes after
  the last thunder.
- NWS "Lightning myths": lightning often strikes the same place repeatedly; Empire State Building ~23 times a year
  on average; "bolts from the blue" can strike 10-15 miles from the storm; crouching does not make you safe;
  victims carry no charge, safe to touch and give first aid.
- NWS "Lightning and airplanes": commercial airliners are struck on average about once or twice a year; built
  with conducting paths that carry the current. Pan Am Flight 214 (Dec 8 1963, Elkton, Maryland): lightning
  ignited fuel vapour; the last US airliner crash blamed on lightning.
- CDC lightning data (2006-2025): almost 90 % of victims survive; 517 deaths over the period; leisure (fishing,
  boating, golf, walking) nearly two-thirds of deaths; work ~20 %; males four times more likely to be struck.
- NWS "How lightning strikes": ground current causes the most lightning deaths and injuries; side flash from
  trees. Norway, Hardangervidda, Aug 2016: 323 wild reindeer killed by one lightning storm (Norwegian
  Environment Agency).
- Michael Faraday (1836): sat inside a room coated with metal foil while high-voltage discharges hit the outside;
  his electroscope showed no charge inside (the "Faraday cage").
- A flash usually has several return strokes down the same channel (hence the flicker); a stepped leader comes
  down and an upward streamer meets it (NWS / NSSL lightning basics).
- Roy Sullivan, US park ranger, struck 7 times 1942-1977 and survived all (Guinness World Records).
"""

TITLE = "Lightning Hits Your Car. Why Do You Live?"
SLUG = "BeyondObvious_Lightning_Hits_Your_Car"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "One Bolt"),
    ("hour",    "What a Bolt Really Is"),
    ("week",    "The Tire Myth"),
    ("year",    "Metal Cages in the Sky"),
    ("k1000",   "Where Lightning Gets People"),
    ("million", "It Does Strike Twice"),
    ("payoff",  "How to Stay Alive"),
]

PAL = {   # Beyond Obvious: storm navy, electric blue, signature yellow
    "cold":    ("0b1030", "9CC4FF", "FFC23D"),
    "hour":    ("0c1232", "FFC23D", "9CC4FF"),
    "week":    ("0f1030", "73E0FF", "FFC23D"),
    "year":    ("0c1430", "9CC4FF", "FFC23D"),
    "k1000":   ("120e2a", "FF8A5C", "FFC23D"),
    "million": ("101236", "C9A6FF", "FFC23D"),
    "payoff":  ("0c1430", "FFD24D", "73E0FF"),
}

LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "3D animation rendered in Blender for this film (procedural, no third-party assets)"
CLIPS = {
    # Wikimedia Commons lightning footage (CC0 / CC BY), whole clips; moments picked with clip:key@seconds
    "tokyo":    dict(file="File:Heat lightning - tokyo area - Aug 30 2021.webm"),                          # CC BY 4.0, 46 s
    "myanmar":  dict(file="File:လျှပ်စီးလက် မိုးချုန်းသည်.webm"),   # CC0, 147 s
    "lille":    dict(file="File:Éclairs orage de canicule soir 20 juin 2026 Lille a2.ogg"),                # CC BY 4.0, 66 s
    "lille2":   dict(file="File:Éclairs orage de canicule soir 20 juin 2026 Lille.ogg"),                   # CC BY 4.0, 123 s
    "slowmo":   dict(file="File:Lightning strikes in slow motion (240fps) in Muurame, Finland.webm"),          # CC BY 3.0, portrait 8 s
    "skysq":    dict(file="File:Sky Lightning Phenomenon.webm"),                                                # CC BY 4.0, square 14 s
    "carrain":  dict(file="File:The nighttime attack of freezing rain rattled the front windows of the car..webm"),  # CC BY 4.0, 11 s
    # driving / rain / flying / open ground (BOLT2 search, Dec 14)
    "highway":  dict(file="File:Dest-20220814 170517.ogv"),                                                     # CC0, 15 s, wet road through windscreen
    "road2":    dict(file="File:October 2021 California rainstorm - Sonoma - 2021-10-24 - Sarah Stierch 12.ogg"),  # CC BY 4.0, 8 s, 4K
    "plane":    dict(file="File:Takeoff From Oakland International Airport (OAK).webm"),                       # CC0, 314 s, window view
    "field":    dict(file="File:Leon Golf & Country Club, Leon Iowa.. Drone flyover holes 1 thru 9.webm"),     # CC BY 3.0, 291 s
    "tree":     dict(file="File:Centre Frame of a Faculty of Geography Tree, One.webm"),                       # CC BY 4.0, 28 s
    "sat":      dict(file="File:Lightning Flashes From Line of Thunderstorms at Night (CIRA 2026-03-16 - nolabels).webm",
                     crop="iw*0.84:ih*0.84:0:0"),                                                               # PD (NOAA/CIRA), logos cropped off
}

# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: why you can't tickle yourself, no matter how hard you try.",
            card="A new film every Friday")
COMMENT = "Have you ever been close to a lightning strike? How far away was it? 👇"


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "You're driving home in a storm. There's a flash, a bang so loud it shakes your teeth, and a bolt of lightning hits the roof of your car.",
      title="LIGHTNING HITS YOUR CAR", imgs=["clip:tokyo@0*0.8"]),
    S("cold", "shot",
      "For a split second, the air around that bolt is hotter than the surface of the Sun. And you're sitting about a metre away from it.",
      viz="bolt"),
    S("cold", "shot",
      "You'll almost certainly be fine. Shaken, a bit deaf, but fine. Ask people why, and nearly everyone gives the same answer.",
      imgs=["clip:road2@0"]),
    S("cold", "statement",
      "The rubber tires. And that answer is wrong.",
      title="IT'S NOT THE TIRES", imgs=["clip:lille@18*0.8"]),
    S("cold", "shot",
      "What actually saves you is stranger, and it's the same trick that keeps airliners flying through storms. So let's follow one bolt, from the cloud to the ground, and see where it really goes.",
      viz="car"),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. WHAT A BOLT REALLY IS ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Inside a thundercloud, ice and water crash into each other and pull electric charge apart. The bottom of the cloud fills with negative charge, until the air can't hold it back.",
      imgs=["clip:myanmar@9*0.8"]),
    S("hour", "shot",
      "Then a faint channel of charge starts to creep down from the cloud, in jumps of a few dozen metres at a time. It's called a stepped leader, and it's almost invisible.",
      viz="bolt"),
    S("hour", "shot",
      "As it gets close, the ground answers. Tall, pointed things, a tree, a pole, a person, send up streamers of their own. When one of them touches the leader, the circuit is complete.",
      viz="bolt"),
    S("hour", "shot",
      "That's when the bright part happens: the return stroke. A huge current races up the channel, and often it fires again and again down the same path. That's why lightning seems to flicker.",
      viz="bolt", vopt={"strokes": True}),
    S("hour", "shot",
      "The air in that channel is heated to about fifty thousand degrees Fahrenheit. The surface of the Sun is around ten thousand.",
      viz="heat"),
    S("hour", "shot",
      "Air heated that fast bursts outward. That blast is thunder.",
      imgs=["clip:lille2@3*0.8"]),
    S("hour", "shot",
      "And because light arrives almost instantly while sound is slow, you can measure the distance yourself. Count the seconds from the flash to the bang, and divide by three. That's the distance in kilometres.",
      viz="count"),
    S("hour", "statement",
      "So the bolt has just punched its way through kilometres of air, one of the best insulators there is. Keep that in mind.",
      title="KILOMETRES OF AIR", imgs=["clip:slowmo@0*0.5"]),

    # ==================== 2. THE TIRE MYTH ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "Here's the problem with the tire story. A bolt that has just crossed several kilometres of air is not going to be stopped by a few centimetres of rubber.",
      viz="gap"),
    S("week", "shot",
      "In fact, when lightning hits a car, it usually goes straight through the tires on its way to the ground. They're often wrecked.",
      imgs=["clip:highway@3"]),
    S("week", "shot",
      "What protects you is the metal. Lightning tends to hit the roof or the antenna. From there, the current flows over the car's outer metal shell, down the sides, and jumps to the ground.",
      viz="car"),
    S("week", "shot",
      "Electric current takes the easiest path, and the metal skin around you is a far easier path than your body. So it flows around you, not through you.",
      viz="car", vopt={"tires": True}),
    S("week", "shot",
      "Which also means the car only protects you while you're inside it. Standing outside, leaning on the door, those tires won't help you at all.",
      imgs=["clip:carrain@0"]),
    S("week", "shot",
      "The idea is almost two hundred years old. In 1836, the scientist Michael Faraday built a room lined with metal foil, stepped inside, and had powerful sparks fired at the outside.",
      viz="faraday"),
    S("week", "shot",
      "His instruments inside showed no charge at all. The metal skin had carried it all away. Today we call that a Faraday cage.",
      viz="faraday"),
    S("week", "shot",
      "A car isn't a perfect cage. It has windows and gaps. But it works well enough that, according to the US National Weather Service, people inside a hard-topped metal car are protected, as long as the windows are closed.",
      imgs=["clip:road2@2"]),
    S("week", "shot",
      "The car itself may not be so lucky. Melted antennas, dead electronics, a shattered rear window, burst tires. Sometimes the car won't start again. Sometimes it catches fire.",
      imgs=["clip:highway@12"]),
    S("week", "shot",
      "And the trick only works if there's a metal shell. A soft-top convertible, a motorbike or a bicycle gives you no protection at all.",
      viz="car", vopt={"soft": True}),
    S("week", "statement",
      "It's not the rubber under you. It's the metal around you.",
      title="THE METAL AROUND YOU", imgs=["clip:tokyo@13*0.8"]),
    S("week", "statement",
      "If that one surprised you, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", imgs=["clip:myanmar@99*0.8"]),

    # ==================== 3. METAL CAGES IN THE SKY ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "Now think about a plane. Thirty-five thousand feet up, no ground anywhere near it, no tires touching anything. If tires were the secret, planes would be in trouble.",
      imgs=["clip:plane@2"]),
    S("year", "shot",
      "Yet an airliner is struck by lightning about once or twice a year, on average. Most passengers never notice more than a bright flash and a loud bang.",
      viz="plane"),
    S("year", "shot",
      "The bolt usually enters at a point like the nose or a wingtip, runs along the plane's conducting skin, and leaves from another point, like the tail. It passes through the plane's outer shell and carries on its way.",
      viz="plane"),
    S("year", "shot",
      "Planes are built for this. They have conducting paths designed into them, and their fuel tanks and electronics are shielded and sealed against sparks.",
      imgs=["clip:plane@10"]),
    S("year", "shot",
      "Those rules came at a cost. In 1963, Pan Am Flight 214 was hit by lightning over Maryland. A spark ignited fuel vapour in a tank, and the plane went down. It's the last US airliner crash blamed on lightning.",
      imgs=["clip:lille@34*0.8"]),
    S("year", "statement",
      "A car on the road and a plane in the sky survive lightning the same way. Not by blocking it, but by giving it a path around you.",
      title="A PATH AROUND YOU", imgs=["clip:skysq@0*0.8"]),

    # ==================== 4. WHERE LIGHTNING GETS PEOPLE ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So where does lightning actually hurt people? Mostly outside, and often when they think they're safe.",
      imgs=["clip:field@2"]),
    S("k1000", "shot",
      "In the United States, lightning kills twenty to thirty people in an average year, and injures hundreds more.",
      imgs=["clip:field@6"]),
    S("k1000", "shot",
      "Lightning can land more than ten miles, about sixteen kilometres, from where the rain is falling. Some bolts come out of a clear patch of sky. They're called bolts from the blue.",
      viz="count", vopt={"reach": True}),
    S("k1000", "shot",
      "If you can hear thunder, you're close enough to be hit.",
      imgs=["clip:lille2@55*0.8"]),
    S("k1000", "shot",
      "And the most dangerous thing you can do is shelter under a tree. When lightning hits a tree, the current can jump sideways to a person standing next to it.",
      viz="ground"),
    S("k1000", "shot",
      "It also spreads out through the ground in all directions. This ground current is the cause of most lightning deaths and injuries, because it reaches so much further than the bolt itself.",
      viz="ground"),
    S("k1000", "shot",
      "In August 2016, a single storm in Norway killed three hundred and twenty-three wild reindeer on a mountain plateau. They were huddled together, and the current ran through the ground, and through them.",
      viz="ground", vopt={"herd": True}),
    S("k1000", "shot",
      "Crouching down doesn't make you safe either. The only safe places are a proper building, or a hard-topped metal car.",
      imgs=["clip:field@12"]),

    # ==================== 5. IT DOES STRIKE TWICE ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "You've probably heard that lightning never strikes the same place twice. It does, all the time. Tall, pointed things get hit over and over.",
      imgs=["clip:myanmar@106*0.8"]),
    S("million", "shot",
      "The Empire State Building in New York is struck about twenty-three times in an average year.",
      viz="repeat"),
    S("million", "shot",
      "People can be hit more than once, too. A US park ranger named Roy Sullivan was struck seven times between 1942 and 1977, and survived every one.",
      imgs=["clip:field@20"]),
    S("million", "shot",
      "That's the other surprise. In the United States, almost nine in ten people struck by lightning survive. But many live with lasting injuries, from burns to memory problems and chronic pain.",
      viz="odds"),
    S("million", "shot",
      "And most of the people killed were simply enjoying themselves. Fishing, boating, playing golf, walking outside. Nearly two thirds of the deaths happened during leisure.",
      viz="odds"),
    S("million", "shot",
      "Men are about four times more likely to be struck than women, and most of the people killed at work were men, often in building, farming and ranching.",
      imgs=["clip:field@26"]),
    S("million", "shot",
      "One more myth worth dropping: a person who's been struck does not carry any charge. It's safe to touch them, and quick first aid can save their life.",
      imgs=["clip:carrain@4"]),
    S("million", "statement",
      "Lightning isn't rare and random. It's predictable. And that means it's beatable.",
      title="PREDICTABLE, SO BEATABLE", imgs=["clip:myanmar@109*0.8"]),

    # ==================== 6. HOW TO STAY ALIVE ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "So here's what all of this boils down to.",
      viz="rules", vopt={"upto": 1}),
    S("payoff", "shot",
      "Get inside a real building or a hard-topped metal car. Close the windows, keep your hands in your lap, and stay off the door frame.",
      viz="rules", vopt={"upto": 2}),
    S("payoff", "shot",
      "Never shelter under a tree. Count the seconds from flash to bang, and if you can hear thunder at all, you're in range.",
      viz="rules", vopt={"upto": 4}),
    S("payoff", "shot",
      "And wait thirty minutes after the last rumble of thunder before you go back outside.",
      viz="rules"),
    S("payoff", "shot",
      "Next time lightning cracks overhead while you're driving, you'll know what's really going on. A current hotter than the Sun is racing across the metal around you, and leaving you alone.",
      imgs=["clip:highway@20"]),
    S("payoff", "statement",
      "Not the rubber under your wheels. The metal around your head.",
      title="THE METAL AROUND YOUR HEAD", imgs=["clip:skysq@2*0.8"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Lightning hits your car. Almost everyone thinks the rubber tires save you. They don't. A bolt that has just crossed kilometres of air isn't stopped by a few centimetres of rubber. It's the metal shell around you that carries the current away.

Inside: how a lightning bolt actually forms, why it's hotter than the Sun's surface, the flash-to-bang trick for measuring distance, Faraday's 1836 foil room, why airliners survive being struck once or twice a year, the ground current that killed 323 reindeer in one storm, the building that gets hit about 23 times a year, and the simple rules that keep you alive.

Sources: US National Weather Service (lightning safety, myths, cars, airplanes); NOAA JetStream; CDC lightning victim data 2006-2025; Norwegian Environment Agency (Hardangervidda, 2016). Figures are rounded."""

TAGS = "#lightning #physics #science #safety #beyondobvious"

THUMB = {
    "img": "clip:tokyo@16.75",
    "lines": [("LIGHTNING HITS", "F4F7FB"), ("YOUR CAR", "FFC23D")],
    "sub": "Why you live. (It's not the tires.)",
    "size": 118,
}
