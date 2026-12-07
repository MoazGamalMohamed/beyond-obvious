"""Delete one scheduled FB reel by video id (one-off cleanup). Set VID below and run the
deletepost workflow. It checks the reel first (Beyond Obvious page, still unpublished, caption
contains EXPECT) and refuses otherwise. Posts nothing new.
Dec 7 2026: BO-039 (Jan 2 seashell short) is replaced by the fixed cut ("Listen!" instead of a
spelled-out "Shh"); state_fb.json drops its entry so facebook.yml schedules the new file."""
import sys
import datetime
import meta_common as M

VID = "1595719865599314"   # BO-039 seashell reel, scheduled for Jan 2 2027 (old "Shh" audio)
EXPECT = "shell"

pid, name, tok, _ = M.resolve()
print("Page:", name, pid)
if pid != M.DEFAULT_PAGE_ID:
    sys.exit("not the Beyond Obvious page - refusing")
try:
    info = M.get(VID, tok=tok, fields="id,description,published,scheduled_publish_time")
except Exception as e:
    info = M.get(VID, tok=tok, fields="id,description")
    print("(fields fallback)", e)
desc = (info.get("description") or "")
print("reel:", info.get("id"), "| published:", info.get("published"), "| scheduled:",
      info.get("scheduled_publish_time"), "|", desc[:60].replace("\n", " "))
if info.get("published") is True:
    sys.exit("reel is already published - refusing")
if EXPECT not in desc.lower():
    sys.exit("caption does not mention %r - refusing" % EXPECT)
url = "%s/%s?access_token=%s" % (M.GRAPH, VID, tok)
print("delete result:", M._req(url, method="DELETE"))

# confirm it's gone from the scheduled list
try:
    rows = M.get("%s/scheduled_posts" % pid, tok=tok,
                 fields="id,scheduled_publish_time,message", limit=50).get("data", [])
    print("scheduled_posts now:", len(rows))
    for r in rows:
        spt = r.get("scheduled_publish_time")
        when = datetime.datetime.utcfromtimestamp(int(spt)).strftime("%Y-%m-%d") if spt else "?"
        print("  ", when, "|", (r.get("message") or "")[:45])
except Exception as e:
    print("list error:", e)
