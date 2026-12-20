"""Voice whole episodes through the r5 route (fs_gate_voice.py), with the second pass:

    python -I fs_gate_batch.py OUTROOT CODE [CODE ...]

Per episode: first pass with 3 takes per line -> OUTROOT/CODE/ (DONE); every line that still has a voice slip, a
score >= 5 or a misheard «واحدة» is recorded again with up to 6 takes into OUTROOT/CODE_r/, and a retake replaces the
first one only when it is better (voice slip first, then score); lines that still have a voice slip, a word the listeners
did not hear or a hard sound flag get a third pass with up to 10 takes -> FIXED. Finished episodes are skipped, so a run that
was cut short resumes where it stopped. Environment as for fs_gate_voice.py (FS_VOICE_MODEL, FS_SSL_REF, FS_DEVICE...).
"""
import os, sys, json, glob, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
CODES = sys.argv[2:]
K1, K2, K3 = int(os.environ.get("FS_K1", "3")), int(os.environ.get("FS_K2", "6")), int(os.environ.get("FS_K3", "10"))
HARD = ("heavy_light", "light_heavy", "qaf_hard", "qaf_soft", "geem")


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


def hard_lines(d):
    """what must never ship: a voice slip, a word the listeners did not hear, a hard sound flag (heavy/light, q, geem)"""
    bad = []
    for f in sorted(glob.glob(f"{d}/L*.json")):
        x = json.load(open(f))
        if x["voice_bad"] or x["ear_bad"] or x.get("heavy_bad") or any(len(s) > 1 and s[1] in HARD for s in x["sound"]):
            bad.append(str(x["i"]))
    return bad


def key(x):
    return (bool(x["voice_bad"]), x["score"])


def merge(d, r=None):
    r = r or d + "_r"; n = 0
    for f in sorted(glob.glob(f"{r}/L*.json")):
        x = json.load(open(f)); o = f.replace(r, d)
        if os.path.exists(o) and key(x) < key(json.load(open(o))):
            shutil.copy(f.replace(".json", ".wav"), o.replace(".json", ".wav")); shutil.copy(f, o); n += 1
    shutil.rmtree(r, ignore_errors=True)
    return n


# Dec 20 (moaz "use kaggle"): lines-only mode. kaggle_lines.json {"lines": {CODE: [i, ...]}} voices ONLY those lines
# (FS_KL takes each, the full gate picks the best) and writes no FIXED, so nothing renders until the takes are checked.
_LP = os.path.join(HERE, "kaggle_lines.json")
LINES = json.load(open(_LP)).get("lines", {}) if os.path.exists(_LP) else {}
for c in CODES:
    d = os.path.join(OUT, c); log = d + ".log"
    if c in LINES:
        os.makedirs(d, exist_ok=True)
        rc = voice(c, int(os.environ.get("FS_KL", "10")), d, ",".join(str(i) for i in LINES[c]), log=log)
        print(c, "lines-only", LINES[c], "rc", rc, "hard still", hard_lines(d), flush=True)
        continue
    if os.path.exists(f"{d}/FIXED"):
        continue
    os.makedirs(d, exist_ok=True)
    if not os.path.exists(f"{d}/DONE"):
        if voice(c, K1, d, log=log) != 0:
            print(c, "first pass failed", flush=True); continue
        open(f"{d}/DONE", "w").close()
    b = bad_lines(d) if not os.path.exists(f"{d}/R2") else []   # R2: second pass already merged (resumed run)
    if b:
        voice(c, K2, d + "_r", ",".join(b), log=log)
        print(c, "retried", b, "replaced", merge(d), flush=True)
    open(f"{d}/R2", "w").close()
    b = hard_lines(d)
    if b:                                                  # third pass: up to 10 more takes on what still fails
        voice(c, K3, d + "_r3", ",".join(b), log=log)
        print(c, "third pass", b, "replaced", merge(d, d + "_r3"), "still", hard_lines(d), flush=True)
    open(f"{d}/FIXED", "w").close()
    print(c, "FIXED", flush=True)
