"""ring.py WHISPER_FILM.mp4 OUT.mp4 [seconds] : the calm black hole of the end card, 3.6 times slower than in our film about gravitational waves.
Every new picture is a weighted mean of the film's pictures around its moment (a bell 0.9 picture wide), so nothing flickers and no blocks appear, as they do when a program guesses the motion."""
import subprocess, sys
import numpy as np
F, OUT = sys.argv[1:3]; D = float(sys.argv[3]) if len(sys.argv) > 3 else 9.8
T0, SP, FPS, X, Y, Z = 13.9, .28, 30, .253, .127, .747; W, H, SG = 1920, 1080, .9
p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(T0), "-i", F, "-vf", f"fps={FPS},crop=iw*{Z}:ih*{Z}:iw*{X}:ih*{Y},scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
B = {}; n = 0
for k in range(int(D * FPS)):
    c = 3 + k * SP; a, b = int(np.floor(c - 2.4)), int(np.ceil(c + 2.4))
    while n <= b: B[n] = np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).astype(np.float32); n += 1
    for i in [i for i in B if i < a]: del B[i]
    w = {i: np.exp(-((i - c) / SG) ** 2 / 2) for i in range(max(0, a), b + 1)}; s = sum(w.values())
    e.stdin.write(np.clip(sum(B[i] * np.float32(v / s) for i, v in w.items()) + .5, 0, 255).astype(np.uint8).tobytes())
e.stdin.close(); e.wait(); p.kill()
