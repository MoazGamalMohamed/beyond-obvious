# -*- coding: utf-8 -*-
"""Fi Sabil films: the reading script for moaz (the native reference for every film line, like the shorts' reading).

  python films/films_doc.py OUT.html F01,F02,F03      # then print to PDF (Chromium, see __main__)

Each line is printed as written (with the tashkeel the script carries). His recording becomes the reference the film
voice is checked against, word by word and line by line (fs_native_ref.py), before any picture is made.
"""
import html, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("FS_DOC_FONTS", "/tmp/fsdoc/fonts")
WHO = {"E": "E ♀", "P": "P ♂"}


def load(code):
    spec = importlib.util.spec_from_file_location(code, os.path.join(HERE, f"FS_{code}.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


CSS = """
@font-face { font-family: Amiri; src: url('file://%(f)s/Amiri-Regular.ttf'); }
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
body { font-family: Amiri, serif; color: #111; }
.intro { direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 10.5pt; line-height: 1.45; }
.intro h1 { font-size: 17pt; margin: 0 0 6px; } .intro li { margin: 3px 0; }
h2.film { direction: rtl; font-size: 20pt; border-bottom: 2px solid #333; margin: 18px 0 6px; page-break-before: always; }
h2.film span { direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 11pt; color: #555; float: left; }
.ch { page-break-inside: avoid; margin: 8px 0 12px; border: 1px solid #bbb; border-radius: 6px; padding: 6px 10px; }
.chh { direction: rtl; font-size: 13pt; color: #333; border-bottom: 1px solid #ddd; margin-bottom: 4px; }
table { width: 100%%; border-collapse: collapse; direction: rtl; }
td { vertical-align: top; padding: 2px 4px; }
td.n { width: 64px; direction: ltr; font-family: 'DejaVu Sans', sans-serif; font-size: 8.5pt; color: #555;
  white-space: nowrap; padding-top: 10px; }
.t { font-size: 20pt; line-height: 1.7; }
"""

INTRO = """<div class="intro"><h1>Fi Sabil films, January 2027: script to read aloud</h1>
<p>%(films)d films, %(lines)d lines, about %(mins)d minutes of reading (about 6 minutes a film). Your reading becomes the
native reference for the film voice, exactly like your reading of the shorts: every line is voiced and checked
against how you say it before any picture is made.</p>
<ul>
<li>Read each line the way it should sound in the film: natural Egyptian, normal speed, both roles (E ♀ and P ♂).</li>
<li>If a word in the script is not how an Egyptian would say it, <b>say it your way</b> and put a mark next to the
line. Your version wins.</li>
<li>Leave about 2 seconds between lines and about 4 seconds between chapters. Pause inside a line only where you
naturally would.</li>
<li>Any phone voice memo works: one file per film (e.g. <b>F01.m4a</b>) or one long file in order. If you stumble,
just say the line again.</li>
<li>Short on time? Read film 1 first (Jan 15). Films 2 and 3 can follow within the week.</li>
</ul></div>"""


def render(codes):
    films = [(c, load(c)) for c in codes]
    nl = sum(len(m.SCRIPT) for _, m in films)
    nw = sum(len(t.split()) for _, m in films for _c, _w, t, _v in m.SCRIPT)
    out = ["<!DOCTYPE html><html lang='ar'><head><meta charset='utf-8'><style>", CSS % {"f": FONTS},
           "</style></head><body>", INTRO % {"films": len(films), "lines": nl, "mins": round(nw / 130)}]
    for code, m in films:
        names = dict(m.CHAPTERS)
        out.append(f"<h2 class='film'>{html.escape(m.TITLE)} <span>{code} · {m.SLOT[:10]}</span></h2>")
        cur, n = None, 0
        for ch, who, text, _v in m.SCRIPT:
            if ch != cur:
                if cur is not None:
                    out.append("</table></div>")
                out.append(f"<div class='ch'><div class='chh'>{html.escape(names.get(ch) or {'cold': 'البداية', 'end': 'النهاية'}.get(ch, ch))}</div><table>")
                cur = ch
            n += 1
            out.append(f"<tr><td class='n'>{WHO.get(who, who)} {code}-{n:03d}</td><td><div class='t'>{html.escape(text)}</div></td></tr>")
        out.append("</table></div>")
    out.append("</body></html>")
    return "\n".join(out), nl, nw


if __name__ == "__main__":
    dst, codes = sys.argv[1], sys.argv[2].split(",")
    page, nl, nw = render(codes)
    open(dst, "w", encoding="utf-8").write(page)
    print(f"{len(codes)} films, {nl} lines, {nw} words -> {dst}")
    if dst.endswith(".html") and len(sys.argv) > 3:          # also print to PDF with the preinstalled Chromium
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page()
            pg.goto("file://" + os.path.abspath(dst)); pg.wait_for_timeout(500)
            pg.pdf(path=sys.argv[3], format="A4", print_background=True)
            b.close()
        print("pdf ->", sys.argv[3])
