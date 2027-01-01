# works through L/queue one line at a time: "SET TAKES [IDS]"; never two recordings at once
cd /home/user/inv
while :; do while pgrep -f "^sh L/rec.sh" >/dev/null || [ -s L/rqueue ] || pgrep -f "^sh L/go" >/dev/null; do sleep 2; done; J=$(head -1 L/queue); [ -z "$J" ] && { sleep 4; continue; }; sed -i 1d L/queue; echo "$(date -u +%T) $J" >> L/queue.log; flock L/cpu.lock sh L/rec.sh $J; done
