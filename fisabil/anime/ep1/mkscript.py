# mkscript.py EPDIR : EPDIR/script.txt ("i WHO style | text with vowels, words in ة written ةْ") -> EPDIR/full.json (tts: ةْ -> هْ, ة~ -> تْ, ًا at the end -> َا;  show: no vowels, shadda kept except after ال and in a few small words)
import sys,re,json
d=sys.argv[1];SC=json.load(open(d+'/scenes.json'));L=[];bad=[]
SUN='تثدذرزسشصضطظلن'
def show(s):
    out=[]
    for w in s.split():
        w=w.replace('~','');w=re.sub('(ال|لل)(['+SUN+'])\u0651',r'\1\2',re.sub('[\u064c-\u0650\u0652]|\u064b(?!ا)','',re.sub('(?<=ا)\u064b','',w)) if 0 else re.sub('[\u064c-\u0650\u0652]','',w));w=re.sub('^([وفبكل]*)(ال|لل)(['+SUN+'])\u0651',r'\1\2\3',w)
        b=re.sub('[^\u0621-\u064a\u0651\u064b]','',w);k=re.sub('\u0651','',b)
        if k in ('ثم','إن','أن','إنه','إنها','إنهم','أنه','أنها','كأن','الذي','التي','الذين','حتى','أما','وأما','إلا') : w=w.replace('\u0651','')
        out.append(w)
    return ' '.join(out)
for ln in open(d+'/script.txt',encoding='utf8'):
    if not ln.strip(): continue
    a,t=ln.rstrip('\n').split(' | ');i,who,style=a.split(' ',2);assert int(i)==len(L),ln
    tts=re.sub('\u064b(\u0651?)ا','\u064e\\1ا',t).replace('ة\u0652','ه\u0652').replace('ة~','ت\u0652')
    if re.search('ة(\u064f|\u064c)',tts): bad.append((i,'ةُ'))
    for m in re.finditer('[\u064b\u064c\u064d]',tts): bad.append((i,'tanween'))
    s=show(t);assert len(s.split())==len(tts.split());L.append([int(i),who,tts,s,style])
json.dump({'lines':L,'scene':SC,'order':list(range(len(L)))},open(d+'/full.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(L),Counter(l[1] for l in L),bad)
for l in L: print(l[0],l[1],l[3])
