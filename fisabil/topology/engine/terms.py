#!/usr/bin/env python3
"""The course's list of Arabic terms (terms.json) and what is made from it.
  terms.py sources TERMS.parquet   look every name up in the dictionaries and write the ones that have it into terms.json (needs pandas);
                                   the file: huggingface.co/datasets/forzagreen/arabterm (147 dictionaries of ALECSO, the academies, IEC; CC BY 4.0)
  terms.py table LNN               the glossary of one lecture (LaTeX, to standard output): the terms that its script or notes use
  terms.py put LNN ...             write that glossary into LNN/notes/notes.tex, before the references
  terms.py pictures LNN ...        write one paragraph with the standard names of the picture words (bridge, house, seat ...) under the first paragraph of the notes
  terms.py check                   old names that are still in a script, on a board or in the notes
  terms.py web                     the whole list for the website (JSON, to standard output)"""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FILE = os.path.join(HERE, 'terms.json')
A, Z = '% glossary: made by engine/terms.py', '% end of the glossary'
strip = lambda s: re.sub('[\u064b-\u0652\u0670\u0640+]', '', s)
latin = lambda s: re.sub(r"[A-Za-z](?:[A-Za-z0-9 .'/\u2013-]*[A-Za-z0-9])?", lambda m: r'\en{' + m[0] + '}', s)      # English words inside an Arabic line keep their order
def norm(s):
    """the bare words: no vowels, one form of alef, yeh and teh marbuta, no article"""
    s = re.sub(r'\([^)]*\)', '', re.sub('[أإآٱ]', 'ا', strip(s)).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', ''))
    return ' '.join(re.sub('^(وال|ال)', '', w) if len(w) > 4 else w for w in re.findall('[\u0621-\u064a]+', s))
def load(): return json.load(open(FILE, encoding='utf-8'))
def text(n):
    r = lambda p: open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    return r(f'{HERE}/{n}/script.txt'), re.sub(re.escape(A) + '.*?' + re.escape(Z), '', r(f'{HERE}/{n}/notes/notes.tex'), flags=re.S)      # without the glossary itself

def sources(path):
    import pandas as pd
    D = load(); K = list(D['dictionaries']); T = pd.read_parquet(path, columns=['arabic', 'english', 'dictionary']); T = T[T.dictionary.isin(K)]; by = {}
    key = lambda e: re.sub(r'[^a-z0-9 ]', '', str(e).lower().replace('-', ' ')).strip()
    for a, e, d in zip(T.arabic, T.english, T.dictionary): by.setdefault(key(e), []).append((str(a), d))
    for t in D['terms']:
        hit = {d for k in [t['en'], *t.get('keys', [])] for a, d in by.get(key(k), []) if norm(t['ar']) in [norm(p) for p in re.split(r'[،,؛;/|]| أو | \. ', a)]}
        t['src'] = [d for d in K if d in hit]
    save(D); print(len(D['terms']), 'terms,', sum(bool(t['src']) for t in D['terms']), 'in a dictionary,', sum(bool(t.get('near')) for t in D['terms']), 'with a close form')
def save(D):
    body = ',\n'.join('  ' + json.dumps(t, ensure_ascii=False) for t in D['terms']); head = {k: v for k, v in D.items() if k != 'terms'}
    open(FILE, 'w', encoding='utf-8').write(json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n "terms": [\n' + body + '\n ]\n}\n')

def named(n):
    """the English names that a lecture gives: \\en{...} in the notes, spoken English lines, names written on the board"""
    a, b = text(n); js = ' '.join(open(p, encoding='utf-8').read() for p in sorted(glob.glob(f'{HERE}/{n}/scenes/*.js')))
    s = re.findall(r'\\en\{([^{}]*)\}', b) + re.findall(r'\|en:([^\n~]*)', a) + re.findall(r"'([A-Z][^'\\]{2,70})'", js) + re.findall(r'"([A-Z][^"\\]{2,70})"', js)
    return {plain(x) for x in s}
def plain(e):
    e = re.sub(r'[^a-z0-9 ]', '', e.lower().replace('--', ' ').replace('-', ' ').replace('–', ' ').replace("'s", '')); e = re.sub(r'^(the|a|an) ', '', ' '.join(e.split()))
    return ' '.join(re.sub('ices$', 'ix', w) if w.endswith('ices') else w[:-1] if w.endswith('s') and not w.endswith(('ss', 'us', 'is')) and len(w) > 3 else w for w in e.split())
def used(n):
    """a term is in a lecture when the lecture gives its English name, or when its Arabic name stands in the script or the notes and the English one in the captions"""
    a, b = text(n); ar = f' {norm(a)} {norm(b)} '; s = named(n); f = f'{HERE}/{n}/en.txt'; e = f" {plain(re.sub('[|\\s]+', ' ', open(f, encoding='utf-8').read()))} {' '.join(s)} "; out = []
    for t in load()['terms']:
        K = [plain(k) for k in [t['en'], *t.get('also', [])]]; w = norm(t['ar'])
        if any(k in s for k in K) or (not t.get('exact') and any(f' {k} ' in e for k in K) and re.search(rf' [وفبكل]?(ا?ل)?{re.escape(w)}(ه|ها|هما|ات|ين|ان)? ', ar)): out.append(t)
    return out
def table(n): print(glossary(n))
def glossary(n):
    D = load(); d = D['dictionaries']; seen = []; esc = lambda s: s.replace('&', r'\&'); o = [r'\section*{مسرد المصطلحات}']
    body = norm(re.sub(re.escape(A) + '.*?' + re.escape(Z), '', re.sub(re.escape(P) + '.*?' + re.escape(Q), '', text(n)[1], flags=re.S), flags=re.S)); nick = lambda t: t.get('nick') if t.get('nick') and norm(t['nick']) in body else ''   # a nickname only where the notes use it
    o.append('هذه أسماء المحاضرة بالعربيّة والإنجليزيّة. وفي العمود الأخير المعجم الذي نجد فيه الاسم نفسه، أو أقرب صيغة إليه. وإذا لم نجده في معجم كتبنا أنّه من الأبحاث.')
    o.append(r'\begingroup\small\begin{longtable}{@{}>{\raggedleft\arraybackslash}p{4.6cm}>{\raggedright\arraybackslash}p{4.8cm}>{\raggedleft\arraybackslash}p{5.8cm}@{}}\toprule المصطلح & \en{English} & أين نجده\\\midrule\endhead\bottomrule\endfoot')
    for t in used(n):
        src = t.get('src', [])[:2]; seen += [s for s in src if s not in seen]
        w = '؛ '.join(d[s]['short'] for s in src) or (f"قريب منه: {latin(t['near'])}" if t.get('near') else 'من الأبحاث')
        if t.get('note'): w += '. ' + t['note']
        o.append(rf"{esc(t['ar'])}{' (لقبه: ' + nick(t) + ')' if nick(t) else ''} & \en{{{esc(t['en'])}}} & {esc(w)}\\")
    full = '؛ '.join(f"«{d[s]['short']}» هو {latin(d[s]['full'])}" for s in seen)
    o.append(r'\end{longtable}\endgroup'); o.append(rf"المعاجم: {full}. قرأناها في مجموعة البيانات \en{{\href{{{D['data']['url']}}}{{arabterm}}}} (\en{{{D['data']['licence']}}}).")
    return '\n'.join(o)
def put(*L):
    for n in L:
        p = f'{HERE}/{n}/notes/notes.tex'; s = open(p, encoding='utf-8').read(); s = re.sub(re.escape(A) + '.*?' + re.escape(Z) + r'\n+', '', s, flags=re.S)
        i = s.find(r'\section*{المراجع}'); i = i if i > 0 else re.search(r'(\\begin\{english\}\s*)?\\begin\{thebibliography\}', s).start(); s = s[:i] + f'{A}\n{glossary(n)}\n{Z}\n\n' + s[i:]
        open(p, 'w', encoding='utf-8').write(s); print(n, len(used(n)), 'terms')

PICTURES = [('جسر|جسور|جسران|جسرين|جسرا|جسري', 'الجسر هو القفز (\\en{hopping}) من مكان إلى مكان'), ('بيت|بيوت|بيتان|بيتين|بيتا', 'البيت هو الخليّة الأوّليّة (\\en{unit cell})'),
    ('مقعد|مقاعد|مقعدا|مقعدان|مقعدين', 'المقعد حالة كمّيّة (\\en{quantum state}) تتّسع لإلكترون واحد'), ('شارع|شوارع|شارعا|شارعان|شارعين', 'الشارع قناة الحافّة (\\en{edge channel})'),
    ('كعكة|كعكتان|كعكتين', 'كعكة الزخم هي الطارة (\\en{torus})'), ('سياج|سياجا', 'السياج كِفاف فيرمي (\\en{Fermi contour})')]
COUPLED = {'L04': 'الجسر هو الاقتران (\\en{coupling}) بين حالتين', 'L20': 'الجسر هو الاقتران (\\en{coupling}) بين مستويين'}
PLAIN = {'L25': [1]}      # lectures in which a picture word has its everyday meaning (a house is a house)
P, Q = '% pictures: made by engine/terms.py', '% end of the pictures'
def pictures(*L):
    """the picture words that stand at least twice in the notes, each with its standard name"""
    for n in L:
        p = f'{HERE}/{n}/notes/notes.tex'; s = open(p, encoding='utf-8').read(); s = re.sub('\n' + re.escape(P) + '.*?' + re.escape(Q) + '\n', '', s, flags=re.S); b = re.sub('[إأآ]', 'ا', strip(s)); o = []
        for k, (w, name) in enumerate(PICTURES):
            if k in PLAIN.get(n, []): continue
            if len(re.findall(rf'(?<![\u0621-\u064a])[وفبلك]?(?:ال|لل)?(?:{w})(?:ه|ها|هما|هم|ي)?(?![\u0621-\u064a])', b)) > 1: o.append(COUPLED.get(n, name) if k == 0 else name)
        if not o: print(n, 'no picture words'); continue
        i = s.index('\n', s.index('\\section*{خريطة المحاضرة}')) + 1; i = s.index('\n', i) + 1
        s = s[:i] + f'\n{P}\nوللصور التي نستعملها أسماء علميّة: ' + '، و'.join(o) + f'.\n{Q}\n' + s[i:]; open(p, 'w', encoding='utf-8').write(s); print(n, len(o), 'picture words')

def check():
    D = load(); bad = 0
    for p in sorted(glob.glob(f'{HERE}/L[0-9][0-9]/script.txt') + glob.glob(f'{HERE}/L[0-9][0-9]/scenes/*.js') + glob.glob(f'{HERE}/L[0-9][0-9]/notes/notes.tex') + glob.glob(f'{HERE}/L[0-9][0-9]/p*.txt')):
        for i, l in enumerate(open(p, encoding='utf-8'), 1):
            s = strip(l) if 'قريب منه' not in l else ''
            for old, new in D['old'].items():
                for m in re.finditer(old, s): bad += 1; print(f'{os.path.relpath(p, HERE)}:{i}  «{s[max(0, m.start() - 18):m.end() + 18].strip()}»  ->  {new}')
    print(bad, 'old names')

def web():
    D = load(); d = D['dictionaries']; L = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(f'{HERE}/L[0-9][0-9]/script.txt')); use = {n: {t['en'] for t in used(n)} for n in L}
    print(json.dumps({'data': D['data'], 'dictionaries': {k: v['full'] for k, v in d.items()}, 'terms': [{'ar': t['ar'], 'en': t['en'], 'lectures': [int(n[1:]) for n in L if t['en'] in use[n]], 'sources': [d[s]['short'] for s in t.get('src', [])], 'near': t.get('near', ''), 'nickname': t.get('nick', '')} for t in D['terms']]}, ensure_ascii=False, indent=0))

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('sources', 'table', 'put', 'pictures', 'check', 'web'): sys.exit(__doc__)
    {'sources': sources, 'table': table, 'put': put, 'pictures': pictures, 'check': check, 'web': web}[a[0]](*a[1:])
