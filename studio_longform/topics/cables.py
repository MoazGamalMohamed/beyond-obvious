# -*- coding: utf-8 -*-
"""What If Lab: "What If Every Undersea Internet Cable Snapped Tonight?" (long-form, ~10 min). Slot: Sun 24 Jan 2027.

Premise: at midnight every telecom cable on the seafloor breaks once, in deep water, at the same moment. Satellites,
land cables, power stations and the ships that repair cables are untouched. Nobody is hurt.
Visuals: real moving footage (NASA / NOAA public domain, Wikimedia Commons PD / CC0 / CC BY), 1858-1866 cable
lithographs by Robert Dudley (CC0, Metropolitan Museum), our own Blender seabed shots (lf-3d release), and lf_net.py
drawings (viz=..., options in vopt={...}).

Fact notes (checked Dec 2026; rounded on screen):
- TeleGeography FAQ (2026): "over 1.5 million kilometers of submarine cables in service"; more than 600 active and
  planned cables; a cable is "typically as wide as a garden hose" for most of its route, the glass fibres "roughly the
  diameter of a human hair"; ~200 faults a year (ICPC). 1.5e6 km / 40,075 km = 37 laps of the equator.
- ITU backgrounder (2025): over 170 cable repairs reported in 2025, "almost four cable failures per week";
  main causes accidental fishing and anchoring, then earthquakes, landslides, tsunamis.
- Scientific American (2025): ~60 specialised vessels lay and repair cables worldwide; fewer than 20 are dedicated
  only to repair; 150-200 faults a year, 70-80 % from fishing gear and anchors; a repair holds a ship on site for days.
- Satellites: 0.37 % of all U.S. international capacity (FCC data quoted in the TeleGeography FAQ).
- Light in silica fibre: ~200,000 km/s (refractive index ~1.47); London-New York ~6,000 km of cable -> ~0.03 s.
- Deep-sea cable build (lightweight cable): fibres in a gel-filled steel tube, steel strength wires, copper layer that
  feeds power to the repeaters (amplifiers), polyethylene jacket.
- Facebook, 4 Oct 2021 (engineering.fb.com, 5 Oct 2021): a maintenance command took down all backbone connections;
  DNS servers became unreachable; ~6 hours; "we sent engineers onsite to the data centers"; facilities' high physical
  security slowed recovery. Instagram and WhatsApp were down too.
- BIS Triennial Survey (Sep 2025): FX trading $9.6 trillion a day (April 2025); biggest centres UK, US, Singapore, HK.
- Maersk / NotPetya (June 2017): chair Jim Hagemann Snabe (Davos, Jan 2018): reinstalled 4,000 servers and 45,000 PCs
  in about 10 days.
- Tonga (NPR, 22 Feb 2022): the 15 Jan 2022 eruption/tsunami cut the cable; internet restored after more than five
  weeks; the crew replaced about 90 km of cable and had to borrow spare cable from other companies; Starlink stopgap.
- 1858 (IEEE Spectrum): Queen Victoria's 98-word message on 16 Aug 1858 took almost 16 hours over the 3,200 km cable;
  the cable failed within weeks. Packet steamers took ~10 days.
- 1865-66 (PBS American Experience; atlantic-cable.com, Field's account): the Great Eastern's cable snapped and sank on
  2 Aug 1865; in 1866 the ship completed a new cable (27 Jul) and on 2 Sep 1866 hooked the lost 1865 cable from about
  1,900 fathoms (~3.5 km) after some thirty casts of the grapnel, spliced it and completed it.
- Google (Feb 2021): Dunant (Virginia Beach - Saint-Hilaire-de-Riez) 250 Tbps, "enough to transmit the entire
  digitized Library of Congress three times every second".
- Paul Baran, RAND, "On Distributed Communications" (1964): centralised / decentralised / distributed networks;
  a distributed mesh survives the loss of many nodes.
- Telephone patented 1876 -> "older than the telephone".
"""

TITLE = "What If Every Undersea Internet Cable Snapped Tonight?"
SLUG = "WhatIfLab_If_Undersea_Cables_Snapped"
BRAND = "WHAT IF LAB"
BRAND_NAME = "What If Lab"
VOICE = "bm_george"
SPEED = 0.90
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Midnight"),
    ("hour",    "The First Second"),
    ("week",    "The First Hour"),
    ("year",    "The First Day"),
    ("k1000",   "The Repair"),
    ("million", "The Long Wait"),
    ("payoff",  "Why It Never Happens"),
]

