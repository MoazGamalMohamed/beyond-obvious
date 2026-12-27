"""taa.py OUT.json LNN FILE ... : is every ة of a take spoken as it is written?

FILE is a take ID_k.flac of lecture LNN; the text comes from LNN/script.txt. Two listeners (gop.py) compare the written sounds with the ways in which the voice model fails:
  inside a phrase («ـَةُ+ »)   written t + vowel    against  no t, no t and no vowel, h + vowel, h alone      margin > 0: the t is heard
  before a pause («ـَةْ»)      written open h       against  t, tu, ti, ta                                    margin > 0: no t is heard
OUT.json = {absolute path: {"in": [[word, margin 1, margin 2]], "end": [[word, margin 1, margin 2, h against no h]], "mark": penalty}}; choose.py adds the mark
(ta=OUT.json). The second listener writes this sound as it is said, the first one often writes a t for an h: only the second one rejects a take before a
pause. Files that OUT.json already holds are skipped."""
import json, os, re, subprocess, sys, tempfile
import librosa, soundfile as sf, torch
from gop import Ear, ear

torch.set_num_threads(int(os.environ.get('TH', '2')))
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def texts(lec):
    """{line id: [(written word, word given to the voice)]} for the Arabic lines"""
    with tempfile.NamedTemporaryFile(suffix='.json') as f:
        subprocess.run([sys.executable, f'{HERE}/engine/script.py', f'{HERE}/{lec}/script.txt', f.name], check=True, stdout=subprocess.DEVNULL); full = json.load(open(f.name))['lines']
    S = {int(l.split('|')[0]): l.strip().split('|', 2)[2] for l in open(f'{HERE}/{lec}/script.txt', encoding='utf-8') if re.match(r'\d+\|', l)}
    return {int(r[0]): (S[int(r[0])].split(), r[2].split(), r[2]) for r in full if not S[int(r[0])].startswith('en:')}


def margin(e, E, exp, alts):
    q = lambda P: [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in P]; L = e.ll(E, [q(exp)] + [q(a) for a in alts]).numpy(); return round(float(L[0] - max(L[1:])), 2)


def check(line, z, ears):
    """the margins of every ة of a line; None if the words of text and sounds cannot be matched"""
    S, V, text = line; G = ear.g2p_line(text); M = None; inside, end = [], []
    if not (len(S) == len(V) == len(G)): S, V = [None] * len(G), [w for w, _ in G]
    exp = [p for _, ph in G for p in ph or []]; b = 0
    for k, (w, ph) in enumerate(G):
        a, b = b, b + len(ph or []); written = S[k] if S[k] else w; stop = re.search('[هة]\u0652[.,!?:;،؛؟]*$', V[k])
        if 'ة' not in written or not ph: continue
        if M is None: M = [e.emit(z) for e in ears]
        if stop:
            base = exp[:b] if exp[b - 1] == 'h' else exp[:b] + ['h']; bare = base[:-1]; r = []
            for e, E in zip(ears, M):
                q = lambda P: [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in P]; L = e.ll(E, [q(x + exp[b:]) for x in (base, bare, bare + ['t'], bare + ['t', 'u'], bare + ['t', 'i'], bare + ['t', 'a'])]).numpy(); r.append(round(float(max(L[:2]) - max(L[2:])), 2)); haa = round(float(L[0] - L[1]), 2)
            end.append([w, *r, haa])
        else:
            t = [j for j in range(a, b) if exp[j] == 't']
            if not t: continue
            t = t[-1]; tail = exp[t + 1:b]; rest = exp[b:]; alts = [exp[:t] + tail + rest, exp[:t] + tail[1:] + rest, exp[:t] + ['h'] + tail + rest, exp[:t] + ['h'] + tail[1:] + rest]; inside.append([w, *(margin(e, E, exp, alts) for e, E in zip(ears, M))])
    return {'in': inside, 'end': end, 'mark': round(sum(4 + min(4, -r[2]) if r[2] < 0 else 2 if r[1] < 0 and r[2] < 1.5 else 0 for r in inside) + sum(4 + min(4, -r[2]) if r[2] < 0 else (r[2] < 1) + .3 * (r[3] < 0) for r in end), 2)}


if __name__ == '__main__':
    out, lec = sys.argv[1:3]; R = json.load(open(out)) if os.path.exists(out) else {}; T = texts(lec); ears = None
    for n, f in enumerate(sys.argv[3:]):
        p = os.path.abspath(f); i = int(os.path.basename(p).split('_')[0])
        if p in R or i not in T or 'ة' not in ' '.join(T[i][0]): continue
        if ears is None: ears = [Ear(0), Ear(1)]
        y, s = sf.read(p, dtype='float32'); y = y if y.ndim == 1 else y.mean(1); R[p] = check(T[i], librosa.resample(y, orig_sr=s, target_sr=16000), ears)
        if n % 20 == 0: json.dump(R, open(out, 'w'), ensure_ascii=False)
    json.dump(R, open(out, 'w'), ensure_ascii=False); bad = sum(r['mark'] > 0 for r in R.values()); print(lec, len(R), 'takes heard;', bad, 'with a lost or a wrong t')
