"""Record a film's lines with VoxCPM2 on a Colab / Kaggle graphics card. In a notebook cell:

    !python bo/fisabil/film3d/colab_voice.py bo/fisabil/film3d/jobs/M001K/voice_job.json /content/drive/MyDrive/fs_film_frames/voice 4

job = {"lines": [[number, "Z"|"B", vowelled text, delivery note], ...]}. Writes OUT/<number>_<take>.wav; finished takes are
skipped, so a stopped session resumes. Takes go line by line per round, so every line has one take early on."""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
job, out, takes = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(out, exist_ok=True)
try:
    from voxcpm import VoxCPM
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "voxcpm"], check=True)
    from voxcpm import VoxCPM
import soundfile as sf

REF = {"Z": HERE + "/voice/narrator_ref.wav", "B": HERE + "/voice/burghi_ref.wav"}
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
J = json.load(open(job, encoding="utf-8"))
L, k0 = J["lines"], J.get("first", 0)                   # "first": number of the first take (new wording = new numbers)
for k in range(k0, k0 + takes):
    for i, who, text, note in L:
        p = f"{out}/{i:03d}_{k}.wav"
        if os.path.exists(p):
            continue
        t = time.time()
        w = m.generate(text=f"({note}){text}", reference_wav_path=REF[who], cfg_value=2.0, inference_timesteps=10, normalize=False, max_len=300)
        sf.write(p + ".part", w, m.tts_model.sample_rate, format="WAV")
        os.replace(p + ".part", p)
        print(f"[v] take {k} line {i} {len(w) / m.tts_model.sample_rate:.1f}s in {time.time() - t:.1f}s", flush=True)
