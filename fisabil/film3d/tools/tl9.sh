# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F9W /tmp/film/P$n/plan.json /tmp/film/P$n/final FS-P$n > /tmp/film/P$n/scene.log 2>&1 || echo "P$n FAILED $(tail -1 /tmp/film/P$n/scene.log)"; tail -1 /tmp/film/P$n/scene.log; done
