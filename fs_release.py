"""Fi Sabil: release ONLY shorts that pass today's pronunciation gate (moaz, Dec 7: nothing Arabic goes live unless
it is top quality; a short that is not clean by its slot is held and its slot skipped).

  python fs_release.py            # dry run: which shorts are verified, which stay held
  python fs_release.py --write    # repo: videos_fisabil/ + schedule_fisabil.json hold only verified shorts,
                                  #       fisabil/verified.json records why each one passed
  python fs_release.py --write --yt   # also YouTube: replace each held old upload by the verified new render
                                      #   (new private upload with the slot's publishAt; old one stays private)

A short is VERIFIED when (1) fisabil's voice gate has no complaint about any line under the CURRENT rules
(lexicon, construct, heavy letters, native-speech check, pauses) and (2) its render was committed after its voice
data (the mp4 is from these takes, not an older build).
"""
import hashlib
import datetime, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.join(HERE, "fisabil")
YT_DIR = os.environ.get("FS_AUTOPOST", "/mnt/project-files/studio/autopost")
sys.path.insert(0, FS)
sys.path.insert(0, HERE)


def commit_time(path):
    out = subprocess.run(["git", "log", "-1", "--format=%ct", "--", path], cwd=HERE, capture_output=True, text=True)
    return int(out.stdout.strip() or 0)


def voice_unchanged_since(mp4, code):
    """True when the episode's voice files (json + every wav) are byte-identical, in the working tree, to the commit
    that last changed the mp4: the render was made from exactly this audio (a json touched and then restored counts)."""
    c = subprocess.run(["git", "log", "-1", "--format=%H", "--", mp4], cwd=HERE, capture_output=True, text=True).stdout.strip()
    if not c:
        return False
    vo = os.path.join("fisabil", "vo")
    if subprocess.run(["git", "diff", "--quiet", c, "--", os.path.join(vo, code + "_*.wav")], cwd=HERE).returncode:
        return False
    # the json may differ only in verification results added later without touching the audio (moaz's reading,
    # Dec 8: native_final/native_bad/native_info written by `fs_make <code> native` on the shipped takes)
    old = subprocess.run(["git", "show", f"{c}:{vo}/{code}.json"], cwd=HERE, capture_output=True, text=True)
    if old.returncode:
        return False
    strip = lambda meta: [{k: v for k, v in m.items() if k not in VERIFY_ONLY} for m in meta]
    return strip(json.loads(old.stdout)) == strip(json.load(open(os.path.join(HERE, vo, code + ".json"), encoding="utf-8")))


VERIFY_ONLY = ("native_final", "native_bad", "native_info")
ROUTE = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--route=")), "")
# --late-ok (moaz Dec 13: "its fine if we upload it a bit late"): a verified short whose slot has passed gets a new
# slot today instead of being skipped: now + 1 h, then every 90 min, never on top of another FS slot
LATE_OK = "--late-ok" in sys.argv
# moaz Dec 13 19:36Z: "the old version was actually better" (popcorn B07; A07's earlier version already went live on
# YouTube at 17:00Z). These keep the earlier render on every platform and their earlier YouTube upload.
KEEP_OLD = {"FS-B07", "FS-A07"}


def verify(code):
    import fisabil_tts as FT, fisabil_eps
    ep = fisabil_eps.EPS.get(code)
    if ep is None:
        return "no script"
    js = os.path.join(FS, "vo", code + ".json")
    mp4 = os.path.join(FS, "out", code, code + ".mp4")
    if not (os.path.exists(js) and os.path.exists(mp4) and os.path.exists(os.path.join(FS, "out", code, "publish.json"))):
        return "not built"
    import fs_make
    meta = json.load(open(js, encoding="utf-8"))
    if ROUTE and any(m.get("route") != ROUTE for m in meta):
        # Dec 13: after the Jan 19/20 catches only shorts re-voiced through the retrained voice (route r5) go out
        return f"not re-voiced with route {ROUTE} yet"
    g = FT.vo_gate(ep, meta, fisabil_eps.VOICE, fs_make.WGOOD)
    if g:
        return "gate: " + "; ".join(f"line {i}: {r[:90]}" for i, r in sorted(g.items()))
    if commit_time(mp4) < commit_time(js) and not voice_unchanged_since(mp4, code):
        return "render older than its voice takes"
    import fs_auto
    if hasattr(fisabil_eps.MODS[code], "BEATS") and \
            json.load(open(os.path.join(FS, "out", code, "publish.json"))).get("render") != fs_auto.RENDER_VERSION:
        return "render predates the current layout (%s): re-render" % fs_auto.RENDER_VERSION
    return None


