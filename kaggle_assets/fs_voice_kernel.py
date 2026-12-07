# Fi Sabil (FS) ONLY: the voice pass of the December batch on Kaggle's free GPU.
# Same VoiceTut model, same settings (num_step 32, guidance 2.2, float32), same strict pronunciation + pause gate
# as the CPU build; only the text-to-speech runs on the GPU (it is ~95% of the time on a CPU). Whisper and the
# phoneme listener stay on the CPU exactly as calibrated. Nothing is rendered here.
# Output: /kaggle/working/fs_vo.tar.gz (vo/<code>* + out/<code>.log) and fs_summary.json.
import os, sys, json, glob, subprocess, tarfile, time

NONCE = "__NONCE__"
CODES = json.loads('__CODES__')
W = "/kaggle/working"
T = "/kaggle/temp_fs"
SUMMARY = os.path.join(W, "fs_summary.json")
summary = {"nonce": NONCE, "codes": {}, "started": time.time()}


def save():
    summary["ended"] = time.time()
    json.dump(summary, open(SUMMARY, "w"), ensure_ascii=False, indent=1)


def sh(cmd):
    print("+", cmd, flush=True)
    return subprocess.run(cmd, shell=True).returncode


# Kaggle may hand the dataset over as the archive itself or already unpacked (it auto-extracts uploaded archives),
# and the mount point has moved between /kaggle/input/<slug>/ and deeper paths: accept both layouts, anywhere.
summary["input"] = sorted(glob.glob("/kaggle/input/*")) + sorted(glob.glob("/kaggle/input/*/*"))[:30]
src = glob.glob("/kaggle/input/**/fs_src.tar.gz", recursive=True)
unpacked = glob.glob("/kaggle/input/**/fisabil/NONCE", recursive=True)
os.makedirs(T, exist_ok=True)
if src:
    with tarfile.open(src[0]) as tf:
        tf.extractall(T)
elif unpacked:
    import shutil
    shutil.copytree(os.path.dirname(unpacked[0]), os.path.join(T, "fisabil"), dirs_exist_ok=True,
                    copy_function=shutil.copyfile)
    subprocess.run(["chmod", "-R", "u+w", T])          # /kaggle/input is read-only: the copy must be writable
else:
    summary["error"] = "dataset not mounted (no fs_src.tar.gz and no unpacked fisabil/NONCE under /kaggle/input)"
    save(); sys.exit(2)
summary["source"] = src[0] if src else unpacked[0]
got = open(os.path.join(T, "fisabil", "NONCE")).read().strip()
if got != NONCE:
    summary["error"] = f"dataset version {got} is not the one pushed ({NONCE}): still processing"; save(); sys.exit(3)

sh("nvidia-smi --query-gpu=name,memory.total --format=csv")
sh("(command -v pkg-config && pkg-config --exists cairo) || (apt-get update -qq && apt-get install -y -qq libcairo2-dev pkg-config)")
rc = sh("pip install -q voicetut-tts==0.1.1 omnivoice==0.2.1 faster-whisper==1.2.1 ctranslate2==4.9.2 "
        "transformers==5.26.0 accelerate==1.16.0 huggingface_hub==2.6.0 praat-parselmouth==0.4.7 pyloudnorm==0.2.0 "
        "librosa==0.11.0 soundfile==0.14.0 soxr==1.2.0 pycairo pydub tensorboardx webdataset")
import torch
summary["gpu"] = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
summary["torch"] = torch.__version__
if not torch.cuda.is_available():
    summary["error"] = "no GPU in this session"; save(); sys.exit(4)

env = dict(os.environ, FS_DEVICE="cuda", FS_NO_RENDER="1", FS_ROUNDS="3", FS_STAGE="", PYTHONUNBUFFERED="1", WK="4")
os.makedirs(os.path.join(W, "logs"), exist_ok=True)
fs = os.path.join(T, "fisabil")
for code in CODES:
    t0 = time.time()
    log = os.path.join(W, "logs", code + ".txt")
    with open(log, "w") as f:
        r = subprocess.run([sys.executable, "-I", "fs_make.py", code, "fix"], cwd=fs, env=env,
                           stdout=f, stderr=subprocess.STDOUT)
    tail = open(log, errors="replace").read().splitlines()[-25:]
    summary["codes"][code] = {"rc": r.returncode, "min": round((time.time() - t0) / 60, 1), "tail": tail}
    print(code, "rc", r.returncode, f"{(time.time() - t0) / 60:.1f} min", flush=True)
    print("\n".join(tail[-6:]), flush=True)
    # keep everything gathered so far in the output, so a session cut short still returns the finished episodes
    with tarfile.open(os.path.join(W, "fs_vo.tar.gz"), "w:gz") as tf:
        for c in summary["codes"]:
            for p in glob.glob(os.path.join(fs, "vo", c + "*")) + glob.glob(os.path.join(fs, "out", c + ".log")):
                tf.add(p, arcname=os.path.relpath(p, fs))
    save()
print("DONE", json.dumps({c: v["rc"] for c, v in summary["codes"].items()}), flush=True)
