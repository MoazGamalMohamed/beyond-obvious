"""Fully hands-free TikTok posting through Buffer's API (free plan).

Why Buffer: TikTok only lets AUDITED apps publish publicly, and its audit needs
an on-screen consent composer that a headless studio cannot show. Buffer is
already an audited TikTok partner, and its API (included on the Free plan) can
publish a video from a public URL. So this job hands today's short to Buffer and
Buffer publishes it to TikTok - no TikTok developer app, no audit, no demo video.

Runs daily. Reads schedule.json and PRE-SCHEDULES every upcoming item inside
Buffer (mode customScheduled, dueAt = the 6 PM slot, automatic publishing), up to
the Free-plan queue size; Buffer then publishes on time by itself. A slot that
has just passed unscheduled is published immediately. Idempotent via
state_buffer.json.

Secrets:  BUFFER_API_KEY            (Buffer -> Settings -> API)
Optional: BUFFER_TIKTOK_CHANNEL_ID  (auto-discovered when unset)
Env:      MODE = post (default) | check | validate | now | withdraw
            check/validate post nothing; now publishes the single earliest
            un-handed schedule item immediately (manual catch-up for a gap).
            withdraw + EPISODES=CODE,CODE deletes those episodes' posts from
            Buffer while they are still only scheduled (never a sent post) and
            records them as withdrawn, with a hash of their video file
            (VIDEO_DIR, default videos/). A withdrawn item is not queued again
            until its video file on main changes; then the next run queues the
            new version (a slot more than 18 h in the past is skipped).
          BUFFER_TOPUP_ONLY_EMPTY = 1  (off by default). When on, post mode skips
            any schedule item whose UTC date already has a Buffer post (any
            status). Use it when another source already fills most days and this
            schedule is only meant to top up the gaps - exactly one post a day,
            no double-posting. The covered-days read is windowed + paged, and if
            it cannot be read post mode hands over nothing (fail-safe).

tiktok_auto.json holds {"start_publishAt": ISO}: items scheduled before it are
treated as already posted by hand and are never sent (prevents duplicates).
It may also hold "hold": true, which makes post and now hand over nothing (check
still reports), so a brand can be fully wired but paused with one switch.
If BUFFER_API_KEY is not set the job exits quietly.
"""
import os
import sys
import json
import hashlib
import datetime
import urllib.request
import urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
# Per-brand overrides (default = Beyond Obvious, so existing runs are unchanged).
SCHEDULE = os.path.join(HERE, os.environ.get("SCHEDULE_FILE", "schedule.json"))
STATE = os.path.join(HERE, os.environ.get("STATE_FILE", "state_buffer.json"))
CONFIG = os.path.join(HERE, os.environ.get("CONFIG_FILE", "tiktok_auto.json"))
API = "https://api.buffer.com"
REPO = os.environ.get("GH_REPO", "MoazGamalMohamed/beyond-obvious")
VIDEO_DIR = os.path.join(HERE, os.environ.get("VIDEO_DIR", "videos"))
# Public, direct, stable video URLs (tried in order if Buffer rejects one).
BASES = [b for b in [
    os.environ.get("VIDEO_BASE_URL", "").strip(),
    "https://raw.githubusercontent.com/%s/main/videos/" % REPO,
    "https://cdn.jsdelivr.net/gh/%s@main/videos/" % REPO,
] if b]

DEFAULT_BOOST = ("\n\nNew science short every day - follow Beyond Obvious."
                 " #fyp #foryou #sciencetok #learnontiktok #stem")
DUE_WINDOW = datetime.timedelta(hours=18)
MAX_QUEUE = 9          # Buffer Free keeps at most 10 scheduled posts per channel
# Opt-in: only hand over an item if its UTC date has no Buffer post yet (top-up).
TOPUP_ONLY_EMPTY = os.environ.get("BUFFER_TOPUP_ONLY_EMPTY", "").strip() in ("1", "true", "yes")
# How far around "now" the top-up looks for already-filled days.
COVER_BACK = datetime.timedelta(days=1)
COVER_FWD = datetime.timedelta(days=40)


def log(*a):
    print(datetime.datetime.now().strftime("%H:%M:%S"), *a, flush=True)


