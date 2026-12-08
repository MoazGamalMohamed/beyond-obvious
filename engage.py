"""Brand-voice engagement comments, posted by each brand's own account right
after a video goes live: a question that pulls replies (or a tease of the next
video). Never a follow/subscribe nudge or a link: links in comments don't help
discovery and can cut reach on TikTok/Instagram (moaz, Dec 8 2026).

A schedule item can carry its own "first_comment" (written by production for
that exact video); otherwise one of the brand's lines below is used, rotated by
video id so neighbouring posts differ. Keep brands separate: each key is used
only on that brand's own accounts.
"""
import zlib

POOLS = {
    "BO": [
        "Did you know this before today? Tell us in one word 👇",
        "What should we explain next? The best idea gets its own video 🔬",
        "Tag the friend who would never believe this 😄",
        "Which part surprised you most? 👇",
    ],
    "WL": [
        "Would you have guessed it? 👀 Answer before you read the comments!",
        "Drop your wildest 'what if' below. Watt might test it next 💡",
        "Tag someone who needs to see this myth busted 😄",
        "Team 'knew it' or team 'no way'? 👇",
    ],
    "IZ": [
        "Which idiom should Kiki & Bruno sing next? 🎵",
        "Did you know what this idiom really means? Tell us in your language 🌍",
        "Tag a friend who is learning English 🐶🦜",
        "What's the funniest idiom in your language? Bruno wants to act it out 👇",
    ],
    "FS": [
        "كنت تعرف المعلومة دي قبل كده؟ قولنا في كومنت 👇",
        "عايزين نشرح إيه في الفيديو الجاي؟ اكتب فكرتك وممكن نعملها 🔬",
        "منشن صاحبك اللي لازم يعرف الحتة دي 😄",
        "إيه أكتر حاجة صدمتك؟ 👇",
    ],
}

# schedule file per brand, used to find a video's own "first_comment"
SCHEDULES = {"BO": "schedule.json", "WL": "schedule_whatiflab.json",
             "IZ": "schedule_idiomzoo_meta.json", "FS": "schedule_fisabil.json"}


def _key(text):
    return " ".join((text or "").split())[:80]


def pick(brand, media_id, caption="", items=None):
    """The comment for one video: its schedule item's first_comment if the
    caption matches one, else a rotating brand line."""
    k = _key(caption)
    if k and items:
        for it in items:
            ik = _key(it.get("caption") or it.get("title"))
            if ik and (k.startswith(ik) or ik.startswith(k)) and it.get("first_comment"):
                return it["first_comment"]
    pool = POOLS[brand]
    return pool[zlib.crc32(str(media_id).encode()) % len(pool)]
