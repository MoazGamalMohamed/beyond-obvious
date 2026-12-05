"""Idiom Zoo ONLY: swap the video on already-queued Buffer TikTok posts.

Buffer copies a video when a post is created, so replacing a file on main does
not change a post that is already queued. This script edits the queued post in
place (Buffer `editPost` with a new `assets` list): the post keeps its day, time
and text, and only the video is replaced by the current file on main. Nothing is
deleted and nothing new is created. Running it again is harmless.

Safety:
  * Works only on the Idiom Zoo Buffer TikTok channel (pinned id below); any
    other channel id makes it exit.
  * Touches only posts that are still scheduled (never a sent post), whose UTC
    date is in SWAP_DATES, and whose text names that day's idiom.
  * MODE=check (default) lists what it would do and changes nothing.

MODE=remove-misfiled deletes, from the Idiom Zoo channel only, queued posts that
belong to another brand: the post id is recorded in Beyond Obvious's or What If
Lab's own Buffer state (state_buffer.json / state_buffer_wl.json), or its video is
a BO-/WL- file from those brands' videos/ folder; and its video never comes from
videos_idiomzoo/. Those brands' jobs then re-create them on
their own channels. Nothing of Idiom Zoo's is touched.

Env:  BUFFER_API_KEY (secret), MODE = check | swap | remove-misfiled,
      SWAP_DATES = comma list of UTC dates, e.g. 2026-12-02,2026-12-03
      VIDEO_BASE_URL = public base URL of videos_idiomzoo/
"""
import os
import re
import sys
import json

import buffer_tiktok as B

IZ_CHANNEL = "6b0780a98541f09ecba75af2"
HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, "schedule_idiomzoo_launch.json")
STOP = {"the", "a", "an", "of", "and", "to", "in", "on", "up", "your", "it", "be"}


def posts_with_assets(key, org_id, dates):
    """All posts on the IZ channel due within the given UTC dates (any status),
    read page by page with a dueAt window so nothing is cut off at 50."""
    start, end = min(dates) + "T00:00:00Z", max(dates) + "T23:59:59Z"
    out, after = [], None
    for _ in range(20):
        q = ("query { posts(first: 50%s, input: { organizationId: %s, filter: { channelIds: [%s], "
             "dueAt: { start: %s, end: %s } }, sort: [{ field: dueAt, direction: asc }] }) { "
             "edges { node { id status dueAt text assets { ... on VideoAsset { source } } } } "
             "pageInfo { hasNextPage endCursor } } }"
             % ((", after: %s" % B.gstr(after)) if after else "", B.gstr(org_id), B.gstr(IZ_CHANNEL),
                B.gstr(start), B.gstr(end)))
        st, j = B.gql(key, q)
        res = (j.get("data") or {}).get("posts") or {}
        if res.get("edges") is None:
            sys.exit("could not list posts (HTTP %s): %s" % (st, str(j)[:400]))
        out += [e["node"] for e in res["edges"]]
        pi = res.get("pageInfo") or {}
        if not pi.get("hasNextPage"):
            break
        after = pi.get("endCursor")
    return out


def idiom_words(video_file):
    words = os.path.splitext(video_file)[0].split("_")
    return [w for w in words if w not in STOP] or words


def edit_video(key, post_id, url):
    q = ("mutation { editPost(input: { id: %s, assets: [{ video: { url: %s, "
         "metadata: { thumbnailOffset: 1500 } } }] }) { "
         "... on PostActionSuccess { post { id dueAt status } } "
         "... on MutationError { message } } }" % (B.gstr(post_id), B.gstr(url)))
    st, j = B.gql(key, q)
    res = (j.get("data") or {}).get("editPost") or {}
    post = res.get("post")
    return post, (res.get("message") or (None if post else "HTTP %s: %s" % (st, j)))


def other_brand_ids():
    ids = {}
    for f, brand in (("state_buffer.json", "Beyond Obvious"), ("state_buffer_wl.json", "What If Lab")):
        path = os.path.join(HERE, f)
        if os.path.exists(path):
            for k, v in json.load(open(path)).get("posted", {}).items():
                if isinstance(v, dict) and v.get("buffer_post_id"):
                    ids[v["buffer_post_id"]] = (brand, v.get("episode") or k)
    return ids


