"""Write publish/<SLUG>.desc.txt for a rendered long-form film.

    LF_TOPIC=<topic> python publish/film_desc.py <render_dir>

Keeps the render's _upload.txt text (intro, chapters, music line) and replaces its credit block with only the
CC BY attributions (images and clips) this film uses, taken from that same film-specific block. Public-domain /
CC0 items need no credit and are summarised in one line. Refuses to write on any ShareAlike / NC / ND licence."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import lf_topic as L

BAD = re.compile(r"(cc[- ]by[- ](sa|nc|nd)\b|\bby-(sa|nc|nd)\b|sharealike|share alike|noncommercial|noderiv)", re.I)


def clean(a):
    a = re.sub(r"<[^>]+>", "", a).strip()
    a = re.sub(r'"File:([^"]+?)(\.(jpe?g|png|tiff?|webm|ogv))?"', r'"\1"', a, flags=re.I)
    return a if a.startswith("•") else "• " + a


def main(rdir):
    T = L.T
    up = open(os.path.join(rdir, T.SLUG + "_upload.txt"), encoding="utf-8").read()
    head = up.split("\n", 2)[2] if up.startswith(T.TITLE) or " | " in up.split("\n", 1)[0] else up
    head = re.split(r"\n(IMAGE CREDITS|CC BY image credits)", head)[0].rstrip()
    # the render's own credit block lists exactly this film's images + clips (cut at 60 lines)
    blk = up.split("IMAGE CREDITS", 1)[1].split("\n", 1)[1] if "IMAGE CREDITS" in up else ""
    lines = [l for l in blk.splitlines() if l.startswith("•")]
    if "more (see CREDITS.txt)" in blk:                  # truncated: add the film's queries from credits.json
        db = {v["query"]: v for v in json.load(open(os.path.join(ROOT, "assets", "media", "credits.json"))).values()}
        for q, _src in L.queries():
            v = db.get(q)
            if v and v.get("attribution"):
                lines.append("• " + v["attribution"])
    out, pd = [], 0
    for l in lines:
        if BAD.search(l):
            raise SystemExit("REFUSE: non-commercial/ShareAlike credit: " + l)
        if re.search(r"\bCC BY\b|\bcc by\b", l) and not re.search(r"public domain|\bCC0\b|cc0|marked with", l, re.I):
            c = clean(l)
            if c not in out:
                out.append(c)
        else:
            pd += 1
    body = head + "\n\nNarration: synthesised voice. Footage and images: public domain (NASA and others), CC0 and CC BY works."
    if out:
        body += "\n\nCC BY credits:\n" + "\n".join(out)
    body += "\n\n" + getattr(T, "TAGS", "")
    if BAD.search(body):
        raise SystemExit("REFUSE: description mentions a non-commercial/ShareAlike licence")
    path = os.path.join(HERE, T.SLUG + ".desc.txt")
    open(path, "w", encoding="utf-8").write(body)
    print("wrote", path, len(body), "chars,", len(out), "CC BY credits,", pd, "PD/CC0 images")


if __name__ == "__main__":
    main(sys.argv[1])
