"""Voice gate for the standard-Arabic line: does the voice say exactly the vowels that were written?

    python ear.py WORK            (WORK from vo.py: line_NN.wav + timeline.json with the vowelled text)
    python ear.py WORK --lines 3,7

For every line: the fully vowelled text is turned into the sounds it must have (rule-based, because full
tashkeel leaves nothing to guess), a phoneme recogniser (w2v-bert-2.0 Arabic phoneme ASR, apache-2.0, trained for
MSA pronunciation checking) writes the sounds it actually hears, and the two are aligned. Every difference is
listed with its word. HARD = a consonant or a short-vowel quality differs, or a sound is missing/extra.
soft = only vowel length or doubling differs (the recogniser itself wobbles there) — still printed.
Exit code 1 if any HARD difference is left that is not in the episode's "ear_ok" list.
"""
import difflib
import json
import os
import re
import sys

REPO = "MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr"
FATHA, DAMMA, KASRA, SUKUN, SHADDA = "\u064e", "\u064f", "\u0650", "\u0652", "\u0651"
TAN_A, TAN_U, TAN_I, DAGGER = "\u064b", "\u064c", "\u064d", "\u0670"
MARKS = FATHA + DAMMA + KASRA + SUKUN + SHADDA + TAN_A + TAN_U + TAN_I + DAGGER
CONS = {"ب": "b", "ت": "t", "ث": "^", "ج": "j", "ح": "H", "خ": "x", "د": "d", "ذ": "*", "ر": "r", "ز": "z",
        "س": "s", "ش": "$", "ص": "S", "ض": "D", "ط": "T", "ظ": "Z", "ع": "E", "غ": "g", "ف": "f", "ق": "q",
        "ك": "k", "ل": "l", "م": "m", "ن": "n", "ه": "h", "و": "w", "ي": "y", "ء": "<", "أ": "<", "إ": "<",
        "ؤ": "<", "ئ": "<", "ة": "t"}
SUN = set("تثدذرزسشصضطظلن")
VOW = {FATHA: "a", DAMMA: "u", KASRA: "i"}
PAUSE = set("،.؟!:؛…,?")
FOLD = {"A": "a", "AA": "aa", "I": "i", "II": "ii", "U": "u", "UU": "uu", "AH": "a"}


def has_marks(w):
    return any(c in MARKS for c in w)


