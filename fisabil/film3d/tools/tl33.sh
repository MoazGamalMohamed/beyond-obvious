# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F33W /tmp/film/h$n/plan.json /tmp/film/h$n/final FS-H$n > /tmp/film/h$n/scene.log 2>&1 || echo "h$n FAILED $(tail -1 /tmp/film/h$n/scene.log)"; tail -1 /tmp/film/h$n/scene.log; done
