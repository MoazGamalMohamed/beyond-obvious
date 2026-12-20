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
POLL = 60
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
PER_GPU = int(CFG.get("per_gpu", 1))
# Dec 13 (moaz): route "r5" = the retrained voice + fs_gate_batch.py (VOICE_FIX_ROUTE.md). Its kernel also mounts the
# PRIVATE dataset <user>/fisabil-voice-private (fisabil_private_ds.yml) and returns takes/<CODE>/L*.wav|json, which
# harvest puts in fisabil/gpu_takes/ (packaged into vo/ + rendered as a separate step).
ROUTE = CFG.get("route", "")
if ROUTE == "r5":
    TPL = os.path.join(HERE, "kaggle_assets", "fs_r5_kernel.py")
TAKES_DIR = os.path.join(FS, "gpu_takes")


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
        # Dec 12: + the locked voice identities (voice_lock.json), moaz's reading as text (native/index.json: words,
        # phonemes, timings, no audio) and the film / cinematic scripts (films/*.py), so a GPU wave judges a take
        # exactly as the CPU build does and can voice FS-F chunks
        data = [os.path.join(FS, f) for f in ("egref_index.json.gz", "slip_stats.json", "voice_lock.json", "kaggle_lines.json",
                                              os.path.join("native", "index.json"))
                if os.path.exists(os.path.join(FS, f))]
        for p in glob.glob(os.path.join(FS, "*.py")) + glob.glob(os.path.join(FS, "films", "*.py")) + data + [
                os.path.join(FS, "NONCE"), os.path.join(FS, "eps"), os.path.join(FS, "assets")]:
            tf.add(p, arcname=os.path.relpath(p, HERE), filter=lambda t: None if "__pycache__" in t.name else t)
        for c in ([] if ROUTE == "r5" else codes):          # r5 voices from scratch: no old takes needed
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
            .replace("__TAKES__", str(TAKES)).replace("__PER_GPU__", str(PER_GPU)))
    open(os.path.join(K_DIR, "fs_voice_kernel.py"), "w").write(body)
    json.dump({"id": f"{user}/{slug}", "title": slug.replace("-", " "), "code_file": "fs_voice_kernel.py", "language": "python",
               "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
               "dataset_sources": [ds] + ([f"{user}/fisabil-voice-private", f"{user}/fisabil-voice-mariam"] if ROUTE == "r5" else []), **({"machine_shape": ACC} if ACC else {})},
              open(os.path.join(K_DIR, "kernel-metadata.json"), "w"), indent=1)
    # accelerator "" = Idiom Zoo's working config (enable_gpu only, Kaggle picks the GPU)
    r, out = run(["kaggle", "kernels", "push", "-p", K_DIR] + (["--accelerator", ACC] if ACC else []))
    if r.returncode != 0 or "error" in out.lower() or "successfully pushed" not in out.lower():
        log("kernel not started:", out[-200:]); return False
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
    if m:
        return (int(m.group(2)), m.group(1))
    m = re.match(r"FS-P(\d+)$", code)                   # Physics of Danger daily (from Dec 15): P(n) posts with A(n-3)
    return (int(m.group(1)) - 3, "C") if m else (999, code)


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
    state = {"wave": WAVE, "nonce": nonce, "dataset": ds, "takes": TAKES, "per_gpu": PER_GPU,
             "pushed": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "shards": {f"fs-voice-{WAVE}-{i}": {"codes": part} for i, part in enumerate(shards, 1)}}
    json.dump(state, open(STATE, "w"), indent=1)
    return 0


