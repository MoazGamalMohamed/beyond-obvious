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


def main():
    sched = json.load(open(SCHED, encoding="utf-8"))
    bad = 0
    for film in sched["films"]:
        fb = film.get("fb")
        if not fb or (ONLY and film["stem"] != ONLY):
            continue
        if fb.get("facebook_video_id"):
            M.log("skip (already scheduled on FB):", film["stem"], fb["facebook_video_id"]); continue
        if unix(film["publish_at"]) - time.time() < 20 * 60:
            M.log("SKIP %s: slot %s is too close or past" % (film["stem"], film["publish_at"])); bad += 1; continue
        os.environ["META_PAGE_ID"] = fb["page"]
        pid, name, ptok, _ig = M.resolve()
        if pid != fb["page"]:
            M.log("ABORT page mismatch:", pid, "!=", fb["page"]); bad += 1; continue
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
