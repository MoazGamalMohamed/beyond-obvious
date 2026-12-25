import sys,os,json,re
A="/mnt/project-files/studio/autopost/";sys.path.insert(0,A)
import yt_upload as Y, yt_upload_fs as F
from googleapiclient.http import MediaFileUpload as M
Y.MediaFileUpload=lambda p,**k: M(p,**{**k,**({"chunksize":32*1024*1024} if "chunksize" in k else {})})
F.gate(); yt=Y.get_service()
TG={3:("#الفضاء",["علوم","الفضاء","زحل","إنسيلادوس","كاسيني","أقمار زحل","ناسا","فيلم كرتون علمي","في سبيل العلم"])}
n=int(sys.argv[1]); mp4=sys.argv[2]; at=sys.argv[3]
S="/mnt/project-files/samples/fs_films_msa/"
t=open(S+f"film{n}_publish.txt").read()
title=t.split("العنوان:\n")[1].split("\n")[0].strip()
desc=t.split("الوصف:\n")[1].split("التعليق المثبت:")[0].strip()+"\n\n#في_سبيل_العلم "+(TG[n][0] if n in TG else "#أعماق_البحار")+" #كرتون_علمي"
st=A+"state_fs_films_yt.json"; state=json.load(open(st)) if os.path.exists(st) else {"uploaded":{}}
key=f"film{n}"
print(title,len(title),len(desc.encode()))
if key in state["uploaded"]: sys.exit("already "+str(state["uploaded"][key]))
if len(sys.argv)<5: sys.exit("dry")
it=dict(title=title,description=desc,tags=TG[n][1] if n in TG else ["علوم","أعماق البحار","الفوهات الحارة","قاع البحر","الكائنات البحرية","فيلم كرتون علمي","في سبيل العلم"],publishAt=at,categoryId="27",madeForKids=False)
vid=Y.upload_one(yt,it,mp4,S+f"film{n}_thumbnail.jpg")
state["uploaded"][key]={"id":vid,"publishAt":at,"title":title,"premiere":True}
json.dump(state,open(st,"w"),ensure_ascii=False,indent=1)
print("ID",vid)
