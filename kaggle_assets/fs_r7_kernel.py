# Fi Sabil (FS) ONLY: voice training round 7 on a Kaggle GPU session (moaz Dec 15: "pull as much free reliable
# Egyptian speech as possible"; card 14:07Z + "yes" 14:21Z: his lecture/podcast audio to a PRIVATE Kaggle dataset).
# Inputs (all private datasets of this account):
#   fisabil-voice-native-audio : fs_native_audio.tar = lectures/ (moaz's own Arabic lectures) + egy/<channel>/ (Egyptian
#                                podcasts), 16 kHz mono opus;
#   fisabil-voice-private      : fs_private.tar = voice_lora/r1..r5 (the production Mohammed chain = merged860), native/, priv/;
#   fisabil-voice-mariam       : fs_mariam.tar = voice_lora/mariam_m3 (only so the voicer can load its E model).
# Steps:
#   1. ASR every file with faster-whisper large-v3 (Arabic, VAD, word timestamps), cut 3-12 s clips at word gaps;
#      keep a clip only if every word is confident (no English / equation / mumbled words), it has no Latin letters or
#      digits, and the background between words is quiet (drops music beds and noisy rooms);
#   2. best clips up to CAP_H hours per bucket (lectures = moaz, egy = other Egyptian speakers);
#   3. LoRA on top of merged860 (r1..r5), gentle lr, checkpoints at STEPS_A and STEPS_B;
#   4. evaluation on the T002 story (10 unseen lines, K takes each) with the SAME gate as production, for
#      merged860 (baseline), +r7a and +r7b: per model mean best score, clean takes and voice drift (sound rule).
# Outputs (/kaggle/working, private kernel): r7_summary.json, r7_eval_takes.tar.gz (synthetic takes only),
# r7_adapters.tar (LoRA adapters a/b; private, moved home encrypted by fisabil_round7.yml). No source audio or clip
# leaves /kaggle/temp.
import os, sys, json, glob, subprocess, tarfile, time, re, shutil, threading

NONCE = "__NONCE__"
BRANCH = "claude/project-thread-xrdc6n"
REPO = "https://github.com/MoazGamalMohamed/beyond-obvious.git"
CAP_H = {"lectures": float("__CAP_LECT__"), "egy": float("__CAP_EGY__")}
LR = float("__LR__")
STEPS_A, STEPS_B = int("__STEPS_A__"), int("__STEPS_B__")
K = int("__K__")
W, T = "/kaggle/working", "/kaggle/temp_r7"
P = os.path.join(T, "priv")
S = {"nonce": NONCE, "started": time.time(), "cfg": {"cap_h": CAP_H, "lr": LR, "steps": [STEPS_A, STEPS_B], "k": K}}


def save():
    S["ended"] = time.time()
    json.dump(S, open(os.path.join(W, "r7_summary.json"), "w"), ensure_ascii=False, indent=1)


def sh(cmd, **kw):
    print("+", cmd if isinstance(cmd, str) else " ".join(cmd), flush=True)
    return subprocess.run(cmd, shell=isinstance(cmd, str), **kw)


def fail(msg, rc):
    S["error"] = msg; save(); print("FAIL", msg, flush=True); sys.exit(rc)


def untar(name, dest, need):
    t = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if t:
        with tarfile.open(t[0]) as tf:
            tf.extractall(dest)
    else:                                                  # Kaggle may have unpacked it already
        hit = glob.glob(f"/kaggle/input/**/{need}", recursive=True)
        if not hit:
            fail(f"{name} not mounted", 4)
        root = hit[0][: hit[0].index(need)]
        for d in os.listdir(root):
            shutil.copytree(os.path.join(root, d), os.path.join(dest, d), dirs_exist_ok=True, copy_function=shutil.copyfile)


os.makedirs(T, exist_ok=True)
# --- code: the public repo, fisabil/ only
fs_repo = os.path.join(T, "repo")
sh(f"git clone -q --depth 1 --filter=blob:none --sparse -b {BRANCH} {REPO} {fs_repo} && cd {fs_repo} && git sparse-checkout set fisabil")
fs = os.path.join(fs_repo, "fisabil")
if not os.path.exists(os.path.join(fs, "fs_gate_voice.py")):
    fail("code clone failed", 2)
# --- private data
untar("fs_private.tar", P, "voice_lora/r5/adapter_config.json")
untar("fs_mariam.tar", P, "voice_lora/mariam_m3/adapter_config.json")
A = os.path.join(T, "audio")
untar("fs_native_audio.tar", A, "lectures/")
files = {b: sorted(glob.glob(f"{A}/{b}/**/*.opus", recursive=True) + glob.glob(f"{A}/{b}/**/*.m4a", recursive=True)
                   + glob.glob(f"{A}/{b}/**/*.webm", recursive=True)) for b in CAP_H}
