# -*- coding: utf-8 -*-
"""fs_gate: ONE verdict for a voice take, measured on the audio (moaz, Dec 12: "one final resolution").

A take passes when ALL of these hold:
  A letters      fs_ear: three speech recognisers (two Egyptian-trained); every script word heard with the right
                 consonants.
  B heavy/light  fs_sound: a phoneme recogniser hears ص ض ط against س د ت (and the reverse).
  C vowels+length  THE EGYPTIAN STANDARD IS MOAZ: each word he has read is compared with how HE said that word, both
                 written by the same phoneme recogniser (so its formal-Arabic bias cancels). Distance >= WORD_MAX =
                 a vowel of another quality or length than any of his renderings. A word he has not read is judged by
                 what his 9,800 read vowels show a native "never" does (outcome seen in < RARE of his vowels in that
                 position) and is listed in `unreferenced` (he reads those words once and they are covered for good).
  D pauses       fs_pause_audit on the take: no audible gap inside a phrase.
  E voice        the locked speaker identity (eg_voicelock via fisabil_tts.full_check).
Noise floor, measured: moaz against his own other readings of a word fails C in 10.5% of words; the shipped voice
against his readings in 12.7%. So several takes are voiced and the one with no flag (or the fewest) is kept.

    python -I fs_gate.py WAV "script text"
"""
import os, sys, json, re, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fs_sound as SD
import eg_vowels as EV

PRIV = os.environ.get("FS_NATIVE_PRIVATE", "/mnt/project-files/studio/fisabil_native_private/")
WORD_MAX = 0.8          # word distance to his nearest rendering that counts as "not how he says it"
RARE = 0.04             # an outcome seen in fewer than 4% of his vowels of that kind and position
HARAKAT = re.compile("[\u064b-\u0652]")
QKEEP = {"قوة", "قوت", "طاقة", "قطب", "موسيقى", "قانون", "قرن", "قارة"}   # educated words whose q Egyptians keep
MIN_REF = 2             # a word needs this many of his renderings to be judged against them
_V = lambda x: set(x) <= set("aiu")
EMPH = set("صضطظقخغر"); PHAR = set("عح")


