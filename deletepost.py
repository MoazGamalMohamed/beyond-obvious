"""Delete ONE scheduled (not yet published) Facebook reel by video id.

Run by the deletepost workflow with inputs:
  page_id  the brand's Page id (the reel must belong to it)
  vid      the reel's video id
  expect   a word or phrase the reel's caption must contain
It refuses if the reel is already published, belongs to another Page, or its caption
doesn't contain `expect`. Posts nothing new. Remove the reel's line from the brand's
FB state file (in the same change) so the poster schedules the replacement file.

History: Dec 7 2026 BO-039 (old "Shh" audio, Beyond Obvious Page).
Dec 8 2026 FS-B05 (wrong meaning of بيعدي, Fi Sabil Page).
"""
import os
import sys
import datetime
import meta_common as M

VID = os.environ.get("DELETE_VID", "").strip()
EXPECT = os.environ.get("DELETE_EXPECT", "").strip()
if not VID.isdigit() or not EXPECT:
    sys.exit("set DELETE_VID (digits) and DELETE_EXPECT")

pid, name, tok, _ = M.resolve()   # META_PAGE_ID picks the Page
print("Page:", name, pid)
try:
    info = M.get(VID, tok=tok, fields="id,description,published,scheduled_publish_time,from")
except Exception as e:
    sys.exit("could not read reel %s: %s - refusing" % (VID, e))
owner = (info.get("from") or {}).get("id")
desc = info.get("description") or ""
print("reel:", info.get("id"), "| owner:", owner, "| published:", info.get("published"),
      "| scheduled:", info.get("scheduled_publish_time"), "|", desc[:60].replace("\n", " "))
if owner and owner != pid:
    sys.exit("reel belongs to Page %s, not %s - refusing" % (owner, pid))
if info.get("published") is True:
    sys.exit("reel is already published - refusing")
if EXPECT.lower() not in desc.lower():
    sys.exit("caption does not contain %r - refusing" % EXPECT)
url = "%s/%s?access_token=%s" % (M.GRAPH, VID, tok)
print("delete result:", M._req(url, method="DELETE"))

# confirm it's gone
try:
    M.get(VID, tok=tok, fields="id")
    sys.exit("reel %s can still be read after the delete - check the Page" % VID)
except RuntimeError as e:
    print("confirmed gone:", str(e)[:120])
try:
    rows = M.get("%s/scheduled_posts" % pid, tok=tok,
                 fields="id,scheduled_publish_time,message", limit=100).get("data", [])
    print("scheduled_posts now:", len(rows))
    for r in rows:
        spt = r.get("scheduled_publish_time")
        when = datetime.datetime.utcfromtimestamp(int(spt)).strftime("%Y-%m-%d %H:%MZ") if spt else "?"
        print("  ", when, "|", (r.get("message") or "")[:45].replace("\n", " "))
except Exception as e:
    print("list error:", e)
