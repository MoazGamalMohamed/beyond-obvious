"""Read-only: list Buffer GraphQL API queries/mutations, to see whether comments
(Buffer Community) can be read or replied to through the API."""
import os, re
from buffer_tiktok import gql
key = os.environ.get("BUFFER_API_KEY", "").strip()
q = "{ __schema { queryType { fields { name args { name } } } mutationType { fields { name args { name } } } } }"
st, j = gql(key, q)
s = (j.get("data") or {}).get("__schema") or {}
if not s:
    print("introspection unavailable:", st, str(j)[:300])
for kind in ("queryType", "mutationType"):
    names = [f["name"] for f in ((s.get(kind) or {}).get("fields") or [])]
    print(kind, len(names), ":", ", ".join(names))
    hits = [n for n in names if re.search("comment|communit|reply|engage|conversation|inbox", n, re.I)]
    print("  COMMENT-RELATED", kind, ":", hits or "none")
