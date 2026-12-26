"""choose.py LNN OUT.json FOLDER ... [id=take ...] : the best take of every line of a lecture from the folders that the recording job brought back.

A FOLDER holds ID_k.flac and marks.json (best take first, see kaggle/kernel.py). A later folder wins for a line that it has (its text was changed or
recorded again). The order inside a folder: words mark, then the sound of the narrator (line >= .84, weakest window >= .62), then the tone in the
pauses (below -40 dB). "id=take" chooses by hand; "id=FOLDER:take" takes it from another folder. OUT.json = {id: path}, the input of lines.py."""
import json, os, re, sys


def marks(d): return {int(k): v for k, v in json.load(open(d + '/marks.json')).items()} if os.path.exists(d + '/marks.json') else {}


def rank(r):
    w = r['words'] if r['words'] is not None else 0.
    return w + 25 * max(0, .84 - r.get('line', 0)) + 20 * max(0, .62 - r.get('low', 0)) + .25 * max(0, (r.get('tone') or -60) + 40)


if __name__ == '__main__':
    lec, out = sys.argv[1:3]; D = [a.rstrip('/') for a in sys.argv[3:] if '=' not in a]; H = dict(a.split('=', 1) for a in sys.argv[3:] if '=' in a); M = {d: marks(d) for d in D}
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); ids = [int(m[1]) for m in (re.match(r'(\d+)\|', l) for l in open(f'{here}/{lec}/script.txt', encoding='utf-8')) if m]
    P, bad = {}, []
    for i in ids:
        d = next((x for x in reversed(D) if i in M[x]), None)
        if d is None: bad.append(i); continue
        k = H.get(str(i))
        if k and ':' in k: d, k = k.rsplit(':', 1)
        f = lambda r: f'{d}/{i:03d}_{r}.flac'; R = [r for r in sorted(M[d][i], key=rank) if os.path.exists(f(r['take']))]; r = next((x for x in R if x['take'] == k), None) if k else R[0]
        if r is None: bad.append(i); continue
        P[str(i)] = f(r['take'])
        if k is None and rank(r) > 4: print(f"look at {i}: take {r['take']} words {r['words'] or 0:.1f} line {r.get('line', 0):.2f} low {r.get('low', 0):.2f} tone {r.get('tone')}")
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=0); print(len(P), 'lines chosen;', 'missing:', bad)