PAL = {   # (deep bg tint, accent, accent2): deep-sea blue, fibre cyan, signal amber
    "cold":    ("04080f", "5FD8FF", "FFB347"),
    "hour":    ("050a12", "5FD8FF", "FFB347"),
    "week":    ("07090f", "FFB347", "5FD8FF"),
    "year":    ("0a0807", "FF8A4C", "FFC96B"),
    "k1000":   ("060b10", "6FE3C8", "FFB347"),
    "million": ("0a0912", "B9A0FF", "5FD8FF"),
    "payoff":  ("050a12", "FFD36B", "5FD8FF"),
}

NASAV = "https://images-assets.nasa.gov/video/"
LF3D = "https://github.com/moazgamalmohamed/beyond-obvious/releases/download/lf-3d/"
B3D = "What If Lab (Blender, our own render)"
NIGHT = "GSFC_20170412_Lights_m12573_EarthAtNight"
NCROP = "iw*0.86:ih*0.86:0:ih*0.14"        # keeps the NASA logo bug (top right) out of frame


def nasa(i, **kw):
    return dict(url=NASAV + i + "/" + i + "~large.mp4", credit="NASA (public domain)", **kw)


CLIPS = {
    # our own Blender shots (terrain/bio.py "seabed")
    "seabed":     dict(url=LF3D + "net_seabed.mp4", credit=B3D),
    "snap":       dict(url=LF3D + "net_snap.mp4", credit=B3D),
    # NASA (public domain): Earth at night (caption-free windows only, logo bug cropped)
    "nightus":    nasa(NIGHT, ss=26.5, t=6.2, crop=NCROP),
    "nightindia": nasa(NIGHT, ss=46.2, t=4.6, crop=NCROP),
    "nightglobe": nasa(NIGHT, ss=14.0, t=2.8, crop=NCROP),
    "nightworld": nasa(NIGHT, ss=58.0, t=3.4, crop=NCROP),
    # Wikimedia Commons (public domain / CC0 / CC BY)
    "earthnight": dict(file="File:Five Minutes in Orbit (154728).webm"),
    "medusa":     dict(file="File:Okeanos Explorer PR and USVI Dive 8- Psychedelic Medusa-NOAA-1280x720.webm"),
    "abyss":      dict(file="File:In situ video of Santjordia pagesi holotype specimen HD84GS1 (DLSI063) as recorded by remotely operated underwater vehicle Hyper-Dolphin.webm", ss=20, t=60),
    "isopod":     dict(file="File:Bathynomus giganteus.webm"),
    "fibretips":  dict(file="File:Fiber Optic Filament Tips (Free to Use Stock Video Footage).webm"),
    "pulse":      dict(file="File:Observation-of-laser-pulse-propagation-in-optical-fibers-with-a-SPAD-camera-srep43302-s1.ogv",
                       crop="iw*0.64:ih*0.52:iw*0.34:ih*0.17"),       # the coiled fibre, without the "T = 12 ns" label
    "flaps":      dict(file="File:Split-Flap Display at Changi Airport Terminal 2 - October 2023.webm"),
    "skyline":    dict(file="File:San Francisco Eclipse.webm"),
    "ship":       dict(file="File:Angela Oulu 20210724.webm"),
    "cranes":     dict(file="File:Hamburg (Timelapse-Test).webm"),
    "portnight":  dict(file="File:Aerial views at night of Cork Container Terminal (CCT) in Ringaskiddy, County Cork, Ireland.webm", ss=10, t=40),
    "tonga":      dict(file="File:Tonga Volcano Eruption 2022-01-15 0320Z to 0610Z Himawari-8 visible.webm",
                       crop="iw*0.80:ih*0.45:iw*0.10:ih*0.28"),     # the plume, without the time stamp and satellite name
    "coast":      dict(file="File:Oregon Coast Odyssey- FPV Drone Captures Stunning Ocean Views.webm", ss=5, t=60),
    "iceland":    dict(file="File:Ocean waves at Lækjavik beach, Iceland.webm"),
    "boats":      dict(file="File:Boats Anchored near the Coast of Madeira Island, Portugal Free Stock Footage - No Copyright Videos.webm"),
    "dish":       dict(file="File:Landsat 4 Ground Station.webm"),
}


