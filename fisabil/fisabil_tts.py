# -*- coding: utf-8 -*-
"""Automatic EGYPTIAN pronunciation for VoiceTut (round 6) — verified lexicon + word-by-word vowel check.

1) every spoken word must have a VERIFIED Egyptian vocalization in eg_lexicon.LEX (moaz > analyzer > author);
   MSA words are refused (fisabil_masri.lint); unknown words are refused with CALIMA-EGY proposals.
2) the voice gets each word either BARE (its native Egyptian prior, learnt from podcasts) or with FULL
   tashkeel from the lexicon. VoiceTut strips harakat itself, so we call synthesize(normalize=False).
3) each take is checked twice:
     - eg_vowels: wav2vec2 phonemes aligned to the lexicon target; any word with a wrong vowel
       (تُضلم for تِضلم, مِستعمل for مُستعمل, لَفّات for لَفِّت) or a dropped vowel in a minimal pair (نَفْس) FAILS;
     - Whisper: words present (CER on an Egyptian fold + content-word coverage).
4) a word that fails flips its input form for the next take; the best take wins (fewest bad words, then Whisper).
"""
import os, re, shutil
import numpy as np, torchaudio
import fisabil_masri as MS
from eg_lexicon import LEX, AMBIG, ALTS, FIRST_MODE
import eg_lexicon as EL
import native_ref as NREF
from eg_vowels import QFREE, QREQ
import eg_context as EC


def alts(k):
    """spoken-only alternates of a lexicon word: the hand-made ALTS first, then, for a word with ق that Egyptian
    says as a glottal stop (not in QFREE), the same vocalization written with a hamza (ق -> ء / أ): the voice
    otherwise drifts to the MSA /q/ (fixed «دقايق» in round 8). Captions and the checked target never change."""
    a = list(ALTS.get(k, []))
    d = LEX[k][0] if k in LEX else k
    if "ق" in d and re.sub(r"[\u064B-\u0652\u0670]", "", k) not in QFREE | QREQ:   # QREQ: q must stay q
        for h in ("ء", "أ"):
            v = d.replace("ق", h)
            if v not in a:
                a.append(v)
    return a
from eg_vowels import check_line
from phonemes import phones
import eg_emph as EMPH
import eg_voiceid as VID
import eg_voicelock as VL


def heavy_words(text):
    """indexes of words that must be said with a heavy letter (ص ض ط ظ, water مَيَّة), in context."""
    return {i for i, w in enumerate(line_targets(text)[1]) if EMPH.must_be_heavy(w)}


def full_check(wav, targets, strict, hard, cons, breaks, voice):
    """the whole pronunciation listener on one audio file: vowels/consonants/context (eg_vowels, phoneme model)
    + heavy letters (eg_emph, formants). -> (n_bad_words, [(wi, word, reasons)], phones)"""
    ph = phones(wav)
    nbad, rep = check_line(targets, ph, strict, hard, cons, breaks)
    if os.environ.get("FS_HEAVY", "1") != "0" and any(EMPH.must_be_heavy(w) for w in targets):
        _n, erep, _info = EMPH.check_line(wav, targets, voice, hard)
        byw = {wi: (w, list(y)) for wi, w, y in rep}
        for wi, w, y in erep:
            byw.setdefault(wi, (w, []))[1].extend(y)
        rep = [(wi, w, y) for wi, (w, y) in sorted(byw.items())]
        nbad = len(rep)
    if os.environ.get("FS_SHADDA", "1") != "0":                  # held doubled consonants vs moaz's reading
        e = NREF._load()["by_tg"].get(tuple(targets))
        his = (e.get("timing") if "timing" in e else os.path.join(NREF.HERE, e["file"])) if e else None
        if e and not e.get("recovered") and (isinstance(his, dict) or os.path.exists(his)):
            import eg_timing as TM
            byw = {wi: (w, list(y)) for wi, w, y in rep}
            for wi, w, why, r, h in TM.compare(wav, None, targets, his, e["words"]):
                byw.setdefault(wi, (w, []))[1].append(f"{why} ({r} vs moaz {h})")
            rep = [(wi, w, y) for wi, (w, y) in sorted(byw.items())]
            nbad = len(rep)
    if os.environ.get("FS_CLUSTER", "1") != "0":                 # بِتْطُول not «بطول» (moaz, Dec 10: A04)
        import eg_timing as TM
        if any(TM.cluster_units(w) for w in targets):
            byw = {wi: (w, list(y)) for wi, w, y in rep}
            for wi, w, why, r in TM.clusters(wav, targets):
                byw.setdefault(wi, (w, []))[1].append(f"{why} ({r} < {TM.CLUSTER_ABS})")
            rep = [(wi, w, y) for wi, (w, y) in sorted(byw.items())]
            nbad = len(rep)
    if os.environ.get("FS_JEEM", "1") != "0":                    # ج = hard g (A10 «والجيب» said with j, Dec 8)
        jr = NREF.jeem_take(targets, ph)
        if jr:
            byw = {wi: (w, list(y)) for wi, w, y in rep}
            for wi, w, why in jr:
                byw.setdefault(wi, (w, []))[1].append(why)
            rep = [(wi, w, y) for wi, (w, y) in sorted(byw.items())]
            nbad = len(rep)
    if voice and os.environ.get("FS_VOICEID", "1") != "0":      # same speaker through the whole take (eg_voiceid)
        drift = VID.check(wav, voice)
        if drift:
            rep = list(rep) + [(-1, "voice", drift)]
            nbad += 1
    return nbad, rep, ph

