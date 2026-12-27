"""lab_build.py - build any «طازة من المعمل» episode, a whole week, or the publish files.

  python lab_build.py list
  python lab_build.py sheet  FS-L005 OUT.png        one frame per caption line (QA)
  python lab_build.py frame  FS-L005 T OUT.png
  python lab_build.py render FS-L005 OUT.mp4
  python lab_build.py week   2027-01-02 OUTDIR      7 sheets + 1 week contact sheet
  python lab_build.py meta   OUTDIR                 FS-LNNN_publish.json for every episode
  python lab_build.py batch  i/n OUTDIR             render every n-th episode (GitHub matrix)
"""
import datetime as dt, importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab_kit import build, THEMES
import lab_slate_jan, lab_slate_feb, lab_slate_mar, lab_slate_apr, lab_slate_apr2027, lab_slate_remakes

AIR_SHIFT = dt.timedelta(days=-14)
FIRST = dt.date(2026, 12, 19)
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
HASH = "#فى_سبيل_العلم #طازة_من_المعمل #علوم #بحث_علمي"
CREDIT = ("🎵 Music: {track} by Kevin MacLeod (incompetech.com), CC BY 4.0\n"
          "🎨 Emoji art: Twemoji, CC BY 4.0")

def all_specs():
    specs = lab_slate_jan.S + lab_slate_feb.S + lab_slate_mar.S + lab_slate_apr.S + lab_slate_apr2027.S
    specs.sort(key=lambda s: s["date"])
    for s in specs:
        # moaz Dec 18 21:21Z "start tomorrow": the slate (written Jan 2 - Mar 31) airs 14 days earlier,
        # Sat Dec 19 2026 - Wed Mar 17 2027. Same weekdays, so themes and music are unchanged.
        s.setdefault("slate_date", s["date"])
        s["date"] = str(dt.date.fromisoformat(s["slate_date"]) + AIR_SHIFT)
        d = dt.date.fromisoformat(s["date"])
        s["n"] = (d - FIRST).days + 1
        s["code"] = f"FS-L{s['n']:03d}"
        assert DAYS[d.weekday()] == s["day"], (s["date"], s["day"])
    dates = [s["date"] for s in specs]
    assert len(dates) == len(set(dates)), "duplicate date"
    return specs

def episode(code):
    for s in lab_slate_remakes.S:          # remakes: own code, no air date yet (release owner picks the day)
        if s["code"] == code:
            s.setdefault("date", "remake")
            return build(s, s["tease"]), s
    specs = all_specs()
    for i, s in enumerate(specs):
        if s["code"] == code:
            nxt = specs[i + 1]["tease"] if i + 1 < len(specs) else None
            if os.environ.get("LAB_NO_PROMISE"):   # re-render for a non-daily air day: end card without كل يوم / بكرة
                s["promise"] = False
                nxt = ("🔬", "")                   # neutral sticker: don't hint at an episode that may not follow
            if s.get("module"):
                return importlib.import_module(s["module"]).EP, s
            return build(s, nxt), s
    raise KeyError(code)

def publish(s):
    theme, _, track = THEMES[s["day"]]
    theme = s.get("theme", theme)
    cite, url = s["src"]
    return {
        "code": s["code"], "date": s["date"], "slot_utc": "15:00", "publishAt": s["date"] + "T15:00:00Z", "theme": theme,
        "title": s["title"],
        "caption": f"{s['hook']}\n{HASH}\n\n📄 {cite}\n{url}\n\n" + CREDIT.format(track=track[:-4].replace('_', ' ')),
        "first_comment": f"{s['pin']}\n\n📄 رابط البحث: {url}",   # moaz Dec 21: study link in the first comment
        "badge": s["badge"],
    }

def main():
    # FS rule book (fisabil/FS_RULES.md) is binding on every FS path; the lab line is the SILENT lane (§2).
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import fs_rules
    fs_rules.assert_binding()
    a = sys.argv[1:]
    if a[0] == "list":
        for s in all_specs():
            print(s["code"], s["date"], s["day"], s["badge"], s["title"])
    elif a[0] in ("sheet", "frame", "render"):
        ep, s = episode(a[1])
        if a[0] == "sheet": ep.sheet(a[2])
        elif a[0] == "frame": ep.png(float(a[2]), a[3])
        else:
            ep.render(a[2]); print(f"{a[2]}: {ep.total:.1f}s")
    elif a[0] == "week":
        d0 = dt.date.fromisoformat(a[1]); out = a[2]; os.makedirs(out, exist_ok=True)
        for s in all_specs():
            if 0 <= (dt.date.fromisoformat(s["date"]) - d0).days < 7:
                ep, _ = episode(s["code"])
                ep.sheet(os.path.join(out, f"{s['code']}_sheet.png"))
                print(s["code"], f"{ep.total:.1f}s")
    elif a[0] == "meta":
        os.makedirs(a[1], exist_ok=True)
        for s in all_specs():
            with open(os.path.join(a[1], f"{s['code']}_publish.json"), "w") as f:
                json.dump(publish(s), f, ensure_ascii=False, indent=1)
    elif a[0] == "batch":
        i, n = map(int, a[1].split("/")); os.makedirs(a[2], exist_ok=True)
        for k, s in enumerate(all_specs()):
            if k % n == i:
                ep, _ = episode(s["code"])
                ep.render(os.path.join(a[2], f"{s['code']}.mp4"))
                print(s["code"], f"{ep.total:.1f}s", flush=True)

if __name__ == "__main__":
    main()
