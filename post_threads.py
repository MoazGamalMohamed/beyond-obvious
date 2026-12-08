"""Cross-post today's short to this brand's Threads profile — the ACTUAL video,
for full parity with the other channels (YouTube/TikTok/Instagram/Facebook).

Design (mirrors the IG poster, one brand per run, never mixed):
  * The Instagram state file is the source of truth. We only cross-post a reel
    that IS ALREADY LIVE on Instagram (its id is in the IG state), so the video
    we re-use is a real, published short and the teaser fallback can link to it.
  * Primary: post the real video. Threads fetches it from a public URL
    (VIDEO_BASE_URL/<video_file>) — GitHub Pages for BO/WL, a public GitHub
    Release asset for IZ. Threads video limits: <=5 min, <=1 GB, 9:16 — our
    shorts fit; long-form would exceed 5 min and must use the teaser instead.
  * Fallback: if the video can't be posted for a real technical reason (no
    public URL, URL unreachable, container ERROR/timeout, publish error), post a
    short text teaser that links back to the Instagram reel — never skip.
  * Duplicate-post guard: read the brand's recent Threads posts first (match on
    the hook, which is identical in both modes) and skip anything already there;
    refuse to post if the account can't be read.
  * Idempotent via the Threads state file.

Env (set per brand by the workflow):
  THREADS_TOKEN     this brand's Threads user token (missing => no-op, exit 0)
  THREADS_HOLD=1    hard off-switch for a brand (Fi Sabil while on hold)
  META_TOKEN        Facebook token, used only to read the IG reel permalink
  META_PAGE_ID      this brand's Page id (so meta_common resolves the right IG)
  SCHEDULE_FILE     the brand's IG schedule (same file the IG poster reads)
  IG_STATE_FILE     the brand's IG state file (reel id source of truth)
  STATE_FILE        this brand's Threads state file
  VIDEO_BASE_URL    public base; video is fetched from VIDEO_BASE_URL/<video_file>
  BRAND             short label for logs, e.g. "Beyond Obvious"
  THREADS_CTA       teaser-mode CTA line (default "Full reel on Instagram ...")
  THREADS_VIDEO_CTA video-mode CTA line (default none)
  MAX_CATCHUP_DAYS  how far back a missed post may be caught up (default 2)
  DRY_RUN=1         resolve + compose + decide mode, but do not create/publish

Modes:
  python post_threads.py              # post (video, else teaser fallback)
  python post_threads.py --print-due  # print the due video_file and exit (no token
                                       # needed) — used to stage the Release asset
"""
import os
import sys
import time
import datetime
import urllib.request
import urllib.error
import threads_common as T

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, os.environ.get("SCHEDULE_FILE", "schedule.json"))
IG_STATE = os.path.join(HERE, os.environ.get("IG_STATE_FILE", "state_ig.json"))
STATE = os.path.join(HERE, os.environ.get("STATE_FILE", "state_threads_bo.json"))
VIDEO_BASE_URL = os.environ.get("VIDEO_BASE_URL", "").rstrip("/")
BRAND = os.environ.get("BRAND", "brand")
DEFAULT_TEASER_CTA = "Full reel on Instagram \U0001f447"


def hook(item):
    """The teaser/caption line: an explicit title if present, else the first
    paragraph of the IG caption (the curiosity-gap hook), with the hashtag and
    "Animated cartoon / AI" disclaimer paragraphs dropped. Falls back to the
    episode code only if there is nothing else."""
    t = (item.get("title") or "").strip()
    if t:
        return t
    cap = (item.get("caption") or "").strip()
    if cap:
        first = cap.split("\n\n", 1)[0].strip()
        words = first.split()
        while words and words[-1].startswith("#"):
            words.pop()
        first = " ".join(words).strip()
        if first:
            return first
    return (item.get("episode") or "").strip()


def compose(item, mode):
    """Post text. video mode: hook (+ optional THREADS_VIDEO_CTA). teaser mode:
    hook + THREADS_CTA (the reel link rides in link_attachment). Capped to the
    Threads text limit."""
    h = hook(item)
    if mode == "video":
        cta = os.environ.get("THREADS_VIDEO_CTA", "").strip()
    else:
        cta = os.environ.get("THREADS_CTA", DEFAULT_TEASER_CTA).strip()
    text = h if not cta else (h + "\n\n" + cta)
    if len(text) > T.TEXT_LIMIT:
        text = text[: T.TEXT_LIMIT - 1].rstrip() + "…"
    return text


