# -*- coding: utf-8 -*-
"""fs_sound: the SOUND check that fs_ear (word transcripts) cannot do: short vowels, vowel length, heavy vs light
letters, measured with an Arabic PHONEME recogniser (MostafaMaroof/wav2vec2-arabic-phoneme-asr, built for
mispronunciation detection: it writes a/i/u, long aa/ii/uu, heavy S D T Z against light s d t z, doubled letters).

The STANDARD IS EGYPTIAN (moaz, Dec 12): the target of every word is its Egyptian form from eg_lexicon (ق as a glottal
stop, ج hard g, Egyptian vowels, final long vowels said short), and when moaz has read the line himself, anything the
recogniser also "flags" on HIS reading of that word is how an Egyptian says it, so it is not an error (`native`).

    import fs_sound; S = fs_sound.Sound(); S.check(wav, text)  ->  {"flags": [(word_index, word, kind, detail)], ...}
"""
import os, re, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("FS_SOUND_MODEL", "MostafaMaroof/wav2vec2-arabic-phoneme-asr")
FATHA, KASRA, DAMMA, SUKUN, SHADDA = "َ", "ِ", "ُ", "ْ", "ّ"
HAR = {FATHA: "a", KASRA: "i", DAMMA: "u"}
HEAVY = {"ص": "S", "ض": "D", "ط": "T", "ظ": "Z"}
LIGHT = {"س": "s", "د": "d", "ت": "t", "ز": "z"}
# what each consonant letter may be heard as (Egyptian values included)
CMAP = {"ب": "b", "ت": "t", "ث": "t s ^", "ج": "g j k", "ح": "H", "خ": "x", "د": "d", "ذ": "d z *", "ر": "r", "ز": "z",
        "س": "s", "ش": "$ sh", "ص": "S", "ض": "D", "ط": "T", "ظ": "Z D z", "ع": "E", "غ": "g", "ف": "f v",
        "ق": "< q", "ك": "k", "ل": "l", "م": "m", "ن": "n", "ه": "h", "و": "w", "ي": "y", "ء": "<", "أ": "<",
        "إ": "<", "ئ": "<", "ؤ": "<", "آ": "<"}
HEARD_HEAVY = {"S", "D", "T", "Z"}
HEARD_LIGHT = {"s", "d", "t", "z", "*", "^"}
TWIN = {"S": "s", "D": "d", "T": "t", "Z": "z"}


