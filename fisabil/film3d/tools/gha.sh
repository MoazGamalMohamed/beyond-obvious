# gha.sh CODE RUN : download finished frame parts of a scene
D=/tmp/film/$1/fr; Z=/tmp/film/$1/z; mkdir -p $D $Z
gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$2/artifacts?per_page=100" --jq '.artifacts[]|[.id,.name]|@tsv' | while read i n; do [ -f $Z/$i.ok ] && continue
 gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$i/zip > $Z/$i.zip && unzip -qn $Z/$i.zip -d $D && touch $Z/$i.ok; rm -f $Z/$i.zip; done
echo "$1 $(ls $D | grep -c png)"
