"""Word timings for a narration wav: faster-whisper (word_timestamps) on a 16 kHz numpy array.
Run with the venv that has faster-whisper:  /home/user/cbx/bin/python words_fw.py VO.wav OUT.words.json [model]"""
import sys, json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
wav, out = sys.argv[1], sys.argv[2]; model = sys.argv[3] if len(sys.argv) > 3 else "small.en"
a, sr = sf.read(wav, dtype="float32")
if a.ndim > 1: a = a.mean(1)
if sr != 16000:
    import librosa; a = librosa.resample(a, orig_sr=sr, target_sr=16000)
m = WhisperModel(model, device="cpu", compute_type="int8")
segs, _ = m.transcribe(a.astype(np.float32), language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
words = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
json.dump(words, open(out, "w"))
print(" ".join(w for w, _, _ in words))
