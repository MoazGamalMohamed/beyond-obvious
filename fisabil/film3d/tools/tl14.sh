# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F14W /tmp/film/U$n/plan.json /tmp/film/U$n/final FS-U$n > /tmp/film/U$n/scene.log 2>&1 || echo "U$n FAILED $(tail -1 /tmp/film/U$n/scene.log)"; tail -1 /tmp/film/U$n/scene.log; done
