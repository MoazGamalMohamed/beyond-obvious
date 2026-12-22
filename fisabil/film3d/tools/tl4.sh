# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F4W /tmp/film/I$n/plan.json /tmp/film/I$n/final FS-I$n > /tmp/film/I$n/scene.log 2>&1 || echo "I$n FAILED $(tail -1 /tmp/film/I$n/scene.log)"; tail -1 /tmp/film/I$n/scene.log; done
