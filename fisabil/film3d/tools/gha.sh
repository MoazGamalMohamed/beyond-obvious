# gha.sh CODE RUN : download finished frame parts of a scene (a run can hold several scenes: only this one's parts)
D=/tmp/film/$1/fr; Z=/tmp/film/$1/z; mkdir -p $D $Z
for p in 1 2 3; do gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$2/artifacts?per_page=100&page=$p" --jq ".artifacts[]|select(.name|startswith(\"m-$1-\"))|[.id,.name]|@tsv"; done | while read i n; do [ -f $Z/$i.ok ] && continue
 gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$i/zip > $Z/$i.zip && unzip -qn $Z/$i.zip -d $D && touch $Z/$i.ok; rm -f $Z/$i.zip; done
echo "$1 $(ls $D | grep -c png)"
