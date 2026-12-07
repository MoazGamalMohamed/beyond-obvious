#!/usr/bin/env python3
"""Generate Idiom Zoo songs on Kaggle's free GPU, from GitHub Actions.

Reads songsrc_idiomzoo/*.json (episode = slug + bpm + seed + lyrics), figures out
which songs are still missing from songs_idiomzoo/, and generates them by pushing a
Kaggle SCRIPT kernel that runs the ACE-Step v1.5 XL-Turbo code of the
`victor/ace-step-jam` Space on Kaggle's own GPU. No ZeroGPU quota is used, so this
is the "always available" path; the ZeroGPU Space (gen_all.py in the render
container) stays wired as the fallback.

Env (GitHub Actions secrets):
  KAGGLE_USERNAME, KAGGLE_KEY   (required)
  HF_TOKEN                      (optional; forwarded only if the model needs auth)

Idempotent: a song already present in songs_idiomzoo/ is skipped. The kernel is a
single reusable slug per account, re-run on each dispatch.
"""
import os
import sys
import json
import re
import time
import glob
import base64
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "songsrc_idiomzoo")
OUT = os.path.join(HERE, "songs_idiomzoo_v2")  # style v2 (see kaggle_assets template)
TPL = os.path.join(HERE, "kaggle_assets", "iz_kaggle_batch_template.py")
PUSH = os.path.join(HERE, "_kaggle_push")
DL = os.path.join(HERE, "_kaggle_out")
KERNEL_SLUG = "iz-ace-step-gen"  # must equal the slug Kaggle derives from the title "IZ ACE-Step gen"; a mismatch makes status/output poll a nonexistent kernel
MINBYTES = 100_000
POLL_SECONDS = 30
TIMEOUT_MIN = int(os.environ.get("KAGGLE_TIMEOUT_MIN", "170"))  # GPU queue can be long


def log(*a):
    print(*a, flush=True)


def setup_auth():
    """Authenticate the Kaggle CLI and return the account username.

    The username is required to name the kernel <username>/<slug>. Auth supports
    both Kaggle credential styles:
      - NEW: a single access token in KAGGLE_API_TOKEN (format KGAT_...), written
        to ~/.kaggle/access_token (the client reads it automatically).
      - LEGACY: KAGGLE_USERNAME + KAGGLE_KEY, written to ~/.kaggle/kaggle.json.
    """
    d = os.path.expanduser("~/.kaggle")
    os.makedirs(d, exist_ok=True)
    user = os.environ.get("KAGGLE_USERNAME", "").strip()
    token = os.environ.get("KAGGLE_API_TOKEN", "").strip()
    key = os.environ.get("KAGGLE_KEY", "").strip()

    if token:
        p = os.path.join(d, "access_token")
        with open(p, "w") as f:
            f.write(token)
        os.chmod(p, 0o600)
        os.environ["KAGGLE_API_TOKEN"] = token
        log("auth: KAGGLE_API_TOKEN")
    elif user and key:
        p = os.path.join(d, "kaggle.json")
        with open(p, "w") as f:
            json.dump({"username": user, "key": key}, f)
        os.chmod(p, 0o600)
        log("auth: KAGGLE_USERNAME + KAGGLE_KEY (legacy)")
    else:
        log("ERROR: no Kaggle auth. Add KAGGLE_API_TOKEN (and KAGGLE_USERNAME) as repo secrets.")
        sys.exit(78)

    if not user:
        log("ERROR: KAGGLE_USERNAME not set - needed to name the kernel under your account.")
        sys.exit(78)
    return user


def pending():
    eps = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        e = json.load(open(f))
        wav = os.path.join(OUT, e["slug"] + ".wav")
        if not (os.path.exists(wav) and os.path.getsize(wav) > MINBYTES):
            eps.append(e)
    return eps