files["lectures"] = [f for f in files["lectures"] if "_UmoLcP5LR4" not in f]     # English tutorial, never used
S["files"] = {b: len(v) for b, v in files.items()}
print("files", S["files"], flush=True)

sh("nvidia-smi --query-gpu=name,memory.total --format=csv")
sh("(command -v pkg-config && pkg-config --exists cairo) || (apt-get update -qq && apt-get install -y -qq libcairo2-dev pkg-config ffmpeg)")
sh("pip install -q voicetut-tts==0.1.1 'omnivoice @ git+https://github.com/k2-fsa/OmniVoice.git@4d5ed0f0621507e8aebd4560bde316549e85c553' peft==0.22.0 faster-whisper==1.2.1 ctranslate2==4.9.2 "
   "transformers==5.26.0 accelerate==1.16.0 huggingface_hub==2.6.0 praat-parselmouth==0.4.7 pyloudnorm==0.2.0 "
   "librosa==0.11.0 soundfile==0.14.0 soxr==1.2.0 pycairo pydub tensorboardx webdataset")
import torch
n_gpu = torch.cuda.device_count()
if not n_gpu:
    fail("no GPU in this session", 5)
S["gpu"] = [torch.cuda.get_device_name(i) for i in range(n_gpu)]

# ---------------------------------------------------------------- 1. ASR + clip cutting (one process per GPU)
ASR = os.path.join(T, "asr_worker.py")
open(ASR, "w").write(r'''
import sys, json, os, re, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
lst, out_jsonl, clip_dir = sys.argv[1], sys.argv[2], sys.argv[3]
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
AR = re.compile(r"^[ء-ي٠-٩ٮ-ۓ\s،؟.,!?…-]+$")
def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x * x)) + 1e-9)
with open(out_jsonl, "a") as fo:
    for src in open(lst).read().split("\n"):
        if not src:
            continue
        try:
            y, sr = librosa.load(src, sr=24000, mono=True)
            segs, info = m.transcribe(librosa.resample(y, orig_sr=24000, target_sr=16000), language="ar", vad_filter=True,
                                      vad_parameters={"min_silence_duration_ms": 300}, word_timestamps=True,
                                      condition_on_previous_text=False, beam_size=5)
            words = [w for s in segs if s.no_speech_prob < 0.4 and s.compression_ratio < 2.4 for w in s.words]
        except Exception as e:
            print("ERR", src, e, flush=True); continue
        # cut at word gaps >= 0.25 s into 3-12 s clips
        cur, n = [], 0
        def flush(cur):
            global n
            if not cur:
                return
            t0, t1 = max(0.0, cur[0].start - 0.08), cur[-1].end + 0.12
            if not (3.0 <= t1 - t0 <= 12.0) or len(cur) < 4:
                return
            text = " ".join(w.word.strip() for w in cur).strip()
            probs = [w.probability for w in cur]
            if not AR.match(text) or min(probs) < 0.45 or float(np.mean(probs)) < 0.80:
                return
            seg = y[int(t0 * 24000): int(t1 * 24000)]
            # background between words: quietest 10% of 20 ms frames vs speech level
            fr = seg[: len(seg) // 480 * 480].reshape(-1, 480)
            lv = np.sort(20 * np.log10(np.sqrt((fr * fr).mean(1)) + 1e-9))
            snr = float(np.median(lv) - np.mean(lv[: max(1, len(lv) // 10)]))
            if snr < 22 or np.abs(seg).max() > 0.99:
                return
            n += 1
            cid = f"{abs(hash(src)) % 10**10}_{n:05d}"
            p = os.path.join(clip_dir, cid + ".wav")
            sf.write(p, seg / max(1e-3, np.abs(seg).max()) * 0.9, 24000)
            fo.write(json.dumps({"id": cid, "audio_path": p, "text": text, "dur": round(t1 - t0, 2), "src": src,
                                 "q": round(float(np.mean(probs)) + snr / 200, 4)}, ensure_ascii=False) + "\n"); fo.flush()
        for w in words:
            if cur and (w.start - cur[-1].end >= 0.25 and cur[-1].end - cur[0].start >= 3.0 or w.end - cur[0].start > 12.0):
                flush(cur); cur = []
            cur.append(w)
        flush(cur)
        print("done", src, n, flush=True)
''')
clips = os.path.join(T, "clips"); os.makedirs(clips, exist_ok=True)
t0 = time.time()
allf = [(b, f) for b in CAP_H for f in files[b]]
procs = []
for g in range(n_gpu):
    lst = os.path.join(T, f"asr_{g}.lst")
    open(lst, "w").write("\n".join(f for i, (b, f) in enumerate(allf) if i % n_gpu == g))
    procs.append(subprocess.Popen([sys.executable, ASR, lst, os.path.join(T, f"asr_{g}.jsonl"), clips],
                                  env=dict(os.environ, CUDA_VISIBLE_DEVICES=str(g))))
