"""webpage.py: everything a web page of one lecture needs, in one file page.json (read by the program that builds the site).
   python webpage.py L01 FOLDER      FOLDER = the delivered files of the lecture (L01_notes.pdf, L01_code.zip, L01_cover.jpg, L01_publish.txt, L01_ar.srt, L01_en.srt, L01_720p.mp4 or L01_video.mp4 for the length)
Sources: L01/page.txt (title, question, what one must know, main results: kind | Arabic | English), the text for YouTube (summary, chapters), the captions (transcript with times),
the bibliography of the notes (references with their links), and the state file of the uploads (video id, date).
A problem session (P01, P02, ..) has kind "problems", its own number "session", the numbers of its lectures (page.txt: lectures | 1 2) and its papers in page.txt (ref | text | link); it has no notes of its own."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); code, D = sys.argv[1:3]; SRC = 'M' + code[1:] if code[0] == 'L' else code; STATE = os.path.join(os.environ.get('AUTOPOST', '/mnt/project-files/studio/autopost'), 'state_fs_mechanics_yt.json')
read = lambda *p: open(os.path.join(*p), encoding='utf-8').read(); rows = [[x.strip() for x in l.split('|')] for l in read(HERE, SRC, 'page.txt').split('\n') if l.strip()]
one = lambda k: next(dict(ar=r[1], en=r[2]) for r in rows if r[0] == k); sec = lambda s: sum(int(x) * 60 ** i for i, x in enumerate(reversed(s.split(':'))))


def plain(t):                                                              # TeX of the bibliography as plain text
    for a, b in ((r'\dots\ ', '... '), (r'\dots', '...'), (r'\alpha', 'α'), (r'\beta', 'β'), (r'\pi', 'π'), (r'\c{c}', 'ç'), (r'{\aa}', 'å'), (r'\aa', 'å'), (r'\times', '×'), (r'10^{-7}', '10⁻⁷'), (r'\v{z}', 'ž'), (r'{\o}', 'ø'), (r'\%', '%'), (r'\.{Z}', 'Ż'), (r'\.Z', 'Ż'), (r'\v{s}', 'š'), (r'\"{o}', 'ö'), (r'\"{u}', 'ü'), (r"\'in", 'ín'), (r"\'i", 'í'), (r"\'o", 'ó'), (r"\'a", 'á'), (r'\_', '_'), (r"\'e", 'é'), (r'\"a', 'ä'), (r'\"o', 'ö'), (r'\"u', 'ü'), (r'\"U', 'Ü'), (r'\"O', 'Ö'), (r'\"A', 'Ä'), (r"\'{e}", 'é'), (r'{\ss}', 'ß'), (r'\ss{}', 'ß'), (r'\ss ', 'ß'), (r'\`a', 'à'), (r'\`e', 'è'), (r'\v{c}', 'č'), (r'\o ', 'ø'), ('---', ', '), ('--', '–'), ('~', ' '), (r'\,', ' '), (r'\&', '&')): t = t.replace(a, b)
    t = re.sub(r' (?:to|of) \\cite\{[^}]*\}', '', t); t = re.sub(r'\\href\{[^}]*\}\{([^}]*)\}', r'\1', t); t = re.sub(r'\\(?:emph|textbf|textit|mathrm|LR|foreignlanguage\{english\})\{([^{}]*)\}', r'\1', t); t = re.sub(r'\$([^$]*)\$', r'\1', t); assert not re.search(r'[\\{}]', t), t; return ' '.join(t.split()).replace('``', '“').replace("''", '”')


def srt(lang):
    out = []
    for b in read(D, '%s_%s.srt' % (code, lang)).strip().split('\n\n'):
        n, t, *x = b.split('\n'); h, m, s = t.split(' --> ')[0].replace(',', '.').split(':'); out.append(dict(t=round(int(h) * 3600 + int(m) * 60 + float(s), 1), text=' '.join(x)))
    return out


ar, en = (x.strip().split('\n') for x in read(D, code + '_publish.txt').split('=== EN ===')); chap = lambda L: [(sec(m[1]), m[2]) for l in L if (m := re.match(r'(\d+:\d\d(?::\d\d)?) (.+)', l))]; A, E = chap(ar), chap(en); assert [a for a, _ in A] == [e for e, _ in E] and A[0][0] == 0
PROB = code[0] == 'P'; tex = '' if PROB else read(HERE, SRC, 'notes', 'notes.tex'); refs = [dict(text=r[1], url=r[2]) for r in rows if r[0] == 'ref'] + [dict(text=plain(m), url=(re.search(r'\\href\{([^}]*)\}', m) or [None, None])[1]) for m in re.findall(r'\\bibitem\{[^}]*\}\s*(.+)', tex)]
up = json.load(open(STATE))['uploaded'].get(code) if os.path.exists(STATE) else None; kinds = dict(notes='_notes.pdf', code='_code.zip', cover='_cover.jpg', captions_ar='_ar.srt', captions_en='_en.srt'); T = {k: srt(k) for k in ('ar', 'en')}
page = dict(course=dict(ar='الميكانيكا التحليلية: من الصفر إلى حدود البحث', en='Analytical mechanics: from zero to the edge of research'), **(dict(kind='problems', session=int(code[1:]), lectures=[int(x) for x in next(r[1] for r in rows if r[0] == 'lectures').split()]) if PROB else dict(kind='lecture', lecture=int(code[1:]))), title=one('title'), question=one('question'), needs=one('needs'), summary=dict(ar=[p for p in ar[3:9] if p and 'https:' not in p][:2], en=[p for p in en[:6] if p and 'https:' not in p][:2]),
            results=[dict(ar=r[1], en=r[2]) for r in rows if r[0] == 'result'], video=dict(youtube_id=up and up['id'], premiere=up and up['publishAt'], title_ar=ar[0].removeprefix('TITLE: '), title_en=ar[1].removeprefix('TITLE (en): '), language='ar', duration_s=round(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', next(f for f in (os.path.join(D, code + x) for x in ('_720p.mp4', '_video.mp4')) if os.path.exists(f))])), 1)),
            chapters=[dict(t=t, ar=a, en=e) for (t, a), (_, e) in zip(A, E)], files=[dict(kind=k, name=code + s, bytes=os.path.getsize(os.path.join(D, code + s)), **({k2: one(k0)[k2] for k2 in ('ar', 'en')} if (k0 := dict(notes='contents', code='code').get(k)) else {})) for k, s in kinds.items() if not (PROB and k == 'notes')], references=refs, transcript=T)
json.dump(page, open(os.path.join(D, 'page.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(code, page['title'], len(refs), 'references', [len(T[k]) for k in T], 'transcript rows', len(A), 'chapters'); print(*page['summary']['ar'], sep='\n'); print(*(r['text'] + '  ' + str(r['url']) for r in refs), sep='\n')
