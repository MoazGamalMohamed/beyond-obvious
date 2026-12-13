"""tiny Modal probe: proves the account token works and a GPU starts"""
import modal
app = modal.App("fs-probe")
img = modal.Image.debian_slim().pip_install("torch==2.5.1")

@app.function(gpu="T4", image=img, timeout=300)
def probe():
    import torch, subprocess
    print(subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True).stdout)
    return {"cuda": torch.cuda.is_available(), "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None}

@app.function(cpu=8.0, memory=16384, image=img, timeout=300)
def cpu_probe():
    import os, torch
    return {"cpus": os.cpu_count(), "torch_threads": torch.get_num_threads()}

@app.local_entrypoint()
def main():
    print("CPU PROBE RESULT", cpu_probe.remote())
    try:
        print("PROBE RESULT", probe.remote())
    except Exception as e:
        print("GPU PROBE FAILED:", e)
