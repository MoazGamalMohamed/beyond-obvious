# -*- coding: utf-8 -*-
"""Run every swap in swap_jobs.json with fs_swap.py (surgical: re-voice donors, splice only the named word(s)).
Writes swap_results.txt. Used by .github/workflows/fisabil_swap.yml on a runner that has the merged voices."""
import json, os, subprocess, sys

jobs = json.load(open("swap_jobs.json", encoding="utf-8"))["jobs"]
res = []
for j in jobs:
    cmd = [sys.executable, "-I", "fs_swap.py", j["base"], j["code"], str(j["line"]), j["words"], str(j.get("k", 6))]
    print("=== SWAP", j["code"], "L" + str(j["line"]), "[" + j["words"] + "] ===", flush=True)
    rc = subprocess.run(cmd).returncode
    res.append(f'{j["code"]} L{j["line"]} [{j["words"]}] ' + ("OK" if rc == 0 else f"FAIL rc={rc}"))
    print(res[-1], flush=True)

open("swap_results.txt", "w", encoding="utf-8").write("\n".join(res) + "\n")
print("\n".join(res))