def build_push_dir(user, eps):
    if os.path.isdir(PUSH):
        shutil.rmtree(PUSH)
    os.makedirs(PUSH)
    b64 = base64.b64encode(json.dumps(eps).encode("utf-8")).decode("ascii")
    body = open(TPL).read().replace("__EPISODES_B64__", b64)
    with open(os.path.join(PUSH, "iz_kaggle_batch.py"), "w") as f:
        f.write(body)
    meta = {
        "id": f"{user}/{KERNEL_SLUG}",
        "title": "IZ ACE-Step gen",
        "code_file": "iz_kaggle_batch.py",
        "language": "python",
        "kernel_type": "script",
        "is_private": True,
        "enable_gpu": True,
        "enable_internet": True,
    }
    with open(os.path.join(PUSH, "kernel-metadata.json"), "w") as f:
        json.dump(meta, f, indent=1)


def run(cmd):
    log("+", " ".join(cmd))
    return subprocess.run(cmd, capture_output=True, text=True)


def seed_ok(e):
    """A downloaded take counts only if it was made with the songsrc seed. Takes from before Dec 6 carry no
    .seed file; accept those only for the default seed 1337, so a re-take (new seed) is never answered with
    the old song still sitting in the kernel's output."""
    p = os.path.join(DL, e["slug"] + ".seed")
    want = int(e.get("seed", 1337))
    if os.path.exists(p):
        try:
            return int(open(p).read().strip()) == want
        except ValueError:
            return False
    return want == 1337


def harvest(kid, eps):
    """Download the kernel's current output and copy any pending song it holds into OUT."""
    if os.path.isdir(DL):
        shutil.rmtree(DL)
    os.makedirs(DL)
    r = run(["kaggle", "kernels", "output", kid, "-p", DL])
    if r.stderr.strip():
        log("stderr:", r.stderr.strip()[:2000])
    os.makedirs(OUT, exist_ok=True)
    got = []
    for e in eps:
        src = os.path.join(DL, e["slug"] + ".wav")
        if os.path.exists(src) and os.path.getsize(src) > MINBYTES:
            if not seed_ok(e):
                log("skip stale take (seed differs from songsrc):", e["slug"])
                continue
            shutil.copy(src, os.path.join(OUT, e["slug"] + ".wav"))
            got.append(e["slug"])
    return got