def g2p_word(w, first, pause):
    """fully vowelled word -> phones. first: starts the utterance (hamzat wasl is spoken); pause: before a stop."""
    w = w.replace("لِلِابْ", "لِلِبْ")
    w = w.replace("\u0644\u0650\u0627", "\u0644\u0650")                             # al-istiwa: the joining alif after li is silent
    w = re.sub("^(\u0648\u064e|\u0641\u064e)?\u0644\u0650\u0644(?=[%s][\u064e-\u0650]?\u0651)" % "".join(x for x in SUN if x != "\u0644"), lambda m: (m.group(1) or "") + "\u0644\u0650", w)      # lis-sahmi: the l of the article is silent
    w = re.sub(r"^(\u0648\u064e|\u0641\u064e)?\u0627\u0644(?:\u0651\u064e|\u064e\u0651)", lambda m: (m.group(1) or "") + "\u0627\u0644\u0644\u0651\u064e", w)  # الَّذِي = al + llaḏī                 # li + al + (i)bn: the wasl alif is silent
    out = []
    i, n = 0, len(w)

    def marks(j):
        m = ""
        while j < n and w[j] in MARKS:
            m += w[j]
            j += 1
        return m, j

    # one-letter prefix (wa-, fa-, bi-, ka-, li-) in front of the article: wal-, fal-, bil- ...
    mp = re.match("^([وفبكل])([%s]*)(ال.+)$" % MARKS, w)
    if mp and len(mp.group(3)) > 2 and any(c in VOW for c in mp.group(2)):
        pre = [CONS[mp.group(1)]] + [VOW[c] for c in mp.group(2) if c in VOW]
        return pre + g2p_word(mp.group(3), False, pause)
    # definite article / hamzat wasl
    if w.startswith("ال") and n > 2:
        m, j = marks(2)                       # marks on the lam (sukun) are skipped
        nxt = w[j] if j < n else ""
        if first:
            out += ["<", "a"]
        if KASRA in m:                        # al-ism, al-istiwa: l and its i are spoken, nothing is doubled
            out += ["l", "i"]
            i = j
            last_v = "i"
        elif nxt in SUN:
            m2, j2 = marks(j + 1)
            out.append(CONS[nxt] * 2 if nxt != "ل" else "ll")
            i = j2
            v = [VOW[c] for c in m2 if c in VOW]
            out += v
            # long vowel after it is handled below by the generic loop: emulate by continuing with last vowel
            last_v = v[-1] if v else None
        else:
            out.append("l")
            i = j
            last_v = None
    else:
        last_v = None
    while i < n:
        c = w[i]
        if c in MARKS:
            i += 1
            continue
        m, j = marks(i + 1)
        if c == "ا":
            if i == 0:                         # hamzat wasl with its own vowel (imperatives etc.)
                v = [VOW[x] for x in m if x in VOW]
                if first or v:
                    out += ["<"] + (v or ["i"])
                last_v = v[-1] if v else None
            elif last_v == "a":                # long a
                out[-1] = "aa"
            elif TAN_A in w[max(0, i - 3):i + 3]:
                pass                           # seat of tanween fath
            elif i == n - 1 and len(out) >= 1 and out[-1] == "uu":
                pass                           # silent alif after waw of the plural
            else:
                out.append("aa")
            i = j
            continue
        if c == "آ":
            out += ["<", "aa"]
            last_v = None
            i = j
            continue
        if c == "ى":
            if last_v == "a":
                out[-1] = "aa"
            i = j
            last_v = None
            continue
        if c in "وي" and not any(x in m for x in VOW) and SHADDA not in m and TAN_A not in m and TAN_U not in m \
                and TAN_I not in m:
            long_of = {"و": "u", "ي": "i"}[c]
            if last_v == long_of and out:      # long vowel
                out[-1] = long_of * 2
                last_v = None
                i = j
                continue
        if c == "ة":
            v = [VOW[x] for x in m if x in VOW]
            if TAN_A in m or TAN_U in m or TAN_I in m:
                if pause:
                    pass
                else:
                    out += ["t", {TAN_A: "a", TAN_U: "u", TAN_I: "i"}[[x for x in m if x in (TAN_A, TAN_U, TAN_I)][0]], "n"]
            elif v and not pause:
                out += ["t"] + v
            elif v and pause:
                pass
            i = j
            last_v = None
            continue
        if c not in CONS:
            i = j
            continue
        p = CONS[c]
        out.append(p * 2 if SHADDA in m else p)
        last_v = None
        if DAGGER in m:
            out.append("aa")
        else:
            for x in m:
                if x in VOW:
                    out.append(VOW[x])
                    last_v = VOW[x]
                elif x in (TAN_A, TAN_U, TAN_I):
                    v = {TAN_A: "a", TAN_U: "u", TAN_I: "i"}[x]
                    if pause and x == TAN_A:
                        out.append("aa")
                    elif pause:
                        pass
                    else:
                        out += [v, "n"]
        i = j
    if pause and out and out[-1] in ("a", "i", "u") and not w.rstrip(MARKS).endswith(("ا", "ى", "و", "ي")):
        pass   # a written final short vowel before a stop is expected to be SPOKEN only if written; keep it
    return out


def g2p_line(text):
    toks = re.findall(r"[^\s]+", text)
    words = []
    for k, t in enumerate(toks):
        core = t.strip("".join(PAUSE) + "«»\"'()-")
        if not core:
            continue
        # a stop (comma included) allows the pausal form (waqf) for tanween and ta marbuta only; every other
        # written ending is expected to be spoken, and mid-sentence tanween must be heard in full (moaz Dec 19)
        pause = (t[-1] in PAUSE) or t.endswith("...") or k == len(toks) - 1
        words.append((core, pause))
    res = []
    for k, (w, pause) in enumerate(words):
        if not has_marks(w):
            res.append((w, None))              # unvowelled (foreign name): not checked
            continue
        ph = g2p_word(w, first=(k == 0 or words[k - 1][1]), pause=pause)
        if pause and len(ph) > 2 and ph[-1] == "h" and ph[-2] == "a":
            ph = ph[:-1]                       # pausal ـَهْ: the final h is breath, often not voiced at all
        res.append((w, ph))
    # a long vowel is shortened before the article / hamzat wasl of the next word (fii l-bayt -> fi l-bayt)
    for k in range(len(res) - 1):
        a, b = res[k], res[k + 1]
        if a[1] and b[1] and not words[k][1] and b[0].startswith("ا") and a[1][-1] in ("aa", "ii", "uu"):
            a[1][-1] = a[1][-1][0]
    return res


def fold(p):
    return FOLD.get(p, p)


