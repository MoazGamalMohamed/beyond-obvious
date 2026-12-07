"""Threads token health check (run by threads_health.yml).

For the brand token in THREADS_TOKEN, verify it still works by calling /me and
report the account + how many days until it expires (via debug_token when the
app secret is available). Never prints the token itself. Always exits 0 so the
weekly check never fails a run; it emits a GitHub Actions ::warning:: when a
token is missing, invalid, or within RENEW_DAYS of expiry so moaz gets an early
heads-up to refresh (python threads_token.py refresh ...; see THREADS_SETUP.md).
"""
import os
import sys
import json
import datetime
import urllib.request
import urllib.parse
import urllib.error

BRAND = os.environ.get("BRAND", "brand")
PRIMARY = os.environ.get("THREADS_GRAPH_HOST", "graph.threads.net").strip()
HOSTS = [PRIMARY, "graph.threads.com" if PRIMARY == "graph.threads.net" else "graph.threads.net"]
RENEW_DAYS = int(os.environ.get("RENEW_DAYS", "14"))


def clean(t):
    t = (t or "").strip().strip('"').strip("'").strip()
    return "".join(t.split())


def call(path, params):
    last = None
    for host in HOSTS:
        url = "https://%s/%s?%s" % (host, path, urllib.parse.urlencode(params))
        try:
            with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            raise RuntimeError("HTTP %s: %s" % (e.code, e.read().decode()[:200]))
        except urllib.error.URLError as e:
            last = e
            continue
    raise RuntimeError("host unreachable: %s" % last)


def warn(msg):
    print("::warning title=Threads token (%s)::%s" % (BRAND, msg))


def main():
    tok = clean(os.environ.get("THREADS_TOKEN"))
    if not tok:
        print("[%s] no token set yet (Threads profile not enabled) - skipping." % BRAND)
        return
    try:
        me = call("v1.0/me", {"fields": "id,username", "access_token": tok})
        print("[%s] token OK - @%s (user id %s)" % (BRAND, me.get("username"), me.get("id")))
    except Exception as e:
        warn("token is NOT working (%s). Re-mint and update the secret - see THREADS_SETUP.md." % e)
        return
    # Optional expiry check (needs the app secret; skipped if absent).
    secret = clean(os.environ.get("THREADS_APP_SECRET"))
    if not secret:
        print("[%s] (expiry check skipped - THREADS_APP_SECRET not set)" % BRAND)
        return
    try:
        dbg = call("debug_token", {"input_token": tok, "access_token": tok + "|" + secret})
        exp = dbg.get("data", {}).get("expires_at")
        if exp:
            left = (datetime.datetime.utcfromtimestamp(exp) - datetime.datetime.utcnow()).days
            print("[%s] token expires in ~%d days" % (BRAND, left))
            if left <= RENEW_DAYS:
                warn("token expires in ~%d days - refresh it soon (python threads_token.py refresh)." % left)
    except Exception as e:
        print("[%s] (expiry check unavailable: %s)" % (BRAND, e))


if __name__ == "__main__":
    main()
