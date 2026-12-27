"""choose.py LNN OUT.json FOLDER ... [id=take ...] : the best take of every line of a lecture from the folders that the recording job brought back.

A FOLDER holds ID_k.flac and marks.json (best take first, see kaggle/kernel.py). A later folder wins for a line that it has (its text was changed or
recorded again). The order inside a folder: words mark, then the sound of the narrator (line >= .84, weakest window >= .62), then the tone in the
pauses (below -40 dB). A take that is as long as the recorder allows was cut by it: it is chosen only if there is no other, and named. For the English
names, "ta=FILE.json" (taa.py) adds the penalty of a lost or a wrong t of ة, "en=FILE.json" gives what an English listener heard (english.py): the take with the most complete name is chosen, and a name without its last letters is named.
"id=take" chooses by hand; "id=FOLDER:take" takes it from another folder. OUT.json = {id: path}, the input of lines.py."""
import json, os, re, sys
import soundfile as sf


def marks(d): return {int(k): v for k, v in json.load(open(d + '/marks.json')).items()} if os.path.exists(d + '/marks.json') else {}


def cut(f, text):
    """True if the file is as long as the recorder allows for this text (say.py, cap): it stopped before the speaker. Before Dec 26 English letters were not counted: 2.40 s."""
    n = sf.info(f).duration; a, b = len(re.sub('[^\u0621-\u064a]', '', text)), len(re.sub('[^A-Za-z]', '', text)); return any(-.03 < n - min(220, int(6.25 * (a * .17 + c + 2.5))) * .16 < .03 for c in ({b * .1, 0} if b else {0}))


def fair(r):
    """words mark without the marks on the endings of ة: both listeners never write the ending of a tanween after ة and invent a t in the open h before a pause (measured in the sound itself, taa.py); pick.py gave 5 for a missing word, 4 for the t, .5 - .4 * margin for a sound"""
    w = r['words'] if r['words'] is not None else 0.
    for x in r.get('why') or []:
        wd, y = x.split(' ', 1); tan, end = re.search('\u0629[\u064b\u064c\u064d]$', wd), wd.endswith('\u0647\u0652')
        if tan and y.startswith('missing'): w -= 5
        elif end and y.startswith('t: '): w -= 4
        elif tan and y.startswith('tanween'): w -= 1.5                                # pick.py: 1.5 for a tanween it did not hear; after ة both listeners never hear it
        elif (tan and re.match('[taiun]->', y)) or (end and re.match(r'[ah]->\+', y)): w -= min(2.5, .5 - .4 * float(y.split()[-1]))
    return max(0., w)


def steady(r):
    """the voice of the narrator from the first word to the last: the owner hears a change of voice at once, while a words mark of 2-4 is mostly the listeners' own error, so a steady take wins over a better words mark up to 4 marks away"""
    return r.get('line', 0) >= .84 and r.get('low', 0) >= .62


def rank(r):
    w = fair(r)
    return w + 25 * max(0, .84 - r.get('line', 0)) + 20 * max(0, .62 - r.get('low', 0)) + .25 * max(0, (r.get('tone') or -60) + 40)


if __name__ == '__main__':
    lec, out = sys.argv[1:3]; D = [a.rstrip('/') for a in sys.argv[3:] if '=' not in a]; H = dict(a.split('=', 1) for a in sys.argv[3:] if '=' in a); EN = json.load(open(H['en'])) if 'en' in H else {}; TA = json.load(open(H['ta'])) if 'ta' in H else {}; M = {d: marks(d) for d in D}
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); T = {int(l.split('|')[0]): re.sub('^en:[^~]*~', 'en:', l.strip().split('|', 2)[2]) for l in open(f'{here}/{lec}/script.txt', encoding='utf-8') if re.match(r'\d+\|', l)}; ids = list(T)
    P, bad = {}, []
    for i in ids:
        d = next((x for x in reversed(D) if i in M[x]), None)
        if d is None: bad.append(i); continue
        k = H.get(str(i))
        if k and ':' in k: d, k = k.rsplit(':', 1); M.setdefault(d, None) or M.update({d: marks(d)})
        f = lambda r: f'{d}/{i:03d}_{r}.flac'; heard = lambda r: EN.get(os.path.abspath(f(r['take']))); taa = lambda r: TA.get(os.path.abspath(f(r['take'])), {}).get('mark', 0.); mark = lambda r: rank(r) + taa(r) if heard(r) is None else 8 * (1 - heard(r)[1]) + 12 * (1 - heard(r)[2]) + .25 * max(0, (r.get('tone') or -60) + 40)
        R = [r for r in sorted(M[d][i], key=mark) if os.path.exists(f(r['take']))]; C = {r['take']: cut(f(r['take']), T[i]) for r in R}; best = min((fair(r) + taa(r) for r in R if not C[r['take']]), default=0.); R.sort(key=lambda r: (C[r['take']], heard(r) is None and not (steady(r) and fair(r) + taa(r) <= best + 4))); r = next((x for x in R if x['take'] == k), None) if k else R[0]
        if r is None: bad.append(i); continue
        P[str(i)] = f(r['take'])
        if C[r['take']]: print(f"CUT {i}: take {r['take']} was cut by the recorder (cut takes: {sum(C.values())} of {len(C)})")
        if heard(r) and heard(r)[2] < .95: print(f"END {i}: take {r['take']} was heard as {heard(r)[0]!r}")
        if heard(r) is None and taa(r) >= 4: x = TA[os.path.abspath(f(r['take']))]; print(f"TAA {i}: take {r['take']} " + ', '.join(f'{v[0]} {v[2]}' for v in x['in'] + x['end'] if v[2] < 0) + f" (of {len(R)} takes)")
        if k is None and heard(r) is None and not steady(r): print(f"VOICE {i}: no steady take close enough; take {r['take']} line {r.get('line', 0):.2f} low {r.get('low', 0):.2f}: record again")
        if k is None and heard(r) is None and rank(r) > 4: print(f"look at {i}: take {r['take']} words {fair(r):.1f} line {r.get('line', 0):.2f} low {r.get('low', 0):.2f} tone {r.get('tone')}")
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=0); print(len(P), 'lines chosen;', 'missing:', bad)
