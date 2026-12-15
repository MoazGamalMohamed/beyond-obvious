"""Build manifest_motivational_march.json for the four March IZ motivational songs (Sundays 22:00Z)."""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CREDIT = "Music and vocals are AI-generated. Photos and footage: NASA (public domain)."
COVER_STILL = set(os.environ.get("COVER_STILL", "").split(",")) - {""}  # songs whose vocal starts at 0 s (designed title still)
CODES = {"IZ-913": "IZ-E55", "IZ-914": "IZ-E56", "IZ-915": "IZ-E57", "IZ-916": "IZ-E58"}  # after the IZ ultras IZ-E47..E54 (PR 189)
E = [
 ("2027-03-07", "IZ-MOT13_one-more-try", "IZ-913",
  "One More Try 💪 a song for when you fell down | Idiom Zoo",
  "Every master missed a thousand times before they got it right. Fall, learn, get back up. 💪 One more try.",
  "#motivation #nevergiveup #tryagain #keepgoing",
  "What are you giving one more try this week? 💪👇"),
 ("2027-03-14", "IZ-MOT14_not-alone", "IZ-914",
  "Not Alone 🤝 a song for when you're carrying it all | Idiom Zoo",
  "You don't have to carry everything on your own. Even mountains lean on the ground below. 🤝 Reach out.",
  "#motivation #youarenotalone #reachout #kindness",
  "Who do you lean on when things get heavy? Give them a shout-out 🤝👇"),
 ("2027-03-21", "IZ-MOT15_begin-again", "IZ-915",
  "Begin Again 🌱 a song for the first Sunday of spring | Idiom Zoo",
  "Winter doesn't last forever. Look outside: the ground is turning green. 🌱 Every sunrise is a new start.",
  "#motivation #newbeginnings #spring #freshstart",
  "What would you start again if today were day one? 🌱👇"),
 ("2027-03-28", "IZ-MOT16_little-wins", "IZ-916",
  "Little Wins 🎉 a song for the steps nobody sees | Idiom Zoo",
  "Nobody clapped and nobody knew, but every step still counts. 🎉 Celebrate the little wins.",
  "#motivation #smallwins #progress #celebrate",
  "Share one little win from this week. We'll celebrate it with you 🎉👇"),
]
ents = []
for date, stem, src, title, msg, tags, fc in E:
    f = stem + ".mp4"
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        print("MISSING", f); continue
    qa = json.load(open(os.path.join(HERE, stem + ".audioqa.json")))
    assert qa["pass"], (f, qa.get("fails"))
    assert os.path.exists(os.path.join(HERE, stem + "_cover.jpg")), stem
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    ents.append(dict(brand="IZ", code=CODES[src], file=f, cover=stem + "_cover.jpg",
                     cover_from=("designed still: frame-0 picture + title (frame 0 shows a lyric)" if src in COVER_STILL else "frame 0"),
                     lane="motivational", source=src, duration_s=round(d, 2),
                     youtube_title=title, caption=f"{msg}\n\n{tags}\n\n{CREDIT}", first_comment=fc,
                     publishAt=f"{date}T22:00:00Z", made_for_kids=False, platforms=["yt", "ig", "fb", "tiktok", "threads"],
                     audio_qa=dict(passed=True, mode="sung", lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"])))
man = dict(batch="IZ-motivational-march", brand="IZ", created="2026-12-15",
           notes=("Motivational lane, March 2027: one song every Sunday at 22:00Z (Mar 7 - Mar 28), same slot as February. "
                  "Locked treatment (moaz, Dec 8): no characters, no takeaway card, professional song + professional visuals, "
                  "vivid imagery. Growth rules: after the last sung line 'Next Sunday: <title>' (last song: 'Follow so you "
                  "don't miss it'), first_comment = a question (never a link), sung-mode clean-audio gate on each final file. "
                  "Each take was checked line by line (vocals separated, then transcribed) so every lyric line is sung. "
                  "Begin Again and Little Wins: the take's own clean first chorus was copied onto its repeat chorus over "
                  "the same backing, one musical period later (chorus_splice.py), because the repeat dropped words. "
                  "Visuals: public-domain NASA media (images.nasa.gov); no photo is reused from the Dec-Feb songs (One More "
                  "Try closes on the Artemis I launch clip used before). Brand marks on clothing and hardware (shirt "
                  "logos, a boat maker's name, spacecraft decals, a NASA logo on a truck) were painted out of the photos; "
                  "flags and mission patches stay. Music and vocals: free ACE-Step, -14 LUFS. 1080x1920 @ 60 fps. "
                  "NOT made for kids. "
                  "Rebuild: extras_engines/motivational/IZ91N (film.json + words.json + song.m4a) with "
                  "extras_engines/iz_motivational_photo.py; shots in extras_engines/motivational/feb/films.py."),
           count=len(ents), entries=ents)
json.dump(man, open(os.path.join(HERE, "manifest_motivational_march.json"), "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["code"], e["file"], e["duration_s"], "|", e["youtube_title"])
