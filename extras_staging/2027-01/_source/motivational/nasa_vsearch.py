"""Search NASA images-api for VIDEOS (public-domain NASA footage) and list asset files.
usage: python3 nasa_vsearch.py "query" ...        -> id | title | center | date | duration hint
       python3 nasa_vsearch.py --files <nasa_id>   -> list of asset files (mp4 variants + metadata)"""
import json, sys, urllib.request, urllib.parse
def search(q, n=12):
    url = "https://images-api.nasa.gov/search?" + urllib.parse.urlencode(dict(q=q, media_type="video"))
    d = json.load(urllib.request.urlopen(url, timeout=40))
    out = []
    for it in d["collection"]["items"][:n]:
        m = it["data"][0]
        out.append(dict(id=m["nasa_id"], title=m.get("title", ""), center=m.get("center"), date=m.get("date_created", "")[:10],
                        desc=(m.get("description") or "")[:90].replace("\n", " ")))
    return out
if __name__ == "__main__":
    if sys.argv[1] == "--files":
        for nid in sys.argv[2:]:
            fs = [i["href"] for i in json.load(urllib.request.urlopen(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}", timeout=60))["collection"]["items"]]
            print("##", nid); [print("  ", f) for f in fs]
    else:
        for q in sys.argv[1:]:
            print("##", q)
            for r in search(q):
                print(f"  {r['id']} | {r['title'][:55]} | {r['center']} | {r['date']} | {r['desc'][:60]}")
