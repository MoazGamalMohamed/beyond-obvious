# Clean audio for the extras (from Dec 9, 2026)

moaz (Dec 8): "just keep it for the upcoming work, i noticed more in the ultrashort videos but
just take care of that." Going forward only: already-built December/January clips stay as they
are unless they are rebuilt anyway.

## What was wrong (measured on the January clips)

| Engine | Noise source | Old clip, measured |
|---|---|---|
| BO ultras | whoosh = 60 % white noise, riser = 50 % noise baked into the bed, 90 ms duck, bed normalised to its own peak | BO-M08: hiss in the gaps -21 dB re voice (flatness 0.54), a noise burst at -11 dB, bed only 9 dB under the voice |
| WL ultras | impact/whoosh/rewind/swish/riser/boom all built from white noise, a swish on every camera cut, 120 ms duck | WL-M19: noise bursts +1.5 dB ABOVE the voice, hiss -7 dB re voice |
| IZ ultras | band-passed white-noise whoosh on each act change | song itself is clean (afftdn denoise changes nothing: its bright 5-12 kHz band is hi-hats, not hiss) |
| IZ motivational songs | no SFX or bed is mixed in; the song is used as is | all 5 January songs pass the gate |

## The clean mix (micro_clean_audio.py, ported from the long-form fix)

- Tonal SFX only: whoosh, rewind, swish, riser, impact, boom, drumroll, pop, ding (no white noise).
  `assert_tonal()` stops the build if the SFX layer is noise-like (flatness >= 0.2; white noise 0.56).
- Slow side-chain duck: look-ahead 0.12 s, hold 0.45 s, attack 0.12 s, release 0.6 s (no pumping).
- Bed set relative to the voice RMS: -15 dB in pauses, -24 dB under the voice, lifted +6 dB in
  the music-only tail (follow nudge). Bed band-limited to 140 Hz - 7 kHz (4th order).
- SFX bus at 0.2 (accents ~6 dB under the voice). TTS lines get 6 ms / 40 ms edge fades.
- WL micros: no swish on every cut.

Switches (on for every new clip, off for the legacy Dec/Jan specs):
- BO: `META = dict(..., **K.NUDGE)` now carries `clean_audio=True`.
- WL: `wl_micro.render` sets `ep.CLEAN_MIX = True` unless the spec is `legacy_loop`.
- IZ ultras: `IZ_CLEAN=1` by default (`IZ_CLEAN=0` = old SFX).
- Motivational: the gate runs after every non-draft render.

## The gate (audio_qa_micro.py), run on the FINAL mp4 by every engine

The build exits non-zero and the clip is not handed off if it fails.

    python3 audio_qa_micro.py clip.mp4 --lines clip.lines.json    # narrated (BO, WL)
    python3 audio_qa_micro.py clip.mp4                            # sung (IZ ultras, songs)

Limits: -15.5..-12.5 LUFS, true peak <= -1 dBTP, no clipping. Narrated, re voice RMS: bed in
gaps <= -15 dB, bed in the tail <= -6 dB, accents <= -6 dB, rumble < 100 Hz <= -26 dB, noise-like
hiss 5-12 kHz <= -55 dB, worst noise-like burst <= -35 dB. Sung: 5-12 kHz noise-like content
where the song is near silent <= -55 dB re mix.

## Test results (Dec 9)

| Clip | Old mix | Clean mix |
|---|---|---|
| BO-M08 bees (re-rendered as a Feb-style test) | FAIL: hiss -21 dB, burst -11 dB, bed -9 dB | PASS: hiss -60 dB (tonal, flatness 0.08), no bursts, bed -20 dB |
| WL-M19 Jupiter (test) | FAIL: hiss -7 dB, burst +1.5 dB, rumble -9 dB | PASS: no bursts, hiss tonal (0.20), accents -10 dB |
| IZ "piece of cake" (test) | noise whoosh | PASS, SFX layer tonal |
| IZ-MOT04..08 songs | PASS | unchanged |
