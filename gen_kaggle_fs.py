"""Fi Sabil (FS) ONLY: run the voice pass of the listed episodes on Kaggle's free GPU, bring the takes back.

    python gen_kaggle_fs.py            (codes from fisabil/gpu.json {"episodes": [...]})

1. packs fisabil/ code + assets + the episodes' current takes (vo/<code>*) into a PRIVATE Kaggle dataset version
   (a nonce file proves the kernel sees this exact version);
2. pushes the private GPU kernel kaggle_assets/fs_voice_kernel.py: `fs_make.py <code> fix` with FS_DEVICE=cuda and
   FS_NO_RENDER=1 (same model + settings + strict gate as the CPU build, nothing is rendered there);
3. polls it, downloads fs_vo.tar.gz, unpacks the takes into fisabil/vo (paths rewritten to this checkout) and
   writes the episodes whose every line passed the gate to $GITHUB_OUTPUT `render=[...]`.
Auth: KAGGLE_API_TOKEN (+ KAGGLE_USERNAME), or legacy KAGGLE_USERNAME + KAGGLE_KEY (same as gen_kaggle_iz.py).
"""
import os, sys, json, re, time, shutil, tarfile, subprocess, uuid, glob

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.join(HERE, "fisabil")
VO = os.path.join(FS, "vo")
TPL = os.path.join(HERE, "kaggle_assets", "fs_voice_kernel.py")
DS_DIR = os.path.join(HERE, "_fs_ds")
K_DIR = os.path.join(HERE, "_fs_kernel")
DL = os.path.join(HERE, "_fs_out")
KAGGLE_VO = "/kaggle/temp_fs/fisabil/vo"   # where the kernel unpacks the takes
DS_SLUG, K_SLUG, K_TITLE = "fisabil-voice-src", "fisabil-voice-gpu", "fisabil voice gpu"
POLL = 30
TIMEOUT_MIN = int(os.environ.get("KAGGLE_TIMEOUT_MIN", "320"))


def log(*a):
    print(*a, flush=True)


