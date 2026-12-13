"""tiny Modal probe: proves the account token works and a big CPU container starts (GPU needs a card on file)"""
import modal
app = modal.App("fs-probe")
img = modal.Image.debian_slim().pip_install("torch==2.5.1", extra_index_url="https://download.pytorch.org/whl/cpu")

@app.function(cpu=8.0, memory=16384, image=img, timeout=300)
def cpu_probe():
    import os, torch, time
    t = time.time(); a = torch.randn(2048, 2048)
    for _ in range(20): a = a @ a; a = a / a.norm()
    return {"cpus": os.cpu_count(), "torch_threads": torch.get_num_threads(), "matmul_s": round(time.time() - t, 2)}

@app.local_entrypoint()
def main():
    print("CPU PROBE RESULT", cpu_probe.remote())
