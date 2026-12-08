"""Contact sheet of a video: thumbnails every STEP seconds with timestamps.
usage: python3 vsheet.py <video.mp4> <step_s> <out.jpg> [cols]"""
import sys, subprocess, os, tempfile, concurrent.futures as cf
from PIL import Image, ImageDraw
v, step, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 10
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]))
ts = [i * step for i in range(int(dur // step))]
tmp = tempfile.mkdtemp()
def grab(t):
    p = os.path.join(tmp, f"{t:08.1f}.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", "-vf", "scale=192:-2", p])
    return t, p
with cf.ThreadPoolExecutor(6) as ex:
    res = list(ex.map(grab, ts))
ims = [(t, Image.open(p)) for t, p in res if os.path.exists(p)]
w, h = ims[0][1].size
rows = (len(ims) + cols - 1) // cols
sh = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), "black")
d = ImageDraw.Draw(sh)
for i, (t, im) in enumerate(ims):
    x, y = (i % cols) * (w + 4), (i // cols) * (h + 4)
    sh.paste(im, (x, y)); d.text((x + 3, y + 2), f"{int(t)}", fill=(255, 255, 0))
sh.save(out, quality=80); print(out, len(ims), sh.size)
