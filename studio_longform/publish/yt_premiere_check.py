"""List long-form films that should premiere and check which ones YouTube already treats as a Premiere.

    python yt_premiere_check.py            # all brands, films not yet public

For each record with "premiere": true and a youtube_id, reads the video through the Data API (read-only) and
records premiere_state: "set" (upcoming watch page with a scheduled start = Premiere is live in Studio) or "todo".
Prints the Studio step for every film still to do. Uses the same brand tokens + channel check as yt_longform.py.
"""
import json, datetime
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import os
import yt_longform as Y


def client(brand):
    tok = os.path.join(Y.TOKENS, Y.TOKEN[brand])
    creds = Credentials.from_authorized_user_file(tok)
    if not creds.valid:
        creds.refresh(Request()); open(tok, "w").write(creds.to_json())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def main():
    sched = json.load(open(Y.SCHED, encoding="utf-8"))
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    todo, clients = [], {}
    for f in sorted(sched["films"], key=lambda f: f["publish_at"]):
        if not f.get("premiere") or not f.get("youtube_id") or f["publish_at"] < now:
            continue
        yt = clients.setdefault(f["brand"], client(f["brand"]))
        f["premiere_state"] = Y.premiere_state(yt, f["youtube_id"])
        print(f'{f["brand"]} {f["publish_at"][:10]} {f["premiere_state"]:4} {f["title"]}')
        if f["premiere_state"] != "set":
            todo.append(f'  {f["brand"]} {f["title"]}\n    ' + Y.studio_steps(f, f["youtube_id"]))
    json.dump(sched, open(Y.SCHED, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(Y.SCHED, "a").write("\n")
    print(f"\n{len(todo)} film(s) still need the Studio Premiere switch" + (":\n" + "\n".join(todo) if todo else "."))


if __name__ == "__main__":
    main()
