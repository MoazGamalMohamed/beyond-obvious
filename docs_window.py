"""Keep the GitHub Pages folder (docs/) under its 1 GB limit for Beyond Obvious,
Idiom Zoo and the What If Lab extras.

Instagram (and Threads for Beyond Obvious) fetch each reel from
VIDEO_BASE_URL/<video_file>, which is GitHub Pages = docs/. A Pages site may be at
most 1 GB, so docs/ only needs the reels that go out soon. The full batch stays in
each brand's videos folder (Facebook uploads and TikTok/Buffer read from there).

For every item in a brand's schedule:
  * not yet on Instagram and due within WINDOW_DAYS (or overdue): copy it into docs/;
  * already on Instagram and published more than KEEP_DAYS ago: remove it from docs/
    (KEEP_DAYS outlasts the Threads catch-up window);
  * due later than WINDOW_DAYS: remove it from docs/, but only when the same file is
    safely in the videos folder, so it can be copied back when its date comes near.
Only files named in that brand's schedule are touched. What If Lab's numbered
episodes (WL-123_...) are left to wl_docs_window.py and Fi Sabil to fs_docs_window.py.

    python docs_window.py            # update docs/ in place
    DRY_RUN=1 python docs_window.py  # only print what would change
"""
import datetime
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, "docs")
WINDOW_DAYS = float(os.environ.get("DOCS_WINDOW_DAYS", "6"))
KEEP_DAYS = float(os.environ.get("DOCS_KEEP_DAYS", "3"))
DRY = os.environ.get("DRY_RUN", "") == "1"

# brand, schedule, Instagram state, videos folder, which files this script may manage
BRANDS = [
    ("Beyond Obvious", "schedule.json", "state_ig.json", "videos", None),
    ("Idiom Zoo", "schedule_idiomzoo_meta.json", "state_idiomzoo_ig.json", "videos_idiomzoo", None),
    # only the What If Lab extras (WL-E01_...); numbered episodes belong to wl_docs_window.py
    ("What If Lab extras", "schedule_whatiflab.json", "state_ig_wl.json", "videos",
     re.compile(r"^WL-E\d+_.+\.mp4$")),
]


def load(path, default):
    try:
        return json.load(open(os.path.join(HERE, path), encoding="utf-8"))
    except FileNotFoundError:
        return default


def size(path):
    return os.path.getsize(path) if os.path.exists(path) else -1


def main(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    horizon = now + datetime.timedelta(days=WINDOW_DAYS)
    keep_from = now - datetime.timedelta(days=KEEP_DAYS)
    freed = added_bytes = 0
    for brand, sched_file, state_file, vdir, only in BRANDS:
        sched = load(sched_file, {"items": []})
        posted = load(state_file, {}).get("posted", {})
        added, removed, missing = [], [], []
        for it in sched.get("items", []):
            f = it.get("video_file")
            if not f or (only and not only.match(f)):
                continue
            if "ig" not in it.get("platforms", ["ig"]) and "threads" not in it.get("platforms", ["threads"]):
                continue  # never served from Pages
            src, dst = os.path.join(HERE, vdir, f), os.path.join(DOCS, f)
            when = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=datetime.timezone.utc)
            if f in posted:
                if when < keep_from and os.path.exists(dst):
                    freed += size(dst); removed.append(f)
                    if not DRY:
                        os.remove(dst)
                continue
            if when > horizon:
                # far ahead: serve it later; drop it now only if videos/ has the same file
                if os.path.exists(dst) and size(src) == size(dst):
                    freed += size(dst); removed.append(f)
                    if not DRY:
                        os.remove(dst)
                continue
            if size(dst) != size(src):
                if not os.path.exists(src):
                    if not os.path.exists(dst):
                        missing.append(f)
                    continue
                added_bytes += size(src); added.append(f)
                if not DRY:
                    shutil.copy2(src, dst)
        print("%s: +%d -%d%s" % (brand, len(added), len(removed),
                                 ("  MISSING (not in %s/ or docs/): %s" % (vdir, missing)) if missing else ""))
    total = sum(os.path.getsize(os.path.join(DOCS, f)) for f in os.listdir(DOCS)
                if os.path.isfile(os.path.join(DOCS, f)))
    if DRY:
        total = total - freed + added_bytes
    print("docs/ %s: %.0f MB (freed %.0f MB, added %.0f MB)" % (
        "would be" if DRY else "now", total / 1e6, freed / 1e6, added_bytes / 1e6))


if __name__ == "__main__":
    main()
