import sys,json
sys.path.insert(0,'/mnt/project-files/studio/autopost')
import yt_upload_fs as F, yt_upload as Y
F.gate(); yt=Y.get_service(); S=json.load(open('/mnt/project-files/studio/autopost/state_fs_detective_yt.json'))['uploaded']
for v in yt.videos().list(part='snippet,status,contentDetails,processingDetails,liveStreamingDetails',id=','.join(x['id'] for x in S.values())).execute()['items']:
    print(v['id'],v['status'].get('privacyStatus'),v['status'].get('publishAt'),v['status'].get('uploadStatus'),'kids',v['status'].get('madeForKids'),v['contentDetails'].get('duration'),v['snippet'].get('liveBroadcastContent'),v.get('liveStreamingDetails'),v['processingDetails'].get('processingStatus'),'maxres' in v['snippet']['thumbnails'])
