# -*- coding: utf-8 -*-
"""fs_formant: the vowel half of the critical listener (Dec 12).

Text recognisers and phoneme posteriors both let «المية» said "il-miiya" (hundred) pass as "il-mayya" (water).
The vowel itself does not lie: its resonances (F1 = mouth open/closed, F2 = front/back, heavy/light) are measured
every 10 ms over the voiced part of the word, normalised per speaker, and the voice's track is time-aligned (DTW)
with EVERY recording moaz made of that same word. Measured on his car-in-water reading: his own renderings of
«المية» sit 0.40-0.59 from each other, good takes of the voice 0.48-0.67, the "miiya" takes 0.93-1.19.

    bank = {bare word: [[his_clip, t0, t1, ...], ...]}   (private, never in the repo)
    L = Listener(bank, his_stats); L.word(tts_wav, t0, t1, "المية") -> distance or None
"""
import re, numpy as np
HAR = re.compile("[ً-ْٰ]")
TTS_STATS = {"Mohammed": ([5.818, 7.270], [0.507, 0.372])}      # log F1, log F2 mean/std over 37 voiced lines
FLAG = 1.2                                                       # above his own 95th percentile spread (1.14)


def bare(w): return HAR.sub("", w).strip(".،؟!:؛")


class Listener:
    def __init__(self, bank, his_stats):
        self.bank = bank; self.hs = (np.array(his_stats[0]), np.array(his_stats[1])); self._c = {}

    def track(self, path):
        if path in self._c: return self._c[path]
        import parselmouth
        s = parselmouth.Sound(path); s = s.convert_to_mono() if s.n_channels > 1 else s
        f = s.to_formant_burg(0.01, 5, 5000, 0.025, 50); p = s.to_pitch(0.01, 75, 400)
        ts = np.arange(0.0, s.duration, 0.01); X = np.full((len(ts), 2), np.nan)
        for i, t in enumerate(ts):
            if p.get_value_at_time(t) == p.get_value_at_time(t):
                X[i] = [np.log(f.get_value_at_time(1, t) or np.nan), np.log(f.get_value_at_time(2, t) or np.nan)]
        self._c[path] = X; return X

    def seg(self, path, a, b, st):
        X = self.track(path)[max(0, int((a - 0.02) * 100)):int((b + 0.02) * 100) + 1]
        X = X[~np.isnan(X).any(1)]; return (X - st[0]) / st[1]

    @staticmethod
    def dtw(A, B):
        if len(A) < 4 or len(B) < 4: return None
        D = np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)); n, m = D.shape
        C = np.full((n + 1, m + 1), 1e9); C[0, 0] = 0
        for i in range(1, n + 1):
            for j in range(1, m + 1): C[i, j] = D[i - 1, j - 1] + min(C[i - 1, j - 1], C[i - 1, j] + .05, C[i, j - 1] + .05)
        return float(C[n, m] / (n + m) * 2)

    def limit(self, w):
        """how far from him still counts as his word: his own spread when he recorded it 3+ times, else a wide margin
        (one recording of a short word is a noisy yardstick: «عربيتك» sat at 1.2-1.4 in every take)."""
        inst = self.bank.get(bare(w)) or []
        if len(inst) < 3: return 1.6 if len(inst) < 2 else FLAG
        S = [self.seg(p, a, b, self.hs) for p, a, b, *_ in inst]
        nn = [min([d for d in (self.dtw(x, y) for v, y in enumerate(S) if v != u) if d is not None] or [FLAG]) for u, x in enumerate(S)]
        return round(min(FLAG, max(nn) * 1.3), 2)

    def word(self, tts_wav, a, b, w, voice="Mohammed"):
        inst = self.bank.get(bare(w))
        if not inst: return None
        ts = TTS_STATS.get(voice, TTS_STATS["Mohammed"]); ts = (np.array(ts[0]), np.array(ts[1]))
        x = self.seg(tts_wav, a, b, ts)
        ds = [d for d in (self.dtw(x, self.seg(p, a2, b2, self.hs)) for p, a2, b2, *_ in inst) if d is not None]
        return round(min(ds), 2) if ds else None
