# -*- coding: utf-8 -*-
"""Vowel LENGTH and consonant LENGTH (shadda) on the voice, measured against moaz's own reading (Dec 8).

Why: moaz heard «واحدة» said with a short a (A08, B08: waḥda, not waaḥda) and «حبّاية» without the doubled b
(B07). The phoneme listener cannot hear either: its length marks (ː) vary on the same audio, and it writes one b
for a geminate. Length is TIME, so it is measured as time:

  1 forced alignment: the line's expected phones (from the diacritized script, eg_vowels-style: fatha+ا = long a,
    shadda = doubled consonant) are aligned to the audio with the same wav2vec2 CTC model the listener uses
    (torchaudio.functional.forced_align, the CTC-segmentation method of Kürzinger et al. 2020 / MMS aligner);
  2 every phone gets a duration = onset of the phone to onset of the next one (CTC spikes are narrow, the
    onset-to-onset span is the phone's real extent);
  3 durations are made rate-free: a long vowel is divided by the line's median SHORT vowel, a geminate by the
    line's median single consonant (a slow or fast line keeps the same ratios - the phonology of length is
    relative: a long vowel is ~1.6-2x a short one, a geminate ~1.5-2x a singleton, e.g. Khattab & Al-Tamimi 2014
    on Arabic gemination; Kotby et al. on Egyptian vowel duration);
  4 the same is measured on moaz's reading of the same line; our ratio must reach a share of his (calibrated on
    the cases he heard: see calibrate()).
"""
import json, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = "len1"
FATHA, KASRA, DAMMA, SUKUN, SHADDA = "َ", "ِ", "ُ", "ْ", "ّ"
HAR = {FATHA: "a", KASRA: "i", DAMMA: "u"}
CONS = {"ب": "b", "ت": "t", "ث": "s", "ج": "ɡ", "ح": "ħ", "خ": "x", "د": "d", "ذ": "z", "ر": "r", "ز": "z",
        "س": "s", "ش": "ʃ", "ص": "s", "ض": "d", "ط": "t", "ظ": "z", "ع": "ʕ", "غ": "ɣ", "ف": "f", "ق": "ʔ",
        "ك": "k", "ل": "l", "م": "m", "ن": "n", "ه": "h", "و": "w", "ي": "j", "ء": "ʔ", "أ": "ʔ", "إ": "ʔ",
        "ؤ": "ʔ", "ئ": "ʔ", "آ": "ʔ"}
SUN = set("تثدذرزسشصضطظلن")
# shares of moaz's ratio our voice must reach (calibrate() prints the evidence; see eg_corrections Dec 8)
LONG_MIN = 0.5
LONG_ABS = 1.2
GEM_MIN = 0.45
GEM_ABS = 1.0
HIS_MAX = 4.0
# Two stops with a sukun between them inside a word (ت+ط, ط+ت, د+ض: بِتْطُول, هَتْطُول, وِتْطُول) share one place
# of articulation, so the listener writes one t for both and cannot tell «بتطول» (bitṭūl) from «بطول» (biṭūl).
# Held, the pair is ONE LONG closure (or a released t then ط); said as a single stop the word loses its t
# (moaz, Dec 10: A04 «وهي بتطول» came out «بطول»). Measured as time like a shadda (both stops' frames together,
# divided by the line's mean phone): moaz's reading of بِتْطُول 2.06-3.09 (4 tokens, A04:5, B51:1, B51:2);
# the shipped A04 take he heard as «بطول» 1.25; a single stop is ~1.0-1.3 of the line's mean phone.
CLUSTER_ABS = 1.6
# words moaz himself says with the pair merged (his reading measured below CLUSTER_ABS): not judged
CLUSTER_NATIVE_MERGE = {"هَتْطِير": "moaz A32:2 1.42", "هَتْطِيرِي": "moaz A32:1 0.57"}
_EM = {}