def main():
    eps = pending()
    if not eps:
        log("Nothing pending - all songs already in songs_idiomzoo_v2/.")
        return 0
    user = setup_auth()
    log("pending:", [e["slug"] for e in eps])
    build_push_dir(user, eps)
    kid = f"{user}/{KERNEL_SLUG}"

    # Resume instead of re-queueing: if the last pushed version is still queued or
    # running (a previous dispatch timed out in Kaggle's GPU queue), keep waiting on
    # it; pushing again would drop it to the back of the queue.
    r = run(["kaggle", "kernels", "list", "--mine", "--page-size", "20"])
    log("my kernels:\n" + (r.stdout + r.stderr).strip()[:3000])
    r = run(["kaggle", "kernels", "status", kid])
    m = re.search(r'status\s+"(?:kernelworkerstatus\.)?([a-z_]+)"', (r.stdout + r.stderr).lower())
    prev = m.group(1) if m else ""
    log("previous kernel status:", prev or "(none)")
    if prev == "complete":
        # A version that finished after an earlier dispatch timed out still holds its
        # songs: harvest them before pushing, so finished GPU work is never thrown away.
        got = harvest(kid, eps)
        if got:
            log("harvested from the previous run:", got)
        eps = [e for e in eps if e["slug"] not in got]
        if not eps:
            log("All pending songs came from the previous run - nothing to push.")
            return 0
        build_push_dir(user, eps)
        log("still pending:", [e["slug"] for e in eps])
    if prev in ("queued", "running"):
        log("Previous version still", prev, "- waiting on it instead of pushing.")
    else:
        r = run(["kaggle", "kernels", "push", "-p", PUSH])
        log(r.stdout.strip())
        if r.stderr.strip():
            log("stderr:", r.stderr.strip())

    # The CLI prints e.g.  <ref> has status "complete"  or, on newer CLIs,
    #   <ref> has status "KernelWorkerStatus.ERROR". Normalise to the bare word.
    deadline = time.time() + TIMEOUT_MIN * 60
    status = ""
    while time.time() < deadline:
        time.sleep(POLL_SECONDS)
        r = run(["kaggle", "kernels", "status", kid])
        out = (r.stdout + r.stderr).strip()
        log(out)
        m = re.search(r'status\s+"(?:kernelworkerstatus\.)?([a-z_]+)"', out.lower())
        word = m.group(1) if m else ""
        if word == "complete":
            status = "complete"
            break
        if word in ("error", "cancel_requested", "cancel_acknowledged",
                    "cancelrequested", "cancelacknowledged") or word.startswith("cancel"):
            status = word
            break
        # otherwise queued/running -> keep polling

    if os.path.isdir(DL):
        shutil.rmtree(DL)
    os.makedirs(DL)
    # Always fetch the output: on failure it carries the kernel log we need.
    r = run(["kaggle", "kernels", "output", kid, "-p", DL])
    log(r.stdout.strip())
    if r.stderr.strip():
        log("stderr:", r.stderr.strip())

    if status != "complete":
        log("Kernel did not complete (status:", status or "timeout", ").")
        for name in sorted(os.listdir(DL)):
            if name.endswith((".log", ".txt")):
                path = os.path.join(DL, name)
                txt = open(path, errors="replace").read()
                keys = ("initialize_service", "NOT READY", "Filesystem", "/kaggle/working",
                        "overlay", "GPU", "No space", "Error", "DONE")
                hits = [ln for ln in txt.replace("\\n", "\n").splitlines()
                        if any(k in ln for k in keys)]
                log("---- key lines of", name, "----")
                log("\n".join(hits[:60])[:8000])
                log("---- tail of", name, "----")
                log(txt[-4000:])
        return 2

    os.makedirs(OUT, exist_ok=True)
    got = []
    for e in eps:
        src = os.path.join(DL, e["slug"] + ".wav")
        if os.path.exists(src) and os.path.getsize(src) > MINBYTES:
            shutil.copy(src, os.path.join(OUT, e["slug"] + ".wav"))
            got.append(e["slug"])
        else:
            log("missing output for", e["slug"])
    log("downloaded:", got)
    return 0 if got else 3


def park():
    """Free the GPU slot: replace the kernel's latest version with a CPU-only no-op (Dec 7).

    Kaggle allows 2 GPU sessions per account. A GPU version stuck in Kaggle's queue holds one
    of them and slows every other GPU job (Fi Sabil). Idiom Zoo's January songs were made on
    free GitHub CPU runners, so the GPU kernel is only pushed again when a batch needs it
    (generate_iz_kaggle.yml). Nothing is deleted: this pushes a new version that runs on CPU
    and finishes in seconds."""
    user = setup_auth()
    kid = f"{user}/{KERNEL_SLUG}"
    r = run(["kaggle", "kernels", "status", kid])
    log("before:", (r.stdout + r.stderr).strip())
    if os.path.isdir(PUSH):
        shutil.rmtree(PUSH)
    os.makedirs(PUSH)
    with open(os.path.join(PUSH, "iz_kaggle_batch.py"), "w") as f:
        f.write('print("Idiom Zoo: GPU not needed right now - parked (no GPU session held).")\n')
    meta = {"id": kid, "title": "IZ ACE-Step gen", "code_file": "iz_kaggle_batch.py",
            "language": "python", "kernel_type": "script", "is_private": True,
            "enable_gpu": False, "enable_internet": False}
    with open(os.path.join(PUSH, "kernel-metadata.json"), "w") as f:
        json.dump(meta, f, indent=1)
    r = run(["kaggle", "kernels", "push", "-p", PUSH])
    log((r.stdout + r.stderr).strip())
    for _ in range(20):
        time.sleep(15)
        r = run(["kaggle", "kernels", "status", kid])
        out = (r.stdout + r.stderr).strip()
        log("status:", out)
        if "complete" in out.lower() or "error" in out.lower():
            break
    r = run(["kaggle", "kernels", "list", "--mine", "--page-size", "20"])
    log("my kernels:\n" + (r.stdout + r.stderr).strip()[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(park() if os.environ.get("IZ_KAGGLE_MODE") == "park" else main())
