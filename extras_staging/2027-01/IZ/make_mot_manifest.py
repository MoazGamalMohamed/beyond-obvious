"""Build manifest_motivational_january.json for the five January IZ motivational songs (Sundays 22:00Z)."""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CREDIT = "Music and vocals are AI-generated. Photos and footage: NASA (public domain)."
E = [
 ("2027-01-03", "IZ-MOT04_page-one", "IZ-904",
  "Page One 📖 a song for a fresh start | Idiom Zoo",
  "Yesterday closed like a book. The page is clean and the pen is yours. ✍️ Write it bold.",
  "#motivation #newyear #freshstart #newbeginnings #Shorts #IdiomZoo"),
 ("2027-01-10", "IZ-MOT05_show-up", "IZ-905",
  "Show Up 🚀 a song for the days the fire burns low | Idiom Zoo",
  "Nobody gets great in a day. Some days the fire burns low, and you show up anyway. 🔥 Little by little is enough.",
  "#motivation #consistency #discipline #keepgoing #Shorts #IdiomZoo"),
 ("2027-01-17", "IZ-MOT06_bigger-than-your-fear", "IZ-906",
  "Bigger Than Your Fear 🏔️ a song for when doubt gets loud | Idiom Zoo",
  "The mountain never asked your size, only if you would climb. 🏔️ Take a breath and step in. You are bigger than your fear.",
  "#motivation #courage #fear #believeinyourself #Shorts #IdiomZoo"),
 ("2027-01-24", "IZ-MOT07_deep-roots", "IZ-907",
  "Deep Roots 🌱 a song for when growth feels slow | Idiom Zoo",
  "Years in the dark with no sign of spring. Roots grow first, where nobody sees. 🌱 You've been growing all along.",
  "#motivation #patience #growth #keepgoing #Shorts #IdiomZoo"),
 ("2027-01-31", "IZ-MOT08_look-how-far", "IZ-908",
  "Look How Far 🌍 a song for when you forget how far you've come | Idiom Zoo",
  "Remember the nights you couldn't see the way? Every step you thought was small got you here. 🌍 Turn around and look.",
  "#motivation #progress #selfgrowth #proudofyou #Shorts #IdiomZoo"),
]
ents = []
for date, stem, src, title, msg, tags in E:
    f = stem + ".mp4"
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        print("MISSING", f); continue
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    ents.append(dict(brand="IZ", file=f, cover=stem + "_cover.jpg", lane="motivational", source=src, duration_s=round(d, 2),
                     youtube_title=title, caption=f"{msg}\n\n{tags}\n\n{CREDIT}", publishAt=f"{date}T22:00:00Z",
                     made_for_kids=False, platforms=["yt", "ig", "fb", "tiktok", "threads"]))
man = dict(batch="IZ-motivational-january", brand="IZ", created="2026-12-08",
           notes=("Motivational lane, January 2027: one song every Sunday at 22:00Z (Jan 3 - Jan 31), same slot as December. "
                  "Locked treatment (moaz, Dec 8): no characters, no takeaway card, professional song + professional visuals, "
                  "more and more vivid imagery. New in January: real NASA motion footage (launch, pad drone, sunrise, plant "
                  "time-lapse) cut between the photos. All visuals are public-domain NASA media (images.nasa.gov; metadata checked, "
                  "no 'internal use', slate, timecode or watermark frames). Music and vocals: free ACE-Step, -14 LUFS. "
                  "58 s, 1080x1920 @ 60 fps. NOT made for kids (general audience). Rebuild: micro_tests/motivational/IZ90N "
                  "(film.json + words.json + song.m4a) with micro_tests/iz_motivational_photo.py."),
           count=len(ents), entries=ents)
json.dump(man, open(os.path.join(HERE, "manifest_motivational_january.json"), "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["file"], e["duration_s"], "|", e["youtube_title"])
