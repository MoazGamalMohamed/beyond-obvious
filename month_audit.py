"""Read-only month audit of the daily shorts on Facebook, Instagram, TikTok and
Threads for all four brands, checked against what the platforms ACTUALLY hold.

Posts nothing, changes nothing. For every schedule item whose Chicago date falls
in AUDIT_MONTH (YYYY-MM), per platform the item lists:

  Facebook   the Page video id from the state file, fetched by id: LIVE (published)
             or SCHEDULED (future scheduled_publish_time); MISSING if there is no id
             or the video can't be read.
  Instagram  the account's real media (paged back to the month start), matched by
             caption: LIVE. A due item that isn't there is MISSING; an upcoming item
             is READY when its video file is in the repo (the poster posts it on the
             day), else NOFILE.
  TikTok     the brand's Buffer channel (sent + scheduled posts), matched by caption:
             SENT / SCHEDULED. A due item with neither is MISSING; an upcoming item
             not in Buffer yet is QUEUE (Buffer's Free plan holds 10 scheduled posts,
             so later items rotate in on the daily run) or NOFILE.
  Threads    the brand's Threads posts, matched by the caption's first line: LIVE.
             Threads follows Instagram, so a due item already live on Instagram but
             not on Threads is MISSING; one not yet on Instagram is WAITS-IG.

Env: AUDIT_MONTH, META_TOKEN, THREADS_TOKEN_BO/WL/IZ/FS, BUFFER_API_KEY,
BUFFER_API_KEY_FS. A brand/platform whose token is absent is reported as SKIPPED.
"""
import os
import sys
import json
import subprocess
import datetime
import collections
import urllib.parse

import meta_common as M
import threads_common as T
import buffer_tiktok as B

HERE = os.path.dirname(os.path.abspath(__file__))
MONTH = os.environ.get("AUDIT_MONTH", "") or datetime.date.today().strftime("%Y-%m")
UTC = datetime.timezone.utc

BRANDS = [
    dict(key="BO", name="Beyond Obvious", page="1413650968505167",
         meta="schedule.json", tiktok_sched="schedule.json", vdir="videos",
         fb="state_fb.json", ig="state_ig.json", buffer="state_buffer.json",
         threads="state_threads_bo.json", tt_channel="6b05ee8a8541f09ecb8ffb9b",
         buffer_key="BUFFER_API_KEY", threads_tok="THREADS_TOKEN_BO"),
    dict(key="WL", name="What If Lab", page="1484071088120232",
         meta="schedule_whatiflab.json", tiktok_sched="schedule_whatiflab.json", vdir="videos",
         fb="state_fb_wl.json", ig="state_ig_wl.json", buffer="state_buffer_wl.json",
         threads="state_threads_wl.json", tt_channel="6b061b9c8541f09ecb92ed0c",
         buffer_key="BUFFER_API_KEY", threads_tok="THREADS_TOKEN_WL"),
    dict(key="IZ", name="Idiom Zoo", page="1494526067076336",
         meta="schedule_idiomzoo_meta.json", tiktok_sched="schedule_idiomzoo_launch.json",
         vdir="videos_idiomzoo",
         fb="state_idiomzoo_fb.json", ig="state_idiomzoo_ig.json",
         buffer="state_buffer_idiomzoo.json", threads="state_threads_iz.json",
         tt_channel="6b0780a98541f09ecba75af2",
         buffer_key="BUFFER_API_KEY", threads_tok="THREADS_TOKEN_IZ"),
    dict(key="FS", name="Fi Sabil Al-Ilm", page="1508906655640704",
         meta="schedule_fisabil.json", tiktok_sched="schedule_fisabil.json", vdir="videos_fisabil",
         fb="state_fisabil_fb.json", ig="state_fisabil_ig.json", buffer="state_buffer_fs.json",
         threads="state_threads_fs.json", tt_channel="6b16d0e65ead0a865d46639d",
         buffer_key="BUFFER_API_KEY_FS", threads_tok="THREADS_TOKEN_FS"),
]