# outro (lf_topic._outro): follow line after the payoff, then a tease of the next film; pinned-comment text
NEXT = dict(when="Next Sunday", topic="moon", clip="lromoon", at="1", title="WHAT IF THE MOON LEFT TONIGHT?",
            line="Next Sunday: what if the Moon left tonight? The tides, the dark nights, even the way Earth spins would never be the same.",
            card="Next Sunday: What If the Moon Left Tonight?")
COMMENT = 'Be honest: how long could you last without the internet? 👇'

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Tonight, at the stroke of midnight, every internet cable on the bottom of the ocean snaps. All of them, at the same moment.",
      title="TONIGHT, EVERY UNDERSEA CABLE SNAPS", imgs=["clip:seabed@1"]),
    S("cold", "shot",
      "You might think the internet comes down from satellites. It doesn't. Almost all of it crawls along the seafloor, through cables about as wide as a garden hose.",
      viz="map", vopt={"mode": "live"}),
    S("cold", "shot",
      "Within a second, whole countries are cut off from the rest of the world. Within a day, money stops crossing borders. And the fleet that has to fix it all is only about sixty ships.",
      imgs=["clip:snap@2"]),
    S("cold", "shot",
      "This is what would happen, from the first second to the long months after, and why it has never happened.",
      imgs=["clip:nightworld@0"]),
    S("cold", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=3.2),

    # ==================== 1. THE FIRST SECOND ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "stat",
      "First, look at what's down there. More than one and a half million kilometres of cable lie across the world's seas. That's enough to wrap around the Earth more than thirty-five times.",
      num=1.5, numfmt="dec1", suffix=" million km", title="of cable on the seafloor", sub="about 37 times around the Earth", imgs=["clip:abyss@4"]),
    S("hour", "shot",
      "Most of it rests in the dark, kilometres down, where strange animals wander past it.",
      imgs=["clip:isopod@6", "clip:medusa@8"]),
    S("hour", "shot",
      "Cut one open, and you'd find a plastic jacket, a layer of copper that carries power, steel wires for strength, and at the very centre, a few strands of glass, each about as thin as a hair.",
      viz="cross"),
    S("hour", "shot",
      "Pulses of light race down those glass threads, carrying every message, video and payment that crosses an ocean.",
      imgs=["clip:fibretips@4"]),
    S("hour", "shot",
      "Inside the glass, light travels at about two hundred thousand kilometres a second. A message from London reaches New York in about three hundredths of a second.",
      cap="London to New York: about 0.03 s", imgs=["clip:pulse@2"]),
    S("hour", "shot",
      "Now, at midnight, all of that light goes dark.",
      viz="map", vopt={"mode": "snap"}),
    S("hour", "shot",
      "What about satellites? They're up there, but they carry only a sliver. For the United States, satellites handle less than half of one percent of the capacity linking it to the rest of the world.",
      viz="share"),
    S("hour", "shot",
      "So the internet doesn't vanish. It shatters. On each continent, countries can still reach their neighbours over cables buried on land. But the oceans have become walls.",
      imgs=["clip:coast@6"]),
    S("hour", "shot",
      "And some places have no land link to anywhere at all. Britain. Ireland. Iceland. Japan. Australia. New Zealand. Hawaii. In one second, each of them is on its own.",
      viz="map", vopt={"mode": "islands"}),

    # ==================== 2. THE FIRST HOUR ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "You'd notice it straight away. Some websites would load, and some would just spin. Anything stored on a computer across the ocean is suddenly out of reach.",
      imgs=["clip:skyline@6"]),
    S("week", "shot",
      "Strangely, a lot of videos would still play. Big video sites keep copies of their most popular videos in buildings near you. So your favourite clip might load, while a small website fails.",
      viz="cache"),
    S("week", "shot",
      "But many apps quietly check in with a server in another country when you log in. Some messaging apps, email, maps and games would simply freeze.",
      imgs=["clip:nightus@0"]),
    S("week", "shot",
      "Your phone would still know exactly where you are. GPS satellites send their signals straight to your phone, no cables needed. But the map under your blue dot might never load.",
      cap="GPS still works", imgs=["clip:earthnight@10*0.8"]),
    S("week", "shot",
      "We've had a small taste of this. On the fourth of October, 2021, one mistaken command cut Facebook's data centres off from the internet. Instagram and WhatsApp went down with it, for about six hours.",
      cap="4 October 2021: about 6 hours", imgs=["clip:nightindia@0"]),
    S("week", "shot",
      "Engineers couldn't fix it from a keyboard. They had to be sent to the data centres in person, because the network they'd normally use to log in was the very thing that had broken.",
      imgs=["clip:fibretips@20"]),
    S("week", "statement",
      "Now imagine that, for the whole planet, all at once.",
      title="NOW SCALE THAT TO THE PLANET", imgs=["clip:nightglobe@0"]),

    # ==================== 3. THE FIRST DAY ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "stat",
      "By morning, the trouble spreads from screens to the real world. Every day, traders swap almost ten trillion dollars' worth of currencies, much of it between London, New York, Singapore and Tokyo.",
      num=9.6, numfmt="dec1", suffix=" trillion", title="dollars of currency traded every day", sub="BIS survey, April 2025", imgs=["clip:skyline@20"]),
    S("year", "shot",
      "Those trades would stall. A bank card from abroad might be refused at the till, because the shop can't reach the bank that issued it.",
      imgs=["clip:nightus@3"]),
    S("year", "shot",
      "Container ships would keep sailing. They steer by satellite. But the paperwork for every box on board, the customs forms, the bookings, the slot at the next port, travels by internet.",
      imgs=["clip:ship@2", "clip:cranes@10"]),
    S("year", "shot",
      "In 2017, a cyberattack wiped the computers of Maersk, one of the world's biggest shipping companies. Its port terminals around the world slowed to a crawl.",
      cap="NotPetya cyberattack, June 2017", imgs=["clip:portnight@22"]),
    S("year", "stat",
      "It took about ten days to reinstall four thousand servers and forty-five thousand computers. That was one company. Now imagine every company, at once.",
      num=45000, suffix="", title="computers reinstalled", sub="plus 4,000 servers, in about ten days", imgs=["clip:cranes@30"]),
    S("year", "shot",
      "Planes could still fly. Pilots over the ocean talk by radio and satellite. But airlines would struggle to sell tickets, swap crews and share passenger lists between continents.",
      imgs=["clip:flaps@6"]),
    S("year", "statement",
      "The world still has power, water and food. It just can't talk to itself.",
      title="THE WORLD CAN'T TALK TO ITSELF", imgs=["clip:nightworld@1"]),

    # ==================== 4. THE REPAIR ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So who fixes a broken cable on the bottom of the sea? A special ship, with a hook on a very long rope.",
      imgs=["clip:coast@30"]),
    S("k1000", "shot",
      "It sails to the break, lowers a hook kilometres down and drags it along the seabed until it snags the cable. It hauls up one end, then the other, and splices in fresh cable on deck. A single repair can keep the ship there for days.",
      viz="grapnel"),
    S("k1000", "shot",
      "This trick is a hundred and sixty years old. In 1865, the giant steamship Great Eastern was laying a cable across the Atlantic when it snapped, and the end sank into water more than three kilometres deep.",
      cap="Great Eastern, 2 August 1865", imgs=["wl cables lost 1865"]),
    S("k1000", "shot",
      "The next summer, the ship came back and went fishing for it. After some thirty tries, the hook held. The lost cable was hauled up from the abyss, spliced, and finished. It worked.",
      cap="The grappling deck of the Great Eastern", imgs=["wl cables grapple deck"]),
    S("k1000", "shot",
      "Today, around two hundred cables break every year, mostly snagged by fishing gear and ships' anchors. Cable ships fix them, one at a time.",
      cap="About 200 breaks a year", imgs=["clip:boats@4"]),
    S("k1000", "shot",
      "But tonight there would be hundreds of breaks at once, and only about sixty ships in the whole world that lay or repair these cables. Fewer than twenty of them do nothing but repairs.",
      viz="repair"),
    S("k1000", "shot",
      "And one break can take weeks to fix. In January 2022, an undersea volcano erupted near Tonga, and its tsunami tore through the island nation's only international cable.",
      cap="Tonga, 15 January 2022", imgs=["clip:tonga@1"]),
    S("k1000", "stat",
      "Tonga was cut off for more than five weeks. The crew had to replace about ninety kilometres of cable, and borrow spare cable from other companies to do it.",
      num=5, suffix=" weeks", title="Tonga offline", sub="about 90 km of cable replaced", imgs=["clip:iceland@2"]),

    # ==================== 5. THE LONG WAIT ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Now picture that everywhere at once. Spare cable would run short. Governments would have to choose which cables get fixed first.",
      imgs=["clip:ship@8"]),
    S("million", "shot",
      "While the ships work, the world would lean on satellites. Hospitals, governments and emergency services would likely get first call on the little capacity there is.",
      imgs=["clip:dish@1"]),
    S("million", "shot",
      "For everyone else, reaching another continent would feel like the internet of the nineteen-nineties: slow, patchy and expensive.",
      imgs=["clip:nightus@1"]),
    S("million", "shot",
      "One by one, the oceans would light up again, the busiest routes first. Islands and poorer countries, with fewer cables and fewer ships nearby, would probably wait the longest.",
      viz="repair"),
    S("million", "shot",
      "It could take many months before the world was fully reconnected.",
      imgs=["clip:seabed@6"]),

    # ==================== 6. WHY IT NEVER HAPPENS ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "Undersea cables are older than the telephone. In 1858, two ships laid the first cable across the Atlantic.",
      cap="HMS Agamemnon, 1858", imgs=["wl cables agamemnon 1858"]),
    S("payoff", "shot",
      "Queen Victoria's first message, just ninety-eight words, took about sixteen hours to get through. A few weeks later, the cable died. Today, a single cable can carry two hundred and fifty terabits every second. Enough, its builders say, to send the whole digitized Library of Congress across the ocean three times a second.",
      viz="speed"),
    S("payoff", "shot",
      "And here's why tonight's disaster has never happened. In 1964, an engineer named Paul Baran showed that a network with many paths and no centre could lose pieces and still hold together.",
      viz="baran"),
    S("payoff", "shot",
      "That's how the internet was built. Cables break about four times a week, and almost nobody notices, because the traffic simply flows around the damage.",
      cap="About four breaks a week", imgs=["clip:fibretips@36"]),
    S("payoff", "statement",
      "The cloud isn't in the sky. It's on the bottom of the sea.",
      title="THE CLOUD IS ON THE SEAFLOOR", imgs=["clip:seabed@4"]),
    S("payoff", "shot",
      "So the next time a video loads in a second, remember: it may have just crossed an ocean, as a flash of light in a glass thread as thin as a hair, lying in the dark, kilometres down.",
      imgs=["clip:snap@5"]),
    S("payoff", "chapter", "", card="WHAT IF LAB", sub=TITLE, hold=4.0),
]

