"""Final sound mix: narration on top, a real music bed ducked under the voice, sound effects, a whoosh at every cut.

python mix.py EP.py TIMELINE.json VO.wav MUSIC.mp3 SHOTS.json OUT.wav [--music-start S] [--lufs -14]

- the music (Kevin MacLeod, CC BY) sits ~18 dB under the voice while it speaks and comes up in the gaps and at the end
- every shot change gets a soft whoosh; the episode's sfx(T) list adds the story sounds
- the result is loudness-normalised (EBU R128) to -14 LUFS, true peak -1.5 dB
"""
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sys as _s; _s.path.insert(0,'/tmp/wt/l6/fisabil/howpuzzle'); import sfx as FX          # noqa: E402
from post import TL, load_ep   # noqa: E402

SR = FX.SR
BED_GAP, BED_VOICE = -6.5, -15.0      # music level between the lines / under the voice (dB re voice)
GAIN = {   # level of each effect relative to the voice's loud parts (dB)
    "whoosh": -17, "pop": -12, "boing": -12, "clang": -15, "ding": -14, "tick": -16, "thud": -9, "boom": -7,
    "rumble": -10, "splash": -11, "bubble": -13, "fizz": -15, "air": -16, "leak": -17, "pump": -13, "dig": -13,
    "pour": -15, "sting": -11, "groan": -14, "riser": -13, "laugh": -12, "camel": -12, "coins": -14, "stamp": -9,
    "countdown": -13,
}


def read_wav(p):
    with wave.open(p) as w:
        assert w.getframerate() == SR, p
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
    return x