def run(cmd):
    log("+", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if out:
        log(out[:3000])
    return r, out


def setup_auth():
    d = os.path.expanduser("~/.kaggle"); os.makedirs(d, exist_ok=True)
    user = os.environ.get("KAGGLE_USERNAME", "").strip()
    token = os.environ.get("KAGGLE_API_TOKEN", "").strip()
    key = os.environ.get("KAGGLE_KEY", "").strip()
    if token:
        p = os.path.join(d, "access_token"); open(p, "w").write(token); os.chmod(p, 0o600)
    elif user and key:
        p = os.path.join(d, "kaggle.json"); json.dump({"username": user, "key": key}, open(p, "w")); os.chmod(p, 0o600)
    else:
        log("ERROR: no Kaggle auth secrets"); sys.exit(78)
    if not user:
        log("ERROR: KAGGLE_USERNAME not set"); sys.exit(78)
    return user


def status_word(out):
    m = re.search(r'status\s+"?(?:kernelworkerstatus\.)?([a-z_]+)', out.lower())
    return m.group(1) if m else ""


def pack_dataset(user, codes, nonce):
    shutil.rmtree(DS_DIR, ignore_errors=True); os.makedirs(DS_DIR)
    open(os.path.join(FS, "NONCE"), "w").write(nonce)
    with tarfile.open(os.path.join(DS_DIR, "fs_src.tar.gz"), "w:gz") as tf:
        for p in glob.glob(os.path.join(FS, "*.py")) + [os.path.join(FS, "NONCE"), os.path.join(FS, "eps"),
                                                         os.path.join(FS, "assets")]:
            tf.add(p, arcname=os.path.relpath(p, HERE), filter=lambda t: None if "__pycache__" in t.name else t)
        for c in codes:
            for p in glob.glob(os.path.join(VO, c + "*")):
                if p.endswith(".json"):          # takes are referenced by absolute path: point them at the kernel's copy
                    import io
                    data = json.dumps(fix_paths(json.load(open(p)), KAGGLE_VO), ensure_ascii=False).encode()
                    ti = tarfile.TarInfo(os.path.relpath(p, HERE)); ti.size = len(data)
                    tf.addfile(ti, io.BytesIO(data))
                else:
                    tf.add(p, arcname=os.path.relpath(p, HERE))
    os.remove(os.path.join(FS, "NONCE"))
    json.dump({"title": "fisabil voice src", "id": f"{user}/{DS_SLUG}", "licenses": [{"name": "CC0-1.0"}]},
              open(os.path.join(DS_DIR, "dataset-metadata.json"), "w"))
    log("dataset size", round(os.path.getsize(os.path.join(DS_DIR, "fs_src.tar.gz")) / 1e6, 1), "MB")


def upload_dataset(user):
    ds = f"{user}/{DS_SLUG}"
    r, out = run(["kaggle", "datasets", "status", ds])
    if r.returncode != 0 or "not found" in out.lower() or "404" in out:
        r, out = run(["kaggle", "datasets", "create", "-p", DS_DIR])
    else:
        r, out = run(["kaggle", "datasets", "version", "-p", DS_DIR, "-m", "fs voice batch"])
    if r.returncode != 0:
        log("ERROR: dataset upload failed"); sys.exit(5)
    t = time.time()
    while time.time() - t < 20 * 60:
        time.sleep(15)
        r, out = run(["kaggle", "datasets", "status", ds])
        if "ready" in out.lower():
            return ds
        if "error" in out.lower() and "processing" not in out.lower():
            break
    log("ERROR: dataset never became ready"); sys.exit(6)


def push_kernel(user, ds, codes, nonce):
    shutil.rmtree(K_DIR, ignore_errors=True); os.makedirs(K_DIR)
    body = open(TPL).read().replace("__NONCE__", nonce).replace("__CODES__", json.dumps(codes))
    open(os.path.join(K_DIR, "fs_voice_kernel.py"), "w").write(body)
    json.dump({"id": f"{user}/{K_SLUG}", "title": K_TITLE, "code_file": "fs_voice_kernel.py", "language": "python",
               "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
               "dataset_sources": [ds]}, open(os.path.join(K_DIR, "kernel-metadata.json"), "w"), indent=1)
    r, out = run(["kaggle", "kernels", "push", "-p", K_DIR])
    if r.returncode != 0:
        log("ERROR: kernel push failed"); sys.exit(7)


def wait(kid, minutes):
    t = time.time(); word = ""
    while time.time() - t < minutes * 60:
        time.sleep(POLL)
        r, out = run(["kaggle", "kernels", "status", kid])
        word = status_word(out)
        if word == "complete" or word in ("error",) or word.startswith("cancel"):
            return word
    return word or "timeout"


def fix_paths(obj, to=VO):
    """take paths are absolute (machine that recorded them): re-root every .../vo/<file>.wav under `to`."""
    if isinstance(obj, dict):
        return {k: fix_paths(v, to) for k, v in obj.items()}
    if isinstance(obj, list):
        return [fix_paths(v, to) for v in obj]
    if isinstance(obj, str) and obj.startswith("/") and "/vo/" in obj and obj.endswith(".wav"):
        return os.path.join(to, obj.rsplit("/vo/", 1)[1])
    return obj


def main():
    codes = json.load(open(os.path.join(FS, "gpu.json")))["episodes"]
    user = setup_auth(); kid = f"{user}/{K_SLUG}"
    log("episodes:", codes)
    r, out = run(["kaggle", "kernels", "status", kid])
    if status_word(out) in ("queued", "running"):
        log("an earlier version is still", status_word(out), "- waiting for it before pushing a new one")
        wait(kid, 120)
    nonce = uuid.uuid4().hex[:12]
    pack_dataset(user, codes, nonce)
    ds = upload_dataset(user)
    push_kernel(user, ds, codes, nonce)
    st = wait(kid, TIMEOUT_MIN)
    log("kernel status:", st)
    shutil.rmtree(DL, ignore_errors=True); os.makedirs(DL)
    run(["kaggle", "kernels", "output", kid, "-p", DL])
    summ = {}
    sp = os.path.join(DL, "fs_summary.json")
    if os.path.exists(sp):
        summ = json.load(open(sp))
        log("GPU:", summ.get("gpu"), "torch", summ.get("torch"), "error:", summ.get("error"))
    if summ.get("nonce") not in (None, nonce):
        log("ERROR: output belongs to another kernel version"); sys.exit(8)
    tb = os.path.join(DL, "fs_vo.tar.gz")
    done = []
    if os.path.exists(tb):
        with tarfile.open(tb) as tf:
            for m in tf.getmembers():
                if m.isfile() and re.match(r"^(vo|out)/FS-[AB]\d\d[^/]*$", m.name):
                    tf.extract(m, FS)
        for c in codes:
            js = os.path.join(VO, c + ".json")
            if os.path.exists(js):
                json.dump(fix_paths(json.load(open(js))), open(js, "w"), ensure_ascii=False, indent=1)
        for c, v in summ.get("codes", {}).items():
            log(f"--- {c}: rc {v['rc']} in {v['min']} min"); log("\n".join(v["tail"][-8:]))
            if v["rc"] == 0:
                done.append(c)
    for f in glob.glob(os.path.join(DL, "logs", "*.txt")):
        shutil.copy(f, os.path.join(FS, "out", os.path.basename(f).replace(".txt", ".gpu.txt")))
    log("voice verified on GPU:", done)
    if os.environ.get("GITHUB_OUTPUT"):
        open(os.environ["GITHUB_OUTPUT"], "a").write(f"render={json.dumps(done)}\n")
    return 0 if st == "complete" else 2


if __name__ == "__main__":
    sys.exit(main())
