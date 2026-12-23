"""Fi Sabil detective films (ملفات يقظان): schedule each full film as a Page VIDEO on the Fi Sabil Facebook Page.

State + plan = fisabil/film_fb/films.json. A film is uploaded only when it has "go": true and no facebook_video_id,
and its publish_at is within Facebook's scheduling window. At most ONE upload per run (the FS Page is rate-limited,
code 368). Resumable upload (start/transfer/finish), published=false + scheduled_publish_time, then the thumbnail.
Before uploading, the Page is searched for a video with the same title so a re-run never double-posts.
FB_MODE=comment posts the pinned first comment on films that are already public and have none yet.
"""
import os, sys, json, time, datetime, hashlib
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
import meta_common as M  # noqa: E402

PLAN = os.path.join(HERE, "films.json")
MEDIA = os.environ.get("MEDIA_DIR", "media")
MODE = os.environ.get("FB_MODE", "schedule").strip() or "schedule"
GV = "https://graph-video.facebook.com/" + M.GV
GRAPH = M.GRAPH
FS_PAGE = "1508906655640704"


def unix(iso):
    return int(datetime.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp())


def post(url, **kw):
    r = None
    for i in range(5):
        try:
            r = requests.post(url, timeout=600, **kw)
        except requests.RequestException as e:
            M.log("  network error %s, retry %d" % (e, i + 1)); time.sleep(5 * (i + 1)); continue
        if r.status_code < 500:
            return r
        M.log("  HTTP %s, retry %d: %s" % (r.status_code, i + 1, r.text[:200])); time.sleep(5 * (i + 1))
    return r


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def page_videos(pid, tok):
    out, url = [], "%s/%s/videos" % (GRAPH, pid)
    params = {"access_token": tok, "type": "uploaded", "limit": "100",
              "fields": "id,title,published,scheduled_publish_time,created_time"}
    for _ in range(10):
        r = requests.get(url, params=params, timeout=60)
        if r.status_code != 200:
            sys.exit("cannot list Page videos (%s): %s" % (r.status_code, r.text[:300]))
        d = r.json(); out += d.get("data", [])
        url = (d.get("paging") or {}).get("next"); params = None
        if not url:
            break
    return out


def upload(pid, tok, path, f):
    size = os.path.getsize(path)
    r = post("%s/%s/videos" % (GV, pid), data={"access_token": tok, "upload_phase": "start", "file_size": str(size)})
    M.log("  start:", r.status_code, r.text[:300]); r.raise_for_status(); s = r.json()
    sess, vid = s["upload_session_id"], s["video_id"]
    start, end = int(s["start_offset"]), int(s["end_offset"])
    with open(path, "rb") as fh:
        while start < end:
            fh.seek(start); chunk = fh.read(end - start)
            r = post("%s/%s/videos" % (GV, pid), data={"access_token": tok, "upload_phase": "transfer",
                     "upload_session_id": sess, "start_offset": str(start)},
                     files={"video_file_chunk": ("chunk", chunk, "application/octet-stream")})
            r.raise_for_status(); s = r.json()
            start, end = int(s["start_offset"]), int(s["end_offset"])
            M.log("  %3d%%" % (100 * start // size))
    r = post("%s/%s/videos" % (GV, pid), data={"access_token": tok, "upload_phase": "finish", "upload_session_id": sess,
             "title": f["title"], "description": f["description"], "published": "false",
             "scheduled_publish_time": str(unix(f["publish_at"]))})
    M.log("  finish:", r.status_code, r.text[:300]); r.raise_for_status()
    return vid


def main():
    plan = json.load(open(PLAN))
    assert plan["page"] == FS_PAGE, "plan page is not the Fi Sabil Page"
    os.environ["META_PAGE_ID"] = FS_PAGE
    pid, name, tok, _ig = M.resolve()
    assert str(pid) == FS_PAGE, "token resolved another Page: %s" % name
    M.log("Page:", name, pid)
    now = time.time(); changed = False
    if MODE == "comment":
        for f in plan["films"]:
            if f.get("facebook_video_id") and not f.get("comment_id") and f.get("first_comment") and unix(f["publish_at"]) < now:
                r = post("%s/%s/comments" % (GRAPH, f["facebook_video_id"]), data={"access_token": tok, "message": f["first_comment"]})
                M.log(f["stem"], "comment:", r.status_code, r.text[:300])
                if r.status_code == 200:
                    f["comment_id"] = r.json().get("id", ""); changed = True
    else:
        done = 0
        have = {v.get("title"): v for v in page_videos(pid, tok)}
        for f in plan["films"]:
            if not f.get("go") or f.get("facebook_video_id") or done:
                continue
            when = unix(f["publish_at"])
            if not (now + 20 * 60 < when < now + 28 * 86400):
                M.log(f["stem"], "skip: publish_at outside Facebook's window"); continue
            if f["title"] in have:
                f["facebook_video_id"] = have[f["title"]]["id"]; changed = True
                M.log(f["stem"], "already on the Page:", json.dumps(have[f["title"]])); continue
            path = os.path.join(MEDIA, f["film"])
            if sha(path) != f["film_sha256"]:
                sys.exit("%s: sha256 mismatch, refusing" % f["film"])
            M.log(f["stem"], "uploading %.0f MB for %s" % (os.path.getsize(path) / 1e6, f["publish_at"]))
            vid = upload(pid, tok, path, f)
            f["facebook_video_id"] = vid; changed = True; done += 1
            json.dump(plan, open(PLAN, "w"), ensure_ascii=False, indent=1)
            th = os.path.join(MEDIA, f["thumb"])
            if os.path.exists(th) and sha(th) == f["thumb_sha256"]:
                with open(th, "rb") as fh:
                    r = post("%s/%s/thumbnails" % (GRAPH, vid), data={"access_token": tok, "is_preferred": "true"},
                             files={"source": ("thumb.jpg", fh, "image/jpeg")})
                M.log("  thumbnail:", r.status_code, r.text[:200])
            r = requests.get("%s/%s" % (GRAPH, vid), params={"access_token": tok,
                             "fields": "id,title,published,scheduled_publish_time,status"}, timeout=60)
            M.log("  check:", r.status_code, r.text[:400])
    if changed:
        json.dump(plan, open(PLAN, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
