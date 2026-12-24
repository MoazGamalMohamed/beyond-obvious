# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F32W /tmp/film/g$n/plan.json /tmp/film/g$n/final FS-G$n > /tmp/film/g$n/scene.log 2>&1 || echo "g$n FAILED $(tail -1 /tmp/film/g$n/scene.log)"; tail -1 /tmp/film/g$n/scene.log; done
