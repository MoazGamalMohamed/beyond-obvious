"""same.py OUT.json NARRATOR.npy FILE.wav ... : is it the same narrator from the first to the last word?

A small speaker recogniser (WeSpeaker ResNet34-LM, trained on VoxCeleb, CC BY 4.0) turns a sound into a direction in a space of 256 dimensions;
the same person points in nearly the same direction. For every file the tool gives the cosine with the narrator for the whole file and for
windows of 2.5 s (a drift inside one sentence hides in the average). NARRATOR.npy is the mean direction of the lines of a lecture; it is made
from the given files when it does not exist. SPK = path of voxceleb_resnet34_LM.onnx (huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM).
In Lecture 2 the two sentences that moaz heard as "the sound changed" have windows at 0.24 to 0.39 and 0.54; the median window is at 0.79.
"""
import json, os, sys
import numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import resample_poly

SPK = os.environ.get('SPK', '/tmp/wes/spk.onnx'); NET = None
WIN, HOP = 2.5, 1.25


def direction(y, s):
    global NET
    import torch, torchaudio.compliance.kaldi as K
    if NET is None:
        import onnxruntime as ort
        torch.set_num_threads(1); o = ort.SessionOptions(); o.intra_op_num_threads = 1; NET = ort.InferenceSession(SPK, o, providers=['CPUExecutionProvider'])
    z = resample_poly(y, 1, s // 16000).astype('float32') if s != 16000 else y
    f = K.fbank(torch.from_numpy(z)[None] * 32768, num_mel_bins=80, frame_length=25, frame_shift=10, sample_frequency=16000, window_type='hamming', dither=0.); f = (f - f.mean(0)).numpy()[None]
    e = NET.run(None, {NET.get_inputs()[0].name: f})[0][0]; return e / np.linalg.norm(e)


def one(p):
    y, s = sf.read(p, dtype='float32'); y = y if y.ndim == 1 else y[:, 0]; h = int(.01 * s); n = len(y) // h
    e = np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)); on = np.where(e > .06 * np.percentile(e, 90))[0]; a, b = on[0] * h, (on[-1] + 1) * h; y = y[a:b]; L = len(y) / s; W = []; t = 0.
    speech = e[on[0]:on[-1] + 1] > .06 * np.percentile(e, 90)
    while True:
        u = min(t, max(0., L - WIN)); v = min(L, u + WIN)
        if speech[int(u * 100):int(v * 100)].mean() > .45: W.append((round(u + a / s, 2), round(v + a / s, 2), direction(y[int(u * s):int(v * s)], s)))      # a window that is mostly pause says nothing
        if v >= L - .3: break
        t += HOP
    return p, direction(y, s), W


def run(files, workers=2):
    with ProcessPoolExecutor(workers) as ex: return {p: (e, W) for p, e, W in ex.map(one, files, chunksize=6)}


def marks(R, c):
    return {p: dict(line=round(float(e @ c), 3), low=round(min((float(w @ c) for *_, w in W), default=1.), 3), win=[(a, b, round(float(w @ c), 2)) for a, b, w in W]) for p, (e, W) in R.items()}


if __name__ == '__main__':
    out, nar, *F = sys.argv[1:]; R = run(F, int(os.environ.get('JOBS', 2)))
    if not os.path.exists(nar): c = np.mean([e for e, _ in R.values()], 0); np.save(nar, c / np.linalg.norm(c))
    c = np.load(nar); M = marks(R, c); json.dump(M, open(out, 'w')); v = np.array([m['line'] for m in M.values()]); w = np.array([m['low'] for m in M.values()])
    print(len(F), 'files; line: median %.2f, lowest tenth %.2f; weakest window: median %.2f, lowest tenth %.2f' % (np.median(v), np.percentile(v, 10), np.median(w), np.percentile(w, 10)))
