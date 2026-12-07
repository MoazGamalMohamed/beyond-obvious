"""Fi Sabil (FS) ONLY: run the voice pass of the listed episodes on Kaggle's free GPU, bring the takes back.

    python gen_kaggle_fs.py push       (fisabil/gpu.json {"wave", "episodes", "shards", "takes"})
    python gen_kaggle_fs.py wait       (poll every shard of the wave, harvest each as it completes)

A wave = one private dataset version + `shards` kernels (fs-voice-<wave>-<i>), each a Kaggle GPU session with
2 x T4 and one worker per GPU. Episodes are dealt to the shards in posting order. gpu_claims.json lists every
episode a GPU wave owns, so CPU build jobs leave those alone (fs_make.gpu_claimed).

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
# the wave: FS_WAVE (the push job hands it to the wait job, so a newer gpu.json cannot redirect a running wave)
WAVE = re.sub(r"[^a-z0-9]", "", (os.environ.get("FS_WAVE") or
                                 str(json.load(open(os.path.join(FS, "gpu.json"))).get("wave", "w1"))).lower()) or "w1"
DS_SLUG = f"fisabil-voice-src-{WAVE}"
POLL = 30
CFG = json.load(open(os.path.join(FS, "gpu.json")))
# GPU type: name it explicitly (an empty machine_shape lands on Kaggle's default pool; CLI 2.x says the old P100
# default is retired and runs "on a replacement"). T4 x2 is the documented free GPU shape.
ACC = CFG.get("accelerator", "NvidiaTeslaT4")
# How long this GitHub job waits for Kaggle. Kaggle's GPU queue can hold a kernel for hours at busy times (the
# Idiom Zoo kernel sat QUEUED 11:39-17:27Z on Dec 5, then started within 30 s on Dec 6 morning), and a GitHub runner
# polling that queue is a wasted runner. So wait briefly, record the pushed version in gpu_state.json, and let a
# later "harvest" run collect it (the kernel keeps its place in Kaggle's queue meanwhile).
TIMEOUT_MIN = int(CFG.get("wait_min", os.environ.get("KAGGLE_TIMEOUT_MIN", "30")))
STATE = os.path.join(FS, f"gpu_state_{WAVE}.json")
CLAIMS = os.path.join(FS, "gpu_claims.json")
N_SHARDS = int(CFG.get("shards", 2))
TAKES = int(CFG.get("takes", 12))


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
        data = [os.path.join(FS, f) for f in ("egref_index.json.gz", "slip_stats.json") if os.path.exists(os.path.join(FS, f))]
        for p in glob.glob(os.path.join(FS, "*.py")) + data + [os.path.join(FS, "NONCE"), os.path.join(FS, "eps"),
                                                                os.path.join(FS, "assets")]:
            tf.add(p, arcname=os.path.relpath(p, HERE), filter=lambda t: None if "__pycache__" in t.name else t)
        for c in codes:
            for p in [q for q in glob.glob(os.path.join(VO, c + "*")) if ".wav.c" not in q]:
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


def push_kernel(user, ds, codes, nonce, slug):
    shutil.rmtree(K_DIR, ignore_errors=True); os.makedirs(K_DIR)
    body = (open(TPL).read().replace("__NONCE__", nonce).replace("__CODES__", json.dumps(codes))
            .replace("__TAKES__", str(TAKES)))
    open(os.path.join(K_DIR, "fs_voice_kernel.py"), "w").write(body)
    json.dump({"id": f"{user}/{slug}", "title": slug.replace("-", " "), "code_file": "fs_voice_kernel.py", "language": "python",
               "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
               "dataset_sources": [ds], **({"machine_shape": ACC} if ACC else {})},
              open(os.path.join(K_DIR, "kernel-metadata.json"), "w"), indent=1)
    # accelerator "" = Idiom Zoo's working config (enable_gpu only, Kaggle picks the GPU)
    r, out = run(["kaggle", "kernels", "push", "-p", K_DIR] + (["--accelerator", ACC] if ACC else []))
    if r.returncode != 0:
        log("ERROR: kernel push failed"); return False
    return True


def status(kid):
    r = subprocess.run(["kaggle", "kernels", "status", kid], capture_output=True, text=True)
    return status_word(r.stdout + r.stderr)


def wait(kid, minutes):
    t = time.time(); word = last = ""
    while time.time() - t < minutes * 60:
        time.sleep(POLL)
        word = status(kid)
        if word != last:
            log(time.strftime("%H:%M:%SZ", time.gmtime()), "kernel status ->", word); last = word
        if word == "complete" or word in ("error",) or word.startswith("cancel"):
            return word
    return word or "timeout"


def account_kernels(kid):
    """diagnostic for a long QUEUE: show the account's other recent kernels + status (a GPU session already
    running/queued on the same account, e.g. another brand's kernel, holds ours back)."""
    r = subprocess.run(["kaggle", "kernels", "list", "--mine", "--sort-by", "dateRun", "--page-size", "8", "--csv"],
                       capture_output=True, text=True)
    refs = [ln.split(",")[0] for ln in r.stdout.splitlines()[1:] if "/" in ln.split(",")[0]]
    for ref in refs:
        log("  account kernel", ref, "->", status(ref) or "?", "(this batch)" if ref == kid else "")


def fix_paths(obj, to=VO):
    """take paths are absolute (machine that recorded them): re-root every .../vo/<file>.wav under `to`."""
    if isinstance(obj, dict):
        return {k: fix_paths(v, to) for k, v in obj.items()}
    if isinstance(obj, list):
        return [fix_paths(v, to) for v in obj]
    if isinstance(obj, str) and obj.startswith("/") and "/vo/" in obj and obj.endswith(".wav"):
        return os.path.join(to, obj.rsplit("/vo/", 1)[1])
    return obj


