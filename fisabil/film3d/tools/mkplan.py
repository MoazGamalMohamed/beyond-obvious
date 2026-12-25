"""mkplan.py OUT first last 'JSON of extras' : extras {"16":{"pre":[["gap",.3]],"gap":.3}}; takes = clean ones, else the newest (marked)"""
import json,sys,re,glob,os
out,a,b,ex=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),json.loads(sys.argv[4])
best=json.load(open('/tmp/film/F1W/best.json'))
old={int(m[1]) for m in re.finditer(r'^line (\d+) OK',open('/tmp/film/F1V/ear.log').read(),re.M)}
A=json.load(open('/tmp/film/F1V/lines.json'));L=json.load(open('/tmp/film/F1W/lines.json'))
seq=[];prov=[]
for i in range(a,b+1):
    if str(i) in best: k=best[str(i)]
    elif i in old and A[i][1]==L[i][1]: k='a'
    else:
        k=sorted(glob.glob(f'/tmp/film/F1W/t_[0-9]/line_{i:02d}.wav'))[-1].split('/t_')[1][0];prov.append(i)
    e=ex.get(str(i),{});seq+=e.get('pre',[])+[["l",i,k]]+[["gap",e.get('gap',.25)]]+e.get('post',[])
json.dump({"seq":seq},open(out,'w'));print('provisional:',prov)
