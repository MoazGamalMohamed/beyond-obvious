"""Shared helpers for Threads (Meta) auto-cross-posting.

Threads is NOT part of the Facebook Graph API we use for Facebook + Instagram.
It has its own host (graph.threads.net) and its own per-account access token
(scopes: threads_basic, threads_content_publish) obtained through the Threads
OAuth flow. A Facebook Page token (our META_TOKEN) CANNOT call the Threads API,
so each brand needs its own Threads token, stored as a separate secret and
passed in as THREADS_TOKEN at run time (one brand per workflow, never mixed).

Nothing here touches Facebook/Instagram. meta_common is imported only so the
poster can look up the public permalink of the Instagram reel we link back to.
"""
import os
import sys
import json
import datetime
import urllib.request
import urllib.parse
import urllib.error

# Threads API version + host. graph.threads.net is the long-standing host; Meta
# is migrating some docs to graph.threads.com, so the host is overridable and we
# fall back to the alternate automatically on a name/connection error.
GV = os.environ.get("THREADS_API_VERSION", "v1.0")
_PRIMARY = os.environ.get("THREADS_GRAPH_HOST", "graph.threads.net").strip()
_ALT = "graph.threads.com" if _PRIMARY == "graph.threads.net" else "graph.threads.net"
HOSTS = [_PRIMARY, _ALT]

# Threads post text hard limit (characters). We keep teasers well under this.
TEXT_LIMIT = 500


def clean_token(t):
    """Undo common paste mistakes in a stored secret (same rules as META_TOKEN):
    surrounding whitespace/quotes, a 'Bearer '/'THREADS_TOKEN=' prefix, or stray
    line breaks. A real access token never contains whitespace."""
    t = (t or "").strip().strip('"').strip("'").strip()
    for p in ("Bearer ", "bearer ", "THREADS_TOKEN=", "THREADS_TOKEN:", "access_token="):
        if t.startswith(p):
            t = t[len(p):].strip().strip('"').strip("'").strip()
    return "".join(t.split())


def token():
    """The Threads user access token for THIS brand's run, or None if not set.

    Returns None (not an error) when the secret is missing/empty so a workflow
    can be merged and simply no-op until the brand's Threads profile is enabled
    and its token added — Threads is a secondary channel and must never fail a
    run or block the main IG/FB/YT/TikTok cadence.
    """
    t = clean_token(os.environ.get("THREADS_TOKEN"))
    return t or None


def log(*a):
    print(datetime.datetime.now().strftime("%H:%M:%S"), *a, flush=True)


def _req(path, data=None, method=None, host_tok=None):
    """Call the Threads Graph API. `path` is everything after the version, e.g.
    'me' or '<user-id>/threads'. GET params / POST body go in `data`. Tries the
    primary host then the alternate on a connection/name error (domain migration-
    safe). Raises RuntimeError with the API's error body on an HTTP error."""
    last = None
    for host in HOSTS:
        url = "https://%s/%s/%s" % (host, GV, path)
        body = None
        if method in (None, "GET") and data:
            url += "?" + urllib.parse.urlencode(data)
        elif data is not None:
            body = urllib.parse.urlencode(data).encode()
        r = urllib.request.Request(url, data=body, method=method or ("POST" if body else "GET"))
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            # A real API error (bad scope, expired token, ...) — don't retry hosts.
            detail = e.read().decode()[:400]
            raise RuntimeError("HTTP %s: %s" % (e.code, detail))
        except urllib.error.URLError as e:
            last = e  # name/connection problem — try the alternate host
            continue
    raise RuntimeError("Threads host unreachable (%s): %s" % (", ".join(HOSTS), last))


def get(path, tok, **params):
    params["access_token"] = tok
    return _req(path, data=params, method="GET")


def resolve_user(tok):
    """Return (threads_user_id, username) for the token's account."""
    me = get("me", tok, fields="id,username")
    return me["id"], me.get("username", "")


def load_json(path, default):
    return json.load(open(path)) if os.path.exists(path) else default


def save_json(path, obj):
    json.dump(obj, open(path, "w"), indent=1)


def to_unix(iso_z):
    dt = datetime.datetime.strptime(iso_z, "%Y-%m-%dT%H:%M:%SZ")
    return int(dt.replace(tzinfo=datetime.timezone.utc).timestamp())


def today_chicago():
    """Current date in America/Chicago (CST = UTC-6; project posts on CST)."""
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=6)).date()
