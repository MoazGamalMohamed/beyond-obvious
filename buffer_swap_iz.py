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

Env:  BUFFER_API_KEY (secret), MODE = check | swap,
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


def main():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("BUFFER_API_KEY not set")
    mode = os.environ.get("MODE", "check").strip()
    base = os.environ.get("VIDEO_BASE_URL", "").strip()
    dates = [d.strip() for d in os.environ.get("SWAP_DATES", "").split(",") if d.strip()]
    if mode not in ("check", "swap") or not base or not dates:
        sys.exit("need MODE check|swap, VIDEO_BASE_URL and SWAP_DATES")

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
    B.log("done: %d post(s) %s" % (done, "swapped" if mode == "swap" else "(check only)"))


if __name__ == "__main__":
    main()