def gql(key, query, variables=None):
    """POST one GraphQL request. Returns (http_status, parsed_json)."""
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(API, data=body, method="POST", headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json",
        "User-Agent": "beyond-obvious-bot"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.getcode(), json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        txt = e.read().decode()[:800]
        try:
            return e.code, json.loads(txt)
        except ValueError:
            return e.code, {"_error": txt}


def gstr(s):
    """A GraphQL string literal (JSON escaping is valid GraphQL; keep UTF-8)."""
    return json.dumps(s, ensure_ascii=False)


def channels(key):
    st, j = gql(key, "query { account { organizations { id name } } }")
    orgs = (((j.get("data") or {}).get("account") or {}).get("organizations")) or []
    if not orgs:
        sys.exit("Buffer: could not read organizations (HTTP %s): %s" % (st, j))
    out = []
    for o in orgs:
        st, j = gql(key, "query($o: OrganizationId!) { channels(input: "
                         "{ organizationId: $o }) { id name service } }", {"o": o["id"]})
        out += [dict(c, org=o["id"]) for c in (((j.get("data") or {}).get("channels")) or [])]
    return out


def queued_posts(key, org_id, channel_id, direction="asc"):
    """Posts Buffer currently holds for the channel: [(dueAt, status, id, text)].
    first:50 sorted by dueAt; used by the check listing (cosmetic). The top-up's
    day detection uses covered_dates(), which is windowed + paged instead."""
    q = ("query { posts(first: 50, input: { organizationId: %s, filter: { channelIds: [%s] }, "
         "sort: [{ field: dueAt, direction: %s }] }) { edges { node { id status dueAt text } } } }"
         % (gstr(org_id), gstr(channel_id), direction))
    st, j = gql(key, q)
    edges = (((j.get("data") or {}).get("posts")) or {}).get("edges")
    if edges is None:
        log("could not list posts (HTTP %s): %s" % (st, str(j)[:400])); return []
    return [(e["node"].get("dueAt"), e["node"].get("status"), e["node"].get("id"),
             e["node"].get("text")) for e in edges]


def all_posts_paged(key, org_id, channel_id):
    """Every post Buffer holds for the channel from 3 days back to 400 days ahead, paged past
    the 50-post cap: [(dueAt, status, id, text)], or None if a page could not be read."""
    now = datetime.datetime.now(datetime.timezone.utc)
    start_iso = (now - datetime.timedelta(days=3)).strftime("%Y-%m-%dT%H:%M:%SZ")
    end_iso = (now + datetime.timedelta(days=400)).strftime("%Y-%m-%dT%H:%M:%SZ")
    out, cursor = [], None
    for _ in range(40):
        after = (", after: %s" % gstr(cursor)) if cursor else ""
        q = ("query { posts(first: 50%s, input: { organizationId: %s, filter: { "
             "channelIds: [%s], dueAt: { start: %s, end: %s } } }) { "
             "pageInfo { hasNextPage endCursor } edges { node { id status dueAt text } } } }"
             % (after, gstr(org_id), gstr(channel_id), gstr(start_iso), gstr(end_iso)))
        st, j = gql(key, q)
        posts = ((j.get("data") or {}).get("posts")) or {}
        edges = posts.get("edges")
        if edges is None:
            log("withdraw: paged listing failed (HTTP %s): %s" % (st, str(j)[:300])); return None
        for e in edges:
            n = e.get("node") or {}
            out.append((n.get("dueAt"), n.get("status"), n.get("id"), n.get("text")))
        pi = posts.get("pageInfo") or {}
        if not pi.get("hasNextPage") or not pi.get("endCursor"):
            return out
        cursor = pi["endCursor"]
    log("withdraw: more than 40 pages of posts; stopping"); return None


def covered_dates(key, channel_id, ignore_ids=()):
    """UTC dates (YYYY-MM-DD) that already have a Buffer post on this channel in
    a window around now (any status). Reads with a dueAt window and cursor
    pagination so the 50-post API cap cannot hide upcoming scheduled days,
    whatever order the API returns. Returns a set on success, or None if the
    channel/posts could not be read (so the caller can refuse to post rather
    than risk a double-post). ignore_ids: Buffer post ids that do not count as
    covering a day (our own extras, see own_extra_ids)."""
    ch = next((c for c in channels(key) if c.get("id") == channel_id), None)
    if ch is None:
        log("top-up: channel", channel_id, "not found while reading existing posts."); return None
    now = datetime.datetime.now(datetime.timezone.utc)
    start_iso = (now - COVER_BACK).strftime("%Y-%m-%dT%H:%M:%SZ")
    end_iso = (now + COVER_FWD).strftime("%Y-%m-%dT%H:%M:%SZ")
    days, cursor, pages = set(), None, 0
    while pages < 12:
        pages += 1
        after = (", after: %s" % gstr(cursor)) if cursor else ""
        q = ("query { posts(first: 50%s, input: { organizationId: %s, filter: { "
             "channelIds: [%s], dueAt: { start: %s, end: %s } } }) { "
             "pageInfo { hasNextPage endCursor } edges { node { id dueAt } } } }"
             % (after, gstr(ch["org"]), gstr(channel_id), gstr(start_iso), gstr(end_iso)))
        st, j = gql(key, q)
        posts = ((j.get("data") or {}).get("posts")) or {}
        edges = posts.get("edges")
        if edges is None:
            log("top-up: covered-days query failed (HTTP %s): %s" % (st, str(j)[:300]))
            return None
        for e in edges:
            node = e.get("node") or {}
            due = node.get("dueAt")
            if due and node.get("id") not in ignore_ids:
                days.add(due[:10])
        pi = posts.get("pageInfo") or {}
        if not pi.get("hasNextPage"):
            break
        cursor = pi.get("endCursor")
        if not cursor:
            break
    log("top-up: channel %s (%s) covered day(s) in [%s..%s]: %s"
        % (ch.get("name"), channel_id, start_iso[:10], end_iso[:10],
           ", ".join(sorted(days)) or "none"))
    return days


def posted_fingerprints(key, channel_id):
    """Caption fingerprints of every post THIS CHANNEL already holds in Buffer
    (any status: draft/scheduled/sent), windowed + paged like covered_dates.

    Returns a list of (text, post_id, dueAt) on success, or None if the posts
    could not be read. This is the live-account dedup guard: before handing a
    schedule item to Buffer, post/now mode checks the item's caption against
    these so a lost or behind state_buffer.json can never cause the same video
    to be posted twice (the duplicate class fixed here). On a read failure the
    caller refuses to post rather than risk a double-post."""
    ch = next((c for c in channels(key) if c.get("id") == channel_id), None)
    if ch is None:
        log("guard: channel", channel_id, "not found while reading existing posts."); return None
    now = datetime.datetime.now(datetime.timezone.utc)
    start_iso = (now - datetime.timedelta(days=60)).strftime("%Y-%m-%dT%H:%M:%SZ")
    end_iso = (now + COVER_FWD).strftime("%Y-%m-%dT%H:%M:%SZ")
    out, cursor, pages = [], None, 0
    while pages < 12:
        pages += 1
        after = (", after: %s" % gstr(cursor)) if cursor else ""
        q = ("query { posts(first: 50%s, input: { organizationId: %s, filter: { "
             "channelIds: [%s], dueAt: { start: %s, end: %s } } }) { "
             "pageInfo { hasNextPage endCursor } edges { node { id dueAt text } } } }"
             % (after, gstr(ch["org"]), gstr(channel_id), gstr(start_iso), gstr(end_iso)))
        st, j = gql(key, q)
        posts = ((j.get("data") or {}).get("posts")) or {}
        edges = posts.get("edges")
        if edges is None:
            log("guard: fingerprint query failed (HTTP %s): %s" % (st, str(j)[:300]))
            return None
        for e in edges:
            n = e.get("node") or {}
            out.append((n.get("text") or "", n.get("id"), n.get("dueAt")))
        pi = posts.get("pageInfo") or {}
        if not pi.get("hasNextPage"):
            break
        cursor = pi.get("endCursor")
        if not cursor:
            break
    return out


def caption_key(caption):
    """A stable, distinctive fingerprint of a schedule item's caption: the first
    line, stripped, capped. Each episode's hook is unique, so this identifies the
    video regardless of the hashtag/boost suffix Buffer stores with it."""
    first = (caption or "").strip().splitlines()
    return (first[0].strip() if first else "")[:80]


def already_in_buffer(item, live):
    """If `item`'s caption already matches a live Buffer post, return that post's
    (id, dueAt); else None. `live` is posted_fingerprints() output."""
    k = caption_key(item.get("caption", ""))
    if not k:
        return None
    for text, pid, due in live:
        if k in (text or ""):
            return (pid, due)
    return None


def tiktok_channel(key):
    cid = os.environ.get("BUFFER_TIKTOK_CHANNEL_ID", "").strip()
    if cid:
        return cid
    # A second brand MUST pin its own channel id, or we could post it to the first
    # (Beyond Obvious) TikTok channel. REQUIRE_CHANNEL_ID=1 forbids auto-discovery.
    if os.environ.get("REQUIRE_CHANNEL_ID", "").strip() in ("1", "true", "yes"):
        sys.exit("Buffer: BUFFER_TIKTOK_CHANNEL_ID is required for this brand but not set "
                 "(refusing to auto-pick a channel). Connect this brand's TikTok in Buffer "
                 "and set its channel id.")
    tt = [c for c in channels(key) if "tiktok" in (c.get("service") or "").lower()]
    if not tt:
        sys.exit("Buffer: no TikTok channel connected yet. Connect TikTok in Buffer first.")
    return tt[0]["id"]


def create_post(key, channel_id, text, video_url, due_at=None, cover_ms=1000):
    """due_at=None publishes now; otherwise Buffer holds it until due_at (UTC ISO).
    cover_ms: the video frame TikTok shows as the cover (a schedule item can set
    "tiktok_cover_ms"; What If Lab puts its designed cover on the first frames)."""
    when = ("mode: customScheduled, dueAt: %s" % gstr(due_at)) if due_at else "mode: shareNow"
    q = ("mutation { createPost(input: { text: %s, channelId: %s, "
         "schedulingType: automatic, %s, "
         "assets: [{ video: { url: %s, metadata: { thumbnailOffset: %d } } }] }) { "
         "... on PostActionSuccess { post { id } } "
         "... on MutationError { message } } }"
         % (gstr(text), gstr(channel_id), when, gstr(video_url), int(cover_ms)))
    st, j = gql(key, q)
    res = (j.get("data") or {}).get("createPost") or {}
    pid = (res.get("post") or {}).get("id")
    return pid, (res.get("message") or (None if pid else "HTTP %s: %s" % (st, j)))


def load(path, default):
    return json.load(open(path)) if os.path.exists(path) else default


def iso(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def video_sha(video_file):
    """sha256 of the local video file, or None if it is not in VIDEO_DIR."""
    path = os.path.join(VIDEO_DIR, video_file)
    if not os.path.isfile(path):
        return None
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def handled(it, state):
    """True if this item must not be handed to Buffer again: it is already there,
    or it was withdrawn and its video file has not changed since."""
    rec = state["posted"].get(it["video_file"])
    if not rec:
        return False
    if rec.get("withdrawn"):
        now_sha = video_sha(it["video_file"])
        if now_sha and now_sha != rec.get("video_sha256"):
            log("withdrawn earlier and its video has changed since - queueing the new version:",
                it["episode"])
            return False
    return True


def delete_post(key, post_id):
    q = ("mutation { deletePost(input: { id: %s }) { ... on DeletePostSuccess { id } "
         "... on MutationError { message } } }" % gstr(post_id))
    st, j = gql(key, q)
    res = (j.get("data") or {}).get("deletePost") or {}
    return res.get("id"), (res.get("message") or (None if res.get("id") else "HTTP %s: %s" % (st, j)))


def is_extra(it):
    """One-off extras (episode ids like IZ-E01, IZ-E02) are deliberate EXTRA posts on
    a day that already has the regular post. The empty-days top-up must not skip
    them, or every extra silently misses TikTok (happened with IZ-E01 on Dec 2).
    Real duplicates are still blocked by the posted-fingerprint guard."""
    ep = str(it.get("episode", ""))
    return "-E" in ep and ep.rsplit("-E", 1)[-1].isdigit()


def own_extra_ids(state):
    """Buffer post ids of the extras this job queued itself (IZ-E04 etc.). An extra
    shares its day with the regular daily post, so it must not make the top-up
    think that day is covered: on Dec 16 the IZ-E04 teaser went into Buffer one
    run before IZ-021, and IZ-021 was then skipped as \"day already has a post\".
    Real duplicates are still blocked by the posted-fingerprint guard."""
    return {v.get("buffer_post_id") for v in state["posted"].values()
            if v.get("buffer_post_id") and is_extra({"episode": v.get("episode", "")})}


def plan(sched, state, start, skip_dates=None):
    """Items still to hand to Buffer: [(publish_time, item, due_at_or_None)].
    Future slots are pre-scheduled inside Buffer (it publishes them on time even
    if this job never runs again); a slot that just passed is published now.
    skip_dates: UTC YYYY-MM-DD dates that already have a post (top-up mode)."""
    skip_dates = skip_dates or set()
    now = datetime.datetime.now(datetime.timezone.utc)
    out = []
    for it in sorted(sched["items"], key=lambda i: i["publishAt"]):
        pub = iso(it["publishAt"])
        if pub < start or handled(it, state):
            continue
        if "tiktok" not in it.get("platforms", ["tiktok"]):
            continue  # this item is not meant for TikTok
        if it["publishAt"][:10] in skip_dates:
            if is_extra(it):
                log("top-up: keep extra despite day already having a post:", it["episode"], it["publishAt"])
            else:
                log("top-up: skip (day already has a Buffer post):", it["episode"], it["publishAt"])
                continue
        if pub > now + datetime.timedelta(minutes=10):
            out.append((pub, it, pub.strftime("%Y-%m-%dT%H:%M:%S.000Z")))
        elif (now - pub) <= DUE_WINDOW:
            out.append((pub, it, None))
        else:
            log("missed slot, not posting late:", it["episode"], it["publishAt"])
    return out[:MAX_QUEUE]


def earliest_unhanded(sched, state, start):
    """The single earliest schedule item (by publishAt) at/after `start` that has
    not yet been handed to Buffer (not in state["posted"]). Used by `now` mode to
    publish exactly the one real gap. Returns the item dict or None."""
    for it in sorted(sched["items"], key=lambda i: i["publishAt"]):
        if iso(it["publishAt"]) < start or handled(it, state):
            continue
        if "tiktok" not in it.get("platforms", ["tiktok"]):
            continue  # this item is not meant for TikTok
        return it
    return None


def main():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        log("Buffer not configured yet (no BUFFER_API_KEY) - skipping."); return
    mode = (os.environ.get("MODE") or "post").strip()
    cfg = load(CONFIG, {})
    start = iso(cfg.get("start_publishAt", "2026-12-16T12:00:00Z"))
    held = bool(cfg.get("hold"))
    if held and mode in ("post", "now"):
        log("ON HOLD (%s has \"hold\": true) - handing nothing to Buffer." % os.path.basename(CONFIG))
        return
    sched = load(SCHEDULE, {"items": []})
    boost = sched.get("_boost", DEFAULT_BOOST)
    state = load(STATE, {"posted": {}})

    if mode == "check":
        chs = channels(key)
        for c in chs:
            log("channel:", c.get("service"), "|", c.get("name"), "| id:", c.get("id"))
        tt = [c for c in chs if "tiktok" in (c.get("service") or "").lower()]
        log("TikTok connected:", "YES" if tt else "NO - connect TikTok in Buffer")
        log("auto-posting starts with items scheduled at/after", start.isoformat())
        if held:
            log("ON HOLD: post/now hand nothing to Buffer until %s says \"hold\": false"
                % os.path.basename(CONFIG))
        skip = set()
        if TOPUP_ONLY_EMPTY:
            cid = os.environ.get("BUFFER_TIKTOK_CHANNEL_ID", "").strip()
            if cid:
                got = covered_dates(key, cid, own_extra_ids(state))
                if got is None:
                    log("top-up mode ON: could NOT read existing posts (post mode would refuse)")
                else:
                    skip = got
                    log("top-up mode ON: %d day(s) already have a Buffer post" % len(skip))
        todo = plan(sched, state, start, skip_dates=skip)
        wd = [v.get("episode") or k for k, v in state["posted"].items() if v.get("withdrawn")]
        log("already handed to Buffer:", len(state["posted"]) - len(wd), "| still to hand over:", len(todo))
        if wd:
            log("withdrawn (re-queued only once their video changes on main):", ", ".join(sorted(wd)))
        for pub, it, due in todo:
            log("  pending:", it["episode"], it["publishAt"])
        ours = {v.get("buffer_post_id"): v.get("episode") for v in state["posted"].values()}
        for c in tt:
            for due, status, pid, text in queued_posts(key, c["org"], c["id"]):
                snippet = (text or "").strip().splitlines()
                snippet = (snippet[0] if snippet else "")[:55]
                log("  in Buffer [%s]:" % (c.get("name") or c.get("id")), due, "|", status,
                    "|", ours.get(pid, "(not from this job)"), "|", snippet)
        return

    if mode == "now":
        # Manual catch-up: publish the SINGLE earliest schedule item not yet
        # handed to Buffer, immediately (mode shareNow), ignoring the top-up/date
        # and future-slot gating that post mode applies. It only ever touches an
        # item that is NOT already in Buffer (not in state["posted"]), so it can
        # never double-post one Buffer still holds. Use it to fill a real gap on
        # the spot - e.g. a day whose scheduled post was skipped.
        gap = earliest_unhanded(sched, state, start)
        if gap is None:
            log("now: no un-handed episode at/after start - nothing to publish."); return
        cid = tiktok_channel(key)
        # Dedup guard: never re-post a video whose caption is already in Buffer,
        # even if state_buffer.json lost the record. Reconcile state and stop.
        live = posted_fingerprints(key, cid)
        if live is None:
            log("now: could not read the live Buffer posts for the channel; refusing to "
                "publish to avoid a duplicate. Re-run once Buffer is reachable."); return
        dup = already_in_buffer(gap, live)
        if dup:
            log("now: dedup guard - %s is ALREADY in Buffer (post %s, %s); recording in state, "
                "not re-posting." % (gap["episode"], dup[0], dup[1]))
            state["posted"][gap["video_file"]] = {"buffer_post_id": dup[0],
                                                  "episode": gap["episode"], "dueAt": dup[1] or "unknown"}
            json.dump(state, open(STATE, "w"), indent=1)
            return
        text = gap["caption"] + boost
        pid, err = None, None
        for base in BASES:
            url = base + gap["video_file"]
            log("publishing NOW (catch-up):", gap["episode"], "|", url)
            pid, err = create_post(key, cid, text, url, None)
            if pid:
                break
            log("  Buffer said:", err)
        if not pid:
            sys.exit("Buffer refused (now): %s: %s" % (gap["episode"], err))
        state["posted"][gap["video_file"]] = {"buffer_post_id": pid,
                                              "episode": gap["episode"], "dueAt": "now"}
        json.dump(state, open(STATE, "w"), indent=1)
        log("  ok - published now, Buffer post", pid)
        return

    if mode == "withdraw":
        eps = [e.strip() for e in os.environ.get("EPISODES", "").split(",") if e.strip()]
        if not eps:
            sys.exit("withdraw: set EPISODES, e.g. FS-A02,FS-B17")
        cid = tiktok_channel(key)
        ch = next((c for c in channels(key) if c.get("id") == cid), None)
        if ch is None:
            sys.exit("withdraw: channel %s is not in this Buffer account; nothing done" % cid)
        listed = queued_posts(key, ch["org"], cid)
        if len(listed) >= 50:
            # the plain listing stops at 50: read every post instead (dueAt window + cursor paging,
            # like covered_dates), so withdraw still sees each post's real status
            listed = all_posts_paged(key, ch["org"], cid)
            if listed is None:
                sys.exit("withdraw: could not page through the channel's posts; nothing done")
        live = {pid: status for due, status, pid, text in listed}
        by_ep = {it["episode"]: it for it in sched["items"]}
        by_ep.update({it["episode"]: it for it in sched.get("held", []) if isinstance(it, dict)
                      and it.get("episode") and it.get("video_file")})
        failed = []
        for ep in eps:
            it = by_ep.get(ep)
            vf = it["video_file"] if it else next(
                (k for k, v in state["posted"].items() if v.get("episode") == ep), None)
            if not vf:
                failed.append("%s: not in the schedule or the state" % ep); continue
            rec = state["posted"].get(vf) or {}
            if rec.get("withdrawn"):
                log("withdraw: %s was already withdrawn on %s" % (ep, rec["withdrawn"])); continue
            pid = rec.get("buffer_post_id")
            if pid and pid in live:
                if live[pid] != "scheduled":
                    failed.append("%s: Buffer post %s has status %s; only a scheduled post is deleted"
                                  % (ep, pid, live[pid])); continue
                gone, err = delete_post(key, pid)
                if err:
                    failed.append("%s: delete of %s failed: %s" % (ep, pid, err)); continue
                log("withdraw: deleted %s's scheduled Buffer post %s" % (ep, pid))
            elif pid:
                log("withdraw: %s's Buffer post %s is no longer in Buffer" % (ep, pid))
            else:
                log("withdraw: %s was not in Buffer yet; blocking it from being queued" % ep)
            state["posted"][vf] = {"episode": ep, "withdrawn": datetime.datetime.now(
                datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "video_sha256": video_sha(vf),
                "removed_buffer_post_id": pid, "dueAt": rec.get("dueAt")}
            json.dump(state, open(STATE, "w"), indent=1)
        left = {pid for _, _, pid, _ in queued_posts(key, ch["org"], cid)}
        for v in state["posted"].values():
            if v.get("withdrawn") and v.get("removed_buffer_post_id") in left:
                failed.append("%s: post %s still listed after delete"
                              % (v["episode"], v["removed_buffer_post_id"]))
        if failed:
            sys.exit("withdraw problems: " + " | ".join(failed))
        log("withdraw: done; confirmed gone from Buffer:", ", ".join(eps))
        return

    if mode == "validate":
        # Schema check with no side effects: a channel id that is not ours can
        # never publish. "Channel not found"-style reply = request shape is valid;
        # a GraphQL "errors" reply = the shape needs fixing.
        for due in (None, "2027-01-01T00:00:00.000Z"):
            pid, err = create_post(key, "000000000000000000000000", "validation only",
                                   BASES[0] + "02_Thu-Nov26_BO-001.mp4", due)
            log("validate (%s):" % ("scheduled" if due else "now"),
                "UNEXPECTED post %s" % pid if pid else err)
        return

    # ---- post mode ----
    if TOPUP_ONLY_EMPTY:
        cid = tiktok_channel(key)
        skip = covered_dates(key, cid, own_extra_ids(state))
        if skip is None:
            log("top-up: could not read existing Buffer posts for the channel; refusing to "
                "hand over anything to avoid double-posting. Re-run once Buffer is reachable.")
            return
        log("top-up mode ON: %d day(s) already have a Buffer post - filling only gaps" % len(skip))
        todo = plan(sched, state, start, skip_dates=skip)
    else:
        cid = None
        todo = plan(sched, state, start)
    if not todo:
        log("Nothing new to hand to Buffer."); return
    if cid is None:
        cid = tiktok_channel(key)
    # Dedup guard (always on): read every post the channel already holds in
    # Buffer and never hand over a video whose caption is already there, even if
    # state_buffer.json was reset, lost, or a previous run's state-save failed.
    # This is the live-account reconcile that makes a double-post impossible. If
    # the read fails we refuse to post rather than risk a duplicate.
    live = posted_fingerprints(key, cid)
    if live is None:
        log("guard: could not read the channel's existing Buffer posts; refusing to hand over "
            "anything to avoid a duplicate. Re-run once Buffer is reachable."); return
    failed = []
    for pub, it, due in todo:
        dup = already_in_buffer(it, live)
        if dup:
            log("guard: %s is ALREADY in Buffer (post %s, %s) - reconciling state, not re-posting."
                % (it["episode"], dup[0], dup[1]))
            state["posted"][it["video_file"]] = {"buffer_post_id": dup[0], "episode": it["episode"],
                                                 "dueAt": dup[1] or "unknown"}
            json.dump(state, open(STATE, "w"), indent=1)
            continue
        text = it["caption"] + boost
        pid, err = None, None
        for base in BASES:
            url = base + it["video_file"]
            log(("scheduling %s for %s" % (it["episode"], due)) if due else
                ("publishing %s now" % it["episode"]), "|", url)
            pid, err = create_post(key, cid, text, url, due, cover_ms=it.get("tiktok_cover_ms", 1000))
            if pid or "limit" in (err or "").lower():
                break
            log("  Buffer said:", err)
        if not pid and "limit" in (err or "").lower():
            log("  Buffer queue is full (%s) - the rest go in on a later run." % err)
            break
        if not pid:
            failed.append("%s: %s" % (it["episode"], err)); continue
        state["posted"][it["video_file"]] = {"buffer_post_id": pid, "episode": it["episode"],
                                             "dueAt": due or "now"}
        json.dump(state, open(STATE, "w"), indent=1)
        # keep the in-memory guard current so two items in one run can't collide
        live.append((text, pid, due or "now"))
        log("  ok - Buffer post", pid)
    if failed:
        sys.exit("Buffer refused: " + " | ".join(failed))


if __name__ == "__main__":
    main()