def g2p(word):
    """diacritized Egyptian word -> target tokens. C: (letter, allowed, emph H/L/None, doubled). V: (quality a/i/u/?,
    long, final). `opt` marks sounds that may be absent (the article, a silent final h)."""
    w = word; toks = []
    m = re.match(r"^([وفبكل]?)([ً-ْ]?)(ال)(.+)$", w)
    if m and len(re.sub("[ً-ْ]", "", m.group(4))) > 1:
        pre, pv, _, rest = m.groups()
        if pre:
            toks.append(dict(t="C", l=pre, ok=set(CMAP[pre].split()), emph=None, opt=False))
            toks.append(dict(t="V", q="?", long=False, opt=True))
        toks.append(dict(t="V", q="?", long=False, opt=True))
        toks.append(dict(t="C", l="ل", ok={"l"}, emph=None, opt=True))
        w = rest
    ch = list(w); i = 0
    while i < len(ch):
        c = ch[i]; nx = ch[i + 1] if i + 1 < len(ch) else ""
        lastv = toks[-1] if toks and toks[-1]["t"] == "V" else None
        if c in HAR:
            toks.append(dict(t="V", q=HAR[c], long=False, opt=False))
        elif c == SHADDA:
            for k in range(len(toks) - 1, -1, -1):
                if toks[k]["t"] == "C": toks[k]["gem"] = True; break
        elif c == SUKUN or c in "ًٌٍٰـ":
            pass
        elif c in "اىآ":
            if c == "آ": toks.append(dict(t="C", l="ء", ok={"<"}, emph=None, opt=True))
            if i == 0 and c == "ا":                      # initial alif: a vowel seat (its haraka follows) / hamza
                toks.append(dict(t="C", l="ء", ok={"<"}, emph=None, opt=True))
                if nx not in HAR: toks.append(dict(t="V", q="?", long=False, opt=True))
            elif lastv is not None and lastv["q"] in ("a", "?"):
                lastv["long"] = True; lastv["q"] = "a"
            else:
                toks.append(dict(t="V", q="a", long=True, opt=False))
        elif c == "ة":
            if lastv is None: toks.append(dict(t="V", q="a", long=False, opt=False))
        elif c == "و" and nx not in HAR and nx != SHADDA and (lastv is not None and lastv["q"] in ("u", "a") or
                                                              (lastv is None and toks and i > 0 and nx != "")):
            if lastv is not None and lastv["q"] == "a":          # -aw- : Egyptian oo (يوم yoom)
                lastv["q"] = "u"; lastv["long"] = True
            elif lastv is not None: lastv["long"] = True
            else: toks.append(dict(t="V", q="u", long=True, opt=False))
        elif c == "ي" and nx not in HAR and nx != SHADDA and (lastv is not None and lastv["q"] in ("i", "a") or
                                                              (lastv is None and toks and i > 0)):
            if lastv is not None and lastv["q"] == "a":          # -ay- : Egyptian ee (بيت beet)
                lastv["q"] = "i"; lastv["long"] = True
            elif lastv is not None: lastv["long"] = True
            else: toks.append(dict(t="V", q="i", long=True, opt=False))
        elif c == "ه" and i == len(ch) - 1 and toks and toks[-1]["t"] == "V":
            toks.append(dict(t="C", l="ه", ok={"h"}, emph=None, opt=True))
        elif c in CMAP:
            toks.append(dict(t="C", l=c, ok=set(CMAP[c].split()), opt=False,
                             emph="H" if c in HEAVY else ("L" if c in LIGHT else None)))
        i += 1
    vs = [t for t in toks if t["t"] == "V"]
    if toks and toks[-1]["t"] == "V":
        toks[-1]["final"] = True                         # Egyptian says a word-final long vowel short
    return toks


