# -*- coding: utf-8 -*-
"""fs_ear: three independent speech recognisers listen to a take and every script word must be HEARD with the
right consonants.

Why (moaz, Dec 12): the old gate judged vowels from a phoneme model and kept rejecting good takes and passing real
slips. This measures what a listener hears instead:
  W  whisper large-v3-turbo (general Arabic, the old listener)
  E  whisper large-v3-turbo fine-tuned on EGYPTIAN speech (Marwan101, CTranslate2 int8)
  C  wav2vec2-XLSR CTC fine-tuned on Egyptian speech (IbrahimAmin): letter by letter from the sound, no language
     model, so it does not "autocorrect" a mispronounced word into the dictionary word the way Whisper can.
Each transcript is aligned to the script letter by letter (spaces ignored, so «وانت»/«و انت» do not matter).
A script word is CLEAN for a listener when every consonant is there and none is swapped; only the Egyptian
equivalences are free (ق said as a glottal stop, ث/ذ/ظ said t/s, d/z, z/d, hamza seats, ة/ه, ى/ي) and long-vowel
letters (ا و ي) may be missing once (transcribers spell Egyptian by ear). Heavy/light pairs are NOT equivalent:
ص≠س ط≠ت ض≠د ح≠ه ع≠ء خ≠ه ق≠ك, and a missing ت (بتطول -> بطول) is an error.

    python -I fs_ear.py WAV "script text"          # one take
    import fs_ear; ear = fs_ear.Ear(); ear.judge(wav, text)
"""
import os, re, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HAR = re.compile("[ً-ْٰـ]")
NORM = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "ء", "ئ": "ء", "ی": "ي",
                      "ڨ": "ق", "ﻻ": "لا", "ک": "ك"})
VOWEL_LETTERS = set("اويء")            # long-vowel letters + a hamza seat: spelled by ear, never a consonant slip
# (script letter, heard letter) pairs that are the SAME sound in Egyptian speech
EQUIV = {("ق", "ء"), ("ق", "ا"), ("ء", "ا"), ("ء", "ق"),
         ("ث", "ت"), ("ث", "س"), ("ذ", "د"), ("ذ", "ز"), ("ظ", "ض"), ("ظ", "ز"), ("ض", "ظ"),   # ض heard ظ = MSA spelling of the same sound (نضف/نظف)
         ("ه", "ة"), ("ا", "ه"), ("ه", "ا")}   # final -a written ا or ه/ة (برا / بره)
CONS_PAIRS_HEAVY = {("ص", "س"), ("س", "ص"), ("ط", "ت"), ("ت", "ط"), ("ض", "د"), ("د", "ض"), ("ح", "ه"), ("ه", "ح"),
                    ("ع", "ء"), ("ع", "ا"), ("خ", "ه"), ("ق", "ك"), ("ك", "ق"), ("ظ", "ذ")}

MODELS = {
    "E": os.environ.get("FS_EAR_E", "Marwan101/whisper-large-v3-turbo-egyptian-arabic-ct2-int8"),
    "C": os.environ.get("FS_EAR_C", "IbrahimAmin/egyptian-arabic-wav2vec2-xlsr-53"),
}


