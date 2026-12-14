"""Record a finished IZ film: desc file, schedule record, 60 s teaser.
python3 iz_addfilm.py <dl_dir> <publish_at> <run> <first_comment> <T1> <T2>"""
import sys, os, json, glob, subprocess
dl, pub, run, comment, t1, t2 = sys.argv[1:7]
REPO = "/root/work/repo/studio_longform"
mp4 = [f for f in glob.glob(dl + "/*.mp4") if "teaser" not in f][0]; stem = os.path.basename(mp4)[:-4]
up = json.load(open(f"{dl}/{stem}_upload.json", encoding="utf-8"))
txt = open(f"{dl}/{stem}_upload.txt", encoding="utf-8").read().split("\n")
body = "\n".join(txt[2:]); body = body[:body.index("\nTags:")] if "\nTags:" in body else body
open(f"{REPO}/publish/{stem}.desc.txt", "w", encoding="utf-8").write(body.rstrip() + "\n")
p = f"{REPO}/publish/longform_schedule.json"; d = json.load(open(p))
title = up["title"]; assert len(title) <= 100
if stem not in {f["stem"] for f in d["films"]}:
    d["films"].append({"brand": "IZ", "stem": stem, "title": title, "publish_at": pub, "render_run": int(run),
        "render_artifact": "iz-longform", "desc_file": stem + ".desc.txt", "tags": up["tags"],
        "youtube_channel": "UClPXTol8Qt0YEQzUdbVnhsQ", "fb": {"page": "1494526067076336"},
        "first_comment": comment, "premiere": True})
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
dur = float(up["duration_s"]); out = f"/root/work/aqa/{stem}_teaser_60s.mp4"
env = dict(os.environ, TEASER_T1=t1, TEASER_T2=t2, TEASER_SUB=f"Idiom Zoo  ·  {int(dur // 60)} minutes  ·  link in bio", TEASER_LAYOUT="full")
subprocess.run(["python3", "publish/make_teaser.py", mp4, f"{dl}/{stem}.en.srt", out, "assets/fonts"], cwd=REPO, env=env, check=True)
subprocess.run(["cp", out, "/mnt/project-files/studio/longform_all_brands/"], check=True)
print("added", stem, round(dur), "s")
