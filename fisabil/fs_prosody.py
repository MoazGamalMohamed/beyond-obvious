# -*- coding: utf-8 -*-
"""Natural, lively Egyptian delivery for فى سبيل العلم.
1) LIVELY REFERENCE: VoiceTut clones prosody from the speaker's reference clip, and some built-in clips are flat
   (Yasmin spans ~10 semitones). We keep the SAME clip (same voice) but widen its intonation with Praat PSOLA
   (f' = median * (f/median)^k) and nudge its tempo, then use it as the reference -> the voice keeps its timbre
   but speaks with more rise-and-fall and energy.
2) LIVELINESS SCORE: pitch range (5-95 percentile, semitones) + loudness variation, used to prefer the most
   animated take among the takes that pass the pronunciation check.
3) TIGHTEN: removes pauses that a person would not make. Inside a phrase (no punctuation) a pause is cut to
   ~50 ms; after a comma/full stop/question/exclamation it is capped at a short natural beat.
"""
import os, re, json, subprocess
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(HERE, "refs")
# how much to widen each voice's reference intonation (k) and speed it up (tempo); tuned by ear-proxy (pitch range)
LIVELY = {"Yasmin": dict(k=1.7, tempo=1.06), "Mohammed": dict(k=1.45, tempo=1.05)}


