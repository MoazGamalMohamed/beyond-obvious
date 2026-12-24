# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F29W /tmp/film/d$n/plan.json /tmp/film/d$n/final FS-D$n > /tmp/film/d$n/scene.log 2>&1 || echo "d$n FAILED $(tail -1 /tmp/film/d$n/scene.log)"; tail -1 /tmp/film/d$n/scene.log; done