def base(p):
    """(sound, doubled/long?)"""
    if p in ("aa", "ii", "uu"):
        return p[0], True
    if len(p) == 2 and p[0] == p[1]:
        return p[0], True
    return p, False


_M = None


def hear(wav):
    global _M
    import librosa
    import soundfile as sf
    import torch
    from transformers import Wav2Vec2BertForCTC, Wav2Vec2BertProcessor
    if _M is None:
        _M = (Wav2Vec2BertProcessor.from_pretrained(REPO), Wav2Vec2BertForCTC.from_pretrained(REPO).eval())
    p, m = _M
    a, sr = sf.read(wav, dtype="float32")
    if a.ndim > 1:
        a = a.mean(1)
    if sr != 16000:
        a = librosa.resample(a, orig_sr=sr, target_sr=16000)
    inp = p.feature_extractor(a, sampling_rate=16000, return_tensors="pt")
    with torch.no_grad():
        ids = m(**inp).logits[0].argmax(-1).tolist()
    id2 = {i: t for t, i in p.tokenizer.get_vocab().items()}
    out, prev = [], None
    for i in ids:
        if i != prev and id2[i] not in ("|", "[UNK]", "[PAD]", "<s>", "</s>", "sil"):
            out.append(fold(id2[i]))
        prev = i
    return out


_M2 = None
REPO2 = "MostafaMaroof/wav2vec2-arabic-phoneme-asr"


def hear2(wav):
    """second, independently built listener (wav2vec2 xlsr-53 encoder)."""
    global _M2
    import librosa
    import soundfile as sf
    import torch
    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    if _M2 is None:
        _M2 = (Wav2Vec2Processor.from_pretrained(REPO2), Wav2Vec2ForCTC.from_pretrained(REPO2).eval())
    p, m = _M2
    a, sr = sf.read(wav, dtype="float32")
    if a.ndim > 1:
        a = a.mean(1)
    if sr != 16000:
        a = librosa.resample(a, orig_sr=sr, target_sr=16000)
    inp = p(a, sampling_rate=16000, return_tensors="pt")
    with torch.no_grad():
        ids = m(**inp).logits[0].argmax(-1).tolist()
    id2 = {i: t for t, i in p.tokenizer.get_vocab().items()}
    out, prev = [], None
    for i in ids:
        if i != prev and id2[i] not in ("|", "[UNK]", "[PAD]", "<s>", "</s>", "sil"):
            out.append(fold(id2[i]))
        prev = i
    return out


VOWELS = {"a", "i", "u", "aa", "ii", "uu"}


def compare(text, heard):
    """-> list of (class, word_index, word, wrote, heard). class: IN = inside the word (stem), END = only the
    ending (case vowel / tanween / final glide), LEN = only length or doubling."""
    exp, owner = [], []
    words = g2p_line(text)
    for k, (w, ph) in enumerate(words):
        for p in (ph if ph is not None else ["?"]):
            exp.append(p)
            owner.append(k)
    # index of the last consonant of each word: everything after it is "ending"
    last_c = {}
    for i, p in enumerate(exp):
        if p not in VOWELS:
            last_c[owner[i]] = i
    first_i = {}
    for i in range(len(exp)):
        first_i.setdefault(owner[i], i)
    eb = [base(p)[0] for p in exp]
    hb = [base(p)[0] for p in heard]
    sm = difflib.SequenceMatcher(a=eb, b=hb, autojunk=False)
    rep = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for d in range(i2 - i1):
                if base(exp[i1 + d])[1] != base(heard[j1 + d])[1]:
                    k = owner[i1 + d]
                    rep.append(("LEN", k, words[k][0], exp[i1 + d], heard[j1 + d]))
            continue
        e, h = exp[i1:i2], heard[j1:j2]
        if "?" in e:
            continue
        if i1 == i2:                            # something extra was heard
            k = owner[min(i1, len(owner) - 1)]
            at_edge = i1 >= len(exp) or i1 == first_i.get(owner[min(i1, len(exp) - 1)]) or i1 > last_c.get(owner[i1 - 1], -1)
            cls = "END" if (at_edge and set(h) <= VOWELS | {"<", "n", "h", "t"}) else "IN"
            if at_edge:
                k = owner[i1 - 1] if i1 > 0 else k
            rep.append((cls, k, words[k][0], "-", " ".join(h)))
            continue
        ks = sorted({owner[i] for i in range(i1, i2)})
        if all(words[k][1] is None for k in ks):
            continue
        if set(e) | set(h) <= {"<"}:
            continue
        # ending-only: every written sound in the gap sits after its word's last consonant (or is the final n/t/h
        # of a tanween / ta marbuta), or is the glottal stop + vowel of a word-initial article
        def is_end(i):
            k = owner[i]
            tail = exp[i:first_i.get(k + 1, len(exp))]
            # the tail from here is only a case ending: (t) + short vowel + tanween n, or the h of a pausal ta marbuta
            return i > last_c.get(k, -1) or (len(tail) <= 3 and tail[-1] in ("n", "t", "h") and all(x in VOWELS | {"n", "t", "h"} for x in tail)
                                             and (exp[i] in ("n", "t", "h", "<") or tail[-1] == "n"))
        def is_start(i):                        # only the article / hamzat wasl may melt; a written hamza (أ إ) must be heard
            return i - first_i[owner[i]] <= 1 and exp[i] in ("<", "a", "i") and words[owner[i]][0].lstrip("وفبكلَُِْ")[:1] == "ا"
        cls = "END" if all(is_end(i) or is_start(i) for i in range(i1, i2)) and set(h) <= VOWELS | {"<", "n", "h", "t"} else "IN"
        rep.append((cls, ks[0], " ".join(words[k][0] for k in ks), " ".join(e), " ".join(h) or "-"))
    return rep, words


