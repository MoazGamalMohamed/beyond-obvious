"""Install r5 takes (fs_gate_voice.py / fs_gate_batch.py output) as an episode's voice:

    python -I fs_gate_install.py CODE SRC_DIR [--dry]

SRC_DIR/L<NN>.wav + L<NN>.json -> vo/CODE_<NN>_r5.wav, vo/CODE.json (route "r5"), vo/CODE_words.json. A line is r5_ok
when its take has no voice slip, every listener heard every word, and no hard sound flag (heavy/light, q, geem) is
left; vo_gate (fisabil_tts) then only re-runs the one-speaker check. Lines that are not r5_ok keep the short held.
"""
import os, sys, json, shutil
import re
import soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fisabil_eps import EPS, VOICE
HARD = ("heavy_light", "light_heavy", "qaf_hard", "qaf_soft", "geem", "unlike_moaz")
RUNNER_VO = "/home/runner/work/beyond-obvious/beyond-obvious/fisabil/vo"   # same layout as every other take path
code, src = sys.argv[1], sys.argv[2]; dry = "--dry" in sys.argv
ep = EPS[code]; meta, words, held = [], [], []
for i, (who, text, _o) in enumerate(ep["lines"]):
    j = json.load(open(os.path.join(src, f"L{i:02d}.json")))
    if j["text"] != text:
        raise SystemExit(f"{code} line {i}: take is for another text")
    flags = []
    # moaz Dec 14 17:09Z: only trained voices. Mariam's lines must carry the stamp of her trained model (mergedM*);
    # a take with no stamp or a stock stamp is refused (Kaggle/Modal still voice her with stock: re-voice locally)
    if who == "E" and "mergedM" not in str(j.get("model", "")) and not os.environ.get("FS_ALLOW_STOCK"):
        flags.append("Mariam take not from her trained model (%s)" % j.get("model", "no stamp"))
    if j["voice_bad"]: flags.append("voice slip")
    flags += ["rushed: " + str(h) for h in j.get("hes", []) if (lambda m: m and float(m.group(1)) >= 32)(re.search(r"rushed: (\d+) phones/s", str(h)))]   # moaz Jan 1
    flags += ["اللي sliver: " + str(h) for h in j.get("hes", []) if "dip" in str(h) and "اللي" in str(h)]   # FS_RULES §3
    if j["ear_bad"]: flags.append("not heard: " + ", ".join(j["ear_bad"]))
    if j.get("heavy_bad"): flags.append("heavy/light: " + ", ".join(j["heavy_bad"]))
    flags += [f"{s[1]}: {s[0]}" for s in j["sound"] if len(s) > 1 and s[1] in HARD and "ضَغْط" not in s[0] and "ضَّغْط" not in s[0]]
    # moaz Dec 21: older takes carry the same word-vs-moaz distance under the soft name; >= 1.0 is now hard
    flags += [f"unlike_moaz: {s[0]}" for s in j["sound"] if len(s) > 2 and s[1] == "not_like_moaz" and "ضَّغْط" not in s[0] and "ضَغْط" not in s[0]
              and float(s[2].rsplit("distance ", 1)[-1].rstrip(")")) >= 1.0]
    ear_ok = os.environ.get("FS_EAR_OK")   # moaz approved this exact audio BY EAR (e.g. "moaz 2026-12-16 22:57Z"): his ear
    if ear_ok and flags:                   # outranks the automatic listeners; the flags stay on record
        j["ear_ok"] = ear_ok; j["auto_flags"] = flags; flags = []
    a, sr = sf.read(os.path.join(src, f"L{i:02d}.wav"), dtype="float32")
    name = f"{code}_{i:02d}_r5.wav"
    meta.append(dict(i=i, who=who, text=text, spoken=j.get("say", ""), wav=os.path.join(RUNNER_VO, name),
                     dur=round(len(a) / sr, 2), sr=sr, voice=VOICE[who], route="r5", r5_ok=not flags, r5_flags=flags,
                     r5_score=j["score"], ear_ok=j.get("ear_ok"), auto_flags=j.get("auto_flags"), heard=j["heard"], same=j.get("same"), takes=j.get("takes")))
    words.append(j["words"])
    if flags: held.append((i, flags))
    if not dry:
        sf.write(os.path.join(HERE, "vo", name), a, sr)
if not dry:
    json.dump(meta, open(os.path.join(HERE, "vo", code + ".json"), "w"), ensure_ascii=False, indent=1)
    json.dump(words, open(os.path.join(HERE, "vo", code + "_words.json"), "w"), ensure_ascii=False)
print(code, "OK" if not held else f"HELD {held}")
