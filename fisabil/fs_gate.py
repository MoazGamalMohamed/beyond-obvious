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
WORD_HARD = 1.0         # moaz Dec 21 ("any mistake fix should be a rule and should not be ignored"): this far from
                        # every one of his renderings of the word = "unlike_moaz", a HARD flag (B16 «أهرش» was 1.0, ignored as soft)
WORD_MAX = 0.8          # word distance to his nearest rendering that counts as "not how he says it"
RARE = 0.04             # an outcome seen in fewer than 4% of his vowels of that kind and position
HARAKAT = re.compile("[\u064b-\u0652]")
QKEEP = {"قوة", "قوت", "طاقة", "قطب", "موسيقى", "قانون", "قرن", "قارة"}   # educated words whose q Egyptians keep
QSAY = {"قاهرة", "القاهرة", "قوة", "قوت", "قوتك", "قوتهم", "عمق", "عمقها", "عمقه", "عمقهم", "أعمق", "اعمق", "أعمقش", "مستقيم", "مستقيمة", "المستقيم", "مستقيمين",
        "رقم", "الرقم", "والرقم", "لرقم", "رقمه", "رقمها", "رقمك"}   # + moaz Dec 19: عمق family = q   # words moaz says with a real q
MIN_REF = 2             # a word needs this many of his renderings to be judged against them
_V = lambda x: set(x) <= set("aiu")
EMPH = set("صضطظقخغر"); PHAR = set("عح")