def main():
    write, yt = "--write" in sys.argv, "--yt" in sys.argv
    import fs_schedule as S
    rows = {r["code"]: r for r in S.plan()}
    codes = sorted({it["episode"] for it in json.load(open(os.path.join(HERE, "schedule_fisabil.json")))["items"]}
                   | set(rows) | {c for c in json.load(open(os.path.join(HERE, "schedule_fisabil.json"))).get("held", [])})
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    ver, why = {}, {}
    for c in codes:
        r = verify(c)
        (why.__setitem__(c, r) if r else ver.__setitem__(c, rows[c]))
    for c in codes:
        when = rows[c]["when"].strftime("%a %b %d %H:%MZ") if c in rows else "?"
        print("%-7s %-16s %s" % (c, when, "VERIFIED" if c in ver else "held: " + why[c]))
    print("%d verified, %d held" % (len(ver), len(why)))
    if not write:
        return
    sp = os.path.join(HERE, "schedule_fisabil.json")
    sched = json.load(open(sp, encoding="utf-8"))
    keep, held = [], []
    for it in sched["items"]:
        (keep if it["episode"] in ver else held).append(it)
    have = {it["episode"] for it in keep}
    igs = os.path.join(HERE, "state_fisabil_ig.json")
    posted = json.load(open(igs)).get("posted", {}) if os.path.exists(igs) else {}
    late = {c for c, r in ver.items() if r["when"] < now - datetime.timedelta(minutes=30) and c + ".mp4" not in posted}
    taken = {r["when"] for c, r in ver.items() if c not in late}
    t = (now + datetime.timedelta(hours=1)).replace(minute=0, second=0, microsecond=0)
    for c in sorted(late, key=lambda c: ver[c]["when"]):
        old = next((x for x in keep if x["episode"] == c and "(late)" in x.get("local_time_note", "")), None)
        if LATE_OK and old:                                 # already given a late slot by an earlier run: keep it
            w = datetime.datetime.strptime(old["publishAt"], "%Y-%m-%dT%H:%M:%SZ")
            ver[c] = dict(ver[c], when=w, note=old["local_time_note"]); taken.add(w); continue
        if not LATE_OK:                                     # its slot passed while it was held: the slot is skipped
            print(c, "verified after its slot passed: slot skipped, not posted")
            ver.pop(c); continue
        while any(abs((t - w).total_seconds()) < 5400 for w in taken):
            t += datetime.timedelta(minutes=90)
        print(c, "verified after its slot passed: new slot", t.strftime("%a %b %d %H:%MZ"))
        ver[c] = dict(ver[c], when=t, note=t.strftime("%a %b %d %H:%MZ") + " (late)")
        taken.add(t); t += datetime.timedelta(minutes=90)
    keep = [it for it in keep if it["episode"] in ver]
    for c, r in ver.items():
        p, at = r["pub"], r["when"].strftime("%Y-%m-%dT%H:%M:%SZ")
        for x in keep:
            if x["episode"] == c:
                x.update(publishAt=at, local_time_note=r["note"])
        if c not in KEEP_OLD:
            shutil.copyfile(r["mp4"], os.path.join(HERE, "videos_fisabil", c + ".mp4"))
        it = next((x for x in keep if x["episode"] == c), None)
        if it is None:
            it = dict(episode=c, video_file=c + ".mp4", publishAt=at, local_time_note=r["note"], thumb_offset_ms=0)
            keep.append(it)
        it.update(caption=p["description"], first_comment=p["pinned_comment"])
    sched["items"] = sorted(keep, key=lambda x: x["publishAt"])
    sched["held"] = sorted(({it["episode"] for it in held} | set(why) | late) - set(ver))
    sched["_held_note"] = ("Not posted: these shorts do not pass the Egyptian pronunciation gate yet (fs_release.py). "
                           "They come back automatically once rebuilt and verified.")
    json.dump(sched, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # 3 Shorts a day on every platform (moaz Dec 21): make room for what was just released, then use those dates
    subprocess.run([sys.executable, os.path.join(HERE, "fs_cadence.py"), "--write"], cwd=HERE, check=True)
    sched = json.load(open(sp, encoding="utf-8"))
    for it in sched["items"]:
        if it["episode"] in ver:
            ver[it["episode"]] = dict(ver[it["episode"]], note=it["local_time_note"],
                                      when=datetime.datetime.strptime(it["publishAt"], "%Y-%m-%dT%H:%M:%SZ"))
    vj = os.path.join(FS, "verified.json")
    old = json.load(open(vj)) if os.path.exists(vj) else {}
    for c in ver:
        old[c] = {"verified_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "rules": "gate v3 + heavy1 + egref"}
    json.dump(old, open(vj, "w"), indent=1)
    print("schedule: %d verified items, %d held" % (len(sched["items"]), len(sched["held"])))
    subprocess.run([sys.executable, os.path.join(HERE, "fs_docs_window.py")], cwd=HERE, check=True)
    if yt:
        only = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--only=")), "")
        release_youtube(ver, now, only=set(only.split(",")) if only else None)   # --only=FS-A04 (upload cap)


def release_youtube(ver, now, only=None):
    """replace each held (old, private) upload by the verified render: new private upload with the slot's
    publishAt; the old video stays private and unscheduled (recorded in fs_yt_held.json as replaced)."""
    yp = os.path.join(YT_DIR, "schedule_fisabil_youtube.json")
    st = os.path.join(YT_DIR, "state_fisabil_yt.json")
    hp = os.path.join(YT_DIR, "fs_yt_held.json")
    ys, state = json.load(open(yp, encoding="utf-8")), json.load(open(st))
    held = json.load(open(hp)) if os.path.exists(hp) else {}
    pp = os.path.join(YT_DIR, "fs_yt_voicedrift_hold.json")     # verified uploads pulled after release
    pulled = json.load(open(pp)) if os.path.exists(pp) else {}
    shas = {}
    import fs_schedule as S
    n = 0
    for c, r in sorted(ver.items(), key=lambda kv: kv[1]["when"]):
        if c in KEEP_OLD:                               # moaz kept the earlier upload: never replaced
            continue
        if only and c not in only:                      # not this pass (YouTube upload cap): left as it is
            continue
        if r["when"] <= now + datetime.timedelta(minutes=30):
            print(c, "slot already passed: not uploaded")
            continue
        vf = c + ".mp4"
        h = held.get(c, {})
        sha = hashlib.sha256(open(r["mp4"], "rb").read()).hexdigest()
        shas[c] = sha
        if h.get("replaced_by"):
            pulled_now = pulled.get(c, {}).get("id") == h["replaced_by"]
            if not pulled_now and h.get("sha", sha) == sha:  # already replaced by this verified render
                h["sha"] = sha
                held[c] = h
                continue
            # the verified upload was pulled (e.g. voice drift) or the render changed: upload the new one
            h.setdefault("superseded", []).append(h.pop("replaced_by"))
        if vf in state["uploaded"]:
            h.setdefault("id", state["uploaded"][vf])
            h["replaced_at"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
            held[c] = h
            del state["uploaded"][vf]
        shutil.copyfile(r["mp4"], os.path.join(YT_DIR, "fs_yt_videos", vf))
        p, at = r["pub"], r["when"].strftime("%Y-%m-%dT%H:%M:%SZ")
        item = next((x for x in ys["items"] if x["episode"] == c), None)
        boost = json.load(open(os.path.join(HERE, "schedule_fisabil.json"), encoding="utf-8")).get("_boost", "")
        fields = dict(episode=c, video_file=vf, title=p["title"], description=p["description"] + boost, tags=S.TAGS,
                      categoryId="27", privacyStatus="private", publishAt=at, madeForKids=False,
                      local_time_note=r["note"])
        (item.update(fields) if item else ys["items"].append(fields))
        n += 1
    ys["items"] = sorted([x for x in ys["items"] if x["episode"] in ver], key=lambda x: x["publishAt"])
    json.dump(ys, open(yp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(state, open(st, "w"), indent=1)
    json.dump(held, open(hp, "w"), indent=1)
    print("YouTube: %d verified shorts queued for upload" % n)
    if n:
        subprocess.run([sys.executable, os.path.join(YT_DIR, "yt_upload_fs.py")], cwd=YT_DIR, check=False)
        state = json.load(open(st))
        for c in ver:
            vid = state["uploaded"].get(c + ".mp4")
            # a short uploaded for the first time (no older held upload) is recorded too: without this entry the
            # next --yt run took its fresh, scheduled upload for an old held one and uploaded it AGAIN (A11, A12 Dec 7)
            if vid and c in shas and held.get(c, {}).get("id") != vid:
                held.setdefault(c, {})["replaced_by"] = vid
                held[c]["sha"] = shas[c]
        json.dump(held, open(hp, "w"), indent=1)
        unschedule_old(held, state)


def unschedule_old(held, state):
    """Dec 13 (moaz: "repeated videos on the arabic channel"): a replaced upload kept its publishAt, so the old and the
    new copy were both set to go live at the same slot. Every upload of a short that is not its current one is made
    private with no publishAt (never deleted). private->private can leave publishAt in place: pass through unlisted."""
    import time
    sys.path.insert(0, YT_DIR)
    import fs_yt_hold
    y = fs_yt_hold.yt()
    for c, h in held.items():
        cur = h.get("replaced_by") or state["uploaded"].get(c + ".mp4")
        olds = {x for x in [h.get("id")] + h.get("superseded", []) if x and x != cur}
        if not cur or not olds:
            continue
        for it in y.videos().list(part="status", id=",".join(sorted(olds))).execute().get("items", []):
            s = it["status"]
            if s.get("privacyStatus") != "private" or not s.get("publishAt"):
                continue                                   # live already (kept) or not scheduled
            b = {"id": it["id"], "status": {"privacyStatus": "unlisted", "selfDeclaredMadeForKids": False,
                                            "embeddable": s.get("embeddable", True), "license": s.get("license", "youtube"),
                                            "publicStatsViewable": s.get("publicStatsViewable", True)}}
            y.videos().update(part="status", body=b).execute(); time.sleep(4)
            b["status"]["privacyStatus"] = "private"; y.videos().update(part="status", body=b).execute()
            print(c, it["id"], "older copy unscheduled (current", cur + ")")


if __name__ == "__main__":
    main()
