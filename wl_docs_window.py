"""Keep What If Lab's footprint on GitHub Pages small (Pages sites max out at 1 GB).

Instagram and Buffer fetch each video from the Pages site (docs/) when it goes out,
so docs/ only needs What If Lab videos that air soon. This keeps docs/WL-*.mp4 to
the window [now - 1 day, now + WINDOW_DAYS] (copied from videos/), and removes the
rest. It never touches another brand's files.

    python wl_docs_window.py            # update docs/ in place
"""
import os, re, json, shutil, datetime

WINDOW_DAYS = int(os.environ.get("WL_DOCS_WINDOW_DAYS", "10"))
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS, VIDEOS = os.path.join(HERE, "docs"), os.path.join(HERE, "videos")
WL = re.compile(r"^WL-\d{3}_.+\.mp4$")


def main(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    sched = json.load(open(os.path.join(HERE, "schedule_whatiflab.json")))
    want = set()
    for it in sched["items"]:
        pub = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
        if now - datetime.timedelta(days=1) <= pub <= now + datetime.timedelta(days=WINDOW_DAYS):
            want.add(it["video_file"])
    added = removed = 0
    for f in sorted(want):
        src, dst = os.path.join(VIDEOS, f), os.path.join(DOCS, f)
        if os.path.exists(src) and (not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src)):
            shutil.copy2(src, dst); added += 1
    for f in sorted(os.listdir(DOCS)):
        if WL.match(f) and f not in want:
            os.remove(os.path.join(DOCS, f)); removed += 1
    print("WL docs window: %d in window, %d added, %d removed" % (len(want), added, removed))


if __name__ == "__main__":
    main()
