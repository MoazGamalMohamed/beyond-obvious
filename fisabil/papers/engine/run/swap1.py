"""swap1.py : after the new film 1 is up: takes the date off the old upload and keeps it private"""
import os, sys
E = '/home/user/work/eng/fisabil/papers/engine/publish.py'; sys.argv = ['publish.py', 'none', 'E01']
exec(open(E).read().split("if what == 'up':")[0]); new = state['uploaded']['E01']['id']; old = '3B1tp3cdHG0'; assert new != old
y = youtube(); n = y.videos().list(part='status', id=new).execute()['items'][0]['status']; print('new', new, n); assert n['publishAt'] == '2027-01-03T21:00:00Z'
r = y.videos().update(part='status', body=dict(id=old, status=dict(privacyStatus='private', selfDeclaredMadeForKids=False, embeddable=True))).execute(); print('old', r['status'])
