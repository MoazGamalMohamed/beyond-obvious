# pick.py V LINES.json LEAKJSON,.. GOPJSON,.. GOPLOG,.. [OUT.json [ALL.json]]: a mark for every take from the two listeners; the best take of every line; reasons are printed
import json, re, sys
V, LJ, LK, GP, LG = sys.argv[1:6]; J = {l[0]: l for l in json.load(open(LJ))['lines']}; K = {}; R = {}; H = {0: {}, 1: {}}
for f in LK.split(','): K.update(json.load(open(f)))
for f in GP.split(','): R.update(json.load(open(f)))
for f in LG.split(','):
    for l in open(f):
        m = re.match(r'([01]) ' + V + r'/(\d+_\d+)\.wav (.*)', l)
        if m: H[int(m[1])][m[2]] = m[3].split()
def al(a, b):
    n, m = len(a), len(b); D = [[0] * (m + 1) for _ in range(n + 1)]; c = lambda x, y: 0 if x == y else .5 if x[0] == y[0] else 1.2
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1): D[i][j] = min(D[i-1][j-1] + c(a[i-1], b[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    i, j, ins, mp = n, m, {}, {}
    while i or j:
        if i and j and D[i][j] == D[i-1][j-1] + c(a[i-1], b[j-1]): mp[i-1] = b[j-1]; i -= 1; j -= 1
        elif i and D[i][j] == D[i-1][j] + 1: i -= 1
        else: ins.setdefault(i - 1, []).insert(0, b[j-1]); j -= 1
    return mp, ins
MK = {}
for k, v in R.items():
    w, i = k.rsplit(':', 1); i = int(i); t = re.search(r'(\d+_\d+)\.wav', w)[1]; why = []; mark = 0; T = J[i][2].split(' ')
    r = K.get(w, {}).get('r')
    if r:
        d = K[w]['dur']; z = [min(r[0][x][0], r[1][x][0]) for x in range(3)]; M = max(max(r[0][x][0], r[1][x][0]) for x in range(3))
        if max(z) >= 3 or M >= 6 or (z[2] >= 2 and (1 - max(r[0][2][2], r[1][2][2])) * d > .55): mark += 8; why.append('LEAK %s/%s' % (max(r[0], key=lambda x: x[0] if isinstance(x, list) else -1)[1], max(r[1], key=lambda x: x[0] if isinstance(x, list) else -1)[1]))
        mark += 8 * (r[0][3] + r[1][3]) / 2
    a = [x[1] for x in v]; M = [al(a, H[e][t]) for e in (0, 1)]; ws = []
    for n, x in enumerate(v):
        if n == 0 or v[n-1][0] != x[0]: ws.append([x[0], n, n])
        ws[-1][2] = n
    for q, (wd, s, e) in enumerate(ws):
        miss = [sum(1 for n in range(s, e + 1) if n not in M[u][0]) / (e - s + 1) for u in (0, 1)]
        if min(miss) >= .4: mark += 5; why.append(f'{wd} missing {miss[0]:.1f}/{miss[1]:.1f}')
        bare = re.sub('[\u064b-\u0652]', '', wd)
        if wd.endswith('َهْ') or (wd.endswith('َ') and len(bare) >= 3 and re.search(r'(َهْ?|َ)$', wd)):
            h = [' '.join(M[u][1].get(e, [])) for u in (0, 1)]
            if h[1].startswith('t') and (h[0].startswith('t') or re.match(r't [uia]', h[1])): mark += 4 if wd.endswith('هْ') else 1.5; why.append(f'{wd} t: {h[0]} / {h[1]}')
    for n, (wd, p, x, xq, y, yq) in enumerate(v):
        s = max(x[0], y[0]); last = n + 1 == len(v) or v[n+1][0] != wd
        if s >= -.5: continue
        if last and x[1] in ('+i', '+u', '+a', '-') and y[1] in ('+i', '+u', '+a', '-') and wd.endswith('ْ'):
            if x[1] == y[1] == '-': mark += .5; why.append(f'{wd} last {p} weak {s:.1f}')
            continue
        if wd.endswith('يّْ') or (wd.endswith('وْا') and p == 'aa'): continue
        if (wd[-1:] in 'ٌٍ' or wd.endswith(('ًا', 'ًى'))) and p == 'n' and last:
            q = [u for u, z_ in enumerate(ws) if z_[2] == n][0]; nx = re.sub('[\u064b-\u0652]', '', ws[q + 1][0])[:1] if q + 1 < len(ws) else ''
            if nx and nx not in 'يرملون' and s < -1.5: mark += 1.5; why.append(f'{wd} tanween {x[0]}/{y[0]}')
            continue
        if x[1].startswith('+t') and y[1].startswith('+t'): continue
        mark += min(2.5, .5 - .4 * s); why.append(f'{wd} {p}->{x[1]}/{y[1]} {s:.1f}')
    MK.setdefault(i, []).append((round(mark, 2), t, why))
best = {}
for i in sorted(MK): MK[i].sort(key=lambda x: x[0]); best[i] = MK[i][0]
if len(sys.argv) > 6: json.dump({i: [f'{V}/{b[1]}.wav', b[0], b[2]] for i, b in best.items()}, open(sys.argv[6], 'w'), ensure_ascii=False, indent=0)
if len(sys.argv) > 7: json.dump({t: [m, w] for L in MK.values() for m, t, w in L}, open(sys.argv[7], 'w'), ensure_ascii=False)          # every take, not only the best
for i in sorted(best, key=lambda i: -best[i][0]):
    b = best[i]; print(f'{i:5d} {b[0]:5.1f} {b[1]}', ' others:', [f'{x[0]:.1f}' for x in MK[i][1:]], '|', ' ; '.join(b[2][:6]))