HAR = re.compile(r"[ً-ْٰ]")
TOK = re.compile(r"[ء-يً-ْٰ]+")
AR_DIAC = re.compile(r"[ؗ-ًؚ-ْٰـ]")
_FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ئ": "ي", "ؤ": "و", "ة": "ه",
                       "ث": "س", "ذ": "ز", "ظ": "د", "ض": "د", "ق": "ا", "ء": "ا"})


def bare(w):
    return HAR.sub("", w)


def lex_key(tok):
    return tok if tok in LEX else bare(tok)


def _marks(s):
    """[(letter, its marks)] of a (partly) vowelled word"""
    out = []
    for ch in s:
        if HAR.match(ch):
            if out:
                out[-1][1] += ch
        else:
            out.append([ch, ""])
    return out


def mark_conflict(tok):
    """a script word carries marks that its lexicon entry contradicts (Dec 17: «بيغرّق» = he drowns SOMEONE was voiced
    «بِيِغْرَق» = he drowns, because lex_key fell back to the bare word and the writer's shadda was dropped; 46 such
    forms in the scripts: طلّع/طلع, نزّل/نزل, موّت/مات, وصّل/وصل...). Returns the letter that differs, or None."""
    if tok in LEX or not HAR.search(tok) or bare(tok) not in LEX:
        return None
    a, b = _marks(re.sub(r"[^ء-يً-ْ]", "", tok)), _marks(LEX[bare(tok)][0])
    if [x for x, _ in a] != [x for x, _ in b]:
        return None
    for (l, m), (_l, m2) in zip(a, b):
        if not m:
            continue
        if ("ّ" in m) != ("ّ" in m2):
            return l
        v, v2 = m.replace("ّ", ""), m2.replace("ّ", "")
        if v and v != v2 and not (v == "ْ" and not v2):
            return l
    return None


def missing_words(text):
    out = []
    toks = TOK.findall(text)
    for i, t in enumerate(toks):
        k = lex_key(t)
        if bare(t) in EL.BANNED:
            out.append(t + f" (banned: {EL.BANNED[bare(t)]})")
            continue
        if bare(t) in EL.SHORT_NUM and i + 1 < len(toks) and bare(toks[i + 1]) in EL.BIG_NUM:
            out.append(f"{t} {toks[i + 1]} (Egyptian says {EL.SHORT_NUM[bare(t)]} {bare(toks[i + 1])})")
        if k not in LEX:
            out.append(t)
        elif mark_conflict(t):
            out.append(t + f" (its marks on {mark_conflict(t)} differ from the lexicon: add the marked form)")
        elif bare(t) in AMBIG and not HAR.search(t):
            out.append(t + " (ambiguous: write its tashkeel)")
    return out


