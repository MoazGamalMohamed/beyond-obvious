#!/usr/bin/env python3
"""Fi Sabil: RE-RELEASE already-scheduled shorts whose new render passes the full gate (Dec 8: fixes found by
comparing every short with moaz's own reading). Unlike `fs_release.py --write`, it touches ONLY the codes named,
so shorts still being fixed keep their place on main's schedule (no hold/re-add churn on IG/TikTok/FB).

  python3 fs_rerelease.py prep FS-B03,FS-B06      on the branch, before the PR:
        * refuses a code that does not pass fs_release.verify() (gate + render newer than its voice + layout);
        * copies its new mp4 to videos_fisabil/, refreshes caption/first comment in schedule_fisabil.json,
          records it in fisabil/verified.json, drops it from state_fisabil_fb.json (so facebook_fs schedules the
          new reel; the old scheduled reel must be deleted by the daily-ops routine), refreshes docs/ (Instagram).
  python3 fs_rerelease.py hold FS-A08,FS-A09      takes shorts that fail a newer check off main's schedule
        ("held"; FB state dropped); prep later puts each back in its own slot.
  python3 fs_rerelease.py yt FS-B03,FS-B06        after the merge (needs the autopost mount):
        * clears publishAt of the current upload (kept private), then uploads the new render private with the
          slot's publishAt through fs_release.release_youtube (old id recorded as superseded: duplicate guard).
TikTok: dispatch tiktok_buffer_fs.yml mode=withdraw EPISODES=... BEFORE the merge. withdraw records the sha of the
video on main, and an item is re-queued only once main's video differs from that sha: withdrawn after the merge,
the NEW video is recorded and the short is blocked for good (Dec 8: had to delete those 11 state entries).
"""
import datetime, json, os, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "fisabil"))
import fs_release as R


def _rows():
    import fs_schedule as S
    return {r["code"]: r for r in S.plan()}


