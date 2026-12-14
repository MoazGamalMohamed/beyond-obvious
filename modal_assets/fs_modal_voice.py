"""Fi Sabil voicing on Modal (moaz Dec 13: Modal as the main route, Kaggle kept as backup).

Same route as kaggle_assets/fs_r5_kernel.py and the local CPU runs (VOICE_FIX_ROUTE.md):
  * Mohammed = VoiceTut + LoRA r1..r5 (merged once, cached in the private volume), Mariam = STOCK VoiceTut
    (moaz 19:38Z Dec 13: fix pronunciation only, never change her sound);
  * fs_gate_batch.py per episode: 3 passes, every check (3 listeners, voice lock, heavy/light, qaf, geem, SSL vs moaz's
    reading of the same line, بس/واحدة/final-ة rules).
Private inputs live ONLY in the private Modal volume "fs-voice-private" (fs_private.tar, copied from moaz's private Kaggle
dataset by the workflow). Returned: synthetic takes + check reports -> fisabil/gpu_takes/<CODE>/ (installed + rendered by
the voice thread, never published straight from here).

  modal run modal_assets/fs_modal_voice.py --codes FS-A14,FS-B14
"""
import io, os, sys, json, glob, tarfile, subprocess, shutil, time
import modal

app = modal.App("fs-voice")
vol = modal.Volume.from_name("fs-voice-private", create_if_missing=True)
PIP = ["voicetut-tts==0.1.1", "omnivoice @ git+https://github.com/k2-fsa/OmniVoice.git@4d5ed0f0621507e8aebd4560bde316549e85c553",
       "peft==0.22.0", "faster-whisper==1.2.1", "ctranslate2==4.9.2", "transformers==5.26.0", "accelerate==1.16.0",
       "huggingface_hub==2.6.0", "praat-parselmouth==0.4.7", "pyloudnorm==0.2.0", "librosa==0.11.0", "soundfile==0.14.0",
       "soxr==1.2.0", "pycairo", "pydub", "tensorboardx", "webdataset"]
img = (modal.Image.debian_slim(python_version="3.11")
       .apt_install("git", "ffmpeg", "libcairo2-dev", "pkg-config", "build-essential")
       .pip_install(*PIP)
       # same torch as the local voicer; newer torchaudio needs torchcodec to load wavs (first Modal run, Dec 13)
       .pip_install("torch==2.6.0", "torchaudio==2.6.0", index_url="https://download.pytorch.org/whl/cpu")
       .add_local_dir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fisabil"), "/src/fisabil",
                      ignore=["out/**", "vo/**", "videos/**", "gpu_takes/**", "**/*.mp4", "assets/**"]))
SNAP = "b36bdf4416864d84f47ca77ce3decf34f6ab16cc"


def _private():
    p = "/tmp/priv"
    if not os.path.exists(p + "/voice_lora/r5"):
        os.makedirs(p, exist_ok=True)
        with tarfile.open("/vol/fs_private.tar") as tf:
            tf.extractall(p)
    return p


def _model(p):
    m = "/vol/merged_r5"
    if os.path.exists(m + "/DONE"):
        return m
    from huggingface_hub import snapshot_download
    base = snapshot_download("mohammedaly22/VoiceTut-TTS", revision=SNAP)
    prev = base
    for r in ("r1", "r2", "r3", "r4", "r5"):
        out = f"/tmp/m_{r}"
        subprocess.run([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", prev, "--lora_adapter",
                        f"{p}/voice_lora/{r}", "--output_dir", out], check=True)
        shutil.copytree(base + "/reference_speakers", out + "/reference_speakers", dirs_exist_ok=True)
        prev = out
    shutil.copytree(prev, m, dirs_exist_ok=True)
    open(m + "/DONE", "w").close(); vol.commit()
    return m


def _voice(code, device):
    p = _private(); model = _model(p)
    out = "/tmp/takes"; os.makedirs(out, exist_ok=True)
    env = dict(os.environ, FS_DEVICE=device, FS_VOICE_MODEL=model, FS_VOICE_MODEL_E="stock", FS_ALLOW_STOCK="1",  # Mariam stock here = stamped, refused at install, re-voiced locally with her trained model
        FS_SSL_REF="1",
               FS_NATIVE_DIR=p + "/native", FS_NATIVE_PRIVATE=p + "/priv/", FS_THREADS=str(os.cpu_count() or 8),
               PYTHONUNBUFFERED="1")
    t0 = time.time()
    r = subprocess.run([sys.executable, "-I", "fs_gate_batch.py", out, code], cwd="/src/fisabil", env=env,
                       capture_output=True, text=True)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        d = os.path.join(out, code)
        for f in sorted(glob.glob(d + "/L*.wav") + glob.glob(d + "/L*.json") + glob.glob(d + "/FIXED") + [d + ".log"]):
            if os.path.exists(f) and ".c" not in os.path.basename(f):
                tf.add(f, arcname=os.path.relpath(f, out))
    return {"code": code, "rc": r.returncode, "min": round((time.time() - t0) / 60, 1),
            "tail": (r.stdout + r.stderr).splitlines()[-8:], "tar": buf.getvalue()}


@app.function(image=img, volumes={"/vol": vol}, cpu=8.0, memory=24576, timeout=4 * 3600)
def voice_cpu(code):
    return _voice(code, "cpu")


@app.local_entrypoint()
def main(codes: str):
    fn = voice_cpu        # GPU needs a card on the Modal account (moaz chose CPU, no card)
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fisabil", "gpu_takes")
    for res in fn.map(codes.split(","), return_exceptions=True):
        if isinstance(res, Exception):
            print("FAILED", res, flush=True); continue
        with tarfile.open(fileobj=io.BytesIO(res.pop("tar")), mode="r:gz") as tf:
            tf.extractall(dst)
        print(json.dumps(res, ensure_ascii=False), flush=True)