def ctx_spell(text):
    """moaz Dec 16 (T002): context spellings every script inherits. «تلات» before a word = «تَلَت» (talat ayyaam,
    never tlaat); «ولا» = «وَلَا» (nor, no shadda) unless it is the question «or» (X ولا Y؟, ولا لأ, ولا لسه)."""
    text = re.sub(r"(?<![\u0621-\u064A])(و?)تلات(?=\s+[\u0621-\u064A])", lambda m: m.group(1) + "تَلَت", text)
    def _wala(m):
        rest = text[m.end():]
        q = rest.split("؟")[0] if "؟" in rest else None
        # Jan 2 2027: «من غير جناحات ولا طيارة؟», «ومن غير ولا إجازة؟» = nor, also in a question
        if re.search(r"(?:من غير|مفيش|مافيش|مفيهاش|مالوش|ملهاش)\s[^.؟!…]*$", text[:m.start()]):
            return m.group(1) + "وَلَا"
        if re.match(r"\s*(لأ|لسه)", rest) or (q is not None and "." not in q and "…" not in q
                                              and not re.match(r"\s*(حاجة|حتى)", rest)):
            return m.group(0)
        return m.group(1) + "وَلَا"
    # moaz Dec 16 20:39Z: «شوية هوا» = shuwayyit hawa (construct: the taa is heard); «شوية شوية» stays shuwayya
    # moaz Jan 1 20:08Z (F01): «شوية بشوية» = both ة said as h (shwayya b-shwayya), never t
    # Jan 2 2027: only before a NOUN («شوية هوا»). «أحس شوية من أماكن», «كمان شوية مع…», «بعد شوية هتلاقيها» = shuwayya
    text = re.sub(r"(?<![\u0621-\u064A])(?<!بعد )(?<!قبل )(?<!كمان )شوية(?=\s+(?![وب]?شوية)(?!(?:من|مع|في|على|عن|لحد|لغاية|عشان|لما|بس|"
                  r"كمان|اللي|الأول|لكن|زي|إن|إنه|إنها|لو|صغيرين|صغيرة|بنفسجي)(?![\u0621-\u064A]))(?!ه[تنيا][\u0621-\u064A]{2})[\u0621-\u064A])",
                  "شُوَيِّت", text)
    # moaz Dec 19 01:30Z (B15): past «خد» (he took) = «خَد» (FATHA on خ); «خُد» stays only for the imperative (take!)
    text = re.sub(r"(?<![\u0621-\u064A])((?:مين|هو|اللي|حد|ما|مين اللي)\s+)خد(?![\u0621-\u0652])", lambda m: m.group(1) + "خَد", text)
    # moaz Dec 17 (T003): «على بعد X» = distance, buʕd (damma on ب), not baʕd (after)
    text = re.sub(r"على\s+بعد(?=\s+[\u0621-\u064A])", "على بُعْد", text)
    # moaz Dec 17 15:41Z (T003, replaces his 00:19Z kasra note): «كل اللي» = kull (DAMMA on ك) and the ل of كل
    # must not run into اللي (kul-lilli): fed with a glottal onset «إِللِّي» so the two words stay apart
    text = re.sub(r"(?<![\u0621-\u064A])كل\s+اللي(?![\u0621-\u064A])", "كُلّ إِللِّي", text)
    # moaz Dec 20 01:09Z (film F01): NORTH = «شَمال» (fatha on ش); the left hand stays «شِمال». North = next to
    # another compass point, or «شمال <place>» after في/من/ل.
    if re.search(r"جنوب|الشرق|الغرب|شرق\b|غرب\b", text):
        text = re.sub(r"(?<![\u0621-\u064A])(و?)(ال|لل)شمال(?![\u0621-\u064A\u064B-\u0652])", lambda m: m.group(1) + m.group(2) + "شَّمال", text)
    text = re.sub(r"((?:في|من|على)\s+)شمال(?=\s+ال?[\u0621-\u064A])", lambda m: m.group(1) + "شَمال", text)
    # «فرق الكورة» = teams: «فِرَق» (kasra on ف); «فرق» alone = difference (فَرْق, his Dec 19 note)
    text = re.sub(r"(?<![\u0621-\u064A])فرق(?=\s+(?:ال)?(?:كورة|شغل|عمال|علما|بحث|إنقاذ))", "فِرَق", text)
    # moaz Dec 24 20:23Z (A19 L3 «شبه فروع الشجر»): «شبه X» = looks like X = «شَبَه» (fatha on ش AND ب); each use keeps
    # its own context, so «شبه جزيرة» (peninsula) / «شبه مستحيل» (almost) stay «شِبْه»
    text = re.sub(r"(?<![\u0621-\u064A])(و?)شبه(?=\s+(?!جزيرة|مستحيل|منحرف|متأكد)[\u0621-\u064A])", lambda m: m.group(1) + "شَبَه", text)
    return re.sub(r"(^|(?<=\s))()ولا(?=\s)", _wala, text)


def line_targets(text):
    """(tokens, verified targets IN CONTEXT, construct heads, phrase breaks) of a script line: a construct head
    (eg_context: سرعة الصاروخ) is said and checked in its -it form (سُرْعِت)."""
    text = ctx_spell(text)
    toks = TOK.findall(text)
    tg = [LEX[lex_key(t)][0] for t in toks]
    _t, breaks = EC.split(text)
    cons = EC.construct_set(text) if len(_t) == len(toks) else set()
    for i in cons:
        tg[i] = EC.as_construct(tg[i])
    return toks, tg, cons, breaks


SAY_AS = {}
try:
    import json as _json
    _p = os.path.join(os.environ.get("FS_NATIVE_PRIVATE", "/mnt/project-files/studio/fisabil_native_private/"), "say_as.json")
    if os.path.exists(_p): SAY_AS = _json.load(open(_p, encoding="utf-8"))
except Exception:
    SAY_AS = {}


def build_input(text, modes):
    """modes[i] in {'bare','diac'} per word index -> exact string the voice reads."""
    text = ctx_spell(text)
    cons = line_targets(text)[2]
    # moaz (Dec 8): no pauses between words, only after a full sentence or a question. A … used to be read as a
    # full stop (". "): a pause plus a falling, sentence-final tune in the middle of a sentence. Now it is a comma,
    # and once moaz has read the line, a plain join wherever he runs the words together (native_ref.tts_breaks).
    import native_ref
    nb = native_ref.tts_breaks(text) or []
    parts = text.split("…")
    text = "".join(p + ((nb[k] if k < len(nb) else "، ") if k < len(parts) - 1 else "") for k, p in enumerate(parts))
    text = re.sub(r"،\s*([.؟!])", r"\1", text).replace("؟!", "؟")
    idx = [0]

    def one(m):
        i = idx[0]; idx[0] += 1
        t = m.group(0); k = lex_key(t); diac = LEX[k][0]
        fix = EC.as_construct if i in cons else (lambda x: x)     # construct head: the taa is said (-it)
        mode = modes.get(i, "diac")
        if k in SAY_AS and k not in FIRST_MODE and not mode.startswith("alt"):       # spelling learned from moaz's own rendering (fs_learn)
            return SAY_AS[k] if not HAR.search(SAY_AS[k]) else fix(SAY_AS[k])
        if mode.startswith("alt") and alts(k):
            a = alts(k)[int(mode[3:]) % len(alts(k))]
            if not HAR.search(a):                            # plain spelling, as Egyptians write it: the voice's
                return a                                     # native prior adds the construct -it itself (Dec 7
            return fix(a)                                    # test: «مية البحر» -> mɔyyit il-baḥr, heavy)
        if mode == "bare" and k in FIRST_MODE and FIRST_MODE[k] == "bare":
            return bare(t)                                   # moaz-accepted plain spelling (B03 «المية»), even for AMBIG words
        if bare(t) in AMBIG or mode == "diac":
            return fix(diac)
        if i in cons:
            return bare(fix(diac))
        return bare(diac) if bare(diac).replace("أ", "ا") != bare(t).replace("أ", "ا") else bare(t)
        # (a respelled entry -- تخسري -> تِخْصَرِي, أربعمية -> رُبْعُمِيَّة -- is fed bare in ITS spelling, not the script's)
    return re.sub(r"\s+", " ", TOK.sub(one, text)).strip()