def hear_tf(S, path):
    """hear_t + the time (s) where each symbol starts (wav2vec2 frames are 20 ms)"""
    import torch, soundfile as sf, librosa
    a, sr = sf.read(path, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
    if sr != 16000: a = librosa.resample(a, orig_sr=sr, target_sr=16000)
    x = S.proc(a, sampling_rate=16000, return_tensors="pt")
    with torch.no_grad(): ids = S.model(**x).logits.argmax(-1)[0].tolist()
    out, ts = [], []; prev = None
    for f, i in enumerate(ids):
        s = S.id2[i]
        if i != prev and s not in ("[PAD]", "[UNK]", "<s>", "</s>", "|", "sil"): out.append(s); ts.append(f * 0.02)
        prev = i
    return out, ts


def cut_words(path, words, syms, ts, min_ms=40, brk=()):
    """a word cut in two by DIGITAL silence (exact zeros = our own trims/fades, never the voice): T003 L01 «وخمسة»
    came out «wa | xamsa» with 80 ms of zeros inside it, because the aligner's word times were off and the trim put the
    pause there. Only symbols the alignment tied to a target sound bound a word. Returns [(word index, ms, at s)]."""
    import soundfile as sf
    a, sr = sf.read(path, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
    z = np.abs(a) < 1e-4; runs = []; i = 0; n = len(z)
    while i < n:
        if z[i]:
            j = i
            while j < n and z[j]: j += 1
            if (j - i) / sr * 1000 >= min_ms and i > 0 and j < n: runs.append((i / sr, j / sr))
            i = j
        else: i += 1
    if not runs: return []
    T = _targets(words); heard = SD.parse_heard(" ".join(syms)); path_ = SD.align(T, heard)
    tied = [(ts[hj], T[ti]) for ti, hj in enumerate(path_) if hj is not None]
    out = []
    for s0, s1 in runs:
        before = [t for x, t in tied if x <= s0 + 0.01]; after = [t for x, t in tied if x > s0 + 0.01]   # a stop is stamped inside its hold
        if not before or not after or before[-1]["wi"] != after[0]["wi"]:
            continue                                   # between two words: a pause, judged elsewhere
        wi = after[0]["wi"]
        if wi in brk or wi - 1 in brk:
            continue                                   # at a comma pause the alignment is loose (T005 L2 «كامل،»)
        nxt = after[0]
        if nxt["t"] == "C" and nxt.get("l") in STOPS:
            continue                                   # the hold of a stop (ستة, أغسطس, اعترفت): the voice's own silence
        out.append((nxt["wi"], round((s1 - s0) * 1000), round(s0, 2)))
    return out


STOPS = set("تطدضكقبجأإءؤئآة")


def blips(path, max_ms=40, min_gap_ms=15):
    """a sliver of sound alone between two digital silences = a leftover of a trim or a splice, not speech (T003 L08:
    a 20 ms tick between «اللي» and «اتعرضوا», moaz Dec 17 20:48Z "something after اللي… weird"). [(t0, t1)] in s."""
    import soundfile as sf
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    z = np.abs(a) < 1e-4; d = np.diff(np.r_[0, z.astype(np.int8), 0])
    runs = [(s0, e0) for s0, e0 in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if e0 - s0 >= min_gap_ms / 1000 * sr]
    out = []
    for (s0, e0), (s1, e1) in zip(runs, runs[1:]):
        if 0.002 * sr <= s1 - e0 <= max_ms / 1000 * sr:
            out.append((round(e0 / sr, 3), round(s1 / sr, 3)))
    return out


def run_on_close(path, words, target=0.02):
    """moaz Dec 12 + Dec 17 20:48Z: «اللي» runs straight into the next word. Shrinks the quiet stretch after each
    RUN_ON word (and any sliver of sound stranded inside it) to `target` s, 6 ms crossfade; returns shifted word times."""
    import soundfile as sf
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    h = int(0.005 * sr); e = np.array([np.sqrt((a[k:k + h] ** 2).mean()) for k in range(0, len(a) - h, h)])
    e = e / (np.percentile(e, 95) + 1e-9); cuts = []
    for k, (w, t0, t1) in enumerate(words[:-1]):
        if HARAKAT.sub("", w).strip("،.؟!…:") not in RUN_ON: continue
        lo, hi = int(max(0, t1 - 0.10) / 0.005), int((words[k + 1][1] + 0.10) / 0.005)
        q = e[lo:hi] < 0.20
        best = (0, 0); run = 0
        for i, x in enumerate(q):
            run = run + 1 if x else 0
            if run > best[1] - best[0]: best = (i - run + 1, i + 1)
        # a stranded sliver (< 40 ms) between two quiet stretches belongs to the gap
        i0, i1 = best
        while i1 + 8 < len(q) and q[i1 + 8 - 1] and not q[i1:i1 + 8].all() and q[i1 + 8:i1 + 9].all():
            j = i1 + 8
            while j < len(q) and q[j]: j += 1
            i1 = j
        gap = (i1 - i0) * 0.005
        if gap > target + 0.01:
            cuts.append((int((lo + i0) * h + target / 2 * sr), int((lo + i1) * h - target / 2 * sr)))
    if not cuts: return words
    xf = int(0.006 * sr); out = []; pos = 0
    for c0, c1 in cuts:
        seg = a[pos:c0].copy()
        if out and len(seg) > xf:
            r = np.linspace(0, 1, xf); out[-1][-xf:] = out[-1][-xf:] * (1 - r) + seg[:xf] * r; seg = seg[xf:]
        out.append(seg); pos = c1
    seg = a[pos:].copy()
    if len(seg) > xf:
        r = np.linspace(0, 1, xf); out[-1][-xf:] = out[-1][-xf:] * (1 - r) + seg[:xf] * r; seg = seg[xf:]
    out.append(seg); sf.write(path, np.concatenate(out), sr)
    new = []
    for w in words:
        w = list(w)
        for i in (1, 2):
            w[i] = round(w[i] - sum((c1 - c0 + xf) / sr for c0, c1 in cuts if c0 / sr < w[i]), 3)
        new.append(w)
    return new


def close_cuts(path, cuts, words=None, keep=0.004):   # 10-30 ms still read as «wal xamsa»; 4 ms = «wa xamsa»
    """close each silence that cut a word in two (cut_words) down to `keep` s; the fades on both sides stay, so the
    join is the voice's own two halves meeting. Rewrites the wav; returns the word times shifted to match."""
    import soundfile as sf
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    z = np.abs(a) < 1e-4; drop = []
    for _wi, ms, at in cuts:
        i = int(at * sr); lo = max(1, i - int(0.005 * sr)); need = int(0.8 * ms / 1000 * sr)
        while lo < min(len(z), i + int(0.01 * sr)) and not z[lo:lo + need].all(): lo += 1     # the run itself, not a zero crossing
        if not z[lo:lo + need].all(): continue
        j = lo
        while j < len(z) and z[j]: j += 1
        if (j - lo) / sr > keep: drop.append((lo + int(keep * sr), j))
    if not drop: return words
    keepm = np.ones(len(a), bool)
    for x, y in drop: keepm[x:y] = False
    sf.write(path, a[keepm], sr)
    if not words: return words
    out = []
    for w in words:
        w = list(w)
        for k in (1, 2):
            t = w[k]; w[k] = round(t - sum((y - x) / sr for x, y in drop if x / sr < t), 3)
        out.append(w)
    return out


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


def first_word_alone(S, path, end, extra=0.03):
    """phones of the line's first word heard ALONE (cut at its end, silence around it): inside the whole line the
    listeners repair a clipped count word (Jan 2 2027, cadence listener: P043 L9 «تلاتة:» = "alamat")."""
    import tempfile, numpy as np, soundfile as sf
    a, sr = sf.read(path, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
    z = np.zeros(int(0.3 * sr), "float32")
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        sf.write(f.name, np.r_[z, a[:int((end + extra) * sr)], z], sr)
        return hear_t(S, f.name)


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


# words whose every rendering in the bank is a mis-hearing (wrong or missing consonants): judged by spelling and the word
# listeners only (cadence passed the same spoken word by ear, B31 Jan 2)
BANK_DROP = {"السيراميك"}
BANK_MISHEARD = {
    "وِعِشْرِين": [["w", "aa", "E", "$$", "ii", "m"], ["w", "a", "$", "t", "ii", "n"]],
    "مَحَدِّش": [["m", "a", "H", "a", "dd", "a", "t", "u"], ["w", "a", "H", "a", "dd", "i", "l"]],
}


# --- Jan 2 2027: the gate must be able to pass a PERFECT take. The word bank was written by a listener too, and for some
# words every rendering in it is a mis-hearing (a consonant missing or swapped). Each correct take of such a word failed
# as "unlike_moaz", so the line could never come out clean. Where no rendering is within WORD_MAX of the word's own
# vowelled spelling (eg_lexicon, the spelling the voice is asked to say), that spelling is a reference too, at the SAME
# thresholds. Nothing is loosened for a word whose bank entries carry its own consonants.
_SUN = set("تثدذرزسشصضطظلن")
_LC = {"ب": "b", "ت": "t", "ث": "t", "ج": "g", "ح": "H", "خ": "x", "د": "d", "ذ": "z", "ر": "r", "ز": "z", "س": "s", "ش": "$",
       "ص": "s", "ض": "d", "ط": "t", "ظ": "z", "ع": "E", "غ": "G", "ف": "f", "ق": "<", "ك": "k", "ل": "l", "م": "m", "ن": "n",
       "ه": "h", "و": "w", "ي": "y", "ء": "<", "أ": "<", "إ": "<", "ؤ": "<", "ئ": "<"}
_LV = {"\u064e": "a", "\u0650": "i", "\u064f": "u"}
# the listener's own classes: θ for t (its formal-Arabic bias, also on his clips), j for g, heavy letters are judged by
# fs_sound, doubling by the shadda check, q by the qaf check -> none of them may count twice here
_LN = {"^": "t", "j": "g", "T": "t", "S": "s", "D": "d", "Z": "z", "*": "z", "q": "<", "**": "G"}


def spelled(word):
    """the phones of a fully vowelled word as its spelling says them (classes as in _LN)"""
    un = []
    for ch in word:
        if "\u064b" <= ch <= "\u0652":
            if un: un[-1][1] += ch
        else: un.append([ch, ""])
    out = []; k = 0
    while k < len(un):
        ch, m = un[k]; nx = un[k + 1] if k + 1 < len(un) else None
        v = next((_LV[x] for x in m if x in _LV), None)
        if ch == "ا" and not v and nx and nx[0] == "ل" and (k == 0 or (k == 1 and un[0][0] in "وبلف")):
            if k == 0: out.append("i")
            z = un[k + 2] if k + 2 < len(un) else None
            if not (z and "\u0651" in z[1] and z[0] in _SUN): out.append("l")
            k += 2; continue
        if ch in "اى":
            if v: out += ["<", v]
            elif out and out[-1] == "a": out[-1] = "aa"
            elif k: out.append("aa")
        elif ch == "آ": out += ["<", "aa"]
        elif ch == "ة":
            if out and out[-1] not in ("a", "aa"): out.append("a")
        elif ch in "وي" and not v and "\u0651" not in m and out and out[-1] == ("u" if ch == "و" else "i"): out[-1] *= 2
        elif ch in _LC:
            out.append(_LC[ch])
            if v: out.append(v)
        k += 1
    return out


def spoken(word):
    """spelled(), plus what every Egyptian speaker does and the listener may write either way: only the stressed long vowel
    stays long, so a long vowel BEFORE the last one may be short (تلاتين = talatiin, جناحات = ginaHaat) and a word-final one
    is short; «-iyy-» / «-uww-» come out as ii y / uu w (عربية); the article's own vowel is not judged (il / l / al). The
    stressed vowel itself must stay long."""
    sp = spelled(word); lg = [i for i, x in enumerate(sp) if x in ("aa", "ii", "uu")]; outs = []
    fin = [i for i in lg if i == len(sp) - 1]; core = [i for i in lg if i not in fin]
    shut = [i for i in core if i + 2 < len(sp) and not _V(sp[i + 1]) and not _V(sp[i + 2])]   # before two consonants:
    free = sorted(set(core[:-1]) | set(shut))                                                # محافظة = muHafZa, عايزة = Eayza
    gem = [i for i in range(len(sp) - 1) if (sp[i], sp[i + 1]) in (("i", "y"), ("u", "w"))] if re.search("[\u064a\u0648][\u064e-\u0650]?\u0651", word) else []
    for m in range(1 << len(free)):
        for cut in ((False, True) if fin else (False,)):
            for g in ((False, True) if gem else (False,)):
                v = list(sp)
                for b, i in enumerate(free):
                    if m >> b & 1: v[i] = v[i][0]
                if cut: v[-1] = v[-1][0]
                if g:
                    for i in gem: v[i] *= 2
                outs.append(v)
                if v[:2] == ["i", "l"]: outs += [v[1:], ["a"] + v[1:]]
    return outs


def listened(syms):
    """a listener's phones in the same classes (doubled consonants single, heavy = light, θ = t, j = g)"""
    out = []
    for x in vsig(syms):
        if _V(x): out.append(x); continue
        x = _LN.get(x, x)
        if len(x) == 2 and x[0] == x[1]: x = _LN.get(x[0], x[0])
        out.append(x)
    return out


def same_consonants(r, sp):
    """does a bank rendering carry exactly the word's own consonants, in order (hamza/w/y free)?"""
    bare = lambda v: [x for x in v if not _V(x) and x not in ("<", "w", "y")]
    return bare(listened(r)) == bare(sp)


class Native:
    """moaz's reading as the standard: word renderings + vowel outcome statistics (private, never in the repo)"""
    def __init__(self):
        self.bank = json.load(open(os.path.join(PRIV, "wordbank.json")))
        # Dec 29: renderings that are the listener's mis-hearings of his recordings, not his reading (wrong or missing
        # consonants): «وعشرين» heard [w aa E $$ ii m] / [w a $ t ii n], «محدش» [.. dd a t u] / [w a H a dd i l],
        # one «تجربة» run on over a whole sentence. They failed every correct take as "unlike_moaz".
        for w in [w for w in self.bank if HARAKAT.sub("", w) in BANK_DROP]: del self.bank[w]
        for w, bad in BANK_MISHEARD.items():
            if w in self.bank: self.bank[w] = [r for r in self.bank[w] if r not in bad]
        self.tab = {}
        for k, v in json.load(open(os.path.join(PRIV, "conf_moaz.json"))).items():
            self.tab[tuple(json.loads(k))] = {(tuple(json.loads(o)) if o != '"drop"' else "drop"): c for o, c in v.items()}
        self._p = {}

    def spelling_ref(self, w):
        """the word as its spelling is spoken, a reference only when none of his renderings could accept it (else None)"""
        if not hasattr(self, "_sp"): self._sp = {}
        if w not in self._sp:
            rs = self.bank.get(w, []); sps = [x for x in spoken(w) if x]
            ok = len(rs) < MIN_REF or not sps or any(dist(x, listened(r)) < WORD_MAX and same_consonants(r, sps[0]) for r in rs for x in sps)
            self._sp[w] = None if ok else sps
        return self._sp[w]

    def refs(self, w):
        """his renderings of a word. Jan 2 2027 (B45 L1 «ودنِك»): he reads as a man speaking to a man, so the bank has only
        «wadnak»; the script's «-ِك» is said to Mariam. His own stem with the ending the script asks for is a reference
        too, else every right «-ik» fails as "unlike_moaz" and every wrong «-ak» passes."""
        rs = self.bank.get(w, [])
        if w.endswith("\u0650ك"):
            rs = rs + [x for x in ([*r[:-2], "i", "k"] for r in rs if list(r[-2:]) == ["a", "k"]) if x not in rs]
        return rs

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
        core = b.lstrip("وبلف").lstrip("ال")
        if core in QSAY:                       # moaz keeps the q here (his own reading, Dec 12: il-quwwa)
            if not heard_q and per[wi]: fl.append((wi, w, "qaf_soft", "q not heard where moaz keeps it"))
            continue
        if b in EV.QFREE or core in QKEEP: continue
        rs = native.bank.get(w, [])
        if rs and sum(1 for r in rs if any(x in ("q", "qq") for x in r)) * 2 >= len(rs): continue   # he keeps the q in most of his renderings
        if heard_q: fl.append((wi, w, "qaf_hard", f"hard q heard [{' '.join(per[wi])}]"))
    ref = {}
    for wi, w in enumerate(words):
        rs = native.refs(w)
        if len(rs) >= MIN_REF:
            dmin = min(dist(vsig(per[wi]), r) for r in rs)
            sp = native.spelling_ref(w) if dmin >= WORD_MAX else None
            if sp and not same_consonants(per[wi], sp[0]): sp = None      # a consonant missing or swapped is never excused
            if sp: dmin = min([dmin] + [dist(listened(per[wi]), x) for x in sp])
            ref[wi] = dmin
            if dmin >= WORD_MAX:
                best = min(rs, key=lambda r: dist(vsig(per[wi]), r))
                fl.append((wi, w, "unlike_moaz" if dmin >= WORD_HARD else "not_like_moaz", f"said [{' '.join(per[wi])}], he says [{' '.join(best)}] (distance {dmin:.1f})"))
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
    # moaz Dec 17 (P014): loanwords in eg_lexicon.DJ_LOAN («نيجيريا», «الهيدروجين») keep the English-style [dʒ]:
    # there dʒ is REQUIRED, and a plain [g] is the error. Every other ج stays the light Egyptian [g].
    # DJ_SOFT («جركن», moaz Dec 17 23:36Z "fine... try your best to make like G"): dʒ or g, neither flagged.
    try:
        from eg_lexicon import DJ_LOAN
    except Exception:
        DJ_LOAN = set()
    try:
        from eg_lexicon import DJ_SOFT
    except Exception:
        DJ_SOFT = set()
    key = lambda w: HARAKAT.sub("", w).replace("ّ", "")
    dj = [w for w in gw if key(w) in DJ_LOAN]
    soft = [w for w in gw if key(w) in DJ_SOFT]
    nat = [w for w in gw if w not in dj and w not in soft]
    t = ipa.split(); res = []
    ndj = sum(1 for x in t if x.strip("ː") in ("ʒ", "dʒ"))
    if dj and ndj < len(dj):
        res += [(w, "geem", "English-style [dʒ] not heard (like «نيجيريا», moaz Dec 17)") for w in dj]
    out = []
    if nat and ndj > len(dj) + len(soft):
        out.append("thirsty geem [ʒ/dʒ] heard")
    dbl = any(a.strip("ː") == "ɡ" and b.strip("ː") == "ɡ" for a, b in zip(t, t[1:])) or "ɡː" in t
    if nat and dbl and not any("جّ" in w for w in nat): out.append("doubled geem [ɡɡ] heard")
    return res + [(w, "geem", d) for d in out for w in nat]


AKHIR = {"آخر", "وآخر"}     # moaz Dec 17 (P014): «آخر» = alif with fatha (aakhir); the voice said «oxer»


def akhir_flags(words, ipa):
    """[(word, detail)] for each «آخر» whose vowel before خ is not an a-sound on the IPA listener. The k-th خ of the
    line's words is matched to the k-th [x]/[χ] heard; a line where the counts differ is not judged."""
    t = ipa.split(); xs = [i for i, x in enumerate(t) if x.strip("ː") in ("x", "χ")]
    k, out = 0, []
    for w in words:
        b = HARAKAT.sub("", w).replace("ّ", "")
        for ch in b:
            if ch != "خ": continue
            if b in AKHIR or b.replace("أا", "آ") in AKHIR:
                if len(xs) == sum(HARAKAT.sub("", x).count("خ") for x in words) and k < len(xs):
                    i = xs[k] - 1
                    while i >= 0 and t[i].strip("ː") in ("ʔ",): i -= 1
                    v = t[i].strip("ː") if i >= 0 else ""
                    # calibrated on moaz's own reading of «آخر» with this listener (record_dec16: a, a, aː, e, ɛ):
                    # only a back/rounded vowel is the «oxer» he rejected
                    if v in ("o", "ɔ", "u", "ʊ", "ø", "ɒ"):
                        out.append((w, f"vowel before خ heard [{v}] (oxer), not a (aakhir)"))
            k += 1
    return out


RUN_ON = {"اللي", "واللي", "باللي", "للي"}     # words that lean on the next word: no breath, no drag


def run_on_flags(wav, words):
    """moaz (Dec 12): "why there is a pause after اللي". He says «اللي» in ~0.14 s and runs straight into the next
    word; the voice dragged it to 0.20-0.26 s with a 50 ms dip before the next word. words = [[w, t0, t1], ...]."""
    import soundfile as sf
    a, sr = sf.read(wav); a = a.mean(1) if a.ndim > 1 else a
    h = int(0.01 * sr); e = np.array([np.sqrt((a[k:k + h] ** 2).mean()) for k in range(0, len(a) - h, h)])
    e = e / (np.percentile(e, 95) + 1e-9); out = []
    for k, (w, t0, t1) in enumerate(words[:-1]):
        if HARAKAT.sub("", w).strip("،.؟!…:") not in RUN_ON: continue
        lo = e[int(max(0, t1 - 0.10) * 100):int((words[k + 1][1] + 0.10) * 100)] < 0.20
        run = best = 0
        for x in lo:
            run = run + 1 if x else 0; best = max(best, run)
        if t1 - t0 > 0.22 or best >= 6:
            out.append((w, "hesitation", f"«{w}» {t1 - t0:.2f}s, dip {best * 10} ms before the next word (he: ~0.14 s, no dip)"))
    return out


def run_on_fix(wav, words, target=0.18, max_rate=1.4):   # Dec 14: 0.15/1.6 made «اللي» sound rushed
    """shorten a dragged «اللي» to moaz's pace: time-compress only that word (ffmpeg atempo, pitch kept), splice with
    8 ms crossfades; returns the new word times. The checks run on the result."""
    import soundfile as sf, subprocess, tempfile
    a, sr = sf.read(wav); a = a.mean(1) if a.ndim > 1 else a
    words = [list(w) for w in words]; shift = 0.0; out = []; pos = 0; xf = int(0.008 * sr)
    def add(seg):
        nonlocal out
        seg = np.asarray(seg, dtype=np.float64)
        if out and len(out[-1]) > xf and len(seg) > xf:
            r = np.linspace(0, 1, xf); out[-1][-xf:] = out[-1][-xf:] * (1 - r) + seg[:xf] * r; seg = seg[xf:]
        out.append(seg.copy())
    for k, (w, t0, t1) in enumerate(words):
        b = HARAKAT.sub("", w).strip("،.؟!…:")
        if b in RUN_ON and k < len(words) - 1 and t1 - t0 > 0.21:
            rate = min(max_rate, (t1 - t0) / target); i0, i1 = int(t0 * sr), int(t1 * sr)
            with tempfile.TemporaryDirectory() as td:
                sf.write(td + "/i.wav", a[i0:i1], sr)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", td + "/i.wav", "-filter:a", f"atempo={rate:.3f}", td + "/o.wav"], check=True)
                seg, _ = sf.read(td + "/o.wav")
            add(a[pos:i0]); add(seg); pos = i1
            cut = (i1 - i0 - len(seg)) / sr + 2 * xf / sr
            words[k][1] = round(t0 - shift, 3); words[k][2] = round(t1 - shift - cut, 3); shift += cut
        else:
            words[k][1] = round(t0 - shift, 3); words[k][2] = round(t1 - shift, 3)
    if pos == 0: return [list(w) for w in words]
    add(a[pos:]); sf.write(wav, np.concatenate(out), sr)
    return words


def ipa_q_flags(words, ipa):
    """second listener for the hard q: the IPA recogniser hears [q] (بتغرق said with a formal q, missed by the first)"""
    qw = [w for w in words if "ق" in HARAKAT.sub("", w)]
    keep = [w for w in qw if HARAKAT.sub("", w) in EV.QFREE | EV.QREQ or HARAKAT.sub("", w).lstrip("وبلف").lstrip("ال") in QKEEP | QSAY]
    if not qw or keep or "q" not in [x.strip("ː") for x in ipa.split()]: return []
    return [(w, "qaf_hard", "hard q heard (IPA listener)") for w in qw]

def b_release_bursts(path, ws, we, nxt=None):
    """moaz Dec 18 04:31Z (T003 v6): «بالظبط seems that you skipped the baa». A word ending in ب + a stop (ظَبْط, ضَبْط,
    سَبْت, خَبْط) has the ب audible only when it is RELEASED: after the last vowel the high band shows two bursts, the
    b then the stop (B88, A78, U18 takes: a thin b transient, a gap, the ṭ burst). A b held into the stop leaves one
    burst only (T003 v5 and v6 L06, both heard without ب; the phone listener still wrote «b»). Returns the number of
    bursts after the word's last vowel (None when no vowel is found).
    Dec 18 10:xZ CHECK AGAINST MOAZ'S OWN VOICE: his 24 readings of «بالظبط» (native index, Dec 8 + Dec 16
    recordings) give 2 bursts in only 3; 21 give 0 or 1. A rule that refuses his own reading is wrong, so this
    count is an EAR NOTE only (fs_gate_voice ear_note, fs_swap prints it), never a reject."""
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    a, sr = sf.read(path, dtype="float32")
    if a.ndim > 1:
        a = a[:, 0]
    lo = sosfilt(butter(4, 400, "low", fs=sr, output="sos"), a)
    hi = sosfilt(butter(4, 2000, "high", fs=sr, output="sos"), a)
    st = 0.005; n = int(st * sr)
    end = min(len(a) / sr, nxt if nxt else we + 0.25)
    fr = np.arange(ws, end, st)
    if len(fr) < 4:
        return None
    L = np.array([np.sqrt(np.mean(lo[int(c * sr):int(c * sr) + n] ** 2)) for c in fr])
    H = np.array([np.sqrt(np.mean(hi[int(c * sr):int(c * sr) + n] ** 2)) for c in fr])
    vi = np.where((L >= 0.35 * (L.max() + 1e-9)) & (fr <= we + 0.02))[0]
    if not len(vi):
        return None
    tail = H[vi[-1] + 1:]
    if not len(tail):
        return 0
    mx = tail.max() + 1e-9; b = 0; quiet = False
    for h in tail:
        if h < 0.15 * mx:
            quiet = True
        elif h >= 0.4 * mx and quiet:
            b += 1; quiet = False
    return b
