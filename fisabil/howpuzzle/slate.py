"""Line 6 slate, Dec 19 2026 - Mar 31 2027: alternate days, how-it's-built (H) then puzzle (Q), 21:00Z.
python slate.py -> the calendar. Every H topic is a real, documented build with a twist; every Q is a classic
puzzle with one clean answer. Facts are checked again when each script is written."""
import datetime as dt

H = ["sea pier: pneumatic caissons of the Brooklyn Bridge",                       # H001 (released)
     "Channel Tunnel: how the boring machines met under the sea",
     "Burj Khalifa: pumping concrete 600 m up, a shape that confuses the wind",
     "Pyramid blocks: wetting the sand in front of the sledge (Djehutihotep painting)",
     "Suez Canal: digging 164 km of desert",
     "Moving Abu Simbel: cutting a temple into 1,036 blocks (1964-68)",
     "Aswan High Dam: a dam made of rock and clay",
     "Golden Gate: spinning the main cables wire by wire",
     "Panama Canal locks: lifting ships with water alone",
     "Float glass: pouring glass onto molten tin",
     "The pencil: graphite and clay sandwiched in wood",
     "Elevator safety brake: Otis cuts the rope (1854)",
     "Taipei 101: the 660-tonne ball that calms the tower",
     "Hoover Dam: cooling the concrete with pipes of ice water",
     "Roman concrete that heals itself (lime clasts)",
     "Eiffel Tower: 2.5 million hot rivets",
     "Computer chips: printing with light on silicon",
     "Undersea internet cables: laying a cable across an ocean",
     "Reusable rocket: how a booster lands upright",
     "Immersed tunnel: sinking a tunnel in pieces (Oresund)",
     "Floating bridge: a road on hollow concrete boats",
     "Earthquake base isolation: a building on rubber pads",
     "Desalination: squeezing salt out of sea water",
     "The drinks can: a disc stretched into a thin can",
     "Balanced cantilever bridge: building from both sides with no support below",
     "Dutch polders: land pumped out of the sea",
     "Venice: a city on millions of wooden piles",
     "Millau Viaduct: sliding the deck across the valley",
     "Giant telescope mirrors: spinning glass in a furnace",
     "Submarine: diving and surfacing with ballast tanks",
     "Airport on an artificial island (Hong Kong Chek Lap Kok)",
     "Palm Jumeirah: spraying sand into a palm shape",
     "Three Gorges ship lift: a bathtub that lifts a ship",
     "The Pantheon dome: lighter concrete higher up",
     "Roman aqueduct: a slope of 1 cm every 40 m (Pont du Gard)",
     "Wind turbine blades: building and moving 100 m blades",
     "Lab diamonds: pressure and heat",
     "The car tyre: rubber cooked with sulphur",
     "The escalator: a staircase that folds into itself",
     "Roman roads: the layers under the stones",
     "Moving a whole building while people work inside (Indiana Bell, 1930)",
     "Qanat: water tunnels under the desert",
     "Djenne Great Mosque: a mud building replastered every year",
     "Unfinished obelisk of Aswan: carving granite with dolerite balls",
     "Space station: assembling a house in orbit",
     "Great Wall mortar with sticky rice",
     "The jet engine blade: a single crystal of metal",
     "Shipbuilding in blocks: a ship built like Lego",
     "Bricks: from mud to fired brick",
     "Tunnel through soft ground: freezing the soil first",
     "Seed vault in the Arctic: keeping seeds frozen for centuries",
     "Ice roads: driving trucks on a frozen lake"]

Q = ["17 camels and the wise man's camel",                                      # Q001 (ready)
     "farmer, wolf, sheep and hay across the river",
     "two doors, two guards: one always lies",
     "9 coins, one heavier, 2 weighings",
     "four people, one torch, a bridge, 17 minutes",
     "3-litre and 5-litre jugs: measure 4 litres",
     "three doors and a car (Monty Hall)",
     "three hats, three sages",
     "two ropes that burn unevenly: measure 45 minutes",
     "the missing dinar at the inn",
     "23 people and a shared birthday",
     "the lily pad that doubles every day",
     "the bat and the ball (the price trap)",
     "all but nine sheep died",
     "three switches, one bulb in another room",
     "two trains and a fly",
     "the snail in the well",
     "8 balls, one heavier, 2 weighings",
     "everyone shakes hands: how many handshakes",
     "rice on the chessboard",
     "the island of knights and knaves",
     "the angle between the hands at 3:15",
     "a cake into 8 pieces with 3 cuts",
     "Tower of Hanoi with three discs",
     "three mislabelled boxes of fruit",
     "how many squares on a chessboard",
     "1000 jars, one is salty, 10 tasters",
     "the matchstick equation",
     "the slowest horse wins the race",
     "overtaking the runner in second place",
     "father three times his son's age",
     "nine dots, four straight lines",
     "six glasses: move one",
     "the truck stuck under the bridge",
     "the gold chain of seven links: one cut",
     "a stone from the boat into the pool",
     "hourglasses of 7 and 4 minutes: measure 9",
     "ten bags of coins, one fake bag, one weighing",
     "two eggs and a 100-floor tower",
     "a rope around the Earth, one metre longer",
     "a kilo of iron or a kilo of feathers",
     "the clock in the mirror",
     "the rabbits that multiply (Fibonacci)",
     "the train in the tunnel",
     "add 1 to 100 in ten seconds (Gauss)",
     "the seven bridges of Konigsberg",
     "the 3x3 magic square",
     "how many times do clock hands overlap in a day",
     "the bridge of the camel caravan (river crossing with weights)",
     "the bookworm and the books on the shelf",
     "100 lockers, 100 students: which stay open"]

START = dt.date(2026, 12, 19)
END = dt.date(2027, 3, 31)


def calendar():
    out, d, h, q = [], START, 0, 0
    while d <= END:
        if (d - START).days % 2 == 0:
            h += 1
            out.append((d, "FS-H%03d" % h, H[h - 1] if h <= len(H) else "?"))
        else:
            q += 1
            out.append((d, "FS-Q%03d" % q, Q[q - 1] if q <= len(Q) else "?"))
        d += dt.timedelta(days=1)
    return out


if __name__ == "__main__":
    cal = calendar()
    for d, c, t in cal:
        print(d.isoformat(), d.strftime("%a"), c, t)
    print(len(cal), "episodes;", sum(c[3] == "H" for _, c, _ in cal), "H,", sum(c[3] == "Q" for _, c, _ in cal), "Q")
