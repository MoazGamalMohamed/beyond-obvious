# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F35W /tmp/film/j$n/plan.json /tmp/film/j$n/final FS-J$n > /tmp/film/j$n/scene.log 2>&1 || echo "j$n FAILED $(tail -1 /tmp/film/j$n/scene.log)"; tail -1 /tmp/film/j$n/scene.log; done