def prep(codes):
    rows = _rows()
    bad = {c: R.verify(c) for c in codes}
    bad = {c: why for c, why in bad.items() if why}
    if bad:
        raise SystemExit("not verified, nothing written: " + "; ".join(f"{c}: {w}" for c, w in bad.items()))
    sp = os.path.join(HERE, "schedule_fisabil.json")
    sched = json.load(open(sp, encoding="utf-8"))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    vj = os.path.join(HERE, "fisabil", "verified.json")
    ver = json.load(open(vj)) if os.path.exists(vj) else {}
    fb = os.path.join(HERE, "state_fisabil_fb.json")
    fbs = json.load(open(fb))
    for c in codes:
        r = rows[c]
        it = next((x for x in sched["items"] if x["episode"] == c), None)
        if it is None and c in sched.get("held", []):          # pulled by `hold`: back in its own slot
            it = sched.get("_held_items", {}).pop(c, None) or dict(
                episode=c, video_file=c + ".mp4", publishAt=r["when"].strftime("%Y-%m-%dT%H:%M:%SZ"),
                local_time_note=r["note"], thumb_offset_ms=0)
            sched["held"].remove(c)
            sched["items"] = sorted(sched["items"] + [it], key=lambda x: x["publishAt"])
            print(f"{c}: back from held")
        if it is None:
            raise SystemExit(f"{c} is not on the schedule: use fs_release.py for a first release")
        if r["when"] <= datetime.datetime.utcnow() + datetime.timedelta(minutes=45):
            raise SystemExit(f"{c}: its slot is too close or past ({r['when']}Z)")
        shutil.copyfile(r["mp4"], os.path.join(HERE, "videos_fisabil", c + ".mp4"))
        it.update(caption=r["pub"]["description"], first_comment=r["pub"]["pinned_comment"])
        ver[c] = {"verified_at": now, "rules": "gate v3 + heavy1 + egref + native nref3 (moaz's reading) + voice lock1 (vid4)"}
        dropped = fbs["posted"].pop(c + ".mp4", None)
        print(f"{c}: new render staged; FB state {'dropped ' + dropped if dropped else 'had no entry'}")
    json.dump(sched, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(ver, open(vj, "w"), indent=1)
    json.dump(fbs, open(fb, "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(HERE, "fs_docs_window.py")], cwd=HERE, check=True)


def hold(codes):
    """take scheduled shorts that fail a newer check OFF every platform's schedule on main (Instagram posts
    "items" at each slot; facebook_fs / TikTok queue upcoming "items"): move them to "held" (their item kept in
    "_held_items" so prep puts them back unchanged) and drop their FB state (their old reels must be deleted by
    the daily-ops routine). YouTube: fs_yt_pull.py in the autopost folder."""
    sp = os.path.join(HERE, "schedule_fisabil.json")
    sched = json.load(open(sp, encoding="utf-8"))
    fb = os.path.join(HERE, "state_fisabil_fb.json")
    fbs = json.load(open(fb))
    keep, hi = [], sched.setdefault("_held_items", {})
    held = set(sched.get("held", []))
    for it in sched["items"]:
        if it["episode"] in codes:
            hi[it["episode"]] = it
            held.add(it["episode"])
        else:
            keep.append(it)
    for c in codes:
        if c not in held:
            print(f"{c}: not on the schedule, nothing held")
            continue
        dropped = fbs["posted"].pop(c + ".mp4", None)
        print(f"{c}: held; FB state {'dropped ' + dropped if dropped else 'had no entry'}")
    sched["items"], sched["held"] = keep, sorted(held)
    sched["_held_note"] = ("Not posted: these shorts do not pass the Egyptian pronunciation gate / voice lock yet. "
                           "fs_rerelease.py prep puts each one back in its own slot once re-voiced and verified.")
    json.dump(sched, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(fbs, open(fb, "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(HERE, "fs_docs_window.py")], cwd=HERE, check=True)


def yt(codes):
    rows = _rows()
    ver = {}
    for c in codes:
        why = R.verify(c)
        if why:
            raise SystemExit(f"{c}: {why}")
        ver[c] = rows[c]
    ys = json.load(open(os.path.join(R.YT_DIR, "schedule_fisabil_youtube.json"), encoding="utf-8"))
    for x in ys["items"]:                       # every other scheduled short stays on the YouTube schedule as it is
        ver.setdefault(x["episode"], rows.get(x["episode"]))
    # the upload scheduled now must not go live: clear its publishAt (private, unscheduled), keeping the held
    # record's history (fs_yt_hold.py hold would overwrite it); release_youtube then lists it under "superseded"
    sys.path.insert(0, R.YT_DIR)
    import fs_yt_hold as H
    y = H.yt()
    up = H.uploaded()
    st = H.statuses(y, [up[c] for c in codes if c in up])
    for c in codes:
        vid = up.get(c)
        s = st.get(vid) if vid else None
        if s is None:
            continue
        if s.get("privacyStatus") != "private":
            raise SystemExit(f"{c}: {vid} is already {s.get('privacyStatus')}: nothing uploaded")
        if s.get("publishAt"):
            # a private->private update does not always clear publishAt (FS-A38, Dec 9): go through unlisted,
            # which can never carry a schedule, then back to private, and check that it took
            body = {"id": vid, "status": {
                "privacyStatus": "unlisted", "selfDeclaredMadeForKids": False,
                "embeddable": s.get("embeddable", True), "license": s.get("license", "youtube"),
                "publicStatsViewable": s.get("publicStatsViewable", True)}}
            y.videos().update(part="status", body=body).execute()
            time.sleep(5)
            body["status"]["privacyStatus"] = "private"
            y.videos().update(part="status", body=body).execute()
            time.sleep(15)
            if H.statuses(y, [vid]).get(vid, {}).get("publishAt"):
                raise SystemExit(f"{c}: {vid} still has a publishAt after unscheduling: nothing uploaded")
            print(c, vid, "unscheduled (was", s["publishAt"] + ")")
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    R.release_youtube(ver, now, only=set(codes))


if __name__ == "__main__":
    cmd, codes = sys.argv[1], [c.strip() for c in sys.argv[2].split(",") if c.strip()]
    {"prep": prep, "yt": yt, "hold": hold}[cmd](codes)
