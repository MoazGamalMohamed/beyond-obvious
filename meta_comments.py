"""Comment handling for the Facebook Pages and Instagram accounts of all 3 brands.

  python meta_comments.py sweep [DAYS]   read-only. Lists every comment from the
                                         last DAYS (default 14) that the brand has
                                         not answered yet, on FB and IG.
  python meta_comments.py first [DAYS]   posts the brand's engagement comment
                                         (engage.py) on every FB reel / IG post of
                                         the last DAYS (default 3) that has no
                                         comment from the brand yet.
  python meta_comments.py audit          read-only profile check (bio, links,
                                         category, picture) for all brands.
  python meta_comments.py reply          posts the replies given in the REPLIES
                                         env var (JSON list of
                                         {"brand","platform","comment_id","message"}).

Safety:
- A reply is only sent if that comment id shows up in a FRESH sweep of that same
  brand + platform and is still unanswered. So a reply can never land on another
  brand's account and the same comment can never be answered twice.
- Each brand is reached with its own Page token (from the user token's
  me/accounts), never another brand's.
"""
import os
import sys
import json
import datetime
import meta_common as M
import engage

BRANDS = {  # brand key -> Facebook Page id (the IG account is the one linked to it)
    "BO": "1413650968505167",   # Beyond Obvious
    "WL": "1484071088120232",   # What If Lab
    "IZ": "1494526067076336",   # Idiom Zoo
    "FS": "1508906655640704",   # Fi Sabil Al-Ilm (Arabic, Egyptian dialect replies)
}
NEEDED = ["pages_read_engagement", "pages_read_user_content", "pages_manage_engagement",
          "instagram_basic", "instagram_manage_comments"]


def scopes():
    d = M.get("debug_token", input_token=M.token()).get("data", {})
    have = set(d.get("scopes") or [])
    print("TOKEN SCOPES:", ", ".join(sorted(have)) or "(none reported)")
    miss = [s for s in NEEDED if s not in have]
    print("MISSING FOR COMMENTS:", ", ".join(miss) if miss else "none")
    return have


def pages():
    """brand -> (page_id, page_name, page_token, ig_id, ig_username)."""
    tok = M.token()
    accts = M.get("me/accounts", tok=tok, fields="id,name,access_token,"
                  "instagram_business_account{id,username}", limit=50).get("data", [])
    out = {}
    for b, pid in BRANDS.items():
        a = next((x for x in accts if x["id"] == pid), None)
        if not a:
            print("WARN %s: Page %s not visible to this token" % (b, pid))
            continue
        ig = a.get("instagram_business_account") or {}
        out[b] = (pid, a["name"], a["access_token"], ig.get("id"), ig.get("username"))
    return out


def _since(days):
    return datetime.datetime.utcnow() - datetime.timedelta(days=days)


def _ts(s):  # '2026-12-05T06:57:17+0000'
    return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")


def fb_pending(pid, ptok, days):
    """Unanswered top-level comments on the Page's posts + reels."""
    cutoff, seen, out = _since(days), set(), []
    cf = "comments.limit(50){id,message,created_time,from{id,name},comments.limit(25){from{id}}}"
    sources = [("%s/published_posts" % pid, "id,message,created_time," + cf),
               ("%s/video_reels" % pid, "id,description,created_time," + cf)]
    for path, fields in sources:
        try:
            items = M.get(path, tok=ptok, fields=fields, limit=50).get("data", [])
        except Exception as e:
            print("  FB read %s failed: %s" % (path.split("/")[1], e))
            continue
        for p in items:
            title = (p.get("message") or p.get("description") or "").split("\n")[0][:70]
            for c in (p.get("comments") or {}).get("data", []):
                if c["id"] in seen:
                    continue
                seen.add(c["id"])
                frm = c.get("from") or {}
                if frm.get("id") == pid or _ts(c["created_time"]) < cutoff:
                    continue  # our own comment, or too old
                answered = any((r.get("from") or {}).get("id") == pid
                               for r in (c.get("comments") or {}).get("data", []))
                if not answered:
                    out.append({"comment_id": c["id"], "author": frm.get("name", "?"),
                                "text": c.get("message", ""), "on": title,
                                "when": c["created_time"][:16]})
    return out


