# busy.sh : film machines in use now, and waiting parts, per run
T=0; for r in $(gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs?branch=claude/project-thread-t2ase5&per_page=25" -q '.workflow_runs[]|select(.status!="completed")|.id'); do
 S=$(gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$r/jobs?per_page=100" -q '.jobs[].status' | sort | uniq -c | tr '\n' ' '); echo "$r $S"; n=$(echo "$S" | grep -o "[0-9]* in_progress" | cut -d' ' -f1); T=$((T+${n:-0})); done; echo "machines $T"
