"""April 2027 Idiom Zoo ultra-shorts manifest (Thu/Sat 18:15Z). Run in this folder after the renders
(each IZ-U-*.mp4 next to its .audioqa.json): python3 make_manifest.py -> manifest_april.json"""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TAGS = "#LearnEnglish #EnglishIdioms #Idioms #{tag} #ESL #Shorts #IdiomZoo"
FOOT = "Animated cartoon. Music and vocals are AI-generated."

E = [  # (code, date, slug, source_episode, aired, idiom, meaning, emoji, tag, sung line, first_comment)
    ("IZ-E59", "2027-04-01", "time-flies", "IZ096", "2027-03-01", "Time flies",
     "time seems to go by really fast", "⏰", "TimeFlies",
     "Time goes fast when you're busy playing!", "What makes time fly for you? ⏰👇"),
    ("IZ-E60", "2027-04-03", "two-left-feet", "IZ072", "2027-02-05", "Two left feet",
     "being clumsy, especially when dancing", "💃", "TwoLeftFeet",
     "Nope, it means you're clumsy when you dance!", "Can you dance, or do you have two left feet too? 💃👇"),
    ("IZ-E61", "2027-04-08", "last-straw", "IZ122", "2027-03-27", "The last straw",
     "one more small problem that makes you lose your patience", "🐪", "TheLastStraw",
     "Nope, it means one small thing too many!", "What was your last straw this week? 🐪👇"),
    ("IZ-E62", "2027-04-10", "play-it-by-ear", "IZ099", "2027-03-04", "Play it by ear",
     "deciding as you go, without a plan", "👂", "PlayItByEar",
     "You see what happens and decide instead!", "Do you like a plan, or do you play it by ear? 👂👇"),
    ("IZ-E63", "2027-04-15", "throw-in-the-towel", "IZ102", "2027-03-07", "Throw in the towel",
     "giving up and no longer trying", "🥊", "ThrowInTheTowel",
     "You give up and you're done with it!", "What's something you almost gave up on, but didn't? 💪👇"),
    ("IZ-E64", "2027-04-17", "judge-a-book", "IZ110", "2027-03-15", "Don't judge a book by its cover",
     "don't decide about something just from how it looks", "📖", "DontJudgeABookByItsCover",
     "Don't decide by looks, give it a try!", "Who surprised you once you got to know them? 📖👇"),
    ("IZ-E65", "2027-04-22", "sit-on-the-fence", "IZ111", "2027-03-16", "Sit on the fence",
     "not choosing a side", "🤷", "SitOnTheFence",
     "You stay in the middle and you can't decide!", "Pizza or tacos? No sitting on the fence! 👇"),
    ("IZ-E66", "2027-04-24", "call-it-a-day", "IZ093", "2027-02-26", "Call it a day",
     "stopping work for now", "🌙", "CallItADay",
     "Put work away and take a bow!", "What time do you usually call it a day? 🌙👇"),
    ("IZ-E67", "2027-04-29", "same-boat", "IZ116", "2027-03-21", "In the same boat",
     "being in the same tricky spot as someone else", "🚣", "InTheSameBoat",
     "We're stuck together, so help on the double!", "Who's in the same boat as you this week? 🚣👇"),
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
    batch="IZ-april-extras", brand="IZ", created="2026-12-21",
    notes=("Nine Idiom Zoo ultra-shorts for April 2027, Thursdays and Saturdays 18:15Z (Apr 1 - Apr 29), never on "
           "Wednesdays (IZ long-form). New window: the source episodes are the Feb-Mar kid-rap songs, whose chorus "
           "only shouts the phrase, so each ultra loops Kiki's two-line explain verse ('Nope, it means ...'), the "
           "part that sings the meaning. The loop end was measured on the separated vocal track so no word is cut "
           "and no payoff word leaks in; each verse was checked line by line (demucs vocal stem + Whisper medium.en) "
           "and verses with a blurred or wrong word were dropped. Every source episode aired before its slot "
           "(source_episode / source_aired); no idiom repeats an earlier ultra. Growth rules: a 'Next: ...' follow "
           "chip teases the next ultra in date order (open loop; the last one says 'New idiom every day'), "
           "first_comment = a question (never a link), tonal clean-audio SFX, sung-mode audio gate on each final "
           "file (all pass). 1080x1920 60 fps loops. Engine: extras_engines/iz/iz_micro.py with IZ_WINDOW=explain "
           "(see README.md)."),
    count=len(entries), entries=entries)
json.dump(man, open(os.path.join(HERE, "manifest_april.json"), "w"), indent=1, ensure_ascii=False)
print(len(entries), "entries")
for e in entries:
    print(e["code"], e["publishAt"][:10], e["file"], e["duration_s"], e["audio_qa"]["lufs"])
