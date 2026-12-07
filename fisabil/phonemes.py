# -*- coding: utf-8 -*-
"""Phoneme-level self-listen: wav2vec2 (espeak IPA, multilingual CTC) -> heard phoneme string.
Lets the pipeline hear vowels/consonants Whisper hides (نَفَس 'nafas' vs نَفْس 'nafs', ض 'd' vs ظ 'z/ð')."""
import json, os, numpy as np, torch, torchaudio
from huggingface_hub import snapshot_download
from transformers import Wav2Vec2ForCTC

_M = {}
def _load():
    if "m" not in _M:
        p = snapshot_download("facebook/wav2vec2-lv-60-espeak-cv-ft",
                              allow_patterns=["*.json", "*.bin"])
        _M["m"] = Wav2Vec2ForCTC.from_pretrained(p).eval()
        voc = json.load(open(os.path.join(p, "vocab.json")))
        _M["inv"] = {v: k for k, v in voc.items()}
        _M["blank"] = voc.get("<pad>", 0)
    return _M["m"], _M["inv"], _M["blank"]

def phones(wav_path):
    m, inv, blank = _load()
    w, s = torchaudio.load(wav_path)
    w = w.mean(0)
    if s != 16000:
        w = torchaudio.functional.resample(w, s, 16000)
    w = (w - w.mean()) / (w.std() + 1e-7)
    with torch.inference_mode():
        ids = m(w[None]).logits[0].argmax(-1).tolist()
    out, prev = [], None
    for i in ids:
        if i != prev and i != blank:
            tok = inv.get(i, "")
            if not tok.startswith("<"):
                out.append(tok)
        prev = i
    return " ".join(out)
