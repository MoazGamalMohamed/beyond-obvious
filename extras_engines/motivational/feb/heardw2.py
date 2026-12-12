import sys
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8")
off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
segs, _ = m.transcribe(sys.argv[1], word_timestamps=True, beam_size=5, language="en", vad_filter=False,
                       condition_on_previous_text=False, no_speech_threshold=0.9, log_prob_threshold=-3.0,
                       compression_ratio_threshold=3.0)
for s in segs:
    print(f"{s.start+off:6.2f}-{s.end+off:6.2f} " + " ".join(f"{w.word.strip()}@{w.start+off:.1f}" for w in s.words))
