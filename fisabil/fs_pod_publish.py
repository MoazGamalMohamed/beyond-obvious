"""Physics of Danger daily shorts (FS-Pxxx): take the cinematic thread's final voiced render and make it a
releasable episode (out/<code>/<code>.mp4 + publish.json), so fs_release.py schedules it like the A/B shorts.

  python -I fs_pod_publish.py FS-P013 /mnt/project-files/studio/fisabil_cine/daily_shorts/J13_..._voiced.mp4

The voice must already be installed (vo/<code>.json via fs_gate_install.py, route r5); fs_release checks the gate.
Slot: fs_schedule POD_ORDER / POD_HOUR (one a day, 13:00Z = 3 PM Cairo, from Dec 15 2026).
"""
import json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAGS = "#فى_سبيل_العلم #فيزياء_الخطر #سلامة #علوم"
# code: (title, description hook, pinned first comment). Titles: curiosity gap, one emoji (VIRAL_PLAYBOOK).
META = {
    "FS-P013": ("خلطت منظفين في الحمام… ليه ده ممكن يموّتك؟ ⚠️",
                "كلور + منظف تاني في حمام مقفول = غاز سام. اعرف تعمل إيه في ثواني ⚠️",
                "كنت تعرف إن الكلور مايتخلطش بأي منظف تاني؟ 👇"),
}


def main(code, mp4):
    if code not in META:
        sys.exit("no title/caption for %s in META" % code)
    t, hook, pin = META[code]
    out = os.path.join(HERE, "out", code)
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(mp4, os.path.join(out, code + ".mp4"))
    pub = dict(code=code, title=t, description=hook + "\n" + TAGS + "\n\n🎵 Original score (فيزياء الخطر)",
               pinned_comment=pin, made_for_kids=False, language="ar-EG", file=code + ".mp4", kind="pod")
    json.dump(pub, open(os.path.join(out, "publish.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("OK", code, os.path.getsize(os.path.join(out, code + ".mp4")), "bytes")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
