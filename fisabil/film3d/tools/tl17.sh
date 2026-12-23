# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F17W /tmp/film/X$n/plan.json /tmp/film/X$n/final FS-X$n > /tmp/film/X$n/scene.log 2>&1 || echo "X$n FAILED $(tail -1 /tmp/film/X$n/scene.log)"; tail -1 /tmp/film/X$n/scene.log; done
