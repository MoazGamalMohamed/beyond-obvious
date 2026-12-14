"""March 2027 Idiom Zoo ultra-shorts manifest (Thu/Sat 18:15Z). Run in this folder after the renders
(each IZ-U-*.mp4 next to its .audioqa.json): python3 make_manifest.py -> manifest_march.json"""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TAGS = "#LearnEnglish #EnglishIdioms #Idioms #{tag} #ESL #Shorts #IdiomZoo"
FOOT = "Animated cartoon. Music and vocals are AI-generated."

E = [  # (code, date, slug, source_episode, aired, idiom, meaning, emoji, tag, line, first_comment)
    ("IZ-E47", "2027-03-04", "spill-the-beans", "IZ038", "2027-01-02", "Spill the beans", "telling a secret",
     "🤫", "SpillTheBeans", "Tell me the secret, you know what it means!",
     "Can you keep a secret, or do you always spill the beans? 🤫👇"),
    ("IZ-E48", "2027-03-06", "cold-feet", "IZ017", "2026-12-12", "Cold feet", "getting nervous and hesitating",
     "🥶", "ColdFeet", "Nervous now, want to retreat!",
     "What's something you got cold feet about, then did anyway? 🥶👇"),
    ("IZ-E49", "2027-03-11", "hit-the-books", "IZ009", "2026-12-04", "Hit the books", "studying hard",
     "📚", "HitTheBooks", "Read and learn in quiet nooks!",
     "What are you hitting the books for right now? 📚👇"),
    ("IZ-E50", "2027-03-13", "cry-over-spilled-milk", "IZ031", "2026-12-26", "Cry over spilled milk",
     "being upset about something you can't change", "🥛", "CryOverSpilledMilk", "What's done is done, smooth as silk!",
     "What's one small mistake you've finally stopped crying over? 🥛👇"),
    ("IZ-E51", "2027-03-18", "green-thumb", "IZ018", "2026-12-13", "Green thumb", "being skilled at growing plants",
     "🌱", "GreenThumb", "Plants grow tall when you are done!",
     "Green thumb or plant killer? Be honest 🌱😅"),
    ("IZ-E52", "2027-03-20", "ants-in-your-pants", "IZ026", "2026-12-21", "Ants in your pants",
     "being too restless to sit still", "🐜", "AntsInYourPants", "Wiggle, jiggle, hop and dance!",
     "What gives you ants in your pants: waiting in line or sitting in class? 🐜👇"),
    ("IZ-E53", "2027-03-25", "walking-on-eggshells", "IZ040", "2027-01-04", "Walking on eggshells",
     "being very careful not to upset someone", "🥚", "WalkingOnEggshells", "Tiptoe quiet, don't ring the bells!",
     "Have you ever had to walk on eggshells around someone? 🥚👇"),
    ("IZ-E54", "2027-03-27", "save-for-a-rainy-day", "IZ028", "2026-12-23", "Save it for a rainy day",
     "saving something for when you need it later", "☔", "SaveForARainyDay", "Keep a little, put it away!",
     "What are you saving for a rainy day? ☔👇"),
]


def dur(p):
    return round(float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode()), 2)


entries = []
for code, day, slug, ep, aired, idiom, meaning, emo, tag, line, fc in E:
    f = f"IZ-U-{slug}.mp4"
    qa = json.load(open(os.path.join(HERE, f"IZ-U-{slug}.audioqa.json")))
    assert qa["pass"], (f, qa["fails"])
    assert aired < day
    entries.append(dict(
        brand="IZ", code=code, file=f, lane="ultra_short", source_episode=ep, source_aired=aired,
        idiom=idiom, meaning=meaning, duration_s=dur(os.path.join(HERE, f)),
        youtube_title=f'What does "{idiom}" really mean? {emo}🎵 | Idiom Zoo',
        caption=(f'"{idiom}": do you know what it really means? {emo}🎵 It means {meaning}. '
                 f'"{line}" Sing it once, remember it forever.\n\n{TAGS.format(tag=tag)}\n\n{FOOT}'),
        first_comment=fc, publishAt=f"{day}T18:15:00Z",
        platforms=["yt", "ig", "fb", "tiktok", "threads"], made_for_kids=False,
        audio_qa=dict(passed=True, mode="sung", lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                      clipped_samples=qa["clipped_samples"], sizzle_db=qa.get("sizzle_db"))))

man = dict(
    batch="IZ-march-extras", brand="IZ", created="2026-12-14",
    notes=("Eight Idiom Zoo ultra-shorts for March 2027, Thursdays and Saturdays 18:15Z (Mar 4 - Mar 27), never on "
           "Wednesdays (IZ long-form). Each loops the sung chorus hook of an episode that has already aired "
           "(source_episode / source_aired); the second hook line sings the meaning, matching the on-screen "
           "'= meaning' card (long meanings now wrap onto two lines instead of running off the edges). No idiom "
           "repeats an earlier ultra. Same growth rules as February: 'New idiom every day' follow chip over the last "
           "~1.5 s after the meaning lands, first_comment = a question (never a link), tonal clean-audio SFX, and the "
           "sung-mode audio gate on each final file (all pass). 1080x1920 60 fps loops."),
    count=len(entries), entries=entries)
json.dump(man, open(os.path.join(HERE, "manifest_march.json"), "w"), indent=1, ensure_ascii=False)
print(len(entries), "entries")
for e in entries:
    print(e["code"], e["publishAt"][:10], e["file"], e["duration_s"], e["audio_qa"]["lufs"])