def ig_pending(ig_id, ig_user, ptok, days):
    """Unanswered top-level comments on the IG account's recent media."""
    cutoff, out = _since(days), []
    try:
        media = M.get("%s/media" % ig_id, tok=ptok, limit=50,
                      fields="id,caption,timestamp,comments_count,comments.limit(50)"
                             "{id,text,username,timestamp,replies{username}}").get("data", [])
    except Exception as e:
        print("  IG read failed: %s" % e)
        return out
    for m in media:
        title = (m.get("caption") or "").split("\n")[0][:70]
        for c in (m.get("comments") or {}).get("data", []):
            if c.get("username") == ig_user or _ts(c["timestamp"]) < cutoff:
                continue
            answered = any(r.get("username") == ig_user
                           for r in (c.get("replies") or {}).get("data", []))
            if not answered:
                out.append({"comment_id": c["id"], "author": c.get("username", "?"),
                            "text": c.get("text", ""), "on": title,
                            "when": c["timestamp"][:16]})
    return out


def sweep(days, quiet=False):
    res = {}
    for b, (pid, name, ptok, ig_id, ig_user) in pages().items():
        fb = fb_pending(pid, ptok, days)
        ig = ig_pending(ig_id, ig_user, ptok, days) if ig_id else []
        res[b] = {"fb": fb, "ig": ig}
        if not quiet:
            print("%s  %s | Facebook: %d unanswered | Instagram @%s: %d unanswered"
                  % (b, name, len(fb), ig_user or "-", len(ig)))
            for plat, lst in (("fb", fb), ("ig", ig)):
                for c in lst:
                    print("  PENDING %s %s %s | %s | %r | on: %s"
                          % (b, plat, c["comment_id"], c["author"], c["text"][:200], c["on"]))
    return res


def reply():
    want = json.loads(os.environ.get("REPLIES") or "[]")
    if not want:
        sys.exit("REPLIES is empty; nothing to post.")
    acct = pages()
    fresh = sweep(int(os.environ.get("DAYS", "30")), quiet=True)
    sent = bad = 0
    for r in want:
        b, plat, cid, msg = r["brand"], r["platform"], r["comment_id"], r["message"].strip()
        pend = {c["comment_id"] for c in fresh.get(b, {}).get(plat, [])}
        if b not in acct or cid not in pend:
            print("SKIP %s %s %s: not an unanswered comment on this brand's %s"
                  % (b, plat, cid, plat.upper()))
            continue
        ptok = acct[b][2]
        try:
            if plat == "ig":
                j = M._req("%s/%s/replies" % (M.GRAPH, cid),
                           data={"message": msg, "access_token": ptok}, method="POST")
            else:
                j = M._req("%s/%s/comments" % (M.GRAPH, cid),
                           data={"message": msg, "access_token": ptok}, method="POST")
            sent += 1
            print("REPLIED %s %s %s -> %s" % (b, plat, cid, j.get("id")))
        except Exception as e:
            bad += 1
            print("FAILED %s %s %s: %s" % (b, plat, cid, e))
    print("RESULT: %d replied, %d failed" % (sent, bad))
    if bad:
        sys.exit(1)


def _items(brand):
    try:
        return json.load(open(engage.SCHEDULES[brand])).get("items", [])
    except Exception:
        return []


