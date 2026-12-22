"""Work through colab_queue.txt without gaps: python colab_queue.py WORKER render|voice OUT

One job per line: WORKER render CODE SCENE A B [STEP]   or   WORKER voice JOB.json TAKES
New lines are picked up from GitHub between jobs; finished pictures and takes are skipped, so a new session carries on."""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
who, kind, out = sys.argv[1:4]
done, told = set(), False
while True:
    subprocess.run(["git", "-C", HERE, "pull", "-q"])
    jobs = [l.strip() for l in open(HERE + "/colab_queue.txt") if l.split()[:2] == [who, kind]]
    todo = [j for j in jobs if j not in done]
    if not todo:
        if not told:
            print("[r] queue empty, waiting for new", kind, "jobs", flush=True)
            told = True
        time.sleep(60)
        continue
    told, a = False, todo[0].split()[2:]
    print("[r] start", todo[0], flush=True)
    if kind == "render":
        subprocess.run([sys.executable, "colab_render.py", *a[:4], out, *a[4:5]], cwd=HERE)
    else:
        subprocess.run([sys.executable, "colab_voice.py", a[0], out + "/voice", a[1]], cwd=HERE)
    done.add(todo[0])