def units(word):
    """diacritized word -> [[ipa, kind]]; kind: V short vowel, VV long vowel, C consonant, CC geminate,
    X = not judged (article, assimilated sun letter, a word edge the aligner cannot place well)."""
    w = word
    out = []
    m = re.match("^([وفبكل]?)([" + FATHA + KASRA + "]?)ال(.)", w)
    if m and len(w) > 4:
        if m.group(1):
            out += [[CONS[m.group(1)], "X"], ["i", "X"]]
        else:
            out.append(["i", "X"])
        if m.group(3) not in SUN:
            out.append(["l", "X"])
        w = w[m.end() - 1:]
        first_sun = m.group(3) in SUN
    else:
        first_sun = False
    chars = list(w)
    for i, ch in enumerate(chars):
        nx = chars[i + 1] if i + 1 < len(chars) else ""
        last = out[-1] if out else None
        if ch in HAR:
            out.append([HAR[ch], "V"])
        elif ch == SHADDA:
            for k in range(len(out) - 1, -1, -1):
                if out[k][1] in ("C", "X") and out[k][0] not in "aiu":
                    if out[k][1] == "C":
                        out[k][1] = "CC"
                    break
        elif ch == SUKUN:
            continue
        elif ch == "ا":
            if i == 0:
                out.append(["i", "X"])                       # hamzat wasl: itnēn
            elif last and last[0] == "a" and last[1] in ("V", "X"):
                last[1] = "VV"
            elif not last or last[0] not in "aiu":
                out.append(["a", "VV"])
        elif ch in ("ى",):
            if not last or last[0] not in "aiu":
                out.append(["a", "X"])
        elif ch == "ة":
            if not last or last[0] not in "aiu":
                out.append(["a", "X"])
        elif ch == "و" and last and last[0] == "u" and nx not in HAR and nx != SHADDA:
            last[1] = "VV"
        elif ch == "ي" and last and last[0] == "i" and nx not in HAR and nx != SHADDA:
            last[1] = "VV"
        elif ch == "ه" and i == len(chars) - 1 and last and last[0] in "aiu":
            continue                                          # ده, عمره: final h not said
        elif ch in CONS:
            out.append([CONS[ch], "X" if (first_sun and i == 0) else "C"])
    if out:                                                   # word-final vowel/consonant: phrase-final
        if out[-1][1] in ("V", "VV"):                         # lengthening makes it unreliable
            out[-1][1] = "X"
    return out


def _model():
    from phonemes import _load
    return _load()


def emissions(path):
    """log-probabilities [T, V] of the CTC model for a wav/flac (20 ms frames), cached per file version."""
    import torch, torchaudio
    st = os.stat(path)
    key = (os.path.abspath(path), st.st_mtime_ns, st.st_size)
    if key in _EM:
        return _EM[key]
    m, inv, blank = _model()
    import soundfile as sf
    a, sr = sf.read(path, dtype="float32")
    a = a.mean(1) if a.ndim > 1 else a
    w = torch.from_numpy(a)
    if sr != 16000:
        w = torchaudio.functional.resample(w, sr, 16000)
    w = (w - w.mean()) / (w.std() + 1e-7)
    with torch.inference_mode():
        lp = torch.log_softmax(m(w[None]).logits[0], -1).cpu()
    if len(_EM) > 32:
        _EM.clear()
    _EM[key] = lp
    return lp


def measure(path, words_diac):
    """align the line's phones to the audio -> [(word index, unit index, ipa, kind, seconds)] for every unit.
    CTC posteriors are 'peaky' (one spike per phone, blanks between), so a plain CTC forced alignment gives
    phone durations of 1-2 frames whatever the length. Here every frame is given to one of the expected phones
    (the blank is left out and the posteriors renormalised over the line's own phones), in order, by Viterbi:
    the frames between two spikes go to the phone whose evidence is stronger there, so a long vowel or a held
    consonant keeps its frames (the blank-free segmentation used for phone durations from CTC models)."""
    m, inv, blank = _model()
    voc = {v: k for k, v in inv.items()}
    seq = [(wi, ui, ipa, kind) for wi, w in enumerate(words_diac) for ui, (ipa, kind) in enumerate(units(w))
           if ipa in voc]
    lp = emissions(path).numpy()
    T, L = lp.shape[0], len(seq)
    if not seq or T < L + 2:
        return []
    ids = sorted({voc[s[2]] for s in seq})
    col = {i: n for n, i in enumerate(ids)}
    sub = lp[:, ids]
    sub = sub - np.logaddexp.reduce(sub, axis=1, keepdims=True)          # renormalise over the line's phones
    E = sub[:, [col[voc[s[2]]] for s in seq]]                            # [T, L]
    # speech span: drop leading/trailing frames where the blank dominates strongly (silence around the line)
    sp = np.where(lp[:, blank] < np.log(0.98))[0]
    t0, t1 = (int(sp[0]), int(sp[-1]) + 1) if len(sp) else (0, T)
    E = E[t0:t1]; T = E.shape[0]
    if T < L:
        return []
    D = np.full((T, L), -np.inf); B = np.zeros((T, L), dtype=np.int8)
    D[0, 0] = E[0, 0]
    for t in range(1, T):
        stay = D[t - 1]
        move = np.concatenate([[-np.inf], D[t - 1, :-1]])
        B[t] = move > stay
        D[t] = np.maximum(stay, move) + E[t]
    k, cnt = L - 1, np.zeros(L, dtype=int)
    for t in range(T - 1, -1, -1):
        cnt[k] += 1
        if t and B[t, k]:
            k -= 1
    return [(s[0], s[1], s[2], s[3], 0.02 * c) for s, c in zip(seq, cnt)]


