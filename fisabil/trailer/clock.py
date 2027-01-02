"""clock.py SCRIPT.txt LINES.json CLOCK.json [--mock TAKES] : when every line and every word is said.
LINES.json = {id: {"d": seconds, "w": [[start, end] of every word]}} from voice/lines.py. --mock TAKES: no LINES.json yet, the words are spread evenly over the first takes (to look at pictures)."""
import json, os, re, sys
SCRIPT, LINES, OUT = sys.argv[1:4]
CHIRP = 1.85                                              # seconds from the start of the signal to the collision
ORDER = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
GAP = {1: .30, 2: None, 3: .45, 4: .25, 5: 1.05, 6: .38, 7: .38, 8: .38, 9: .45, 10: .40, 11: 1.15, 12: .40, 13: .55, 14: .55, 15: .60, 16: .55, 17: .65, 18: 1.05, 19: 1.35, 20: 1.00, 21: 6.6}
T = {int(l.split("|")[0]): l.rstrip("\n").split("|")[2] for l in open(SCRIPT, encoding="utf-8") if re.match(r"\d+\|", l)}
show = lambda s: [w for w in re.sub("[\u064b-\u0652\u0670+]", "", s).replace("ممكنا", "ممكنًا").split()]
if "--mock" in sys.argv:
    import soundfile as sf
    J = {}
    for i in ORDER:
        d = sf.info("%s/%03d_0.wav" % (sys.argv[sys.argv.index("--mock") + 1], i)).duration - .2
        ws = show(T[i]); n = [len(w) + 1 for w in ws]; a = 0; w = []
        for m in n: w.append([.05 + a / sum(n) * (d - .1), .05 + (a + m) / sum(n) * (d - .1)]); a += m
        J[str(i)] = {"d": d, "w": w}
else:
    J = json.load(open(LINES))
t, C = .04, {"lines": {}}
for i in ORDER:
    l = J[str(i)]; ws = show(T[i])
    assert len(ws) == len(l["w"]), (i, ws, len(l["w"]))
    C["lines"][str(i)] = {"s": round(t, 3), "e": round(t + l["d"], 3), "w": [[round(t + a, 3), round(t + b, 3)] for a, b in l["w"]], "show": ws}
    t += l["d"]
    if i == 2:
        C["chirp"] = round(t + .22, 3); C["hit"] = round(C["chirp"] + CHIRP, 3); t = C["hit"] + .95
    else:
        t += GAP[i]
C["dur"] = round(t, 2)
w = lambda i, k: C["lines"][str(i)]["w"][k][0]
C["flash"] = [[C["hit"] - .02, .5, .85], [w(5, 1) - .06, .30, .5], [w(9, 3) + .02, .28, .35], [w(20, 3) - .06, .30, .5]]
json.dump(C, open(OUT, "w"), ensure_ascii=False, indent=0)
print("length %.1f s" % C["dur"]); print(" ".join("%s:%.1f" % (i, l["s"]) for i, l in C["lines"].items()))
