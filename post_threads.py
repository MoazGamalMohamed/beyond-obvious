"""Cross-post today's short to this brand's Threads profile as a text teaser
that links back to the Instagram reel.

Design (mirrors the IG poster, one brand per run, never mixed):
  * The Instagram state file is the source of truth. We only post a Threads
    teaser for a reel that IS ALREADY LIVE on Instagram (its id is in the IG
    state), so the link_attachment always points at a real, published reel. A
    reel not yet on IG is simply left for a later pass (silent-skip backstop).
  * We resolve that reel's public permalink via the Instagram Graph API using
    META_TOKEN (the only thing META_TOKEN is used for here).
  * The teaser text is a short hook built from the schedule item's title plus a
    per-brand call to action; the full caption/hashtags stay on IG.
  * Duplicate-post guard: read the brand's recent Threads posts first and skip
    anything already there; refuse to post if the account can't be read.
  * Idempotent via the Threads state file.

Env (set per brand by the workflow):
  THREADS_TOKEN     this brand's Threads user token (missing => no-op, exit 0)
  META_TOKEN        Facebook token, used only to read the IG reel permalink
  META_PAGE_ID      this brand's Page id (so meta_common resolves the right IG)
  SCHEDULE_FILE     the brand's IG schedule (same file the IG poster reads)
  IG_STATE_FILE     the brand's IG state file (reel id source of truth)
  STATE_FILE        this brand's Threads state file
  BRAND             short label for logs, e.g. "Beyond Obvious"
  THREADS_CTA       optional override for the call-to-action line
  MAX_CATCHUP_DAYS  how far back a missed teaser may be caught up (default 2)
  DRY_RUN=1         resolve + compose but do not create/publish
"""
import os
import sys
import datetime
import threads_common as T

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, os.environ.get("SCHEDULE_FILE", "schedule.json"))
IG_STATE = os.path.join(HERE, os.environ.get("IG_STATE_FILE", "state_ig.json"))
STATE = os.path.join(HERE, os.environ.get("STATE_FILE", "state_threads_bo.json"))
BRAND = os.environ.get("BRAND", "brand")
DEFAULT_CTA = "Full reel on Instagram \U0001f447"


def ig_permalink(media_id):
    """Public permalink of an Instagram media id, via the Instagram Graph API.
    Imported lazily so this file can be dry-run without a META_TOKEN."""
    import meta_common as M
    j = M.get("%s" % media_id, fields="permalink")
    return j.get("permalink")


def hook(item):
    """The teaser line: an explicit title if the item has one, else the first
    paragraph of the IG caption (the curiosity-gap hook), with the hashtag and
    "Animated cartoon / AI" disclaimer paragraphs dropped. Falls back to the
    episode code only if there is nothing else."""
    t = (item.get("title") or "").strip()
    if t:
        return t
    cap = (item.get("caption") or "").strip()
    if cap:
        # First paragraph only; hooks live before the first blank line.
        first = cap.split("\n\n", 1)[0].strip()
        # Drop a trailing run of hashtags if they sit on the hook line.
        words = first.split()
        while words and words[-1].startswith("#"):
            words.pop()
        first = " ".join(words).strip()
        if first:
            return first
    return (item.get("episode") or "").strip()


def compose(item):
    """Short Threads teaser: hook line + CTA. The reel link is attached
    separately (link_attachment), so it is not part of the character budget."""
    h = hook(item)
    cta = os.environ.get("THREADS_CTA", DEFAULT_CTA).strip()
    text = h if not cta else (h + "\n\n" + cta)
    if len(text) > T.TEXT_LIMIT:
        text = text[: T.TEXT_LIMIT - 1].rstrip() + "…"
    return text


def pick(sched, ig_state, th_state, today, max_back):
    """Oldest reel that is live on IG, in the catch-up window, and not yet on
    Threads. Returns the schedule item or None."""
    cands = []
    for it in sched.get("items", []):
        vf = it.get("video_file")
        if not vf:
            continue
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


def create_and_publish(uid, tok, text, link):
    data = {"media_type": "TEXT", "text": text, "access_token": tok}
    if link:
        data["link_attachment"] = link
    cont = T._req("%s/threads" % uid, data=data, method="POST")
    cid = cont["id"]
    pub = T._req("%s/threads_publish" % uid,
                 data={"creation_id": cid, "access_token": tok}, method="POST")
    return pub.get("id")


def main():
    dry = os.environ.get("DRY_RUN", "") == "1"
    tok = T.token()
    if not tok and not dry:
        T.log("[%s] THREADS_TOKEN not set - Threads profile not enabled yet; skipping (no-op)." % BRAND)
        return  # exit 0: must never fail a run / block the main cadence
    sched = T.load_json(SCHEDULE, {"items": []})
    ig_state = T.load_json(IG_STATE, {"posted": {}})
    th_state = T.load_json(STATE, {"posted": {}})
    today = T.today_chicago()
    max_back = int(os.environ.get("MAX_CATCHUP_DAYS", "2"))

    item = pick(sched, ig_state, th_state, today, max_back)
    if not item:
        T.log("[%s] Nothing due for Threads (no new IG-live reel in window)." % BRAND)
        return
    vf = item["video_file"]
    media_id = ig_state["posted"][vf]

    # Resolve the reel permalink (the thing we link back to). If the reel is live
    # but the permalink can't be read right now, leave it for the next pass.
    link = None
    if not dry:
        try:
            link = ig_permalink(media_id)
        except Exception as e:
            T.log("[%s] IG permalink not resolvable yet for %s (%s); skipping this pass." % (BRAND, vf, e))
            return
    text = compose(item)

    # Resolve this brand's Threads account from its token.
    if dry:
        T.log("[%s] [dry-run] would post to Threads:" % BRAND)
        T.log("  text   : %r" % text)
        T.log("  link   : %s" % (link or "(permalink resolved at post time)"))
        T.log("  reel   : %s (ig media %s)" % (item.get("episode", vf), media_id))
        return
    uid, uname = T.resolve_user(tok)
    T.log("[%s] Threads @%s (id %s)" % (BRAND, uname, uid))

    # Duplicate-post guard: read recent Threads posts; skip if already there.
    # Fail-safe: refuse to post if the account can't be read.
    try:
        recent = T.get("%s/threads" % uid, tok, fields="id,text", limit=25).get("data", [])
    except Exception as e:
        sys.exit("[%s] Could not read recent Threads posts (%s); not posting to avoid a duplicate." % (BRAND, e))
    key = " ".join(text.split())[:60]
    for p in recent:
        if " ".join((p.get("text") or "").split()).startswith(key):
            th_state["posted"][vf] = p["id"]
            T.save_json(STATE, th_state)
            T.log("[%s] already on Threads (id %s): %s - recorded, not re-posting" % (BRAND, p["id"], item.get("episode", vf)))
            return

    T.log("[%s] posting Threads teaser for %s" % (BRAND, item.get("episode", vf)))
    pid = create_and_publish(uid, tok, text, link)
    th_state["posted"][vf] = pid
    T.save_json(STATE, th_state)
    T.log("[%s]   published Threads id=%s" % (BRAND, pid))


if __name__ == "__main__":
    main()