def decode(path, start=0.0):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", path, "-f", "f32le", "-ac", "2", "-ar",
                          str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def energetic_start(tr, win=1.0):
    """offset (s) of the first moment the track reaches its full energy: skip quiet intros."""
    mono = tr.mean(1)
    k = int(win * SR)
    e = np.array([np.sqrt((mono[i:i + k] ** 2).mean()) for i in range(0, max(1, len(mono) - k), k // 2)])
    i = int(np.argmax(e >= 0.85 * np.percentile(e, 90)))
    return i * (k // 2) / SR


def smooth_env(x, att=0.03, rel=0.35):
    """one-pole attack/release follower on |x| (block of 10 ms for speed)."""
    blk = SR // 100
    nb = len(x) // blk + 1
    pad = np.zeros(nb * blk, np.float32)
    pad[:len(x)] = np.abs(x)
    lv = np.sqrt((pad.reshape(nb, blk) ** 2).mean(1))
    out = np.zeros(nb, np.float32)
    a_att, a_rel = np.exp(-0.01 / att), np.exp(-0.01 / rel)
    v = 0.0
    for i, s in enumerate(lv):
        a = a_att if s > v else a_rel
        v = a * v + (1 - a) * s
        out[i] = v
    return np.repeat(out, blk)[:len(x)]


def _peak(f0, gain_db, q):
    """RBJ peaking biquad (b, a)."""
    A, w = 10 ** (gain_db / 40), 2 * np.pi * f0 / SR
    al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A]); a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    return b / a[0], a / a[0]


def voice_eq(x):
    """Lighter, clearer voice (moaz Dec 19: "why the sound is heavy"): cut rumble below 100 Hz, take 3 dB of
    boom out around 220 Hz, add 3 dB presence at 3.2 kHz and a little air at 8 kHz."""
    from scipy.signal import butter, sosfilt, lfilter
    y = sosfilt(butter(2, 100, "highpass", fs=SR, output="sos"), x)
    for f0, g, q in ((220, -3.0, 1.0), (3200, 3.0, 0.9), (8000, 2.0, 0.7)):
        b, a = _peak(f0, g, q)
        y = lfilter(b, a, y)
    return y.astype(np.float32)


def db(x):
    return 10 ** (x / 20)


def main():
    a = sys.argv[1:]
    ep_path, tl_path, vo_path, music, shots_path, out = a[:6]
    opt = {a[i]: a[i + 1] for i in range(6, len(a) - 1) if a[i].startswith("--")}
    T = TL(tl_path)
    T.k, T.dur = json.load(open(tl_path))['knocks'], json.load(open(tl_path))['end']
    ep = load_ep(ep_path)
    n = int(T.dur * SR)
    vo = np.zeros(n, np.float32)
    v = read_wav(vo_path)[:n]
    vo[:len(v)] = v
    vo = voice_eq(vo)
    # voice reference level = RMS of its loud (speaking) parts
    env = smooth_env(vo, 0.01, 0.12)
    speak = env > 0.25 * env.max()
    ref = float(np.sqrt((vo[speak] ** 2).mean()))

    # music: one bed, or a CUE SHEET (ep.music_cues(T)) where the music changes with the story: a hook cue,
    # a build cue, a hard stop + new cue at the turn, a bright cue for the payoff. Each cue starts at the
    # loudest, most energetic part of its track ("start": None) so it hooks at once.
    mdir = os.path.dirname(os.path.abspath(music))
    cues = ep.music_cues(T) if hasattr(ep, "music_cues") else [(0.0, os.path.basename(music),
                                                               float(opt.get("--music-start", 0)), 0.0)]
    from scipy.signal import butter, sosfilt     # keep the bed light: no sub-bass under the voice
    hp = butter(2, 110, "highpass", fs=SR, output="sos")
    m = np.zeros((n, 2), np.float32)
    gap = int(0.35 * SR)                 # silence before each new cue: the "drop" lands on it
    for k, (t0, fname, start, gdb) in enumerate(cues):
        t1 = cues[k + 1][0] if k + 1 < len(cues) else T.dur
        i0, i1 = int(t0 * SR), int(t1 * SR)
        if k + 1 < len(cues):
            i1 = max(i0 + SR, i1 - gap)
        tr = decode(os.path.join(mdir, fname), 0.0)
        if start is None:
            start = energetic_start(tr)
        tr = tr[int(start * SR):]
        xf = int(1.5 * SR)
        while len(tr) < i1 - i0:            # loop with a crossfade so the seam is not heard
            r = np.linspace(0, 1, xf)[:, None]
            tr = np.concatenate([tr[:-xf], tr[-xf:] * (1 - r) + tr[:xf] * r, tr[xf:]])
        seg = sosfilt(hp, tr[: i1 - i0], axis=0).astype(np.float32)
        seg /= float(np.sqrt((seg ** 2).mean())) + 1e-9     # every cue at the same loudness
        seg *= db(gdb)
        L = len(seg)
        fi, fo = min(int(0.02 * SR), L), min(int(0.12 * SR), L)
        seg[:fi] *= np.linspace(0, 1, fi)[:, None]
        seg[L - fo:] *= np.linspace(1, 0, fo)[:, None]
        m[i0: i0 + L] += seg
    # ONE track used smart (moaz Dec 19 18:36: several tracks felt incoherent): ep.music_moves(T) shapes it.
    #   ("muffle", t0, t1): low-pass ~700 Hz, as if heard through a wall: tension, the problem, thinking time
    #   ("cut", t0, t1):    the music stops dead; it comes back full on t1 (the drop lands on the reveal)
    #   ("lift", t0, t1):   +3 dB, the payoff
    t = np.arange(n) / SR
    if hasattr(ep, "music_moves"):
        lp = sosfilt(butter(4, 700, "lowpass", fs=SR, output="sos"), m, axis=0).astype(np.float32) * 1.35
        wm = np.zeros(n, np.float32)
        gm = np.ones(n, np.float32)
        for kind, t0, t1 in ep.music_moves(T):
            if kind == "muffle":
                wm = np.maximum(wm, np.clip(np.minimum((t - t0) / 0.4, (t1 - t) / 0.25), 0, 1))
            elif kind == "cut":
                gm *= 1 - np.clip(np.minimum((t - t0) / 0.06, (t1 - t) / 0.02), 0, 1)
            elif kind == "lift":
                gm *= 1 + (db(3.0) - 1) * np.clip(np.minimum((t - t0) / 0.3, (t1 - t) / 0.6), 0, 1)
        m = (m * (1 - wm)[:, None] + lp * wm[:, None]) * gm[:, None]
    m_rms = 1.0
    duck = smooth_env(vo, 0.04, 0.45)
    duck = np.clip(duck / (0.35 * env.max()), 0, 1)
    g = ref / m_rms * (db(BED_GAP) * (1 - duck) + db(BED_VOICE) * duck)
    g *= np.clip(t / 0.25, 0, 1) * np.clip((T.dur - t) / 1.2, 0, 1)
    mix = m * g[:, None]

    # effects
    def put(name, t0, gain_db=0.0):
        s = FX.make(name) * ref * 3.0 * db(GAIN.get(name, -14) + gain_db)
        i = int(max(0.0, t0) * SR)
        if i >= n:
            return
        s = s[: n - i]
        mix[i: i + len(s)] += s[:, None]

    shots = json.load(open(shots_path))["shots"]
    for s in shots[1:]:
        put("whoosh", s["t0"] - 0.17)
    for name, t0, *rest in ep.sfx(T):
        put(name, t0, rest[0] if rest else 0.0)

    mix += vo[:, None]
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    pk = np.abs(mix).max()
    if pk > 0.98:
        mix *= 0.98 / pk
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    lufs = opt.get("--lufs", "-14")
    # two-pass loudnorm (linear) so the voice/music balance is kept exactly
    r = subprocess.run(["ffmpeg", "-v", "info", "-hide_banner", "-i", tmp, "-af",
                        f"loudnorm=I={lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = r.stderr[r.stderr.rfind("{"): r.stderr.rfind("}") + 1]
    st = json.loads(js)
    af = (f"loudnorm=I={lufs}:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
          f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", af, "-ar", str(SR), out], check=True)
    os.unlink(tmp)
    print(out, "input LUFS", st["input_i"], "->", lufs)


if __name__ == "__main__":
    main()
