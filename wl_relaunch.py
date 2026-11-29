"""What If Lab relaunch (Nov 29 2026): pull the OLD quiz-style WL posts that are
still waiting to go out on Facebook (natively scheduled reels) and TikTok (Buffer
queue), so only the new POP-style series airs. Instagram and YouTube need no API
call here: Instagram posts straight from schedule_whatiflab.json each day, and the
YouTube side is handled from the studio uploader.

Safety:
  * only old episodes WL-005 .. WL-037 are touched (WL-001..004 already aired);
  * a Facebook video is deleted only if Graph says it is NOT published yet;
  * a Buffer post is deleted only if its dueAt is still in the future;
  * MODE=dryrun (default for manual runs) lists what would happen and changes nothing.
Env: MODE, META_TOKEN, META_PAGE_ID, BUFFER_API_KEY, BUFFER_TIKTOK_CHANNEL_ID.
Re-queue: EPISODES (regex on the video file name, default = the old quiz episodes)
and STEPS ("facebook,buffer" by default) let the same safe path pull future posts
of other episodes, e.g. EPISODES='^WL-10[1-7]_' STEPS=buffer to re-hand them to
Buffer with a new TikTok cover (the next tiktok_buffer_wl run re-creates them).
"""
import os, re, json, datetime
import meta_common as M
import buffer_tiktok as B

MODE = os.environ.get("MODE", "dryrun")
OLD = re.compile(os.environ.get("EPISODES") or r"^WL-0(0[5-9]|[1-3]\d)_")
STEPS = [s.strip() for s in (os.environ.get("STEPS") or "facebook,buffer").split(",") if s.strip()]
NOW = datetime.datetime.now(datetime.timezone.utc)


def load(p):
    return json.load(open(p))


def save(p, d):
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)


def facebook():
    st = load("state_fb_wl.json")
    pid, name, tok, _ = M.resolve()
    print("Facebook page:", name, pid)
    # FB_IDS: reel ids that are NOT in the state file (e.g. duplicates left by a run
    # that crashed before saving state). Same safety: only unpublished ones go.
    extra = [("(not in state)", v.strip()) for v in (os.environ.get("FB_IDS") or "").split(",") if v.strip()]
    items = extra if extra else sorted(st["posted"].items())
    for key, vid in items:
        if not extra and not OLD.match(key):
            continue
        try:
            info = M.get(vid, tok=tok, fields="id,published,scheduled_publish_time")
        except Exception as e:
            print("  ", key, vid, "lookup failed:", str(e)[:160]); continue
        if info.get("published"):
            print("  ", key, vid, "already PUBLISHED -> keep"); continue
        print("  ", key, vid, "scheduled", info.get("scheduled_publish_time"), "->", "DELETE" if MODE == "apply" else "would delete")
        if MODE == "apply":
            try:
                r = M._req("%s/%s?access_token=%s" % (M.GRAPH, vid, tok), method="DELETE")
                print("      deleted:", r)
                st["posted"].pop(key, None)
            except Exception as e:
                print("      delete error:", str(e)[:200])
    if MODE == "apply":
        save("state_fb_wl.json", st)


def buffer():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        print("no BUFFER_API_KEY - skipping Buffer"); return
    st = load("state_buffer_wl.json")
    ch = os.environ.get("BUFFER_TIKTOK_CHANNEL_ID")
    chans = B.channels(key)
    org_id = next((c["org"] for c in chans if c.get("id") == ch), chans[0]["org"] if chans else None)
    for fname, rec in sorted(st["posted"].items()):
        if not OLD.match(fname):
            continue
        due = datetime.datetime.fromisoformat(rec["dueAt"].replace("Z", "+00:00"))
        if due <= NOW + datetime.timedelta(minutes=10):
            print("  ", fname, "due", rec["dueAt"], "already out -> keep"); continue
        pid = rec["buffer_post_id"]
        print("  ", fname, pid, "due", rec["dueAt"], "->", "DELETE" if MODE == "apply" else "would delete")
        if MODE == "apply":
            s, j = B.gql(key, "mutation { deletePost(input: { id: %s }) { __typename } }" % B.gstr(pid))
            print("      HTTP", s, json.dumps(j)[:300])
            if s == 200 and not j.get("errors"):
                del st["posted"][fname]
    if MODE == "apply":
        save("state_buffer_wl.json", st)
    if org_id and ch:
        print("Buffer queue now:")
        for row in B.queued_posts(key, org_id, ch):
            print("   ", row)


if __name__ == "__main__":
    print("MODE =", MODE)
    print("EPISODES =", OLD.pattern, "| STEPS =", STEPS)
    for step in [f for f in (facebook, buffer) if f.__name__ in STEPS]:
        try:
            step()
        except Exception as e:
            print(step.__name__, "failed:", repr(e)[:300])