def fold(s):
    s = AR_DIAC.sub("", s).translate(_FOLD)
    s = re.sub(r"[^ء-ي ]", " ", s)
    s = re.sub(r"(.)\1+", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def _lev(a, b):
    m, n = len(a), len(b)
    if not m or not n:
        return max(m, n)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[n]


_STOP = {fold(w) for w in ("لو في من على ما مش ده دي اللي يعني وبس كمان لسه غير بعد يا لا هو هي "
                           "انا احنا كل عن مع ان ايه اه بس دلوقتي وبعدها وبعد").split()}


# Egyptian number words. Whisper writes spoken numbers as digits ("1400"), which fold() drops, so a line with a
# number scored as badly misheard. When Whisper used digits, the number words are left out of this comparison only;
# their pronunciation is still checked vowel by vowel (eg_vowels).
_NUMW = {fold(w) for w in (
    "واحد واحدة اتنين تلات تلاتة أربع أربعة خمس خمسة ست ستة سبع سبعة تمن تمانية تسع تسعة عشر عشرة "
    "حداشر اتناشر تلاتاشر أربعتاشر خمستاشر ستاشر سبعتاشر تمنتاشر تسعتاشر عشرين تلاتين أربعين خمسين ستين "
    "سبعين تمانين تسعين مية ميت ميتين تلتمية ربعمية أربعمية خمسمية ستمية سبعمية تمنمية تسعمية ألف آلاف تلاف "
    "ألفين مليون ملايين مليار مليارات نص ربع تلت المية "
    # the hundreds before a noun or another number end in -it: «تلات تلاف وتمنميت سنة» (Whisper: 3800). The film
    # lines F0100:5/6 were heard right as 4500 / 3800 yet failed on «وخمسميت» / «وتمنميت» missing from this list.
    "تلتميت ربعميت أربعميت خمسميت ستميت سبعميت تمنميت تسعميت").split()}   # fractions + "في المية" (Whisper: 2.5, 1%)


def _drop_numbers(folded):
    return " ".join(w for w in folded.split() if w not in _NUMW and not (w[:1] == "و" and w[1:] in _NUMW))


def _wcer(a, b):
    cer = _lev(a, b) / max(len(a), 1) if a else 1.0
    ci = [w for w in a.split() if len(w) >= 4 and w not in _STOP]
    if ci:
        hv = b.split(); bj = b.replace(" ", "")
        # a content word is heard if Whisper wrote it (±1 letter) or glued it to its neighbour («بيلسعينك»)
        cer += 0.30 * sum(1 for w in ci if not (any(_lev(w, h) <= 1 for h in hv) or w in bj)) / len(ci)
    return cer


def _suffix(s):
    """Egyptian -u pronoun ending: the script writes ـه (تلمسه), Whisper writes ـو / ـوا (تلمسوا). Same sound,
    folded alike on BOTH sides so only real mishearings count."""
    return re.sub(r"(?<=\S)(?:وا|و)(?=\s|$)", "ه", s)


def wscore(intended, heard):
    a, b = _suffix(fold(intended)), _suffix(fold(heard))
    cer = _wcer(a, b)
    if re.search(r"[0-9\u0660-\u0669]", heard or ""):      # Whisper wrote a number as digits: compare once more
        cer = min(cer, _wcer(_drop_numbers(a), _drop_numbers(b)))   # without the number words on both sides
    return cer


# The careful listener (moaz, Dec 7: "I still see some harakat errors… a more careful listen"). Whisper small let
# whole words slip through on a 0.30 x fraction penalty (a re-listen of the 44 December shorts with large-v3-turbo found
# dropped/garbled words such as «تايهة», «الأوكرة», «حتة»->حتي that small had passed). Every take, and again the audio
# that ships, must now be heard by large-v3-turbo with EVERY content word present (unheard() below).
LISTENER_MODEL = os.environ.get("FS_LISTENER", "large-v3-turbo")
# The calibrated listener is int8 on the CPU. On the Kaggle GPU (FS_LISTENER_DEVICE=cuda) the same model screens the
# takes much faster; those takes carry a different tag ("large-v3-turbo@cuda"), so the CPU render job hears every
# line again with the calibrated listener (fs_make rescore + final listen) before anything can ship.
LISTENER_DEVICE = os.environ.get("FS_LISTENER_DEVICE", "cpu")
PH_DEVICE = os.environ.get("FS_PHONEME_DEVICE", "cpu")   # phonemes heard on the GPU are heard again on CPU at render
LISTENER = LISTENER_MODEL if LISTENER_DEVICE == "cpu" else f"{LISTENER_MODEL}@{LISTENER_DEVICE}"


class _TorchWhisper:
    """the same Whisper model through torch (transformers) instead of CTranslate2. Dec 12: on Kaggle's CUDA 13 image
    the ctranslate2 wheel wants CUDA 12 libraries ("libcublas.so.12 is not found"), so the Dec 7-8 GPU waves kept both
    listeners on 4 CPU cores and a short still took an hour. Screening only: the CPU listener hears every kept take
    again (fs_make rescore) before anything can pass the gate."""

    def __init__(self, name, device):
        import torch
        from transformers import WhisperForConditionalGeneration, WhisperProcessor
        rid = name if "/" in name else "openai/whisper-" + name
        self.t, self.dev = torch, device
        self.proc = WhisperProcessor.from_pretrained(rid)
        self.model = WhisperForConditionalGeneration.from_pretrained(rid, torch_dtype=torch.float16).to(device).eval()

    def transcribe(self, audio, language="ar", beam_size=5, **_kw):
        import types
        feats = self.proc(audio, sampling_rate=16000, return_tensors="pt").input_features
        with self.t.inference_mode():
            ids = self.model.generate(feats.to(self.dev, self.t.float16), language=language, task="transcribe",
                                      num_beams=beam_size, max_new_tokens=224)
        return [types.SimpleNamespace(text=self.proc.batch_decode(ids, skip_special_tokens=True)[0])], None


def load_listener():
    if LISTENER_DEVICE != "cpu" and os.environ.get("FS_LISTENER_IMPL", "ct2") == "torch":
        return _TorchWhisper(LISTENER_MODEL, LISTENER_DEVICE)
    from faster_whisper import WhisperModel
    if LISTENER_DEVICE == "cpu":
        return WhisperModel(LISTENER_MODEL, device="cpu", compute_type="int8")
    return WhisperModel(LISTENER_MODEL, device=LISTENER_DEVICE, compute_type="float16")


def _wforms(w):
    """spellings of one word that count as the same word for the presence check: with/without the article or a
    one-letter proclitic, with/without the final vowel letter (Whisper writes الهوى for الهوا, جرح for الجرح, وفي for
    وفيه). Vowels themselves are judged by the phoneme listener, not here."""
    forms = {w}
    for f in list(forms):
        m = re.match(r"^(?:[وفب]?ال|لل)(..+)$", f)
        if m:
            forms.add(m.group(1))
    for f in list(forms):
        if len(f) >= 4 and f[0] in "وفبل":
            forms.add(f[1:])
    for f in list(forms):
        if len(f) >= 4 and f[-1] in "اويه":
            forms.add(f[:-1])
    return forms


_INTERJ = {fold(w) for w in "هاه آه اه أوه هه".split()}     # breath sounds Whisper never writes


# moaz, Dec 10: A04 «وهي بتطول» came out «بطول». The listener heard it too (Whisper wrote «بطول»; A07 «هطول»,
# «والطول»; B51 «بالطول»), while on moaz's own reading it writes the t every time (بتطول x4, وتطول x2, بتطلع, هتطيري).
# So a script word with ت+ط must come back from the listener WITH the t. Not required where moaz himself merges it
# (his «هتطير», A32:2, heard «هطير»).
TT_MERGE = {"هتطير"}


def unheard(intended, heard):
    """content words of the script that the listener did not hear (±1 letter, ±2 for words of 6+ letters, or glued
    to a neighbour). Function words (_STOP) and, when Whisper wrote digits, the number words are not required."""
    a = fold(intended).split()
    hv = fold(heard or "").split()
    digits = bool(re.search(r"[0-9\u0660-\u0669]", heard or ""))
    bj = "".join(hv)
    hf = set()
    for h in hv + [x + y for x, y in zip(hv, hv[1:])]:
        hf |= _wforms(h)
    out = []
    for w in a:
        wf = _wforms(w)
        if len(w) < 3 or w in _STOP or w in _INTERJ or (digits and any(f in _NUMW or (f[:1] == "و" and f[1:] in _NUMW) for f in wf)):
            continue
        tol = 1 if len(w) <= 5 else 2
        if "تط" in w and w not in TT_MERGE:              # the t before ط must be heard (A04 «بتطول» heard «بطول»)
            if not any("تط" in h and _lev(f, h) <= tol for f in wf for h in hf):
                out.append(w)
            continue
        if any(f in bj for f in wf if len(f) >= 3) or any(_lev(f, h) <= tol for f in wf for h in hf):
            continue
        out.append(w)
    return out


def hear(whisper, wav_path):
    wav, s = torchaudio.load(wav_path)
    if s != 16000:
        wav = torchaudio.functional.resample(wav, s, 16000)
    segs, _ = whisper.transcribe(wav.mean(0).numpy().astype(np.float32), language="ar", beam_size=5)
    return " ".join(x.text.strip() for x in segs)


# FAST LANE (moaz, Dec 12: "this arabic part is taking forever ... make it more efficient, easy to produce").
# Measured on moaz's OWN reading of 999 script lines (native/index.json, checker run with no waivers): with every word
# strict ("all") the vowel checker flags 28% of his words and rejects 88% of his lines; with only his corrected words
# and the minimal pairs strict ("moaz") it flags 6.9% of his words. A rule that a native fails nine lines in ten
# cannot decide a take: under "all" a line needed 6.4 takes on average, 23% of lines failed all 36 takes on the GPU
# waves (most on "dropped vowel" / "vowel swapped") and 129 rewords were committed in six days, while moaz still
# heard mistakes afterwards. So from Dec 12 a dropped / extra / unclear short vowel BLOCKS a take only on a word moaz
# corrected or a minimal pair (hard_set); on every other word it RANKS the passing takes (fewest such flags wins,
# synth_best "soft"). Everything else blocks on every word as before: a word the listener does not hear, a clear
# vowel swap, ال dropped, the construct -it, MSA ق, th/dh, heavy letters, t+ط, shadda and ج against moaz's reading,
# the voice lock and the pauses. FS_STRICT=all brings the old gate back.
STRICT_DEFAULT = "moaz"
# words moaz reported by ear whose lexicon entry carries another source: strict as before (every vowel), so nothing
# he already caught can come back through the fast lane. Add a word here (or give it source "moaz") on every report.
MOAZ_HEARD = set("""سايل الباليه حرارة قبل حباية واحدة تمانية بتطول تطلع هتطول وتطول القمر ناحية بسرعة الصاروخ البلحة الناشفة سرعة
ضوافرك الشرق ست شهور بتتاوب آخر عدتني عديتني وعديتني نفسها""".split())


def strict_set(toks):
    """words whose every vowel is checked hard (dropped / extra / unclear = error). Default ALL words: moaz's bar
    is zero harakat slips, and a slip on a non-flagged word (آخُرك) is exactly what got through in round 7."""
    if os.environ.get("FS_STRICT", STRICT_DEFAULT) == "all":
        return set(range(len(toks)))
    return {i for i, t in enumerate(toks) if bare(t) in AMBIG or LEX[lex_key(t)][2] == "moaz"
            or bare(t) in MOAZ_HEARD or lex_key(t) in MOAZ_HEARD}


def hard_set(toks):
    """moaz-corrected words + minimal pairs: no allophone leniency at all."""
    return {i for i, t in enumerate(toks) if bare(t) in AMBIG or LEX[lex_key(t)][2] == "moaz"}


def lex_sig(text, voice=""):
    """fingerprint of the verified vocalization of every word in a line (+ check mode + voice). A take recorded
    against an older lexicon entry no longer matches, so a corrected word can never ship in its old form."""
    import hashlib
    key = "|".join(line_targets(text)[1]) + "#" + os.environ.get("FS_STRICT", "all") + "#" + voice
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]


