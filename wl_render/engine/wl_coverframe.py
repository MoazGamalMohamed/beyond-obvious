"""Put the episode's designed cover on the first frames of its video.

TikTok (via Buffer) can only use a frame of the video as the cover, and its
profile grid shows a 3:4 centre crop. Covers are laid out to be 3:4-safe, so
showing the cover for the first COVER_FRAMES frames (about 0.13 s, inside the
opening punch-in) lets every platform pick a designed cover at COVER_MS.

    python wl_coverframe.py video.mp4 cover.jpg     # in place; original kept in raw/
"""
import os, sys, shutil, subprocess

COVER_FRAMES = 4                    # at 30 fps
COVER_MS = 60                       # timestamp to use as the cover (inside frame 1)


def apply(mp4, cover, fresh=False):
    """fresh=True: mp4 is a new render, so it replaces the kept original in raw/."""
    raw_dir = os.path.join(os.path.dirname(mp4), "raw")
    os.makedirs(raw_dir, exist_ok=True)
    raw = os.path.join(raw_dir, os.path.basename(mp4))
    if fresh or not os.path.exists(raw):
        shutil.copy2(mp4, raw)       # keep the untouched render; always rebuild from it
    tmp = mp4 + ".cf.mp4"
    end = COVER_FRAMES / 30.0 - 0.001
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-loop", "1", "-i", cover,
                    "-filter_complex", "[1:v]scale=1080:1920,format=yuv420p[c];"
                    "[0:v][c]overlay=0:0:enable='lt(t,%.3f)':shortest=1[v]" % end,
                    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "slow", "-tune", "animation",
                    "-crf", os.environ.get("WL_CRF_CF", "18"), "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)
    return mp4


if __name__ == "__main__":
    apply(sys.argv[1], sys.argv[2])
    print("OK  cover frames ->", sys.argv[1])
