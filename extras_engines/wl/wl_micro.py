"""What If Lab 6-7 s value shorts (extra lane, Dec 2026).

Same v5 engine as the daily episodes (flash-forward, Watt + Fizz, new bar), but only two lines:
the surprising claim (pair), then the number that proves it (bars). From February 2027 a 1.5 s
follow chip ("New experiment every day", or spec "nudge" = a tease of the next micro) lands right
after the payoff, then the clip loops; specs marked legacy_loop keep the Dec/Jan tight loop. The
first comment (question or tease, never a subscribe link) is the spec's fc. Kept OUT of eps_data.A/B
so the daily numbering and schedule never see these.

Numbers chosen so the bars read honestly at an int label (fmt_num rounds): densities in kg/m3,
areas in millions of km2, Europa in multiples of Earth's oceans. Each clip cites a checkable source.

Narration first (ChatterboxTTS, the locked Watt voice):
    # add the lines to ../pipeline/lines.json, then from the pipeline dir:
    WL_KEYS='^(mtrees|mphones|mvessels|meuropa|msaturn|mpacific|mantarctica|msunmoon|moxygen|mgreenland|molympus|muranus|mspeed|mbrain|mtree|mfalcon|mwaterball|msound|mjupiter)_' \
        /home/user/cbx/bin/python vox_gen.py
Then render:
    cd <pipeline>; python3 wl_micro.py WL-M01 WL-M02 ... WL-M07
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eps_data import E
import wl_auto as A
import wl_pop as P
import wl_coverframe as C

MICRO = {
    "WL-M01": E("mtrees", "trees-vs-stars", "Are There More Trees Than Stars? 🌳",
                "Earth has about 3 trillion trees (Crowther et al., Nature 2015). Our galaxy, the Milky Way, "
                "has roughly 100 to 400 billion stars, so even at the top estimate trees win by more than 7 to 1.",
                "MORE TREES?!", 1, "trillion", ("MORE TREES", "THAN STARS?!"), [
                    ("Earth has more trees than our galaxy has stars!", "pair",
                     dict(e1="🌳", l1="TREES", e2="⭐", l2="STARS", mid=">", at2="stars", w="shocked")),
                    ("About three trillion trees. Only a few hundred billion stars.", "bars",
                     dict(items=[("TREES", 3000, "🌳"), ("STARS (MAX)", 400, "⭐")], unit=" BN", vert=True,
                          ats=["trillion", "billion"], st="TREES WIN!", e="🌳")),
                ], tags="space",
                src="Crowther et al., 'Mapping tree density at a global scale', Nature 525, 201 (2015): ~3.04 trillion trees; "
                    "NASA: the Milky Way holds an estimated 100-400 billion stars",
                fc="Trees or stars: which did you guess? 👇"),

    "WL-M02": E("mphones", "phones-vs-people", "Are There More Phones Than People? 📱",
                "There are more active mobile connections on Earth than there are people -- roughly 8.9 billion "
                "connections (GSMA) versus about 8.1 billion people (UN).",
                "MORE PHONES?!", 1, "billion", ("MORE PHONES", "THAN PEOPLE?!"), [
                    ("There are more phones on Earth than there are people.", "pair",
                     dict(e1="📱", l1="PHONES", e2="🧑", l2="PEOPLE", mid=">", at2="people", w="shocked")),
                    ("Nearly nine billion mobile connections, and only about eight billion people.", "bars",
                     dict(items=[("PHONES", 8.9, "📱"), ("PEOPLE", 8.1, "🧑")], unit=" BN", vert=True,
                          ats=["billion", "billion"], st="PHONES WIN!", e="📱")),
                ], tags="tech",
                src="GSMA Mobile Economy: ~8.9 billion mobile connections; UN world population ~8.1 billion",
                fc="More phones than people -- did you guess that? 👇"),

    "WL-M03": E("mvessels", "blood-vessels-earth", "Could Your Blood Vessels Circle the Earth? 🩸",
                "Laid end to end, one adult's blood vessels stretch roughly 100,000 km -- about two and a half "
                "times the way around the Earth (circumference ~40,075 km).",
                "2.5x THE EARTH?!", 1, "thousand", ("YOUR BLOOD VESSELS", "CIRCLE EARTH 2.5x?!"), [
                    ("Your blood vessels could wrap right around the planet.", "pair",
                     dict(e1="🩸", l1="YOUR VESSELS", e2="🌍", l2="EARTH", mid=">", at2="planet", w="shocked")),
                    ("A hundred thousand kilometres. Earth is only forty thousand around.", "bars",
                     dict(items=[("YOUR VESSELS", 100000, "🩸"), ("EARTH", 40000, "🌍")], unit=" KM", vert=True,
                          ats=["thousand", "thousand"], st="2.5x AROUND!", e="🩸")),
                ], tags="biology",
                src="Widely cited: ~100,000 km of blood vessels per adult; Earth's circumference ~40,075 km (~2.5x)",
                fc="Your veins vs the whole planet -- wild, right? 👇"),

    "WL-M04": E("meuropa", "europa-ocean", "Which Moon Has More Water Than Earth? 🌊",
                "Jupiter's moon Europa hides a global ocean beneath its ice. NASA estimates it holds about twice "
                "as much water as all of Earth's oceans combined.",
                "MORE THAN EARTH?!", 1, "twice", ("A MOON WITH MORE WATER", "THAN EARTH?!"), [
                    ("A tiny moon holds more water than the whole Earth.", "pair",
                     dict(e1="🌙", l1="EUROPA", e2="🌍", l2="EARTH", mid=">", at2="Earth", w="shocked")),
                    ("Europa's hidden ocean is about twice all of Earth's oceans.", "bars",
                     dict(items=[("EUROPA", 2, "🌙"), ("EARTH", 1, "🌍")], unit="x", vert=True,
                          ats=["twice", None], st="2x THE WATER!", e="🌙")),
                ], tags="space",
                src="NASA (Europa Clipper): Europa's subsurface ocean may hold ~2x the water of Earth's oceans",
                fc="A moon beats the whole planet for water -- guess that? 👇"),

    "WL-M05": E("msaturn", "saturn-floats", "Is There a Planet That Would Float? 🪐",
                "Saturn's average density is lower than water's (~690 vs ~1,000 kg/m3). In a bathtub big enough, "
                "Saturn would float.",
                "A PLANET THAT FLOATS?!", 1, "float", ("SATURN", "WOULD FLOAT?!"), [
                    ("Saturn is so light that it would float in water.", "pair",
                     dict(e1="🪐", l1="SATURN", e2="💧", l2="WATER", mid="<", at2="float", w="shocked")),
                    ("Its density sits below water's, so Saturn would bob right up.", "bars",
                     dict(items=[("SATURN", 690, "🪐"), ("WATER", 1000, "💧")], unit=" KG/M3", vert=True,
                          st="LIGHTER THAN WATER", e="🪐")),
                ], tags="space",
                src="Saturn mean density ~687 kg/m3 < water ~997-1000 kg/m3",
                fc="A planet that floats -- which planet surprised you? 👇"),

    "WL-M06": E("mpacific", "pacific-vs-land", "Is One Ocean Bigger Than All Land? 🌊",
                "The Pacific Ocean covers about 165 million km2 -- larger than all of Earth's land put together "
                "(~149 million km2).",
                "BIGGER THAN ALL LAND?!", 1, "million", ("ONE OCEAN", "BIGGER THAN ALL LAND?!"), [
                    ("One ocean is bigger than all the land.", "pair",
                     dict(e1="🌊", l1="PACIFIC", e2="🗺️", l2="ALL LAND", mid=">", at2="land", w="shocked")),
                    ("A hundred sixty-five million, versus a hundred forty-nine.", "bars",
                     dict(items=[("PACIFIC", 165, "🌊"), ("ALL LAND", 149, "🗺️")], unit=" M SQ KM", vert=True,
                          ats=["million", None], st="OCEAN WINS!", e="🌊")),
                ], tags="geography",
                src="Pacific Ocean ~165.2 million km2; total land area ~148.9 million km2",
                fc="One ocean beats all the land -- surprised? 👇"),

    "WL-M07": E("mantarctica", "antarctica-desert", "What's the Biggest Desert on Earth? ❄️",
                "The largest desert on Earth is Antarctica, not the Sahara. A desert is defined by how little it "
                "rains, not by heat -- and Antarctica spans about 14 million km2 (the Sahara ~9 million).",
                "IT'S FROZEN?!", 1, "million", ("THE BIGGEST DESERT", "IS FROZEN?!"), [
                    ("The biggest desert on Earth is frozen solid.", "pair",
                     dict(e1="❄️", l1="ANTARCTICA", e2="🏜️", l2="SAHARA", mid=">", at2="frozen", w="shocked")),
                    ("Antarctica covers fourteen million. The Sahara, only nine.", "bars",
                     dict(items=[("ANTARCTICA", 14, "❄️"), ("SAHARA", 9, "🏜️")], unit=" M SQ KM", vert=True,
                          ats=["million", None], st="DRY, NOT HOT", e="❄️")),
                ], tags="geography",
                src="Antarctic Polar Desert ~14 million km2 (largest on Earth); Sahara ~9.2 million km2; deserts defined by precipitation",
                fc="The biggest desert is frozen -- did you know? 👇"),

    # --- replacements (2026-12-08): M03/M05/M07 repeated regular WL episodes; these three are new to WL ---
    "WL-M08": E("msunmoon", "sun-moon-400", "Why Do the Sun and Moon Look the Same Size? ☀️",
                "The Sun is about 400 times wider than the Moon, and also about 400 times farther away -- so in "
                "our sky they look almost exactly the same size. That coincidence is why total solar eclipses fit so perfectly.",
                "400x?!", 1, "farther", ("THE SUN IS 400x BIGGER", "SO WHY THE SAME SIZE?!"), [
                    ("The Sun is four hundred times wider than the Moon.", "pair",
                     dict(e1="☀️", l1="SUN", e2="🌙", l2="MOON", mid=">", at2="Moon", w="shocked")),
                    ("And four hundred times farther away. Perfect fit.", "bars",
                     dict(items=[("WIDER", 400, "☀️"), ("FARTHER", 400, "🌙")], unit="x", vert=True,
                          ats=["four", "four"], st="SAME SIZE IN THE SKY", e="🌙")),
                ], tags="space",
                src="NASA Science (Eclipses): the Sun's diameter is ~400x the Moon's and it is ~400x farther away "
                    "(1,391,400 km / 3,474.8 km = 400; 149.6 million km / 384,400 km = 389)",
                fc="Did you know the eclipse is a 400x coincidence? 👇"),

    "WL-M09": E("moxygen", "ocean-oxygen", "Where Does Every Second Breath Come From? 🌊",
                "Roughly half of the oxygen made on Earth comes from the ocean, produced by tiny drifting plankton "
                "(phytoplankton and other marine algae) -- so about every second breath you take comes from the sea.",
                "FROM THE OCEAN?!", 1, "half", ("EVERY 2ND BREATH", "COMES FROM THE OCEAN?!"), [
                    ("Every second breath you take comes from the ocean.", "pair",
                     dict(e1="🌊", l1="OCEAN", e2="🌳", l2="LAND", mid="=", at2="ocean", w="shocked")),
                    ("Tiny ocean plankton make about half of Earth's oxygen.", "bars",
                     dict(items=[("OCEAN", 50, "🦠"), ("LAND", 50, "🌳")], unit="%", vert=True,
                          ats=["plankton", "about"], st="1 IN 2 BREATHS", e="🌊")),
                ], tags="nature",
                src="NOAA National Ocean Service, 'How much oxygen comes from the ocean?': roughly half of Earth's "
                    "oxygen production comes from the ocean, mostly from phytoplankton",
                fc="Thank a plankton for your next breath 🌊 Did you know? 👇"),

    "WL-M10": E("mgreenland", "greenland-vs-africa", "Is Greenland Really as Big as Africa? 🗺️",
                "On the common Mercator world map, Greenland looks about as big as Africa. In reality Africa covers "
                "about 30.4 million km2 and Greenland about 2.2 million km2 -- Africa is roughly 14 times bigger.",
                "14x BIGGER?!", 1, "fourteen", ("GREENLAND = AFRICA?", "NOT EVEN CLOSE!"), [
                    ("On most maps, Greenland looks as big as Africa.", "pair",
                     dict(e1="🧊", l1="GREENLAND", e2="🌍", l2="AFRICA", mid="=", at2="Africa", w="shocked")),
                    ("Africa is actually fourteen times bigger.", "bars",
                     dict(items=[("AFRICA", 30, "🌍"), ("GREENLAND", 2, "🧊")], unit=" M SQ KM", vert=True,
                          ats=["Africa", "bigger"], st="14x BIGGER!", e="🌍")),
                ], tags="geography",
                src="Britannica: Africa ~30.4 million km2, Greenland ~2.17 million km2 (ratio ~14); the Mercator "
                    "projection stretches areas toward the poles",
                fc="Greenland or Africa: which looked bigger to you? 👇"),

    # --- January 2027 (each grepped against schedule_whatiflab.json Dec+Jan first: no hits) ---
    "WL-M11": E("molympus", "olympus-mons", "Which Mountain Makes Everest Look Small? 🌋",
                "Mars has the tallest volcano in the Solar System: Olympus Mons rises about 22 km above the Martian "
                "datum -- roughly two and a half times the height of Mount Everest (8.8 km).",
                "2.5x EVEREST?!", 1, "twenty", ("A VOLCANO", "2.5x EVEREST?!"), [
                    ("Mars has a volcano that dwarfs Mount Everest.", "pair",
                     dict(e1="🌋", l1="OLYMPUS MONS", e2="🏔️", l2="EVEREST", mid=">", at2="Everest", w="shocked")),
                    ("Olympus Mons rises about twenty-two kilometres. Everest, under nine.", "bars",
                     dict(items=[("OLYMPUS MONS", 22, "🌋"), ("EVEREST", 9, "🏔️")], unit=" KM", vert=True,
                          ats=["twenty", "Everest"], st="2.5x TALLER!", e="🌋")),
                ], tags="space",
                src="NASA: Olympus Mons ~21.9 km above the Mars datum (MOLA); Mount Everest 8,849 m",
                fc="A volcano 2.5x Everest -- did you know? 👇"),

    "WL-M12": E("muranus", "uranus-sideways", "Which Planet Rolls Around the Sun on Its Side? 🪐",
                "Uranus is tilted about 98 degrees, so it rolls around the Sun on its side. Earth is tilted only about 23 degrees.",
                "ON ITS SIDE?!", 1, "ninety", ("A PLANET", "ON ITS SIDE?!"), [
                    ("One planet spins tipped right over on its side.", "pair",
                     dict(e1="🪐", l1="URANUS", e2="🌍", l2="EARTH", mid=">", at2="side", w="shocked")),
                    ("Uranus is tilted ninety-eight degrees. Earth, just twenty-three.", "bars",
                     dict(items=[("URANUS", 98, "🪐"), ("EARTH", 23, "🌍")], unit="°", vert=True,
                          ats=["ninety", "Earth"], st="ROLLING SIDEWAYS", e="🪐")),
                ], tags="space",
                src="NASA planetary fact sheet: Uranus obliquity 97.77 deg; Earth 23.44 deg",
                fc="A planet that rolls -- wild, right? 👇"),

    "WL-M13": E("mspeed", "earth-faster-than-iss", "Are You Moving Faster Than the Space Station? 🌍",
                "Earth orbits the Sun at about 107,000 km/h (29.8 km/s), roughly four times the speed of the "
                "International Space Station around Earth (~27,600 km/h). You're riding along right now.",
                "4x THE ISS?!", 1, "four", ("YOU'RE FASTER", "THAN THE ISS?!"), [
                    ("Earth moves faster than the Space Station.", "pair",
                     dict(e1="🌍", l1="EARTH", e2="🛰️", l2="SPACE STATION", mid=">", at2="Station", w="shocked")),
                    ("About four times faster, carrying you around the Sun.", "bars",
                     dict(items=[("EARTH", 107, "🌍"), ("SPACE STATION", 28, "🛰️")], unit=",000 KM/H", vert=True,
                          ats=["four", "carrying"], st="4x FASTER!", e="🌍")),
                ], tags="space",
                src="NASA: Earth mean orbital speed 29.78 km/s (~107,000 km/h); ISS ~7.66 km/s (~27,600 km/h)",
                fc="You're faster than the ISS right now 🌍 Did you know? 👇"),

    "WL-M14": E("mbrain", "hungry-brain", "Why Is Your Brain So Hungry? 🧠",
                "Your brain is only about 2% of your body weight, yet it uses about 20% of your body's energy at rest.",
                "20% OF YOUR ENERGY?!", 1, "twenty", ("2% OF YOUR BODY", "20% OF YOUR ENERGY?!"), [
                    ("Your brain is a tiny part of your body.", "pair",
                     dict(e1="🧠", l1="BRAIN", e2="🧍", l2="BODY", mid="<", at2="body", w="shocked")),
                    ("Yet it burns about twenty percent of your energy.", "bars",
                     dict(items=[("OF YOUR ENERGY", 20, "🔥"), ("OF YOUR WEIGHT", 2, "⚖️")], unit="%", vert=True,
                          ats=["twenty", "energy"], st="10x ITS SHARE!", e="🧠")),
                ], tags="biology",
                src="Raichle & Gusnard, PNAS 99, 10237 (2002): the brain is ~2% of body mass and uses ~20% of resting energy",
                fc="Feed that brain 🧠 Did you know? 👇"),

    "WL-M15": E("mtree", "tree-vs-big-ben", "Is There a Tree Taller Than Big Ben? 🌲",
                "The tallest known living tree, a coast redwood named Hyperion in California, stands about 116 m -- "
                "taller than London's Elizabeth Tower (Big Ben), which is 96 m.",
                "TALLER THAN BIG BEN?!", 1, "hundred", ("A TREE TALLER", "THAN BIG BEN?!"), [
                    ("The tallest tree alive is taller than Big Ben.", "pair",
                     dict(e1="🌲", l1="TALLEST TREE", e2="🕰️", l2="BIG BEN", mid=">", at2="Ben", w="shocked")),
                    ("Hyperion, a California redwood, stands about a hundred sixteen metres.", "bars",
                     dict(items=[("HYPERION", 116, "🌲"), ("BIG BEN", 96, "🕰️")], unit=" M", vert=True,
                          ats=["Hyperion", "hundred"], st="A TREE WINS!", e="🌲")),
                ], tags="nature",
                src="Hyperion (coast redwood, Redwood National Park) ~116 m, tallest known living tree; Elizabeth Tower (Big Ben) 96 m (UK Parliament)",
                fc="A tree taller than Big Ben -- surprised? 👇"),

    "WL-M16": E("mfalcon", "falcon-vs-f1", "What's Faster Than a Formula One Car? 🦅",
                "In a hunting dive, the peregrine falcon has been measured at about 389 km/h -- faster than the "
                "top speed ever recorded in a Formula One race (about 372 km/h). It's the fastest animal on Earth.",
                "FASTER THAN F1?!", 1, "three", ("A BIRD FASTER", "THAN AN F1 CAR?!"), [
                    ("A diving falcon outruns a Formula One car.", "pair",
                     dict(e1="🦅", l1="PEREGRINE", e2="🏎️", l2="F1 CAR", mid=">", at2="car", w="shocked")),
                    ("In a dive, it can top three hundred eighty-nine.", "bars",
                     dict(items=[("FALCON DIVE", 389, "🦅"), ("F1 RECORD", 372, "🏎️")], unit=" KM/H", vert=True,
                          ats=["dive", "three"], st="FASTEST ANIMAL!", e="🦅")),
                ], tags="nature",
                src="Guinness World Records: peregrine falcon dive ~389 km/h (242 mph); F1 race speed record ~372.6 km/h (Monza 2005)",
                fc="Falcon or F1 car: which did you guess? 👇"),

    "WL-M17": E("mwaterball", "all-water-ball", "How Big Is All the Water on Earth? 💧",
                "If all of Earth's water -- oceans, ice, lakes, rivers, groundwater and the air -- were gathered "
                "into one ball, it would be only about 1,385 km across, far smaller than the Moon (3,474 km).",
                "SMALLER THAN THE MOON?!", 1, "fourteen", ("ALL EARTH'S WATER", "SMALLER THAN THE MOON?!"), [
                    ("All of Earth's water would make a ball smaller than the Moon.", "pair",
                     dict(e1="💧", l1="ALL WATER", e2="🌕", l2="MOON", mid="<", at2="Moon", w="shocked")),
                    ("About fourteen hundred kilometres wide. The Moon is thirty-five hundred.", "bars",
                     dict(items=[("WATER BALL", 1385, "💧"), ("MOON", 3474, "🌕")], unit=" KM", vert=True,
                          ats=["fourteen", "Moon"], st="TINY BLUE BALL", e="💧")),
                ], tags="earth",
                src="USGS Water Science School, 'How much water is there on Earth?': all water ~1,386 million km3, a sphere ~1,385 km across; Moon diameter 3,474 km",
                fc="All that ocean... in one small ball 💧 Did you know? 👇"),

    "WL-M18": E("msound", "sound-in-water", "Where Does Sound Travel 4x Faster? 🌊",
                "Sound travels about 1,480 m/s in water but only about 343 m/s in air -- more than four times faster, "
                "because water's molecules are packed far more tightly.",
                "4x FASTER?!", 1, "Fifteen", ("SOUND IS 4x FASTER", "UNDERWATER?!"), [
                    ("Sound moves four times faster underwater.", "pair",
                     dict(e1="🌊", l1="WATER", e2="💨", l2="AIR", mid=">", at2="underwater", w="shocked")),
                    ("Fifteen hundred a second in water. Just three forty in air.", "bars",
                     dict(items=[("WATER", 1480, "🌊"), ("AIR", 340, "💨")], unit=" M/S", vert=True,
                          ats=["Fifteen", "three"], st="4x FASTER!", e="🔊")),
                ], tags="physics",
                src="Speed of sound ~1,480 m/s in water vs ~343 m/s in air at 20 C (NOAA Ocean Exploration; standard physics tables)",
                fc="Sound loves water 🌊 Did you know? 👇"),

    "WL-M19": E("mjupiter", "jupiter-outweighs", "Which Planet Outweighs All the Others? 🪐",
                "Jupiter has about 318 times Earth's mass -- more than twice the mass of all the other planets "
                "combined (about 129 Earth masses).",
                "HEAVIER THAN ALL?!", 1, "twice", ("ONE PLANET", "OUTWEIGHS ALL THE REST?!"), [
                    ("Jupiter outweighs every other planet put together.", "pair",
                     dict(e1="🪐", l1="JUPITER", e2="🌍 🔴", l2="ALL THE REST", mid=">", at2="together", w="shocked")),
                    ("More than twice as heavy as all the others combined.", "bars",
                     dict(items=[("JUPITER", 318, "🪐"), ("ALL OTHERS", 129, "🌍")], unit=" EARTHS", vert=True,
                          ats=["More", "others"], st="2.5x THE REST", e="🪐")),
                ], tags="space",
                src="NASA planetary fact sheet: Jupiter 317.8 Earth masses; all other planets combined ~128.8",
                fc="Jupiter vs everyone -- did you know? 👇"),
}
for _k in [f"WL-M{i:02d}" for i in range(1, 20)]:   # Dec + Jan sets aired without the chip
    if _k in MICRO:
        MICRO[_k]["legacy_loop"] = True

# fixed off-slot episode numbers so these never touch the daily A/B schedule
NUM = {"WL-M01": 229, "WL-M02": 231, "WL-M03": 233, "WL-M04": 235,
       "WL-M05": 237, "WL-M06": 239, "WL-M07": 241,
       "WL-M08": 243, "WL-M09": 245, "WL-M10": 247,
       "WL-M11": 249, "WL-M12": 251, "WL-M13": 253, "WL-M14": 255, "WL-M15": 257, "WL-M16": 259, "WL-M17": 261, "WL-M18": 263, "WL-M19": 265}


_V4 = os.path.join(os.path.dirname(os.path.abspath(A.__file__)), "music_v4")
if not os.path.isdir(P.MUSIC) or not os.listdir(P.MUSIC):
    P.MUSIC = _V4                           # the CC BY tracks ship in pipeline/music_v4


def render(epid, out="/home/user/wl_micro"):
    sp = MICRO[epid]
    n = NUM[epid]
    item = dict(spec=sp, series="A", num=n, epid=epid, file=f"{epid}_{sp['slug']}.mp4",
                publishAt="", track=A.track_for(n))
    if not A.ready(item):
        sys.exit(f"narration not ready for {epid} (run vox_gen for {sp['id']}_*)")
    os.makedirs(out, exist_ok=True)
    ep = A.build(item)
    if sp.get("legacy_loop"):               # Dec/Jan set: no chip, tight loop
        ep.NUDGE = ""; ep.TAIL = 0.35
    else:                                   # Feb 2027 on (moaz, Dec 8): 1.5 s follow chip after the payoff
        ep.NUDGE = sp.get("nudge") or "New experiment every day"   # or a tease of the next micro
        ep.NUDGE_LEN, ep.NUDGE_GAP, ep.NUDGE_Y, ep.NUDGE_K = 1.5, 0.1, P.CAP_Y, 1.3
        ep.TAIL = 1.3
        ep.CLEAN_MIX = True                 # clean mix + audio_qa_micro gate (moaz, Dec 9)
    mp4 = os.path.join(out, item["file"])
    P.render(ep, mp4)
    cov = mp4.replace(".mp4", "_cover.jpg")
    P.cover(ep, 1.0, cov)
    C.apply(mp4, cov, fresh=True)
    print("OK", mp4)


if __name__ == "__main__":
    for e in sys.argv[1:]:
        render(e)
