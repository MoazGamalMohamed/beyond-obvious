# -*- coding: utf-8 -*-
"""Run the swaps in swap_jobs.json with fs_swap.py (surgical: re-voice donors, splice only the named word(s)).
Sharding (Dec 17, "minutes not hours"): jobs are grouped by (base take, line). A swap only rewrites its own
L<line>.wav/.json, so groups never touch the same files and parallel commits rebase cleanly; several words on one
line stay in one group and run in order. Groups are dealt round-robin to SWAP_SHARDS runners.
  python -I fs_swap_jobs.py            run this shard's jobs (SWAP_SHARD / SWAP_SHARDS env, default 0 / 1)
  python -I fs_swap_jobs.py --bases    print this shard's base dirs
  python -I fs_swap_jobs.py --plan     print the shard list as JSON (for the workflow matrix)
  python -I fs_swap_jobs.py --parallel print how many shards may run at once ("parallel" in swap_jobs.json, default 10)
Writes swap_results.txt. Used by .github/workflows/fisabil_swap.yml on a runner that has the merged voices."""
import json, os, subprocess, sys

cfg = json.load(open("swap_jobs.json", encoding="utf-8"))
jobs = cfg["jobs"]
groups = list(dict.fromkeys((j["base"], int(j["line"])) for j in jobs))   # job order = priority (matrix starts in order)
n = max(1, min(len(groups), int(cfg.get("shards", 12))))
if "--plan" in sys.argv:
    print(json.dumps(list(range(n)))); sys.exit(0)
if "--parallel" in sys.argv:             # how many shards may run at once: a small film run can go beside a Shorts run
    print(max(1, min(20, int(cfg.get("parallel", 10))))); sys.exit(0)
if sys.argv[1:] and sys.argv[1] != "--bases":   # Jan 2: "--help" once started a real run
    sys.exit("unknown option, nothing run (flags: --plan --parallel --bases)")
shard, nsh = int(os.environ.get("SWAP_SHARD", "0")), int(os.environ.get("SWAP_SHARDS", "1"))
mine = set(groups[shard::nsh])
if "--bases" in sys.argv:
    dirs = {b for b, _ in mine} | {os.path.dirname(j["donor"]) for j in jobs
                                    if j.get("donor") and (j["base"], int(j["line"])) in mine}
    print(" ".join(sorted(dirs))); sys.exit(0)

def commit(j, line):
    """SWAP_COMMIT=1 (GitHub): push each fixed line as soon as it is done, so progress is visible and nothing is lost
    if a later swap hangs. Logs go to swap_logs/<run>_<shard>.txt."""
    if os.environ.get("SWAP_COMMIT") != "1":
        return
    log = f'swap_logs/{os.environ.get("GITHUB_RUN_ID", "local")}_{shard}.txt'
    os.makedirs("swap_logs", exist_ok=True); open(log, "a", encoding="utf-8").write(line + "\n")
    msg = line.replace('"', "'").replace("`", "'").replace("$", "S").replace("\\", "/")
    sh = (f'git add --sparse "{j["base"]}" "{log}" && git commit -qm "FS swap: {msg}" && '
          'for i in 1 2 3 4 5 6 7 8; do git pull -q --rebase -X theirs --autostash origin "$GITHUB_REF_NAME" && '
          'git push -q origin "HEAD:$GITHUB_REF_NAME" && break; git rebase --abort 2>/dev/null; sleep $((i*5+RANDOM%7)); done')
    subprocess.run(["bash", "-c", sh])


def ensure(d):
    """bases outside the sparse checkout (gpu_takes_d16/<CODE>) vanish from the working tree whenever a commit()
    rebases (git re-applies the sparse patterns): bring the committed version back before the next swap uses it"""
    if d and not os.path.exists(os.path.join(d, "L00.json")):
        subprocess.run(["bash", "-c", f'mkdir -p "{d}" && git archive HEAD "{d}" | tar -x'], check=False)


