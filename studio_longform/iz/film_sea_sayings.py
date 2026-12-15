# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Feb 24 2027) - "Were Sailors Really 'Three Sheets to the Wind'? Sea Sayings Put to the Test"
(1920x1080, 30 fps). Bruno has a sailor hat and big plans to be Captain Bruno; Kiki tests nine sayings from the sea
while he tries to learn the ropes. It ends with Bruno back on dry land, still swaying: saying number seven.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative; checked Dec 2026):
 1 "Three sheets to the wind" comes from sailing ships: a sheet is a rope that holds the corner of a sail, not the
   sail itself; with sheets let loose the sails flap and the ship staggers about; first in print in 1821 (Pierce
   Egan, Real Life in London) as "three sheets in the wind" (Phrase Finder; Merriam-Webster).          -> TRUE
 2 Ships' speed is measured in knots because sailors counted knots in a rope: the chip log, a weighted wooden board on
   a line knotted at regular spaces, was thrown over the stern and the knots running out were counted while a small
   sand glass ran (about 28-30 s); one knot = one nautical mile per hour = 1.852 km/h (NOAA).            -> TRUE
 3 "Pipe down" came from a ship's whistle: the boatswain's call ("pipe") gave orders by tune; "piping down the
   hammocks" ended the day (crew below, lights out, quiet); figurative "be quiet" from the late 1800s (Etymonline;
   Royal Navy / Royal Museums Greenwich).                                                                    -> TRUE
   (Dec 15: replaces "red sky at night", already tested in the Dec 23 weather film.)
 4 The sea is blue because it reflects the sky: reflection adds some blue at the surface, but water itself absorbs
   red light a little, so a deep body of water looks blue even under cloud; C. V. Raman studied this on a voyage in
   1921, work that led to the Raman effect and his 1930 Nobel Prize (NOAA Ocean Service; Nobel Prize).  -> MOSTLY MYTH
 5 Pirates made prisoners walk the plank: only a handful of reported cases, almost all from the late 1700s and 1800s,
   long after the famous pirates; storybooks and stage plays made it famous; pirates who killed captives usually just
   threw them overboard (Royal Museums Greenwich; National Maritime Museum Cornwall).                 -> MOSTLY MYTH
 6 Sailors wore gold earrings to pay for their own funeral: some sailors did wear earrings, but no record supports
   the funeral story; it is a later tale (Royal Museums Greenwich; Snopes).                                 -> MYTH
 7 You can get "sea legs": after time on a rocking boat the brain learns the motion; back on land many people feel the
   ground sway for hours ("land sickness", mal de debarquement; NIH / NORD).                               -> TRUE
 8 "By and large" is a sailing term: sailing "by" = close to the wind; "large" = with the wind from behind or the side;
   a ship that handled well by and large handled well on every course; recorded from the 1660s (Etymonline).
                                                                                                              -> TRUE
 9 "A square meal" comes from sailors' square plates: a popular ship-tour story with no evidence; "square" = fair,
   honest, proper since the 1500s ("square deal"); "square meal" appears in US restaurant adverts in the 1850s
   (Etymonline; Phrase Finder; Royal Museums Greenwich).                                                       -> MYTH
   (Dec 15: replaces "feeling blue", tested in the Mar 10 colour film.)
No voiced grunts or interjections: every line is a real sentence; splashes, flaps and bells are SFX.

  python film_sea_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, heart, win, food, RED

