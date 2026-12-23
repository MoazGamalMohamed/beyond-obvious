# push_l.sh CAP FILM(F2) "IDX[:FROM:TO] IDX ..." : one long run over several scenes, 60 frames a shard; keeps the machines busy for hours
cd /home/user/beyond-obvious; python3 - "$@" <<'P'
import json,sys
c,f,q=sys.argv[1:];L=json.load(open(f'fisabil/film3d/jobs/{f}/render_list.json'));J=[]
for s in q.split():
    i,*r=s.split(':');j=L[int(i)];a,b=(int(r[0]),min(int(r[1]),j['frames'])) if r else (0,j['frames'])
    J.append({**j,"from":a,"to":b,"shards":-(-(b-a)//60)})
json.dump({"cap":int(c),"jobs":J},open('fisabil/film3d/jobs/render.json','w'));print([(j['code'],j['from'],j['to']) for j in J],sum(j['shards'] for j in J),'shards')
P
cp /tmp/tools/push_l.sh fisabil/film3d/tools/; git add fisabil/film3d/jobs/render.json fisabil/film3d/tools/push_l.sh; git commit -qm "$2: scenes $3 in one run, $1 machines

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbpnTGhdaPyqa6mtcBK"; git push -q -u origin claude/project-thread-t2ase5 2>&1 | grep -v remote; git log --oneline -1
