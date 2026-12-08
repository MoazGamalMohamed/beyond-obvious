#!/usr/bin/env python3
"""Clean-audio gate for a finished film (long-form or short).

    python3 audio_qa.py film.mp4 [--srt film.en.srt] [--json report.json] [--warn-only]

Exit code 1 when the mix fails, so a noisy mix cannot ship. Measured on the
decoded audio of the final file (an independent check of what viewers hear):

  loudness      integrated loudness (EBU R128) and true peak            -14 LUFS, <= -1 dBTP
  clipping      samples at full scale                                      none
  with --srt (narration cues), all relative to the voice's own RMS:
  bed between lines   music/ambience in the 0.35-0.9 s pauses between lines     <= -15 dB
  bed long pauses     the same in pauses >= 0.9 s (chapter turns, held beats)   <= -6 dB
  rumble              energy below 100 Hz in all pauses (drone, rumble, hum)     <= -26 dB
  hiss                energy 5-12 kHz in the pauses when it is noise-like        <= -55 dB
                      (spectral flatness > 0.35; 1 = white noise, 0 = pure tones)
  without --srt (music under the whole clip): the quietest 10 % of the clip is
  checked for noise-like hiss (<= -45 dB re the whole mix).

Why these numbers: broadcast practice keeps music 20-25 dB under a voice-over;
the old WL bed sat only ~2 dB under the voice in every pause, a 55/110 Hz drone
pumped between words, and the fast (90 ms) ducking gain rippled with the voice,
smearing the bed into noise-like hiss (flatness 0.84 at -47 dB re voice). Old
films fail this gate; the Dec 9 mix passes with wide margins.
"""
import argparse, json, re, subprocess, sys
import numpy as np

SR = 48000
LIM = dict(lufs=(-15.5, -12.5), tp=-1.0, bed_lines=-15.0, bed_long=-6.0, rumble=-26.0,
           hiss=-55.0, flat=0.35)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vn", "-ac", "1",
                          "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vn",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    p = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", tail)
    return (float(i.group(1)) if i else None,
            float(p.group(1)) if p and p.group(1) != "-inf" else None)


def srt_cues(path):
    t = open(path, encoding="utf-8").read()
    f = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
    return [(f(a), f(b)) for a, b in
            re.findall(r"(\d+:\d+:\d+,\d+)\s*-->\s*(\d+:\d+:\d+,\d+)", t)]


def db(x):
    return 20 * np.log10(max(float(x), 1e-10))


def rms(x):
    return float(np.sqrt(np.mean(np.square(x, dtype=np.float64)))) if len(x) else 0.0


