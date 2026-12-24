# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F31W /tmp/film/f$n/plan.json /tmp/film/f$n/final FS-F$n > /tmp/film/f$n/scene.log 2>&1 || echo "f$n FAILED $(tail -1 /tmp/film/f$n/scene.log)"; tail -1 /tmp/film/f$n/scene.log; done
