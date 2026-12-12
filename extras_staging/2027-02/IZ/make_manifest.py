"""February 2027 Idiom Zoo ultra-shorts manifest (Thu/Sat 18:15Z). Run after the renders:
    python3 make_manifest.py  -> manifest_february.json (reads each clip's .audioqa.json + duration)."""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("IZ_FEB_DIR", "/home/user/feb/iz")
TAGS = "#LearnEnglish #EnglishIdioms #Idioms #{tag} #ESL #Shorts #IdiomZoo"
FOOT = "Animated cartoon. Music and vocals are AI-generated."

E = [  # (code, date, slug, source_episode, aired, idiom, meaning, emoji, tag, line, first_comment)
    ("IZ-E31", "2027-02-04", "over-the-moon", "IZ039", "2027-01-03", "Over the moon", "being extremely happy",
     "🌙", "OverTheMoon", "Happy as a bright balloon!",
     "What's the last thing that made you over the moon? 🌙👇"),
    ("IZ-E32", "2027-02-06", "hit-the-nail-on-the-head", "IZ035", "2026-12-30", "Hit the nail on the head",
     "saying or doing exactly the right thing", "🔨", "HitTheNailOnTheHead", "Exactly right, that's what you said!",
     "Who in your life always hits the nail on the head? 🔨👇"),
    ("IZ-E33", "2027-02-11", "bite-off-more-than-you-can-chew", "IZ037", "2027-01-01",
     "Bite off more than you can chew", "taking on more than you can handle", "🍔", "BiteOffMoreThanYouCanChew",
     "Too much at once is too much for you!",
     "Be honest: what did you bite off this week that was too big to chew? 🍔😅"),
    ("IZ-E34", "2027-02-13", "night-owl", "IZ019", "2026-12-14", "Night owl", "someone who stays up late",
     "🦉", "NightOwl", "Up so late, wise and proud!",
     "Night owl or early bird? Tell us what time you go to sleep 🦉🌙"),
    ("IZ-E35", "2027-02-18", "frog-in-your-throat", "IZ025", "2026-12-20", "A frog in your throat",
     "a hoarse, croaky voice", "🐸", "FrogInYourThroat", "Croaky voice, a scratchy note!",
     "What's your best trick to get rid of a frog in your throat? 🐸🍵"),
    ("IZ-E36", "2027-02-20", "in-hot-water", "IZ021", "2026-12-16", "In hot water", "being in trouble",
     "🔥", "InHotWater", "Uh oh, trouble, it's getting hotter!",
     "Tell us about the last time you landed in hot water 😬👇"),
    ("IZ-E37", "2027-02-25", "go-the-extra-mile", "IZ045", "2027-01-09", "Go the extra mile",
     "doing more than what is expected", "🏃", "GoTheExtraMile", "Do a little more and do it with a smile!",
     "Who went the extra mile for you this month? Give them a shout-out 👇"),
    ("IZ-E38", "2027-02-27", "turn-over-a-new-leaf", "IZ036", "2026-12-31", "Turn over a new leaf",
     "starting fresh and doing better", "🍃", "TurnOverANewLeaf", "A fresh new start, beyond belief!",
     "What new leaf are you turning over this year? 🍃👇"),
]


def dur(p):
    return round(float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode()), 2)


entries = []
for code, day, slug, ep, aired, idiom, meaning, emo, tag, line, fc in E:
    f = f"IZ-U-{slug}.mp4"
    qa = json.load(open(os.path.join(SRC, f"IZ-U-{slug}.audioqa.json")))
    assert qa["pass"], (f, qa["fails"])
    assert aired < day
    entries.append(dict(
        brand="IZ", code=code, file=f, lane="ultra_short", source_episode=ep, source_aired=aired,
        idiom=idiom, meaning=meaning, duration_s=dur(os.path.join(SRC, f)),
        youtube_title=f'What does "{idiom}" really mean? {emo}🎵 | Idiom Zoo',
        caption=(f'"{idiom}": do you know what it really means? {emo}🎵 It means {meaning}. '
                 f'"{line}" Sing it once, remember it forever.\n\n{TAGS.format(tag=tag)}\n\n{FOOT}'),
        first_comment=fc, publishAt=f"{day}T18:15:00Z",
        platforms=["yt", "ig", "fb", "tiktok", "threads"],
        audio_qa=dict(passed=True, mode="sung", lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                      clipped_samples=qa["clipped_samples"], sizzle_db=qa.get("sizzle_db"))))

man = dict(
    batch="IZ-february-extras", brand="IZ", created="2026-12-12",
    notes=("Eight Idiom Zoo ultra-shorts for February 2027, Thursdays and Saturdays 18:15Z (Feb 4 - Feb 27), "
           "never on Wednesdays (IZ long-form). Each loops the sung chorus hook of an episode that has already "
           "aired (source_episode / source_aired); the second hook line sings the meaning, matching the on-screen "
           "'= meaning' card. No idiom repeats a December/January ultra. New for February (moaz, Dec 8): "
           "'New idiom every day' follow chip over the last ~1.5 s after the meaning lands, first_comment = a "
           "question (never a link), tonal clean-audio SFX, and the sung-mode audio gate on each final file "
           "(all pass). 1080x1920 60 fps loops."),
    count=len(entries), entries=entries)
json.dump(man, open(os.path.join(HERE, "manifest_february.json"), "w"), indent=1, ensure_ascii=False)
print(len(entries), "entries")
for e in entries:
    print(e["code"], e["publishAt"][:10], e["file"], e["duration_s"], e["audio_qa"]["lufs"])
