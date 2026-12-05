"""Comment handling for the Facebook Pages and Instagram accounts of all 3 brands.

  python meta_comments.py sweep [DAYS]   read-only. Lists every comment from the
                                         last DAYS (default 14) that the brand has
                                         not answered yet, on FB and IG.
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


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sweep"
    scopes()
    if mode == "sweep":
        sweep(int(sys.argv[2]) if len(sys.argv) > 2 else 14)
    elif mode == "reply":
        reply()
    else:
        sys.exit(__doc__)
