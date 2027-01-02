"""Fi Sabil word swaps on Modal CPU containers (moaz Dec 19: "any free GPU we can use to speed this up?" / "we already
have modal working"). The Modal account has no card, so GPU functions are off; the win is PARALLELISM: one GitHub job
fans every shard of swap_jobs.json out to its own 8-vCPU Modal container, outside GitHub's ~40-job cap shared with
the posting workflows.

Same voicer and rules as .github/workflows/fisabil_swap.yml: Mohammed = VoiceTut + LoRA r1..r5 ("merged860"),
Mariam = VoiceTut + LoRA mariam_m3 ("mergedM3"); fs_swap_jobs.py -> fs_swap.py for this shard's (base, line) groups.
Private inputs live ONLY in the private Modal volume "fs-voice-private" (fs_private.tar, fs_mariam.tar; copied there
by the workflow from moaz's private Kaggle datasets). The merged voices are cached in the same volume.
Returned per shard: its base take folders + its results, unpacked into fisabil/ for the workflow's commit.

  modal run modal_assets/fs_modal_swap.py          (reads fisabil/swap_jobs.json; bases must already be on disk)
"""
import io, os, sys, json, tarfile, subprocess, shutil, time
import modal

app = modal.App("fs-swap")
vol = modal.Volume.from_name("fs-voice-private", create_if_missing=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PIP = ["voicetut-tts==0.1.1", "omnivoice @ git+https://github.com/k2-fsa/OmniVoice.git@4d5ed0f0621507e8aebd4560bde316549e85c553",
       "peft==0.22.0", "faster-whisper==1.2.1", "ctranslate2==4.9.2", "transformers==5.26.0", "accelerate==1.16.0",
       "huggingface_hub==2.6.0", "praat-parselmouth==0.4.7", "pyloudnorm==0.2.0", "librosa==0.11.0", "soundfile==0.14.0",
       "soxr==1.2.0", "pycairo", "pydub", "tensorboardx", "webdataset", "six"]
img = (modal.Image.debian_slim(python_version="3.11")
       .apt_install("git", "ffmpeg", "libcairo2-dev", "pkg-config", "build-essential")
       .pip_install(*PIP)
       .pip_install("torch==2.6.0", "torchaudio==2.6.0")       # CUDA 12.4 build (as on the Kaggle T4)
       # Dec 19: on CUDA, transformers "kernelizes" the model through the `kernels` package, which fetches hub kernels
       # and crashed every GPU take at load (first T4 run). The CPU runners never had it: remove it, same model math.
       .run_commands("pip uninstall -y kernels || true")
       # transformers 5 kernelizes by DEFAULT (use_kernels=None -> True) and then demands the package: switch it off
       .env({"USE_HUB_KERNELS": "NO"})
       .add_local_dir(os.path.join(HERE, "..", "fisabil"), "/src/fisabil",
                      ignore=["out/**", "vo/**", "videos/**", "docs/**", "gpu_takes/**", "assets/**", "music/**",
                              "films/media/**", "**/*.mp4", "**/__pycache__/**"]))
SNAP = "b36bdf4416864d84f47ca77ce3decf34f6ab16cc"


def _private():
    p = "/tmp/priv"
    if not os.path.exists(p + "/voice_lora/mariam_m3"):
        os.makedirs(p, exist_ok=True)
        for t in ("fs_private.tar", "fs_mariam.tar"):
            with tarfile.open(f"/vol/{t}") as tf:
                tf.extractall(p)
    assert os.path.exists(p + "/voice_lora/r5/adapter_config.json") and os.path.exists(p + "/voice_lora/mariam_m3/adapter_config.json")
    return p


def _merge(b, a, o, base):
    r = subprocess.run([sys.executable, "-m", "omnivoice.cli.merge_lora", "--base_model", b, "--lora_adapter", a,
                        "--output_dir", o], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError((r.stdout + r.stderr)[-1500:])
    shutil.copytree(base + "/reference_speakers", o + "/reference_speakers", dirs_exist_ok=True)


def _models(p):
    """merged860 (r1..r5 chained, as the GitHub swap workflow) and mergedM3, cached in the volume after the first run"""
    m, e = "/vol/merged860", "/vol/mergedM3"
    if os.path.exists(m + "/DONE") and os.path.exists(e + "/DONE"):
        return m, e
    from huggingface_hub import snapshot_download
    base = snapshot_download("mohammedaly22/VoiceTut-TTS", revision=SNAP)
    if not os.path.exists(m + "/DONE"):
        prev = base
        for r in ("r1", "r2", "r3", "r4", "r5"):
            out = f"/tmp/m_{r}"; _merge(prev, f"{p}/voice_lora/{r}", out, base); prev = out
        shutil.copytree(prev, m, dirs_exist_ok=True); open(m + "/DONE", "w").close()
    if not os.path.exists(e + "/DONE"):
        _merge(base, f"{p}/voice_lora/mariam_m3", "/tmp/m_e", base)
        shutil.copytree("/tmp/m_e", e, dirs_exist_ok=True); open(e + "/DONE", "w").close()
    vol.commit()
    return m, e


@app.function(image=img, volumes={"/vol": vol}, cpu=4.0, memory=16384, timeout=60 * 60)
def prepare():
    """merge once (cached) before the shards start, so they do not all merge at the same time"""
    return _models(_private())


# moaz Dec 19 01:52Z: Modal unlocked, monthly cap $29 -> T4 GPU shards; spend is booked in modal_assets/spend.json
RATE_PER_H = 1.2          # Jan 1: measured $0.96 per container-hour (modal billing report, runs 53107443687 + 53115647188) + 25% margin; ledger files corrected to the real bill
CAP = 29.0                # moaz Jan 1 07:34Z: "use 29$ no worries" (January spend $0 by `modal billing report`); worst case pre-booked, rate x1.6
SHARD_MIN = 41            # Jan 2: a shard stops itself 4 min before this limit and returns the lines it finished (nothing is lost)
MAX_SHARDS = 6            # Dec 19 lesson: few parallel containers


@app.function(image=img, volumes={"/vol": vol}, gpu="T4", cpu=4.0, memory=16384, timeout=SHARD_MIN * 60)
def shard(i, n):
    t00 = time.time(); p = _private(); m, e = _models(p)
    env = dict(os.environ, FS_DEVICE="cuda", FS_THREADS="4", FS_VOICE_MODEL=m, FS_VOICE_MODEL_E=e, FS_SSL_REF="0",
               FS_NATIVE_DIR=p + "/native", FS_NATIVE_PRIVATE=p + "/priv/", PYTHONUNBUFFERED="1",
               SWAP_SHARD=str(i), SWAP_SHARDS=str(n), USE_HUB_KERNELS="NO", HF_HUB_DISABLE_PROGRESS_BARS="1")
    os.chdir("/src/fisabil")
    # only the (base, line) groups of THIS shard travel back: a whole base folder would carry stale copies of lines
    # another shard fixed in the same run (Dec 19: A22 L0 / A23 L0 fixes were overwritten by the L2 shard's folder)
    cfg = json.load(open("swap_jobs.json", encoding="utf-8"))
    groups = list(dict.fromkeys((j["base"], int(j["line"])) for j in cfg["jobs"]))
    mine = groups[i::n]
    t0 = time.time()
    # Jan 2: stop in time and bring back every finished line (Dec 19: 15 shards ran into the limit and returned nothing)
    with open("/tmp/swap.log", "w+", encoding="utf-8", errors="replace") as lf:
        pr = subprocess.Popen([sys.executable, "-I", "fs_swap_jobs.py"], env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
        try: rc = pr.wait(timeout=(SHARD_MIN - 4) * 60 - (time.time() - t00))
        except subprocess.TimeoutExpired:
            rc = -9; os.killpg(pr.pid, 9); pr.wait()
    log = open("/tmp/swap.log", encoding="utf-8", errors="replace").read()
    done = [x for x in log.splitlines() if x.startswith("FS-") and ("] OK" in x or "] NO CLEAN DONOR" in x or "] FAIL" in x)]
    done = list(dict.fromkeys(done)); fin = {(x.split()[0], int(x.split()[1][1:])) for x in done}
    code_of = {(j["base"], int(j["line"])): j["code"] for j in cfg["jobs"]}
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for b, L in mine:
            if (code_of[(b, L)], L) not in fin: continue            # cut off in the middle: the old take stays
            for f in [f"{d}L{L:02d}{x}.{e}" for d, x in (("", ""), ("_before_swap/", ""), *[("_cands/", f"_c{c}") for c in range(6)]) for e in ("wav", "json")]:
                if os.path.exists(os.path.join(b, f)):
                    tf.add(os.path.join(b, f), arcname=os.path.join(b, f))
    left = [f"{code_of[g]} L{g[1]}" for g in mine if (code_of[g], g[1]) not in fin]
    res = "\n".join(done + [f"{x} NOT DONE (time limit)" for x in left])
    return {"shard": i, "rc": rc, "min": round((time.time() - t0) / 60, 1), "results": res, "log": log[-20000:], "tar": buf.getvalue()}


@app.local_entrypoint()
def main():
    src = os.path.join(HERE, "..", "fisabil")
    cfg = json.load(open(os.path.join(src, "swap_jobs.json"), encoding="utf-8"))
    n = len(json.loads(subprocess.run([sys.executable, "-I", "fs_swap_jobs.py", "--plan"], cwd=src,
                                      capture_output=True, text=True).stdout))
    # one ledger file per run (parallel runs never conflict on commit); the month's spend = sum of all files
    import glob as _g
    month = time.strftime("%Y-%m"); os.makedirs(os.path.join(HERE, "spend"), exist_ok=True)
    led = os.path.join(HERE, "spend", f"{os.environ.get('GITHUB_RUN_ID', 'local')}.json")
    spent = sum(json.load(open(f)).get(month, 0.0) for f in _g.glob(os.path.join(HERE, "spend", "*.json")) if f != led)
    spent += json.load(open(os.path.join(HERE, "spend.json"))).get(month, 0.0) if os.path.exists(os.path.join(HERE, "spend.json")) else 0.0
    book = {month: 0.0}
    print(f"{len(cfg['jobs'])} jobs in {n} shards -> {n} Modal T4 containers; booked this month ${spent:.2f} of ${CAP}", flush=True)
    if n > MAX_SHARDS:
        print(f"refusing: {n} shards > MAX_SHARDS {MAX_SHARDS}", flush=True); sys.exit(5)
    # Dec 19 lesson: book the WORST case BEFORE launch (every shard to its timeout + start-up + the merge), then
    # replace it with the measured minutes at the end; a run that would pass the cap does not start at all
    worst = round((n * (SHARD_MIN + 5) + 6) / 60 * RATE_PER_H, 2)
    if spent + worst > CAP:
        print(f"MODAL BUDGET: this run could cost ${worst:.2f}; month ${spent:.2f} + that > ${CAP}: not starting", flush=True); sys.exit(4)
    book[month] = worst; json.dump(book, open(led, "w"), indent=1)
    print(f"pre-booked worst case ${worst:.2f}", flush=True)
    print("voices:", prepare.remote(), flush=True)
    book[month] = round(6 / 60 * RATE_PER_H, 3)        # the merge/prepare container (voices are cached in the volume: 1-2 min)
    allres = []
    for res in shard.starmap([(i, n) for i in range(n)], return_exceptions=True):
        if isinstance(res, Exception):
            print("SHARD FAILED", repr(res)[:800], flush=True)
            book[month] = round(book[month] + (SHARD_MIN + 5) / 60 * RATE_PER_H, 3); json.dump(book, open(led, "w"), indent=1)
            continue
        with tarfile.open(fileobj=io.BytesIO(res.pop("tar")), mode="r:gz") as tf:
            tf.extractall(src)
        print(f"=== shard {res['shard']} rc={res['rc']} {res['min']} min ===\n{res['log'][-6000:]}", flush=True)
        allres.append(res["results"].strip())
        book[month] = round(book[month] + (res["min"] + 3) / 60 * RATE_PER_H, 3)   # +3 min start-up
        json.dump(book, open(led, "w"), indent=1)
    print(f"this run booked ${book[month]:.2f}; month total ${spent + book[month]:.2f} of ${CAP}", flush=True)
    os.makedirs(os.path.join(src, "swap_logs"), exist_ok=True)
    out = "\n".join(x for x in allres if x) + "\n"
    open(os.path.join(src, "swap_logs", f"modal_{os.environ.get('GITHUB_RUN_ID', 'local')}.txt"), "w").write(out)
    print("=== results ===\n" + out)


# ---- whole episodes (moaz Dec 19 01:57Z: "I NEED ALL ARABIC WORK TILL THE END OF MARCH READY AS SOON AS POSSIBLE") ----
# Same voicer + gate as .github/workflows/fisabil_cpu_voice.yml (fs_gate_batch.py: 3 listeners, voice lock, every word
# rule, SSL vs moaz's reading), one episode per T4 container. Takes come back for gpu_takes_d16/<CODE>/.
@app.function(image=img, volumes={"/vol": vol}, gpu="T4", cpu=4.0, memory=16384, timeout=4 * 3600)
def voice_one(code):
    p = _private(); m, e = _models(p)
    env = dict(os.environ, FS_DEVICE="cuda", FS_THREADS="4", FS_VOICE_MODEL=m, FS_VOICE_MODEL_E=e, FS_SSL_REF="1",
               FS_NATIVE_DIR=p + "/native", FS_NATIVE_PRIVATE=p + "/priv/", PYTHONUNBUFFERED="1", FS_RESUME="1",
               USE_HUB_KERNELS="NO", HF_HUB_DISABLE_PROGRESS_BARS="1")
    out = "/tmp/takes"; os.makedirs(out, exist_ok=True)
    part = os.path.join("/src/fisabil/gpu_takes_part", code, "main")
    if os.path.isdir(part):                      # resume a run that was cut off (same as the CPU workflow)
        shutil.copytree(part, os.path.join(out, code), dirs_exist_ok=True)
    t0 = time.time(); log = ""
    for att in range(3):                         # Hugging Face 429 from shared IPs: wait it out and retry
        r = subprocess.run([sys.executable, "-I", "fs_gate_batch.py", out, code], cwd="/src/fisabil", env=env,
                           capture_output=True, text=True)
        log = r.stdout + r.stderr
        if "429 Too Many Requests" not in log or os.path.exists(os.path.join(out, code, "FIXED")):
            break
        time.sleep(90 * (att + 1))
    buf = io.BytesIO()
    d = os.path.join(out, code)
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if (f.startswith("L") and ".c" not in f and f.endswith((".wav", ".json"))) or f == "FIXED":
                    tf.add(os.path.join(d, f), arcname=os.path.join(code, f))
    vl = os.path.join(out, code + ".log")                # fs_gate_voice's own output (the real error, if any)
    if os.path.exists(vl):
        log += "\n--- voicer log ---\n" + open(vl, errors="replace").read()[-15000:]
    keep = "\n".join(l for l in log.splitlines() if "/tmp/priv" not in l and "native/" not in l)
    return {"code": code, "rc": r.returncode, "min": round((time.time() - t0) / 60, 1),
            "fixed": os.path.exists(os.path.join(d, "FIXED")), "log": keep[-30000:], "tar": buf.getvalue()}


@app.local_entrypoint()
def voice_main(codes: str):
    import glob as _g
    month = time.strftime("%Y-%m"); os.makedirs(os.path.join(HERE, "spend"), exist_ok=True)
    led = os.path.join(HERE, "spend", f"{os.environ.get('GITHUB_RUN_ID', 'local')}.json")
    spent = sum(json.load(open(f)).get(month, 0.0) for f in _g.glob(os.path.join(HERE, "spend", "*.json")) if f != led)
    spent += json.load(open(os.path.join(HERE, "spend.json"))).get(month, 0.0) if os.path.exists(os.path.join(HERE, "spend.json")) else 0.0
    todo = [c for c in codes.split(",") if c]
    print(f"{len(todo)} episodes -> {len(todo)} Modal T4 containers; booked this month ${spent:.2f} of ${CAP}", flush=True)
    if spent >= CAP:
        print("MODAL MONTHLY BUDGET REACHED: not starting", flush=True); sys.exit(4)
    print("voices:", prepare.remote(), flush=True)
    dst = os.path.join(HERE, "..", "fisabil", "modal_takes"); os.makedirs(dst, exist_ok=True)
    book = {month: 0.0}
    for res in voice_one.map(todo, return_exceptions=True):
        if isinstance(res, Exception):
            print("EPISODE FAILED", repr(res)[:800], flush=True); continue
        with tarfile.open(fileobj=io.BytesIO(res.pop("tar")), mode="r:gz") as tf:
            tf.extractall(dst)
        lg = res.pop("log")
        open(os.path.join(dst, res["code"] + ".log"), "w").write(lg[-20000:])
        if not res["fixed"]:
            print(f"== {res['code']} not finished, log tail:\n" + "\n".join(lg.splitlines()[-25:]), flush=True)
        print(json.dumps(res, ensure_ascii=False), flush=True)
        book[month] = round(book[month] + (res["min"] + 3) / 60 * RATE_PER_H, 3)
        json.dump(book, open(led, "w"), indent=1)
    print(f"this run booked ${book[month]:.2f}; month total ${spent + book[month]:.2f} of ${CAP}", flush=True)