def dup_key(item):
    """Mode-independent duplicate key: the start of the hook, which both the
    video caption and the teaser begin with."""
    return " ".join(hook(item).split())[:60]


def pick(sched, ig_state, th_state, today, max_back):
    """Oldest reel that is live on IG, in the catch-up window, and not yet on
    Threads. Returns the schedule item or None."""
    cands = []
    for it in sched.get("items", []):
        vf = it.get("video_file")
        if not vf:
            continue
        if "threads" not in it.get("platforms", ["threads"]):
            continue  # this item is not meant for Threads
        if vf not in ig_state.get("posted", {}):
            continue  # not live on Instagram yet -> wait for a later pass
        if vf in th_state.get("posted", {}):
            continue  # already on Threads
        d = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ")
        local_date = (d - datetime.timedelta(hours=6)).date()  # UTC -> Chicago
        if (today - datetime.timedelta(days=max_back)) <= local_date <= today:
            cands.append((local_date, it["publishAt"], it))
    if not cands:
        return None
    cands.sort(key=lambda x: (x[0], x[1]))
    return cands[0][2]


def video_reachable(url):
    """Fast public-reachability check so we fall back to a teaser immediately
    instead of waiting for the Threads container to time out. Handles hosts that
    reject HEAD or redirect (GitHub Release download) via a 1-byte ranged GET."""
    for attempt in ("HEAD", "GET"):
        try:
            if attempt == "HEAD":
                req = urllib.request.Request(url, method="HEAD")
            else:
                req = urllib.request.Request(url, headers={"Range": "bytes=0-0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                if getattr(r, "status", 200) in (200, 206):
                    return True
        except Exception:
            continue
    return False


def post_video(uid, tok, video_url, caption):
    data = {"media_type": "VIDEO", "video_url": video_url, "access_token": tok}
    if caption:
        data["text"] = caption
    cont = T._req("%s/threads" % uid, data=data, method="POST")
    cid = cont["id"]
    # Threads recommends ~30s to process; poll status until FINISHED (<=~5 min).
    time.sleep(5)
    for _ in range(30):
        st = T.get("%s" % cid, tok, fields="status,error_message")
        s = st.get("status")
        if s == "FINISHED":
            break
        if s in ("ERROR", "EXPIRED"):
            raise RuntimeError("container %s: %s" % (s, st.get("error_message")))
        time.sleep(10)
    else:
        raise RuntimeError("container not FINISHED after timeout")
    pub = T._req("%s/threads_publish" % uid,
                 data={"creation_id": cid, "access_token": tok}, method="POST")
    return pub.get("id")


def _not_ready(e):
    """A publish that raced the container's registration (eventual consistency):
    code 24 / subcode 4279009 "media not found" / "cannot be found"."""
    m = str(e).lower()
    return "4279009" in m or "media not found" in m or "cannot be found" in m


def post_teaser(uid, tok, text, link):
    def _create(data):
        return T._req("%s/threads" % uid, data=data, method="POST")["id"]

    def _publish(cid):
        # Threads containers are eventually consistent: publishing right after
        # creation can return 4279009 "media not found" until the container
        # registers. Retry with a short backoff (post_video polls status for the
        # same reason; a TEXT container exposes no useful status, so we retry).
        last = None
        for _ in range(8):
            try:
                return T._req("%s/threads_publish" % uid,
                              data={"creation_id": cid, "access_token": tok},
                              method="POST").get("id")
            except Exception as e:
                last = e
                if _not_ready(e):
                    time.sleep(5)
                    continue
                raise
        raise last

    data = {"media_type": "TEXT", "text": text, "access_token": tok}
    if link:
        data["link_attachment"] = link
    try:
        cid = _create(data)
        time.sleep(3)
        return _publish(cid)
    except Exception as e:
        # instagram.com reel URLs are rejected as link attachments (subcode 4279047
        # "invalid link attachment"); and a link the container can't resolve can also
        # leave it unpublishable (persistent 4279009 after the retries above). Either
        # way, drop the link and post the teaser text-only so it still lands and the
        # pipeline advances to the next reel instead of re-picking this one forever.
        msg = str(e).lower()
        if link and ("4279047" in msg or "invalid link attachment" in msg or _not_ready(e)):
            T.log("[%s] link teaser failed (%s); posting the teaser text-only." % (BRAND, msg[:80]))
            data.pop("link_attachment", None)
            cid = _create(data)
            time.sleep(3)
            return _publish(cid)
        raise


def ig_permalink(media_id):
    import meta_common as M
    return M.get("%s" % media_id, fields="permalink").get("permalink")


def main():
    args = sys.argv[1:]
    print_due = "--print-due" in args
    dry = os.environ.get("DRY_RUN", "") == "1"

    if os.environ.get("THREADS_HOLD", "") == "1":
        if not print_due:
            T.log("[%s] Threads on hold (THREADS_HOLD=1); skipping (no-op)." % BRAND)
        return

    sched = T.load_json(SCHEDULE, {"items": []})
    ig_state = T.load_json(IG_STATE, {"posted": {}})
    th_state = T.load_json(STATE, {"posted": {}})
    today = T.today_chicago()
    max_back = int(os.environ.get("MAX_CATCHUP_DAYS", "2"))
    item = pick(sched, ig_state, th_state, today, max_back)

    if print_due:
        # No token needed; just name the file the poster will use this run.
        print((item or {}).get("video_file", ""))
        return

    tok = T.token()
    if not tok and not dry:
        T.log("[%s] THREADS_TOKEN not set - Threads profile not enabled yet; skipping (no-op)." % BRAND)
        return
    if not item:
        T.log("[%s] Nothing due for Threads (no new IG-live reel in window)." % BRAND)
        return

    vf = item["video_file"]
    media_id = ig_state["posted"][vf]
    video_url = (VIDEO_BASE_URL + "/" + vf) if VIDEO_BASE_URL else None

    if dry:
        reachable = bool(video_url) and video_reachable(video_url)
        mode = "video" if reachable else "teaser"
        T.log("[%s] [dry-run] reel %s (ig media %s)" % (BRAND, item.get("episode", vf), media_id))
        T.log("  mode   : %s%s" % (mode, "" if video_url else " (no VIDEO_BASE_URL)"))
        T.log("  video  : %s" % (video_url if video_url else "(none)"))
        T.log("  text   : %r" % compose(item, mode))
        return

    uid, uname = T.resolve_user(tok)
    T.log("[%s] Threads @%s (id %s)" % (BRAND, uname, uid))

    # Duplicate-post guard (mode-independent): skip if the hook is already up.
    try:
        recent = T.get("%s/threads" % uid, tok, fields="id,text", limit=25).get("data", [])
    except Exception as e:
        sys.exit("[%s] Could not read recent Threads posts (%s); not posting to avoid a duplicate." % (BRAND, e))
    key = dup_key(item)
    for p in recent:
        if key and " ".join((p.get("text") or "").split()).startswith(key):
            th_state["posted"][vf] = p["id"]
            T.save_json(STATE, th_state)
            T.log("[%s] already on Threads (id %s): %s - recorded, not re-posting" % (BRAND, p["id"], item.get("episode", vf)))
            return

    posted_id = None
    mode = None
    # Primary: the real video.
    if video_url and video_reachable(video_url):
        try:
            posted_id = post_video(uid, tok, video_url, compose(item, "video"))
            mode = "video"
        except Exception as e:
            T.log("[%s] video post failed (%s); falling back to teaser+link." % (BRAND, e))
    elif video_url:
        T.log("[%s] video URL not reachable (%s); falling back to teaser+link." % (BRAND, video_url))

    # Fallback: text teaser that links back to the Instagram reel.
    if not posted_id:
        try:
            link = ig_permalink(media_id)
        except Exception as e:
            T.log("[%s] IG permalink not resolvable yet (%s); skipping this pass." % (BRAND, e))
            return
        posted_id = post_teaser(uid, tok, compose(item, "teaser"), link)
        mode = "teaser"

    th_state["posted"][vf] = posted_id
    T.save_json(STATE, th_state)
    T.log("[%s]   published Threads %s id=%s" % (BRAND, mode, posted_id))


if __name__ == "__main__":
    main()
