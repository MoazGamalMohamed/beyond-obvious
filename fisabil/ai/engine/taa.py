# find.py [LNN..] : ة words that the engine silences although a noun follows them (construct state / counted noun): their t must be heard
import re,glob,sys,json
M='\u064b-\u0652\u0670'; PART=set('في من على إلى عن له لها لهم لهما فيه فيها فيهم به بها منه منها عليه عليها إليه عنه مع ثم أو أم لا ما لم لن إن أن قد هو هي هم كل التي الذي الذين حين عند بين حتى كما لكن بل'.split())
def bare(w): return re.sub('[^\u0621-\u064a]','',w)
out={}
for f in sorted(glob.glob('/home/user/beyond-obvious/fisabil/ai/[LP][0-9][0-9]/script.txt')):
    L=f.split('/')[-2]
    if sys.argv[1:] and L not in sys.argv[1:]: continue
    R=[]
    for l in open(f):
        m=re.match(r'(\d+)\|[^|]*\|(.*)',l.rstrip('\n'))
        if not m or m.group(2).startswith('en:'): continue
        W=m.group(2).split()
        for i,w in enumerate(W[:-1]):
            if re.search('[.،؟!:؛»]$',w) or w.endswith('+'): continue
            c=re.sub('[^\u0600-\u06ff]','',w)
            if not re.search('ة['+M+']*$',c) or re.search('[\u064b\u064c\u064d]',c): continue
            b=bare(w)
            if re.match('^(ال|وال|فال|بال|كال|لل)',b): continue
            n=bare(W[i+1])
            if n in PART or W[i+1].startswith('«'): continue
            v=re.findall('ة(['+M+']*)$',c)[0]
            R.append(dict(id=int(m.group(1)),w=w,next=W[i+1],v=v))
    out[L]=R
json.dump(out,open('/home/user/work/taa/hits.json','w'),ensure_ascii=False,indent=0)
for L,R in out.items():
    print(L,len(R),len({r['id'] for r in R}),'u:',sum('\u064f' in r['v'] for r in R),' '.join(r['w']+'_'+r['next'] for r in R[:6]))