for p in procs:
    p.wait()
rows = [json.loads(l) for g in range(n_gpu) if os.path.exists(os.path.join(T, f"asr_{g}.jsonl"))
        for l in open(os.path.join(T, f"asr_{g}.jsonl"))]
S["asr_min"] = round((time.time() - t0) / 60, 1)
keep = []
for b in CAP_H:
    rb = sorted([r for r in rows if f"/{b}/" in r["src"]], key=lambda r: -r["q"])
    S.setdefault("clips_found_h", {})[b] = round(sum(r["dur"] for r in rb) / 3600, 2)
    tot = 0.0
    for r in rb:
        if tot >= CAP_H[b] * 3600:
            break
        keep.append(dict(r, bucket=b)); tot += r["dur"]
    S.setdefault("clips_used_h", {})[b] = round(tot / 3600, 2)
print("ASR", S["asr_min"], "min", S["clips_found_h"], "used", S["clips_used_h"], flush=True)
save()
if sum(S["clips_used_h"].values()) < 0.5:
    fail("too little clean speech", 7)

# ---------------------------------------------------------------- 2. tokens + 3. LoRA on merged860
from huggingface_hub import snapshot_download
base = snapshot_download("mohammedaly22/VoiceTut-TTS", revision="b36bdf4416864d84f47ca77ce3decf34f6ab16cc")
prev = base
for r in ("r1", "r2", "r3", "r4", "r5"):
    out = os.path.join(T, "m_" + r)
    m = sh([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", prev, "--lora_adapter", f"{P}/voice_lora/{r}",
            "--output_dir", out], capture_output=True, text=True)
    if m.returncode:
        fail(f"merge {r}: " + (m.stdout + m.stderr)[-1500:], 6)
    shutil.copytree(os.path.join(base, "reference_speakers"), os.path.join(out, "reference_speakers"), dirs_exist_ok=True)
    if prev != base:
        shutil.rmtree(prev, ignore_errors=True)
    prev = out
M860 = prev
ME = os.path.join(T, "mergedM3")
m = sh([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", base, "--lora_adapter", f"{P}/voice_lora/mariam_m3",
        "--output_dir", ME], capture_output=True, text=True)
if m.returncode:
    fail("merge mariam_m3: " + (m.stdout + m.stderr)[-1500:], 6)
shutil.copytree(os.path.join(base, "reference_speakers"), os.path.join(ME, "reference_speakers"), dirs_exist_ok=True)

TR = os.path.join(T, "train"); os.makedirs(TR, exist_ok=True)
with open(os.path.join(TR, "r7.jsonl"), "w") as f:
    for r in keep:
        f.write(json.dumps({"id": r["id"], "audio_path": r["audio_path"], "text": r["text"], "language_id": "arz"},
                           ensure_ascii=False) + "\n")
x = sh([sys.executable, "-m", "omnivoice.scripts.extract_audio_tokens", "--input_jsonl", f"{TR}/r7.jsonl",
        "--tar_output_pattern", f"{TR}/tok/audios/shard-%06d.tar", "--jsonl_output_pattern", f"{TR}/tok/txts/shard-%06d.jsonl"],
       capture_output=True, text=True)
lst = glob.glob(f"{TR}/tok/**/data.lst", recursive=True) or glob.glob(f"{TR}/tok/data.lst")
if x.returncode or not lst:
    fail("token extraction: " + (x.stdout + x.stderr)[-1500:], 8)
json.dump({"train": [{"language_id": "arz", "manifest_path": [lst[0]], "repeat": 1}],
           "dev": [{"language_id": "arz", "manifest_path": [lst[0]], "repeat": 1}]}, open(f"{TR}/data.json", "w"))
bf16 = torch.cuda.is_bf16_supported()
json.dump({"init_from_checkpoint": M860, "use_lora": True, "lora_r": 16, "lora_alpha": 32, "learning_rate": LR,
           "steps": STEPS_B, "warmup_type": "steps", "warmup_steps": 20, "batch_tokens": 1000, "max_batch_size": 4,
           "gradient_accumulation_steps": 2, "num_workers": 2, "mixed_precision": "bf16" if bf16 else "fp16",
           "allow_tf32": False, "attn_implementation": "sdpa", "max_sample_tokens": 450, "min_sample_tokens": 20,
           "logging_steps": 10, "eval_steps": 100000, "save_steps": STEPS_A, "keep_last_n_checkpoints": 3,
           "language_ratio": 1.0, "instruct_ratio": 0.0, "use_pinyin_ratio": 0.0}, open(f"{TR}/train.json", "w"))
