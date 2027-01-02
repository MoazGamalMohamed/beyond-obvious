# q7.sh : after film 21: the films with weak lines (redo.txt)
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }; while ! grep -q "E21 film again" q.log || ! tail -1 q.log | grep -q "E21 DONE4"; do sleep 20; done
while read e i; do L $e lines $i; rm -f tmp$e/DONE4; sh redo.sh $e $i < /dev/null; touch tmp$e/DONE4; L $e DONE4; done < redo.txt; L ALLDONE