def vo_gate(ep, meta, voices, wgood=0.25):
    """HARD gate before any render/delivery. Returns {line: reason} for every line that is missing, stale
    (text, voice or lexicon changed since it was recorded) or not clean (pronunciation listener / Whisper)."""
    bad = {}
    byi = {m["i"]: m for m in meta}
    for i, (who, text, _o) in enumerate(ep["lines"]):
        m = byi.get(i)
        miss = missing_words(text)
        if miss:
            bad[i] = f"no verified Egyptian entry for {miss}"
        elif m is None:
            bad[i] = "no voice yet"
        elif m["text"] != text:
            bad[i] = "script line changed"
        elif m.get("voice") != voices[who]:
            bad[i] = f"voice changed ({m.get('voice')} -> {voices[who]})"
        elif m.get("route") == "r5":
            # Dec 13 (moaz: the voice must fix itself): takes from the retrained voice are judged by fs_gate_voice /
            # fs_gate_batch (three listeners, heavy/light, q, geem, SSL vs his reading of the line, voice lock),
            # recorded at install time (fs_gate_install.py). Only the one-speaker check runs again here.
            if not m.get("r5_ok"):
                bad[i] = "r5 checks: " + "; ".join(m.get("r5_flags") or ["not passed"])
            elif os.environ.get("FS_VOICEID", "1") != "0" and _voice_drift(m, voices[who]):
                bad[i] = "final audio: " + "; ".join(_voice_drift(m, voices[who]))
        elif m.get("lexsig") != lex_sig(text, voices[who]):
            bad[i] = "harakat of a word changed in the lexicon since this take (or take predates the gate)"
        elif heavy_words(text) and m.get("heavy") != EMPH.VERSION:
            bad[i] = f"heavy-letter check ({EMPH.VERSION}) not run on this take"
        elif m["nbad"]:
            bad[i] = f"pronunciation: {m['bad']}"
        elif m["score"] > wgood:
            bad[i] = f"words unclear (Whisper {m['score']})"
        elif m.get("listener") != LISTENER:
            bad[i] = f"not yet heard by the careful listener ({LISTENER})"
        elif m.get("phones_dev", PH_DEVICE) != PH_DEVICE:
            bad[i] = f"phonemes heard on {m['phones_dev']}, not yet on {PH_DEVICE}"
        elif m.get("unheard"):
            bad[i] = "word(s) not heard clearly: " + ", ".join(m["unheard"])
        elif m.get("nbad_final", 1):
            bad[i] = "final (tightened/livened) audio not verified" if "nbad_final" not in m else \
                     f"pronunciation after tightening: {m.get('bad_final')}"
        elif heavy_words(text) and m.get("heavy_final") != EMPH.VERSION:
            bad[i] = f"final (tightened/livened) audio not verified (heavy-letter check {EMPH.VERSION} not run on it)"
        elif m.get("listener_final") != LISTENER:
            bad[i] = "final (tightened/livened) audio not verified (careful listener not run on it)"
        elif m.get("unheard_final") or m.get("score_final", 1) > wgood:
            bad[i] = "final audio: word(s) not heard clearly: " + ", ".join(m.get("unheard_final") or []) + \
                     f" (Whisper {m.get('score_final')})"
        elif "pauses_final" not in m:
            bad[i] = "final (tightened/livened) audio not verified (pause audit not run)"
        elif m["pauses_final"]:
            bad[i] = "pause problem: " + "; ".join(
                f"{p.get('kind', 'gap')} {p['gap']} s after «{p['after']}»" for p in m["pauses_final"])
        elif os.environ.get("FS_VOICEID", "1") != "0" and _voice_drift(m, voices[who]):
            bad[i] = "final audio: " + "; ".join(_voice_drift(m, voices[who]))
        elif native_required(ep.get("code", "")) and NREF.entry(text) is None and NREF.uncovered(text):
            bad[i] = "native reference missing (moaz has not read " + "، ".join(NREF.uncovered(text)) + ")"
        elif NREF.entry(text) is not None and m.get("native_final") != NREF.VERSION:
            bad[i] = "final audio: not yet compared with moaz's reading"
        elif NREF.entry(text) is not None and m.get("native_bad"):
            bad[i] = "final audio: differs from moaz's reading: " + "; ".join(m["native_bad"])
    return bad