def start_shard(user, state, slug):
    """push one waiting shard; False when Kaggle has no free GPU session (2 per account)"""
    global TAKES, PER_GPU
    TAKES = state.get("takes", TAKES)
    PER_GPU = state.get("per_gpu", 1)
    if not push_kernel(user, state["dataset"], state["shards"][slug]["codes"], state["nonce"], slug):
        return False
    state["shards"][slug]["started"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    log(slug, "started ->", state["shards"][slug]["codes"])
    return True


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
        log(slug, "listeners on:", summ.get("listen_device"), summ.get("listen_impl"))
        for c, v in summ.get("codes", {}).items():
            if v.get("takes"):
                log(f"   {c}: {v['takes']} takes, voice {v['voice_s']} s + checks {v['checks_s']} s "
                    f"= {round((v['voice_s'] + v['checks_s']) / v['takes'], 1)} s per take")
    if summ.get("nonce") not in (None, nonce):
        log("ERROR:", slug, "output belongs to another version"); return [], summ
    done = []
    tk = os.path.join(dl, "fs_takes.tar.gz")
    if os.path.exists(tk):                                   # route r5
        with tarfile.open(tk) as tf:
            for m in tf.getmembers():
                if m.isfile() and re.match(r"^takes/(FS-[A-Z]\d+/(L\d\d\.(wav|json)|FIXED)|FS-[A-Z]\d+\.log)$", m.name):
                    m.name = m.name[len("takes/"):]; tf.extract(m, TAKES_DIR)
        for c, v in summ.get("codes", {}).items():
            log(f"--- {c}: {v.get('min')} min, fixed {v.get('fixed')}, scores {v.get('scores')}")
            if v.get("fixed"):
                done.append(c)
    if ROUTE == "r5":
        log(slug, "summary error:", summ.get("error"), "| model:", summ.get("model"))
        os.makedirs(TAKES_DIR, exist_ok=True)
        for f in glob.glob(os.path.join(dl, "*.log")):       # the kernel's own log, kept with the takes
            shutil.copy(f, os.path.join(TAKES_DIR, f"{slug}.kernel.log"))
            if summ.get("error") or not done:
                log("----- tail of", os.path.basename(f), "-----"); log(open(f, errors="replace").read()[-4000:])
        return done, summ
    tb = os.path.join(dl, "fs_vo.tar.gz")
    if os.path.exists(tb):
        with tarfile.open(tb) as tf:
            for m in tf.getmembers():
                if m.isfile() and re.match(r"^(vo|out)/FS-[A-Z]\d+[^/]*$", m.name) and ".wav.c" not in m.name:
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
    for f in glob.glob(os.path.join(dl, "*.log")):        # the GPU-listener probe's own output, every harvest
        probe = [ln for ln in open(f, errors="replace").read().splitlines() if "probe" in ln or "Error" in ln][-20:]
        if probe:
            log("----- probe lines of", os.path.basename(f), "-----"); log("\n".join(x[:400] for x in probe))
    if summ.get("error"):
        for f in glob.glob(os.path.join(dl, "*.log")):
            log("----- tail of", os.path.basename(f), "-----"); log(open(f, errors="replace").read()[-4000:])
    return done, summ


def git(*a):
    return subprocess.run(["git"] + list(a), cwd=HERE, capture_output=True, text=True)


def commit(msg, paths):
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    git("config", "user.name", "fisabil-bot"); git("config", "user.email", "actions@users.noreply.github.com")
    for p in paths:
        if os.path.exists(os.path.join(HERE, p)):
            git("add", "-A", p)
    if git("commit", "-q", "-m", msg).returncode != 0:
        return
    ref = os.environ.get("GITHUB_REF_NAME", "claude/project-thread-xrdc6n")
    for i in range(8):
        if git("pull", "-q", "--rebase", "origin", ref).returncode == 0 and git("push", "-q", "origin", "HEAD:" + ref).returncode == 0:
            return
        git("rebase", "--abort")
        time.sleep(4 * (i + 1))
    log("WARNING: could not push", msg)


def dispatch_render(codes):
    """render (and re-check) the harvested episodes in the normal build workflow, right away. Sound-only chunks
    (FS-F...: films, cinematic line) get `soundfix`: the CPU listener hears every kept take again, no picture."""
    if not codes or not os.environ.get("GITHUB_ACTIONS"):
        return
    repo, ref = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_REF_NAME")
    for mode, part in (("render", [c for c in codes if not c.startswith("FS-F")]),
                       ("soundfix", [c for c in codes if c.startswith("FS-F")])):
        if not part:
            continue
        r = subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo}/actions/workflows/fisabil_build.yml/dispatches",
                            "-f", f"ref={ref}", "-f", f"inputs[episodes]={json.dumps(part)}", "-f", f"inputs[mode]={mode}",
                            "-f", f"inputs[parallel]={CFG.get('parallel', 8)}"], capture_output=True, text=True)
        log(mode, "dispatched for", part, "" if r.returncode == 0 else "FAILED: " + (r.stdout + r.stderr)[-300:])


