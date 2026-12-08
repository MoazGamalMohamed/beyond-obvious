"""Schedule a long-form film on a brand's Facebook Page as a full Page VIDEO
(not a Reel), set to go public at the brand's weekly slot.

Reads studio_longform/publish/longform_schedule.json. For every film with a
`fb` block and no recorded facebook_video_id, it uploads the MP4 found in
$FILM_DIR with the Graph API resumable upload (start / transfer / finish),
published=false + scheduled_publish_time, then (best effort) the English SRT
and the thumbnail. The Page id is checked against the token's Pages before
anything is sent, so a film can never land on the wrong Page. The schedule
file is the state: the new video id is written back so re-runs never double-post.
"""
import os, sys, json, time, datetime
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
import meta_common as M  # noqa: E402

SCHED = os.path.join(HERE, "longform_schedule.json")
FILM_DIR = os.environ.get("FILM_DIR", os.path.join(ROOT, "film"))
GV = "https://graph-video.facebook.com/" + M.GV
GRAPH = "https://graph.facebook.com/" + M.GV
ONLY = os.environ.get("FILM", "").strip()
MODE = os.environ.get("FB_MODE", "schedule").strip() or "schedule"     # schedule | list | delete
DELETE_IDS = [x.strip() for x in os.environ.get("FB_DELETE", "").split(",") if x.strip()]
CHECK_IDS = [x.strip() for x in os.environ.get("FB_CHECK", "").split(",") if x.strip()]


def unix(iso):
    return int(datetime.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ")
               .replace(tzinfo=datetime.timezone.utc).timestamp())


def post(url, **kw):
    for i in range(5):
        try:
            r = requests.post(url, timeout=600, **kw)
        except requests.RequestException as e:
            M.log("  network error %s, retry %d" % (e, i + 1)); time.sleep(5 * (i + 1)); continue
        if r.status_code < 500:
            return r
        M.log("  HTTP %s, retry %d: %s" % (r.status_code, i + 1, r.text[:200])); time.sleep(5 * (i + 1))
    return r


