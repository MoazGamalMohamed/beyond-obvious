import sys,os,json
sys.path.insert(0,'/mnt/project-files/studio/autopost')
import yt_upload_fs as F, yt_upload as Y
F.gate(); yt=Y.get_service()
pl=yt.channels().list(part='contentDetails',mine=True).execute()['items'][0]['contentDetails']['relatedPlaylists']['uploads']
ids=[];tok=None
while True:
    r=yt.playlistItems().list(part='contentDetails',playlistId=pl,maxResults=50,pageToken=tok).execute()
    ids+=[i['contentDetails']['videoId'] for i in r['items']];tok=r.get('nextPageToken')
    if not tok: break
out=[]
for i in range(0,len(ids),50):
    for v in yt.videos().list(part='snippet,status,contentDetails',id=','.join(ids[i:i+50])).execute()['items']:
        out.append((v['status'].get('publishAt',''),v['id'],v['contentDetails'].get('duration',''),v['snippet']['title'][:60],v['snippet'].get('liveBroadcastContent')))
json.dump(out,open('all.json','w'),ensure_ascii=False)
print(len(out))
for o in sorted(out):
    if o[0][:10] in('2026-12-29','2026-12-31','2027-01-03') or 'يقظان' in o[3] or o[4]!='none': print(o)
