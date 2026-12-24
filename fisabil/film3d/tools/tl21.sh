# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F21W /tmp/film/C$n/plan.json /tmp/film/C$n/final FS-C$n > /tmp/film/C$n/scene.log 2>&1 || echo "C$n FAILED $(tail -1 /tmp/film/C$n/scene.log)"; tail -1 /tmp/film/C$n/scene.log; done
