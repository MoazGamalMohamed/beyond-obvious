# -*- coding: utf-8 -*-
"""Phoneme-level self-listen: wav2vec2 (espeak IPA, multilingual CTC) -> heard phoneme string.
Lets the pipeline hear vowels/consonants Whisper hides (نَفَس 'nafas' vs نَفْس 'nafs', ض 'd' vs ظ 'z/ð')."""
import json, os, numpy as np, torch, torchaudio
from huggingface_hub import snapshot_download
from transformers import Wav2Vec2ForCTC

_M = {}
DEVICE = os.environ.get("FS_PHONEME_DEVICE", "cpu")   # cuda on the Kaggle GPU; the CPU render re-derives them (fs_make.rescore)


def _load():
    if "m" not in _M:
        p = snapshot_download("facebook/wav2vec2-lv-60-espeak-cv-ft",
                              allow_patterns=["*.json", "*.bin"])
        _M["m"] = Wav2Vec2ForCTC.from_pretrained(p).eval().to(DEVICE)
        voc = json.load(open(os.path.join(p, "vocab.json")))
        _M["inv"] = {v: k for k, v in voc.items()}
        _M["blank"] = voc.get("<pad>", 0)
    return _M["m"], _M["inv"], _M["blank"]

def phones(wav_path):
    """space-joined IPA phonemes heard in the take (same tokens as phones_timed, without the times)."""
    return " ".join(t for t, _ in phones_timed(wav_path))


_CACHE = {}


def phones_timed(wav_path):
    """[(phoneme, centre time s)]: every CTC token with the time of its frame run (wav2vec2 frames are 20 ms
    apart, first centre at 12.5 ms). Cached per file version, so the vowel check and the heavy-letter check
    (eg_emph) share one pass of the model."""
    st = os.stat(wav_path)
    key = (os.path.abspath(wav_path), st.st_mtime_ns, st.st_size)
    if key in _CACHE:
        return _CACHE[key]
    m, inv, blank = _load()
    w, s = torchaudio.load(wav_path)
    w = w.mean(0)
    if s != 16000:
        w = torchaudio.functional.resample(w, s, 16000)
    w = (w - w.mean()) / (w.std() + 1e-7)
    with torch.inference_mode():
        ids = m(w[None].to(DEVICE)).logits[0].argmax(-1).cpu().tolist()
    out, prev, start = [], None, 0
    for k, i in enumerate(ids + [blank]):
        if i != prev:
            if prev is not None and prev != blank:
                tok = inv.get(prev, "")
                if not tok.startswith("<"):
                    out.append((tok, 0.0125 + 0.02 * (start + k - 1) / 2))
            start = k
        prev = i
    if len(_CACHE) > 64:
        _CACHE.clear()
    _CACHE[key] = out
    return out