def first(days):
    """Brand's engagement comment on each recent post that has none from the brand."""
    cutoff = _since(days)
    done = bad = 0
    for b, (pid, name, ptok, ig_id, ig_user) in pages().items():
        items = _items(b)
        todo = []
        try:
            reels = M.get("%s/video_reels" % pid, tok=ptok, limit=100,
                          fields="id,description,created_time,published,"
                                 "comments.limit(100){from{id}}").get("data", [])
        except Exception as e:
            reels = []
            print("  %s FB read failed: %s" % (b, e))
        for r in reels:
            # FB reels are booked weeks ahead, so created_time is the booking
            # time. Use the schedule's publishAt for the go-live time instead.
            if r.get("published") is False:
                continue
            went_live = _ts(r["created_time"])
            rk = engage._key(r.get("description"))
            for it in items:
                ik = engage._key(it.get("caption"))
                if rk and ik and (rk.startswith(ik) or ik.startswith(rk)):
                    went_live = datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ")
                    break
            if went_live < cutoff or went_live > datetime.datetime.utcnow():
                continue
            if any((c.get("from") or {}).get("id") == pid for c in (r.get("comments") or {}).get("data", [])):
                continue
            todo.append(("fb", r["id"], r.get("description", ""), "%s/%s/comments"))
        if ig_id:
            try:
                media = M.get("%s/media" % ig_id, tok=ptok, limit=25,
                              fields="id,caption,timestamp,comments.limit(100){username}").get("data", [])
            except Exception as e:
                media = []
                print("  %s IG read failed: %s" % (b, e))
            for m in media:
                if _ts(m["timestamp"]) < cutoff:
                    continue
                if any(c.get("username") == ig_user for c in (m.get("comments") or {}).get("data", [])):
                    continue
                todo.append(("ig", m["id"], m.get("caption", ""), "%s/%s/comments"))
        for plat, mid, cap, path in todo:
            msg = engage.pick(b, mid, cap, items)
            if os.environ.get("DRY_RUN") == "1":
                print("WOULD POST %s %s %s | %s | on: %s" % (b, plat, mid, msg, (cap or "").split("\n")[0][:60]))
                continue
            try:
                j = M._req(path % (M.GRAPH, mid), data={"message": msg, "access_token": ptok}, method="POST")
                done += 1
                print("FIRST %s %s %s -> %s | %s" % (b, plat, mid, j.get("id"), msg))
            except Exception as e:
                bad += 1
                print("FAILED %s %s %s: %s" % (b, plat, mid, e))
        if not todo:
            print("%s: every post from the last %d days already has the brand's comment" % (b, days))
    print("RESULT: %d first comments posted, %d failed" % (done, bad))
    if bad:
        sys.exit(1)


def audit():
    """Read-only: what each brand profile shows, and what is missing."""
    for b, (pid, name, ptok, ig_id, ig_user) in pages().items():
        p = M.get(pid, tok=ptok, fields="name,about,description,website,category,"
                  "fan_count,followers_count,picture{is_silhouette},cover{source},link")
        miss = [f for f in ("about", "website", "cover") if not p.get(f)]
        if (p.get("picture") or {}).get("data", {}).get("is_silhouette", True):
            miss.append("profile picture")
        print("%s FB %s | category=%r | followers=%s | about=%r | website=%r | MISSING: %s"
              % (b, p.get("name"), p.get("category"), p.get("followers_count"),
                 (p.get("about") or "")[:120], p.get("website"), ", ".join(miss) or "none"))
        if ig_id:
            g = M.get(ig_id, tok=ptok, fields="name,username,biography,website,"
                      "profile_picture_url,followers_count,media_count")
            miss = [f for f in ("name", "biography", "website", "profile_picture_url") if not g.get(f)]
            print("%s IG @%s | name=%r | followers=%s | media=%s | bio=%r | website=%r | MISSING: %s"
                  % (b, g.get("username"), g.get("name"), g.get("followers_count"), g.get("media_count"),
                     (g.get("biography") or "").replace("\n", " / ")[:160], g.get("website"),
                     ", ".join(miss) or "none"))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sweep"
    scopes()
    if mode == "sweep":
        sweep(int(sys.argv[2]) if len(sys.argv) > 2 else 14)
    elif mode == "reply":
        reply()
    elif mode == "first":
        first(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    elif mode == "audit":
        audit()
    else:
        sys.exit(__doc__)
