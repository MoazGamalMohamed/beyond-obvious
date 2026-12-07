# Fi Sabil (FS) ONLY: the voice pass of one shard of episodes on Kaggle's free GPU session (2 x T4).
# Same VoiceTut model and settings (num_step 32, guidance 2.2, float32) and the same full gate as the CPU build
# (vowels, construct, heavy letters, one-speaker pitch check, careful listener, pauses): only the text-to-speech runs
# on the GPU (~90% of a take's time on a CPU). The listeners stay on the CPU exactly as calibrated.
# One worker per GPU, each taking the next episode from the shard's list (posting order). Nothing is rendered here.
# Output: /kaggle/working/fs_vo.tar.gz (vo/<code>* + out/<code>.log), logs/<code>.txt and fs_summary.json,
# rewritten after every finished episode so a session cut short still returns what it finished.
import os, sys, json, glob, subprocess, tarfile, time, threading, queue

NONCE = "__NONCE__"
CODES = json.loads('__CODES__')
TAKES = "__TAKES__"
PER_GPU = int("__PER_GPU__")          # workers sharing one GPU (the listeners run on the GPU too, so the CPU is free)
W = "/kaggle/working"
T = "/kaggle/temp_fs"
SUMMARY = os.path.join(W, "fs_summary.json")
summary = {"nonce": NONCE, "codes": {}, "started": time.time()}
lock = threading.Lock()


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
sh("pip install -q voicetut-tts==0.1.1 omnivoice==0.2.1 faster-whisper==1.2.1 ctranslate2==4.9.2 "
   "transformers==5.26.0 accelerate==1.16.0 huggingface_hub==2.6.0 praat-parselmouth==0.4.7 pyloudnorm==0.2.0 "
   "librosa==0.11.0 soundfile==0.14.0 soxr==1.2.0 pycairo pydub tensorboardx webdataset")
import torch
n_gpu = torch.cuda.device_count()
summary["gpu"] = [torch.cuda.get_device_name(i) for i in range(n_gpu)]
summary["torch"] = torch.__version__
if not n_gpu:
    summary["error"] = "no GPU in this session"; save(); sys.exit(4)

fs = os.path.join(T, "fisabil")
os.makedirs(os.path.join(W, "logs"), exist_ok=True)
# warm the model caches once (the workers would otherwise download the same models side by side)
sh(f"cd {fs} && FS_DEVICE=cuda python -c \"import sys; sys.path.insert(0, '.'); import fisabil_tts as FT; FT.load_listener(); "
   f"from voicetut_tts import VoiceTutTTS; VoiceTutTTS.from_pretrained(device='cuda', dtype='float32', language='arz'); "
   f"import phonemes; phonemes._load()\" || true")
# the listeners (Whisper + the phoneme model) on the GPU too, if this image can run them there: a probe in its own
# process (a missing cuDNN aborts faster-whisper outright); otherwise they stay on the CPU as before
LISTEN_DEV = "cuda" if sh(
    f"cd {fs} && FS_LISTENER_DEVICE=cuda FS_PHONEME_DEVICE=cuda python -c \"import sys; sys.path.insert(0, '.'); "
    f"import numpy as np, soundfile as sf; sf.write('/tmp/fs_probe.wav', (np.random.randn(32000) * 0.01).astype('float32'), 16000); "
    f"import fisabil_tts as FT; m = FT.load_listener(); print('probe heard', repr(FT.hear(m, '/tmp/fs_probe.wav'))); "
    f"import phonemes; print('probe phones', repr(phonemes.phones('/tmp/fs_probe.wav')))\"") == 0 else "cpu"
summary["listen_device"] = LISTEN_DEV
if LISTEN_DEV == "cpu":
    PER_GPU = 1                                    # the CPU listeners are the limit then: more workers only queue on 4 vCPU
print("listeners on", LISTEN_DEV, "| workers per GPU", PER_GPU, flush=True)

todo = queue.Queue()
for c in CODES:
    todo.put(c)
n_workers = n_gpu * PER_GPU
cpu_per_worker = str(max(1, (os.cpu_count() or 4) // n_workers))
summary["workers"] = n_workers


def pack():
    with tarfile.open(os.path.join(W, "fs_vo.tmp.tar.gz"), "w:gz") as tf:
        for c in summary["codes"]:
            for p in glob.glob(os.path.join(fs, "vo", c + "*")) + glob.glob(os.path.join(fs, "out", c + ".log")):
                if ".wav.c" not in p:                  # candidate takes stay here
                    tf.add(p, arcname=os.path.relpath(p, fs))
    os.replace(os.path.join(W, "fs_vo.tmp.tar.gz"), os.path.join(W, "fs_vo.tar.gz"))


def worker(w):
    gpu = w % n_gpu
    env = dict(os.environ, FS_DEVICE="cuda", CUDA_VISIBLE_DEVICES=str(gpu), FS_NO_RENDER="1", FS_ROUNDS="3",
               FS_LISTENER_DEVICE=LISTEN_DEV, FS_PHONEME_DEVICE=LISTEN_DEV,
               FS_TAKES=TAKES, FS_STAGE="", PYTHONUNBUFFERED="1", WK="2", OMP_NUM_THREADS=cpu_per_worker,
               MKL_NUM_THREADS=cpu_per_worker)
    while True:
        try:
            code = todo.get_nowait()
        except queue.Empty:
            return
        t0 = time.time()
        log = os.path.join(W, "logs", code + ".txt")
        with open(log, "w") as f:
            r = subprocess.run([sys.executable, "-I", "fs_make.py", code, "fix"], cwd=fs, env=env,
                               stdout=f, stderr=subprocess.STDOUT)
        text = open(log, errors="replace").read()
        tail = text.splitlines()[-25:]
        if r.returncode and "out of memory" in text.lower():
            # two workers did not fit on one GPU: give the episode back (its saved takes are kept) and,
            # if this is an extra worker, stop so the GPU's first worker carries on alone
            todo.put(code)
            os.replace(log, log.replace(".txt", f".oom{int(t0)}.txt"))
            print(code, "gpu", gpu, "worker", w, "out of GPU memory: episode re-queued", flush=True)
            if w >= n_gpu:
                return
            time.sleep(60)
            continue
        with lock:
            summary["codes"][code] = {"rc": r.returncode, "min": round((time.time() - t0) / 60, 1), "gpu": gpu,
                                      "tail": tail}
            print(code, "gpu", gpu, "rc", r.returncode, f"{(time.time() - t0) / 60:.1f} min", flush=True)
            print("\n".join(tail[-6:]), flush=True)
            pack()
            save()


threads = [threading.Thread(target=worker, args=(w,)) for w in range(n_workers)]
for t in threads:
    t.start()
for t in threads:
    t.join()
save()
print("DONE", json.dumps({c: v["rc"] for c, v in summary["codes"].items()}), flush=True)