t0 = time.time()
tr = sh([sys.executable, "-m", "omnivoice.cli.train", "--train_config", f"{TR}/train.json", "--data_config", f"{TR}/data.json",
         "--output_dir", f"{TR}/out"], env=dict(os.environ, CUDA_VISIBLE_DEVICES="0"), capture_output=True, text=True)
S["train_min"] = round((time.time() - t0) / 60, 1)
S["train_tail"] = (tr.stdout + tr.stderr).splitlines()[-8:]
ck = {"r7a": f"{TR}/out/checkpoint-{STEPS_A}", "r7b": f"{TR}/out/checkpoint-{STEPS_B}"}
if tr.returncode or not all(os.path.exists(c) for c in ck.values()):
    fail("training: " + (tr.stdout + tr.stderr)[-2000:], 9)
with tarfile.open(os.path.join(W, "r7_adapters.tar"), "w") as tf:
    for tag, c in ck.items():
        for a in glob.glob(f"{c}/adapter_*"):
            tf.add(a, arcname=f"voice_lora/{tag}/{os.path.basename(a)}")
models = {"m860": M860}
for tag, c in ck.items():
    out = os.path.join(T, "merged_" + tag)
    m = sh([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", M860, "--lora_adapter", c, "--output_dir", out],
           capture_output=True, text=True)
    if m.returncode:
        fail(f"merge {tag}: " + (m.stdout + m.stderr)[-1500:], 6)
    shutil.copytree(os.path.join(base, "reference_speakers"), os.path.join(out, "reference_speakers"), dirs_exist_ok=True)
    models[tag] = out
save()

# ---------------------------------------------------------------- 4. evaluation, same gate as production
EV = os.path.join(T, "eval")
TAKE = re.compile(r"^\[(\d+)\] take \d+: score=(\d+) ear=(\[.*?\]) sound=(\[.*?\]) .*?voice=(\S+)")
lines = ",".join(str(i) for i in range(10))


def evaluate(tag, g):
    d = os.path.join(EV, tag)
    env = dict(os.environ, FS_DEVICE="cuda", CUDA_VISIBLE_DEVICES=str(g), FS_VOICE_MODEL=models[tag], FS_VOICE_MODEL_E=ME,
               FS_SSL_REF="1", FS_NATIVE_DIR=os.path.join(P, "native"), FS_NATIVE_PRIVATE=os.path.join(P, "priv") + "/",
               PYTHONUNBUFFERED="1")
    r = subprocess.run([sys.executable, "-I", "fs_gate_voice.py", "FS-T002", str(K), d, lines], cwd=fs, env=env,
                       capture_output=True, text=True)
    log = (r.stdout + r.stderr).replace("\r", "\n")
    open(d + ".log", "w").write(log)
    takes = [mm.groups() for mm in map(TAKE.match, log.splitlines()) if mm]
    best = {}
    for ln, sc, ear, snd, voice in takes:
        if voice == "OK":
            best[ln] = min(best.get(ln, 99), int(sc))
    S.setdefault("eval", {})[tag] = {
        "takes": len(takes), "drift": sum(v != "OK" for *_, v in takes),
        "clean_takes": sum(int(sc) <= 2 and v == "OK" and ear == "[]" for _, sc, ear, _, v in takes),
        "lines_clean": sum(b <= 2 for b in best.values()), "best": best,
        "mean_best": round(sum(best.get(str(i), 30) for i in range(10)) / 10, 2), "rc": r.returncode}
    print("EVAL", tag, S["eval"][tag], flush=True); save()


order = [["r7a", "m860"], ["r7b"]] if n_gpu > 1 else [["r7a", "r7b", "m860"]]


def run_gpu(g):
    for tag in order[g]:
        evaluate(tag, g)


ths = [threading.Thread(target=run_gpu, args=(g,)) for g in range(len(order))]
for t in ths:
    t.start()
for t in ths:
    t.join()
with tarfile.open(os.path.join(W, "r7_eval_takes.tar.gz"), "w:gz") as tf:
    for tag in models:
        for p in sorted(glob.glob(f"{EV}/{tag}/L*.wav") + glob.glob(f"{EV}/{tag}/L*.json")) + [f"{EV}/{tag}.log"]:
            if os.path.exists(p) and ".c" not in os.path.basename(p):
                tf.add(p, arcname=os.path.relpath(p, EV))
save()
print("DONE", json.dumps(S.get("eval", {})), flush=True)
