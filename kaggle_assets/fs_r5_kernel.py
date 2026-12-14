# Fi Sabil (FS) ONLY: the r5 voice route (VOICE_FIX_ROUTE.md) for one shard of episodes on a Kaggle GPU session.
# Inputs: the code dataset (fs_src.tar.gz, gen_kaggle_fs.py) + the PRIVATE dataset fisabil-voice-private
# (fs_private.tar: voice_lora/r1..r5, native/<CODE>/LNN.flac = moaz's line clips, priv/ word bank + say_as).
# 1. merges the LoRA chain r1..r5 onto mohammedaly22/VoiceTut-TTS (same as the local merged860);
# 2. one worker per GPU runs fs_gate_batch.py on its episodes: first pass 3 takes/line, second pass up to 6 on weak
#    lines, the same checks as on the CPU (three listeners, voice lock, SSL vs moaz's reading of the same line);
# 3. /kaggle/working/fs_takes.tar.gz = takes/<CODE>/L*.wav + L*.json, re-packed after every finished episode.
# Nothing private is written to /kaggle/working (only synthetic takes + their check reports).
import os, sys, json, glob, subprocess, tarfile, time, threading, queue, shutil

NONCE = "__NONCE__"
CODES = json.loads('__CODES__')
W = "/kaggle/working"
T = "/kaggle/temp_fs"
P = "/kaggle/temp_priv"
SUMMARY = os.path.join(W, "fs_summary.json")
summary = {"nonce": NONCE, "route": "r5", "codes": {}, "started": time.time()}
lock = threading.Lock()


def save():
    summary["ended"] = time.time()
    json.dump(summary, open(SUMMARY, "w"), ensure_ascii=False, indent=1)


def sh(cmd):
    print("+", cmd, flush=True)
    return subprocess.run(cmd, shell=True).returncode


def fail(msg, rc):
    summary["error"] = msg; save(); sys.exit(rc)


# --- code dataset (same layouts as fs_voice_kernel.py)
os.makedirs(T, exist_ok=True)
src = glob.glob("/kaggle/input/**/fs_src.tar.gz", recursive=True)
unpacked = glob.glob("/kaggle/input/**/fisabil/NONCE", recursive=True)
if src:
    with tarfile.open(src[0]) as tf:
        tf.extractall(T)
elif unpacked:
    shutil.copytree(os.path.dirname(unpacked[0]), os.path.join(T, "fisabil"), dirs_exist_ok=True, copy_function=shutil.copyfile)
    subprocess.run(["chmod", "-R", "u+w", T])
else:
    fail("code dataset not mounted", 2)
if open(os.path.join(T, "fisabil", "NONCE")).read().strip() != NONCE:
    fail("code dataset is another version (still processing)", 3)
fs = os.path.join(T, "fisabil")

# --- private dataset: the archive itself, or already unpacked by Kaggle
os.makedirs(P, exist_ok=True)
ptar = glob.glob("/kaggle/input/**/fs_private.tar", recursive=True)
if ptar:
    with tarfile.open(ptar[0]) as tf:
        tf.extractall(P)
else:
    lora = glob.glob("/kaggle/input/**/voice_lora/r5/adapter_config.json", recursive=True)
    if not lora:
        fail("private dataset not mounted", 4)
    root = os.path.dirname(os.path.dirname(os.path.dirname(lora[0])))
    for d in ("voice_lora", "native", "priv"):
        shutil.copytree(os.path.join(root, d), os.path.join(P, d), copy_function=shutil.copyfile)
for d in ("voice_lora/r5", "native", "priv"):
    if not os.path.exists(os.path.join(P, d)):
        fail(f"private dataset lacks {d}", 4)

sh("nvidia-smi --query-gpu=name,memory.total --format=csv")
sh("(command -v pkg-config && pkg-config --exists cairo) || (apt-get update -qq && apt-get install -y -qq libcairo2-dev pkg-config)")
sh("pip install -q voicetut-tts==0.1.1 'omnivoice @ git+https://github.com/k2-fsa/OmniVoice.git@4d5ed0f0621507e8aebd4560bde316549e85c553' peft==0.22.0 faster-whisper==1.2.1 ctranslate2==4.9.2 "
   "transformers==5.26.0 accelerate==1.16.0 huggingface_hub==2.6.0 praat-parselmouth==0.4.7 pyloudnorm==0.2.0 "
   "librosa==0.11.0 soundfile==0.14.0 soxr==1.2.0 pycairo pydub tensorboardx webdataset")
import torch
n_gpu = torch.cuda.device_count()
summary["gpu"] = [torch.cuda.get_device_name(i) for i in range(n_gpu)]
if not n_gpu:
    fail("no GPU in this session", 5)