def load(name, default):
    try:
        with open(os.path.join(HERE, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def local_date(pub):
    d = datetime.datetime.strptime(pub, "%Y-%m-%dT%H:%M:%SZ")
    return (d - datetime.timedelta(hours=6)).date()  # UTC -> Chicago (CST in Dec/Jan)


def when(pub):
    return datetime.datetime.strptime(pub, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)


def norm(s):
    return " ".join((s or "").split())


def key80(caption):
    return norm(caption)[:80]


def threads_key(item):
    """Start of the hook post_threads.py posts: the item's title, else the caption's
    first paragraph without trailing hashtags (same rule as post_threads.hook)."""
    t = (item.get("title") or "").strip()
    if not t:
        first = (item.get("caption") or "").strip().split("\n\n", 1)[0].split()
        while first and first[-1].startswith("#"):
            first.pop()
        t = " ".join(first)
    return norm(t)[:40]


def month_items(sched_file, platform):
    items = load(sched_file, {}).get("items", [])
    out = []
    for it in items:
        if not it.get("publishAt") or platform not in it.get("platforms", [platform]):
            continue
        if local_date(it["publishAt"]).strftime("%Y-%m") == MONTH:
            out.append(it)
    return sorted(out, key=lambda i: i["publishAt"])


_TREE = None


def in_repo(path):
    """Is this file committed at HEAD? Uses the tree, so it works on a blobless checkout."""
    global _TREE
    if _TREE is None:
        try:
            _TREE = set(subprocess.check_output(
                ["git", "-C", HERE, "ls-tree", "-r", "--name-only", "HEAD"],
                text=True).split("\n"))
        except Exception:
            _TREE = set()
    return path in _TREE or os.path.exists(os.path.join(HERE, path))


def paged(first_path, tok, getter, stop):
    """Follow Graph-style paging.next links until stop(row) is True or pages run out."""
    out, url, pages = [], first_path, 0
    while url and pages < 20:
        pages += 1
        j = getter(url)
        rows = j.get("data", [])
        out += rows
        if not rows or any(stop(r) for r in rows):
            break
        url = (j.get("paging") or {}).get("next")
    return out


def summarize(label, rows):
    counts = {}
    for _, st, _ in rows:
        counts[st] = counts.get(st, 0) + 1
    order = ["LIVE", "SENT", "SCHEDULED", "READY", "QUEUE", "WAITS-IG", "MISSING", "NOFILE"]
    parts = ["%s %d" % (k, counts[k]) for k in order if k in counts]
    parts += ["%s %d" % (k, v) for k, v in counts.items() if k not in order]
    print("  %-9s %3d items: %s" % (label, len(rows), ", ".join(parts) or "-"))
    for ep, st, note in rows:
        if st in ("MISSING", "NOFILE"):
            print("      %-8s %-10s %s" % (st, ep, note))
    return counts


def page_reels(page_id, tok, since):
    """Every reel on the Page (published and scheduled) created on/after `since`."""
    out = paged("%s/video_reels" % page_id, tok,
                lambda u: M.get(u, tok=tok, limit=50,
                                fields="id,description,created_time,scheduled_publish_time,published")
                if not u.startswith("http") else M._req(u),
                lambda r: (r.get("created_time") or "9")[:10] < since.isoformat())
    return [r for r in out if (r.get("created_time") or "")[:10] >= since.isoformat()]


def scheduled_posts(page_id, tok):
    """The Page's scheduled (not yet published) posts, including scheduled reels."""
    out = paged("%s/scheduled_posts" % page_id, tok,
                lambda u: M.get(u, tok=tok, limit=100,
                                fields="id,message,scheduled_publish_time,created_time,"
                                       "attachments{media_type,target{id}}")
                if not u.startswith("http") else M._req(u),
                lambda r: False)
    rows = []
    for r in out:
        att = ((r.get("attachments") or {}).get("data") or [{}])[0]
        rows.append(dict(id=((att.get("target") or {}).get("id")) or r.get("id"), post_id=r.get("id"),
                         description=r.get("message") or "", published=False,
                         scheduled_publish_time=r.get("scheduled_publish_time"),
                         created_time=r.get("created_time"), media=att.get("media_type")))
    return rows


def audit_fb(b, now, tok):
    items = month_items(b["meta"], "fb")
    state = load(b["fb"], {}).get("posted", {})
    since = datetime.date.fromisoformat(MONTH + "-01") - datetime.timedelta(days=40)
    try:
        reels = page_reels(b["page"], tok, since)
    except Exception as e:
        reels = None
        print("  (could not list the Page's reels: %s)" % str(e)[:150])
    try:
        sp = scheduled_posts(b["page"], tok)
        print("  (Page has %d scheduled post(s))" % len(sp))
        # Dec 20: every scheduled post on the Page, mapped back to its state record, so held
        # shorts that are still scheduled, orphans, and days over the brand's cap show up
        held = set(h if isinstance(h, str) else h.get("episode", "") for h in (load(b["meta"], {}).get("held") or []))
        by_id = {str(v): k.replace(".mp4", "") for k, v in state.items()}
        perday = collections.defaultdict(list)
        for r in sp:
            ep = by_id.get(str(r["id"])) or by_id.get(str(r.get("post_id"))) or "?"
            when = r.get("scheduled_publish_time")
            try:
                when = datetime.datetime.fromtimestamp(int(when), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
            except (TypeError, ValueError):
                when = str(when)
            perday[when[:10]].append(ep)
            print("      SCHED %s %s reel %s created %s" % (when, ep, r["id"], r.get("created_time")))
            if ep in held:
                print("      HELD-SCHEDULED %-8s reel %s goes live %s although the short is held" % (ep, r["id"], when))
            elif ep == "?":
                print("      ORPHAN-SCHEDULED reel %s at %s: %s" % (r["id"], when, norm(r.get("description"))[:60]))
        for d in sorted(perday):
            print("      scheduled %s: %d %s" % (d, len(perday[d]), " ".join(sorted(perday[d]))))
        reels = (reels or []) + sp
    except Exception as e:
        print("  (could not list scheduled posts: %s)" % str(e)[:200])
    if reels is not None:
        tracked = set(str(v) for v in state.values())
        print("  (Page holds %d reel(s) created since %s)" % (len(reels), since))
        for it in items:
            k = key80(it.get("caption"))
            hits = [r for r in reels if k and norm(r.get("description")).startswith(k)]
            ids = [str(r["id"]) for r in hits]
            sid = str(state.get(it["video_file"]) or "")
            if len(hits) > 1:
                print("      DUPLICATE  %-8s %d reels on the Page: %s (state %s)" % (
                    it["episode"], len(hits), " ".join(
                        "%s[%s]" % (r["id"], r.get("scheduled_publish_time") or r.get("created_time")) for r in hits),
                    sid or "-"))
            elif hits and ids[0] != sid:
                print("      UNTRACKED  %-8s Page reel %s sched=%s published=%s (state %s)" % (
                    it["episode"], ids[0], hits[0].get("scheduled_publish_time"), hits[0].get("published"),
                    sid or "-"))
    rows = []
    for it in items:
        vid = state.get(it["video_file"])
        if not vid:
            rows.append((it["episode"], "MISSING", "no Page video id (%s)" % it["publishAt"]))
            continue
        try:
            r = M.get(str(vid), tok=tok, fields="id,published,scheduled_publish_time")
        except Exception as e:
            rows.append((it["episode"], "MISSING", "id %s unreadable: %s" % (vid, str(e)[:120])))
            continue
        sp = r.get("scheduled_publish_time")
        ts = None
        if sp:
            try:
                ts = int(sp)
            except (TypeError, ValueError):
                try:
                    ts = int(datetime.datetime.strptime(str(sp), "%Y-%m-%dT%H:%M:%S%z").timestamp())
                except Exception:
                    ts = None
        if ts and ts > now.timestamp():
            off = abs(ts - when(it["publishAt"]).timestamp())
            rows.append((it["episode"], "SCHEDULED",
                         "" if off < 3600 else "scheduled %s, slot %s" % (
                             datetime.datetime.fromtimestamp(ts, UTC).isoformat(), it["publishAt"])))
        elif r.get("published") is True or (ts and ts <= now.timestamp()):
            rows.append((it["episode"], "LIVE", ""))
        else:
            rows.append((it["episode"], "MISSING", "id %s neither published nor scheduled" % vid))
    return summarize("Facebook", rows)


def audit_ig(b, now, page_tok, ig_id, month_start):
    items = month_items(b["meta"], "ig")
    media = paged("%s/media" % ig_id, page_tok,
                  lambda u: M.get(u, tok=page_tok, fields="id,caption,timestamp", limit=50)
                  if not u.startswith("http") else M._req(u),
                  lambda r: (r.get("timestamp") or "9")[:10] < (month_start - datetime.timedelta(days=3)).isoformat())
    caps = [norm(m.get("caption")) for m in media]
    rows, live_eps = [], set()
    for it in items:
        k = key80(it.get("caption"))
        if k and any(k in c for c in caps):
            rows.append((it["episode"], "LIVE", "")); live_eps.add(it["episode"])
        elif when(it["publishAt"]) <= now:
            rows.append((it["episode"], "MISSING", "due %s, not on Instagram" % it["publishAt"]))
        elif in_repo("%s/%s" % (b["vdir"], it["video_file"])):
            rows.append((it["episode"], "READY", ""))
        else:
            rows.append((it["episode"], "NOFILE", "%s/%s not in repo" % (b["vdir"], it["video_file"])))
    return summarize("Instagram", rows), live_eps


def buffer_posts(key, channel_id, start, end):
    ch = next((c for c in B.channels(key) if c.get("id") == channel_id), None)
    if ch is None:
        raise RuntimeError("Buffer channel %s not found on this key" % channel_id)
    out, cursor = [], None
    for _ in range(12):
        after = (", after: %s" % B.gstr(cursor)) if cursor else ""
        q = ("query { posts(first: 50%s, input: { organizationId: %s, filter: { "
             "channelIds: [%s], dueAt: { start: %s, end: %s } } }) { "
             "pageInfo { hasNextPage endCursor } edges { node { id status dueAt text } } } }"
             % (after, B.gstr(ch["org"]), B.gstr(channel_id), B.gstr(start), B.gstr(end)))
        st, j = B.gql(key, q)
        posts = ((j.get("data") or {}).get("posts")) or {}
        if posts.get("edges") is None:
            raise RuntimeError("Buffer posts query failed (HTTP %s): %s" % (st, str(j)[:200]))
        out += [e["node"] for e in posts["edges"]]
        pi = posts.get("pageInfo") or {}
        if not pi.get("hasNextPage") or not pi.get("endCursor"):
            break
        cursor = pi["endCursor"]
    return out


def audit_tiktok(b, now, month_start, month_end):
    key = os.environ.get(b["buffer_key"], "").strip()
    if not key:
        print("  TikTok    SKIPPED (no %s)" % b["buffer_key"]); return {}
    items = month_items(b["tiktok_sched"], "tiktok")
    start = (month_start - datetime.timedelta(days=2)).isoformat() + "T00:00:00Z"
    end = (month_end + datetime.timedelta(days=2)).isoformat() + "T00:00:00Z"
    try:
        posts = buffer_posts(key, b["tt_channel"], start, end)
    except Exception as e:
        print("  TikTok    ERROR %s" % str(e)[:200]); return {}
    rows = []
    for it in items:
        k = B.caption_key(it.get("caption", ""))
        hit = next((p for p in posts if k and k in (p.get("text") or "")), None)
        if hit and (hit.get("status") or "").lower() == "sent":
            rows.append((it["episode"], "SENT", ""))
        elif hit:
            rows.append((it["episode"], "SCHEDULED" if (hit.get("status") or "").lower() == "scheduled"
                         else (hit.get("status") or "?").upper(), ""))
        elif when(it["publishAt"]) <= now:
            rows.append((it["episode"], "MISSING", "due %s, not sent on TikTok" % it["publishAt"]))
        elif in_repo("%s/%s" % (b["vdir"], it["video_file"])):
            rows.append((it["episode"], "QUEUE", ""))
        else:
            rows.append((it["episode"], "NOFILE", "%s/%s not in repo" % (b["vdir"], it["video_file"])))
    n_sched = sum(1 for p in posts if (p.get("status") or "").lower() == "scheduled")
    print("  (Buffer holds %d scheduled post(s) on this channel now)" % n_sched)
    return summarize("TikTok", rows)


def audit_threads(b, now, month_start, ig_live):
    tok = T.clean_token(os.environ.get(b["threads_tok"], ""))
    if not tok:
        print("  Threads   SKIPPED (no %s)" % b["threads_tok"]); return {}
    items = month_items(b["meta"], "threads")
    try:
        uid, uname = T.resolve_user(tok)
        posts, after = [], None
        for _ in range(10):
            params = dict(fields="id,text,timestamp,media_type", limit=100)
            if after:
                params["after"] = after
            j = T.get("%s/threads" % uid, tok, **params)
            rows = j.get("data", [])
            posts += rows
            if not rows or min((r.get("timestamp") or "9") for r in rows)[:10] < (
                    month_start - datetime.timedelta(days=3)).isoformat():
                break
            after = ((j.get("paging") or {}).get("cursors") or {}).get("after")
            if not after:
                break
    except Exception as e:
        print("  Threads   ERROR %s" % str(e)[:200]); return {}
    texts = [norm(p.get("text")) for p in posts]
    month_posts = [p for p in posts if (p.get("timestamp") or "")[:7] == MONTH]
    print("  (@%s has %d Threads post(s) dated %s)" % (uname, len(month_posts), MONTH))
    rows = []
    for it in items:
        k = threads_key(it)
        if k and any(k in t for t in texts):
            rows.append((it["episode"], "LIVE", ""))
        elif when(it["publishAt"]) > now:
            rows.append((it["episode"], "WAITS-IG", ""))
        elif it["episode"] in ig_live:
            rows.append((it["episode"], "MISSING", "live on Instagram, not on Threads"))
        else:
            rows.append((it["episode"], "WAITS-IG", "not on Instagram yet"))
    return summarize("Threads", rows)


def main():
    now = datetime.datetime.now(UTC)
    y, m = map(int, MONTH.split("-"))
    month_start = datetime.date(y, m, 1)
    month_end = (datetime.date(y + (m == 12), (m % 12) + 1, 1) - datetime.timedelta(days=1))
    print("MONTH AUDIT %s (read-only) at %s" % (MONTH, now.strftime("%Y-%m-%d %H:%MZ")))
    only = [k.strip().upper() for k in os.environ.get("AUDIT_BRANDS", "").split(",") if k.strip()]
    have_meta = bool(os.environ.get("META_TOKEN", "").strip())
    for b in BRANDS:
        if only and b["key"] not in only:
            continue
        print("\n=== %s (%s) ===" % (b["name"], b["key"]))
        sched = load(b["meta"], {})
        held = sched.get("held") or []
        if held:
            print("  (%d short(s) under \"held\", never posted until verified: %s)"
                  % (len(held), " ".join(h if isinstance(h, str) else h.get("episode", "?") for h in held)))
        ig_live = set()
        if have_meta:
            try:
                os.environ["META_PAGE_ID"] = b["page"]
                pid, pname, ptok, ig = M.resolve()
                audit_fb(b, now, ptok)
                if ig:
                    _, ig_live = audit_ig(b, now, ptok, ig, month_start)
                else:
                    print("  Instagram ERROR: no Instagram account linked to Page %s" % pid)
            except SystemExit as e:
                print("  Meta ERROR %s" % e)
            except Exception as e:
                print("  Meta ERROR %s" % str(e)[:200])
        else:
            print("  Facebook/Instagram SKIPPED (no META_TOKEN)")
        audit_tiktok(b, now, month_start, month_end)
        audit_threads(b, now, month_start, ig_live)


if __name__ == "__main__":
    main()