res, seen = [], set()
for j in jobs:
    key = (j["base"], int(j["line"]))
    if key not in mine:
        continue
    ensure(j["base"]); ensure(os.path.dirname(j.get("donor", "")))
    if j.get("reuse"):                     # whole line = an approved take of the identical sentence (fisabil/reuse/<md5>)
        import shutil
        for ext in ("wav", "json"):
            shutil.copy(f'{j["reuse"]}.{ext}', os.path.join(j["base"], f'L{int(j["line"]):02d}.{ext}'))
        res.append(f'{j["code"]} L{j["line"]} [whole line] OK (approved take {os.path.basename(j["reuse"])})')
        print(res[-1], flush=True); commit(j, res[-1]); continue
    cmd = [sys.executable, "-I", "fs_swap.py", j["base"], j["code"], str(j["line"]), j["words"], str(j.get("k", 6))]
    print("=== SWAP", j["code"], "L" + str(j["line"]), "[" + j["words"] + "] ===", flush=True)
    env = dict(os.environ, FS_SWAP_REUSE="1" if key in seen else "0", FS_SWAP_LINE_WORDS=",".join(
        w for x in jobs if (x["base"], int(x["line"])) == key and not x.get("donor") for w in x["words"].split(",")))
    seen.add(key)
    if j.get("ref"):                      # {"wav": repo-relative path, "text": spoken text, "who": "P"|"E"}
        env["FS_REF_WAV"] = os.path.abspath(j["ref"]["wav"]); env["FS_REF_TEXT"] = j["ref"]["text"]
        env["FS_REF_WHO"] = j["ref"].get("who", "P")
    if j.get("keep_top"):
        env["FS_KEEP_TOP"] = str(j["keep_top"])
    if j.get("f0"):
        env["FS_F0_TARGET"] = str(j["f0"])
    if j.get("min_clean"):
        env["FS_SWAP_MIN_CLEAN"] = str(j["min_clean"])
    if j.get("speed"):
        # moaz Dec 17 17:45Z ("why some parts are slow and others are fast? keep it natural"): a 0.9-speed donor
        # spliced into a 1.0-speed take made half of T003 L8 slow. Donors are ALWAYS voiced at the take's own speed;
        # words that run together are separated by the spelling (ctx_spell) and the SEP_PAIR gate, never by tempo.
        print(f'note: job key "speed" ({j["speed"]}) ignored: donors keep the take\'s speed', flush=True)
    env.pop("FS_SPEED", None)
    if j.get("strict_pace"):               # the run must END UP within fs_pace.TOL of the episode (fixing a pace fault)
        env["FS_SWAP_PACE_STRICT"] = "1"
    if j.get("pace_tol"):                  # Dec 20 (A16 L2 «…؟!» is 0.45 off the episode pace in the aired take too):
        env["FS_PACE_TOL"] = str(j["pace_tol"])   # allow a whole-line take as far off pace as the take it replaces
    if j.get("tries"):                     # clean donors to try in turn before giving up
        env["FS_SWAP_TRIES"] = str(j["tries"])
    if j.get("donor"):                     # a finished take (any line) with the same word clean, e.g. ".../L01"
        env["FS_SWAP_DONOR"] = j["donor"]
    # Dec 18: "words_check": false only for a splice whose listener result was read by hand and is right (T004 L9:
    # heard «… r < s < y m l» = «رقصوا أيام لحد», refused because the donor line's own split put an n in «أيام»).
    # The signal checks (join, pause, pace, slivers) still run; the line is flagged for moaz's ear in the review reel.
    env["FS_SWAP_WORDS_CHECK"] = "0" if j.get("words_check") is False else "1"
    pr = subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    rc = pr.returncode; sys.stdout.write(pr.stdout); sys.stdout.flush()
    why = ""
    if rc != 0:      # Jan 1: say WHY (best take's flags / the error), so the next step (reword, LEX) needs no re-run
        import re as _re
        tk = [(int(m.group(1)), m.group(2)) for m in _re.finditer(r"take \d+: score=(\d+) (.*)", pr.stdout)]
        if tk:
            why = " | best: " + min(tk)[1].replace("pauses=[] ", "").replace("same=[] ", "").replace("heavy=[] ", "")[:300]
        else:
            why = " | " + " ".join(pr.stdout.strip().splitlines()[-1:])[:300]
        m_ = _re.search(r"BEST-OF-CLEAN: (.*)", pr.stdout)      # every word passed, but the package test or the pace refused it
        if m_:
            why = " | words clean, refused for: " + m_.group(1)[:260]
    res.append(f'{j["code"]} L{j["line"]} [{j["words"]}] ' + ("OK" if rc == 0 else "NO CLEAN DONOR (take kept)" if rc == 3 else f"FAIL rc={rc}") + why)
    print(res[-1], flush=True)
    commit(j, res[-1])

open("swap_results.txt", "w", encoding="utf-8").write("\n".join(res) + "\n")
print("\n".join(res))