# moaz, Dec 8: "at least next batch should be with zero errors ... verify everything using natives". From January
# (code 26 on) a short verifies only when every line matches moaz's own reading of it (native_ref). December codes
# can be added here once he has read them (FS_NATIVE_REQUIRED=FS-A07,FS-B07 or "all").
NATIVE_FROM = 26


def native_required(code):
    env = os.environ.get("FS_NATIVE_REQUIRED", "")
    if env == "0":
        return False
    if env == "all" or code in env.split(","):
        return True
    m = re.match(r"FS-[A-Z](\d+)", code or "")
    return bool(m) and int(m.group(1)) >= NATIVE_FROM


def _voice_drift(m, voice):
    """moaz, Dec 7: a third voice on «ست شهور ليل». The shipped audio must stay one speaker (eg_voiceid)."""
    p = m["wav"] if os.path.exists(m["wav"]) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo",
                                                              os.path.basename(m["wav"]))
    if not os.path.exists(p):
        return []
    key = (p, os.path.getmtime(p))
    if key not in _VD:
        _VD[key] = VID.check(p, m.get("voice") or voice)
    return _VD[key]


_VD = {}


def next_mode(m, k):
    """cycle the spoken form of a failing word: diacritized -> bare (native prior) -> spoken alternates (ALTS)."""
    # moaz Dec 17 17:52Z: bare «تسعمية» was read tas-ʕa-miyya (MSA prior) -> the hundreds family is never fed bare
    nobare = bare(k) in AMBIG or bool(re.match(r"^[وبلف]?(تلت|ربع|أربع|اربع|خمس|ست|سبع|تمن|تسع)مي[ةت]$", bare(k)))
    # moaz Dec 17 20:48Z: bare «ومشي» was read wa-masha (MSA) -> the Egyptian CiCi past verbs are never fed bare either
    nobare = nobare or bool(re.match(r"^[وف]?(مشي|نسي|بقي|لقي|جري|صحي|رضي)(ت|تي|نا|تم|وا)?$", bare(k)))
    # moaz Dec 20 ("90 percent is shadda problem, fix this forever"): the bare spelling drops the doubled letter
    # (بيدقوا مسلة شحنا بيزقوه جواه زيك on film F01) -> a word with a shadda in its spoken form is never fed bare
    import fs_word_rules as _WRS
    nobare = nobare or (k in LEX and (_WRS.has_shadda(LEX[k][0]) or LEX[k][2] == "moaz"))   # his rulings never go bare
    seq = ["diac"] + ([] if nobare else ["bare"]) + [f"alt{j}" for j in range(len(alts(k)))]
    return seq[(seq.index(m) + 1) % len(seq)] if m in seq else "diac"


