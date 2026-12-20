"""Kaggle kernel body for FS line 6 renders (GPU session = Blender Workbench on the GPU via EGL).
The workflow fisabil_hp_kaggle.yml prepends  CODES = [...]  and pushes it as a script kernel.
Output: /kaggle/working/FS-<CODE>.mp4 + render_log.txt (timings)."""
import os, subprocess, time

BR = "claude/project-thread-vkde5p"
REPO = "https://github.com/MoazGamalMohamed/beyond-obvious.git"
BLENDER = "https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz"
LOG = open("/kaggle/working/render_log.txt", "a")


def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def run(c):
    log("$", c[:200])
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    tail = (r.stdout[-1500:] + r.stderr[-1500:]).strip()
    if tail:
        log(tail)
    return r.returncode


t0 = time.time()
run("nvidia-smi -L || true")
run("apt-get -qq update >/dev/null 2>&1; apt-get install -y -qq ffmpeg libegl1 libgl1-mesa-dri libraqm0 libxi6 "
    "libxkbcommon0 libsm6 libxrender1 libxxf86vm1 libxfixes3 >/dev/null 2>&1")
run("mkdir -p /opt/blender && curl -sL %s | tar -xJ -C /opt/blender --strip-components=1" % BLENDER)
run("/opt/blender/blender -b --debug-gpu -noaudio --python-expr 'import gpu;print(\"GPU:\",gpu.platform.renderer_get())' "
    "2>&1 | grep -i 'GPU:\\|renderer' | head -5")
run("rm -rf /kaggle/temp/r && git clone -q --depth 1 --filter=blob:none --sparse -b %s %s /kaggle/temp/r && cd /kaggle/temp/r && "
    "git sparse-checkout set fisabil/howpuzzle fisabil/assets fisabil/music" % (BR, REPO))
run("pip install -q numpy pillow scipy")
log("setup done in %.0f s" % (time.time() - t0))
H = "/kaggle/temp/r/fisabil/howpuzzle"
for c in CODES:  # noqa: F821  (prepended by the workflow)
    t = time.time()
    W = "/kaggle/temp/w_" + c
    run("rm -rf %s && mkdir -p %s && cp %s/jobs/%s/timeline.json %s/jobs/%s/vo.wav %s/" % (W, W, H, c, H, c, W))
    rc = run("cd %s && python3 render_ep.py episodes/FS-%s.json %s /kaggle/working/FS-%s.mp4" % (H, c, W, c))
    run("rm -rf %s" % W)
    log("DONE", c, "rc", rc, "in %.0f s" % (time.time() - t))
log("ALL DONE in %.0f s" % (time.time() - t0))
