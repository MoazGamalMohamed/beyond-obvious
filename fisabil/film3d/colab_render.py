"""Render one job on a Colab / Kaggle graphics card. In a notebook cell:

    !git clone -q --depth 1 -b claude/project-thread-t2ase5 https://github.com/MoazGamalMohamed/beyond-obvious.git bo
    !python bo/fisabil/film3d/colab_render.py M001K m001_knock.py 0 1335 /content/drive/MyDrive/fs_film_frames

Renders every second frame plus all of the fast shots (scene file: FULL); tween.py makes the frames between.
Frames (c_*.png + k_*.json) land in OUT/<code>/; frames that already exist are skipped, so a stopped session resumes."""
import hashlib
import os
import subprocess
import sys

BLENDER = "https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz"
SNOW = "https://studio.blender.org/download-source/files/ca/cab3fc59bce48d1b8090109016ac16f0/cab3fc59bce48d1b8090109016ac16f0.zip"
SNOW_SHA = "c2d535baa485134bb5a3f6fe9e281645b60f7f5f7a41a1300de5296ae5cd1ca8"
HERE = os.path.dirname(os.path.abspath(__file__))


def sh(*a, **k):
    subprocess.run(a, check=True, **k)


def main():
    code, scene, a, b, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    step = sys.argv[6] if len(sys.argv) > 6 else "2"
    if not os.path.exists("/opt/blender/blender"):
        os.makedirs("/opt/blender", exist_ok=True)
        sh("curl", "-sSfL", "--retry", "5", BLENDER, "-o", "/tmp/blender.tar.xz")
        sh("tar", "-xJf", "/tmp/blender.tar.xz", "-C", "/opt/blender", "--strip-components=1")
        sh("apt-get", "install", "-y", "-qq", "libegl1", "libxi6", "libxkbcommon0", "libsm6", "libxrender1", "libxxf86vm1", "libxfixes3", stdout=subprocess.DEVNULL)
    snow = os.path.expanduser("~/snow")
    if not os.path.exists(snow + "/snow_v03.blend"):
        sh("curl", "-sSfL", "--retry", "5", SNOW, "-o", "/tmp/snow.zip")
        assert hashlib.sha256(open("/tmp/snow.zip", "rb").read()).hexdigest() == SNOW_SHA, "presenter file changed"
        os.makedirs(snow, exist_ok=True)
        sh("unzip", "-qo", "/tmp/snow.zip", "-d", snow)
    dst = os.path.join(out, code)
    os.makedirs(dst, exist_ok=True)
    env = dict(os.environ, SNOW_BLEND=snow + "/snow_v03.blend", FS_DEVICE="GPU")
    r = 1
    for _ in range(6):                              # finished pictures are skipped, so a crash only costs the picture in work
        r = subprocess.run(["/opt/blender/blender", "-b", "--disable-autoexec", "-noaudio", "--python-exit-code", "1", "-P", HERE + "/render.py", "--", HERE + "/" + scene,
                            f"{HERE}/jobs/{code}/timeline.json", dst, "--frames", f"{a}:{b}", "--res", "1920x1080", "--spp", "24", "--step", step, "--resume", "1"], env=env, cwd=HERE).returncode
        if r == 0:
            break
    print("[r] finished", code, a, b, "code", r, flush=True)


if __name__ == "__main__":
    main()