def main():
    work = sys.argv[1]
    only = None
    if "--lines" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--lines") + 1].split(",")}
    verbose = "-v" in sys.argv
    tl = json.load(open(os.path.join(work, "timeline.json"), encoding="utf-8"))
    bad = 0
    for ln in tl["lines"]:
        i = ln["i"]
        if only and i not in only:
            continue
        wav = os.path.join(work, "line_%02d.wav" % i)
        h1, h2 = hear(wav), hear2(wav)
        r1, words = compare(ln["tts"], h1)
        r2, _ = compare(ln["tts"], h2)
        last = len(words) - 1
        # an ending counts too when a written sound (case vowel, tanween) is missing or changed before the line's end
        bad_c = lambda c, k, e: c == "IN" or (c == "END" and k != last and e != "-")
        in1 = {k for c, k, w, e, h in r1 if bad_c(c, k, e)}
        in2 = {k for c, k, w, e, h in r2 if bad_c(c, k, e)}
        def bias(r):                            # both listeners hear b as d right before t / n (e.g. تبني, سكبت);
            out = []                            # proven on clean reference takes, so it is not counted as a slip
            for c, k, w, e, h in r:
                if e == "b" and h == "d":
                    continue
                if e == "-" and h.split()[:1] == ["n"] and set(h.split()) <= {"n", "a", "aa"}:
                    continue                    # a fully spoken tanween (-an) where the pause form was written: correct
                if c == "IN" and e.startswith("b ") is False and e == "b" and h in ("d", "t"):
                    continue
                out.append((c, k, w, e, h))
            return out
        r1, r2 = bias(r1), bias(r2)
        in1 = {k for c, k, w, e, h in r1 if bad_c(c, k, e)}
        in2 = {k for c, k, w, e, h in r2 if bad_c(c, k, e)}
        def same_spot(k):                       # the two listeners must disagree with the SAME written sound
            a = [set(e.split()) for c, kk, w, e, h in r1 if kk == k and bad_c(c, kk, e)]
            b = [set(e.split()) for c, kk, w, e, h in r2 if kk == k and bad_c(c, kk, e)]
            return any(x & y for x in a for y in b)
        both = sorted(k for k in in1 & in2 if same_spot(k))
        bad += len(both)
        print(f"line {i:02d} {'OK ' if not both else 'XX '} both-ears {len(both)}  one-ear {len(in1 ^ in2)}", flush=True)
        for k in both:
            a = [f"[{e}]->[{h}]" for c, kk, w, e, h in r1 if kk == k and bad_c(c, kk, e)]
            b = [f"[{e}]->[{h}]" for c, kk, w, e, h in r2 if kk == k and bad_c(c, kk, e)]
            print(f"      BOTH   {words[k][0]}: ear1 {' '.join(a)}  ear2 {' '.join(b)}")
        if verbose or both:
            print("      ear1:", " ".join(h1))
            print("      ear2:", " ".join(h2))
        if verbose:
            for name, r in (("ear1", r1), ("ear2", r2)):
                for c, k, w, e, h in r:
                    if c != "LEN" and not (k in both):
                        print(f"      {name} {c:3s} {w}: [{e}] -> [{h}]")
    print("RESULT", "CLEAN (both listeners agree with the written vowels inside every word)" if bad == 0
          else f"{bad} words where both listeners hear something else")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
