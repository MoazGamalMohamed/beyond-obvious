"""taml.py [LINES=full.json] files raw_NN.wav... : how is every word in ة really spoken? (moaz Dec 23: no damma at its end)
Each listener weighs whole readings of the line: ending with nothing or h ("al-ghurfa") against -tu / -ti / -ta / -t. Prints the ending each one believes and by how much
it beats the best clean ending (>0 = a t is heard; tu/ti = moaz's complaint). Words that own the next word (تْ) are expected to carry a t."""
import json,os,re,sys,itertools
sys.path.insert(0,'/home/user/anim/ep1');from gop import *
J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};ears=[Ear(0),Ear(1)]
END={'a':[],'ah':['h'],'tu':['t','u'],'ti':['t','i'],'ta':['t','a'],'t':['t']}
for f in sys.argv[1:]:
    i=int(re.search(r'raw_(\d+)',f)[1]);l=J[i];W=[(w,[ear.fold(p) for p in ps]) for w,ps in ear.g2p_line(l[2])];S=l[3].split(' ');a,_=librosa.load(f,sr=16000);out=[]
    H=[n for n in range(len(W)) if n<len(S) and re.sub(r'[^\u0621-\u064a]','',S[n]).endswith('ة')]
    if not H: continue
    def stem(ps):
        q=list(ps)
        while q and q[-1] in('h','t','i','u') and len(q)>2: q.pop()
        return q
    E=[e.emit(a) for e in ears]
    for n in H:
        st=stem(W[n][1]);r=[]
        for e,m in zip(ears,E):
            seqs=[[e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in sum([W[k][1] if k!=n else st+x for k in range(len(W))],[])] for x in END.values()]
            L=dict(zip(END,e.ll(m,seqs).tolist()));clean=max(L['a'],L['ah']);b=max(L,key=L.get);r.append(f"{b}{max(L['tu'],L['ti'],L['ta'],L['t'])-clean:+.1f}")
        out.append(f"{W[n][0]}{'' if n<len(W)-1 else '.'} {r[0]}/{r[1]}")
    print(re.search(r'[^/]*/raw_\d+',f)[0],' | '.join(out),flush=True)
