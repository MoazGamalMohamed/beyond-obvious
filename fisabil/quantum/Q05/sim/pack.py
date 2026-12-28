"""pack.py : the results of the four programs of Lecture 5 -> one file sim.json for the pages of the film
python3 pack.py PAIR.json TABLES.json GROW.json GENEVA.json OUT.json"""
import json, sys

pair, tables, grow, geneva = (json.load(open(f)) for f in sys.argv[1:5])
r4 = lambda v: round(v, 4)
out = {
    "pair": {"runs": [[r4(r["phi1"]), r4(r["phi2"]), r4(r["same"]), r4(r["one"]), r4(r["two"])] for r in pair["runs"]],
             "control": [[r4(r["phi1"]), r4(r["phi2"]), r4(r["p"][0][0] + r["p"][1][1]), r4(r["one"])] for r in pair["control"]],
             "worst": pair["worst"], "n": pair["film"]["n"], "half": pair["film"]["half"], "dt": pair["film"]["dt"], "film": pair["film"]["frames"]},
    "tables": {"C": tables["C"], "r": tables["r"], "hist": tables["hist"], "n": tables["n"], "mean": r4(tables["mean"]), "smallest": tables["smallest"]},
    "grow": {"rows": [[r["n"], r["bytes"], float("%.4g" % r["time"])] for r in grow["rows"]], "flat": [[r["n"], r["numbers"], float("%.4g" % r["time"])] for r in grow["flat"]]},
    "geneva": {"acc": r4(geneva["acc"]), "hist": geneva["hist"], "edges": geneva["edges"], "share": geneva["share"], "V": r4(geneva["V"]), "rows": [[r["phi"], r["same"], r["all"], r["first"], r["second"]] for r in geneva["rows"]]},
}
json.dump(out, open(sys.argv[5], "w"))
print(sys.argv[5], len(json.dumps(out)) // 1000, "kB")
