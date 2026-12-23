# pick.py EP TXT0 TXT1 ... : reads the listeners' outputs (chk3.sh) of each take and prints, per line, the sub-zero sounds of every take, best take first
import sys,re
EP=sys.argv[1];R={}
for f in sys.argv[2:]:
    sec=None
    for ln in open(f,encoding='utf8',errors='ignore'):
        if ln.startswith('== '): sec=ln[3:].strip();continue
        m=re.search(r'(?:^|/)w[a-z]*(\d+)/raw_(\d+)\.wav(?::\d+)?\s*(.*)',ln)
        if not m or sec!='gop': 
            if m and sec=='dec': R.setdefault(int(m[2]),{}).setdefault(int(m[1]),{})['dec']=m[3][:150]
            continue
        bad=[]
        for e in m[3].split('|'):
            q=re.match(r'\s*(-?[\d.]+)\s+(\S+)\s+(\S+)->(\S+)',e)
            if not q: continue
            s=float(q[1]);alt=q[4].split('/')
            if s>=0 or all(a.startswith('+') or a=='-' and False for a in alt): continue
            bad.append((s,q[2],q[3]+'>'+q[4]))
        R.setdefault(int(m[2]),{}).setdefault(int(m[1]),{})['gop']=bad
for i in sorted(R):
    T=R[i];o=sorted(T,key=lambda k:sum(min(0,b[0]) for b in T[k].get('gop',[])))[::-1]
    if len(sys.argv)>3 and len(T)<2: continue
    print(i,' || '.join(f"t{k}: "+(', '.join(f'{s} {w} {c}' for s,w,c in T[k].get('gop',[])) or 'clean') for k in o))
