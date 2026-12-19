"""One command from narration timeline to finished short.

python render_ep.py EPISODE.json WORKDIR OUT.mp4 [--chunk 300] [--res 1080x1920] [--blender /opt/blender/blender]
                    [--frames A:B]   (render only part of the film, for checks)

EPISODE.json names the scene file (scenes), the music and the voice; WORKDIR must already hold the narration from
vo.py (vo.wav + timeline.json). Frames are rendered and graded in chunks and the PNGs are deleted as soon as each
chunk is encoded, so the disk never holds more than one chunk.
"""
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def run(cmd):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def main():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import fs_rules
    fs_rules.assert_binding()   # FS_RULES.md is binding on every FS path
    a = sys.argv[1:]
    ep_json, work, out = a[:3]
    opt = {a[i]: a[i + 1] for i in range(3, len(a) - 1) if a[i].startswith("--") and a[i] != "--segs-only"}
    E = json.load(open(ep_json, encoding="utf-8"))
    scenes = os.path.join(HERE, E["scenes"])
    music = os.path.join(HERE, "..", "music", E["music"])
    tl = os.path.join(work, "timeline.json")
    blender = opt.get("--blender", "/opt/blender/blender")
    res = opt.get("--res", "1080x1920")
    chunk = int(opt.get("--chunk", 300))
    fps = 30
    dur = json.load(open(tl))["dur"] + 0.6
    n = int(math.ceil(dur * fps))
    f0, f1 = (int(x) for x in opt.get("--frames", f"0:{n}").split(":"))
    frames = os.path.join(work, "frames")
    os.makedirs(frames, exist_ok=True)
    segs = []
    t_start = time.time()
    for a0 in range(f0, f1, chunk):
        b0 = min(a0 + chunk, f1)
        seg = os.path.join(work, "seg_%05d.mp4" % a0)
        if not os.path.exists(seg):
            run([blender, "-b", "-noaudio", "-P", os.path.join(HERE, "render3d.py"), "--", scenes, tl, frames,
                 "--frames", f"{a0}:{b0}", "--res", res])
            run([sys.executable, os.path.join(HERE, "post.py"), scenes, tl, frames, seg + ".tmp.mp4",
                 "--frames", f"{a0}:{b0}", "--jobs", "4"])
            os.replace(seg + ".tmp.mp4", seg)
            for x in os.listdir(frames):
                if x[:2] in ("c_", "d_") and a0 <= int(x[2:7]) < b0:
                    os.remove(os.path.join(frames, x))
        segs.append(seg)
        el = time.time() - t_start
        print(f"[ep] frames {b0}/{f1}  {el / 60:.1f} min", flush=True)
    if "--segs-only" in a:                      # a GitHub shard: the final job joins the segments and mixes
        return
    lst = os.path.join(work, "segs.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    video = os.path.join(work, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
    mixwav = os.path.join(work, "mix.wav")
    run([sys.executable, os.path.join(HERE, "mix.py"), scenes, tl, os.path.join(work, "vo.wav"), music,
         os.path.join(frames, "shots.json"), mixwav, "--music-start", str(E.get("music_start", 0))])
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-ss", "%.3f" % (f0 / fps), "-i", mixwav, "-map", "0:v",
         "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    print("[ep] done", out, f"{(time.time() - t_start) / 60:.1f} min")


if __name__ == "__main__":
    main()
