"""Build the WL January ultra-short manifest from the wl_micro.py specs (run from anywhere)."""
import sys, os, json, subprocess, re
PIPE = "/mnt/project-files/studio/whatiflab/pipeline"
sys.path.insert(0, PIPE); os.chdir(PIPE)
import wl_micro as M, wl_auto as A
HERE = os.path.dirname(os.path.abspath(__file__))
DATES = {"WL-M13": "2027-01-01", "WL-M15": "2027-01-05", "WL-M11": "2027-01-08", "WL-M14": "2027-01-12",
         "WL-M16": "2027-01-15", "WL-M12": "2027-01-19", "WL-M17": "2027-01-22", "WL-M18": "2027-01-26", "WL-M19": "2027-01-29"}
TAGS = {"space": "#space #whatif", "biology": "#biology #whatif", "nature": "#nature #whatif", "physics": "#physics #whatif",
        "geography": "#geography #whatif", "tech": "#tech #whatif"}
ents = []
for epid, date in sorted(DATES.items(), key=lambda kv: kv[1]):
    sp = M.MICRO[epid]
    f = f"{epid}_{sp['slug']}.mp4"
    track = A.track_for(M.NUM[epid])
    tname = os.path.splitext(os.path.basename(track if isinstance(track, str) else track[0]))[0]
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(HERE, f)]))
    cap = (f"{sp['desc']}\n\nSource: {sp['src']}.\n\n{sp['fc']}\n\n{TAGS.get(sp.get('tags'), '#science #whatif')}\n\n"
           f"Music: \"{tname}\" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0\n"
           f"Animated explainer. Narration is AI-generated.")
    ents.append(dict(brand="WL", file=f, cover=f.replace(".mp4", "_cover.jpg"), lane="ultra_short", duration_s=round(d, 2),
                     youtube_title=sp["title"].strip() + " #shorts", caption=cap, source=sp["src"], music=tname,
                     publishAt=f"{date}T18:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"]))
man = dict(batch="WL-january-extras", brand="WL", created="2026-12-08",
           notes=("Nine What If Lab ultra-shorts for January 2027, 18:00Z on Tuesdays and Fridays (Jan 1 - Jan 29), never on Sundays "
                  "(WL long-form). Same v5 micro engine as December (Watt + Fizz, locked Chatterbox voice, kinetic captions, CC BY music, "
                  "designed cover burned into the first frames + cover jpg). Each topic was grepped against schedule_whatiflab.json "
                  "(Dec + Jan): no repeats. Each caption carries the CC BY music credit and a checkable source."),
           count=len(ents), entries=ents)
json.dump(man, open(os.path.join(HERE, "manifest_january.json"), "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["file"], e["duration_s"], e["music"], "|", e["youtube_title"])
