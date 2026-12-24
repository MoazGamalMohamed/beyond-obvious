# busy.sh : film machines in use now, and waiting parts, per run (asks for all runs at once; runs can have more than 100 parts: all pages are read)
R=repos/moazgamalmohamed/beyond-obvious/actions/runs; D=$(mktemp -d)
for r in $(gh api "$R?branch=claude/project-thread-t2ase5&per_page=40" -q '.workflow_runs[]|select(.status!="completed")|.id'); do
 for p in 1 2 3; do (gh api "$R/$r/jobs?per_page=100&page=$p" -q '.jobs[].status' > "$D/$r.$p" || echo "FAILED $r" >&2) & done; done; wait
for r in $(ls "$D" | sed 's/\..*//' | sort -u); do echo "$r $(cat "$D/$r".* | sort | uniq -c | tr '\n' ' ')"; done
echo "machines $(cat "$D"/* | grep -c in_progress)"
