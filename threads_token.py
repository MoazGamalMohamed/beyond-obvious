"""Threads token helper — run LOCALLY by moaz to mint / refresh / verify a
brand's long-lived Threads access token. Nothing here posts anything.

Threads long-lived user tokens last ~60 days and are refreshable. Full steps are
in THREADS_SETUP.md; this tool is the command part of them.

Verify a token (prints the account it belongs to — do this to confirm you pasted
the right brand's token into the right secret):
    python threads_token.py whoami --token "<THREADS_TOKEN>"

Exchange a SHORT-lived token (from the Graph API Explorer, ~1h) for a LONG-lived
one (~60 days). Needs your Threads App secret:
    python threads_token.py exchange --token "<short-lived>" --secret "<app-secret>"

Refresh a long-lived token (extends it ~60 days; token must be >24h old):
    python threads_token.py refresh --token "<long-lived>"

Host override if Meta has moved you to the .com domain:
    --host graph.threads.com   (default: graph.threads.net)
"""
import sys
import json
import argparse
import datetime
import urllib.request
import urllib.parse
import urllib.error


def call(host, path, params):
    url = "https://%s/%s?%s" % (host, path, urllib.parse.urlencode(params))
    try:
        with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit("HTTP %s: %s" % (e.code, e.read().decode()[:400]))


def human_expiry(seconds):
    days = round(int(seconds) / 86400, 1)
    when = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(seconds=int(seconds))
    return "%s days (around %s UTC)" % (days, when.strftime("%Y-%m-%d"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["whoami", "exchange", "refresh"])
    ap.add_argument("--token", required=True)
    ap.add_argument("--secret", help="Threads App secret (exchange only)")
    ap.add_argument("--host", default="graph.threads.net")
    args = ap.parse_args()
    tok = "".join(args.token.split())

    if args.action == "whoami":
        me = call(args.host, "v1.0/me", {"fields": "id,username", "access_token": tok})
        print("Threads account: @%s  (user id %s)" % (me.get("username"), me.get("id")))
        return

    if args.action == "exchange":
        if not args.secret:
            sys.exit("exchange needs --secret (your Threads App secret).")
        j = call(args.host, "access_token", {
            "grant_type": "th_exchange_token",
            "client_secret": args.secret,
            "access_token": tok,
        })
    else:  # refresh
        j = call(args.host, "refresh_access_token", {
            "grant_type": "th_refresh_token",
            "access_token": tok,
        })

    new = j.get("access_token")
    exp = j.get("expires_in", 0)
    print("\nNew long-lived token (valid ~%s):\n" % human_expiry(exp))
    print(new)
    # Confirm which account it belongs to, so the right secret gets the right token.
    try:
        me = call(args.host, "v1.0/me", {"fields": "id,username", "access_token": new})
        print("\nBelongs to Threads account: @%s (user id %s)" % (me.get("username"), me.get("id")))
    except SystemExit:
        pass
    print("\nPaste this into the matching repo secret (THREADS_TOKEN_BO / _WL / _IZ / _FS).")


if __name__ == "__main__":
    main()
