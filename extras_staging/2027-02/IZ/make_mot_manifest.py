"""Build manifest_motivational_february.json for the four February IZ motivational songs (Sundays 22:00Z)."""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CREDIT = "Music and vocals are AI-generated. Photos and footage: NASA (public domain)."
COVER_STILL = {"IZ-910"}  # vocal starts at 0 s: frame 0 shows a lyric, so the cover is a designed still (song_cover.py)
CODES = {"IZ-909": "IZ-E43", "IZ-910": "IZ-E44", "IZ-911": "IZ-E45", "IZ-912": "IZ-E46"}  # after the IZ ultras IZ-E35..E42 (PR 143)
E = [
 ("2027-02-07", "IZ-MOT09_your-own-pace", "IZ-909",
  "Your Own Pace 🏃 a song for when everyone seems ahead | Idiom Zoo",
  "Everybody's running a different race. Stop checking someone else's clock. 🏃 Your road, your time, your way.",
  "#motivation #stopcomparing #selfgrowth #keepgoing",
  "Who do you catch yourself comparing to? Tell us, then let it go 👇"),
 ("2027-02-14", "IZ-MOT10_be-kind-to-you", "IZ-910",
  "Be Kind to You 💛 a Valentine's song for yourself | Idiom Zoo",
  "You give your heart to everyone you know. This Valentine's Day, save a little love for you too. 💛",
  "#motivation #selflove #valentinesday #bekind",
  "Write one kind thing about yourself in the comments 💛"),
 ("2027-02-21", "IZ-MOT11_rest-then-rise", "IZ-911",
  "Rest, Then Rise 🌅 a song for when you're running on empty | Idiom Zoo",
  "Rest is not quitting. Even the sun goes down to light the morning skies. 🌅 Close your eyes, then rise.",
  "#motivation #rest #burnout #selfcare",
  "How do you recharge when you're running on empty? 🌙👇"),
 ("2027-02-28", "IZ-MOT12_lift-someone-up", "IZ-912",
  "Lift Someone Up 🤝 a song about one kind word | Idiom Zoo",
  "Somebody near you is fighting today. One kind word from you can be more than enough. 🤝",
  "#motivation #kindness #helpothers #bekind",
  "Tag someone who lifted you up when you needed it 🤝"),
]
ents = []
for date, stem, src, title, msg, tags, fc in E:
    f = stem + ".mp4"
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        print("MISSING", f); continue
    qa = json.load(open(os.path.join(HERE, stem + ".audioqa.json")))
    assert qa["pass"], (f, qa.get("fails"))
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    ents.append(dict(brand="IZ", code=CODES[src], file=f, cover=stem + "_cover.jpg", cover_from=("designed still: frame-0 picture + title (frame 0 shows a lyric)" if src in COVER_STILL else "frame 0"), lane="motivational", source=src, duration_s=round(d, 2),
                     youtube_title=title, caption=f"{msg}\n\n{tags}\n\n{CREDIT}", first_comment=fc,
                     publishAt=f"{date}T22:00:00Z", made_for_kids=False, platforms=["yt", "ig", "fb", "tiktok", "threads"],
                     audio_qa=dict(passed=True, mode="sung", lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"])))
man = dict(batch="IZ-motivational-february", brand="IZ", created="2026-12-12",
           notes=("Motivational lane, February 2027: one song every Sunday at 22:00Z (Feb 7 - Feb 28), same slot as January. "
                  "Locked treatment (moaz, Dec 8): no characters, no takeaway card, professional song + professional visuals, "
                  "vivid imagery. New for February (moaz, Dec 8): after the last sung line an open-loop nudge "
                  "'Next Sunday: <title>' (last song: 'Follow so you don't miss it'), first_comment = a question (never a "
                  "link), and the sung-mode clean-audio gate on each final file. All visuals are public-domain NASA media "
                  "(images.nasa.gov; metadata checked). Music and vocals: free ACE-Step, -14 LUFS. 1080x1920 @ 60 fps. "
                  "NOT made for kids (general audience). Rebuild: extras_engines/motivational/IZ90N (film.json + words.json) "
                  "+ songs in this folder, with extras_engines/iz_motivational_photo.py."),
           count=len(ents), entries=ents)
json.dump(man, open(os.path.join(HERE, "manifest_motivational_february.json"), "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["file"], e["duration_s"], "|", e["youtube_title"])
