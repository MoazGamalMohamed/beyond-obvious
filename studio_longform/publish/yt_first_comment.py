# -*- coding: utf-8 -*-
"""Post each long-form film's first comment on YouTube once the film is public.

Each film record in longform_schedule.json may carry "first_comment" (an engaging question or a tease of the next
film: never a link, never "subscribe"). After the film's publish_at has passed, this posts it from the brand's own
channel (commentThreads.insert) and records "first_comment_id". Pinning is not offered by the YouTube Data API:
pin it in YouTube Studio (Comments -> the comment's menu -> Pin), one tap per film.

    python3 yt_first_comment.py            # post every due comment
    python3 yt_first_comment.py --dry      # show what would be posted
"""
import os, sys, json, datetime
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

HERE = os.path.dirname(os.path.abspath(__file__))
SCHED = os.path.join(HERE, "longform_schedule.json")
TOKENS = os.environ.get("LF_TOKENS", "/mnt/project-files/studio/autopost")
TOKEN = {"WL": "token_whatiflab.json", "IZ": "token_idiomzoo.json", "BO": "token.json"}
FORBIDDEN = "UC2L4wx8oIv2M_udbBtMGZHQ"            # the owner's personal channel: never post there


def main(dry=False):
    sched = json.load(open(SCHED, encoding="utf-8"))
    now = datetime.datetime.now(datetime.timezone.utc)
    changed = False
    for f in sched["films"]:
        txt, vid = f.get("first_comment"), f.get("youtube_id")
        if not txt or not vid or f.get("first_comment_id"):
            continue
        if datetime.datetime.fromisoformat(f["publish_at"].replace("Z", "+00:00")) > now:
            print("not public yet:", f["stem"], f["publish_at"]); continue
        if "http" in txt.lower() or "subscribe" in txt.lower():
            print("REFUSED (no links / subscribe asks):", f["stem"]); continue
        if dry:
            print("would post on", vid, ":", txt); continue
        tok = os.path.join(TOKENS, TOKEN[f["brand"]])
        creds = Credentials.from_authorized_user_file(tok)
        if not creds.valid:
            creds.refresh(Request()); open(tok, "w").write(creds.to_json())
        yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
        ch = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
        if ch == FORBIDDEN or ch != f["youtube_channel"]:
            print("ABORT: token is for the wrong channel", f["stem"]); continue
        r = yt.commentThreads().insert(part="snippet", body={"snippet": {
            "videoId": vid, "topLevelComment": {"snippet": {"textOriginal": txt}}}}).execute()
        f["first_comment_id"] = r["id"]; changed = True
        print("posted", f["stem"], r["id"], "-> pin it in YouTube Studio")
    if changed:
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(dry="--dry" in sys.argv)
