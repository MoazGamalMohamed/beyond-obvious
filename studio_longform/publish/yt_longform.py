"""Schedule a long-form film on its brand's YouTube channel: private upload that goes public at publish_at.

    python yt_longform.py <stem> <film_dir>

Reads the film's record in longform_schedule.json (brand, title, publish_at, desc_file, tags). The OAuth token
for the brand lives outside the repo ($LF_TOKENS, default /mnt/project-files/studio/autopost). The channel id is
checked against the record's youtube_channel before anything is uploaded, and the personal channel is refused.
Idempotent: the video id is written back into the record (youtube_id / youtube_url), so a re-run only refreshes
the thumbnail / captions / status check.
"""
import os, sys, json, datetime
os.environ.setdefault("OAUTHLIB_RELAX_TOKEN_SCOPE", "1")
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

HERE = os.path.dirname(os.path.abspath(__file__))
SCHED = os.path.join(HERE, "longform_schedule.json")
TOKENS = os.environ.get("LF_TOKENS", "/mnt/project-files/studio/autopost")
TOKEN = {"WL": "token_whatiflab.json", "IZ": "token_idiomzoo.json", "BO": "token.json"}
FORBIDDEN = "UC2L4wx8oIv2M_udbBtMGZHQ"            # the owner's personal channel: never upload there
CATEGORY = {"WL": "27", "IZ": "27", "BO": "27"}   # Education


def log(*a):
    print(datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S"), *a, flush=True)


def main(stem, film_dir):
    sched = json.load(open(SCHED, encoding="utf-8"))
    film = next(f for f in sched["films"] if f["stem"] == stem)
    tok = os.path.join(TOKENS, TOKEN[film["brand"]])
    creds = Credentials.from_authorized_user_file(tok)
    if not creds.valid:
        creds.refresh(Request()); open(tok, "w").write(creds.to_json())
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    ch = yt.channels().list(part="snippet", mine=True).execute()["items"][0]
    log("channel:", ch["snippet"]["title"], ch["id"])
    if ch["id"] == FORBIDDEN or ch["id"] != film["youtube_channel"]:
        raise SystemExit("ABORT: token is for the wrong channel")
    vid = film.get("youtube_id")
    if not vid:
        desc = open(os.path.join(HERE, film["desc_file"]), encoding="utf-8").read().replace("<", "‹").replace(">", "›")
        assert len(desc) <= 4900, len(desc)
        body = {"snippet": {"title": film["title"], "description": desc, "categoryId": CATEGORY[film["brand"]],
                            "defaultLanguage": "en", "defaultAudioLanguage": "en", "tags": film.get("tags", [])},
                "status": {"privacyStatus": "private", "publishAt": film["publish_at"],
                           "selfDeclaredMadeForKids": False, "embeddable": True}}
        media = MediaFileUpload(os.path.join(film_dir, stem + ".mp4"), mimetype="video/mp4",
                                chunksize=32 * 1024 * 1024, resumable=True)
        req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
        resp = None
        while resp is None:
            st, resp = req.next_chunk()
            if st: log("upload %d%%" % int(st.progress() * 100))
        vid = resp["id"]
        film["youtube_id"], film["youtube_url"] = vid, "https://youtu.be/" + vid
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        log("UPLOADED", vid)
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(os.path.join(film_dir, stem + "_thumb.png"),
                                                                mimetype="image/png")).execute()
    log("thumbnail set")
    caps = yt.captions().list(part="snippet", videoId=vid).execute().get("items", [])
    srt = os.path.join(film_dir, stem + ".en.srt")
    if os.path.exists(srt) and not any(c["snippet"]["language"] == "en" for c in caps):
        yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": "en", "name": "English",
                                                               "isDraft": False}},
                             media_body=MediaFileUpload(srt, mimetype="application/octet-stream")).execute()
        log("captions uploaded")
    v = yt.videos().list(part="status", id=vid).execute()["items"][0]["status"]
    log("STATUS", v["privacyStatus"], "publishAt", v.get("publishAt"), "madeForKids", v.get("madeForKids"))
    log("URL https://youtu.be/" + vid)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
