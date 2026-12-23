# busy.sh : film machines in use now, and waiting parts, per run (asks for all runs at once)
R=repos/moazgamalmohamed/beyond-obvious/actions/runs; D=$(mktemp -d)
for r in $(gh api "$R?branch=claude/project-thread-t2ase5&per_page=25" -q '.workflow_runs[]|select(.status!="completed")|.id'); do
 (gh api "$R/$r/jobs?per_page=100" -q '.jobs[].status' > "$D/$r" || echo "FAILED $r" >&2) & done; wait
for f in "$D"/*; do echo "$(basename "$f") $(sort "$f" | uniq -c | tr '\n' ' ')"; done
echo "machines $(cat "$D"/* | grep -c in_progress)"
