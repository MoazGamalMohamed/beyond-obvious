"""Post a Threads text teaser for a brand's long-form film, linking to the full
YouTube video. Long-form (>5 min) exceeds Threads' video limit, so Threads gets
a teaser + YouTube link (the full film lives on YouTube/Facebook).

Source of truth: studio_longform/publish/longform_schedule.json (written by the
long-form pipeline). films[] records carry: brand ("WL"/"BO"/"IZ"), stem, title,
publish_at (UTC ISO), youtube_url (filled once the film is scheduled). We post a
teaser ONLY at/after publish_at — the YouTube video is private until its slot, so
the link 404s before then. One brand per run (LONGFORM_BRAND), never mixed.
Idempotent via the Threads long-form state file; duplicate-post guard on top.

Env (set per brand by the workflow):
  THREADS_TOKEN      this brand's Threads user token (missing => no-op, exit 0)
  THREADS_HOLD=1     hard off-switch for a brand
  LONGFORM_BRAND     WL | BO | IZ  (only this brand's films are considered)
  LONGFORM_SCHEDULE  path to longform_schedule.json (default below)
  STATE_FILE         Threads long-form state file (default state_threads_longform.json)
  BRAND              label for logs
  THREADS_LONGFORM_CTA  CTA line (default "Watch the full film on YouTube ...")
  DRY_RUN=1          resolve + compose but do not post
"""
import os
import sys
import datetime
import threads_common as T

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, os.environ.get(
    "LONGFORM_SCHEDULE", "studio_longform/publish/longform_schedule.json"))
STATE = os.path.join(HERE, os.environ.get("STATE_FILE", "state_threads_longform.json"))
LONGFORM_BRAND = os.environ.get("LONGFORM_BRAND", "").strip().upper()
BRAND = os.environ.get("BRAND", LONGFORM_BRAND or "brand")
DEFAULT_CTA = "Watch the full film on YouTube \U0001f447"


def compose(film):
    title = (film.get("title") or film.get("stem") or "").strip()
    cta = os.environ.get("THREADS_LONGFORM_CTA", DEFAULT_CTA).strip()
    text = title if not cta else (title + "\n\n" + cta)
    if len(text) > T.TEXT_LIMIT:
        text = text[: T.TEXT_LIMIT - 1].rstrip() + "…"
    return text


def pick(sched, state, now):
    """Oldest not-yet-teased film for this brand whose slot has arrived and whose
    YouTube URL is filled in (so the link resolves)."""
    done = state.get("posted", {})
    cands = []
    for f in sched.get("films", []):
        if (f.get("brand") or "").strip().upper() != LONGFORM_BRAND:
            continue
        stem = f.get("stem") or f.get("youtube_id")
        if not stem or stem in done:
            continue
        if not f.get("youtube_url"):
            continue  # not scheduled/public yet
        try:
            pub = datetime.datetime.strptime(f["publish_at"], "%Y-%m-%dT%H:%M:%SZ")
        except (KeyError, ValueError):
            continue
        if pub > now:
            continue  # slot hasn't arrived; video still private (link would 404)
        cands.append((pub, stem, f))
    if not cands:
        return None
    cands.sort(key=lambda x: x[0])
    return cands[0][2]


def post_teaser(uid, tok, text, link):
    import time
    data = {"media_type": "TEXT", "text": text, "access_token": tok}
    if link:
        data["link_attachment"] = link
    cid = T._req("%s/threads" % uid, data=data, method="POST")["id"]
    # Threads containers are eventually consistent: publishing right after creation
    # can return 4279009 "media not found" until the container registers. Retry with
    # a short backoff. (The YouTube link used here is accepted by Threads, unlike an
    # instagram.com reel URL, so no link-drop fallback is needed.)
    time.sleep(3)
    last = None
    for _ in range(8):
        try:
            return T._req("%s/threads_publish" % uid,
                          data={"creation_id": cid, "access_token": tok},
                          method="POST").get("id")
        except Exception as e:
            last = e
            m = str(e).lower()
            if "4279009" in m or "media not found" in m or "cannot be found" in m:
                time.sleep(5)
                continue
            raise
    raise last


def main():
    dry = os.environ.get("DRY_RUN", "") == "1"
    if os.environ.get("THREADS_HOLD", "") == "1":
        T.log("[%s] Threads on hold (THREADS_HOLD=1); skipping (no-op)." % BRAND)
        return
    if LONGFORM_BRAND not in ("WL", "BO", "IZ"):
        T.log("[%s] LONGFORM_BRAND not one of WL/BO/IZ; skipping." % BRAND)
        return
    if not os.path.exists(SCHEDULE):
        T.log("[%s] No long-form schedule yet (%s); nothing to do." % (BRAND, SCHEDULE))
        return
    sched = T.load_json(SCHEDULE, {"films": []})
    state = T.load_json(STATE, {"posted": {}})
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    film = pick(sched, state, now)
    if not film:
        T.log("[%s] No long-form film due for a Threads teaser." % BRAND)
        return
    stem = film.get("stem") or film.get("youtube_id")
    link = film.get("youtube_url")
    text = compose(film)

    tok = T.token()
    if not tok and not dry:
        T.log("[%s] THREADS_TOKEN not set; skipping (no-op)." % BRAND)
        return
    if dry:
        T.log("[%s] [dry-run] long-form teaser for %s" % (BRAND, stem))
        T.log("  text : %r" % text)
        T.log("  link : %s" % link)
        return

    uid, uname = T.resolve_user(tok)
    T.log("[%s] Threads @%s (id %s)" % (BRAND, uname, uid))
    try:
        recent = T.get("%s/threads" % uid, tok, fields="id,text", limit=25).get("data", [])
    except Exception as e:
        sys.exit("[%s] Could not read recent Threads posts (%s); not posting to avoid a duplicate." % (BRAND, e))
    key = " ".join((film.get("title") or "").split())[:60]
    for p in recent:
        if key and " ".join((p.get("text") or "").split()).startswith(key):
            state["posted"][stem] = p["id"]
            T.save_json(STATE, state)
            T.log("[%s] long-form teaser already on Threads (id %s) - recorded, not re-posting" % (BRAND, p["id"]))
            return

    T.log("[%s] posting long-form Threads teaser: %s" % (BRAND, stem))
    pid = post_teaser(uid, tok, text, link)
    state["posted"][stem] = pid
    T.save_json(STATE, state)
    T.log("[%s]   published Threads id=%s" % (BRAND, pid))


if __name__ == "__main__":
    main()
