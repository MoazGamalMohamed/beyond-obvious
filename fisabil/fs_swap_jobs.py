# -*- coding: utf-8 -*-
"""Run the swaps in swap_jobs.json with fs_swap.py (surgical: re-voice donors, splice only the named word(s)).
Sharding (Dec 17, "minutes not hours"): jobs are grouped by (base take, line). A swap only rewrites its own
L<line>.wav/.json, so groups never touch the same files and parallel commits rebase cleanly; several words on one
line stay in one group and run in order. Groups are dealt round-robin to SWAP_SHARDS runners.
  python -I fs_swap_jobs.py            run this shard's jobs (SWAP_SHARD / SWAP_SHARDS env, default 0 / 1)
  python -I fs_swap_jobs.py --bases    print this shard's base dirs
  python -I fs_swap_jobs.py --plan     print the shard list as JSON (for the workflow matrix)
Writes swap_results.txt. Used by .github/workflows/fisabil_swap.yml on a runner that has the merged voices."""
import json, os, subprocess, sys

cfg = json.load(open("swap_jobs.json", encoding="utf-8"))
jobs = cfg["jobs"]
groups = sorted({(j["base"], int(j["line"])) for j in jobs})
n = max(1, min(len(groups), int(cfg.get("shards", 12))))
if "--plan" in sys.argv:
    print(json.dumps(list(range(n)))); sys.exit(0)
shard, nsh = int(os.environ.get("SWAP_SHARD", "0")), int(os.environ.get("SWAP_SHARDS", "1"))
mine = set(groups[shard::nsh])
if "--bases" in sys.argv:
    print(" ".join(sorted({b for b, _ in mine}))); sys.exit(0)

res = []
for j in jobs:
    if (j["base"], int(j["line"])) not in mine:
        continue
    cmd = [sys.executable, "-I", "fs_swap.py", j["base"], j["code"], str(j["line"]), j["words"], str(j.get("k", 6))]
    print("=== SWAP", j["code"], "L" + str(j["line"]), "[" + j["words"] + "] ===", flush=True)
    rc = subprocess.run(cmd).returncode
    res.append(f'{j["code"]} L{j["line"]} [{j["words"]}] ' + ("OK" if rc == 0 else f"FAIL rc={rc}"))
    print(res[-1], flush=True)

open("swap_results.txt", "w", encoding="utf-8").write("\n".join(res) + "\n")
print("\n".join(res))
