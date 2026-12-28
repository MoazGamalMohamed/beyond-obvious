"""pack.py : the results of the two programs of Lecture 8 -> one file sim.json for the pages of the film
python3 pack.py COPY.json TELEPORT.json OUT.json"""
import json, sys

copy, tele = (json.load(open(f)) for f in sys.argv[1:3])
r4 = lambda v: round(v, 4)
paths = lambda d: [[r4(v) for v in p] for p in d["paths"]]
out = {
    "copy": {"every": copy["every"], "paths": paths(copy["copy"]), "best": r4(copy["copy"]["largest"])},
    "measure": {"paths": paths(copy["measure"]), "best": r4(copy["measure"]["largest"])},
    "less": [[r4(c), r4(f)] for c, f in tele["less"]],
    "cloud": {k: v[:60] if isinstance(v, list) and len(v) > 3 else [c[:60] for c in v] for k, v in tele["cloud"].items()},
}
json.dump(out, open(sys.argv[3], "w"))
print(sys.argv[3], len(json.dumps(out)) // 1000, "kB")
