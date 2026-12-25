"""cmpear.py DIR: both listeners hear every line before (ln0) and after (ln) cleaning; prints only the lines in which they hear something else"""
import sys,json,os,difflib,soundfile as sf,librosa
sys.path.insert(0,'/tmp/w/tools');sys.path.insert(0,'/tmp/w/src/fisabil/howpuzzle')
from gop import Ear; from leak import heard,base
es=[Ear(0),Ear(1)]
for d in sys.argv[1:]:
    bad=0;L=json.load(open(f'/tmp/w/{d}/lines.json'))
    for o in L:
        r=[]
        for e in es:
            v=[]
            for q in ('ln0','ln'):
                y,s=sf.read(f"/tmp/w/{d}/{q}/{o['i']:02d}.wav",dtype='float32');v.append([base(p) for p,_ in heard(e,e.emit(librosa.resample(y,orig_sr=s,target_sr=16000)))])
            r.append([(a[0],' '.join(v[0][a[1]:a[2]]),' '.join(v[1][a[3]:a[4]]),a[1],len(v[0])) for a in difflib.SequenceMatcher(None,v[0],v[1],autojunk=False).get_opcodes() if a[0]!='equal'])
        lost=[[x for x in q if x[0]=='delete' or (x[0]=='replace' and len(x[1].split())>len(x[2].split()))] for q in r]
        if lost[0] and lost[1]: bad+=1;print(d,o['i'],'|',r[0],'|',r[1],'|',' '.join(o['show']),flush=True)
    print(d,len(L),'lines,',bad,'where both lost a sound',flush=True)
