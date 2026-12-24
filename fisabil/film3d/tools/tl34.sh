# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F34W /tmp/film/i$n/plan.json /tmp/film/i$n/final FS-I$n > /tmp/film/i$n/scene.log 2>&1 || echo "i$n FAILED $(tail -1 /tmp/film/i$n/scene.log)"; tail -1 /tmp/film/i$n/scene.log; done
