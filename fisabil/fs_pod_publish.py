"""Physics of Danger daily shorts (FS-Pxxx): take the cinematic thread's final voiced render and make it a
releasable episode (out/<code>/<code>.mp4 + publish.json), so fs_release.py schedules it like the A/B shorts.

  python -I fs_pod_publish.py FS-P013 /mnt/project-files/studio/fisabil_cine/daily_shorts/J13_..._voiced.mp4

The voice must already be installed (vo/<code>.json via fs_gate_install.py, route r5); fs_release checks the gate.
Slot: fs_schedule POD_ORDER / POD_HOUR (one a day, 13:00Z = 3 PM Cairo, from Dec 15 2026).
"""
import json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAGS = "#فى_سبيل_العلم #فيزياء_الخطر #سلامة #علوم"
# «حصل فعلاً» true-story shorts (FS-Txxx, story thread; slot fs_schedule STORY_HOUR = 18:30Z = 8:30 PM Cairo since Dec 17 (was 11:00Z))
TAGS_T = "#فى_سبيل_العلم #حصل_فعلا #قصة_حقيقية #نجاة"
CREDIT_T = '🎵 Music: "Darkest Child" by Kevin MacLeod (incompetech.com), CC BY 4.0'
# code: (title, description hook, pinned first comment). Titles: curiosity gap, one emoji (VIRAL_PLAYBOOK).
META = {
    "FS-P013": ("خلطت منظفين في الحمام… ليه ده ممكن يموّتك؟ ⚠️",
                "كلور + منظف تاني في حمام مقفول = غاز سام. اعرف تعمل إيه في ثواني ⚠️",
                "كنت تعرف إن الكلور مايتخلطش بأي منظف تاني؟ 👇"),
    "FS-P014": ("وصّلت كابلات البطارية… ليه ممكن تنفجر في وشك؟ ⚡",
                "البطارية وهي بتشحن بيطلع منها هيدروجين، وآخر طرف بتوصّله بيعمل شرارة. اعرف الترتيب الصح ⚡",
                "كنت تعرف إن آخر طرف لازم يتوصّل على حديد الموتور مش على البطارية؟ 👇"),
    "FS-P015": ("عيل وقع في الترعة… ليه لو نطيت وراه ممكن تغرقوا انتو الاتنين؟ 🌊",
                "اللي بيغرق بيتعلق في أي حاجة قدامه… حتى لو هي انت. اعرف تنقذه صح من غير ما تنزل وراه 🌊",
                "كنت تعرف إن أول حاجة تعملها إنك ترمي له حاجة بتعوم، مش إنك تنط وراه؟ 👇"),
    "FS-T001": ("وقعت من طيارة ٣ كيلومتر فوق الأمازون… وعاشت ✈️",
                "بنت عندها ١٧ سنة وقعت من طيارة من فوق السحاب… وعاشت",
                "لو كنت لوحدك في الغابة ١١ يوم، كنت هتعمل إيه عشان تعيش؟ 👇"),
    "FS-T002": ("غرق مركبه في قاع البحر… وعاش ٣ أيام 🌊",
                "مركب غرقت لتحت البحر، وبعد تلت أيام الغطاسين لقيوا راجل… لسه عايش",
                "تخيل نفسك محبوس تحت البحر ٣ أيام في الضلمة… كنت هتصمد؟ 👇"),
}


def main(code, mp4):
    if code not in META:
        sys.exit("no title/caption for %s in META" % code)
    t, hook, pin = META[code]
    out = os.path.join(HERE, "out", code)
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(mp4, os.path.join(out, code + ".mp4"))
    story = code.startswith("FS-T")
    desc = hook + "\n" + (TAGS_T + "\n\n" + CREDIT_T if story else TAGS + "\n\n🎵 Original score (فيزياء الخطر)")
    pub = dict(code=code, title=t, description=desc, pinned_comment=pin, made_for_kids=False, language="ar-EG",
               file=code + ".mp4", kind="story" if story else "pod")
    json.dump(pub, open(os.path.join(out, "publish.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("OK", code, os.path.getsize(os.path.join(out, code + ".mp4")), "bytes")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
