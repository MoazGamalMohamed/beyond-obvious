# -*- coding: utf-8 -*-
"""The two Fi Sabil voices are LOCKED before any voicing starts (moaz, Dec 9: "just lock the two identities before
you start and don't jump to others").

What went wrong (the "third voice", Dec 7-9): the voice model (VoiceTut, a zero-shot model) was trained on 20
Egyptian speakers. Mariam and Mohammed are two of them, cloned from one fixed reference clip each. For one phrase a
take can slide into the sound of ANOTHER of those 20 speakers. A speaker-recognition model hears it plainly:
A02 «ست شهور ليل» = Hassan, A10 «بلية صغيرة» = Ali/Tarek, A19 «سبع مرات؟!» = Hassan, B17 «جرّب كده» = Tarek,
Titan A38 «خلاص» = Ramy (a man's voice inside Mariam's line). The old check (eg_voiceid) measured only PITCH, so a
jump to another speaker at a normal pitch went through.

The lock:
  1. voice_lock.json is written ONCE (`python eg_voicelock.py build`): for every one of the model's 20 speakers, the
     sha256 of its reference clip and its identity print (WavLM-base-plus-sv x-vector, mean over 1 s windows of the
     clip). Mohammed (P) and Mariam (E) are the only voices a Fi Sabil line may be voiced with.
  2. assert_locked(voice): voicing refuses to start if the voice is not one of the two, or if its reference clip on
     this machine is not byte-identical to the locked one (another model snapshot, a "lively" re-shaped reference,
     an FS_VOICE_* override): the identity can never change under us.
  3. check(wav, voice): every 1 s stretch of a take (hop 0.25 s) must be recognised as ITS OWN speaker:
       * never clearly closer to a speaker of the other sex (a man inside Mariam's line, a woman inside Mohammed's);
       * never far from its own print, and when it is not surely its own (<0.80), no other speaker may be closer
         (thresholds below).
     It runs on every take (fisabil_tts.full_check, so a take that jumps is never picked) and on the shipped audio
     (vo_gate). Among the takes that pass, the one closest to the locked identity is kept (fisabil_tts.synth_best).
  4. The shipped audio is the take itself: no pitch re-shaping afterwards (fs_words no longer runs the "liven"
     pitch-widening, which pushed high notes higher and low notes lower and made one character sound like two).

Calibration (Dec 9, all 836 shipped lines + the takes moaz heard as a third voice, recovered from git):
A02 L5 -0.34, A07 L2 -0.30, A10 L2 -0.38, A19 L5 -0.32, B17 L5 -0.25 (cross-sex margin); Titan A38 L5 -0.12.
"""
import glob, hashlib, json, os

import numpy as np

VERSION = "lock1"
HERE = os.path.dirname(os.path.abspath(__file__))
LOCK = os.path.join(HERE, "voice_lock.json")
MODEL = "microsoft/wavlm-base-plus-sv"
LOCKED = {"P": "Mohammed", "E": "Mariam"}
WIN, HOP, SR = 1.0, 0.25, 16000
RMS_MIN = 0.01                 # a window quieter than this is a pause: not judged
# A 1 s stretch fails when (calibrated Dec 9 on all 836 shipped lines + every take moaz heard as a third voice:
# A02 L5, A07 L2, A10 L2, A19 L5, B17 L5, A16 L2 and the Titan short A38 are all caught):
XG_HARD = -0.10                # it is closer to a speaker of the OTHER sex than to its own print by more than 0.10
OWN_MIN = 0.65                 # or it is far from its own print (<0.65: not Mariam / not Mohammed at all)
OWN_SURE = 0.80                # or, while not clearly its own (<0.80), another speaker is closer:
XG_MIN = 0.0                   #    any speaker of the other sex closer than its own print,
SG_MIN = -0.15                 #    or another speaker of the same sex closer by more than 0.15

_M = {}