def _ref_of(speaker):
    from voicetut_tts.speakers import SpeakerRegistry
    import glob
    rj = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--mohammedaly22--VoiceTut-TTS/snapshots/*/"
                                      "reference_speakers/references.json"))[0]
    spk = SpeakerRegistry(rj).get(speaker)
    return spk.audio_path, spk.reference_text


def pitch_stats(path):
    import parselmouth
    snd = parselmouth.Sound(path)
    f = snd.to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=600).selected_array["frequency"]
    f = f[f > 0]
    if len(f) < 10:
        return 0.0, 0.0
    st = 12 * np.log2(f / np.median(f))
    return float(np.percentile(st, 95) - np.percentile(st, 5)), float(np.median(f))


def liveliness(path):
    """semitone range + a little credit for loudness movement (dB spread of voiced 50 ms frames)."""
    rng, _ = pitch_stats(path)
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    n = int(sr * 0.05); fr = np.sqrt((a[: len(a) // n * n].reshape(-1, n) ** 2).mean(1) + 1e-9)
    db = 20 * np.log10(fr); db = db[db > db.max() - 30]
    return rng + 0.25 * float(np.percentile(db, 90) - np.percentile(db, 10))


def widen(in_wav, out_wav, k=1.5, tempo=1.0, shift=0.0):
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(in_wav)
    _, med = pitch_stats(in_wav)
    man = call(snd, "To Manipulation", 0.01, 70, 600)
    pt = call(man, "Extract pitch tier")
    call(pt, "Formula", f"{med} * {2 ** (shift / 12.0)} * (self / {med}) ^ {k}")
    call([pt, man], "Replace pitch tier")
    out = call(man, "Get resynthesis (overlap-add)")
    tmp = out_wav + ".tmp.wav"
    out.save(tmp, "WAV")
    if abs(tempo - 1.0) > 1e-3:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", f"atempo={tempo}", out_wav], check=True)
        os.remove(tmp)
    else:
        os.replace(tmp, out_wav)
    return out_wav


def lively_ref(speaker):
    """(ref_audio, ref_text) of the speaker's own clip with widened intonation (cached in refs/)."""
    os.makedirs(REFS, exist_ok=True)
    src, text = _ref_of(speaker)
    cfg = LIVELY.get(speaker)
    if not cfg:
        return src, text
    out = os.path.join(REFS, f"{speaker}_lively_k{cfg['k']}_t{cfg['tempo']}.wav")
    if not os.path.exists(out):
        widen(src, out, **cfg)
    return out, text


# ------------------------------------------------------------------ pause tightening
PUNCT_BEAT = {"،": 0.15, ",": 0.15, ".": 0.34, "؟": 0.38, "!": 0.32, "…": 0.32}   # longest pause kept there
# shortest pause a listener must HEAR after punctuation inside a line (moaz, Dec 7: "after a question or a complete
# sentence we need a pause, to feel more natural"); a shorter natural gap is lengthened with silence
PUNCT_MIN = {"،": 0.08, ",": 0.08, ".": 0.28, "؟": 0.30, "!": 0.26, "…": 0.24}


def _punct_after(word):
    w = word.strip()
    for p in ("…", "؟", "!", ".", "،", ","):
        if w.endswith(p) or w.endswith(p + "!") or w.endswith(p + "؟"):
            return p
    return None


def energy(a, sr):
    hop = int(sr * 0.01)
    fr = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    return fr, max(1e-4, 0.06 * np.percentile(fr, 95))


def boundary_silence(fr, thr, t_end, t_next, reach=0.15):
    """longest silent run (start s, length s) near the boundary between two words (word times from the aligner
    are only good to ~0.1 s, so look `reach` s either side); (at, 0) = quietest frame when nothing is silent."""
    lo = max(0, int((min(t_end, t_next) - reach) * 100)); hi = min(len(fr) - 1, int((max(t_end, t_next) + reach) * 100))
    if hi <= lo:
        return t_end, 0.0
    best, run = (0, lo), 0
    for j, s_ in enumerate(fr[lo:hi] < thr):
        run = run + 1 if s_ else 0
        if run > best[0]:
            best = (run, lo + j - run + 1)
    if best[0]:
        return best[1] * 0.01, best[0] * 0.01
    return (lo + int(np.argmin(fr[lo:hi]))) * 0.01, 0.0


def ensure_beats(wav, words, beats):
    """lengthen the silence after punctuation INSIDE a line to at least PUNCT_MIN (zeros inserted in the middle of
    the silence found at the word boundary, short fades). Returns new word times."""
    a, sr = sf.read(wav); a = a.mean(1) if a.ndim > 1 else a
    a = a.astype(np.float32)
    fr, thr = energy(a, sr)
    ins = []                                                     # (time, seconds, boundary index)
    for k in range(len(words) - 1):
        p = _punct_after(beats[k] if beats and k < len(beats) else words[k][0])
        if p is None:
            continue
        s0, have = boundary_silence(fr, thr, words[k][2], words[k + 1][1])
        need = PUNCT_MIN[p] - have
        if need > 0.01:
            ins.append((s0 + have / 2, need, k))
    if not ins:
        return words
    out, pos, fade = [], 0, int(sr * 0.006)
    for at, need, _k in sorted(ins):
        c = int(at * sr)
        seg = a[pos:c].copy()
        if len(seg) > fade:
            seg[-fade:] *= np.linspace(1, 0, fade)
        out += [seg, np.zeros(int(need * sr), np.float32)]
        pos = c
    tail = a[pos:].copy()
    if len(tail) > fade:
        tail[:fade] *= np.linspace(0, 1, fade)
    out.append(tail)
    sf.write(wav, np.concatenate(out), sr)
    new = []
    for j, (w, t0, t1) in enumerate(words):
        sh = sum(n for _at, n, k in ins if k < j)                # every word after the boundary moves
        new.append([w, round(t0 + sh, 3), round(t1 + sh, 3)])
    return new


def _beat_after(word):
    w = word.strip()
    for p in ("…", "؟", "!", ".", "،", ","):
        if w.endswith(p) or w.endswith(p + "!") or w.endswith(p + "؟"):
            return PUNCT_BEAT[p]
    return 0.05                                                     # inside a phrase: no audible pause


def silences(a, sr, min_len=0.07, rel=0.06):   # tighten uses 0.12 s: a stop closure (glottal ʔ in دقايق) is never cut
    hop = int(sr * 0.01)
    fr = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    thr = max(1e-4, rel * np.percentile(fr, 95))
    sil = fr < thr; out = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]:
                j += 1
            if i > 3 and j < len(sil) - 3 and (j - i) * 0.01 >= min_len:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return out


def tighten(wav_in, wav_out, words, text, beats=None, min_gap=0.12, protect=()):
    """words: [[word, t0, t1], ...] (script words, times in this wav). Returns new word times.
    protect: indices of words whose neighbouring silences are left untouched (a cut right next to them flipped
    the pronunciation listener), every other in-phrase gap is still closed."""
    a, sr = sf.read(wav_in); a = a.mean(1) if a.ndim > 1 else a
    a = a.astype(np.float32)
    # which word ends right before each silence -> allowed pause length
    cuts = []
    # moaz Dec 16 22:30Z «فيها» not clear: at 6 % a soft word tail (breathy ه + weak final vowel, ~-24 dB) counted as
    # silence and was cut mid-sound. Only true silence (2 %, ~-34 dB) may be shortened, with a 25 ms fade.
    for s0, s1 in silences(a, sr, min_len=min_gap, rel=0.02):
        prev = [k for k, w in enumerate(words) if w[2] <= s0 + 0.12]
        if prev:
            k = prev[-1]
            if k in protect or k + 1 in protect:
                continue
            allow = _beat_after(beats[k] if beats and k < len(beats) else words[k][0])
        else:
            allow = 0.05
        if s1 - s0 > allow + 0.02:
            mid = (s0 + s1) / 2
            cuts.append((mid - allow / 2, mid + allow / 2, s0, s1))
    if not cuts:
        sf.write(wav_out, a, sr); nw, cut = _finish_tighten(wav_out, words, [])
        return ensure_beats(wav_out, nw, beats), cut
    out = []; pos = 0; removed = []; fade = int(sr * 0.025)
    for keep_a, keep_b, s0, s1 in cuts:
        # keep audio up to s0 + allow/2, drop the middle of the silence, resume at s1 - allow/2
        allow = keep_b - keep_a
        c0 = int((s0 + allow / 2) * sr); c1 = int((s1 - allow / 2) * sr)
        seg = a[pos:c0].copy()
        if len(seg) > fade:
            seg[-fade:] *= np.linspace(1, 0, fade)
        out.append(seg); pos = c1
        removed.append(((s0 + allow / 2), (c1 - c0) / sr))
    tail = a[pos:].copy()
    if len(tail) > fade:
        tail[:fade] *= np.linspace(0, 1, fade)
    out.append(tail)
    b = np.concatenate(out)
    sf.write(wav_out, b, sr)
    nw, cut = _finish_tighten(wav_out, words, removed)
    return ensure_beats(wav_out, nw, beats), cut


def _finish_tighten(wav_out, words, removed):
    new = []
    for w, t0, t1 in words:
        sh0 = sum(d for at, d in removed if at <= t0)
        sh1 = sum(d for at, d in removed if at <= t1)
        new.append([w, round(t0 - sh0, 3), round(t1 - sh1, 3)])
    # trim dead air at the head/tail of the line (keep 40 ms) so the banter flows line to line
    a, sr = sf.read(wav_out); a = a.astype(np.float32)
    hop = int(sr * 0.01); fr = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    thr = max(1e-4, 0.02 * np.percentile(fr, 95)); on = np.where(fr >= thr)[0]   # low bar: keep weak word endings
    if len(on):
        h = max(0, on[0] * hop - int(0.04 * sr)); e = min(len(a), (on[-1] + 1) * hop + int(0.15 * sr))   # 150 ms tail: a final ʔ / -yeʔ is never clipped
        a = a[h:e]; sf.write(wav_out, a, sr)
        hs = h / sr; new = [[w, round(max(0.0, t0 - hs), 3), round(max(0.0, t1 - hs), 3)] for w, t0, t1 in new]
    return new, sum(d for _, d in removed)


if __name__ == "__main__":
    import sys
    for spk in sys.argv[1:]:
        src, _ = _ref_of(spk); out, _ = lively_ref(spk)
        print(spk, "ref range", round(pitch_stats(src)[0], 1), "-> lively", round(pitch_stats(out)[0], 1), out)


# output-side liveliness (applied to the chosen, pronunciation-checked take): wider rise-and-fall, Electron a touch
# higher/brighter. Kept only if the pronunciation listener still passes on the processed audio.
LIVE_OUT = {"E": dict(k=1.4, shift=0.8), "P": dict(k=1.28, shift=0.0)}


LIVE_TARGET = {"E": 22.0, "P": 17.0}      # pitch range (st, p5-p95) a lively Egyptian read lands on


def liven(wav_in, wav_out, who):
    cfg = dict(LIVE_OUT.get(who) or {})
    rng = pitch_stats(wav_in)[0]
    if not cfg or rng <= 0 or rng >= LIVE_TARGET.get(who, 99):
        import shutil; shutil.copy(wav_in, wav_out); return wav_out
    cfg["k"] = min(cfg["k"], max(1.0, LIVE_TARGET[who] / rng))
    if who == "E" and cfg["k"] < 1.15:
        cfg["shift"] = 0.0
    return widen(wav_in, wav_out, **cfg)


def smooth_cuts(path, f=0.012):
    """moaz Dec 16: "weird noise… a sharp change after مركب" = tighten()'s silence cuts land while a word still sounds
    (a hard step to digital zero). Fade 12 ms into and out of every run of digital silence; timing is unchanged."""
    import numpy as np, soundfile as sf
    a, sr = sf.read(path); n = int(f * sr)
    z = (np.abs(a) < 1e-6).astype(np.int8); d = np.diff(np.r_[0, z, 0])
    for s, e in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if e - s < 0.008 * sr: continue
        k = min(n, s); a[s - k:s] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
        k = min(n, len(a) - e); a[e:e + k] *= np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    sf.write(path, a, sr)
