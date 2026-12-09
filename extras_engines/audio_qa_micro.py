#!/usr/bin/env python3
"""Clean-audio gate for the ultra-shorts and the IZ motivational songs.

    python3 audio_qa_micro.py clip.mp4 [--lines clip.lines.json] [--json rep.json] [--warn-only]

Exit code 1 when the mix fails, so a noisy clip cannot be handed off. Measured on
the decoded audio of the FINAL mp4 (what the viewer hears). Same limits as the
long-form gate (audio_qa.py), adapted to 6-7 s clips whose pauses are 0.1-0.3 s:

  always
    loudness      integrated loudness (EBU R128)                -15.5 .. -12.5 LUFS
    true peak                                                     <= -1 dBTP
    clipping      samples at full scale                           none
  narrated clips (--lines = the narration spans the engine wrote, plus the spans of
  its tonal one-shot accents: pop/ding/whoosh), re the voice RMS:
    bed in gaps   music in the lead-in and the gaps between lines           <= -15 dB
    bed in tail   the same in the music-only tail (>= 0.9 s, follow nudge)  <= -6 dB
                  (accent windows are left out of these two: they are not the bed)
    accents       loudness of the SFX accents in non-voice time             <= -6 dB
    rumble        energy < 100 Hz in all non-voice time                     <= -26 dB
    hiss          5-12 kHz energy in non-voice time when it is noise-like   <= -55 dB
                  (spectral flatness > 0.35; 1 = white noise, 0 = pure tones)
    noise bursts  worst single 85 ms non-voice window, 1-12 kHz, noise-like <= -35 dB
                  (catches one whoosh/riser burst that a pooled mean would hide)
  sung clips (no --lines: the song carries the voice), re the whole mix:
    hiss          5-12 kHz where the song is near silent (0.1 s windows >= 30 dB
                  under the mix: intro, breaks, fade), when noise-like       <= -55 dB
                  (the song's hi-hats fill 5-12 kHz everywhere else, so a hiss floor
                  can only be heard and measured there)

Windows are 4096 samples at 48 kHz (85 ms, Hann, 75 % overlap), short enough for
the 0.2-0.3 s lead-in and the tail, long enough for an 11.7 Hz resolution.
"""
import argparse, json, re, subprocess, sys
import numpy as np

SR = 48000
NW = 4096
LIM = dict(lufs=(-15.5, -12.5), tp=-1.0, bed_gaps=-15.0, bed_tail=-6.0, accents=-6.0, rumble=-26.0,
           hiss=-55.0, burst=-35.0, sung_hiss=-55.0, flat=0.35)


