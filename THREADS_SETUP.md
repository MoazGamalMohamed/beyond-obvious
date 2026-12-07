# Threads cross-posting — setup

When a brand's daily short goes live on Instagram, the **actual video** is
cross-posted to that brand's **Threads** profile — full parity with the other
channels. If the video genuinely can't be posted (no public URL, unreachable, or
a Threads processing error), it **falls back to a short text teaser that links
back to the Instagram reel** instead of skipping. Every part is built so it can
never fail a run or hold up the main IG / FB / YouTube / TikTok cadence, and it
stays dormant (no-op) until each brand's token is added.

**Video hosting (Threads fetches the video from a public URL):** BO and WL use
the GitHub Pages site (`docs/`, the same host Instagram uses). IZ videos aren't
on Pages (that site is near its 1 GB cap and feeds BO/WL Instagram), so the IZ
workflow hosts each due video as a public **GitHub Release** asset
(`threads-media` tag) — this repo is public and Release assets don't count
against the Pages limit. Threads video limits are 5 min / 1 GB / 9:16, so the
~60 s shorts fit; a long-form video (>5 min) would use the teaser fallback.

**Fi Sabil is on hold:** `threads_fs.yml` sets `THREADS_HOLD: "1"`, so FS never
posts to Threads until that line is removed (and its IG posting is live).

**Long-form films:** `threads_longform.yml` posts a Threads **text teaser +
YouTube link** for each WL/BO/IZ long-form film (long-form >5 min exceeds the
Threads video limit, so the full film stays on YouTube/Facebook). It reads
`studio_longform/publish/longform_schedule.json` and posts a film's teaser only
**at/after its `publish_at`** (the YouTube video is private until its slot, so
the link 404s before then). The schedule's permanent home is the long-form
engine branch (`claude/project-thread-10eaga`), which the pipeline appends to as
each film is scheduled; the workflow fetches the schedule from that branch at
run time, falling back to `main`'s copy, then to an empty schedule. So the
teasers fire on each film's slot with no PR dependency, and it stays a no-op
whenever no film is due.

## The one thing that is different from IG/FB

Threads is **not** on the Facebook Graph API. It has its own host
(`graph.threads.net`) and its own **per-account access token** with scopes
`threads_basic` and `threads_content_publish`. **The shared `META_TOKEN` (a
Facebook Page token) cannot post to Threads at all.** So each brand needs its
own Threads token, stored as its own secret. Nothing below changes `META_TOKEN`
(it is still used — only to read the Instagram reel's public link).

## What's already wired (merged, dormant until tokens exist)

| Brand | Threads | Posts secret | Reads (for the link) |
|---|---|---|---|
| Beyond Obvious | @beyondobviousmoaz | `THREADS_TOKEN_BO` | `META_TOKEN` + Page `1413650968505167` |
| What If Lab | @whatiflab_moaz | `THREADS_TOKEN_WL` | `META_TOKEN` + Page `1484071088120232` |
| Idiom Zoo | @idiomzoo | `THREADS_TOKEN_IZ` | `META_TOKEN` + Page `1494526067076336` |
| Fi Sabil Al-Ilm | @fisabilalilm | `THREADS_TOKEN_FS` | `META_TOKEN` + Page `1508906655640704` |

Workflows: `threads_bo.yml`, `threads_wl.yml`, `threads_iz.yml`, `threads_fs.yml`
(daily, ~30 min after each brand's IG slot), `threads_guard.yml` (re-dispatches
all four every 6 h — the silent-skip backstop), `threads_health.yml` (weekly
token check). A teaser is posted **only for a reel already live on Instagram**,
with a duplicate guard (reads the account first; refuses to post if it can't).

## Steps left for moaz (one-time, ~15 min)

1. **Enable the Threads profile for each brand** — in the Instagram app on each
   brand, open the brand's Threads profile once so it exists. (You said this is
   done for all four.)

2. **Add the Threads API to your Meta app** (the same app behind `META_TOKEN`):
   - developers.facebook.com → your app → **Add product / Use cases** → add
     **"Access the Threads API"**.
   - Under its settings, add the redirect/callback (any valid HTTPS URL works for
     token generation, e.g. `https://localhost/`), and make sure the four Threads
     accounts can authorize it (add them under app roles/testers, or set the app
     Live).

3. **Mint a long-lived token for each brand** (repeat 4×, once per brand):
   - Open the **Graph API Explorer**, switch the dropdown from *Facebook* to
     **threads.net**, pick the brand's Threads account, click **Generate Threads
     Access Token**, and approve the `threads_basic` + `threads_content_publish`
     permissions. That gives a **short-lived** (~1 h) token.
   - Exchange it for a **long-lived** (~60-day) token:
     ```
     python threads_token.py exchange --token "<short-lived>" --secret "<your Threads App secret>"
     ```
     It prints the long-lived token and **which account it belongs to** — check
     that so the right brand's token goes into the right secret.

4. **Add the four repo secrets** (Settings → Secrets and variables → Actions):
   `THREADS_TOKEN_BO`, `THREADS_TOKEN_WL`, `THREADS_TOKEN_IZ`, `THREADS_TOKEN_FS`.
   *(Optional)* add `THREADS_APP_SECRET` = your Threads App secret, so the weekly
   health check can also report days-until-expiry.

   The moment a brand's secret is set, that brand starts cross-posting on its next
   slot. Nothing else to flip.

5. **Verify any token** without posting:
   ```
   python threads_token.py whoami --token "<token>"
   ```

## Keeping it running (~once a month)

Threads long-lived tokens last ~60 days. Refresh each one (while it's still
valid and >24 h old) and paste the result back into its secret:
```
python threads_token.py refresh --token "<current long-lived token>"
```
`threads_health.yml` warns you in the weekly run when a token is close to expiry
or stops working, so you're not caught out. If a token has already expired,
re-do step 3 for that brand.

## Notes

- **Host**: Meta is migrating docs from `graph.threads.net` to `graph.threads.com`.
  Everything defaults to `graph.threads.net` and automatically falls back to the
  other on a connection error. To pin one, set `THREADS_GRAPH_HOST` (env on the
  workflow, or `--host` on `threads_token.py`).
- **Teaser text** = the reel's title + a short CTA (Arabic CTA for Fi Sabil), with
  the Instagram reel link attached as a preview. The full caption/hashtags stay
  on Instagram. Threads' text limit is 500 chars; teasers are kept well under it.
- **Brand separation**: each workflow pins one brand's token + Page + schedule +
  state files. A run can only touch its own brand's Threads account.