def upload(pid, ptok, path, title, desc, when):
    size = os.path.getsize(path)
    r = post("%s/%s/videos" % (GV, pid), data={"access_token": ptok, "upload_phase": "start",
                                                "file_size": str(size)})
    r.raise_for_status(); s = r.json()
    sess, vid = s["upload_session_id"], s["video_id"]
    start, end = int(s["start_offset"]), int(s["end_offset"])
    M.log("  session %s video %s, %.1f MB" % (sess, vid, size / 1e6))
    with open(path, "rb") as f:
        while start < end:
            f.seek(start); chunk = f.read(end - start)
            r = post("%s/%s/videos" % (GV, pid),
                     data={"access_token": ptok, "upload_phase": "transfer",
                           "upload_session_id": sess, "start_offset": str(start)},
                     files={"video_file_chunk": ("chunk", chunk, "application/octet-stream")})
            r.raise_for_status(); s = r.json()
            start, end = int(s["start_offset"]), int(s["end_offset"])
            M.log("  %3d%%" % (100 * start // size))
    r = post("%s/%s/videos" % (GV, pid),
             data={"access_token": ptok, "upload_phase": "finish", "upload_session_id": sess,
                   "title": title, "description": desc, "published": "false",
                   "scheduled_publish_time": str(unix(when))})
    M.log("  finish:", r.status_code, r.text[:300]); r.raise_for_status()
    return vid


def page_videos(pid, ptok):
    """Every video on the Page the token can see, scheduled (unpublished) ones included."""
    out, url = [], "%s/%s/videos" % (GRAPH, pid)
    params = {"access_token": ptok, "type": "uploaded", "limit": "100",
              "fields": "id,title,published,scheduled_publish_time,created_time"}
    for _ in range(5):
        r = requests.get(url, params=params, timeout=60)
        if r.status_code != 200:
            M.log("  list failed:", r.status_code, r.text[:200]); break
        d = r.json(); out += d.get("data", [])
        url = (d.get("paging") or {}).get("next"); params = None
        if not url: break
    return out


def video(vid, ptok):
    r = requests.get("%s/%s" % (GRAPH, vid), params={"access_token": ptok,
                     "fields": "id,title,published,scheduled_publish_time,created_time,status"}, timeout=60)
    return r.json() if r.status_code == 200 else {"id": vid, "error": r.text[:200]}


def live_match(pid, ptok, film):
    """A video already on the Page with this film's title and slot (guards against a second upload
    even when the state file is stale)."""
    want = unix(film["publish_at"])
    for v in page_videos(pid, ptok):
        spt = v.get("scheduled_publish_time")
        spt = int(spt) if isinstance(spt, (int, str)) and str(spt).isdigit() else (
            unix(spt.replace("+0000", "Z")) if isinstance(spt, str) and spt.endswith("+0000") else None)
        if v.get("title") == film["title"] and (spt is None or abs(spt - want) < 120):
            return v
    return None


def extras(vid, ptok, srt, thumb):
    if srt and os.path.exists(srt):
        with open(srt, "rb") as f:
            r = post("%s/%s/captions" % (GRAPH, vid), data={"access_token": ptok, "default_locale": "en_US"},
                     files={"captions_file": ("film.en_US.srt", f, "application/octet-stream")})
        M.log("  captions:", r.status_code, r.text[:200])
    if thumb and os.path.exists(thumb):
        with open(thumb, "rb") as f:
            r = post("%s/%s/thumbnails" % (GRAPH, vid), data={"access_token": ptok, "is_preferred": "true"},
                     files={"source": ("thumb.png", f, "image/png")})
        M.log("  thumbnail:", r.status_code, r.text[:200])


def audit(sched):
    """FB_MODE=list: show each film page's videos with this film's title (no changes)."""
    for film in sched["films"]:
        fb = film.get("fb")
        if not fb or (ONLY and film["stem"] != ONLY): continue
        os.environ["META_PAGE_ID"] = fb["page"]
        pid, name, ptok, _ig = M.resolve()
        hits = [v for v in page_videos(pid, ptok) if v.get("title") == film["title"]]
        M.log("%s | %s | recorded %s | on the Page: %s" % (name, film["stem"], fb.get("facebook_video_id"),
              json.dumps(hits)[:900]))
        for vid in CHECK_IDS:
            M.log("  check %s: %s" % (vid, json.dumps(video(vid, ptok))[:400]))


def delete_dupes(sched):
    """FB_MODE=delete with FB_DELETE=id,...: remove a scheduled DUPLICATE only. Each id must be an unpublished
    video whose title equals a film's title, and must not be that film's recorded facebook_video_id."""
    bad = 0
    for vid in DELETE_IDS:
        done = False
        for film in sched["films"]:
            fb = film.get("fb")
            if not fb: continue
            os.environ["META_PAGE_ID"] = fb["page"]
            pid, name, ptok, _ig = M.resolve()
            v = video(vid, ptok)
            if v.get("title") != film["title"]: continue
            if vid == fb.get("facebook_video_id") or v.get("published"):
                M.log("REFUSE %s: it is the recorded copy or already public" % vid); bad += 1; done = True; break
            r = requests.delete("%s/%s" % (GRAPH, vid), params={"access_token": ptok}, timeout=60)
            M.log("delete %s (%s, duplicate of %s): %s %s" % (vid, film["stem"], fb.get("facebook_video_id"),
                  r.status_code, r.text[:200]))
            bad += r.status_code != 200; done = True; break
        if not done:
            M.log("REFUSE %s: not a duplicate of any film in the schedule" % vid); bad += 1
    sys.exit(1 if bad else 0)


MAX_DAYS = int(os.environ.get("FB_MAX_DAYS", "27"))


def main():
    sched = json.load(open(SCHED, encoding="utf-8"))
    if MODE == "list": return audit(sched)
    if MODE == "delete": return delete_dupes(sched)
    bad = 0
    for film in sched["films"]:
        fb = film.get("fb")
        if not fb or (ONLY and film["stem"] != ONLY):
            continue
        if fb.get("facebook_video_id"):
            M.log("skip (already scheduled on FB):", film["stem"], fb["facebook_video_id"]); continue
        ahead = unix(film["publish_at"]) - time.time()
        if ahead > MAX_DAYS * 86400:
            # Facebook refused a video 29.2 days out ("scheduled publish time is invalid"); 23 days worked.
            M.log("LATER %s: slot %s is %.1f days out (> %d); run again closer to it"
                  % (film["stem"], film["publish_at"], ahead / 86400, MAX_DAYS)); continue
        if ahead < 20 * 60:
            M.log("SKIP %s: slot %s is too close or past" % (film["stem"], film["publish_at"])); bad += 1; continue
        os.environ["META_PAGE_ID"] = fb["page"]
        pid, name, ptok, _ig = M.resolve()
        if pid != fb["page"]:
            M.log("ABORT page mismatch:", pid, "!=", fb["page"]); bad += 1; continue
        hit = live_match(pid, ptok, film)
        if hit:
            M.log("skip (already on the Page, recording it):", film["stem"], hit["id"])
            fb["facebook_video_id"] = hit["id"]
            fb["facebook_url"] = "https://www.facebook.com/%s/videos/%s" % (pid, hit["id"])
            json.dump(sched, open(SCHED, "w", encoding="utf-8"), indent=1, ensure_ascii=False); continue
        mp4 = os.path.join(FILM_DIR, film["stem"] + ".mp4")
        if not os.path.exists(mp4):
            M.log("MISSING", mp4); bad += 1; continue
        desc = open(os.path.join(HERE, film["desc_file"]), encoding="utf-8").read()
        M.log("FB schedule:", name, pid, "|", film["stem"], "->", film["publish_at"])
        vid = upload(pid, ptok, mp4, film["title"], desc, film["publish_at"])
        fb["facebook_video_id"] = vid
        fb["facebook_url"] = "https://www.facebook.com/%s/videos/%s" % (pid, vid)
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        extras(vid, ptok, os.path.join(FILM_DIR, film["stem"] + ".en.srt"),
               os.path.join(FILM_DIR, film["stem"] + "_thumb.png"))
        r = requests.get("%s/%s" % (GRAPH, vid), params={"access_token": ptok,
                         "fields": "id,title,published,scheduled_publish_time,status"}, timeout=60)
        M.log("  check:", r.text[:400])
    M.log("Facebook long-form done." + (" %d problem(s)." % bad if bad else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