def _refdir():
    g = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--mohammedaly22--VoiceTut-TTS/snapshots/*/"
                                     "reference_speakers/references.json"))
    if not g:
        from huggingface_hub import snapshot_download
        snapshot_download("mohammedaly22/VoiceTut-TTS", allow_patterns=["reference_speakers/*"])
        return _refdir()
    return os.path.dirname(g[0])


def _model():
    if "m" not in _M:
        import torch
        from transformers import AutoFeatureExtractor, WavLMForXVector
        _M["fe"] = AutoFeatureExtractor.from_pretrained(MODEL)
        _M["m"] = WavLMForXVector.from_pretrained(MODEL).eval()
        _M["torch"] = torch
    return _M


def _load(path):
    import soundfile as sf
    a, sr = sf.read(path, dtype="float32")
    a = a.mean(1) if a.ndim > 1 else a
    if sr != SR:
        import librosa
        a = librosa.resample(a, orig_sr=sr, target_sr=SR)
    return a


def _windows(a):
    w, h = int(WIN * SR), int(HOP * SR)
    if len(a) <= w:
        return [(0.0, np.pad(a, (0, w - len(a))))]
    out = []
    for s in range(0, len(a) - w + 1, h):
        seg = a[s:s + w]
        if np.sqrt((seg ** 2).mean()) >= RMS_MIN:
            out.append((s / SR, seg))
    return out


def _embed(segs):
    M = _model()
    if not segs:
        return np.zeros((0, 512), dtype=np.float32)
    with M["torch"].no_grad():
        x = M["fe"](list(segs), sampling_rate=SR, return_tensors="pt", padding=True)
        e = M["m"](**x).embeddings
        return M["torch"].nn.functional.normalize(e, dim=-1).numpy()


def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def build():
    """write voice_lock.json from the model's own reference clips (run once; commit the file)."""
    rd = _refdir()
    refs = json.load(open(os.path.join(rd, "references.json"), encoding="utf-8"))
    voices = {}
    for r in refs:
        name = r["speaker_name"]
        p = os.path.join(os.path.dirname(rd), r["audio_path"])
        E = _embed([s for _, s in _windows(_load(p))])
        c = E.mean(0)
        voices[name] = dict(sha256=_sha(p), clip=r["audio_path"], text=r["reference_text"], gender=r.get("gender"),
                            print=[round(float(x), 6) for x in c / np.linalg.norm(c)])
    json.dump(dict(version=VERSION, model=MODEL, locked=LOCKED, voices=voices), open(LOCK, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    print(f"locked {LOCKED} among {len(voices)} voices -> {LOCK}")


def _lock():
    if "lock" not in _M:
        d = json.load(open(LOCK, encoding="utf-8"))
        names = sorted(d["voices"])
        _M["lock"] = d
        _M["names"] = names
        _M["P"] = np.stack([np.array(d["voices"][n]["print"], dtype=np.float32) for n in names])
    return _M["lock"]


def assert_locked(voice):
    """refuse to voice with anything but the two locked identities, exactly as locked."""
    d = _lock()
    if voice not in d["locked"].values():
        raise SystemExit(f"voice {voice!r} is not one of the locked Fi Sabil voices {sorted(d['locked'].values())}")
    rd = _refdir()
    refs = {r["speaker_name"]: r for r in json.load(open(os.path.join(rd, "references.json"), encoding="utf-8"))}
    p = os.path.join(os.path.dirname(rd), refs[voice]["audio_path"])
    if _sha(p) != d["voices"][voice]["sha256"]:
        raise SystemExit(f"{voice}'s reference clip on this machine differs from the locked one ({p}): refusing to "
                         f"voice (the identity would change)")
    if os.environ.get("FS_LIVELY", "0") == "1":
        raise SystemExit("FS_LIVELY=1 re-shapes the locked reference clip: not allowed (voice lock)")
    return True


def measure(wav, voice):
    """[(t, own, best_other_sex, who_other_sex, best_same_sex, who_same_sex)] for every judged 1 s window."""
    _lock()
    names, P = _M["names"], _M["P"]
    own = names.index(voice)
    sex = {n: _M["lock"]["voices"][n]["gender"] for n in names}          # from the model's references.json
    other_sex = [i for i, n in enumerate(names) if sex[n] != sex[voice]]
    same_sex = [i for i, n in enumerate(names) if sex[n] == sex[voice] and i != own]
    W = _windows(_load(wav))
    S = _embed([s for _, s in W]) @ P.T
    out = []
    for (t, _), s in zip(W, S):
        io = other_sex[int(np.argmax(s[other_sex]))]
        is_ = same_sex[int(np.argmax(s[same_sex]))]
        out.append((round(t, 2), float(s[own]), float(s[io]), names[io], float(s[is_]), names[is_]))
    return out


def score(wav, voice):
    """the worst margin of the take (higher = more surely its own speaker): used to pick among passing takes."""
    rows = measure(wav, voice)
    if not rows:
        return 0.0
    return min(min(o - OWN_MIN, o - x - XG_HARD, (o - s - SG_MIN) if o < OWN_SURE else 1.0)
               for _t, o, x, _a, s, _b in rows)


def check(wav, voice):
    """[] when every stretch of the take is recognised as its own locked speaker, else readable problems."""
    bad = []
    for t, o, x, xn, s, sn in measure(wav, voice):
        if o - x < XG_HARD or (o < OWN_SURE and o - x < XG_MIN):
            bad.append(f"third voice at {t:.2f} s: sounds like {xn} (the other sex) more than {voice} "
                       f"({o:.2f} vs {x:.2f})")
        elif o < OWN_SURE and o - s < SG_MIN:
            bad.append(f"third voice at {t:.2f} s: sounds like {sn}, not {voice} ({o:.2f} vs {s:.2f})")
        elif o < OWN_MIN:
            bad.append(f"third voice at {t:.2f} s: not {voice}'s voice ({o:.2f} to the locked print)")
    # one problem per second is enough to read
    seen, out = set(), []
    for b in bad:
        k = b.split(" s:")[0][:-3]
        if k not in seen:
            seen.add(k); out.append(b)
    return out


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["build"]:
        build()
    else:
        for p in sys.argv[2:]:
            print(p, check(p, sys.argv[1]) or "OK")
