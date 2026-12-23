# push_r.sh CAP FILM(F2) IDX FROM TO SHARDS : start one slice of a scene
cd /home/user/beyond-obvious; python3 - "$@" <<'P'
import json,sys
c,f,i,a,b,n=sys.argv[1:];L=json.load(open(f'fisabil/film3d/jobs/{f}/render_list.json'));j=L[int(i)]
json.dump({"cap":int(c),"jobs":[{**j,"from":int(a),"to":min(int(b),j['frames']),"shards":int(n)}]},open('fisabil/film3d/jobs/render.json','w'));print(j['code'],a,b)
P
git add fisabil/film3d/jobs/render.json; git commit -qm "$2 scene $(( $3 + 1 )): frames $4 to $5

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbpnTGhdaPyqa6mtcBK"; git push -q -u origin claude/project-thread-t2ase5 2>&1 | grep -v remote; git log --oneline -1