DESC = """What if every undersea internet cable snapped tonight? Almost all the data that crosses an ocean travels through cables about as wide as a garden hose, lying on the seafloor. Satellites carry only a sliver. Cut them all and the internet doesn't vanish: it shatters into islands.

From the first second (whole countries cut off, apps freezing, GPS still working) to the first day (currency trading, shipping and airlines in trouble) and the long repair (about sixty cable ships, a hook on a rope kilometres down), plus the 1858 cable, the Great Eastern's 1866 rescue of a lost cable, and Paul Baran's idea that keeps the internet alive.

Sources: TeleGeography submarine cable FAQ; ITU submarine cable resilience backgrounder; International Cable Protection Committee; Scientific American on the cable repair fleet; FCC capacity data; Facebook engineering, 5 Oct 2021; BIS Triennial Survey 2025; Maersk statements on NotPetya (2018); NPR on Tonga's cable repair (2022); IEEE Spectrum on the 1858 cable; PBS American Experience and Cyrus Field's history on the 1865-66 cables; Google on the Dunant cable (2021); Paul Baran, "On Distributed Communications" (RAND, 1964). Figures are rounded."""

TAGS = "#internet #whatif #ocean #technology #science #whatiflab"

THUMB = {
    "img": "clip:snap@6",
    "lines": [("EVERY CABLE", "F4F7FB"), ("SNAPPED", "5FD8FF")],
    "sub": "The internet lives on the seafloor",
    "size": 150,
}
