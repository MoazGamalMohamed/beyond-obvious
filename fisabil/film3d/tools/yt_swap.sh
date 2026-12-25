# swap2.sh N FILE.mp4 DATEZ : upload a clean copy of film N; the old id is kept as filmN_old in the state (put back if the upload fails)
P=/mnt/project-files/studio/autopost; S=$P/state_fs_films_yt.json; B=/tmp/yt/state_before_$1.json; cp $S $B
python3 - $1 <<'Q'
import json,sys
p='/mnt/project-files/studio/autopost/state_fs_films_yt.json';d=json.load(open(p));k='film'+sys.argv[1];d['uploaded'][k+'_old']=d['uploaded'].pop(k);json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
Q
cd $P; PYTHONPATH=$P/ timeout 280 python3 /tmp/yt/up.py $1 $2 $3 go > /tmp/yt/up$1_v2.log 2>&1; tail -1 /tmp/yt/up$1_v2.log | cut -c1-200; grep -q '^ID ' /tmp/yt/up$1_v2.log || { cp $B $S; echo "FAILED, state put back"; }
