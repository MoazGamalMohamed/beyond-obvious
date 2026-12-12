# -*- coding: utf-8 -*-
"""moaz's own reading of every script line = the NATIVE REFERENCE the voice is held to (moaz, Dec 8: "its easy to
verify everything using natives" ... "send me the full script ... i will read it all and send you the record").

native/index.json (built by fs_native_ref.py ingest) holds, per script line he read: the cut audio
(native/<code>/L<i>.flac), the words with their times, the phonemes the SAME listener hears in his voice
(wav2vec2 espeak), the pause after every word, and the flags the vowel checker raises on HIS reading.

Uses (keyed by the exact line text; a line reworded after his reading falls back to the same WORDS in his other
lines: waive() and uncovered()):
  * waive(words_diac, wi, why)   a flag the checker also raises on moaz's reading of this word is how a native
                                 says it (or a listener artifact on both voices) -> not an error.
  * beats(text, words)           (off: USE_PAUSES) pauses would follow his reading; moaz read fast, so pauses
                                 follow the general rule instead (pause only after a full sentence or question).
  * compare(text, wav, words)    the shipped audio vs his reading, word by word: the phonemes of each word
                                 (comparison-based mispronunciation detection, Lee & Glass 2012: the learner is
                                 judged against a teacher's recording of the same text, not against a model),
                                 and every pause.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.environ.get("FS_NATIVE_DIR", os.path.join(HERE, "native"))
INDEX = os.path.join(DIR, "index.json")
VERSION = "nref3"   # nref2 (Dec 8): + shadda timing vs his reading (eg_timing); nref3: + hard g for ج (A10)
PAUSE = 0.22        # s: a gap after a word in moaz's reading that a listener hears as a pause
RUN_ON = 0.10       # s: below this he ran the two words together
OUR_GAP = 0.16      # s: an audible gap in the voice (fs_pause_audit.MID_MAX)
_IDX = {}
# Differences that hold a line back. Vowel LENGTH from the listener's length marks is not reliable yet: the same
# audio cut and resampled differently gave o vs oː (Dec 8 test), so it is reported (info) but does not gate until
# it is calibrated on moaz's recording against the errors he named (واحدة A08/B08, حباية B07).
# The extra-vowel diff on word slices is info too: word edges from the two aligners differ, so a neighbour's phones
# bleed into the slice (Dec 8 test on identical audio: 3 false diffs in A07). Inserted vowels are judged by the
# checker's sukun rule on our take, waived only where moaz's own reading gets the same flag (waive()).
GATING = set()
# moaz, Dec 8 13:09Z: "no need to take the pauses from me, i was reading fast, just make sure to pause after a
# complete sentence or question". His recording is the reference for WORDS only; pauses follow the general rule
# (fs_pause_audit: a pause after . ؟ !, none inside a sentence, … = a comma-sized beat at most).
USE_PAUSES = False


_HARAKAT = re.compile("[\u064B-\u0652\u0670\u0640]")


def plain(w):
    """a word reduced to its letters (no tashkeel, no punctuation, alef/ya/ta-marbuta folded): the key under which
    a word he read in one line counts for the same word in any other line."""
    w = _HARAKAT.sub("", w)
    w = re.sub("[أإآٱ]", "ا", w).replace("ى", "ي").replace("ة", "ه")
    return re.sub(r"[^\u0621-\u064A]", "", w)


def _load():
    st = os.stat(INDEX).st_mtime_ns if os.path.exists(INDEX) else 0
    if _IDX.get("mt") != st:
        d = json.load(open(INDEX, encoding="utf-8")) if st else {"lines": {}}
        by_word, seen = {}, set()
        for e in d["lines"].values():
            tg = e.get("targets", [])
            for wi, w in enumerate(tg):
                s = by_word.setdefault(w, {"n": 0, "kinds": {}})
                s["n"] += 1
                for k in {_kind(f[1]) for f in e.get("flags", []) if f[0] == wi}:
                    s["kinds"][k] = s["kinds"].get(k, 0) + 1
            seen |= {plain(w) for w in e["text"].split()} - {""}
            seen |= {plain(w) for w in e.get("heard", "").split()} - {""}     # words he said beyond the script
        his_ph = {}                                       # plain word -> his phones of it, every reading
        for e in d["lines"].values():
            hw, hph = e.get("words", []), [tuple(x) for x in e.get("phones", [])]
            if e.get("recovered"):
                continue
            for w, t0, t1 in hw:
                if "ج" in w:
                    his_ph.setdefault(plain(w), []).append(_phones_in(hph, t0, t1))
        _IDX.pop("strict", None)
        _IDX.update(mt=st, d=d, by_text={e["text"]: e for e in d["lines"].values()}, his_jeem=his_ph,
                    by_tg={tuple(e.get("targets", [])): e for e in d["lines"].values()},
                    by_word=by_word, seen=seen)
    return _IDX


def uncovered(text):
    """the words of a line moaz has not read in ANY line ([] = every word of it is in his reading). moaz: "refer to
    this for all words" - a reworded line is covered word by word by the lines he did read."""
    seen = _load()["seen"]
    return [w for w in text.split() if plain(w) and plain(w) not in seen]


