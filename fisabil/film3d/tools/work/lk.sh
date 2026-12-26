# lk.sh CODE FILMN: view all redrawn ranges
R=$(python3 -c "
import json;print(' '.join('%d:%d'%(r[2],r[3]) for r in json.load(open('/home/user/film3d/jobs/F$2/redraw_list.json')) if r[0]=='$1'))"); bash /tmp/hh/look.sh $1 $R; cp /tmp/hh/v.jpg /tmp/hh/v_$1.jpg
