"""english.py OUT.json LNN FILE ... : what an English listener (whisper-small.en) understands in the takes of the English names.

The id of the line stands at the start of the file name (ID_TAKE.flac; ids of six digits hold the lecture as well: 509416 = lecture 5, line 9416).
OUT.json = {file: [heard text, likeness of the whole name 0..1, likeness of its last letters 0..1]}; files that it already holds are not heard again.
choose.py reads it with en=OUT.json. The listener gets windows of 8 s instead of 30 s, which is four times faster and gives the same text."""
import difflib, json, os, re, sys
import numpy as np, librosa, torch
import transformers
from transformers import WhisperForConditionalGeneration, WhisperProcessor

SEC = 8
transformers.logging.set_verbosity_error()
here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def names(lec): return {int(l.split('|')[0]): l.strip().split('|', 2)[2][3:] for l in open(f'{here}/{lec}/script.txt', encoding='utf-8') if re.match(r'\d+\|[^|]*\|en:', l)}


def plain(s): return re.sub('[^a-z0-9]', '', s.lower())


def like(a, b): return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def marks(want, heard):
    a, b = plain(want), plain(heard); n = min(6, len(a)); return round(like(a, b), 3), round(max([like(a[-n:], b[len(b) - k:]) for k in range(max(1, n - 2), n + 3) if k <= len(b)] or [0.]), 3)


def listener(sec=SEC):
    P = WhisperProcessor.from_pretrained('openai/whisper-small.en'); M = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small.en').eval(); E = M.model.encoder; n = sec * 50
    E.config.max_source_positions = n; E.max_source_positions = n; E.embed_positions.weight = torch.nn.Parameter(E.embed_positions.weight[:n].clone(), requires_grad=False); E.embed_positions.num_embeddings = n
    P.feature_extractor.chunk_length = sec; P.feature_extractor.n_samples = sec * 16000; P.feature_extractor.nb_max_frames = sec * 100

    def hear(Y):
        with torch.inference_mode(): return [t.strip() for t in P.batch_decode(M.generate(P.feature_extractor(Y, sampling_rate=16000, return_tensors='pt').input_features, max_new_tokens=60), skip_special_tokens=True)]
    return hear


if __name__ == '__main__':
    torch.set_num_threads(int(os.environ.get('TH', 2))); out, lec, F = sys.argv[1], sys.argv[2], [os.path.abspath(f) for f in sys.argv[3:]]; R = json.load(open(out)) if os.path.exists(out) else {}; T = {}; hear = None
    for i in range(0, len(F), 4):
        todo = [f for f in F[i:i + 4] if f not in R]
        if not todo: continue
        hear = hear or listener()
        for f, h in zip(todo, hear([librosa.load(f, sr=16000)[0] for f in todo])):
            k = int(re.match(r'\d+', os.path.basename(f))[0]); l = f'L{k // 100000:02d}' if k > 99999 else lec; T.setdefault(l, names(l)); R[f] = [h, *max(marks(w, h) for w in T[l][k % 100000].split('~'))]; print(os.path.basename(f), *R[f][1:], '|', h, flush=True)
        json.dump(R, open(out, 'w'), ensure_ascii=False, indent=0)