def parse_heard(sym):
    out = []
    for s in sym.split():
        if s in ("sil", "|"): continue
        low = s.lower()
        if set(low) <= set("aiu") and len(low) <= 2 and s not in ("AH",):
            out.append(dict(t="V", q=low[0], long=len(s) == 2, back=s[0].isupper(), s=s))
        else:
            base = s[: len(s) // 2] if len(s) % 2 == 0 and s[: len(s) // 2] == s[len(s) // 2:] else s
            out.append(dict(t="C", b=base, gem=base != s, s=s))
    return out


def _sub(t, h):
    if t["t"] != h["t"]:
        return 1.4
    if t["t"] == "V":
        return 0.0 if t["q"] in ("?", h["q"]) else 0.55
    if h["b"] in t["ok"]:
        return 0.0
    if t["emph"] == "H" and h["b"] in HEARD_LIGHT | {"d", "t", "s", "z"}: return 0.35     # the twin: aligned, flagged
    if t["emph"] == "L" and h["b"] in HEARD_HEAVY: return 0.35
    return 0.8


def align(target, heard):
    n, m = len(target), len(heard)
    D = np.zeros((n + 1, m + 1)); B = np.zeros((n + 1, m + 1), np.int8)
    dc = lambda t: 0.15 if t.get("opt") else (0.5 if t["t"] == "V" else 0.9)
    ic = lambda h: 0.5 if h["t"] == "V" else 0.8
    for i in range(1, n + 1): D[i, 0] = D[i - 1, 0] + dc(target[i - 1]); B[i, 0] = 1
    for j in range(1, m + 1): D[0, j] = D[0, j - 1] + ic(heard[j - 1]); B[0, j] = 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = [D[i - 1, j - 1] + _sub(target[i - 1], heard[j - 1]), D[i - 1, j] + dc(target[i - 1]),
                 D[i, j - 1] + ic(heard[j - 1])]
            k = int(np.argmin(c)); D[i, j] = c[k]; B[i, j] = k
    path = [None] * n; i, j = n, m
    while i > 0 or j > 0:
        k = B[i, j] if i > 0 and j > 0 else (1 if i > 0 else 2)
        if k == 0: path[i - 1] = j - 1; i, j = i - 1, j - 1
        elif k == 1: i -= 1
        else: j -= 1
    return path


def flags_of(words_diac, heard_sym):
    """[(word index, kind, detail)] kinds: heavy_light, light_heavy, long_short, short_long, vowel, vowel_drop"""
    target = []
    for wi, w in enumerate(words_diac):
        for t in g2p(w):
            t["wi"] = wi; target.append(t)
    heard = parse_heard(heard_sym); path = align(target, heard); out = []
    for ti, t in enumerate(target):
        if t.get("opt"): continue
        hj = path[ti]; h = heard[hj] if hj is not None else None
        wi = t["wi"]; word = words_diac[wi]
        if t["t"] == "C":
            if h is None or h["t"] != "C": continue
            if t["emph"] == "H" and t["l"] != "ظ" and h["b"] == TWIN[HEAVY[t["l"]]]:
                out.append((wi, "heavy_light", f"{t['l']} heard light [{h['s']}]"))
            elif t["emph"] == "L" and h["b"] in HEARD_HEAVY and TWIN[h["b"]] == LIGHT[t["l"]] \
                    and not any(c in word for c in "صضطظقخغر"):
                out.append((wi, "light_heavy", f"{t['l']} heard heavy [{h['s']}]"))
        else:
            if h is None or h["t"] != "V":
                if not t.get("final"): out.append((wi, "vowel_drop", f"{t['q']} not heard"))
                continue
            if t["q"] != "?" and h["q"] != t["q"]:
                out.append((wi, "vowel", f"{t['q']} heard [{h['s']}]"))
            if t["long"] and not t.get("final") and not h["long"]:
                out.append((wi, "long_short", f"long {t['q']} heard short [{h['s']}]"))
            elif not t["long"] and h["long"] and t["q"] != "?":
                out.append((wi, "short_long", f"short {t['q']} heard long [{h['s']}]"))
    return out


class Sound:
    def __init__(self):
        import torch
        from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
        self.torch = torch
        self.proc = Wav2Vec2Processor.from_pretrained(REPO)
        self.model = Wav2Vec2ForCTC.from_pretrained(REPO).eval()
        self.id2 = {i: t for t, i in self.proc.tokenizer.get_vocab().items()}

    def hear(self, path):
        import soundfile as sf
        a, sr = sf.read(path, dtype="float32")
        a = a.mean(1) if a.ndim > 1 else a
        if sr != 16000:
            import librosa
            a = librosa.resample(a, orig_sr=sr, target_sr=16000)
        x = self.proc(a, sampling_rate=16000, return_tensors="pt")
        with self.torch.no_grad():
            ids = self.model(**x).logits.argmax(-1)[0].tolist()
        out = []; prev = None
        for i in ids:
            if i != prev and self.id2[i] not in ("[PAD]", "[UNK]", "<s>", "</s>", "|"): out.append(self.id2[i])
            prev = i
        return " ".join(out)

    def check(self, path, words_diac, native_sym=None, heard=None):
        """native_sym: the phoneme string of moaz's own reading of the same line; a flag he also gets on the same
        word (same kind) is how an Egyptian says it, so it is dropped"""
        heard = heard or self.hear(path)
        fl = flags_of(words_diac, heard)
        waived = []
        if native_sym:
            nat = {(wi, k) for wi, k, _ in flags_of(words_diac, native_sym)}
            waived = [f for f in fl if (f[0], f[1]) in nat]
            fl = [f for f in fl if (f[0], f[1]) not in nat]
        return dict(heard=heard, flags=[(wi, words_diac[wi], k, d) for wi, k, d in fl],
                    waived=[(wi, words_diac[wi], k, d) for wi, k, d in waived])