def hear_t(S, path):
    """phoneme symbols with frame index"""
    import torch, soundfile as sf, librosa
    a, sr = sf.read(path, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
    if sr != 16000: a = librosa.resample(a, orig_sr=sr, target_sr=16000)
    x = S.proc(a, sampling_rate=16000, return_tensors="pt")
    with torch.no_grad(): ids = S.model(**x).logits.argmax(-1)[0].tolist()
    out = []; prev = None
    for f, i in enumerate(ids):
        s = S.id2[i]
        if i != prev and s not in ("[PAD]", "[UNK]", "<s>", "</s>", "|", "sil"): out.append(s)
        prev = i
    return out


def _targets(words):
    T = []
    for wi, w in enumerate(words):
        g = SD.g2p(w); nv = sum(1 for t in g if t["t"] == "V" and not t.get("opt")); vi = 0
        for t in g:
            t["wi"] = wi
            if t["t"] == "V" and not t.get("opt"):
                pos = "final" if t.get("final") else ("first" if vi == 0 else ("last" if vi == nv - 1 else "mid"))
                env = "H" if EMPH & set(w) else ("P" if PHAR & set(w) else "-")
                t["ctx"] = (t["q"], bool(t["long"]), pos, env); vi += 1
            T.append(t)
    return T


def split_words(words, syms):
    """(heard symbols of each word, per-vowel outcomes) through one alignment"""
    T = _targets(words); heard = SD.parse_heard(" ".join(syms)); path = SD.align(T, heard)
    own = [None] * len(heard)
    for ti, hj in enumerate(path):
        if hj is not None: own[hj] = T[ti]["wi"]
    last = None
    for j in range(len(own)):
        if own[j] is None: own[j] = last if last is not None else 0
        last = own[j]
    per = [[] for _ in words]
    for j, wi in enumerate(own): per[wi].append(syms[j])
    obs = []
    for ti, t in enumerate(T):
        if t["t"] != "V" or t.get("opt"): continue
        hj = path[ti]
        obs.append((t, "drop" if hj is None or heard[hj]["t"] != "V" else (heard[hj]["q"], heard[hj]["long"])))
    return per, obs


def vsig(syms):
    return [s.lower() if _V(s.lower()) else s for s in syms]


def dist(a, b):
    """edit distance; another vowel = 1, same vowel other length = 0.8; symbols hanging off an edge ~free"""
    n, m = len(a), len(b); D = np.zeros((n + 1, m + 1)); E = 0.1
    for i in range(1, n + 1): D[i, 0] = D[i - 1, 0] + E
    for j in range(1, m + 1): D[0, j] = D[0, j - 1] + E
    def c(x, y):
        if x == y: return 0
        if _V(x) and _V(y): return 1.0 if x[0] != y[0] else 0.8
        if _V(x) != _V(y): return 1.2
        return 0.2 if (x.lower() == y.lower() or x[0].lower() == y[0].lower()) else 0.6
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            di = E if j == m else (0.8 if _V(a[i - 1]) else 0.5); dj = E if i == n else (0.8 if _V(b[j - 1]) else 0.5)
            D[i, j] = min(D[i - 1, j - 1] + c(a[i - 1], b[j - 1]), D[i - 1, j] + di, D[i, j - 1] + dj)
    return float(D[n, m])


class Native:
    """moaz's reading as the standard: word renderings + vowel outcome statistics (private, never in the repo)"""
    def __init__(self):
        self.bank = json.load(open(os.path.join(PRIV, "wordbank.json")))
        self.tab = {}
        for k, v in json.load(open(os.path.join(PRIV, "conf_moaz.json"))).items():
            self.tab[tuple(json.loads(k))] = {(tuple(json.loads(o)) if o != '"drop"' else "drop"): c for o, c in v.items()}
        self._p = {}

    def prob(self, ctx, o):
        if (ctx, o) in self._p: return self._p[(ctx, o)]
        r = (1.0, 0)
        for b in (ctx, (ctx[0], ctx[1], ctx[2], None), (ctx[0], ctx[1], None, None)):
            cnt = collections.Counter()
            for k, v in self.tab.items():
                if all(x is None or x == y for x, y in zip(b, k)):
                    for oo, c in v.items(): cnt[oo] += c
            n = sum(cnt.values())
            if n >= 60: r = (cnt.get(o, 0) / n, n); break
        self._p[(ctx, o)] = r; return r


def sound_flags(words, syms, native):
    """B + C on one take -> (flags [(wi, word, kind, detail)], unreferenced word indexes)"""
    per, obs = split_words(words, syms); fl = []; unref = []
    for wi, k, d in SD.flags_of(words, " ".join(syms)):
        if k not in ("heavy_light", "light_heavy"): continue
        if k == "heavy_light":
            # the standard is moaz: where this recogniser hears HIS reading of the same word light on that letter in
            # half of his renderings or more (الضغط: his ض is [dd] in 4 of 4), a light hearing is not a slip
            rs = native.bank.get(words[wi], []); hv = SD.HEAVY.get(d[0])
            if len(rs) >= MIN_REF and hv and sum(1 for r in rs if not any(x.strip(hv) == "" for x in r)) * 2 >= len(rs):
                continue
        fl.append((wi, words[wi], k, d))
    # Egyptian ق is a glottal stop. A heard hard [q] is the formal-Arabic sound (تبقى said "tibqa", Dec 12), unless the
    # word keeps its q in Egyptian (eg_vowels.QFREE/QREQ, قوة) or moaz himself says q in one of his renderings of it.
    for wi, w in enumerate(words):
        b = HARAKAT.sub("", w)
        if "ق" not in b: continue
        heard_q = any(x in ("q", "qq") for x in per[wi])
        if b in EV.QREQ:
            if not heard_q and per[wi]: fl.append((wi, w, "qaf_soft", "q not heard where Egyptians keep it"))
            continue
        if b in EV.QFREE or b.lstrip("وبلف").lstrip("ال") in QKEEP: continue
        rs = native.bank.get(w, [])
        if rs and sum(1 for r in rs if any(x in ("q", "qq") for x in r)) * 2 >= len(rs): continue   # he keeps the q in most of his renderings
        if heard_q: fl.append((wi, w, "qaf_hard", f"hard q heard [{' '.join(per[wi])}]"))
    ref = {}
    for wi, w in enumerate(words):
        rs = native.bank.get(w, [])
        if len(rs) >= MIN_REF:
            dmin = min(dist(vsig(per[wi]), r) for r in rs); ref[wi] = dmin
            if dmin >= WORD_MAX:
                best = min(rs, key=lambda r: dist(vsig(per[wi]), r))
                fl.append((wi, w, "not_like_moaz", f"said [{' '.join(per[wi])}], he says [{' '.join(best)}] (distance {dmin:.1f})"))
        else:
            unref.append(wi)
    for t, o in obs:
        if t["wi"] in ref: continue
        p, n = native.prob(t["ctx"], o)
        if p < RARE:
            oo = "dropped" if o == "drop" else o[0] + ("-long" if o[1] else "")
            fl.append((t["wi"], words[t["wi"]], "vowel_rare", f"{t['q']}{'-long' if t['long'] else ''} heard {oo}: {100 * p:.0f}% of his {n}"))
    return fl, unref


def geem_flags(words, ipa):
    """Egyptian ج is the plain light [g] (moaz, Dec 12: "why geem is intense, its a light geem"). Heard on the IPA
    listener (phonemes.py): his own reading gives ɡ every time; the voice slipped to ʒ / dʒ / ɡʒ (the formal
    'thirsty' geem) or a doubled ɡɡ. Line-level: returns [(word, kind, detail)] on every ج-word when one is heard."""
    gw = [w for w in words if "ج" in HARAKAT.sub("", w)]
    if not gw: return []
    t = ipa.split(); out = []
    if any(x.strip("ː") in ("ʒ", "dʒ") for x in t):
        out.append("thirsty geem [ʒ/dʒ] heard")
    dbl = any(a.strip("ː") == "ɡ" and b.strip("ː") == "ɡ" for a, b in zip(t, t[1:])) or "ɡː" in t
    if dbl and not any("جّ" in w for w in gw): out.append("doubled geem [ɡɡ] heard")
    return [(w, "geem", d) for d in out for w in gw]
