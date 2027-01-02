# ends.sh BLD Q : lines, clock, build, pages that leave too early
bash /tmp/mergelines.sh $1 $2 | grep -v "without a mark"; . /home/user/work/bld$1.sh; sh engine/b.sh $2 2>&1 | grep -E "text:|line:|rror|formulas"; timeout 150 node engine/ends.js 2>&1 | grep -E "written|0\.[0-5] s"