def band_stats(chunks, lo, hi):
    """Mean band power (as an RMS amplitude) and mean spectral flatness in [lo, hi)
    over 0.5 s Hann windows of the given chunks."""
    n = SR // 2
    win = np.hanning(n)
    f = np.fft.rfftfreq(n, 1 / SR)
    sel = (f >= lo) & (f < hi)
    pw, fl = [], []
    for c in chunks:
        for i in range(0, len(c) - n + 1, n // 2):
            X = np.abs(np.fft.rfft(c[i:i + n] * win)) ** 2
            band = X[sel] + 1e-20
            # Parseval: band power of the windowed frame as a time-domain mean square
            pw.append(2 * band.sum() / (n * np.sum(win ** 2)))
            fl.append(np.exp(np.mean(np.log(band))) / np.mean(band))
    if not pw:
        return None, None
    return float(np.sqrt(np.mean(pw))), float(np.median(fl))


def check(path, srt=None):
    x = decode(path)
    rep, fails = {"file": path, "seconds": round(len(x) / SR, 1)}, []
    lufs, tp = loudness(path)
    rep["lufs"], rep["true_peak_dbtp"] = lufs, tp
    if lufs is None or not (LIM["lufs"][0] <= lufs <= LIM["lufs"][1]):
        fails.append(f"loudness {lufs} LUFS outside {LIM['lufs']}")
    if tp is not None and tp > LIM["tp"]:
        fails.append(f"true peak {tp} dBTP > {LIM['tp']}")
    clip = int(np.sum(np.abs(x) >= 0.999))
    rep["clipped_samples"] = clip
    if clip:
        fails.append(f"{clip} clipped samples")

    if srt:
        cues = srt_cues(srt)
        sp = [x[int(a * SR):int(b * SR)] for a, b in cues]
        v = rms(np.concatenate(sp)) if sp else 0.0
        rep["voice_rms_db"] = round(db(v), 1)

        def pauses(lo, hi):      # skip the line's last 60 ms and 40 ms before the next line
            return [x[int((cues[i][1] + 0.06) * SR):int((cues[i + 1][0] - 0.04) * SR)]
                    for i in range(len(cues) - 1) if lo <= cues[i + 1][0] - cues[i][1] < hi]
        short, long_ = pauses(0.35, 0.9), pauses(0.9, 1e9)
        allp = short + long_
        g = np.concatenate(allp) if allp else np.zeros(0, np.float32)
        rep["pauses_checked"], rep["pause_seconds"] = len(allp), round(len(g) / SR, 1)
        if len(g) < SR * 3:
            fails.append("fewer than 3 s of pauses to measure (check the captions file)")
        else:
            for key, ps, lim in (("bed_between_lines_db", short, LIM["bed_lines"]),
                                 ("bed_long_pauses_db", long_, LIM["bed_long"])):
                if ps:
                    rep[key] = round(db(rms(np.concatenate(ps))) - db(v), 1)
                    if rep[key] > lim:
                        fails.append(f"{key.replace('_db', '').replace('_', ' ')}: music/ambience only "
                                     f"{-rep[key]} dB under the voice (needs >= {-lim} dB)")
            lo, _ = band_stats([g], 20, 100)
            rep["rumble_db"] = round(db(lo) - db(v), 1)
            if rep["rumble_db"] > LIM["rumble"]:
                fails.append(f"low rumble/drone in pauses at {rep['rumble_db']} dB re voice "
                             f"(limit {LIM['rumble']} dB)")
            for key, ps in (("hiss_between_lines", short), ("hiss_long_pauses", long_)):
                if not ps:
                    continue
                hi, fl = band_stats([np.concatenate(ps)], 5000, 12000)
                rep[key + "_db"], rep[key + "_flatness"] = round(db(hi) - db(v), 1), round(fl, 2)
                if db(hi) - db(v) > LIM["hiss"] and fl > LIM["flat"]:
                    fails.append(f"{key.replace('_', ' ')}: noise-like hiss at {rep[key + '_db']} dB re voice, "
                                 f"flatness {fl:.2f} (limit {LIM['hiss']} dB)")
    else:
        n = SR // 2                                      # 0.5 s frames = analysis window
        fr = x[: len(x) // n * n].reshape(-1, n)
        r = np.sqrt(np.mean(fr.astype(np.float64) ** 2, axis=1))
        loud = rms(x)
        quiet = [q for q, rr in zip(fr, r) if rr <= np.percentile(r, 10)]
        hi, fl = band_stats(quiet, 5000, 12000) if quiet else (None, None)
        rep["hiss_quiet_db"] = round(db(hi) - db(loud), 1) if hi else None
        rep["hiss_flatness"] = round(fl, 2) if fl is not None else None
        if hi and db(hi) - db(loud) > LIM["hiss"] + 10 and fl > LIM["flat"]:
            fails.append(f"hiss in the quiet parts at {rep['hiss_quiet_db']} dB re mix, flatness {fl:.2f}")

    rep["pass"] = not fails
    rep["fails"] = fails
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--srt")
    ap.add_argument("--json")
    ap.add_argument("--warn-only", action="store_true")
    a = ap.parse_args()
    rep = check(a.film, a.srt)
    for k, v in rep.items():
        if k not in ("fails",):
            print(f"  {k:16s} {v}")
    for f in rep["fails"]:
        print("  FAIL:", f)
    print("AUDIO QA:", "PASS" if rep["pass"] else "FAIL", flush=True)
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=1)
    sys.exit(0 if rep["pass"] or a.warn_only else 1)


if __name__ == "__main__":
    main()
