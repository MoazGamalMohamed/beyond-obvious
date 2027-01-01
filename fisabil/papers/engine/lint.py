"""lint.py SCRIPT.txt : reads a lecture script and lists the places where the voice has failed before, or where a vowel mark is missing.
  vowel    a letter without its mark (long vowels, ال, and the first alif are allowed to have none)
  tanween  -un / -in in the middle of a phrase before a letter that does not swallow the n (the voice drops it)
  ta       ة right before a pause (the voice sometimes speaks a t); two in one line are worse than one
  helping  a small word whose last letter takes a helping vowel before ال (مَنِ، لَكِنِ، هَلِ، تَاءُ التأنيث)
  hamza    a line or phrase that ends in a hamza (شيء، ماء)
  known    spellings that were wrong before"""
import re, sys
M = '\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670'; STOP = '،.!؟:؛'; L = 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'
BAD = {'مَلَفّ': 'مِلَفّ', 'مَغْنَاطِيس': 'مِغْنَاطِيس', 'نَغْلِي': 'نُغْلِي', 'تَلْمَس': 'تَلْمِس', 'البَيروني': 'البِيرُوني'}


def units(w): return re.findall('([' + L + '])([' + M + ']*)', w)


for r in open(sys.argv[1], encoding='utf-8'):
    r = r.strip()
    if not r or r[0] in '#@': continue
    i, g, t = r.split('|'); out = []
    if t.startswith('en:'): continue
    W = t.split(); ta = 0
    for k, w0 in enumerate(W):
        w = w0.rstrip(STOP); stop = w != w0; c = w.rstrip('+'); U = units(c); nx = re.sub('[' + M + ']', '', W[k + 1]) if k + 1 < len(W) else ''
        for a, b in BAD.items():
            if a in c: out.append(f'known {w} -> {b}')
        for n, (l, m) in enumerate(U):
            if m: continue
            pm = U[n - 1][1] if n else ''; nl = U[n + 1] if n + 1 < len(U) else ('', '')
            if l in 'اآى' or (l in 'وي' and (('ُ' in pm and l == 'و') or ('ِ' in pm and l == 'ي'))): continue
            if l == 'ل' and 'ّ' in nl[1] and n and (U[n - 1][0] in 'ا' or 'لِ' in ''.join(U[n - 1])): continue      # ال before a sun letter
            if l == 'و' and nl[0] == 'ا' and n + 2 == len(U): continue
            out.append(f'vowel {w} ({l})')
        if not stop and k + 1 < len(W) and re.search('[ٌٍ]$', c) and nx[:1] not in 'يرملون': out.append(f'tanween {w} {W[k + 1]}')
        if stop and re.search('ة[' + M + ']*$', c) and not w.endswith('+'): ta += 1
        if stop and re.sub('[' + M + ']', '', c)[-1:] in 'ءأئؤ': out.append(f'hamza {w}')
        if nx.startswith('ال') and re.search('^(مَنِ|عَنِ|لَكِنِ|هَلِ|قَدِ|بَلِ|إِذَنِ|كَمِ)$|تِ$', c) and not re.search('[اة]تِ$|َاتِ$', c) and len(U) < 6 and U[-1][0] in 'نلدمت' and 'ِ' in U[-1][1] and (len(U) < 4 or U[-1][0] == 'ت' and 'ْ' not in c[-3:]):
            out.append(f'helping {w} {W[k + 1]}')
    if ta: out.append(f'ta x{ta}')
    if out: print(i, ' | '.join(out))