SLUG = "IdiomZoo_Sea_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: why do boxers throw in the towel?"
GOLD = (1.0, 0.82, 0.25)
SEA = (0.20, 0.50, 0.85)
SEA_D = (0.12, 0.32, 0.62)
SAIL = (0.98, 0.96, 0.90)
WOOD = (0.62, 0.42, 0.24)
ROPE = (0.86, 0.72, 0.48)
NAVY = (0.16, 0.24, 0.50)
BLUE = (0.35, 0.55, 0.90)
GREEN = (0.35, 0.72, 0.42)
SUNSET = (1.0, 0.45, 0.30)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you wearing a sailor hat?", "sly", pad=0.2),
        B("Because I'm Captain Bruno now! I'm going to sail the seven seas.", "excited", act="cap", pad=0.2),
        K("In what, exactly?", "happy", pad=0.1),
        B("In this boat. It's a little small, but so am I.", "excited", act="boat", pad=0.3),
        K("Well, every captain should know the sayings of the sea. Today we're putting nine of them to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="sheets", set="river", music="Life_of_Riley", n=1, chapter="1. Three sheets",
         saying="'THREE SHEETS TO THE WIND' COMES FROM SAILING SHIPS", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. Three sheets to the wind comes from sailing ships. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Sheets go on beds. A ship with bed sheets would be very cosy.", "happy", act="bedsheet", pad=0.2),
        K("On a ship, a sheet isn't a sail, and it isn't a bed sheet. It's a rope.", "wise",
          act="rope", chip="A SHEET = A ROPE"),
        K("Sheets hold the corners of the sails tight, so the wind pushes the ship where you want to go.", "wise",
          act="tight", chip="SHEETS HOLD THE SAILS"),
        K("Let three of them go loose, and the sails flap wildly, and the whole ship staggers all over the place.", "happy",
          act="loose", chip="LOOSE SHEETS: THE SHIP STAGGERS"),
        K("Sailors used it for someone who was wobbling about the same way. It was first printed in eighteen twenty one.",
          "wise", act="printed", chip="FIRST PRINTED: 1821"),
        B("I'm a bit wobbly too. This hat is heavy.", "happy", act="wobble", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So someone who is three sheets to the wind is very wobbly, usually from too much to drink.", "wise", act="idiom",
          idiom=("three sheets to the wind", "very wobbly, usually from too much to drink")),
        A("out", 0.9),
    ]),
    dict(key="knots", set="day", music="Monkeys_Spinning_Monkeys", n=2, chapter="2. Counting knots",
         saying="SHIP SPEED IS IN KNOTS BECAUSE SAILORS COUNTED KNOTS", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. A ship's speed is measured in knots, because sailors really counted knots in a rope. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I've tied six knots, and I'm not going anywhere.", "happy", act="tie", pad=0.2),
        K("Long ago, there were no speedometers on ships. So sailors threw a little wooden board off the back.", "wise",
          act="board", chip="A BOARD ON A ROPE"),
        K("The board stayed put in the water, and pulled out a long rope with knots tied at equal spaces.", "wise",
          act="unspool", chip="KNOTS AT EQUAL SPACES"),
        K("While a little sand timer ran, they counted how many knots slipped through their hands.", "happy",
          act="count", chip="COUNT THE KNOTS"),
        K("More knots meant more speed. Even today, one knot is just under two kilometres an hour.", "wise",
          act="unit", chip="1 KNOT = 1.852 KM/H"),
        B("So my six knots mean I'm already very fast.", "excited", act="tie2", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So doing something at a rate of knots means doing it very fast.", "wise", act="idiom",
          idiom=("at a rate of knots", "very fast")),
        A("out", 0.9),
    ]),
    dict(key="redsky", set="dusk", music="Fluffing_a_Duck", n=3, chapter="3. Pipe down",
         saying="'PIPE DOWN' CAME FROM A SHIP'S WHISTLE", verdict="TRUE", board="'Pipe down' came from a ship's whistle", beats=[
        A("in", 0.8),
        K("Saying number three. When someone tells you to pipe down, that comes from a whistle on old sailing ships. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Pipe down is what you say when I sing in the bath.", "happy", act="blush", pad=0.2),
        K("On big sailing ships, orders were given with a special whistle called a bosun's call. Sailors called it a pipe.", "wise",
          act="westeast", chip="THE BOSUN'S PIPE"),
        K("Different tunes meant different orders. One meant all hands on deck. Another meant time to eat.", "happy",
          act="evening", chip="EVERY TUNE = AN ORDER"),
        K("And at the end of the day, the bosun piped down: the signal for the crew to go below, climb into their hammocks, and be quiet.",
          "wise", act="morning", chip="PIPED DOWN: LIGHTS OUT"),
        K("On land, pipe down soon came to mean be quiet. Navies still use the bosun's call today.", "sly",
          chip="NOW: BE QUIET"),
        B("Then I'll be very quiet. Starting tomorrow.", "happy", act="shades", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So if someone tells you to pipe down, they want you to be quieter.", "wise", act="idiom",
          idiom=("pipe down", "be quieter")),
        A("out", 0.9),
    ]),
    dict(key="blue", set="river", music="Sneaky_Snitch", n=4, chapter="4. The deep blue sea",
         saying="THE SEA IS BLUE BECAUSE IT REFLECTS THE SKY", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. The sea is blue because it reflects the sky. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Look, I'll scoop some up. Wait. This water isn't blue at all.", "shock", act="bucket", pad=0.2),
        K("Good test, Bruno! A little water looks clear. But a lot of water looks blue, even on a cloudy day.", "wise",
          act="deep", chip="DEEP WATER LOOKS BLUE"),
        K("Sunlight is a mix of all the colours. Water soaks up a tiny bit of the red light, again and again as it goes deeper.",
          "wise", act="absorb", chip="WATER SOAKS UP RED"),
        K("So the light that bounces back out of deep water is missing its red. What's left looks blue.", "happy",
          act="left", chip="WHAT'S LEFT: BLUE"),
        K("A scientist called Raman worked this out on a ship in nineteen twenty one. Later he won a Nobel Prize.", "wise",
          act="raman", chip="RAMAN, 1921"),
        K("The sky does add a bit of blue on top, by reflection. So the saying isn't totally wrong.", "sly",
          chip="REFLECTION ADDS A LITTLE"),
        B("I need a much bigger bucket.", "happy", act="bigbucket", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if you're between the devil and the deep blue sea, you have two bad choices.", "wise", act="idiom",
          idiom=("between the devil and the deep blue sea", "stuck between two bad choices")),
        A("out", 0.9),
    ]),
    dict(key="plank", set="forest", music="Quirky_Dog", n=5, chapter="5. Walk the plank",
         saying="PIRATES MADE PRISONERS WALK THE PLANK", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number five. Pirates made their prisoners walk the plank. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I've seen it in every pirate story. Look, I'm walking the plank!", "excited", act="walk", pad=0.2),
        K("It's in lots of stories. But in real history, there are only a handful of reports, anywhere.", "wise",
          act="records", chip="ONLY A HANDFUL OF REPORTS"),
        K("And most of those come from long after the famous pirates had gone.", "wise",
          act="when", chip="MOSTLY LATER"),
        K("Storybooks and stage plays made the plank famous. Real pirates were much less fussy about it.", "sly",
          act="books", chip="STORYBOOKS MADE IT FAMOUS"),
        B("So I can get off the plank now?", "happy", act="hop", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So if someone has to walk the plank, they're forced to leave their job or their team.", "wise", act="idiom",
          idiom=("walk the plank", "be forced to leave a job or a team")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="earring", set="room", music="Investigations", n=6, chapter="6. Gold earrings",
         saying="SAILORS WORE GOLD EARRINGS TO PAY FOR THEIR FUNERAL", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Sailors wore gold earrings, to pay for their own funeral. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I've got one too. It's a clip on, from a cracker.", "excited", act="earring", pad=0.2),
        K("Some sailors really did wear earrings. That part is true.", "wise", act="some", chip="SOME SAILORS: YES"),
        K("But nobody has found a single old record of an earring paying for a sailor's funeral.", "wise",
          act="norecord", chip="NO RECORD AT ALL"),
        K("The funeral reason seems to be a story added much later, because it sounds so good.", "sly",
          act="later", chip="A STORY ADDED LATER"),
        K("Another tale says earrings helped sailors see better. That one's a myth too.", "happy",
          chip="SEE BETTER? ALSO A MYTH"),
        B("So my earring is just for style.", "happy", act="pose", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So someone who learns the ropes learns how a new job works, just like a new sailor did.", "wise",
          act="idiom", idiom=("learn the ropes", "learn how a new job works")),
        A("out", 0.9),
    ]),
    dict(key="legs", set="meadow", music="Wallpaper", n=7, chapter="7. Sea legs",
         saying="YOU CAN GET 'SEA LEGS'", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. After a long time at sea, you get sea legs, and they keep rocking on land. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! My legs are dog legs. Four of them. Very steady.", "happy", pad=0.2),
        K("On a rocking boat, your brain learns the motion, and starts moving your body to match it.", "wise",
          act="learn", chip="YOUR BRAIN LEARNS THE ROCKING"),
        K("That's getting your sea legs. After a few days, you stop stumbling about on deck.", "happy",
          chip="NO MORE STUMBLING"),
        K("But back on dry land, your brain keeps rocking for a while. Lots of people feel the ground sway for hours.", "wise",
          act="land", chip="ON LAND: STILL SWAYING"),
        K("It even has a name: land sickness. For most people it wears off in a day or so.", "wise",
          chip="LAND SICKNESS"),
        K("Astronauts get the same thing. After months in space, walking on Earth feels wobbly for days.", "happy",
          chip="ASTRONAUTS GET IT TOO"),
        B("Kiki, I think the meadow is moving.", "shock", act="sway", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when you find your sea legs, you get used to something new.", "wise", act="idiom",
          idiom=("find your sea legs", "get used to something new")),
        A("out", 0.9),
    ]),
    dict(key="large", set="tundra", music="Life_of_Riley", n=8, chapter="8. By and large",
         saying="'BY AND LARGE' IS A SAILING TERM", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number eight. By and large is a sailing term. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! By and large means bye, and then something large. Like a big goodbye.", "happy", act="wave", pad=0.2),
        K("A sailing ship can't sail straight into the wind. The closest it can get is called sailing by the wind.", "wise",
          act="by", chip="BY: CLOSE TO THE WIND"),
        K("And when the wind comes from behind or from the side, sailors called that sailing large.", "wise",
          act="large", chip="LARGE: WIND BEHIND"),
        K("A good ship sailed well by and large. In other words, whichever way the wind blew.", "happy",
          act="both", chip="GOOD EVERY WAY"),
        K("Sailors were saying it more than three hundred and fifty years ago, in the sixteen sixties.", "wise",
          chip="1660s"),
        K("And going too close to the wind could stop a ship dead. That's why sailing too close to the wind still means taking a big risk.", "sly",
          chip="TOO CLOSE TO THE WIND = RISKY"),
        B("By and large, I'm a good sailor too.", "excited", act="salute", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So by and large means on the whole, or mostly.", "wise", act="idiom",
          idiom=("by and large", "on the whole, mostly")),
        A("out", 0.9),
    ]),
    dict(key="feelblue", set="kitchen", music="Carefree", n=9, chapter="9. A square meal",
         saying="'A SQUARE MEAL' COMES FROM SAILORS' SQUARE PLATES", verdict="MYTH", board="'A square meal' comes from square plates", beats=[
        A("in", 0.8),
        K("And saying number nine. A square meal comes from sailors, who ate their dinner off square wooden plates. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Square plates are better. The peas can't roll off the corners.", "happy", act="flag", pad=0.2),
        K("You'll hear this story on lots of ship tours. Some sailors did eat from wooden boards. But nobody has found any link to the saying.",
          "wise", act="noflag", chip="SQUARE PLATES: NO LINK"),
        K("For hundreds of years, square has also meant fair and proper, like a square deal.", "wise",
          act="poem", chip="SQUARE = FAIR AND PROPER"),
        K("A square meal turns up in the eighteen fifties, in American restaurant adverts promising a proper, filling dinner.",
          "happy", chip="1850s: RESTAURANT ADS"),
        K("Real sailors' dinners weren't very square anyway. Mostly hard ship's biscuits and salted meat, kept in barrels for months.",
          "sly", chip="SHIP'S BISCUITS + SALT MEAT"),
        B("A proper, filling dinner. That's my favourite shape.", "happy", act="cheer", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So a square meal is a proper, filling meal.", "wise", act="idiom",
          idiom=("a square meal", "a proper, filling meal")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's five true, two mostly myths, and two myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got one of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I've decided. I'll be a captain on dry land. It's much less wet.", "happy", act="dry"),
        K("Good plan, Captain. Although you're still swaying.", "happy", pad=0.1),
        B("Those are my sea legs. They'll wear off by Wednesday.", "happy", act="sway2", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "cap": [("boing", 0.1, 0.5)], "boat": [("plop", 0.3, None)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "bedsheet": [("swish", 0.2, None)], "rope": [("swish", 0.3, None)], "loose": [("flap", 0.2, 1.2)],
    "wobble": [("boing", 0.2, 0.5)], "tie": [("tick2", 0.2 + 0.3 * i, None) for i in range(4)],
    "board": [("plop", 0.6, None)], "unspool": [("swish", 0.2, None)], "count": [("tick2", 0.3 + 0.5 * i, None) for i in range(5)],
    "tie2": [("sparkle", 0.2, 0.5)], "blush": [("boing", 0.2, 0.4)], "shades": [("sparkle", 0.2, 0.6)],
    "bucket": [("waves", 0.1, 0.8)], "raman": [("ding", 0.4, None)], "bigbucket": [("plop", 0.3, None)],
    "walk": [("tick2", 0.2 + 0.35 * i, None) for i in range(4)], "hop": [("boing", 0.2, 0.5)],
    "earring": [("sparkle", 0.3, 0.5)], "norecord": [("dundun", 0.0, None)], "pose": [("sparkle", 0.2, 0.5)],
    "sway": [("waves", 0.0, 1.4)], "wave": [("swish", 0.2, None)], "by": [("flap", 0.2, 0.8)], "salute": [("ding", 0.3, None)],
    "flag": [("boing", 0.2, 0.4)], "cheer": [("sparkle", 0.2, 0.6)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "dry": [("sparkle", 0.3, 0.6)],
    "sway2": [("waves", 0.0, 1.2)], "end": [("ding", 0.2, None)],
}


def sfx(kind, dur=None):
    SR = E.SR
    if kind in ("waves", "flap"):                  # filtered noise: a soft sea wash, or a sail flapping
        from scipy.signal import butter, lfilter
        d = dur or (1.2 if kind == "waves" else 0.9); n = int(SR * d); t = np.arange(n) / SR
        rng = np.random.default_rng(7 if kind == "waves" else 11); x = rng.standard_normal(n)
        if kind == "waves":
            b, a = butter(2, [200 / (SR / 2), 1800 / (SR / 2)], btype="band"); x = lfilter(b, a, x)
            env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
        else:
            b, a = butter(2, [300 / (SR / 2), 3000 / (SR / 2)], btype="band"); x = lfilter(b, a, x)
            env = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 7 * t))) * np.exp(-t * 1.5)
        x = x / (np.abs(x).max() + 1e-9) * env
        return (x * 0.18).astype(np.float32)
    return BS.sfx(kind, dur)


# ================================================================== props (world space unless noted)
def sailor_hat(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 80, 26); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(-60, -4); c.curve_to(-60, -70, 60, -70, 60, -4); c.close_path()
    c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.rectangle(-58, -24, 116, 14); c.set_source_rgba(*NAVY, a); c.fill()
    c.restore()

def toy_boat(c, x, y, s=1.0, a=1.0, flap=0.0, loose=0, T=0.0, col=(0.90, 0.35, 0.30)):
    """A little sailing boat; loose = how many sheets are let go (the sail flaps)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-130, -40); c.line_to(130, -40); c.line_to(95, 10); c.line_to(-95, 10); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.move_to(0, -40); c.line_to(0, -300); c.set_source_rgba(*WOOD, a); c.set_line_width(8); c.stroke()
    wob = (12 * math.sin(T * 9) * min(loose, 3) / 3.0) + flap
    c.move_to(6, -290); c.curve_to(90 + wob, -230, 120 + wob, -140, 110 + wob * 1.4, -60); c.line_to(6, -60); c.close_path()
    c.set_source_rgba(*SAIL, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.move_to(-6, -260); c.curve_to(-70 - wob, -200, -90 - wob, -130, -80 - wob, -70); c.line_to(-6, -70); c.close_path()
    c.set_source_rgba(*SAIL, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    # the sheets: ropes from sail corners to the deck
    pts = [((110 + wob * 1.4, -60), (90, -40)), ((-80 - wob, -70), (-90, -40)), ((6, -60), (40, -40))]
    for i, (p0, p1) in enumerate(pts):
        c.move_to(*p0)
        if i < loose:                              # slack, waving rope
            c.curve_to(p0[0] + 30 * math.sin(T * 7 + i), p0[1] + 30, p1[0] - 30, p1[1] - 20 + 15 * math.cos(T * 6 + i), *p1)
        else:
            c.line_to(*p1)
        c.set_source_rgba(*ROPE, a); c.set_line_width(4); c.stroke()
    c.restore()

def rope_coil(c, x, y, s=1.0, a=1.0, knots=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(4):
        ell(c, 0, -8 * k, 60 - 4 * k, 20); c.set_source_rgba(*ROPE, a); c.set_line_width(9); c.stroke()
    c.move_to(55, 0); c.curve_to(90, 10, 110, -40, 150, -20); c.set_source_rgba(*ROPE, a); c.set_line_width(9); c.stroke()
    for k in range(knots):
        c.arc(70 + 18 * k, -6 - 4 * k, 8, 0, 2 * math.pi); c.set_source_rgba(*(v * 0.75 for v in ROPE), a); c.fill()
    c.restore()

def sand_timer(c, x, y, s=1.0, a=1.0, q=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-40, -80, 80, 10); c.rectangle(-40, 70, 80, 10); c.set_source_rgba(*WOOD, a); c.fill()
    c.move_to(-30, -70); c.line_to(30, -70); c.line_to(4, 0); c.line_to(30, 70); c.line_to(-30, 70); c.line_to(-4, 0); c.close_path()
    c.set_source_rgba(0.85, 0.93, 1.0, 0.7 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    top = 60 * (1 - q); bot = 60 * q
    c.move_to(-30 * top / 70, -top + 0); c.line_to(30 * top / 70, -top); c.line_to(0, -2); c.close_path()
    c.set_source_rgba(0.95, 0.80, 0.45, a); c.fill()
    c.move_to(-30, 70); c.line_to(30, 70); c.line_to(30 - 26 * bot / 60, 70 - bot); c.line_to(-30 + 26 * bot / 60, 70 - bot); c.close_path()
    c.set_source_rgba(0.95, 0.80, 0.45, a); c.fill()
    c.restore()

def bucket(c, x, y, s=1.0, a=1.0, water=(0.85, 0.93, 1.0)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -80); c.line_to(60, -80); c.line_to(45, 40); c.line_to(-45, 40); c.close_path()
    c.set_source_rgba(0.75, 0.78, 0.84, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    ell(c, 0, -80, 60, 14); c.set_source_rgba(*water, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.arc(0, -80, 64, math.pi * 1.05, math.pi * 1.95); c.set_line_width(4); c.stroke()
    c.restore()

def plank(c, x, y, w=420, a=1.0, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    rrect(c, 0, -14, w, 28, 6); c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k in range(1, 4):
        c.move_to(w * k / 4, -14); c.line_to(w * k / 4, 14); c.set_line_width(2); c.stroke()
    c.restore()

def earring(c, x, y, r=16, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.set_line_width(6); c.stroke()

def flag(c, x, y, s=1.0, a=1.0, col=BLUE, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, -260); c.set_source_rgba(*WOOD, a); c.set_line_width(8); c.stroke()
    c.move_to(0, -255)
    for k in range(9):
        xx = 20 * k; c.line_to(xx, -255 + 8 * math.sin(T * 6 + k * 0.8))
    for k in range(8, -1, -1):
        xx = 20 * k; c.line_to(xx, -165 + 8 * math.sin(T * 6 + k * 0.8))
    c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()

def sunglasses(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        rrect(c, sx * 40 - 30, -18, 60, 36, 12); c.set_source_rgba(0.1, 0.1, 0.12, a); c.fill()
    c.move_to(-10, -6); c.line_to(10, -6); c.set_source_rgba(0.1, 0.1, 0.12, a); c.set_line_width(5); c.stroke()
    c.restore()

def waves_row(c, x0, x1, y, T, a=1.0, col=SEA, amp=10, depth=400):
    c.move_to(x0, y)
    for k in range(int((x1 - x0) / 20) + 1):
        xx = x0 + 20 * k; c.line_to(xx, y + amp * math.sin(T * 3 + xx * 0.03))
    c.line_to(x1, y + depth); c.line_to(x0, y + depth); c.close_path(); c.set_source_rgba(*col, a); c.fill()

def during(s, act):
    b = B_(s, act)
    return b["t0"] <= s.t < b["t1"]

def hat_on(c, s, bob, x=BX):
    sailor_hat(c, x + 6, GY - 340 + bob, 0.62)

def sway_x(s, act, amp=26, spd=3.0):
    b = B_(s, act)
    if s.t < b["t0"]: return 0.0
    k = ease(prog(s.t, b["t0"], b["t0"] + 0.4))
    return amp * k * math.sin((s.t - b["t0"]) * spd * 2)

# ---------- intro (day)
def w_intro(c, s):
    t = s.t; bt = B_(s, "boat")
    zoom = 1.0 + 0.08 * ease(prog(t, bt["t0"], bt["t0"] + 0.3)) * (1 - ease(prog(t, bt["t1"], bt["t1"] + 0.6)))
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    cp, bt = B_(s, "cap"), B_(s, "boat")
    bob = dog_bob(s, mouth(s, "bruno"))
    if t >= bt["t0"]:
        toy_boat(c, BX + 260, GY, 0.55 * back(prog(t, bt["t0"], bt["t0"] + 0.5)), T=T)
    bruno(c, s, BX, look=(-1, 0), pose="present" if cp["t0"] <= t < bt["t0"] else None)
    if t >= cp["t0"]:
        sailor_hat(c, BX + 6, GY - 340 + bob - 200 * (1 - ease(prog(t, cp["t0"], cp["t0"] + 0.4))), 0.62)
    kiki(c, s, KX, look=(1, 0))

def montage_sea(c, who, T):
    if who == "sheets":
        toy_boat(c, W / 2, 900, 1.5, loose=3, T=T)
    elif who == "knots":
        rope_coil(c, W / 2 - 140, 760, 2.0, knots=6); sand_timer(c, W / 2 + 260, 640, 1.6, q=(T * 0.3) % 1)
    elif who == "red":
        bosun_pipe(c, W / 2, 700, 3.2)
    elif who == "blue":
        bucket(c, W / 2, 760, 2.2)
    elif who == "plank":
        plank(c, W / 2 - 300, 700, 600, tilt=0.04 * math.sin(T * 3))
        waves_row(c, 0, W, 860, T, col=SEA, amp=12)
    else:
        IZ.dog(c, W / 2 + 40 * math.sin(T * 4), 940, s=1.15, t=T, mood="shock", look=(0, -0.2), pose="both_up")

# ---------- 1 three sheets (river)
def w_sheets(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_sheets(c, s)

def _w_sheets(c, s):
    t = s.t; T = s.T
    bs, wb = B_(s, "bedsheet"), B_(s, "wobble")
    bob = dog_bob(s, mouth(s, "bruno"))
    dx = sway_x(s, "wobble", 30) if t < wb["t1"] + 1.0 else 0
    bruno(c, s, BX + dx, look=(-1, 0), pose="present" if bs["t0"] <= t < bs["t1"] + 0.6 else None)
    if bs["t0"] <= t < bs["t1"] + 0.6:                     # a bed sheet as a sail
        q = back(prog(t, bs["t0"], bs["t0"] + 0.5))
        c.save(); c.translate(BX + 140, GY - 300 + bob); c.scale(q, q)
        rrect(c, -10, -90, 150, 120, 12); c.set_source_rgba(0.80, 0.88, 1.0, 1); c.fill_preserve()
        c.set_source_rgba(*INK, 1); c.set_line_width(4); c.stroke()
        for k in range(3):
            c.arc(30 + 45 * k, -30, 9, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.6, 0.7, 1); c.fill()
        c.restore()
    hat_on(c, s, bob, BX + dx)
    kiki(c, s, KX, look=(1, 0))

def sheets_overlay(c, s):
    t = s.t; T = s.T
    rp, tg, lo, pr = B_(s, "rope"), B_(s, "tight"), B_(s, "loose"), B_(s, "printed")
    if not (rp["t0"] <= t < pr["t1"] + 0.3): return
    a = win(s, "rope", "printed")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHAT A 'SHEET' REALLY IS")
    nloose = 0 if t < lo["t0"] else min(3, 1 + int((t - lo["t0"]) / 0.5))
    toy_boat(c, x0 + 230, y0 + 400, 1.0, a=a, loose=nloose, T=T)
    if t < lo["t0"]:
        q = ease(prog(t, rp["t0"] + 0.3, rp["t0"] + 0.9))
        arrow(c, x0 + 480, y0 + 230, x0 + 345, y0 + 330, a=a * q, col=RED, lw=6)
        label(c, "THIS ROPE", x0 + 520, y0 + 200, 40, a=a * q, col=RED)
        label(c, "= A SHEET", x0 + 520, y0 + 248, 40, a=a * q, col=RED)
    else:
        q = ease(prog(t, lo["t0"] + 0.2, lo["t0"] + 0.8))
        label(c, "%d LOOSE" % nloose, x0 + 520, y0 + 200, 48, a=a * q, col=RED)
        label(c, "SAILS FLAP", x0 + 520, y0 + 250, 34, a=a * q)
    if t >= pr["t0"]:
        q = ease(prog(t, pr["t0"] + 0.2, pr["t0"] + 0.7))
        rrect(c, x0 + 400, y0 + 320, 230, 80, 14); c.set_source_rgba(1, 1, 1, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        label(c, "PRINTED 1821", x0 + 515, y0 + 373, 34, a=a * q)

# ---------- 2 knots (day)
def w_knots(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_knots(c, s)

def _w_knots(c, s):
    t = s.t; T = s.T
    ti, t2 = B_(s, "tie"), B_(s, "tie2")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= ti["t0"] else None)
    if t >= ti["t0"]:
        n = min(6, int((t - ti["t0"]) / 0.3) + 1)
        rope_coil(c, BX + 120, GY - 210 + bob, 0.55, knots=n)
    if t >= t2["t0"]:
        stars_ring(c, BX, GY - 420 + bob, T, a=1 - ease(prog(t, t2["t1"] + 0.4, t2["t1"] + 1.0)))
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def knots_overlay(c, s):
    t = s.t; T = s.T
    bd, un, ct, un2 = B_(s, "board"), B_(s, "unspool"), B_(s, "count"), B_(s, "unit")
    if not (bd["t0"] <= t < un2["t1"] + 0.3): return
    a = win(s, "board", "unit")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE CHIP LOG")
    wy = y0 + 300
    c.save(); rrect(c, x0, y0, w, h, 30); c.clip()
    waves_row(c, x0, x0 + w, wy, T, a=a * 0.9, col=SEA, amp=6, depth=h - 300)
    # the ship's stern on the left; the board in the water on the right; the line between them with knots
    c.move_to(x0 + 30, wy - 120); c.line_to(x0 + 150, wy - 120); c.line_to(x0 + 130, wy); c.line_to(x0 + 30, wy); c.close_path()
    c.set_source_rgba(*WOOD, a); c.fill()
    q = ease(prog(t, un["t0"], un["t0"] + 3.0)) if t >= un["t0"] else 0.0
    bx = lerp(x0 + 170, x0 + 600, q if t >= un["t0"] else 0.0)
    c.move_to(x0 + 150, wy - 110); c.line_to(bx, wy - 6); c.set_source_rgba(*ROPE, a); c.set_line_width(5); c.stroke()
    nk = int(6 * q)
    for k in range(nk):
        f = (k + 1) / 7.0
        c.arc(lerp(x0 + 150, bx, f), lerp(wy - 110, wy - 6, f), 9, 0, 2 * math.pi); c.set_source_rgba(*(v * 0.7 for v in ROPE), a); c.fill()
    c.move_to(bx - 26, wy - 10); c.line_to(bx + 26, wy - 10); c.line_to(bx, wy + 30); c.close_path()
    c.set_source_rgba(*WOOD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()
    if t >= ct["t0"]:
        qq = clamp((t - ct["t0"]) / 3.0)
        sand_timer(c, x0 + 110, y0 + 150, 0.8, a=a, q=qq)
        label(c, "KNOTS: %d" % min(6, int(qq * 6.99)), x0 + 420, y0 + 150, 56, a=a, col=RED)
    if t >= un2["t0"]:
        q2 = ease(prog(t, un2["t0"] + 0.2, un2["t0"] + 0.8))
        label(c, "1 KNOT = 1.852 KM/H", x0 + w / 2, y0 + 395, 40, a=a * q2, col=(1, 1, 1))

# ---------- 3 red sky (dusk)
def w_redsky(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_redsky(c, s)

def bosun_pipe(c, x, y, s=1.0, a=1.0):
    """A boatswain's call: a thin curved tube with a ball (the 'buoy') at one end."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_cap(1)
    c.move_to(-90, -10); c.curve_to(-30, -40, 40, -40, 80, 0)
    c.set_source_rgba(*INK, a); c.set_line_width(20); c.stroke_preserve()
    c.set_source_rgba(0.80, 0.66, 0.30, a); c.set_line_width(12); c.stroke()
    c.move_to(-40, -30); c.line_to(-40, 40); c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    c.arc(90, 8, 26, 0, 2 * math.pi); c.set_source_rgba(0.80, 0.66, 0.30, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()

def _note(c, x, y, a=1.0):
    c.arc(x, y, 12, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.move_to(x + 11, y); c.line_to(x + 11, y - 46); c.line_to(x + 30, y - 34); c.set_line_width(5); c.stroke()

def _w_redsky(c, s):
    t = s.t; T = s.T
    bl = B_(s, "blush")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0))
    if bl["t0"] <= t < bl["t1"] + 0.5:
        for k in range(3):
            _note(c, BX + 90 + 50 * k, GY - 360 + bob - 20 * math.sin(T * 5 + k), a=0.8)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def redsky_overlay(c, s):
    t = s.t; T = s.T
    we, ev, mo = B_(s, "westeast"), B_(s, "evening"), B_(s, "morning")
    if not (we["t0"] <= t < mo["t1"] + 2.0): return
    a = win(s, "westeast", "morning", e1=2.0)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE BOSUN'S CALL")
    if t < mo["t0"]:
        q = ease(prog(t, we["t0"] + 0.2, we["t0"] + 0.8))
        bosun_pipe(c, x0 + 190, y0 + 260, 1.4, a=a * q)
        if t >= ev["t0"]:
            q2 = ease(prog(t, ev["t0"] + 0.2, ev["t0"] + 0.8))
            for k, txt in enumerate(("ALL HANDS ON DECK", "TIME TO EAT", "LIGHTS OUT")):
                _note(c, x0 + 380, y0 + 150 + 90 * k, a=a * q2)
                label(c, txt, x0 + 530, y0 + 140 + 90 * k, 26, a=a * q2)
        else:
            label(c, "A 'PIPE'", x0 + 500, y0 + 250, 44, a=a * q)
    else:
        q = ease(prog(t, mo["t0"] + 0.2, mo["t0"] + 0.8))
        for k in range(3):                                 # hammocks below deck
            hx = x0 + 130 + 200 * k; hy = y0 + 230
            c.move_to(hx - 80, hy - 40); c.curve_to(hx - 40, hy + 30, hx + 40, hy + 30, hx + 80, hy - 40)
            c.set_source_rgba(0.85, 0.80, 0.68, a * q); c.set_line_width(16); c.stroke()
        c.set_source_rgba(0.10, 0.12, 0.25, 0.45 * a * ease(prog(t, mo["t0"] + 1.0, mo["t0"] + 2.0)))
        rrect(c, x0 + 20, y0 + 60, w - 40, h - 80, 20); c.fill()
        label(c, "PIPED DOWN", x0 + w / 2, y0 + 360, 52, a=a * q, col=RED)
        label(c, "go below, be quiet", x0 + w / 2, y0 + 405, 28, a=a * q)

# ---------- 4 the deep blue sea (river)
def w_blue(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_blue(c, s)

def _w_blue(c, s):
    t = s.t; T = s.T
    bk, bb = B_(s, "bucket"), B_(s, "bigbucket")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= bk["t0"] else None)
    if t >= bk["t0"]:
        sc_ = 0.55 if t < bb["t0"] else lerp(0.55, 1.3, back(prog(t, bb["t0"], bb["t0"] + 0.6)))
        bucket(c, BX + 140 + (120 * (sc_ - 0.55) if t >= bb["t0"] else 0), GY - 200 + bob + (150 * (sc_ - 0.55) if t >= bb["t0"] else 0), sc_)
        if bk["t0"] <= t < bk["t0"] + 0.8: burst(c, BX + 140, GY - 250, t, bk["t0"], bk["t0"] + 0.3, 5, col=(0.70, 0.85, 1.0))
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def blue_overlay(c, s):
    t = s.t
    dp, ab, lf, rm = B_(s, "deep"), B_(s, "absorb"), B_(s, "left"), B_(s, "raman")
    if not (dp["t0"] <= t < rm["t1"] + 0.3): return
    a = win(s, "deep", "raman")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHY DEEP WATER LOOKS BLUE")
    cols = [(0.95, 0.25, 0.25), (1.0, 0.60, 0.20), (1.0, 0.90, 0.25), (0.35, 0.80, 0.40), (0.30, 0.55, 0.95), (0.55, 0.40, 0.90)]
    depth = ease(prog(t, ab["t0"] + 0.2, ab["t0"] + 3.0)) if t >= ab["t0"] else 0.0
    loss = [0.95, 0.55, 0.25, 0.08, 0.02, 0.05]        # qualitative: red goes first
    # water column
    g = cairo.LinearGradient(0, y0 + 90, 0, y0 + 380)
    g.add_color_stop_rgba(0, 0.70, 0.88, 1.0, a); g.add_color_stop_rgba(1, *SEA_D, a)
    rrect(c, x0 + 60, y0 + 90, 200, 300, 14); c.set_source(g); c.fill()
    label(c, "DEEPER", x0 + 160, y0 + 420, 28, a=a, col=NAVY)
    arrow(c, x0 + 290, y0 + 110, x0 + 290, y0 + 380, a=a, col=NAVY, lw=5)
    label(c, "LIGHT THAT GETS BACK OUT", x0 + 480, y0 + 100, 26, a=a)
    for i, col in enumerate(cols):
        v = 1.0 - loss[i] * depth
        bh = 220 * v
        x = x0 + 360 + 46 * i
        rrect(c, x, y0 + 360 - bh, 36, max(bh, 6), 8); c.set_source_rgba(*col, a); c.fill()
    if t >= rm["t0"]:
        q = ease(prog(t, rm["t0"] + 0.2, rm["t0"] + 0.7))
        rrect(c, x0 + 330, y0 + 380, 300, 50, 12); c.set_source_rgba(1, 1, 1, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(3); c.stroke()
        label(c, "C. V. RAMAN, 1921", x0 + 480, y0 + 417, 30, a=a * q, col=RED)

# ---------- 5 walk the plank (forest)
def w_plank(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_plank(c, s)

def _w_plank(c, s):
    t = s.t; T = s.T
    wk, hp = B_(s, "walk"), B_(s, "hop")
    bob = dog_bob(s, mouth(s, "bruno"))
    on = wk["t0"] <= t < hp["t0"] + 0.6
    if t >= wk["t0"]:
        plank(c, BX - 120, GY - 60, 260, a=1.0 * (1 - ease(prog(t, hp["t0"] + 0.6, hp["t0"] + 1.0))))
        c.rectangle(BX - 100, GY - 46, 30, 46); c.set_source_rgba(*WOOD, 1); c.fill()
    step = 0.0
    if on:
        step = 15 * ease(prog(t, wk["t0"] + 0.2, wk["t0"] + 1.6)) * (1 - ease(prog(t, hp["t0"], hp["t0"] + 0.5)))
    jump = -60 * math.sin(math.pi * prog(t, hp["t0"], hp["t0"] + 0.5)) if hp["t0"] <= t < hp["t0"] + 0.5 else 0
    wob = 0.07 * math.sin(T * 4.0) if on and t < hp["t0"] else 0.0
    bruno(c, s, BX + step, y=GY - (60 if on and t < hp["t0"] + 0.3 else 0), look=(-1, 0), jump=jump, rot=wob)
    hat_on(c, s, bob, BX + step)
    kiki(c, s, KX, look=(1, 0))

def plank_overlay(c, s):
    t = s.t
    rc, wh, bk = B_(s, "records"), B_(s, "when"), B_(s, "books")
    if not (rc["t0"] <= t < bk["t1"] + 0.3): return
    a = win(s, "records", "books")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW OFTEN DID IT HAPPEN?")
    ly = y0 + 200
    c.move_to(x0 + 60, ly); c.line_to(x0 + w - 60, ly); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    pts = [("1700", 0.0), ("1800", 0.5), ("1900", 1.0)]
    for lab, f in pts:
        x = x0 + 80 + (w - 160) * f
        c.move_to(x, ly - 12); c.line_to(x, ly + 12); c.stroke()
        label(c, lab, x, ly + 50, 30, a=a, col=(0.35, 0.35, 0.40))
    q = ease(prog(t, rc["t0"] + 0.2, rc["t0"] + 0.8))
    rrect(c, x0 + 80, ly - 60, (w - 160) * 0.22, 40, 10); c.set_source_rgba(0.85, 0.30, 0.30, a * q); c.fill()
    label(c, "GOLDEN AGE OF PIRATES", x0 + 80 + (w - 160) * 0.30, ly - 85, 30, a=a * q)
    if t >= wh["t0"]:
        q = ease(prog(t, wh["t0"] + 0.2, wh["t0"] + 0.8))
        for k, f in enumerate((0.48, 0.62, 0.70, 0.78)):
            c.arc(x0 + 80 + (w - 160) * f, ly, 10, 0, 2 * math.pi); c.set_source_rgba(*NAVY, a * q); c.fill()
        label(c, "A FEW REPORTS, MOSTLY LATER", x0 + w / 2, ly + 100, 30, a=a * q, col=NAVY)
    if t >= bk["t0"]:
        q = ease(prog(t, bk["t0"] + 0.2, bk["t0"] + 0.8))
        x, y = x0 + 190, y0 + 375
        rrect(c, x - 70, y - 35, 140, 70, 8); c.set_source_rgba(0.85, 0.35, 0.30, a * q); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        c.move_to(x, y - 35); c.line_to(x, y + 35); c.stroke()
        label(c, "STORYBOOKS", x0 + 430, y + 12, 36, a=a * q, col=RED)

# ---------- 6 gold earrings (room)
def w_earring(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_earring(c, s)

def _w_earring(c, s):
    t = s.t; T = s.T
    er, ps = B_(s, "earring"), B_(s, "pose")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0) if t < ps["t0"] else (-1, -0.3), pose="present" if ps["t0"] <= t < ps["t1"] + 0.6 else None)
    if t >= er["t0"]:
        earring(c, BX - 98, GY - 228 + bob, 14 * back(prog(t, er["t0"], er["t0"] + 0.5)))
        if er["t0"] <= t < er["t0"] + 1.2: stars_ring(c, BX - 98, GY - 228 + bob, T)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def earring_overlay(c, s):
    t = s.t
    so, nr, lt_ = B_(s, "some"), B_(s, "norecord"), B_(s, "later")
    if not (so["t0"] <= t < lt_["t1"] + 0.3): return
    a = win(s, "some", "later")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE EARRING STORY")
    rows = [("SAILORS WITH EARRINGS", "YES, SOME", GREEN, so), ("PAID FOR A FUNERAL", "NO RECORD", RED, nr),
            ("WHERE THE STORY COMES FROM", "TOLD LATER", (0.85, 0.55, 0.15), lt_)]
    for i, (h1, h2, col, bt) in enumerate(rows):
        q = ease(prog(t, bt["t0"] + 0.2, bt["t0"] + 0.8))
        if q <= 0: continue
        y = y0 + 110 + 105 * i
        earring(c, x0 + 80, y, 22, a=a * q)
        label(c, h1, x0 + 330, y - 6, 32, a=a * q)
        label(c, h2, x0 + 330, y + 38, 36, a=a * q, col=col)

# ---------- 7 sea legs (meadow)
def w_legs(c, s):
    t = s.t; sw = B_(s, "sway")
    k = ease(prog(t, sw["t0"], sw["t0"] + 0.5))
    camx, zoom = cam_base(s, 0, 1.0 + 0.04 * k)
    return camx, zoom, lambda: _w_legs(c, s)

def _w_legs(c, s):
    t = s.t; T = s.T
    sw = B_(s, "sway")
    bob = dog_bob(s, mouth(s, "bruno"))
    dx = sway_x(s, "sway", 36, 2.2)
    rot = 0.08 * math.sin((t - sw["t0"]) * 4.4) if t >= sw["t0"] else 0.0
    bruno(c, s, BX + dx, look=(-1, 0), rot=rot, mood="shock" if t >= sw["t0"] and s.cur["who"] != "bruno" else None)
    hat_on(c, s, bob, BX + dx)
    kiki(c, s, KX, look=(1, 0))

def legs_overlay(c, s):
    t = s.t; T = s.T
    ln, ld = B_(s, "learn"), B_(s, "land")
    if not (ln["t0"] <= t < ld["t1"] + 2.0): return
    a = win(s, "learn", "land", e1=2.0)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="SEA LEGS")
    for j, (lab, sea) in enumerate((("ON A BOAT", True), ("BACK ON LAND", False))):
        q = ease(prog(t, (ln if sea else ld)["t0"] + 0.2, (ln if sea else ld)["t0"] + 0.8))
        if q <= 0: continue
        cx = x0 + 170 + 320 * j; gy = y0 + 330
        if sea:
            waves_row(c, cx - 130, cx + 130, gy, T, a=a * q, col=SEA, amp=8, depth=40)
        else:
            c.rectangle(cx - 130, gy, 260, 40); c.set_source_rgba(*GREEN, a * q); c.fill()
        ang = 0.12 * math.sin(T * 2.5)
        c.save(); c.translate(cx, gy); c.rotate(ang)
        c.set_source_rgba(*INK, a * q); c.set_line_width(8); c.move_to(0, 0); c.line_to(0, -150); c.stroke()
        c.arc(0, -180, 30, 0, 2 * math.pi); c.fill(); c.restore()
        label(c, lab, cx, y0 + 410, 32, a=a * q)
        label(c, "BRAIN: ROCKING" if sea else "BRAIN: STILL ROCKING", cx, y0 + 110, 28, a=a * q, col=RED if not sea else NAVY)

# ---------- 8 by and large (tundra)
def w_large(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_large(c, s)

def _w_large(c, s):
    t = s.t; T = s.T
    wv, sl = B_(s, "wave"), B_(s, "salute")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if (wv["t0"] <= t < wv["t1"]) or (sl["t0"] <= t < sl["t1"] + 0.5) else None)
    hat_on(c, s, bob)
    for k in range(6):                                   # wind streaks across the tundra
        y = GY - 520 + 60 * k
        x = (k * 330 + T * 500) % (W + 600) - 300
        c.move_to(x, y); c.line_to(x + 160, y); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(4); c.stroke()
    kiki(c, s, KX, look=(1, 0))

def large_overlay(c, s):
    t = s.t; T = s.T
    by, lg, bo = B_(s, "by"), B_(s, "large"), B_(s, "both")
    if not (by["t0"] <= t < bo["t1"] + 0.3): return
    a = win(s, "by", "both")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="SAILING 'BY' AND 'LARGE'")
    for j, (lab, ang, bt) in enumerate((("BY", -0.75, by), ("LARGE", 0.0, lg))):
        q = ease(prog(t, bt["t0"] + 0.2, bt["t0"] + 0.8))
        if q <= 0 and t < bo["t0"]: continue
        if t >= bo["t0"]: q = 1.0
        cx, cy = x0 + 180 + 300 * j, y0 + 260
        # wind arrow (always from the top of the panel) and the ship's heading
        arrow(c, cx, cy - 170, cx, cy - 70, a=a * q, col=BLUE, lw=6)
        label(c, "WIND", cx + 52, cy - 130, 24, a=a * q, col=BLUE)
        hd = math.pi / 2 + (math.pi + ang if j == 0 else 0)
        c.save(); c.translate(cx, cy); c.rotate(-0.75 if j == 0 else 0.0)
        c.move_to(0, -60); c.line_to(26, 30); c.line_to(-26, 30); c.close_path()
        c.set_source_rgba(*WOOD, a * q); c.fill_preserve(); c.set_source_rgba(*INK, a * q); c.set_line_width(3); c.stroke()
        c.restore()
        label(c, lab, cx, cy + 110, 54, a=a * q, col=RED)
        label(c, "CLOSE TO THE WIND" if j == 0 else "WIND BEHIND", cx, cy + 150, 24, a=a * q)

# ---------- 9 feeling blue (kitchen)
def w_feelblue(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_feelblue(c, s)

def square_plate(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -70, 140, 140, 10); c.set_source_rgba(0.70, 0.50, 0.30, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for k in range(5):
        c.arc(-30 + 15 * k, -10 + 8 * (k % 2), 10, 0, 2 * math.pi); c.set_source_rgba(0.40, 0.75, 0.35, a); c.fill()
    c.restore()

def _w_feelblue(c, s):
    t = s.t; T = s.T
    fl, ch = B_(s, "flag"), B_(s, "cheer")
    bob = dog_bob(s, mouth(s, "bruno"))
    jump = -50 * math.sin(math.pi * prog(t, ch["t0"], ch["t0"] + 0.5)) if ch["t0"] <= t < ch["t0"] + 0.5 else 0
    bruno(c, s, BX, look=(-1, 0), jump=jump)
    if fl["t0"] <= t < fl["t1"] + 0.8 or ch["t0"] <= t < ch["t1"] + 0.6:
        square_plate(c, BX + 150, GY - 200 + bob + jump, 0.8)
    hat_on(c, s, bob)
    kiki(c, s, KX, look=(1, 0))

def feelblue_overlay(c, s):
    t = s.t; T = s.T
    nf, pm = B_(s, "noflag"), B_(s, "poem")
    if not (nf["t0"] <= t < pm["t1"] + 4.0): return
    a = win(s, "noflag", "poem", e1=4.0)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHERE 'SQUARE MEAL' CAME FROM")
    ly = y0 + 250
    q = ease(prog(t, nf["t0"] + 0.2, nf["t0"] + 0.8))
    square_plate(c, x0 + 480, ly - 60, 1.0, a=a * q)
    c.move_to(x0 + 400, ly - 140); c.line_to(x0 + 560, ly + 20); c.set_source_rgba(*RED, a * q); c.set_line_width(8); c.stroke()
    label(c, "NO LINK FOUND", x0 + 480, ly + 80, 28, a=a * q, col=RED)
    if t >= pm["t0"]:
        q2 = ease(prog(t, pm["t0"] + 0.2, pm["t0"] + 0.8))
        x = x0 + 170
        label(c, "SQUARE =", x, ly - 70, 40, a=a * q2)
        label(c, "FAIR, PROPER", x, ly - 20, 34, a=a * q2, col=BLUE)
        label(c, "1850s ADS:", x, ly + 60, 30, a=a * q2)
        label(c, "'SQUARE MEALS'", x, ly + 100, 30, a=a * q2, col=RED)

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    dr, sw = B_(s, "dry"), B_(s, "sway2")
    bob = dog_bob(s, mouth(s, "bruno"))
    dx = sway_x(s, "sway2", 30, 2.2)
    if t >= dr["t0"]:
        toy_boat(c, BX + 260, GY, 0.55, T=T)
    bruno(c, s, BX + dx, look=(-1, 0), pose="present" if dr["t0"] <= t < sw["t0"] else None)
    hat_on(c, s, bob, BX + dx)
    kiki(c, s, KX, look=(1, 0))

def end_card(c, s):
    """D2 end card (Feb 2027+): follow chip, then the open-loop tease of next Wednesday's film."""
    bt = B_(s, "end")
    if s.t < bt["t0"]: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.6))
    c.set_source_rgba(*INK, 0.55 * a); c.paint()
    big_text(c, "IDIOM ZOO", W / 2, 330, 130, a=a, fill=(1, 1, 1), sw=12)
    fa = ease(prog(s.t, bt["t0"] + 0.3, bt["t0"] + 0.8))
    c.select_font_face("Anton"); c.set_font_size(52); txt = "FOLLOW: A NEW FILM EVERY WEDNESDAY"; ext = c.text_extents(txt)
    rrect(c, W / 2 - ext.x_advance / 2 - 40, 400, ext.x_advance + 80, 84, 30); c.set_source_rgba(*IZ.CREST, fa); c.fill_preserve()
    c.set_source_rgba(*INK, fa); c.set_line_width(7); c.stroke()
    c.move_to(W / 2 - ext.x_advance / 2, 460); c.set_source_rgba(1, 1, 1, fa); show(c, txt)
    sub_text(c, NEXT_TEASE, W / 2, 580, 54, a=ease(prog(s.t, bt["t0"] + 1.0, bt["t0"] + 1.5)), fill=GOLD)

WORLD = {"intro": w_intro, "sheets": w_sheets, "knots": w_knots, "redsky": w_redsky, "blue": w_blue, "plank": w_plank,
         "earring": w_earring, "legs": w_legs, "large": w_large, "feelblue": w_feelblue, "outro": w_outro}

def sea_overlays(c, s):
    f = {"sheets": sheets_overlay, "knots": knots_overlay, "redsky": redsky_overlay, "blue": blue_overlay,
         "plank": plank_overlay, "earring": earring_overlay, "legs": legs_overlay, "large": large_overlay,
         "feelblue": feelblue_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno in a sailor hat, wobbling beside a boat with flapping sails: THREE SHEETS?!"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "river", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    toy_boat(c, bx + 280, GY, 0.8, loose=3, T=T)
    c.save(); c.translate(bx, GY); c.rotate(-0.12); c.translate(-bx, -GY)
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="shock", look=(-1, -0.2), pose="both_up")
    sailor_hat(c, bx + 6, GY - 340, 0.62)
    c.restore()
    c.restore()
    E.paint_layer(c, "river", "front", camx, zoom)
    big_text(c, "THREE", 480, 290, 190, fill=(1, 1, 1), sw=20)
    big_text(c, "SHEETS?!", 520, 480, 190, fill=GOLD, sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 SEA SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("THREE SHEETS?", "sheets"), ("COUNTING KNOTS?", "knots"), ("PIPE DOWN?", "red"),
             ("WHY IS THE SEA BLUE?", "blue"), ("WALK THE PLANK?", "plank"), ("SEA LEGS?", "legs")]
E.MONTAGE_ART = montage_sea
E.TITLE_SUB = "Sea sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = sea_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "cap", "boat", "montage", "title", "card", "guess", "bedsheet", "rope", "tight", "loose", "printed",
             "wobble", "stamp", "idiom", "tie", "board", "unspool", "count", "unit", "tie2", "blush", "westeast", "evening",
             "morning", "shades", "bucket", "deep", "absorb", "left", "raman", "bigbucket", "walk", "records", "when",
             "books", "hop", "follow", "earring", "some", "norecord", "later", "pose", "learn", "land", "sway", "wave",
             "by", "large", "both", "salute", "flag", "noflag", "poem", "cheer", "board_fill", "dry", "sway2", "end")
E.TEXTS = dict(
    title="Were Sailors Really \"Three Sheets to the Wind\"? Sea Sayings Put to the Test ⚓",
    hook=("Is a ship's speed really counted in knots of rope? Where does pipe down come from? Why is the "
          "sea blue? Kiki and Captain Bruno put nine sayings from the sea to the test, and learn what each one really "
          "means. Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: what a 'sheet' is on a sailing ship and the 1821 first printing (Phrase Finder), the "
           "chip log and the knot (NOAA), the bosun's pipe and piping down (Royal Museums Greenwich), why deep water looks blue "
           "(NOAA; C. V. Raman, 1921), how rarely anyone walked the plank (Royal Museums Greenwich), the earring "
           "funeral story (no record), sea legs and land sickness (NIH), 'by and large' (Etymonline, 1660s), and the "
           "square-plate story behind 'a square meal' (Etymonline; Phrase Finder)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #sea",
    tags=["idiom zoo", "sea sayings", "idioms", "english idioms", "learn english", "three sheets to the wind",
          "rate of knots", "pipe down", "deep blue sea", "walk the plank", "learn the ropes", "sea legs",
          "by and large", "square meal", "myth busting", "sailing facts"])

if __name__ == "__main__":
    E.main(sys.argv)
