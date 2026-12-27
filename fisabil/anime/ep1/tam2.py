# tam2.py ep..: a word in ة that runs on into the next word is written with its bare fatha («الْغُرْفَ الْمُظْلِمَ تَكْشِفُ»), so the voice cannot fall back to «-tu / -ti» (moaz Dec 23: no damma on ة).
# Before a pause it keeps «هْ». Prints the lines that change.
import json,sys,re
P='،.!؟:؛…'
def strip(s): return re.sub('[\u064b-\u0652\u0670]','',s)
for ep in sys.argv[1:]:
    p=f'/home/user/anim/{ep}/full.json';J=json.load(open(p));out=[]
    for l in J['lines']:
        t=l[2].split(' ');s=[w for w in l[3].split(' ')];ch=False
        if len(t)!=len(s): print('count',ep,l[0],len(t),len(s));continue
        for k in range(len(t)-1):
            if s[k].endswith('ة') and re.search('\u064e\u0651?هْ$',t[k]): t[k]=t[k][:-2];ch=True
        if ch: l[2]=' '.join(t);out.append(l[0])
    if '-n' not in sys.argv: json.dump(J,open(p,'w'),ensure_ascii=False)
    print(ep,len(out),','.join(map(str,out)))
