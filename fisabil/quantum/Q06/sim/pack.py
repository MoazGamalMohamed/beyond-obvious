"""pack.py : the results of the four programs of Lecture 6 -> one file sim.json for the pages of the film
python3 pack.py GATE.json IONS.json PAIRS.json MESSAGE.json OUT.json"""
import json, sys

gate, ions, pairs, message = (json.load(open(f)) for f in sys.argv[1:5])
r4 = lambda v: round(v, 4)
some = lambda rows, n: [[round(v, 3) for v in p] for p in rows[:n]]
out = {
    "gate": {"J": r4(gate["J"]), "T": r4(gate["T"]), "time": [r4(v) for v in gate["time"]], "zero": [r4(v) for v in gate["flip0"]], "one": [r4(v) for v in gate["flip1"]], "C": [r4(v) for v in gate["C"]],
             "scan": [[r4(f), r4(a), r4(b)] for f, a, b in zip(gate["scan"]["f"], gate["scan"]["zero"], gate["scan"]["one"])], "short": [[r4(v) for v in row] for row in gate["short"]]},
    "ions": {"two": [[r4(v) for v in row] for row in ions["two"]["rows"]], "fit2": [r4(v) for v in ions["two"]["fit"]], "ones": [r4(v) for v in ions["two"]["by_ones"]], "lab2": ions["measured"]["two"], "labfit2": [r4(v) for v in ions["measured"]["fit_two"][:3]],
             "four": [[r4(v) for v in row] for row in ions["four"]["rows"]], "fit4": [r4(v) for v in ions["four"]["fit"]], "lab4": ions["measured"]["four"], "labfit4": [r4(v) for v in ions["measured"]["fit_four"][:3]]},
    "pairs": {"n": pairs["n"], "alone": some(pairs["alone"]["points"], 900), "coins": some(pairs["coins"]["points"], 900), "any": some(pairs["any"]["points"], 900), "over": pairs["any"]["over"],
              "path": [[r4(v) for v in row] for row in pairs["path"]], "share": some(pairs["share"]["points"], 900)},
    "message": {k: message[k] for k in ("picture", "first", "second", "compare")},
}
json.dump(out, open(sys.argv[5], "w"))
print(sys.argv[5], len(json.dumps(out)) // 1000, "kB")
