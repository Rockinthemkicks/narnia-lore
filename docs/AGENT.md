# The Narnia lore channel agent

Owner decision (2026-12-06): same standing authorization as the Unplayed History agent. It runs the channel on
its own, as long as it keeps learning and developing. It plans, writes, produces and uploads (private until
YouTube allows public API uploads), inside hard limits it can't raise.

## The loop

1. **Learn (weekly, free).** `Channel insights` workflow, Mondays: pulls the channel's analytics (read-only),
   finds the exact lines where viewers leave, compares videos, and writes `channel/playbook.md`. Patterns are
   only called lessons once there are 5+ videos with data; before that the playbook leans on outside benchmarks.
2. **Scout (weekly, free).** Narnia videos beating their own channel's average views ("outliers"), plus the
   agent's own web research: Netflix/Tudum and trade press news about the films, trailers and cast
   announcements (as topics, never as footage), Reddit (r/Narnia, r/NarniaMovies), TikTok/X trends, and the
   release calendar in `config/agent.json`.
3. **Plan.** Picks the next topic from the scout, the playbook and `channel/backlog.md`, following
   `content_plan` for the current phase (pre-release, release window, evergreen). Changes one thing per video
   (the playbook's "next experiment") so results can be attributed. Updates the backlog.
4. **Make.** Research with sources (the books by chapter, Lewis's letters and essays, biographies, scholarship,
   official film sources), outline, script with every claim sourced, fact check, storyboard, free preview.
   Records the research, outline and script approvals itself (standing authorization) only when the checks pass.
5. **Produce and upload.** The `Produce an episode` workflow (episode folder name, speed, `RUN`): budget gate
   (fails closed), paid production within the limits, package, thumbnail, publication rights check, then a
   private upload with the AI disclosure set. It never uploads the same episode twice, and refuses while the
   channel has no name in `config/brand.json`.
6. **Report and learn again.** Tells the owner what it made, why, what it cost, and the YouTube Studio link.

## Hard limits (config/agent.json; only the owner changes them)

- Spending: $30 per calendar month, $10 per episode, $8 per run. Separate from Unplayed History's limits (if
  both channels use the same OpenAI and ElevenLabs accounts, the bills add up). Every paid call goes through
  the ledger (`channel/spend_ledger.jsonl`, committed); limits fail closed.
- Facts: every claim needs a source; unsupported claims are cut or flagged, never filled in.
- Rights: no footage, stills, trailers, posters, soundtrack, book illustrations or covers. Original
  illustrations, original score, owner-supplied assets with rights recorded. Book quotes only a few words.
- Images never name protected characters, places, actors, studios or the illustrator. Continuities stay separate.
- AI disclosure: uploads set YouTube's altered/synthetic-content flag (AI narration voice).
- The owner can stop it at any time: pause the scheduled task or disable the workflows.

## Publishing

YouTube locks videos uploaded through an API project that hasn't passed its compliance audit as private. The
agent uploads finished episodes as **private** and tells the owner, who makes them public in YouTube Studio.

## One-time setup (owner, ~15 minutes, on a computer)

1. **Create the channel** in YouTube (a separate channel under your Google account). Pick its name, then put
   the same name in `config/brand.json` ("name"). Tip: keep the word "Narnia" out of the channel name itself
   (it's a trademark); it's fine in video titles.
2. **Narrator voice.** Done: picked 2026-12-06 (`config/brand.json` narrator_voice_id). Keep it in My Voices in ElevenLabs.
3. **API keys as repository secrets** (GitHub → this repo → Settings → Secrets and variables → Actions):
   `OPENAI_API_KEY` and `ELEVENLABS_API_KEY`. The ElevenLabs key must have the **Text to Speech** permission (in ElevenLabs →
   API keys, a restricted key needs "Text to Speech: Access"; the 2026-12-06 run stopped with "missing the
   permission text_to_speech" before spending anything). (The narrator voice is already set in `config/brand.json`;
   an `ELEVENLABS_VOICE_ID` secret would override it.)
4. **YouTube access.** You can reuse the Google Cloud project and OAuth client you made for Unplayed History
   (same Client ID and secret), or make a new one the same way (docs in the unplayedhistory repo). Then:
   open https://developers.google.com/oauthplayground → gear icon → tick **Use your own OAuth credentials** →
   paste the Client ID and secret. In "Step 1", enter these scopes and press **Authorize APIs**:
   `https://www.googleapis.com/auth/yt-analytics.readonly https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/youtube.upload`
   When Google asks which channel, **pick the new Narnia channel** (not Unplayed History). "Step 2" →
   **Exchange authorization code for tokens** → copy the **Refresh token**.
5. Add three more repository secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.

Never paste these into a chat, an issue or a file. The workflows read them as secrets.
