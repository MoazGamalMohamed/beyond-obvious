# -*- coding: utf-8 -*-
"""HEAVY-LETTER (emphasis / tafkhiim) check -- what the phoneme model cannot hear.

The wav2vec2 phoneme model has no symbols for emphasis, so ص vs س (تخصري vs تخسري) or the heavy meem of
مَيَّة (water) vs a light one were invisible to the gate (moaz, Dec 7). Emphasis in Arabic is pharyngealization:
the tongue root pulls back, which LOWERS the second formant (F2) of the vowels around the heavy consonant
(classic finding: Card 1983; Jongman et al. 2011, J. Phonetics 39: F2 of /a/ next to an emphatic drops by
several hundred Hz; the same backing spreads over the syllable/word -- "emphasis spread").

So, per line:
  * vowel times come from the wav2vec2 CTC frames (20 ms), aligned to the target words (eg_vowels.align);
  * F2 of every vowel is measured with Praat (parselmouth, Burg formants) in a short window at its centre;
  * a word that must be HEAVY (contains ص ض ط ظ, or is water مَيَّة) passes only if its fatha vowels are backed:
    their F2 relative to the same speaker's plain /a/ (vowels in words with no heavy/back letter, not next to
    a y/w glide) is at or below HEAVY_MAX.
The plain-/a/ reference is the line itself when it has enough plain vowels, else the voice's stored median.
"""
import json, os, re, numpy as np

VERSION = "heavy1"          # bump when the measure or limits change: every take is re-checked
HAR = re.compile("[ً-ْٰ]")
TRUE_EMPH = set("صضطظ")
BACKISH = set("صضطظقخغرعحو")             # letters that back or round a neighbouring /a/ (not a plain reference)
WATER = {"مية", "المية", "والمية", "بالمية", "للمية", "ومية", "بمية", "ميت", "مميت"}
# words moaz marked heavy with no emphatic letter (Dec 14 23:51Z, FS-T001): الكريسماس heavy meem (strict limit),
# افتكرت heavy kaf (the backed fatha of -kar-; normal limit)
HEAVY_HARD = {"الكريسماس", "كريسماس"}
HEAVY_SOFT = set()   # افتكرت removed Dec 15: moaz wants the kasra on ر (iftakarit); those takes never back the fatha
# F2 of a heavy word's most backed fatha / F2 of the same voice's plain /a/ must be at or below these.
# Calibration (Dec 7, all 297 shipped December lines): fatha in real ص/ض/ط/ظ words = 0.64-0.66 x plain (median),
# every water مَيَّة shipped = 0.89-1.13 (moaz: "light meem"), سانتي 1.02-1.09 and تخسري 1.05 (moaz: needs ص);
# the same voice fed bare «مية» gives 0.59-0.81 (heavy). Words moaz or the lexicon marks as hard (water, صانتي,
# تخصري...) use the strict limit; every other ص/ض/ط/ظ word fails only when it is clearly light.
HEAVY_MAX_HARD = float(os.environ.get("FS_HEAVY_MAX_HARD", "0.85"))
HEAVY_MAX = float(os.environ.get("FS_HEAVY_MAX", "0.92"))
# median F2 of plain /a/ (fatha heard as [a]/[ɑ] in words with no heavy/back letter, not next to y/w), per voice,
# measured on the 297 December lines (Mohammed n=120, Mariam n=151). Other voices: measured on the line itself.
VOICE_REF = {"Mohammed": 1494.0, "Mariam": 1884.0}
FEMALE = {"Mariam", "Yasmin", "Salma", "Nour", "Sara"}
GENERIC_REF = {False: 1500.0, True: 1880.0}


def must_be_heavy(word_diac, construct=False):
    b = HAR.sub("", word_diac)
    if b in WATER and "مَ" in word_diac:       # water (fatha on m), never hundreds مِيَّة
        return True
    if b in HEAVY_HARD or b in HEAVY_SOFT:
        return True
    return any(c in TRUE_EMPH for c in b)


def plain_word(word_diac):
    b = HAR.sub("", word_diac)
    return not any(c in BACKISH for c in b)