def synth_best(tts, whisper, text, speaker, params, out, n=8, wgood=0.20, log=print, ref=None, min_pass=2):
    """ref=(ref_audio, ref_text): lively reference of the same voice (fs_prosody.lively_ref). Keeps going until
    `min_pass` takes pass the pronunciation + word checks, then keeps the LIVELIEST passing take."""
    import fs_prosody as PR
    probs = MS.lint(text) + [f"no verified Egyptian entry for '{w}'" for w in missing_words(text)]
    if probs:
        raise ValueError("; ".join(probs))
    toks, targets, cons, breaks = line_targets(text)
    ambig = {i for i, t in enumerate(toks) if bare(t) in AMBIG}
    lock = {i for i in ambig if not alts(lex_key(toks[i]))}  # always fed with tashkeel (no safe alternate)
    strict = strict_set(toks) | ambig
    # first input form: tashkeel, except words the voice only says right from another spelling (FIRST_MODE)
    modes = {i: FIRST_MODE.get(lex_key(t), "diac") for i, t in enumerate(toks)}
    cand = []
    import time as _time
    every = set(range(len(toks)))
    for k in range(n):
        say = build_input(text, modes)
        p = f"{out}.c{k}.wav"
        _t0 = _time.time()
        if ref:
            tts.synthesize(say, ref_audio=ref[0], ref_text=ref[1], output=p, params=params, normalize=False)
        else:
            tts.synthesize(say, speaker=speaker, output=p, params=params, normalize=False)
        _t1 = _time.time()
        nbad, rep, ph = full_check(p, targets, strict, hard_set(toks), cons, breaks, speaker)
        # soft flags: what the every-word vowel check would add on the words that are not strict (ranking only)
        blocked = {wi for wi, _w, _y in rep}
        soft = [(w, y) for wi, w, y in check_line(targets, ph, every, hard_set(toks), cons, breaks)[1]
                if wi not in blocked] if strict != every else []
        h = hear(whisper, p); ws = wscore(text, h); uh = unheard(text, h)
        if uh:                                                 # a content word the careful listener did not hear
            ws = max(ws, wgood + 0.01)                         # can never pass, whatever the letter score says
        live = PR.liveliness(p)
        # voice lock (moaz, Dec 9): among the takes that pass, keep the one closest to the LOCKED identity
        ident = VL.score(p, speaker) if nbad == 0 and ws <= wgood else -9.0
        cand.append(dict(path=p, nbad=nbad, rep=rep, ws=ws, heard=h, phones=ph, say=say, live=live, unheard=uh,
                         ident=ident, soft=soft))
        log(f"     take {k + 1}: bad={nbad} {[(w, y) for _i, w, y in rep]} whisper={ws:.3f} unheard={uh} "
            f"lively={live:.1f} soft={len(soft)} | voice {_t1 - _t0:.1f}s checks {_time.time() - _t1:.1f}s")
        if sum(1 for c in cand if c["nbad"] == 0 and c["ws"] <= wgood) >= min_pass:
            break
        if nbad == 0 and ws <= wgood:
            continue                                           # passed: same input again for another (livelier?) take
        badw = {wi for wi, _w, _y in rep}
        if uh:                                                 # an unheard word also gets its next input form
            badw |= {j for j, t in enumerate(toks) if fold(t) in uh}
        for i in badw:                                         # next input form for every failing word
            if i >= 0 and i not in lock:
                modes[i] = next_mode(modes[i], lex_key(toks[i]))
        if k >= 1 and nbad and all(c["nbad"] for c in cand[-2:]):
            for i in badw:                                     # stuck: next take uses the other form for neighbours too
                for j in (i - 1, i + 1):
                    if j in modes and j not in lock:
                        modes[j] = "bare" if modes[j] == "diac" else "diac"
    # passing takes first; then the most surely-its-own-speaker take (identity margin in 0.05 steps), then the
    # liveliest of those (a lively take that drifts was the A02 «ست شهور ليل» failure, Dec 7)
    # Dec 12: before those two, the take with the fewest soft vowel flags (the old every-word rule, now a ranking).
    cand.sort(key=lambda c: (c["nbad"], c["ws"] > wgood,
                             (len(c["soft"]), -round(c["ident"] / 0.05), -c["live"]) if c["ws"] <= wgood
                             else (0, 0, c["ws"])))
    best = cand[0]
    shutil.move(best["path"], out)
    for c in cand[1:]:
        if os.path.exists(c["path"]):
            os.remove(c["path"])
    return dict(path=out, nbad=best["nbad"], rep=best["rep"], score=round(best["ws"], 3), heard=best["heard"],
                unheard=best["unheard"], listener=LISTENER, heavy=EMPH.VERSION,
                phones=best["phones"], spoken=best["say"], tries=len(cand), live=round(best["live"], 1),
                ident=round(best["ident"], 3), lock=VL.VERSION, soft=best["soft"],
                strict=os.environ.get("FS_STRICT", STRICT_DEFAULT),
                **({"phones_dev": PH_DEVICE} if PH_DEVICE != "cpu" else {}))
