"""srt.py CLOCK.json OUT.srt : subtitles, one phrase at a time; the signal of the two black holes is named too."""
import json, sys
C = json.load(open(sys.argv[1])); L = {int(k): v for k, v in C["lines"].items()}; R = []
for i, l in L.items():
    c = []
    for k, w in enumerate(l["show"]):
        c.append((w, *l["w"][k]))
        if k == len(l["show"]) - 1 or (w[-1] in "،:" and len(c) > 2 and len(" ".join(l["show"][k + 1:])) > 9): R.append([c[0][1] - .05, c[-1][2] + .45, " ".join(x[0] for x in c)]); c = []
    if i == 2: R.append([C["chirp"] + .45, C["hit"] + .6, "[صوت الإشارة التي سجلها مرصد ليغو]"])
for a, b in zip(R, R[1:]): a[1] = min(max(a[1], a[0] + 1.0), b[0] - .04)
f = lambda t: (lambda m: "%02d:%02d:%02d,%03d" % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000))(round(t * 1000))
open(sys.argv[2], "w", encoding="utf-8").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, f(max(0, a)), f(b), s) for i, (a, b, s) in enumerate(R)))
