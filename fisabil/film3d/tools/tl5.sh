# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F5W /tmp/film/J$n/plan.json /tmp/film/J$n/final FS-J$n > /tmp/film/J$n/scene.log 2>&1 || echo "J$n FAILED $(tail -1 /tmp/film/J$n/scene.log)"; tail -1 /tmp/film/J$n/scene.log; done