def delete_post(key, post_id):
    q = ("mutation { deletePost(input: { id: %s }) { ... on DeletePostSuccess { id } "
         "... on MutationError { message } } }" % B.gstr(post_id))
    st, j = B.gql(key, q)
    res = (j.get("data") or {}).get("deletePost") or {}
    return res.get("id"), (res.get("message") or (None if res.get("id") else "HTTP %s: %s" % (st, j)))


def main():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("BUFFER_API_KEY not set")
    mode = os.environ.get("MODE", "check").strip()
    base = os.environ.get("VIDEO_BASE_URL", "").strip()
    dates = [d.strip() for d in os.environ.get("SWAP_DATES", "").split(",") if d.strip()]
    if mode not in ("check", "swap", "remove-misfiled") or not base or not dates:
        sys.exit("need MODE check|swap|remove-misfiled, VIDEO_BASE_URL and SWAP_DATES")
    foreign = other_brand_ids()

    ch = next((c for c in B.channels(key) if c.get("id") == IZ_CHANNEL), None)
    if ch is None:
        sys.exit("Idiom Zoo TikTok channel not found in this Buffer account; nothing done")
    B.log("channel:", ch.get("name"), ch.get("service"), ch["id"])

    by_date = {}
    for it in json.load(open(SCHEDULE))["items"]:
        by_date[it["publishAt"][:10]] = it

    posts = posts_with_assets(key, ch["org"], dates)
    B.log("posts read:", len(posts))
    done = 0
    for p in sorted(posts, key=lambda p: p.get("dueAt") or ""):
        day = (p.get("dueAt") or "")[:10]
        if day not in dates:
            continue
        src = ",".join(a.get("source", "") for a in (p.get("assets") or []))
        B.log("post", p["id"], p.get("dueAt"), p.get("status"), "|", (p.get("text") or "")[:60].replace("\n", " "),
              "| video:", src[-60:])
        m = re.search(r"/main/videos/[^/]*?((?:BO|WL)-\d{3})[^/]*\.mp4$", src)
        if p["id"] not in foreign and m and "videos_idiomzoo" not in src:
            foreign[p["id"]] = ("Beyond Obvious" if m.group(1).startswith("BO") else "What If Lab", m.group(1))
        if p["id"] in foreign:
            brand, ep = foreign[p["id"]]
            B.log("  NOT Idiom Zoo: this is %s %s (matched by its Buffer state id or video path)" % (brand, ep))
            if mode != "remove-misfiled":
                continue
            if p.get("status") != "scheduled" or "videos_idiomzoo" in src:
                B.log("  keep: not a queued other-brand video"); continue
            gone, err = delete_post(key, p["id"])
            if err:
                B.log("  DELETE FAILED:", err)
            else:
                done += 1
                B.log("  removed from the Idiom Zoo channel:", gone)
            continue
        if mode == "remove-misfiled":
            continue
        it = by_date.get(day)
        if not it:
            B.log("  skip: no Idiom Zoo schedule item on", day); continue
        if p.get("status") != "scheduled":
            B.log("  skip: status", p.get("status")); continue
        text = re.sub(r"[^a-z ]", " ", (p.get("text") or "").lower())
        missing = [w for w in idiom_words(it["video_file"]) if w not in text.split()]
        if missing:
            B.log("  skip: text does not name", it["episode"], "(missing %s)" % missing); continue
        url = base.rstrip("/") + "/" + it["video_file"]
        if mode == "check":
            B.log("  would swap video ->", url); continue
        post, err = edit_video(key, p["id"], url)
        if err:
            B.log("  EDIT FAILED:", err)
        else:
            done += 1
            B.log("  swapped ->", it["video_file"], "| dueAt kept:", post.get("dueAt"), post.get("status"))
    B.log("done: %d post(s) %s" % (done, {"swap": "swapped", "remove-misfiled": "removed"}.get(mode, "(check only)")))


if __name__ == "__main__":
    main()
