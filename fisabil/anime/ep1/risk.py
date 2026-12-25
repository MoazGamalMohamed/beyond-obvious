# words that failed before, per film
import json,sys,re
B='ًٌٍَُِّْ'
def nk(s): return re.sub('['+B+']','',s)
P=[(r'(الكعك|كعك)$','end-k'),(r'(اء|يء|وء|طء)$','end-hamza'),(r'(نقطة|نقاط|فقط|عبقري|الثالث|اللغز|القدر|الطبخ|البرعم|تعالوا|تعالي|تعالا|كنت ِ)$','ban'),(r'^(أنت)$','anta-end')]
for n in sys.argv[1:]:
    for l in json.load(open(f'/home/user/anim/ep{n}/full.json'))['lines']:
        s=nk(l[2]);W=s.split();out=[]
        for j,w in enumerate(W):
            end=bool(re.search(r'[،.!؟:]$',w));c=re.sub(r'[،.!؟:]','',w)
            if end and re.search(r'كعك$',c): out.append('K:'+c)
            if end and re.search(r'(اء|يء|وء|طء)$',c): out.append('H:'+c)
            if re.search(r'(نقطة|نقطه|نقاط|فقط|عبقري|الثالث|اللغز|القدر|الطبخ|البرعم|تعالوا|تعالي|تعالا|تبدو|السؤال|عندي|يبعد|أستيقظ|ذكي)$',c): out.append('B:'+c)
            if end and c=='أنت': out.append('A:'+c)
            if j==0 and end: out.append('1word:'+c)
        if out: print(n,l[0],l[1],l[3],'|',' '.join(out))