# ------------------------------------------------------------------ timed phonemes + F2
def timed_heard(wav_path):
    """[(class_tuple, t_centre_s)] in the order eg_vowels.heard_classes produces them."""
    import phonemes as PH, eg_vowels as V
    toks = PH.phones_timed(wav_path)
    out = []
    for tok, t in toks:
        for c in V.heard_classes(tok):
            out.append((c, t))
    return out


def _formants(wav_path, female):
    import parselmouth
    snd = parselmouth.Sound(wav_path)
    if snd.n_channels > 1:
        snd = snd.convert_to_mono()
    return snd.to_formant_burg(time_step=0.005, max_number_of_formants=5,
                               maximum_formant=5500.0 if female else 5000.0, window_length=0.025)


def f2_at(fm, t0, t1):
    ts = np.arange(t0, t1, 0.005)
    v = [fm.get_value_at_time(2, float(t)) for t in ts]
    v = [x for x in v if x == x and 500 < x < 3200]
    return float(np.median(v)) if len(v) >= 2 else None


def vowel_f2(wav_path, words_diac, female, heard_t=None):
    """per target vowel: (word index, vowel class, F2 Hz or None, neighbour consonant classes)."""
    import eg_vowels as V
    heard_t = heard_t if heard_t is not None else timed_heard(wav_path)
    heard = [c for c, _ in heard_t]
    target = []
    for wi, w in enumerate(words_diac):
        for t in V.g2p(w):
            target.append((t[0], t[1], wi))
    _, path = V.align([(a, b) for a, b, _ in target], heard)
    fm = _formants(wav_path, female)
    out = []
    for k, (ti, hj) in enumerate(path):
        if ti is None or hj is None or target[ti][0] != "V" or heard[hj][0] != "V":
            continue
        t = heard_t[hj][1]
        prev_t = heard_t[hj - 1][1] if hj > 0 else t - 0.06
        next_t = heard_t[hj + 1][1] if hj + 1 < len(heard_t) else t + 0.06
        a = max(t - 0.04, (prev_t + t) / 2)
        b = min(t + 0.04, (t + next_t) / 2)
        nb = {target[ti - 1][1] if ti > 0 else "", target[ti + 1][1] if ti + 1 < len(target) else ""}
        out.append((target[ti][2], target[ti][1].strip("*"), heard[hj][1], f2_at(fm, a, b), nb))
    return out


def check_line(wav_path, words_diac, voice, hard=(), heard_t=None):
    """-> (n_bad, [(wi, word, [reason])], info). A word that must be heavy fails when its fatha vowels are not
    backed (F2 ratio above the limit). Words with no measurable fatha (only kasra/damma) are not judged here."""
    female = voice in FEMALE
    v = vowel_f2(wav_path, words_diac, female, heard_t)
    ref = VOICE_REF.get(voice)
    if ref is None:
        plain = [f for wi, cls, hc, f, nb in v if f and cls == "A" and hc in ("A", "O")
                 and plain_word(words_diac[wi]) and not (nb & {"J", "W"})]
        ref = float(np.median(plain)) if len(plain) >= 3 else GENERIC_REF[female]
    hard = set(hard or ())
    bad, info = [], []
    for wi, w in enumerate(words_diac):
        if not must_be_heavy(w):
            continue
        # a fatha heard fronted ([e]/[ɛ]) next to a heavy letter is itself the light pronunciation: it is measured
        fs = [f for i, cls, hc, f, nb in v if i == wi and cls == "A" and hc in ("A", "O", "e", "E") and f]
        if not fs:
            continue
        r = min(fs) / ref                  # the most backed fatha of the word (the heavy letter is at least there)
        lim = HEAVY_MAX_HARD if (wi in hard or HAR.sub("", w) in WATER or HAR.sub("", w) in HEAVY_HARD) else HEAVY_MAX
        info.append((wi, w, round(r, 2), lim))
        if r > lim:
            bad.append((wi, w, [f"said light ({r:.2f} x plain a, needs <= {lim:.2f}): heavy letter not heard"]))
    return len(bad), bad, {"ref": ref, "ratios": info}
