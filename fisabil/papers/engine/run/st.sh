# st.sh RUN... : jobs at work and fetch what is ready
cd /home/user/work/voice3; R=repos/moazgamalmohamed/beyond-obvious/actions/runs
for r in "$@"; do echo "== $r $(gh api "$R/$r/jobs?per_page=100" --jq '[.jobs[]|.status]|group_by(.)|map("\(.[0]) \(length)")|join(", ")')"; gh api "$R/$r/jobs?per_page=100" --jq '.jobs[]|select(.status=="in_progress")|[.name,.started_at[11:16]]|join(" ")' | tr '\n' ';'; echo; timeout 150 bash get.sh $r | grep takes | cut -c1-12 | tr '\n' ' '; done; ls -d dl/*