def norm(s):
    s = HAR.sub("", s).translate(NORM)
    # Dec 17: Egyptian writes ي where MSA puts the hamza seat ئ after a long a («الجزاير» = MSA «الجزائر»): two general
    # Whisper listeners wrote «الجزائر» for a correct «il-gazaayir» (T004 L7, 16/16 takes rejected; the Egyptian
    # listener wrote «الجزاير»). Same word, same sound for this check -> medial ا+ء(ئ) reads as ا+ي.
    s = re.sub(r"اء(?=[\u0621-\u064A])", "اي", s)
    s = re.sub(r"[^ء-ي ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _cost(a, b, final=False):
    if a == b or (a, b) in EQUIV or (final and a == "ت" and b == "ه"):
        return 0.0
    return 1.0


def align(script, heard):
    """letter alignment of script (with word ids) to heard letters; returns per script word: list of errors
    (kind, script_letter, heard_letter)"""
    # Jan 2 2027 (P049 L4): «مِيَّة متر» is SAID «mīt mitr» (the guide asks for it); a listener writing «ميت متر» heard it
    # right. Hundred only (kasra on م), right before the thing counted; water «مَيَّة» + t stays an error.
    if "ميت" in norm(heard).split():
        script = re.sub(r"(?<!\S)مِيَّة(?= (?:متر|كيلو|سنة|ألف|جرام|لتر|مليون|يوم|ساعة|واحد)\b)", "ميت", script)
    sw = norm(script).split()
    s = [(c, wi) for wi, w in enumerate(sw) for c in w]
    h = norm(heard).replace(" ", "")
    n, m = len(s), len(h)
    D = np.zeros((n + 1, m + 1)); B = np.zeros((n + 1, m + 1), np.int8)
    last = {len(s) - 1} | {k for k in range(len(s) - 1) if s[k][1] != s[k + 1][1]}   # last letter of each word
    def dcost(c, k=None):             # script letter not heard (a word-final ه is the -a/-ah ending, a vowel)
        return 0.45 if c in VOWEL_LETTERS or (c == "ه" and k in last) else 1.0
    def icost(c):                     # heard letter not in script
        return 0.45 if c in VOWEL_LETTERS else 0.9
    for i in range(1, n + 1): D[i, 0] = D[i - 1, 0] + dcost(s[i - 1][0], i - 1); B[i, 0] = 1
    for j in range(1, m + 1): D[0, j] = D[0, j - 1] + icost(h[j - 1]); B[0, j] = 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = [D[i - 1, j - 1] + _cost(s[i - 1][0], h[j - 1], i - 1 in last), D[i - 1, j] + dcost(s[i - 1][0], i - 1),
                 D[i, j - 1] + icost(h[j - 1])]
            k = int(np.argmin(c)); D[i, j] = c[k]; B[i, j] = k
    errs = [[] for _ in sw]; i, j = n, m
    while i > 0 or j > 0:
        k = B[i, j] if i > 0 and j > 0 else (1 if i > 0 else 2)
        if k == 0:
            a, b = s[i - 1][0], h[j - 1]
            if _cost(a, b) and not (a == "ت" and b == "ه" and i - 1 in last):   # construct تلتميت written تلتمية
                errs[s[i - 1][1]].append(("swap", a, b))
            i, j = i - 1, j - 1
        elif k == 1:
            c0 = s[i - 1][0]
            errs[s[i - 1][1]].append(("drop", "ا" if (c0 == "ه" and i - 1 in last) else c0, "")); i -= 1
        else:
            wi = s[i][1] if i < n else s[-1][1]     # an extra heard letter belongs to the word it sits in
            if i > 0 and i < n and s[i - 1][1] != s[i][1]:
                wi = s[i - 1][1]
            errs[wi].append(("add", "", h[j - 1])); j -= 1
    return sw, errs


def word_ok(errs):
    """clean = no consonant swapped, dropped or added; at most one long-vowel letter missing/added"""
    cons = [e for e in errs if not ((e[0] in ("drop", "add") and (e[1] or e[2]) in VOWEL_LETTERS)
                                    or (e[0] == "swap" and e[1] in VOWEL_LETTERS and e[2] in VOWEL_LETTERS))]
    v = [e for e in errs if e not in cons]
    # a dropped + an added long-vowel letter is ONE swap (Dec 20: «ويملا» heard «ويملى/ويملي» = final a spelled ى/ي)
    vow = sum(e[0] == "swap" for e in v) + max(sum(e[0] == "drop" for e in v), sum(e[0] == "add" for e in v))
    return not cons and vow <= 1, cons


class Ear:
    def __init__(self, which="WEC"):
        self.which = which; self.m = {}
        if "W" in which:
            sys.path.insert(0, HERE)
            import fisabil_tts as FT
            self.m["W"] = FT.load_listener()
        if "E" in which:
            from faster_whisper import WhisperModel
            from huggingface_hub import snapshot_download
            self.m["E"] = WhisperModel(snapshot_download(MODELS["E"]), device="cpu", compute_type="int8")
        if "C" in which:
            import torch
            from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
            self.proc = Wav2Vec2Processor.from_pretrained(MODELS["C"])
            self.m["C"] = Wav2Vec2ForCTC.from_pretrained(MODELS["C"]).eval()
            self.torch = torch

    @staticmethod
    def load16(path):
        import soundfile as sf
        a, sr = sf.read(path, dtype="float32")
        a = a.mean(1) if a.ndim > 1 else a
        if sr != 16000:
            import librosa
            a = librosa.resample(a, orig_sr=sr, target_sr=16000)
        return a

    def hear(self, path):
        a = self.load16(path); out = {}
        for k in self.which:
            if k in ("W", "E"):
                segs, _ = self.m[k].transcribe(a, language="ar", beam_size=5, condition_on_previous_text=False,
                                               vad_filter=False)
                out[k] = " ".join(s.text.strip() for s in segs)
            else:
                x = self.proc(a, sampling_rate=16000, return_tensors="pt").input_values
                with self.torch.no_grad():
                    ids = self.m["C"](x).logits.argmax(-1)[0]
                out[k] = self.proc.decode(ids)
        return out

    def judge(self, path, text, heard=None):
        """per word: which listeners heard it clean; a word passes when the letter-level listener C hears it clean
        or both Whisper listeners do (see the calibration in FS_EAR.md)"""
        heard = heard or self.hear(path)
        per = {}
        for k, h in heard.items():
            sw, errs = align(text, h)
            per[k] = [word_ok(e) for e in errs]
        words = []
        for wi, w in enumerate(sw):
            ok = {k: per[k][wi][0] for k in per}
            passed = sum(bool(v) for v in ok.values()) >= min(2, len(ok))   # 2 of 3 (Dec 12: «عربيتكك» passed on C alone)
            words.append(dict(w=w, ok=passed, by={k: (v, per[k][wi][1]) for k, v in ok.items()}))
        return dict(heard=heard, words=words, bad=[x["w"] for x in words if not x["ok"]])


if __name__ == "__main__":
    ear = Ear()
    r = ear.judge(sys.argv[1], sys.argv[2])
    print(json.dumps(r, ensure_ascii=False, indent=1))