SON = set("wjlrmn")
PAUSE_NEAR = 0.12      # s: a word next to a pause is not judged (a pause's frames go to its edge phones)


def _paused(word_times, k):
    """True when word k has a pause (> PAUSE_NEAR) right before or after it."""
    if not word_times:
        return False
    before = word_times[k][1] - word_times[k - 1][2] if k > 0 else 0.0
    after = word_times[k + 1][1] - word_times[k][2] if k + 1 < len(word_times) else 0.0
    return before > PAUSE_NEAR or after > PAUSE_NEAR


def ratios(path, words_diac, word_times=None):
    """{(word, unit): (kind, ratio)}: a long vowel (with the glide/sonorant next to it in the same word: the
    boundary between w and aa is not audible, «waa» is measured as one stretch) or a geminate, divided by the
    line's mean phone duration (rate-free). Words next to a pause are left out (see PAUSE_NEAR)."""
    ms = measure(path, words_diac)
    if not ms:
        return {}
    keep = [x for x in ms if not _paused(word_times, x[0])] if word_times else ms
    if len(keep) < 6:
        return {}
    rate = sum(x[4] for x in keep) / len(keep)
    out = {}
    for n, (wi, ui, ipa, k, d) in enumerate(ms):
        if word_times and _paused(word_times, wi):
            continue
        if k == "VV":
            x = d
            if n and ms[n - 1][2] in SON and ms[n - 1][0] == wi:
                x += ms[n - 1][4]
            if n + 1 < len(ms) and ms[n + 1][2] in SON and ms[n + 1][0] == wi:
                x += ms[n + 1][4]
            out[(wi, ui)] = ("VV", x / rate)
        elif k == "CC" and n + 1 < len(ms) and ms[n + 1][0] == wi:     # not word-final (often released short)
            out[(wi, ui)] = ("CC", d / rate)
    return out


def cluster_units(word):
    """unit indexes i where units i and i+1 are the SAME consonant written apart (a sukun between them, no shadda):
    a homorganic pair the phoneme listener hears as one."""
    us = units(word)
    return [i for i in range(len(us) - 1) if us[i][1] == "C" and us[i + 1][1] == "C" and us[i][0] == us[i + 1][0]]


def clusters(path, words_diac):
    """homorganic pairs (cluster_units) said as ONE short consonant -> [(word index, word, problem, ratio)]"""
    want = [(wi, ui) for wi, w in enumerate(words_diac) for ui in cluster_units(w) if w not in CLUSTER_NATIVE_MERGE]
    if not want:
        return []
    ms = measure(path, words_diac)
    if not ms:
        return []
    rate = sum(x[4] for x in ms) / len(ms)
    dur = {(x[0], x[1]): x[4] for x in ms}
    bad = []
    for wi, ui in want:
        r = (dur.get((wi, ui), 0.0) + dur.get((wi, ui + 1), 0.0)) / rate
        if r < CLUSTER_ABS:
            bad.append((wi, words_diac[wi], "two consonants said as one (the t before ط dropped: «بطول» for «بتطول»)",
                        round(r, 2)))
    return bad


def compare(our_wav, our_words, words_diac, his, his_words=None, gate_long=False):
    """long vowels / geminates of our take that are clearly shorter than in moaz's reading of the same line.
    his: his ratios as stored in native/index.json ("timing": {"wi,ui": [kind, ratio]}), or his audio file.
    -> [(word index, word, problem, ours, his)]"""
    ours = ratios(our_wav, words_diac, our_words)
    if isinstance(his, dict):
        his = {tuple(int(x) for x in k.split(",")): (v[0], v[1]) for k, v in his.items()}
    else:
        his = ratios(his, words_diac, his_words)
    bad = []
    for key, (k, r) in ours.items():
        if key not in his or his[key][0] != k:
            continue
        h = his[key][1]
        if h > HIS_MAX:                                      # his phone swallowed a pause: no reference
            continue
        if k == "CC" and r < GEM_MIN * h and r < GEM_ABS:
            bad.append((key[0], words_diac[key[0]], "shadda not held (doubled consonant said single)", round(r, 2), round(h, 2)))
        elif k == "VV" and gate_long and r < LONG_MIN * h and r < LONG_ABS:
            bad.append((key[0], words_diac[key[0]], "long vowel said short", round(r, 2), round(h, 2)))
    return bad
