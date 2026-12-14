# -*- coding: utf-8 -*-
"""Generate EGYPTIAN VO for an episode with automatic, verified pronunciation (see fisabil_tts).
Refuses MSA / unknown / ambiguous words BEFORE any audio (unknown words get CALIMA-EGY proposals to add to
eg_lexicon.LEX). Usage: python fisabil_vo.py A|B [n] [i,j]  -> vo/<code>_<i>.wav + vo/<code>.json"""
import sys, os, json
import soundfile as sf, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
torch.set_num_threads(4)
from fisabil_eps import EPS, VOICE
import fisabil_masri as MS
import fisabil_tts as FT

EP = EPS[sys.argv[1]]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
ONLY = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
VO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo"); os.makedirs(VO, exist_ok=True)

probs = [f"{f}: {p}" for f in ("title", "hook") for p in MS.lint(EP[f])]
for i, (_, t, o) in enumerate(EP["lines"]):
    probs += [f"line {i}: {p}" for p in MS.lint(t) + MS.lint(o.get("cap", ""))]
    probs += [f"line {i}: no verified Egyptian entry for {w}" for w in FT.missing_words(t)]
if probs:
    try:
        import eg_propose
        for i, (_, t, _o) in enumerate(EP["lines"]):
            for w in FT.missing_words(t):
                print("  proposal", w, "->", eg_propose.propose(w.split()[0], t))
    except Exception as e:
        print("  (analyzer proposals unavailable:", e, ")")
    sys.exit("NOT READY — fix the script / add verified entries:\n  " + "\n  ".join(probs))

from voicetut_tts import VoiceTutTTS, GenerationParams
import fs_prosody as PR
print(f"loading VoiceTut + Whisper {FT.LISTENER} + phoneme model...", flush=True)
DEVICE = os.environ.get("FS_DEVICE", "cpu")             # "cuda" on the free Kaggle GPU: same model, same float32 math
# Dec 12 (moaz: "voice rendering taking forever"): on a CPU with AMX bf16 units the voice runs in bfloat16, same
# 32 steps: 22 s a take instead of 50 s (measured on this container, same checks, same pass rate on a small test).
# Elsewhere (GPU, or a CPU without AMX where bf16 is slower) it stays float32. FS_VOICE_DTYPE overrides.
def _voice_dtype():
    if os.environ.get("FS_VOICE_DTYPE"):
        return os.environ["FS_VOICE_DTYPE"]
    try:
        amx = "amx_bf16" in open("/proc/cpuinfo").read()
    except OSError:
        amx = False
    return "bfloat16" if DEVICE == "cpu" and amx else "float32"


if not os.environ.get("FS_ALLOW_STOCK"):   # moaz Dec 14 17:09Z: only trained voices; this old voicer is stock-only
    sys.exit("fisabil_vo.py voices with the stock model: retired. Use fs_gate_voice.py with the trained models.")
tts = VoiceTutTTS.from_pretrained(device=DEVICE, dtype=_voice_dtype(), language="arz")
print("voice dtype", _voice_dtype(), "on", DEVICE, flush=True)
wm = FT.load_listener()                                  # the careful listener (large-v3-turbo)
params = GenerationParams(num_step=32, guidance_scale=2.2, speed=1.0)

JS = os.path.join(VO, f"{EP['code']}.json")
old = {m["i"]: m for m in json.load(open(JS))} if ONLY and os.path.exists(JS) else {}
meta = []
for i, (who, text, opts) in enumerate(EP["lines"]):
    if ONLY is not None and i not in ONLY and i in old:
        meta.append(old[i]); continue
    spk = VOICE[who]
    import eg_voicelock
    eg_voicelock.assert_locked(spk)                       # moaz, Dec 9: the two identities are locked before voicing
    out = os.path.join(VO, f"{EP['code']}_{i:02d}.wav")
    print(f"[{i}] {who}/{spk}: {text}", flush=True)
    # widened-reference voice hurt clarity in tests, so it is off by default (FS_LIVELY=1 to try it)
    ref = PR.lively_ref(spk) if os.environ.get("FS_LIVELY", "0") == "1" else None
    r = FT.synth_best(tts, wm, text, spk, params, out, n=N, log=lambda s: print(s, flush=True), ref=ref,
                      min_pass=int(os.environ.get(f"FS_MINPASS_{who}", os.environ.get("FS_MINPASS", "2"))))
    d, sr = sf.read(out); dur = round(len(d) / sr, 3)
    flag = "" if r["nbad"] == 0 and r["score"] <= 0.22 and not r["unheard"] else "  <-- CHECK"
    print(f"   => BEST bad={r['nbad']} {r['rep']} whisper={r['score']} ({r['tries']} takes){flag}\n"
          f"      say: {r['spoken']}\n      heard: {r['heard']}\n      phones: {r['phones']}", flush=True)
    meta.append(dict(i=i, who=who, text=text, spoken=r["spoken"], wav=out, dur=dur, sr=sr, score=r["score"],
                     nbad=r["nbad"], bad=r["rep"], heard=r["heard"], phones=r["phones"], voice=spk,
                     tries=r["tries"], live=r.get("live"), lexsig=FT.lex_sig(text, spk), unheard=r["unheard"],
                     listener=r["listener"], heavy=r.get("heavy"), ident=r.get("ident"), lock=r.get("lock"),
                     soft=r.get("soft") or [], strict=r.get("strict"),
                     **({"phones_dev": r["phones_dev"]} if r.get("phones_dev") else {}), **opts))
    json.dump(meta + [old[j] for j in sorted(old) if j > i], open(JS, "w"), ensure_ascii=False, indent=1)  # save as we go
json.dump(meta, open(JS, "w"), ensure_ascii=False, indent=1)
print(f"TOTAL dur {round(sum(m['dur'] for m in meta), 2)} s | lines with vowel issues: "
      f"{sum(1 for m in meta if m['nbad'])} | worst whisper {max(m['score'] for m in meta)}", flush=True)
