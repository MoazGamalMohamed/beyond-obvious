# -*- coding: utf-8 -*-
"""Fi Sabil: the full reading script (every scheduled short, in posting order) for a native speaker to read aloud.

Each line is printed twice: large, with the tashkeel the gate checks (the same verified targets fs_make uses, in
context: a construct head shows its -it), and small, as written in the script. The recording of this reading is
the native reference the gate compares the voice against (fs_native_ref.py).

  python fs_script_doc.py OUT.html [dec|jan|all]      # then print to PDF (Chromium)
"""
import datetime, html, importlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "eps"))
import fisabil_tts as FT                                         # noqa: E402

WHO = {"E": "E ♀", "P": "P ♂"}


def codes(which="all"):
    """(code, slot) in posting order: Dec NN+6 (A 17:00Z, B 20:00Z) for 02-25, Jan NN-25 for 26-56."""
    out = []
    if which in ("dec", "all"):
        for n in range(2, 26):
            d = datetime.datetime(2026, 12, n + 6)
            out += [("FS-A%02d" % n, d.replace(hour=17)), ("FS-B%02d" % n, d.replace(hour=20))]
    if which in ("jan", "all"):
        for n in range(26, 57):
            d = datetime.datetime(2027, 1, n - 25)
            out += [("FS-A%02d" % n, d.replace(hour=17)), ("FS-B%02d" % n, d.replace(hour=20))]
    return out


def vocalize(text):
    """the script line with every word replaced by its verified target (in context), punctuation kept."""
    toks, tg, _cons, _br = FT.line_targets(text)
    it = iter(tg)
    return FT.TOK.sub(lambda m: next(it), text)


def episode(code):
    mod = importlib.import_module(code.replace("-", "_"))
    rows = []
    for i, ln in enumerate(mod.EP["lines"]):
        who, text = ln[0], ln[1]
        miss = FT.missing_words(text)
        rows.append(dict(n=i + 1, who=who, text=text, voc=vocalize(text) if not miss else text, miss=miss))
    return mod.EP.get("title", ""), rows


CSS = """
@font-face { font-family: Amiri; src: url('file://%(f)s/Amiri-Regular.ttf'); }
@font-face { font-family: Amiri; font-weight: bold; src: url('file://%(f)s/Amiri-Bold.ttf'); }
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
body { font-family: Amiri, serif; color: #111; }
.intro { direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 10.5pt; line-height: 1.45; }
.intro h1 { font-size: 17pt; margin: 0 0 6px; } .intro li { margin: 3px 0; }
h2.month { direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 15pt; border-bottom: 2px solid #333;
  margin: 18px 0 6px; page-break-before: always; }
.ep { page-break-inside: avoid; margin: 10px 0 14px; border: 1px solid #bbb; border-radius: 6px; padding: 6px 10px; }
.head { direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 10pt; color: #333; display: flex;
  justify-content: space-between; border-bottom: 1px solid #ddd; padding-bottom: 3px; margin-bottom: 4px; }
.head b { font-size: 11.5pt; color: #000; }
.title { direction: rtl; font-family: Amiri, serif; font-size: 12pt; }
table { width: 100%; border-collapse: collapse; direction: rtl; }
td { vertical-align: top; padding: 2px 4px; }
td.n { width: 46px; direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 8.5pt; color: #555;
  white-space: nowrap; padding-top: 9px; }
.voc { font-size: 19pt; line-height: 1.75; }
.plain { font-size: 11pt; color: #777; line-height: 1.3; }
"""

INTRO = """<div class="intro"><h1>Fi Sabil — full script to read aloud (%(what)s)</h1>
<p>%(n)d shorts, %(lines)d lines, in posting order. Your reading becomes the native reference: the voice is checked
word by word against how you say each word (vowels, length, shadda, ق, pauses).</p>
<ul>
<li>Read each line the way it should sound in the video: natural Egyptian, normal speed, both roles (E ♀ and P ♂).</li>
<li>The big line shows the harakat the voice aims for; the small grey line is the script as written.
If your natural reading differs from the harakat, <b>trust your reading</b> and put a mark next to the line.</li>
<li>Leave about 2 seconds of silence between lines and about 4 seconds between shorts. The … marks are not pause
instructions: pause inside a line only where you naturally would. Your pauses become the rule for the voice.</li>
<li>Any phone voice memo works. Split into as many files as you like and name each file by the first short in it
(e.g. <b>A07.m4a</b>), or send one long file in order. If you stumble, just say the line again.</li>
<li>No need to read the code or line numbers.</li>
</ul></div>"""


def render(which="all"):
    eps = [(c, slot) + episode(c) for c, slot in codes(which)]
    nlines = sum(len(e[3]) for e in eps)
    what = {"dec": "December 2026", "jan": "January 2027", "all": "December 2026 + January 2027"}[which]
    out = ["<!DOCTYPE html><html lang='ar'><head><meta charset='utf-8'><style>",
           CSS.replace("%(f)s", os.environ.get("FS_DOC_FONTS", "/tmp/fsdoc/fonts")), "</style></head><body>",
           INTRO % {"what": what, "n": len(eps), "lines": nlines}]
    month = None
    for code, slot, title, rows in eps:
        m = slot.strftime("%B %Y")
        if m != month:
            out.append(f"<h2 class='month'>{m}</h2>"); month = m
        out.append("<div class='ep'><div class='head'><span><b>%s</b> &nbsp; %s</span><span class='title'>%s</span></div><table>"
                   % (code[3:], slot.strftime("%a %b %d"), html.escape(title)))
        for r in rows:
            out.append("<tr><td class='n'>%s %d</td><td><div class='voc'>%s</div><div class='plain'>%s</div></td></tr>"
                       % (WHO.get(r["who"], r["who"]), r["n"], html.escape(r["voc"]), html.escape(r["text"])))
        out.append("</table></div>")
    out.append("</body></html>")
    return "\n".join(out), eps


if __name__ == "__main__":
    dst, which = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "all")
    page, eps = render(which)
    open(dst, "w", encoding="utf-8").write(page)
    bad = [(c, r["n"], r["miss"]) for c, _s, _t, rows in eps for r in rows if r["miss"]]
    print(f"{len(eps)} shorts, {sum(len(e[3]) for e in eps)} lines -> {dst}; lines not fully verified: {len(bad)}")
    for b in bad:
        print("  ", *b)
