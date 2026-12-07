"""Fi Sabil Al-Ilm: keep only the next few days of reels on GitHub Pages (docs/).

Instagram fetches each reel from VIDEO_BASE_URL/<video_file> (GitHub Pages = docs/), and a
Pages site is limited to 1 GB, which the other brands already use most of. So the full Fi
Sabil batch lives in videos_fisabil/ (Facebook uploads from there), and only a rolling window
is served from docs/:
  * copy into docs/ every not-yet-posted item whose publishAt is within WINDOW_HOURS (or overdue);
  * replace a docs/ copy that differs from videos_fisabil/ (a short re-rendered after the pronunciation fixes);
  * remove from docs/ every Fi Sabil item that Instagram has already posted, and every short on the "held" list
    (it does not pass the pronunciation gate, fs_release.py).
Touches only files named in schedule_fisabil.json. Run by instagram_fs.yml after each pass and by fs_release.py.
"""
import datetime
import filecmp
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WINDOW_HOURS = int(os.environ.get("FS_WINDOW_HOURS", "72"))


def main(now=None):
    sched = json.load(open(os.path.join(HERE, "schedule_fisabil.json"), encoding="utf-8"))
    sp = os.path.join(HERE, "state_fisabil_ig.json")
    posted = json.load(open(sp)).get("posted", {}) if os.path.exists(sp) else {}
    now = now or datetime.datetime.utcnow()
    horizon = now + datetime.timedelta(hours=WINDOW_HOURS)
    added, removed, missing = [], [], []
    for code in sched.get("held", []):
        dst = os.path.join(HERE, "docs", code + ".mp4")
        if os.path.exists(dst):
            os.remove(dst); removed.append(code + ".mp4")
    for it in sched.get("items", []):
        f = it["video_file"]
        src, dst = os.path.join(HERE, "videos_fisabil", f), os.path.join(HERE, "docs", f)
        if f in posted:
            if os.path.exists(dst):
                os.remove(dst); removed.append(f)
            continue
        when = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ")
        if when <= horizon:
            if not os.path.exists(src):
                missing.append(f); continue
            if os.path.exists(dst) and filecmp.cmp(src, dst, shallow=False):
                continue
            shutil.copyfile(src, dst); added.append(f)
    print("fs_docs_window: +%d %s  -%d %s" % (len(added), added, len(removed), removed))
    if missing:
        sys.exit("MISSING in videos_fisabil/: %s" % missing)


if __name__ == "__main__":
    main()
