"""taa.py OUT.json LNN FILE ... : is every ة inside a phrase spoken with its t and its vowel?

FILE is a take ID_k.flac of lecture LNN; the text comes from LNN/script.txt. The written sounds without the ending of ة are laid along the recording
(forced alignment with listener 2 of gop.py); what lies between the last vowel before ة and the first sound of the next word is then measured in the sound itself:
  gap      time between these two sounds in milliseconds: 60 to 120 without the ending, 180 to 330 with it
  second   a second loud piece (a vowel after the closure of the t) inside the gap
  pause    silence inside the gap: the word stands before a pause and is spoken there with an open h, as grammar asks
The ending is lost if the gap is short and there is neither a second vowel nor a pause; for «ـَةُ ـَةِ ـَةَ» the listener must miss the t as well.
The listeners alone must not judge «ـَةً ـَةٌ ـَةٍ» or a ة before a pause: they learned from texts without these endings and never write them (40 of 40 spoken
endings in Lecture 1 were not written by them; the gap was 221 to 321 ms, against 60 to 120 ms in takes of a text without the ending).
OUT.json = {absolute path: {"in": [[word, kind, value, gap]], "end": [], "mark": penalty}}, value < 0: lost; choose.py adds the mark (ta=OUT.json).
Files that OUT.json already holds are skipped."""
import json, os, re, subprocess, sys, tempfile
import librosa, numpy as np, soundfile as sf, torch, torchaudio
from gop import Ear, ear

torch.set_num_threads(int(os.environ.get('TH', '2')))
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHORT, PAUSE = 170, 110                                                        # milliseconds


def texts(lec):
    """{line id: (written words, words given to the voice, whole text for the voice)} for the Arabic lines"""
    with tempfile.NamedTemporaryFile(suffix='.json') as f:
        subprocess.run([sys.executable, f'{HERE}/engine/script.py', f'{HERE}/{lec}/script.txt', f.name], check=True, stdout=subprocess.DEVNULL); full = json.load(open(f.name))['lines']
    S = {int(l.split('|')[0]): l.strip().split('|', 2)[2] for l in open(f'{HERE}/{lec}/script.txt', encoding='utf-8') if re.match(r'\d+\|', l)}
    return {int(r[0]): (S[int(r[0])].split(), r[2].split(), r[2]) for r in full if not S[int(r[0])].startswith('en:')}


def loud(z):
    """loudness in dB of 10 ms windows, one every 5 ms"""
    n = 160; return 20 * np.log10(np.sqrt(np.convolve(z ** 2, np.ones(n) / n, 'same'))[::80] + 1e-6)


def heard(e, E, exp, t, b):
    """margin of listener e: written t + vowel against no t, no t and no vowel, h + vowel, h alone"""
    q = lambda P: [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in P]; tail, rest = exp[t + 1:b], exp[b:]
    L = e.ll(E, [q(exp)] + [q(exp[:t] + x + rest) for x in (tail, tail[1:], ['h'] + tail, ['h'] + tail[1:])]).numpy(); return float(L[0] - max(L[1:]))


def check(line, z, e):
    """every ة+ of a line; None if the words of text and sounds cannot be matched"""
    S, V, text = line; G = ear.g2p_line(text)
    if len(S) != len(G): return None
    exp = [p for _, ph in G for p in ph or []]; seq, mark, b = [], [], 0                         # seq = the sounds without the endings of ة
    for k, (w, ph) in enumerate(G):
        ph = list(ph or []); a, b = b, b + len(ph)
        if 'ة' in S[k] and re.search(r'ة[\u064b-\u0650]?\+', S[k]) and 't' in ph:
            j = max(q for q, p in enumerate(ph) if p == 't'); mark.append((w, 'tanween' if re.search(r'ة[\u064b-\u064d]', S[k]) else 'vowel', len(seq) + j - 1, a + j, b)); ph = ph[:j]
        seq += ph
    if not mark: return {'in': [], 'end': [], 'mark': 0.}
    E = e.emit(z); sec = len(z) / 16000 / len(E); L = loud(z); R = []
    al, sc = torchaudio.functional.forced_align(E[None], torch.tensor([[e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in seq]]), blank=0); sp = torchaudio.functional.merge_tokens(al[0], sc[0].exp())
    for w, kind, j, t, b in mark:
        t0 = sp[j].start * sec; t1 = sp[j + 1].start * sec if j + 1 < len(sp) else len(z) / 16000; x = L[int(t0 * 200):int(t1 * 200)]; top = L[max(0, int(t0 * 200) - 4):int(t0 * 200) + 16].max()
        still = run = 0
        for v in x: run = run + 1 if v < top - 35 else 0; still = max(still, run)
        k = next((i for i, v in enumerate(x) if v <= top - 11), None); second = k is not None and any((x[m:m + 6] > top - 16).all() for m in range(k, len(x) - 7))
        gap = 1000 * (t1 - t0); ok = gap >= SHORT or second or 5 * still >= PAUSE
        if kind == 'vowel' and not ok: ok = heard(e, E, exp, t, b) > 1
        R.append([w, kind, round((gap - SHORT) / 50, 2) if not ok else 1., round(gap)])
    return {'in': R, 'end': [], 'mark': 6. * sum(r[2] < 0 or r[2] == 0 for r in R)}


if __name__ == '__main__':
    out, lec = sys.argv[1:3]; R = json.load(open(out)) if os.path.exists(out) else {}; T = texts(lec); e = None
    for n, f in enumerate(sys.argv[3:]):
        p = os.path.abspath(f); i = int(os.path.basename(p).split('_')[0])
        if p in R or i not in T or 'ة' not in ' '.join(T[i][0]): continue
        if e is None: e = Ear(1)
        y, s = sf.read(p, dtype='float32'); y = y if y.ndim == 1 else y.mean(1)
        try: R[p] = check(T[i], librosa.resample(y, orig_sr=s, target_sr=16000), e) or {'in': [], 'end': [], 'mark': 0.}
        except RuntimeError as x: print('not aligned:', f, str(x)[:80]); continue
        if n % 40 == 0: json.dump(R, open(out, 'w'), ensure_ascii=False)
    json.dump(R, open(out, 'w'), ensure_ascii=False); W = [(os.path.basename(p), *r) for p, v in R.items() for r in v['in']]; bad = [w for w in W if w[3] <= 0]
    print(lec, len(R), 'takes,', len(W), 'words with ة inside a phrase;', len(bad), 'endings lost;', 'gaps of tanween (2, 50, 98 per cent):', np.percentile([w[4] for w in W if w[2] == 'tanween'] or [0], [2, 50, 98]).round().tolist())
    for w in bad: print('lost:', *w)