def uncovered_strict(text):
    """like uncovered(), but a word counts only if it is in the SCRIPT text of a line he read (not a word Whisper
    heard him add): the ultra-short rule, where every word must have his own reading behind it."""
    ix = _load()
    if "strict" not in ix:
        ix["strict"] = {plain(w) for e in ix["d"]["lines"].values() for w in e["text"].split()} - {""}
    return [w for w in text.split() if plain(w) and plain(w) not in ix["strict"]]


def entry(text):
    """moaz's reading of exactly this line text, or None."""
    return _load()["by_text"].get(text)


def available():
    return len(_load()["d"]["lines"])


def _kind(why):
    if "sukun" in why or why.startswith("extra vowel"):
        return "extra vowel"
    if "->" in why:
        return why.split("->")[0].strip()
    return why.split("(")[0].strip()


PROCLITICS = ("وِ", "وَ", "فَ", "فِ")


def waive(words_diac, wi, why):
    """True when the vowel checker raises the same kind of flag on the same word in moaz's reading of the line.
    For a line he did not read (reworded later), the same word in his other lines decides: waived when he gets
    the same flag on it in at least half of his readings of that word (how he says the word, not a one-off)."""
    d = _load()
    e = d["by_tg"].get(tuple(words_diac))
    if e:
        return any(f[0] == wi and _kind(f[1]) == _kind(why) for f in e.get("flags", []))
    s = d["by_word"].get(words_diac[wi]) if wi < len(words_diac) else None
    if not s and wi < len(words_diac):          # Dec 12: «وِرِجْلَك» is «رِجْلَك» with "and" in front: his reading of the
        for pre in PROCLITICS:                  # bare word decides (he says rig(i)lak with the helping vowel too)
            if words_diac[wi].startswith(pre) and len(words_diac[wi]) > len(pre) + 3:
                s = d["by_word"].get(words_diac[wi][len(pre):])
                if s: break
    return bool(s) and 2 * s["kinds"].get(_kind(why), 0) >= s["n"]


def pauses(text):
    """[gap after each script word] in moaz's reading, or None."""
    e = entry(text)
    return [g for g in e["gaps"]] if USE_PAUSES and e and not e.get("recovered") else None


def beats(text, beats_in):
    """the beat list fs_words uses (word + punctuation after it), adjusted to moaz's reading:
      … where he paused stays a pause, … where he did not becomes an in-phrase join; a word he paused after gets
      a comma-sized beat (a pause is allowed there, never required). Sentence ends (. ؟ !) are kept."""
    g = pauses(text)
    out = []
    for k, b in enumerate(beats_in):
        w = b.rstrip("…،,")
        gap = g[k] if g and k < len(g) else None
        if b.endswith("…"):
            if gap is None:
                out.append(w + "،")             # default (no reading yet): a comma, not a sentence end
            elif gap >= PAUSE:
                out.append(b)
            elif gap >= RUN_ON:
                out.append(w + "،")
            else:
                out.append(w)
        elif gap is not None and gap >= PAUSE and not re.search(r"[.؟!،,]$", b):
            out.append(b + "،")
        else:
            out.append(b)
    return out


def tts_breaks(text):
    """how build_input writes each … of the line for the voice: '، ' where moaz pauses (or no reading yet), ' ' where
    he runs the words together. Returns a list, one entry per … in the line, in order."""
    g = pauses(text)
    if not g:
        return None
    from fs_words import script_beats
    sb = script_beats(text)
    return ["، " if (k < len(g) and g[k] >= RUN_ON) else " " for k, b in enumerate(sb) if b.endswith("…")]


SOFT_J = re.compile(r"^(dʒ|ʒ)")
HARD_G = re.compile(r"^[ɡg]")


def _nsoft(ph):
    return sum(1 for p in ph if SOFT_J.match(p.replace("ː", "")))


def jeem_soft_ok(w):
    """moaz says this ج-word with a soft j himself (a loanword such as جاكيت): in at least half his readings the
    listener hears dʒ/ʒ in it and no hard g."""
    r = _load()["his_jeem"].get(plain(w), [])
    soft = sum(1 for ph in r if _nsoft(ph) and not any(HARD_G.match(p) for p in ph))
    return bool(r) and 2 * soft >= len(r)


def jeem(words, ph):
    """ج is a HARD g in Egyptian (جيب = gēb). moaz heard a soft j on A10 «والجيب» (Dec 8): the vowel checker put
    [dʒ] and [ɡ] in one class, so it never saw it. Word-level, on timed phones: a ج-word heard with dʒ/ʒ fails,
    unless moaz says that word soft too. words: [[w, t0, t1]]; ph: [(phone, t)]."""
    out = []
    for w, t0, t1 in words:
        if "ج" in w and _nsoft(_phones_in(ph, t0, t1)) and not jeem_soft_ok(w):
            out.append(f"«{w}» soft ج (j): Egyptian says a hard g, as moaz does")
    return out


