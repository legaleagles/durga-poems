# Instagram: one poem a day

`workflows/instagram-daily.yml` runs every day at about 6:53 pm India time. It
1. picks the next poem from `poems.py` (in site order, starting over once all are posted),
2. makes a 1080×1920 reel with `make_reel.py` (banner, stanzas, tanpura drone, "link in bio" card),
3. commits it to `reels/` so it is public at `durga.pedagopu.com/reels/…`,
4. posts it as a Reel, and as a Story (a still picture if the reel is over 59 s),
5. records it in `reels/state.json`.

`workflows/instagram-key-check.yml` checks every Monday that the key still works, and fails
(GitHub then emails you) if it doesn't.

Secrets (Settings → Secrets and variables → Actions):
- `IG_TOKEN` (required): the access token from Meta (setup step 5).
- `IG_USER_ID` (optional): found automatically from the token.

Without `IG_TOKEN` the job only makes the reel and posts nothing.
Run it by hand: Actions → "Instagram — poem of the day" → Run workflow (tick "dry run" to only make the reel; it appears under the run as a download).

Setup steps: 1 Instagram professional account · 2 Meta business portfolio · 3 Meta app ("Manage messaging & content on Instagram") · 4 Unified login configuration · 5 Generate token (accept the tester invite on instagram.com) · 6 Save it as the `IG_TOKEN` secret.
