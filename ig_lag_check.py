#!/usr/bin/env python3
"""Instagram lag guard — catch IG posting lag automatically.

Why this exists: Instagram posting runs on GitHub's *scheduled* crons
(instagram.yml / instagram_wl.yml / instagram_iz.yml), and GitHub silently
skips/drops scheduled runs under load. On 2026-11-30 the Idiom Zoo IG cron
stopped firing for ~a day, so its daily reel fell behind without anyone
noticing. This script is the dependable check: run it from the daily content-ops
routine (a reliable trigger, NOT a GitHub cron) so IG lag is caught every day.

For each brand it compares the schedule against the posted-state file and lists
any item whose scheduled local (Chicago) date has arrived but which is not yet
posted. Read-only by default; with --dispatch it fires the brand's catch-up
workflow (each run posts the OLDEST unposted item, so re-run until clear).

  python3 ig_lag_check.py              # report only; exit 1 if anything behind
  python3 ig_lag_check.py --dispatch   # also dispatch catch-up for behind brands

Note: this checks the state file (what the posters recorded). It does NOT by
itself prove the media is live on Instagram — the posters write state only after
a successful media_publish, so a recorded post is live unless a state-save raced
(rare; handled by the posters' push-retry). For a true live check use
meta_status.py with META_TOKEN in GitHub Actions.
"""
import os
import sys
import json
import datetime
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("IG_GUARD_REPO", "MoazGamalMohamed/beyond-obvious")
MAX_BACK_DAYS = 7  # mirror post_instagram.py's MAX_CATCHUP_DAYS default

# key, display name, schedule file, IG state file, workflow, respect_publish_time
BRANDS = [
    ("bo", "Beyond Obvious", "schedule.json", "state_ig.json", "instagram.yml", False),
    ("wl", "What If Lab", "schedule_whatiflab.json", "state_ig_wl.json", "instagram_wl.yml", True),
    ("iz", "Idiom Zoo", "schedule_idiomzoo_meta.json", "state_idiomzoo_ig.json", "instagram_iz.yml", False),
    ("fs", "Fi Sabil Al-Ilm", "schedule_fisabil.json", "state_fisabil_ig.json", "instagram_fs.yml", True),
]


def today_chicago():
    # America/Chicago = UTC-6 (CST, no DST Nov-Mar) — same as post_instagram.py
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=6)).date()


def overdue(schedule_file, state_file, respect):
    sched = json.load(open(os.path.join(HERE, schedule_file)))
    items = sched["items"] if isinstance(sched, dict) else sched
    try:
        state = json.load(open(os.path.join(HERE, state_file))).get("posted", {})
    except FileNotFoundError:
        state = {}
    today = today_chicago()
    now = datetime.datetime.now(datetime.timezone.utc)
    out = []
    for it in items:
        vf = it.get("video_file")
        if not vf or vf in state:
            continue
        if "ig" not in it.get("platforms", ["ig"]):
            continue  # not meant for Instagram
        d = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc)
        local_date = (d - datetime.timedelta(hours=6)).date()
        if respect and d > now + datetime.timedelta(minutes=30):
            continue  # don't count a slot that isn't due yet (brands posting >1/day)
        if (today - datetime.timedelta(days=MAX_BACK_DAYS)) <= local_date <= today:
            out.append((local_date.isoformat(), it.get("episode", "?"), vf))
    out.sort()
    return out


def dispatch(workflow):
    subprocess.run(
        ["gh", "api", "-X", "POST",
         "repos/%s/actions/workflows/%s/dispatches" % (REPO, workflow),
         "-f", "ref=main"],
        check=True)


def main():
    do_dispatch = "--dispatch" in sys.argv
    behind = 0
    for key, name, schf, stf, wf, respect in BRANDS:
        od = overdue(schf, stf, respect)
        if od:
            behind += 1
            files = ", ".join(x[2] for x in od)
            print("BEHIND  %-15s %d overdue: %s" % (name, len(od), files))
            if do_dispatch:
                try:
                    dispatch(wf)
                    print("        -> dispatched %s (posts oldest unposted; re-run until clear)" % wf)
                except Exception as e:
                    print("        -> dispatch FAILED: %s" % e)
        else:
            print("OK      %-15s current" % name)
    print("\nSUMMARY: %s" % ("ALL CURRENT" if behind == 0 else "%d brand(s) behind" % behind))
    sys.exit(1 if behind else 0)


if __name__ == "__main__":
    main()