def decode(path, mono=True):
    """Decoded audio at 48 kHz. mono=True averages the channels (ffmpeg's -ac 1 downmix
    can scale in-phase stereo above full scale, which would fake 'clipping')."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vn", "-ac", "2",
                          "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    st = np.frombuffer(raw, np.float32).reshape(-1, 2)
    return st.mean(axis=1).astype(np.float32) if mono else st


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vn",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    p = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", tail)
    return (float(i.group(1)) if i else None,
            float(p.group(1)) if p and p.group(1) != "-inf" else None)


def db(x):
    return 20 * np.log10(max(float(x), 1e-10))


def rms(x):
    return float(np.sqrt(np.mean(np.square(x, dtype=np.float64)))) if len(x) else 0.0


_WIN = np.hanning(NW)
_F = np.fft.rfftfreq(NW, 1 / SR)


def windows(chunks, hop=NW // 4):
    """Power spectra of Hann windows inside each chunk (chunks shorter than a window are
    zero-padded once, centred, so a short gap still gets one window)."""
    out = []
    for c in chunks:
        if len(c) < NW // 3:
            continue
        if len(c) < NW:
            c = np.pad(c, ((NW - len(c)) // 2, NW - len(c) - (NW - len(c)) // 2))
        for i in range(0, len(c) - NW + 1, hop):
            out.append(np.abs(np.fft.rfft(c[i:i + NW] * _WIN)) ** 2)
    return out


def band(specs, lo, hi):
    """Per-window band power (as a time-domain mean square) and spectral flatness."""
    sel = (_F >= lo) & (_F < hi)
    pw, fl = [], []
    for X in specs:
        b = X[sel] + 1e-20
        pw.append(2 * b.sum() / (NW * np.sum(_WIN ** 2)))
        fl.append(np.exp(np.mean(np.log(b))) / np.mean(b))
    return np.array(pw), np.array(fl)


def check(path, lines=None):
    x = decode(path)
    dur = len(x) / SR
    rep, fails = {"file": path, "seconds": round(dur, 2)}, []
    lufs, tp = loudness(path)
    rep["lufs"], rep["true_peak_dbtp"] = lufs, tp
    if lufs is None or not (LIM["lufs"][0] <= lufs <= LIM["lufs"][1]):
        fails.append(f"loudness {lufs} LUFS outside {LIM['lufs']}")
    if tp is not None and tp > LIM["tp"]:
        fails.append(f"true peak {tp} dBTP > {LIM['tp']}")
    clip = int(np.sum(np.abs(decode(path, mono=False)) >= 0.999))
    rep["clipped_samples"] = clip
    if clip:
        fails.append(f"{clip} clipped samples")

    if lines:
        side = json.load(open(lines))
        if isinstance(side, dict):
            spans, acc = side["lines"], side.get("accents", [])
        else:
            spans, acc = side, []
        spans = sorted((max(0.0, a), min(dur, b)) for a, b in spans)
        v = rms(np.concatenate([x[int(a * SR):int(b * SR)] for a, b in spans]))
        rep["voice_rms_db"] = round(db(v), 1)
        # non-voice time: lead-in, gaps, tail; skip 60 ms after a line, 40 ms before the
        # next, the first 30 ms and the last 80 ms (fades)
        edges = [0.03] + [t for a, b in spans for t in (a - 0.04, b + 0.06)] + [dur - 0.08]
        gaps = [(edges[i], edges[i + 1]) for i in range(0, len(edges) - 1, 2) if edges[i + 1] - edges[i] >= 0.08]
        short = [x[int(a * SR):int(b * SR)] for a, b in gaps if b - a < 0.9]
        long_ = [x[int(a * SR):int(b * SR)] for a, b in gaps if b - a >= 0.9]
        rep["gaps_s"] = round(sum(len(g) for g in short) / SR, 2)
        rep["tail_s"] = round(sum(len(g) for g in long_) / SR, 2)
        if not short and not long_:
            fails.append("no non-voice time to measure (check the lines file)")
        def cut(gs, keep_acc):
            """Samples of the gaps either outside (keep_acc=False) or inside the accent spans."""
            out = []
            for a, b in gs:
                m = np.zeros(int(b * SR) - int(a * SR), bool)
                for c0, c1 in acc:
                    i0, i1 = max(0, int((c0 - a) * SR)), min(len(m), int((c1 - a) * SR))
                    if i1 > i0:
                        m[i0:i1] = True
                seg = x[int(a * SR):int(a * SR) + len(m)]
                out.append(seg[m] if keep_acc else seg[~m])
            return [o for o in out if len(o)]
        bed_s = cut([g for g in gaps if g[1] - g[0] < 0.9], False)
        bed_l = cut([g for g in gaps if g[1] - g[0] >= 0.9], False)
        acc_x = cut(gaps, True)
        if acc_x:
            rep["accents_db"] = round(db(rms(np.concatenate(acc_x))) - db(v), 1)
            if rep["accents_db"] > LIM["accents"]:
                fails.append(f"SFX accents only {-rep['accents_db']} dB under the voice (needs >= {-LIM['accents']} dB)")
        for key, ps, lim in (("bed_gaps_db", bed_s, LIM["bed_gaps"]), ("bed_tail_db", bed_l, LIM["bed_tail"])):
            if ps and sum(len(p) for p in ps) >= SR // 20:
                rep[key] = round(db(rms(np.concatenate(ps))) - db(v), 1)
                if rep[key] > lim:
                    fails.append(f"{key[:-3].replace('_', ' ')}: music/SFX only {-rep[key]} dB under the voice "
                                 f"(needs >= {-lim} dB)")
        S = windows(short + long_)
        if S:
            lo, _ = band(S, 20, 100)
            rep["rumble_db"] = round(db(np.sqrt(lo.mean())) - db(v), 1)
            if rep["rumble_db"] > LIM["rumble"]:
                fails.append(f"low rumble in non-voice time at {rep['rumble_db']} dB re voice (limit {LIM['rumble']})")
            hi, hf = band(S, 5000, 12000)
            rep["hiss_db"], rep["hiss_flatness"] = round(db(np.sqrt(hi.mean())) - db(v), 1), round(float(np.median(hf)), 2)
            if rep["hiss_db"] > LIM["hiss"] and rep["hiss_flatness"] > LIM["flat"]:
                fails.append(f"noise-like hiss in non-voice time at {rep['hiss_db']} dB re voice, "
                             f"flatness {rep['hiss_flatness']} (limit {LIM['hiss']} dB)")
            br, bf = band(S, 1000, 12000)
            noisy = bf > LIM["flat"]
            worst = db(np.sqrt(br[noisy].max())) - db(v) if noisy.any() else -120.0
            rep["worst_noise_burst_db"] = round(worst, 1)
            if worst > LIM["burst"]:
                fails.append(f"a noise-like burst (whoosh/riser) at {worst:.1f} dB re voice (limit {LIM['burst']})")
    else:
        # Sung clips: the song's own hi-hats/shakers are noise-like by nature and fill the
        # 5-12 kHz band, so a hiss floor can only show where the music is near silent
        # (intros, fades, breaks): windows >= 30 dB under the mix RMS. There the 5-12 kHz
        # band must stay <= -55 dB re mix when it is noise-like. Added SFX are checked
        # at build time (micro_clean_audio.assert_tonal).
        n = SR // 10
        fr = x[: len(x) // n * n].reshape(-1, n)
        r = np.sqrt(np.mean(fr.astype(np.float64) ** 2, axis=1))
        loud = rms(x)
        quiet = [q for q, rr in zip(fr, r) if 1e-5 < rr <= loud * 10 ** (-30 / 20)]
        rep["near_silent_s"] = round(len(quiet) * 0.1, 1)
        S = windows(quiet)
        if S:
            hi, hf = band(S, 5000, 12000)
            rep["hiss_near_silent_db"] = round(db(np.sqrt(hi.mean())) - db(loud), 1)
            rep["hiss_flatness"] = round(float(np.median(hf)), 2)
            if rep["hiss_near_silent_db"] > LIM["sung_hiss"] and rep["hiss_flatness"] > LIM["flat"]:
                fails.append(f"hiss where the song is near silent at {rep['hiss_near_silent_db']} dB re mix, "
                             f"flatness {rep['hiss_flatness']} (limit {LIM['sung_hiss']} dB)")
        S = windows([x], hop=NW // 2)
        hi, hf = band(S, 5000, 12000)
        rep["sizzle_db"] = round(10 * np.log10(np.percentile(hi, 10) + 1e-20) - db(loud), 1)   # info only

    rep["pass"] = not fails
    rep["fails"] = fails
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("--lines")
    ap.add_argument("--json")
    ap.add_argument("--warn-only", action="store_true")
    a = ap.parse_args()
    rep = check(a.clip, a.lines)
    for k, v in rep.items():
        if k != "fails":
            print(f"  {k:22s} {v}")
    for f in rep["fails"]:
        print("  FAIL:", f)
    print("AUDIO QA:", "PASS" if rep["pass"] else "FAIL", flush=True)
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=1)
    sys.exit(0 if rep["pass"] or a.warn_only else 1)


if __name__ == "__main__":
    main()
