"""facts.py OUT.json LETTERS.npy : what the text says next. For a few openings: every place of the whole text where the opening stands, and the word that follows.
letter: after a space and القم, in the first 100 000 000 signs, the letter that follows (قمر, قمح, قماش, قمّة ...)."""
import json, re, sys
from collections import Counter
import numpy as np
from text import ABC, write
B = np.load(sys.argv[2]).tobytes(); num = {c: i + 2 for i, c in enumerate(ABC)}; num.update({' ': 0, '.': 1}); out = {}
for s in ('وعاصمتها', 'عاصمة فرنسا', 'عاصمتها', 'العاصمة المصرية', 'العاصمة الفرنسية', 'الماء والهواء', 'درجة الحرارة', 'على الرغم من', 'جائزة نوبل في', 'تدور حول', 'الأرض تدور حول', 'الشمس تدور حول', 'سرعة', 'سرعة الضوء في', 'كرة', 'ولد في مدينة', 'في البيت', 'شرب', 'أكل', 'الجاذبية', 'ميكانيكا', 'ألبرت', 'إسحاق', 'يغلي الماء عند', 'يتجمد الماء عند', 'أكبر كوكب في', 'مكتشف', 'العناكب'):
    b = bytes([0] + [num[c] for c in s] + [0]); C = Counter(); i = B.find(b)
    while i >= 0 and sum(C.values()) < 200000: j = i + len(b); w = B[j:j + 20]; C[write(np.frombuffer(re.split(b'[\x00\x01]', w)[0], np.int8))] += 1; i = B.find(b, i + 1)
    out[s] = dict(n=sum(C.values()), next=C.most_common(8)); print(s, out[s]['n'], out[s]['next'][:6])
s = bytes([0] + [num[c] for c in 'القم']); C = Counter(); A = B[:100_000_000]; i = A.find(s)
while i >= 0: C[write([A[i + 5]])] += 1; i = A.find(s, i + 1)
out['letter'] = dict(past='القم', n=sum(C.values()), next=C.most_common(8)); print(out['letter'])
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
