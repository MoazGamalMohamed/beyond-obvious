# tcheck.py EP TXT..: does a word in ة end in -t before the next word? (moaz Dec 23: «no need to make damma at the end»). Reads what both listeners literally heard (the "dec" part of chk3.sh)
# and lines it up with the written sounds. Prints line, take, word, what each listener heard after its last a. Owner words written with تْ or -تَ / -تِ are left alone.
import json,re,sys,difflib
sys.path.insert(0,'/home/user/f3/fisabil/howpuzzle');import ear
L={l[0]:l for l in json.load(open(f'/home/user/anim/{sys.argv[1]}/full.json'))['lines']};R={}
def ph(t): return [(w,[ear.fold(p) for p in ps]) for w,ps in ear.g2p_line(t) if ps]
for f in sys.argv[2:]:
    sec=None
    for ln in open(f,encoding='utf8',errors='ignore'):
        if ln.startswith('== '): sec=ln[3:].strip();continue
        m=re.match(r'([01]) (?:.*/w[a-z]*(\d+)/)?raw_(\d+)\.wav (.*)',ln)
        if sec!='dec' or not m: continue
        i=int(m[3]);k=m[2];l=L[i];h=m[4].split();W=ph(l[2]);S=l[3].split(' ');E=[];own=[]
        for n,(w,ps) in enumerate(W): E+=ps;own+=[n]*len(ps)
        for tag,a,b,c,d in difflib.SequenceMatcher(None,E,h,autojunk=False).get_opcodes():
            if tag in('insert','replace') and a>0:
                n=own[a-1] if tag=='insert' or own[a]!=own[a-1] else own[a]
                if n<len(S) and S[n].endswith('ة') and not W[n][0].rstrip('ْ').endswith('ت') and 't' in h[c:d] and (a>=len(E) or own[min(a,len(E)-1)]!=n or E[a]=='h'):
                    R.setdefault((i,k or '?'),{}).setdefault(W[n][0],{})[int(m[1])]=' '.join(h[max(0,c-2):d+2])
for (i,k),v in sorted(R.items(),key=lambda q:(q[0][0],q[0][1])): print(i,'t'+str(k),' | '.join(f"{w}: "+' / '.join(f'{e}:{x}' for e,x in sorted(o.items())) for w,o in v.items()))
