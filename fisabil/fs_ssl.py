"""Per-word distance between a voice take and moaz's own reading of the SAME line (Dec 13 2026).

Egyptian wav2vec2 (IbrahimAmin/egyptian-arabic-wav2vec2-xlsr-53) layer 12, per-utterance CMVN, cosine DTW per word.
Calibration on words moaz flagged in shipped shorts: flagged 0.45-0.61 (سايل, ودنك, واحدة), accepted 0.20-0.35.
Only valid within the same sentence. His clips are PRIVATE (FS_NATIVE_DIR, never in the repo); no clip -> None.
"""
import os, re, json
import numpy as np, soundfile as sf, librosa, torch
from transformers import Wav2Vec2Model, Wav2Vec2FeatureExtractor

M = "IbrahimAmin/egyptian-arabic-wav2vec2-xlsr-53"
H = re.compile('[ً-ْٰـ]')
def bare(w): return H.sub('', w).strip('.،؟!:؛…"')

class Judge:
    LIMIT = 0.42
    def __init__(self, native_dir=os.environ.get("FS_NATIVE_DIR", "/tmp/native_private")):
        self.fe = Wav2Vec2FeatureExtractor.from_pretrained(M); self.m = Wav2Vec2Model.from_pretrained(M).eval()
        self.dir = native_dir; self.ix = json.load(open(os.path.join(os.path.dirname(__file__), "native/index.json")))["lines"]
    def feats(self, p):
        a, sr = sf.read(p, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
        if sr != 16000: a = librosa.resample(a, orig_sr=sr, target_sr=16000)
        with torch.no_grad(): o = self.m(**self.fe(a, sampling_rate=16000, return_tensors='pt'), output_hidden_states=True)
        X = o.hidden_states[12][0].numpy(); return (X - X.mean(0)) / (X.std(0) + 1e-5)
    @staticmethod
    def seg(X, a, b): return X[max(0, int(a / 0.02)):max(int(b / 0.02), int(a / 0.02) + 2)]
    @staticmethod
    def dtw(A, B):
        A = A / np.linalg.norm(A, axis=1, keepdims=True); B = B / np.linalg.norm(B, axis=1, keepdims=True); D = 1 - A @ B.T
        n, m = D.shape; C = np.full((n + 1, m + 1), 1e9); C[0, 0] = 0
        for i in range(1, n + 1):
            r = D[i - 1]; p = C[i - 1]; c = C[i]
            for j in range(1, m + 1): c[j] = r[j - 1] + min(p[j - 1], p[j], c[j - 1])
        return float(C[n, m] / (n + m))
    def line(self, code, i, wav, words):
        e = self.ix.get(f"{code}:{i}"); clip = os.path.join(self.dir, code, f"L{int(i):02d}.flac")
        if not e or not os.path.exists(clip): return None
        hx = self.feats(clip); vx = self.feats(wav); hb = [bare(w) for w, _, _ in e["words"]]; out = []
        for j, (w, a, b) in enumerate(words):
            n = [k for k, h in enumerate(hb) if h == bare(w)]
            if not n: continue
            k = min(n, key=lambda k: abs(k - j)); _, ha, hbb = e["words"][k]
            out.append((w, round(self.dtw(self.seg(vx, a - 0.02, b + 0.02), self.seg(hx, ha - 0.02, hbb + 0.02)), 3)))
        return out
