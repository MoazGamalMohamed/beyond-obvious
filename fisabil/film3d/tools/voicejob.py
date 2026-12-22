"""voicejob.py FILMDIR N : voice_job.json + index.json from filmN_movie_script.txt."""
import json,re,sys
D,n=sys.argv[1:3];s='0';L=[];I=[]
for l in open(f'{D}/film{n}_movie_script.txt'):
    if m:=re.match(r'# (\d+) \|',l): s=m[1]
    if l[:3] in('B |','Z |'):
        t=l.split('|')[1].strip();i=1001+len(L)
        L.append([i,l[0],t,'curious, clear' if t[-1]=='؟' else 'lively, excited, clear' if t[-1]=='!' else 'natural film dialogue, clear']);I.append([i,s,''])
json.dump(dict(code='F'+n,first=0,lines=L),open(D+'/voice_job.json','w'),ensure_ascii=False,indent=0);json.dump(I,open(D+'/index.json','w'));print(len(L),s)