def manage(user):
    """one runner for every wave in gpu.json "waves" (priority order): start waiting shards whenever Kaggle has a
    free GPU session, harvest each finished shard, commit its takes and send its episodes to render at once."""
    global STATE
    waves = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in CFG.get("waves", [WAVE])]
    states = {}
    for w in waves:
        p = os.path.join(FS, f"gpu_state_{w}.json")
        if os.path.exists(p):
            states[w] = json.load(open(p))
    t0, last, busy_until = time.time(), {}, 0
    while time.time() - t0 < TIMEOUT_MIN * 60:
        open_shards = 0
        for w, st in states.items():
            STATE = os.path.join(FS, f"gpu_state_{w}.json")
            changed = False
            for slug, v in st["shards"].items():
                if v.get("harvested"):
                    continue
                open_shards += 1
                if not v.get("started"):
                    if time.time() >= busy_until:
                        if start_shard(user, st, slug):
                            changed = True
                        else:
                            busy_until = time.time() + 120          # no free session: try again in 2 min
                    continue
                word = status(f"{user}/{slug}")
                if word != last.get(slug):
                    log(time.strftime("%H:%M:%SZ", time.gmtime()), slug, "->", word); last[slug] = word
                if word == "complete" or word == "error" or word.startswith("cancel"):
                    done, summ = harvest(user, slug, v, st["nonce"])
                    v.update(harvested=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), status=word,
                             verified=sorted(done, key=posting_key),
                             minutes={c: x.get("min") for c, x in summ.get("codes", {}).items()},
                             listeners=f"{summ.get('listen_device')}/{summ.get('listen_impl')}",
                             takes={c: [x.get("takes"), x.get("voice_s"), x.get("checks_s")]
                                    for c, x in summ.get("codes", {}).items() if x.get("takes")})
                    json.dump(st, open(STATE, "w"), indent=1)
                    write_claims(drop=v["codes"])           # harvested: the CPU jobs may touch these codes again
                    paths = [f"fisabil/gpu_state_{w}.json", "fisabil/gpu_claims.json", "fisabil/gpu_takes"]
                    for c in v["codes"]:
                        paths += [os.path.relpath(q, HERE) for q in glob.glob(os.path.join(VO, c + "*"))
                                  if ".wav.c" not in q]
                        paths += [f"fisabil/out/{c}.log", f"fisabil/out/{c}.gpu.txt"]
                    commit(f"fisabil GPU voice: {slug} ({len(done)}/{len(v['codes'])} verified)", paths)
                    if ROUTE != "r5":
                        dispatch_render(sorted(done, key=posting_key))
                    open_shards -= 1
                    changed = True
            if changed:
                json.dump(st, open(STATE, "w"), indent=1)
                commit(f"fisabil GPU wave {w}: shard state", [f"fisabil/gpu_state_{w}.json"])
        if not open_shards:
            log("every shard harvested"); return 0
        time.sleep(POLL)
    log("time is up: handing over to a fresh manager run")
    # Dec 14: the runner's 6 h limit used to leave started shards unharvested for hours (nobody re-pushed gpu.json).
    # Now the manager switches gpu.json to mode "manage" and dispatches the next run itself (GITHUB_TOKEN dispatch).
    if os.environ.get("GITHUB_ACTIONS"):
        gp = os.path.join(FS, "gpu.json")
        g = json.load(open(gp))
        if g.get("mode") != "manage":
            g["mode"] = "manage"
            json.dump(g, open(gp, "w"), ensure_ascii=False, indent=1)
            commit("fisabil GPU: manager hand-over (mode manage)", ["fisabil/gpu.json"])
        ref = os.environ.get("GITHUB_REF_NAME", "claude/project-thread-xrdc6n")
        r = subprocess.run(["gh", "api", "-X", "POST",
                            f"repos/{os.environ.get('GITHUB_REPOSITORY')}/actions/workflows/fisabil_gpu.yml/dispatches",
                            "-f", f"ref={ref}"], capture_output=True, text=True)
        log("next manager dispatched" if r.returncode == 0 else "dispatch failed: " + (r.stdout + r.stderr)[-300:])
    return 0


def main():
    user = setup_auth()
    what = sys.argv[1] if len(sys.argv) > 1 else CFG.get("mode", "push")
    if what == "push":
        return push(user)
    return manage(user)


if __name__ == "__main__":
    sys.exit(main())