# --- merge r1..r5 onto the stock VoiceTut snapshot
from huggingface_hub import snapshot_download
base = snapshot_download("mohammedaly22/VoiceTut-TTS", revision="b36bdf4416864d84f47ca77ce3decf34f6ab16cc")   # the snapshot r1 was trained on
prev = base
for r in ("r1", "r2", "r3", "r4", "r5"):
    out = os.path.join("/kaggle/temp_m", r)
    m = subprocess.run([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", prev,
                        "--lora_adapter", f"{P}/voice_lora/{r}", "--output_dir", out], capture_output=True, text=True)
    print(m.stdout[-3000:], m.stderr[-3000:], flush=True)
    if m.returncode:
        fail(f"merge {r} failed: " + (m.stdout + m.stderr)[-1500:], 6)
    shutil.copytree(os.path.join(base, "reference_speakers"), os.path.join(out, "reference_speakers"), dirs_exist_ok=True)
    if prev != base:
        shutil.rmtree(prev, ignore_errors=True)        # keep the disk small: only the last merge is needed
    prev = out
MODEL = prev
summary["model"] = "VoiceTut + r1..r5"

# --- Mariam (E lines): her pronunciation-trained round-3 adapter (moaz Dec 14: trained voices only, her own sound),
# merged onto the same stock snapshot, from the private dataset <user>/fisabil-voice-mariam
mtar = glob.glob("/kaggle/input/**/fs_mariam.tar", recursive=True)
if mtar:
    with tarfile.open(mtar[0]) as tf:
        tf.extractall(P)
mad = glob.glob(f"{P}/voice_lora/mariam_m3/adapter_config.json") or \
      glob.glob("/kaggle/input/**/voice_lora/mariam_m3/adapter_config.json", recursive=True)
if not mad:
    fail("Mariam round-3 adapter (fisabil-voice-mariam) not mounted", 4)
MODEL_E = "/kaggle/temp_m/mergedM3"
m = subprocess.run([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", base,
                    "--lora_adapter", os.path.dirname(mad[0]), "--output_dir", MODEL_E], capture_output=True, text=True)
print(m.stdout[-2000:], m.stderr[-2000:], flush=True)
if m.returncode:
    fail("merge mariam_m3 failed: " + (m.stdout + m.stderr)[-1500:], 6)
shutil.copytree(os.path.join(base, "reference_speakers"), os.path.join(MODEL_E, "reference_speakers"), dirs_exist_ok=True)
summary["model_e"] = "VoiceTut + mariam_m3"

todo = queue.Queue()
for c in CODES:
    todo.put(c)
OUTROOT = os.path.join(T, "takes")
os.makedirs(OUTROOT, exist_ok=True)
threads_per = str(max(1, (os.cpu_count() or 4) // n_gpu))


def pack():
    with tarfile.open(os.path.join(W, "fs_takes.tmp.tar.gz"), "w:gz") as tf:
        for c in summary["codes"]:
            d = os.path.join(OUTROOT, c)
            for p in sorted(glob.glob(os.path.join(d, "L*.wav")) + glob.glob(os.path.join(d, "L*.json")) +
                            glob.glob(os.path.join(d, "FIXED")) + [d + ".log"]):
                if os.path.exists(p) and ".c" not in os.path.basename(p):
                    tf.add(p, arcname=os.path.join("takes", os.path.relpath(p, OUTROOT)))
    os.replace(os.path.join(W, "fs_takes.tmp.tar.gz"), os.path.join(W, "fs_takes.tar.gz"))


def worker(g):
    env = dict(os.environ, FS_DEVICE="cuda", CUDA_VISIBLE_DEVICES=str(g), FS_VOICE_MODEL=MODEL, FS_VOICE_MODEL_E=MODEL_E,  # both trained voices; no stock fallback
        FS_SSL_REF="1",
               FS_NATIVE_DIR=os.path.join(P, "native"), FS_NATIVE_PRIVATE=os.path.join(P, "priv") + "/",
               FS_THREADS=threads_per, OMP_NUM_THREADS=threads_per, PYTHONUNBUFFERED="1")
    while True:
        try:
            code = todo.get_nowait()
        except queue.Empty:
            return
        t0 = time.time()
        r = subprocess.run([sys.executable, "-I", "fs_gate_batch.py", OUTROOT, code], cwd=fs, env=env,
                           capture_output=True, text=True)
        d = os.path.join(OUTROOT, code)
        scores = [json.load(open(f))["score"] for f in sorted(glob.glob(os.path.join(d, "L*.json")))]
        with lock:
            summary["codes"][code] = {"rc": r.returncode, "min": round((time.time() - t0) / 60, 1), "gpu": g,
                                      "fixed": os.path.exists(os.path.join(d, "FIXED")), "scores": scores,
                                      "tail": (r.stdout + r.stderr).splitlines()[-6:]}
            print(code, "gpu", g, f"{(time.time() - t0) / 60:.1f} min", scores, flush=True)
            pack(); save()


ths = [threading.Thread(target=worker, args=(g,)) for g in range(n_gpu)]
for t in ths:
    t.start()
for t in ths:
    t.join()
save()
print("DONE", json.dumps({c: v["fixed"] for c, v in summary["codes"].items()}), flush=True)
