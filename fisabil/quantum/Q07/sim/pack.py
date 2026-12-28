"""pack.py : the results of the two programs of Lecture 7 -> one file sim.json for the pages of the film
python3 pack.py CARDS.json SPINS.json OUT.json"""
import json, sys

cards, spins = (json.load(open(f)) for f in sys.argv[1:3])
r4 = lambda v: round(v, 4)
out = {
    "cards": {"hist": {"from": cards["hist"]["from"], "count": cards["hist"]["count"]}, "share": r4(cards["share"]), "search": {"paths": [[r4(v) for v in p] for p in cards["search"]["paths"]]}},
    "spins": {"deg": spins["deg"], "E0": [r4(v) for v in spins["E0"]], "E45": [r4(v) for v in spins["E45"]], "S": r4(spins["S"])},
}
json.dump(out, open(sys.argv[3], "w"))
print(sys.argv[3], len(json.dumps(out)) // 1000, "kB")
