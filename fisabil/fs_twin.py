# -*- coding: utf-8 -*-
"""fs_twin: the critical listener. Compares a voice take with MOAZ'S OWN RECORDING of the same line, sound by sound.

moaz (Dec 12): "why you don't have critical efficient listener?" The earlier checks compared TEXT that recognisers
wrote down; whatever the recogniser normalised (heavy meem, «وهدة» for «واحدة», a short vs long vowel) was lost.
Here nothing is written down: both recordings go through two phoneme recognisers and we keep the full frame-level
probability of every sound (20 ms frames), align the two recordings in time (DTW) and measure, for each word of HIS
reading, how far the voice is from him over that word, plus how much longer/shorter the voice says it.
The result is speaker-independent (posteriors, not the waveform) and is located per word.

    T = Twin(); r = T.compare(his_wav, his_words, tts_wav)   # his_words = [[word, t0, t1], ...] in his recording
    -> [{"w": word, "d": distance 0..1, "dur": voice duration / his (rate-normalised)}, ...]
"""
import os, sys, json
import numpy as np
FS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, FS)


class Twin:
    def __init__(self, S=None):
        import torch, fs_sound, phonemes
        self.torch = torch
        self.S = S or fs_sound.Sound()
        self.m2, self.inv2, self.blank2 = phonemes._load()
        self._c = {}

    def post(self, path):
        st = os.stat(path); key = (path, st.st_mtime_ns)
        if key in self._c: return self._c[key]
        import soundfile as sf
        a, sr = sf.read(path, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
        if sr != 16000:
            import librosa; a = librosa.resample(a, orig_sr=sr, target_sr=16000)
        a = (a - a.mean()) / (a.std() + 1e-7); t = self.torch
        with t.no_grad():
            x = self.S.proc(a, sampling_rate=16000, return_tensors="pt")
            p1 = t.softmax(self.S.model(**x).logits[0], -1).numpy()
            p2 = t.softmax(self.m2(t.tensor(a)[None]).logits[0], -1).numpy()
        n = min(len(p1), len(p2)); r = (np.sqrt(p1[:n]), np.sqrt(p2[:n]))
        self._c[key] = r; return r

    @staticmethod
    def _dist(A, B):
        return 1.0 - np.clip(A @ B.T, 0, 1)            # Bhattacharyya affinity of two posteriors -> 0 same, 1 disjoint

    def compare(self, his_wav, his_words, tts_wav):
        h1, h2 = self.post(his_wav); v1, v2 = self.post(tts_wav)
        D = 0.5 * (self._dist(h1, v1) + self._dist(h2, v2)); n, m = D.shape
        C = np.full((n + 1, m + 1), 1e9); C[0, 0] = 0
        for i in range(1, n + 1):
            row = D[i - 1]; prev = C[i - 1]; cur = C[i]
            for j in range(1, m + 1):
                cur[j] = row[j - 1] + min(prev[j - 1], prev[j] + 0.02, cur[j - 1] + 0.02)
        i, j = n, m; path = []
        while i > 0 and j > 0:
            path.append((i - 1, j - 1))
            k = int(np.argmin((C[i - 1, j - 1], C[i - 1, j], C[i, j - 1])))
            if k == 0: i, j = i - 1, j - 1
            elif k == 1: i -= 1
            else: j -= 1
        path.reverse(); pi = np.array([p[0] for p in path]); pj = np.array([p[1] for p in path])
        t0 = his_words[0][1]; t1 = his_words[-1][2]
        sel = (pi >= int(t0 / 0.02)) & (pi <= int(t1 / 0.02))
        rate = (len(set(pj[sel])) + 1e-9) / (len(set(pi[sel])) + 1e-9)        # voice frames per his frame, whole line
        out = []
        for w, a, b in his_words:
            s = (pi >= int(a / 0.02)) & (pi < max(int(b / 0.02), int(a / 0.02) + 1))
            if not s.any(): out.append(dict(w=w, d=None, dur=None)); continue
            d = D[pi[s], pj[s]]
            out.append(dict(w=w, d=round(float(np.mean(d)), 3), top=round(float(np.sort(d)[-max(1, len(d) // 3):].mean()), 3),
                            dur=round(len(set(pj[s])) / (len(set(pi[s])) * rate), 2)))
        return out

    # ---- word level: one word of his against one stretch of the voice, free start/end on the voice side ----
    def word_dist(self, his_wav, a, b, tts_wav, c, d, pad=0.08):
        h1, h2 = self.post(his_wav); v1, v2 = self.post(tts_wav)
        i0, i1 = int(round(a / 0.02)), max(int(round(b / 0.02)), int(round(a / 0.02)) + 2)
        j0, j1 = max(0, int(round((c - pad) / 0.02))), min(len(v1), int(round((d + pad) / 0.02)) + 1)
        if i1 > len(h1) or j1 - j0 < 2: return None
        D = 0.5 * (self._dist(h1[i0:i1], v1[j0:j1]) + self._dist(h2[i0:i1], v2[j0:j1])); n, m = D.shape
        C = np.full((n + 1, m + 1), 1e9); C[0, :] = 0          # the word may start anywhere in the padded stretch
        for i in range(1, n + 1):
            row = D[i - 1]; prev = C[i - 1]; cur = C[i]
            for j in range(1, m + 1):
                cur[j] = row[j - 1] + min(prev[j - 1], prev[j] + 0.02, cur[j - 1] + 0.02)
        return round(float(C[n, 1:].min()) / n, 3)

    def word_judge(self, bank, key, tts_wav, c, d, same=None):
        """bank[key] = [(clip, a, b), ...] of HIS renderings. -> (voice distance = best over his renderings,
        his own spread = worst nearest-neighbour distance among his renderings, or None with one rendering)."""
        inst = list(bank.get(key, []))
        if same and same not in inst: inst.append(same)
        if not inst: return None, None
        ds = [x for x in (self.word_dist(p, a, b, tts_wav, c, d) for p, a, b in inst) if x is not None]
        fl = None
        if len(inst) >= 2:
            nn = []
            for u, (p, a, b) in enumerate(inst):
                o = [x for x in (self.word_dist(p, a, b, q, e, f) for v, (q, e, f) in enumerate(inst) if v != u) if x is not None]
                if o: nn.append(min(o))
            fl = round(max(nn), 3) if nn else None
        return (min(ds) if ds else None), fl
