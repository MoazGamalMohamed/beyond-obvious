"""Build manifest_motivational_april.json for the four April IZ motivational songs (Sundays 22:00Z)."""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CREDIT = "Music and vocals are AI-generated. Photos: NASA (public domain)."
COVER_T = {"IZ-917": 50.0, "IZ-918": 19.6, "IZ-919": 36.2, "IZ-920": 28.5}  # all four sing from 0 s: designed title still (song_cover.py t_bg)
CODES = {"IZ-917": "IZ-E68", "IZ-918": "IZ-E69", "IZ-919": "IZ-E70", "IZ-920": "IZ-E71"}  # after the IZ ultras IZ-E59..E67 (PR 391)
E = [
 ("2027-04-04", "IZ-MOT17_breathe", "IZ-917",
  "Breathe 🌬️ a song for when everything is loud | Idiom Zoo",
  "The phone keeps buzzing and your head won't stop. You don't have to fix it all tonight. 🌬️ One breath at a time.",
  "#motivation #breathe #calm #slowdown",
  "What helps you slow down when everything gets loud? 🌬️👇"),
 ("2027-04-11", "IZ-MOT18_speak-up", "IZ-918",
  "Speak Up 🗣️ a song for everyone learning a new language | Idiom Zoo",
  "Your accent tells where you have been. Every mistake lets the learning in. 🗣️ Say it anyway.",
  "#motivation #languagelearning #learnenglish #speakup",
  "Which language are you learning, and what was the first sentence you were proud of? 🗣️👇"),
 ("2027-04-18", "IZ-MOT19_stay-curious", "IZ-919",
  "Stay Curious 🔭 a song for everyone who keeps asking why | Idiom Zoo",
  "Every great idea started with a question. Keep asking the world why. 🔭 Every question is a door.",
  "#motivation #staycurious #curiosity #askwhy",
  "What's a 'why' question you still can't stop wondering about? 🔭👇"),
 ("2027-04-25", "IZ-MOT20_thank-you", "IZ-920",
  "Thank You 🙏 a song for the people who helped you get here | Idiom Zoo",
  "A teacher, a friend, a hand to hold. Nobody gets here alone. 🙏 Say thank you today.",
  "#motivation #gratitude #thankyou #kindness",
  "Who would you like to thank today, and what did they do for you? 🙏👇"),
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
                     cover_from=f"designed still: song title over the picture at {COVER_T[src]:.1f} s (song_cover.py; the vocal starts at 0 s)",
                     lane="motivational", source=src, duration_s=round(d, 2),
                     youtube_title=title, caption=f"{msg}\n\n{tags}\n\n{CREDIT}", first_comment=fc,
                     publishAt=f"{date}T22:00:00Z", made_for_kids=False, platforms=["yt", "ig", "fb", "tiktok", "threads"],
                     audio_qa=dict(passed=True, mode="sung", lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"])))
man = dict(batch="IZ-motivational-april", brand="IZ", created="2026-12-15",
           notes=("Motivational lane, April 2027: one song every Sunday at 22:00Z (Apr 4 - Apr 25), same slot as March. "
                  "Locked treatment (moaz, Dec 8): no characters, no takeaway card, professional song + professional visuals, "
                  "vivid imagery. Growth rules: after the last sung line 'Next Sunday: <title>' (last song: 'Follow so you "
                  "don't miss it'), first_comment = a question, sung-mode clean-audio gate on each final file. "
                  "Each take was checked line by line (vocals separated with Demucs, then transcribed with Whisper "
                  "medium.en; doubtful spots re-checked on the vocal stem alone) and only a take where every lyric line is "
                  "sung clearly was kept; most takes dropped or garbled a line. Speak Up and Stay Curious: the kept take "
                  "sings the chorus three times, so the timed captions follow all three (lyrics_sung.json next to each "
                  "song's film.json). Stay Curious: a wordless 'da da' intro was cut at a breath so the first line starts "
                  "at 0 s. All four sing from the first second, so each cover is a designed title still over the song's "
                  "strongest picture. Visuals: public-domain NASA media (images.nasa.gov); every photo was checked by id and by "
                  "picture content against all earlier songs, so none repeats. Brand marks were painted out (a cargo "
                  "ship's decals, a NASA logo on a spacesuit) and a scanned print's paper border trimmed (clean_marks.py); "
                  "flags, mission patches and name tags stay. Music and vocals: free ACE-Step, -14 LUFS. 1080x1920 @ 60 "
                  "fps. NOT made for kids. "
                  "Rebuild: extras_engines/motivational/IZ917..IZ920 (film.json + words.json + song.m4a) with "
                  "extras_engines/iz_motivational_photo.py; shots in extras_engines/motivational/feb/films.py; photos via "
                  "fetch_imgs.py then clean_marks.py."),
           count=len(ents), entries=ents)
json.dump(man, open(os.path.join(HERE, "manifest_motivational_april.json"), "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["code"], e["file"], e["duration_s"], "|", e["youtube_title"])
