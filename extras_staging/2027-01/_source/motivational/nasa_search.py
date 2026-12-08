import json, sys, urllib.request, urllib.parse
def search(q, n=10, years=None):
    url = "https://images-api.nasa.gov/search?" + urllib.parse.urlencode(dict(q=q, media_type="image", **({"year_start": years[0], "year_end": years[1]} if years else {})))
    d = json.load(urllib.request.urlopen(url, timeout=40))
    out = []
    for it in d["collection"]["items"][:n]:
        m = it["data"][0]
        out.append(dict(id=m["nasa_id"], title=m.get("title",""), center=m.get("center"), date=m.get("date_created","")[:10],
                        sec=m.get("secondary_creator") or m.get("photographer") or "", thumb=(it.get("links") or [{}])[0].get("href")))
    return out
if __name__ == "__main__":
    for q in sys.argv[1:]:
        print("##", q)
        for r in search(q, 10):
            print(f"  {r['id']} | {r['title'][:60]} | {r['center']} | {r['date']} | {r['sec'][:30]}")
