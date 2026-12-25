# reword.py EDITS.json : {"21":{"46":["tts","show"]}} ; show may be null = unchanged. Word counts must stay the same (scene cuts count words)
import json,sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for n,E in json.load(open(sys.argv[1])).items():
    p=f'{B}/ep{n}/full.json'; J=json.load(open(p))
    for l in J['lines']:
        if str(l[0]) in E:
            t,s=E[str(l[0])]; s=s or l[3]; assert len(t.split())==len(s.split())==len(l[3].split()),(n,l[0],len(t.split()),len(s.split()),len(l[3].split())); l[2],l[3]=t,s; print(n,l[0],l[1],t,'|',s)
    json.dump(J,open(p,'w'),ensure_ascii=False,indent=0)
