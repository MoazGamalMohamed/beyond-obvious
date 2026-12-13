"""Voice whole episodes through the r5 route (fs_gate_voice.py), with the second pass:

    python -I fs_gate_batch.py OUTROOT CODE [CODE ...]

Per episode: first pass with 3 takes per line -> OUTROOT/CODE/ (DONE); every line that still has a voice slip, a
score >= 5 or a misheard «واحدة» is recorded again with up to 6 takes into OUTROOT/CODE_r/, and a retake replaces the
first one only when it is better (voice slip first, then score) -> FIXED. Finished episodes are skipped, so a run that
was cut short resumes where it stopped. Environment as for fs_gate_voice.py (FS_VOICE_MODEL, FS_SSL_REF, FS_DEVICE...).
"""
import os, sys, json, glob, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
CODES = sys.argv[2:]
K1, K2 = int(os.environ.get("FS_K1", "3")), int(os.environ.get("FS_K2", "6"))


def voice(code, k, out, lines=None, log=None):
    cmd = [sys.executable, "-u", "-I", os.path.join(HERE, "fs_gate_voice.py"), code, str(k), out] + ([lines] if lines else [])
    with open(log, "a") as f:
        return subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode


def bad_lines(d):
    bad = []
    for f in sorted(glob.glob(f"{d}/L*.json")):
        x = json.load(open(f))
        if x["score"] >= 5 or x["voice_bad"] or "واحدة" in x["ear_bad"]:
            bad.append(str(x["i"]))
    return bad


def key(x):
    return (bool(x["voice_bad"]), x["score"])


def merge(d):
    r = d + "_r"; n = 0
    for f in sorted(glob.glob(f"{r}/L*.json")):
        x = json.load(open(f)); o = f.replace(r, d)
        if os.path.exists(o) and key(x) < key(json.load(open(o))):
            shutil.copy(f.replace(".json", ".wav"), o.replace(".json", ".wav")); shutil.copy(f, o); n += 1
    shutil.rmtree(r, ignore_errors=True)
    return n


for c in CODES:
    d = os.path.join(OUT, c); log = d + ".log"
    if os.path.exists(f"{d}/FIXED"):
        continue
    os.makedirs(d, exist_ok=True)
    if not os.path.exists(f"{d}/DONE"):
        if voice(c, K1, d, log=log) != 0:
            print(c, "first pass failed", flush=True); continue
        open(f"{d}/DONE", "w").close()
    b = bad_lines(d)
    if b:
        voice(c, K2, d + "_r", ",".join(b), log=log)
        print(c, "retried", b, "replaced", merge(d), flush=True)
    open(f"{d}/FIXED", "w").close()
    print(c, "FIXED", flush=True)
