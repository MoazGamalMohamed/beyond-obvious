D=/tmp/film/K1/fr;mkdir -p $D /tmp/film/K1/z
for R in 50948866310 50961276584; do
gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$R/artifacts?per_page=100" --jq '.artifacts[]|[.id,.name]|@tsv' | while read i n; do [ -f /tmp/film/K1/z/$i.ok ] && continue; gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$i/zip > /tmp/film/K1/z/$i.zip && unzip -qo /tmp/film/K1/z/$i.zip -d $D && touch /tmp/film/K1/z/$i.ok; rm -f /tmp/film/K1/z/$i.zip; done
echo $R; gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$R/jobs?per_page=50" --jq '.jobs[]|[.status,.conclusion]|@tsv' | sort | uniq -c; done
ls $D/c_*.png 2>/dev/null | wc -l
