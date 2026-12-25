"""python hold.py ID ... : makes videos of the FS channel private with no date (nothing is deleted)"""
import json,sys
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
t=json.load(open('/mnt/project-files/studio/autopost/token_fisabil.json'))
c=Credentials(None,refresh_token=t['refresh_token'],token_uri=t.get('token_uri','https://oauth2.googleapis.com/token'),client_id=t['client_id'],client_secret=t['client_secret']);c.refresh(Request())
y=build('youtube','v3',credentials=c,cache_discovery=False)
def show(): return [(v['id'],v['snippet']['title'],v['status']['privacyStatus'],v['status'].get('publishAt'),v['snippet'].get('liveBroadcastContent')) for v in y.videos().list(part='snippet,status',id=','.join(sys.argv[1:])).execute()['items']]
print(show())
for i in sys.argv[1:]:
    y.videos().update(part='status',body={'id':i,'status':{'privacyStatus':'private','selfDeclaredMadeForKids':False,'embeddable':True,'license':'youtube'}}).execute()
print(show())
