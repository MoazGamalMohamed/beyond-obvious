# -*- coding: utf-8 -*-
"""Same speaker all the way through a line (moaz, Dec 7: «ست شهور ليل» sounded like a THIRD voice).

The zero-shot voice can drift inside one take: Mariam (E) said «ست شهور ليل؟» at ~105 Hz, a man's pitch, and then
«أخيرًا هنام» at ~430 Hz. Every word was pronounced right, so the pronunciation gate passed it, but a listener hears
a different person. Choosing the "liveliest" take made it worse, because a take that drifts has a wide pitch range.

Check: split the audio into phrases (voiced stretches separated by a pause), take each phrase's median pitch, and
compare it with the voice's normal median (measured over all 321 shipped December phrases, Dec 7). A phrase far
below it (LOW_RULES) or a long squeal far above it (HIGH) sounds like a different speaker -> the take fails. Run on every take
(fisabil_tts.full_check) and on the shipped audio (vo_gate)."""
import numpy as np

VERSION = "vid4"     # vid4 (Dec 9): + the locked-identity check (eg_voicelock): a jump to another speaker at a normal pitch
VOICE_F0 = {"Mohammed": 109.0, "Mariam": 204.0}     # Hz, median phrase pitch of the shipped December lines
FEMALE = {"Mariam", "Yasmin"}
# (ratio below, for at least this long): the deeper the drop, the shorter it may be before a listener hears another
# person. Calibrated on all 345 December lines: catches A02 «ست شهور ليل» (0.52x, 0.38 s) and every man-pitched
# Mariam phrase, leaves the natural short fall at the end of a sentence (0.64-0.71x for ~0.2 s) alone.
LOW_RULES = ((0.62, 0.15), (0.68, 0.40), (0.72, 0.50))
# vid3 (moaz, Dec 8 19:08Z: a third voice in A10, Dec 16): Mariam opened L2 «بلية صغيرة…» at 0.69x for 0.64 s, the
# deepest long phrase left in all 1577 phrases of the voiced shorts. (0.72, 0.50) catches it and only A15 L0 (0.71x
# 0.59 s) and A16 L2 (0.69x 0.52 s) besides.
HIGH, HIGH_MIN = 2.4, 0.25                         # excited high notes are wanted (round 7); only a real squeal fails
# moaz, Dec 8: a THIRD voice on «وتطول وتطول» (A07): Mohammed rose to 188 Hz (1.72x) for 0.56 s, into the woman's
# range (Mariam's median is 204 Hz). A man's phrase at >= 1.65x his normal pitch (~180 Hz) for >= 0.3 s sounds like
# another person. On all 522 December Mohammed phrases only A07 L2 does that (the next: 1.62x 0.37 s, B03 L5).
# A speaker-verification embedding (WavLM-base-plus-sv) did not see it (0.95 cosine to his centroid): pitch does.
MALE_HIGH, MALE_HIGH_MIN = 1.65, 0.30
GAP = 0.12                                         # s of unvoiced audio that separates two phrases
MIN_FRAMES = 15                                    # 150 ms of voicing: shorter bits (a breath, a click) are skipped


def phrases(wav):
    """[(t0, t1, median_f0)] of the voiced phrases in a file."""
    import parselmouth
    pt = parselmouth.Sound(wav).to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=650)
    t, f = pt.xs(), pt.selected_array["frequency"]
    out, cur, last = [], [], None
    for tt, ff in zip(t, f):
        if ff <= 0:
            continue
        if last is not None and tt - last > GAP and cur:
            out.append(cur); cur = []
        cur.append((tt, ff)); last = tt
    if cur:
        out.append(cur)
    return [(c[0][0], c[-1][0], float(np.median([x for _, x in c]))) for c in out if len(c) >= MIN_FRAMES]


def ref_f0(voice):
    return VOICE_F0.get(voice, 200.0 if voice in FEMALE else 110.0)


def check(wav, voice):
    """[] when the whole take sounds like the same speaker, else a list of readable problems."""
    ref, bad = ref_f0(voice), []
    for t0, t1, m in phrases(wav):
        r, d = m / ref, t1 - t0
        low = any(r < lim and d >= dur for lim, dur in LOW_RULES)
        male_high = voice not in FEMALE and r >= MALE_HIGH and d >= MALE_HIGH_MIN
        if male_high:
            bad.append(f"voice drift {t0:.2f}-{t1:.2f} s at {m:.0f} Hz = {r:.2f}x {voice}'s normal pitch "
                       f"(a man's voice in the woman's range: sounds like a third speaker)")
        elif low or (r > HIGH and d >= HIGH_MIN):
            bad.append(f"voice drift {t0:.2f}-{t1:.2f} s at {m:.0f} Hz = {r:.2f}x {voice}'s normal pitch "
                       f"({'sounds like another, deeper speaker' if low else 'squeal'})")
    import os
    if os.environ.get("FS_VOICELOCK", "1") != "0":    # moaz, Dec 9: the identity itself, not only the pitch
        import eg_voicelock
        bad += eg_voicelock.check(wav, voice)
    return bad