def posting_key(code):
    m = re.match(r"FS-([AB])(\d+)$", code)
    return (int(m.group(2)), m.group(1)) if m else (999, code)


def deal(codes, n):
    """posting order, dealt round-robin: every shard starts with the earliest slots"""
    codes = sorted(codes, key=posting_key)
    return [codes[i::n] for i in range(n) if codes[i::n]]


def write_claims(add=(), drop=()):
    cl = json.load(open(CLAIMS)) if os.path.exists(CLAIMS) else {}
    have = set(cl.get("codes", [])) | set(add)
    have -= set(drop)
    cl = {"_comment": "episodes voiced on the Kaggle GPU (gen_kaggle_fs.py); CPU build jobs skip them. Remove a "
                      "code here to hand it back to the CPU build.", "codes": sorted(have, key=posting_key)}
    json.dump(cl, open(CLAIMS, "w"), indent=1)


def push(user):
    codes = CFG["episodes"]
    nonce = uuid.uuid4().hex[:12]
    shards = deal(codes, N_SHARDS)
    log("wave", WAVE, "|", len(codes), "episodes in", len(shards), "shards | takes/round", TAKES)
    write_claims(add=codes)
    pack_dataset(user, codes, nonce)
    ds = upload_dataset(user)
    state = {"wave": WAVE, "nonce": nonce, "dataset": ds, "takes": TAKES,
             "pushed": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "shards": {}}
    for i, part in enumerate(shards, 1):
        slug = f"fs-voice-{WAVE}-{i}"
        if status(f"{user}/{slug}") == "running":
            log(slug, "is still RUNNING an older version: not pushing over it"); continue
        if push_kernel(user, ds, part, nonce, slug):
            state["shards"][slug] = {"codes": part}
            log(slug, "->", part)
    json.dump(state, open(STATE, "w"), indent=1)
    return 0 if state["shards"] else 7


def harvest(user, slug, sh, nonce):
    kid = f"{user}/{slug}"
    dl = os.path.join(DL, slug)
    shutil.rmtree(dl, ignore_errors=True); os.makedirs(dl)
    run(["kaggle", "kernels", "output", kid, "-p", dl])
    summ = {}
    sp = os.path.join(dl, "fs_summary.json")
    if os.path.exists(sp):
        summ = json.load(open(sp))
        log(slug, "GPU:", summ.get("gpu"), "torch", summ.get("torch"), "error:", summ.get("error"))
    if summ.get("nonce") not in (None, nonce):
        log("ERROR:", slug, "output belongs to another version"); return [], summ
    done = []
    tb = os.path.join(dl, "fs_vo.tar.gz")
    if os.path.exists(tb):
        with tarfile.open(tb) as tf:
            for m in tf.getmembers():
                if m.isfile() and re.match(r"^(vo|out)/FS-[AB]\d\d[^/]*$", m.name) and ".wav.c" not in m.name:
                    tf.extract(m, FS)
        for c in summ.get("codes", {}):
            js = os.path.join(VO, c + ".json")
            if os.path.exists(js):
                json.dump(fix_paths(json.load(open(js))), open(js, "w"), ensure_ascii=False, indent=1)
    for c, v in summ.get("codes", {}).items():
        log(f"--- {c}: rc {v['rc']} in {v['min']} min (gpu {v.get('gpu')})"); log("\n".join(v["tail"][-8:]))
        if v["rc"] == 0:
            done.append(c)
    for f in glob.glob(os.path.join(dl, "logs", "*.txt")):
        shutil.copy(f, os.path.join(FS, "out", os.path.basename(f).replace(".txt", ".gpu.txt")))
    if summ.get("error"):
        for f in glob.glob(os.path.join(dl, "*.log")):
            log("----- tail of", os.path.basename(f), "-----"); log(open(f, errors="replace").read()[-4000:])
    return done, summ


def wait_all(user):
    if not os.path.exists(STATE):
        log("nothing pushed for wave", WAVE); return 0
    state = json.load(open(STATE))
    left = {s for s, v in state["shards"].items() if not v.get("harvested")}
    done_all = []
    t0, last = time.time(), {}
    while left and time.time() - t0 < TIMEOUT_MIN * 60:
        for slug in sorted(left):
            word = status(f"{user}/{slug}")
            if word != last.get(slug):
                log(time.strftime("%H:%M:%SZ", time.gmtime()), slug, "->", word); last[slug] = word
            if word == "complete" or word == "error" or word.startswith("cancel"):
                done, summ = harvest(user, slug, state["shards"][slug], state["nonce"])
                v = state["shards"][slug]
                v.update(harvested=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), status=word, verified=done,
                         minutes={c: x.get("min") for c, x in summ.get("codes", {}).items()})
                done_all += done
                left.discard(slug)
                json.dump(state, open(STATE, "w"), indent=1)
        if left:
            time.sleep(POLL)
    if left:
        log("still running:", sorted(left), "- the next 'wait' run collects them")
    log("voice verified on GPU:", done_all)
    if os.environ.get("GITHUB_OUTPUT"):
        open(os.environ["GITHUB_OUTPUT"], "a").write(f"render={json.dumps(sorted(done_all, key=posting_key))}\n")
    return 0


def main():
    user = setup_auth()
    what = sys.argv[1] if len(sys.argv) > 1 else CFG.get("mode", "push")
    if what == "push":
        return push(user)
    return wait_all(user)


if __name__ == "__main__":
    sys.exit(main())
