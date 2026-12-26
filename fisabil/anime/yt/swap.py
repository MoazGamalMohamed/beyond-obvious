# swap.py N : the old upload of case N loses its date (stays private, nothing is deleted) and its state entry moves to "replaced", so up.py can upload the new version
import sys,json
sys.path.insert(0,'/mnt/project-files/studio/autopost'); import yt_upload_fs as F, yt_upload as Y; F.gate()
ST='/mnt/project-files/studio/autopost/state_fs_detective_yt.json'; k=f'case{sys.argv[1]}'; st=json.load(open(ST)); o=st['uploaded'].pop(k); yt=Y.get_service()
r=yt.videos().list(part='status,snippet',id=o['id']).execute()['items'][0]; assert r['status']['privacyStatus']=='private' or r['snippet']['liveBroadcastContent']=='upcoming',r['status']; assert r['snippet']['title']==o['title'],r['snippet']['title']
u=yt.videos().update(part='status',body={'id':o['id'],'status':{'privacyStatus':'private','selfDeclaredMadeForKids':False}}).execute()
st.setdefault('replaced',{}).setdefault(k,[]).append(o); json.dump(st,open(ST,'w'),ensure_ascii=False,indent=1); print('old',o['id'],u['status'])
