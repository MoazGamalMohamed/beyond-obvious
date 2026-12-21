"""Fi Sabil Al-Ilm: turn built episodes (fisabil/out/<code>/) into the posting schedules.

  python fs_schedule.py            # dry run: print the plan
  python fs_schedule.py --write    # copy videos + write schedule_fisabil.json (IG + FB) and,
                                   # if the autopost folder is reachable, the YouTube schedule

Slots (Cairo prime time): Set A "what if" (FS-Axx) 17:00Z = 7 PM Cairo, Set B everyday science
(FS-Bxx) 20:00Z = 10 PM Cairo. FS-A02/B02 = Dec 8, ..., FS-A25/B25 = Dec 31.
Only episodes whose publish pack exists (fs_make.py ran to the end, i.e. the pronunciation gate
passed and the render finished) are scheduled. Re-running keeps items already in the schedule.
"""
import datetime
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fisabil", "out")
YT_DIR = os.environ.get("FS_AUTOPOST", "/mnt/project-files/studio/autopost")
FIRST_DAY = datetime.date(2026, 12, 8)          # episode number 02 -> this day
SLOT = {"A": 17, "B": 20}                        # UTC hour
CAIRO = {"A": "7 PM", "B": "10 PM", "U": "5 PM", "P": "3 PM", "T": "8:30 PM"}
# Physics of Danger daily shorts (FS-Pxxx, cine thread pictures, moaz Dec 14: start Dec 15): one a day at 13:00Z
# = 3 PM Cairo (clear of A 17:00Z, B 20:00Z, U 15:00Z). Mixing cleaners (P013) opens, then P012, then P014 on.
POD_HOUR = 13
POD_FIRST = datetime.date(2026, 12, 15)
POD_ORDER = [13, 12] + list(range(14, 100))
# «حصل فعلاً» true-story shorts (moaz Dec 14: first one Dec 15, then one a day). moaz Dec 17: not early in the
# morning and clear of the other FS slots -> 18:30Z = 8:30 PM Cairo (between A 7 PM and B 10 PM; was 11:00Z)
STORY_HOUR = 18.5
STORY_FIRST = datetime.date(2026, 12, 15)
# Ultra-shorts (FS-Uxx, ~7 s, moaz Dec 8-9): their own calendar, Mon + Thu 15:00Z = 5 PM Cairo, from Jan 4 2027
ULTRA_HOUR = 15
ULTRA_DAY = {n: datetime.date(2027, 1, d) for n, d in
             {1: 4, 2: 7, 3: 11, 4: 14, 5: 18, 6: 21, 7: 25, 8: 28}.items()}
TAGS = ["فى سبيل العلم", "علوم", "معلومات", "هل تعلم", "فيزياء", "مصر", "تعلم", "علوم بالمصري", "shorts"]


def calendar():
    """Dates already set by fs_cadence.py (3 Shorts a day on every platform, moaz Dec 21): they win over the
    old one-slot-per-line dates below, so a release never moves a Short back."""
    import fs_cadence
    items = json.load(open(os.path.join(HERE, "schedule_fisabil.json"), encoding="utf-8"))["items"]
    return {i["episode"]: datetime.datetime.strptime(i["publishAt"], "%Y-%m-%dT%H:%M:%SZ")
            for i in items if i["publishAt"][:10] >= fs_cadence.START}


def plan():
    rows, cal = [], calendar()
    for code in sorted(os.listdir(OUT)):
        pub = os.path.join(OUT, code, "publish.json")
        mp4 = os.path.join(OUT, code, code + ".mp4")
        if not (code.startswith("FS-") and os.path.exists(pub) and os.path.exists(mp4)):
            continue
        p = json.load(open(pub, encoding="utf-8"))
        s, n = code[3], int(code[4:])
        if s == "U":                               # ultra-shorts: their own calendar (ULTRA_DAY)
            if n not in ULTRA_DAY:
                continue
            day, hour = ULTRA_DAY[n], ULTRA_HOUR
        elif s == "P":
            if n not in POD_ORDER:
                continue
            day, hour = POD_FIRST + datetime.timedelta(days=POD_ORDER.index(n)), POD_HOUR
        elif s == "T":
            day, hour = STORY_FIRST + datetime.timedelta(days=n - 1), STORY_HOUR
        elif s in SLOT:
            day, hour = FIRST_DAY + datetime.timedelta(days=n - 2), SLOT[s]
        else:
            continue
        when = datetime.datetime(day.year, day.month, day.day, int(hour), int(round(hour % 1 * 60)))
        note = "%s %s Cairo" % (day.strftime("%a %b %d"), CAIRO[s])
        if code in cal and cal[code] != when:
            when = cal[code]
            note = when.strftime("%a %b %d %H:%M UTC")
        rows.append(dict(code=code, mp4=mp4, pub=p, when=when, set=s, note=note))
    rows.sort(key=lambda r: r["when"])
    return rows


def main():
    write = "--write" in sys.argv
    rows = plan()
    sp = os.path.join(HERE, "schedule_fisabil.json")
    sched = json.load(open(sp, encoding="utf-8"))
    have = {it["episode"] for it in sched["items"]}
    yp = os.path.join(YT_DIR, "schedule_fisabil_youtube.json")
    ysched = json.load(open(yp, encoding="utf-8")) if os.path.exists(yp) else None
    yhave = {it["episode"] for it in ysched["items"]} if ysched else set()
    for r in rows:
        code, p, at = r["code"], r["pub"], r["when"].strftime("%Y-%m-%dT%H:%M:%SZ")
        vf = code + ".mp4"
        print("%-7s %s  %-22s %s" % (code, at, r["note"], p["title"]))
        if not write:
            continue
        shutil.copyfile(r["mp4"], os.path.join(HERE, "videos_fisabil", vf))
        if code not in have:
            sched["items"].append(dict(episode=code, video_file=vf, caption=p["description"],
                                       publishAt=at, local_time_note=r["note"], thumb_offset_ms=0,
                                       first_comment=p["pinned_comment"]))
        if ysched is not None and code not in yhave:
            shutil.copyfile(r["mp4"], os.path.join(YT_DIR, "fs_yt_videos", vf))
            ysched["items"].append(dict(episode=code, video_file=vf, title=p["title"],
                                        description=p["description"] + sched["_boost"], tags=TAGS,
                                        categoryId="27", privacyStatus="private", publishAt=at,
                                        madeForKids=False, local_time_note=r["note"]))
    if write:
        sched["items"].sort(key=lambda it: it["publishAt"])
        json.dump(sched, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if ysched is not None:
            ysched["items"].sort(key=lambda it: it["publishAt"])
            json.dump(ysched, open(yp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("scheduled: IG/FB %d, YouTube %s" % (len(sched["items"]),
              len(ysched["items"]) if ysched is not None else "n/a (autopost folder not reachable)"))
    print("%d episodes ready" % len(rows))


if __name__ == "__main__":
    main()
