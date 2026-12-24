"""Idiom Zoo song generation on a plain CPU runner (free fallback when Kaggle's GPU queue
and Hugging Face ZeroGPU are both unavailable).

Same model and the same generation call as kaggle_assets/iz_kaggle_batch_template.py
(ACE-Step v1.5 XL-Turbo from the victor/ace-step-jam Space, 8 steps, guidance 7.0, ODE,
shift 1.0, seed from songsrc_idiomzoo/IZ-NNN.json, 58 s), run on CPU in bfloat16 so the
5B-parameter DiT fits in a GitHub runner's 16 GB of RAM.

usage: python gen_cpu_iz.py IZ048      -> _cpu_out/<slug>.wav
"""
import os, re, sys, json, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.environ.get("IZ_SCRATCH", "/mnt/iz_acestep")
SPACE = os.path.join(SCRATCH, "acestep_space")
OUT = os.path.join(HERE, "_cpu_out")
SPACE_REPO = "https://huggingface.co/spaces/victor/ace-step-jam"
os.makedirs(SCRATCH, exist_ok=True); os.makedirs(OUT, exist_ok=True)
os.environ.setdefault("HF_HOME", os.path.join(SCRATCH, "hf_home"))


def sh(cmd):
    print("+", cmd, flush=True)
    subprocess.check_call(cmd, shell=True)


def template_base_tags():
    """Single source of truth for the style tags: the Kaggle kernel template."""
    src = open(os.path.join(HERE, "kaggle_assets", "iz_kaggle_batch_template.py")).read()
    m = re.search(r'^BASE_TAGS = \("(.+?)"\)', src, re.M)
    return m.group(1)


def setup():
    if not os.path.isdir(SPACE):
        sh(f"git clone --depth 1 {SPACE_REPO} {SPACE}")
    sh("pip -q install torch==2.9.1 torchaudio==2.9.1 torchvision==0.24.1 --index-url https://download.pytorch.org/whl/cpu")
    req_out = os.path.join(SCRATCH, "reqs_filtered.txt")
    skip = ("torch==", "torchaudio==", "torchvision==", "gradio", "uvicorn", "fastapi", "openai")
    with open(os.path.join(SPACE, "requirements.txt")) as f, open(req_out, "w") as g:
        for line in f:
            s = line.strip()
            if s and not s.startswith("#") and not s.lower().startswith(skip):
                g.write(s + "\n")
    sh(f"pip -q install -r {req_out}")
    # CPU: keep bfloat16 (the handler would upcast to float32 = 20 GB, more than the runner's RAM).
    hp = os.path.join(SPACE, "acestep", "handler.py")
    src = open(hp).read()
    old = 'self.dtype = torch.bfloat16 if device in ["cuda","xpu"] else torch.float32'
    if old in src:
        open(hp, "w").write(src.replace(old, "self.dtype = torch.bfloat16"))
        print("patched handler: bfloat16 on CPU", flush=True)
    # Weights: the XL DiT repo, plus only the shared VAE + text encoder from the unified repo
    # (skips the unused 5Hz LM and the non-XL DiT, ~8.5 GB).
    from huggingface_hub import snapshot_download
    ck = os.path.join(SCRATCH, "_storage", "checkpoints")
    snapshot_download("ACE-Step/acestep-v15-xl-turbo", local_dir=os.path.join(ck, "acestep-v15-xl-turbo"))
    snapshot_download("ACE-Step/Ace-Step1.5", local_dir=ck,
                      allow_patterns=["Qwen3-Embedding-0.6B/*", "vae/*", "config.json",
                                      "acestep-v15-turbo/config.json", "acestep-v15-turbo/*.py",
                                      "acestep-v15-turbo/silence_latent.pt"])
    sys.path.insert(0, SPACE)


def extract_wav(result):
    """Same audio handling as the Space / Kaggle template (peak-normalised to 0.95)."""
    import numpy as np
    if not result.get("success"):
        raise RuntimeError(result.get("error", "generation failed"))
    audio = result["audios"][0]
    data = audio["tensor"].cpu().float().numpy()
    if data.ndim == 2:
        data = data.T
        if data.shape[1] == 1:
            data = data[:, 0]
    peak = abs(data).max()
    if peak > 1e-4:
        data = (data / peak * 0.95).astype("float32")
    return data, audio["sample_rate"]


def main():
    ep_id = sys.argv[1].upper().replace("-", "")
    src = json.load(open(os.path.join(HERE, "songsrc_idiomzoo", f"IZ-{ep_id[2:]}.json")))
    subprocess.call("nproc; free -g; df -h / /mnt", shell=True)
    t0 = time.time()
    setup()
    import torch, soundfile as sf
    # IZ_THREADS (takes workflow: 3) leaves a core free so the runner keeps its heartbeat
    torch.set_num_threads(int(os.environ.get("IZ_THREADS") or 0) or os.cpu_count() or 4)
    from acestep.handler import AceStepHandler
    handler = AceStepHandler(persistent_storage_path=os.path.join(SCRATCH, "_storage"))
    status, ready = handler.initialize_service(project_root=SPACE, config_path="acestep-v15-xl-turbo", device="cpu",
                                               use_flash_attention=False, compile_model=False,
                                               offload_to_cpu=False, offload_dit_to_cpu=False)
    print("initialize_service:", status, ready, f"(setup {time.time() - t0:.0f} s)", flush=True)
    if not ready:
        sys.exit("MODEL NOT READY")
    # optional per-song style override (experimental lanes, e.g. the motivational songs); default = IZ house style
    tags = f"{src.get('tags') or template_base_tags()}, {int(src['bpm'])} BPM"
    t1 = time.time()
    seed_env = os.environ.get("IZ_SEED", "").strip()   # extra takes (generate_iz_cpu_takes.yml)
    seed = int(seed_env) if seed_env.isdigit() else int(src.get("seed", 1337))
    result = handler.generate_music(captions=tags, lyrics=src["lyrics"], audio_duration=float(src.get("duration", 58.0)), inference_steps=8,
                                    guidance_scale=7.0, use_random_seed=False, seed=seed,
                                    infer_method="ode", shift=1.0, use_adg=False, vocal_language="en")
    data, sr = extract_wav(result)
    out = os.path.join(OUT, f"{src['slug']}__s{seed}.wav" if seed_env.isdigit() else f"{src['slug']}.wav")
    sf.write(out, data, sr)
    print(src["slug"], "OK", out, os.path.getsize(out), "bytes", f"sr={sr}", f"generation {time.time() - t1:.0f} s", flush=True)


if __name__ == "__main__":
    main()
