# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F54W /tmp/film/4$n/plan.json /tmp/film/4$n/final FS-L4$n > /tmp/film/4$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/4$n/scene.log)"; tail -1 /tmp/film/4$n/scene.log; done