def jeem_take(targets, ph):
    """take-level form of jeem() for full_check (untimed phones of the whole line): more dʒ/ʒ than the ج-words
    moaz himself says soft -> the first hard-g word is reported."""
    if not any("ج" in w for w in targets):
        return []
    n = _nsoft(ph.split() if isinstance(ph, str) else ph)
    allowed = sum(1 for w in targets if "ج" in w and jeem_soft_ok(w))
    if n <= allowed:
        return []
    wi = next(i for i, w in enumerate(targets) if "ج" in w and not jeem_soft_ok(w))
    return [(wi, targets[wi], "soft ج (j): Egyptian says a hard g, as moaz does")]


def _phones_in(ph, t0, t1):
    return [p for p, t in ph if t0 - 0.02 <= t <= t1 + 0.02]


def _cls(ph):
    import eg_vowels as V
    return V.heard_classes(" ".join(ph)) if ph else []


def word_diff(ours, his):
    """phoneme-level differences of one word, ours vs moaz (same listener on both, so its biases cancel):
    an extra vowel between two consonants he says together (nafasha vs nafsaha), a long vowel he says that comes
    out short (wahda vs waahda). Classes from eg_vowels.heard_classes; alignment-free, as in eg_vowels._sukun_rule."""
    o, h = _cls(ours), _cls(his)
    out = []
    joined = {(h[j][1], h[j + 1][1]) for j in range(len(h) - 1) if h[j][0] != "V" and h[j + 1][0] != "V"}
    split_h = {(h[j][1], h[j + 2][1]) for j in range(len(h) - 2) if h[j][0] != "V" and h[j + 1][0] == "V" and h[j + 2][0] != "V"}
    for j in range(len(o) - 2):
        a, v, b = o[j], o[j + 1], o[j + 2]
        if a[0] != "V" and v[0] == "V" and v[1] != "?" and b[0] != "V" and (a[1], b[1]) in joined \
                and (a[1], b[1]) not in split_h and a[1] != b[1]:
            out.append("extra vowel")
            break
    if any("ː" in p for p in his) and not any("ː" in p for p in ours):
        out.append("long vowel said short")
    return out


def info(text, words, ph):
    """the non-gating differences (vowel length), for the calibration report."""
    e = entry(text)
    if not e:
        return []
    hw, hph = e["words"], [tuple(x) for x in e["phones"]]
    return [f"«{words[k][0]}» {d}" for k in range(min(len(words), len(hw)))
            for d in word_diff(_phones_in(ph, words[k][1], words[k][2]), _phones_in(hph, hw[k][1], hw[k][2]))
            if d not in GATING]


def compare(text, wav, words, ph):
    """the shipped take against moaz's reading. words: [[w, t0, t1]] of the take; ph: phones_timed(take).
    Returns None when he has not read this line, else [problems] ([] = matches his reading)."""
    e = entry(text)
    if not e:
        return None
    bad = []
    hw, hph = e["words"], [tuple(x) for x in e["phones"]]
    n = min(len(words), len(hw))
    for k in range(n):
        ours = _phones_in(ph, words[k][1], words[k][2])
        his = _phones_in(hph, hw[k][1], hw[k][2])
        for d in word_diff(ours, his):
            if d not in GATING:
                continue
            bad.append(f"«{words[k][0]}» {d} ({' '.join(ours)} | moaz {' '.join(his)})")
    # shadda: a doubled consonant must be held about as long, relative to the line's pace, as moaz holds it
    # (eg_timing: forced alignment of both readings; catches «حبّاية» said with one b, B07 Dec 8)
    if not e.get("recovered") and len(words) == len(e.get("targets", [])) == len(hw) \
            and ("timing" in e or os.path.exists(os.path.join(HERE, e["file"]))):
        import eg_timing as TM
        his = e.get("timing") if "timing" in e else os.path.join(HERE, e["file"])   # audio is kept out of git
        for wi, _w, why, r, h in TM.compare(wav, words, e["targets"], his, hw):
            bad.append(f"«{words[wi][0]}» {why} ({r} vs moaz {h})")
    bad += jeem(words, ph)                       # hard g for ج, word by word (nref3)
    g = e["gaps"]
    for k in range(n - 1 if USE_PAUSES and not e.get("recovered") else 0):   # recovered cuts: times too unsure
        ours_gap = max(0.0, words[k + 1][1] - words[k][2])
        if ours_gap > OUR_GAP and g[k] < RUN_ON and not re.search(r"[.؟!]$", hw[k][0]):
            bad.append(f"pause after «{words[k][0]}» ({ours_gap:.2f} s) where moaz runs on")
    return bad
