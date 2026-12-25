"""picks.py FULL.json OUT.json BEST.json [BEST2.json ...] [HAND.json] : which recording every line of the lecture uses.
BEST files come from listen.sh. A later file wins over an earlier one. New wordings of line n are recorded under the numbers 20000 + n and 30000 + n: the one with the better mark is taken.
HAND.json = {line: "path" or ["path", second at which the take is cut]} is for choices made by ear and for the English names. Prints the lines that are missing or still have a mark above 1.5."""
import json, os, sys
full, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]; P, M = {}, {}
for f in files:
    new = {}
    for i, v in json.load(open(f, encoding='utf-8')).items():
        n = int(i) % 10000 if int(i) >= 20000 else int(i); hand = not (isinstance(v, list) and len(v) == 3); m = 0 if hand else v[1]; p = v if hand else v[0]
        if n not in new or m < new[n][0]: new[n] = (m, p, int(i))
    for n, (m, p, i) in new.items(): P[n], M[n] = p, (m, i)
L = [l[0] for l in json.load(open(full, encoding='utf-8'))['lines']]; miss = [i for i in L if i not in P]; gone = [i for i in L if i in P and not os.path.exists(P[i] if isinstance(P[i], str) else P[i][0])]
json.dump({i: P[i] for i in L if i in P}, open(out, 'w'), ensure_ascii=False, indent=0); print(len(L), 'lines,', len(L) - len(miss), 'chosen; missing', miss, '; file not there', gone); print('mark above 1.5:', [(i, M[i][0]) for i in L if i in M and M[i][0] > 1.5]); print('new wording:', {i: M[i][1] for i in L if i in M and M[i][1] != i})
