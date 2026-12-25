"""Draw parts of the films on Kaggle's free processors (no graphics card needed, up to 5 sessions at once, 12 h each).

    python kaggle_cpu.py            on GitHub, by .github/workflows/fisabil_film3d_kaggle.yml; reads jobs/kaggle.json:
      {"act": "push", "sha": "<commit>", "sessions": {"fs-draw-1": [["G13", "f213_family.py", 360, 680, 16], ...]}}
      {"act": "status", "sessions": ["fs-draw-1", ...]}
      {"act": "fetch",  "sessions": ["fs-draw-1", ...]}    finished sessions only, into ./kg/<name>/

A session may also be {"voice": [["F13", 0, 2, null], ["F12", 2, 6, [1, 3, 7]], ...]} = film, first take, number of takes, lines (null = all):
it records on the two T4 cards (from Dec 26, 30 hours a week, one such session at a time) and leaves one v-<FILM>.zip of FLAC files a film.

A session works through its list in parts of 60 frames; every finished part is one m-<CODE>-<first frame>.zip, the same
content as a part of the GitHub run (every second frame drawn, the ones between made by tween.py)."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

KERNEL = r'''
import glob, os, subprocess, time, zipfile
T0, WORK, SHA = time.time(), __WORK__, "__SHA__"
BLENDER = "https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz"
SNOW = "https://studio.blender.org/download-source/files/ca/cab3fc59bce48d1b8090109016ac16f0/cab3fc59bce48d1b8090109016ac16f0.zip"
RIFE = "https://huggingface.co/yuvraj108c/rife-onnx/resolve/main/rife49_ensemble_True_scale_1_sim.onnx"
sh = lambda c: subprocess.run(["bash", "-c", "set -eo pipefail\n" + c], check=True)
W = "/tmp/w"
sh(f"""
nproc; free -g | head -2
mkdir -p {W} /opt/blender && cd {W}
git init -q bo && cd bo && git remote add origin https://github.com/MoazGamalMohamed/beyond-obvious.git
git sparse-checkout set fisabil/film3d && git fetch -q --depth 1 --filter=blob:none origin {SHA} && git checkout -q FETCH_HEAD
curl -sSfL --retry 5 --retry-delay 20 {BLENDER} -o {W}/b.tar.xz && tar -xJf {W}/b.tar.xz -C /opt/blender --strip-components=1
curl -sSfL --retry 5 --retry-delay 20 {SNOW} -o {W}/snow.zip
echo "c2d535baa485134bb5a3f6fe9e281645b60f7f5f7a41a1300de5296ae5cd1ca8  {W}/snow.zip" | sha256sum -c
mkdir -p {W}/snow && unzip -qo {W}/snow.zip -d {W}/snow
curl -sSfL --retry 5 --retry-delay 20 {RIFE} -o {W}/rife.onnx
echo "76e4cef9ab42fa7dd4e8f6e4aba47462051e3faa969e4bca6479784fbab0ac6f  {W}/rife.onnx" | sha256sum -c
(apt-get update -qq; apt-get install -y -qq libegl1 libgl1 libxi6 libxkbcommon0 libsm6 libxrender1 libxxf86vm1 libxfixes3) > /dev/null 2>&1 || true
pip install -q onnxruntime 2>&1 | tail -1
""")
print("ready", int(time.time() - T0), "s", flush=True)
F, slow = W + "/bo/fisabil/film3d", 0
BL = "/opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py --"
for code, scene, a0, b0, spp in WORK:
    for a in range(a0, b0, 60):
        b, t = min(a + 60, b0), time.time()
        if t - T0 + 1.15 * slow > 11.3 * 3600:
            print("time is up before", code, a, flush=True)
            break
        out = f"{W}/out/{code}-{a}"
        r = subprocess.run(["bash", "-c", f"""cd {F}; export SNOW_BLEND={W}/snow/snow_v03.blend; set -o pipefail
{BL} {scene} jobs/{code}/timeline.json {out} --frames {a}:{b} --res 1920x1080 --spp {spp} --step 2 --resume 1 | grep -E 'Error|File|Traceback'
python3 tween.py {out} {W}/rife.onnx > /dev/null 2>&1
BAD=$(python3 smear.py {out} 5); echo "smeared: $BAD"; [ -z "$BAD" ] && exit 0
AT=$(python3 -c "print(','.join(str((int(f)+.5)/24) for f in '$BAD'.split(',')))")
{BL} {scene} jobs/{code}/timeline.json {out}-r --at $AT --res 1920x1080 --spp {spp} | grep -E 'Error|Traceback'
for f in {out}-r/c_*.png; do tail -c 8 "$f" | grep -q IEND && cp "$f" {out}/; done"""])
        with zipfile.ZipFile(f"/kaggle/working/m-{code}-{a}.zip", "w") as z:
            for p in sorted(glob.glob(out + "/*")):
                z.write(p, os.path.basename(p))
        slow = max(slow, time.time() - t)
        print(code, a, b, len(glob.glob(out + "/c_*.png")), "pictures", int(time.time() - t), "s", flush=True)
'''

VOICE = r'''
import glob, json, os, subprocess, sys, time, zipfile
T0, WORK, SHA = time.time(), json.loads(r"""__WORK__"""), "__SHA__"
W = "/tmp/w"
subprocess.run(["bash", "-c", f"set -e; nvidia-smi -L; mkdir -p {W}; cd {W}; git init -q bo; cd bo; git remote add origin https://github.com/MoazGamalMohamed/beyond-obvious.git; "
                f"git sparse-checkout set fisabil/film3d; git fetch -q --depth 1 --filter=blob:none origin {SHA}; git checkout -q FETCH_HEAD; pip install -q voxcpm 2>&1 | tail -1"], check=True)
F = W + "/bo/fisabil/film3d"
CARDS = max(1, subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True).stdout.count("GPU "))
for film, first, takes, only in WORK:
    if time.time() - T0 > 10.2 * 3600:
        print("time is up before", film, flush=True)
        break
    J = json.load(open(f"{F}/jobs/{film}/voice_job.json", encoding="utf-8"))
    L = [q for q in J["lines"] if only is None or q[0] - (0 if q[0] < 1000 else 1001) in only]
    P, out = [], f"{W}/v/{film}"
    for c in range(CARDS):
        p = f"{W}/{film}_{c}.json"
        json.dump({"lines": L[c::CARDS], "first": first}, open(p, "w"))
        P.append(subprocess.Popen([sys.executable, F + "/colab_voice.py", p, out, str(takes)], env={**os.environ, "CUDA_VISIBLE_DEVICES": str(c), "HF_HUB_DISABLE_PROGRESS_BARS": "1"}))
    print(film, len(L), "lines", [p.wait() for p in P], int(time.time() - T0), "s", flush=True)
    import soundfile as sf
    with zipfile.ZipFile(f"/kaggle/working/v-{film}.zip", "w") as z:
        for p in sorted(glob.glob(out + "/*.wav")):
            x, r = sf.read(p)
            sf.write(p[:-3] + "flac", x, r)
            z.write(p[:-3] + "flac", os.path.basename(p)[:-3] + "flac")
'''


def run(*c):
    r = subprocess.run(c, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    return out.replace(os.environ.get("KAGGLE_USERNAME") or "\0", "***")


def auth():
    d = os.path.expanduser("~/.kaggle")
    os.makedirs(d, exist_ok=True)
    token, key = os.environ.get("KAGGLE_API_TOKEN", "").strip(), os.environ.get("KAGGLE_KEY", "").strip()
    user = os.environ["KAGGLE_USERNAME"].strip()
    p = os.path.join(d, "access_token" if token else "kaggle.json")
    with open(p, "w") as h:
        h.write(token or json.dumps({"username": user, "key": key}))
    os.chmod(p, 0o600)
    return user


def main():
    J, user = json.load(open(os.path.join(HERE, "jobs", "kaggle.json"))), auth()
    for name in J["sessions"]:
        kid = f"{user}/{name}"
        if J["act"] == "push":
            d = f"/tmp/k/{name}"
            os.makedirs(d, exist_ok=True)
            work = J["sessions"][name]
            gpu = isinstance(work, dict)
            open(d + "/draw.py", "w").write((VOICE if gpu else KERNEL).replace("__WORK__", json.dumps(work["voice"] if gpu else work)).replace("__SHA__", J["sha"]))
            json.dump(dict(id=kid, title=name, code_file="draw.py", language="python", kernel_type="script", is_private=True, enable_gpu=gpu, enable_internet=True, **({"machine_shape": "NvidiaTeslaT4"} if gpu else {}),
                           dataset_sources=[], kernel_sources=[], competition_sources=[]), open(d + "/kernel-metadata.json", "w"))
            print(name, run("kaggle", "kernels", "push", "-p", d)[-300:], flush=True)
            continue
        st = run("kaggle", "kernels", "status", kid)
        print(name, st[-200:], flush=True)
        if J["act"] == "fetch" and ("complete" in st.lower() or "error" in st.lower()):
            os.makedirs(f"kg/{name}", exist_ok=True)
            run("kaggle", "kernels", "output", kid, "-p", f"kg/{name}")
            print(name, sorted(os.listdir(f"kg/{name}")), flush=True)


if __name__ == "__main__":
    sys.exit(main())
