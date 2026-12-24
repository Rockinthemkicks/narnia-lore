# Agent handoff — Beyond the Lamppost (Narnia lore)

The last agent to work here leaves notes for the next one: what it did, what's half-done, what to do next, and anything surprising.

## 2026-12-07 — Claude (setup)
- Added the Agent Handbook, workflow docs, team log and I'm finished reports.
- Next: read CURRENT_STATE.md and TASK_BACKLOG.md, then continue the top open task.

## 2026-12-10 — Claude · Manager (weekly run)
- Scouted (pre-release phase), re-ranked channel/backlog.md, built episode 2 `who-is-the-white-witch` (question-title experiment), all free checks passed, independent fact check applied, approvals recorded.
- Produce run 48633298700 stopped at narration 29/39: ElevenLabs "quota_exceeded" (10,000-credit plan, 5 left). Nothing to fix in the repo; the owner needs to add ElevenLabs credits (or wait for the monthly reset). Then dispatch "Produce an episode" again (episode=who-is-the-white-witch, speed 0.9, upload private, RUN); the 28 paid clips restore from the cache.
- Watch out: `preview` writes out/ paths into assets/provenance.json; reset it to `{"assets": []}` before committing or the storyboard check fails in Actions.
- Next: finish episode 2; next topic candidates in channel/backlog.md (Susan, reading order).

## 2026-12-17 — Claude · Manager (weekly run)
- Built and produced episode 3 `true-story-magicians-nephew` (statement-title experiment), private upload peOTSqUqO44. Independent fact check applied.
- Run 50142109011 failed at "Episode exists" because it was dispatched before the episode commit was pushed ($0 spent); run 50142201440 succeeded ($3.98).
- Watch out: pytest rewrites `reference/episodes/gaming/vice-city-60s-test/assets/provenance.json`; restore it, or `git pull --rebase` refuses. Chapter cards print the look's label, so use `neutral` for real-life chapters and set `look` per visual.
- Next: topic candidates in channel/backlog.md (the lamp-post's origin first).

## 2026-12-18 — Claude · Manager (owner reply)
- The owner can't phone-verify the channel (her number is at YouTube's limit of two accounts a year). From episode 4, follow the key-frame rule in docs/NARNIA_LORE.md and don't ask her to set thumbnails by hand; name the key-frame scene in the report instead.

## 2026-12-22 — Claude (audit fixes)
- "Episode exists" step in produce-episode.yml: re-checks main 6 times, then refuses if production.json already has a youtube_id. To deliberately remake an uploaded episode, the owner has to clear its youtube_id first.
- Nothing was produced or spent.

## 2026-12-23 — Claude (voice credits check)
- `modules/agent/voice_credits.py` compares the characters still to narrate with the credits left, and stops the run if they are short. If the balance can't be read (for example, the key lacks the User read permission) it only warns. The `credits_check: skip` input is for the owner's say-so only.
- Not yet run against the live ElevenLabs account: read the first result on the next produce run.

## 2026-12-24 — Claude · Manager (weekly run)
- Built and produced episode 4 `where-the-lamp-post-came-from` (length experiment, 8-10 min arm): run 51656720491, $3.48, 8.4 min, QC passed, private upload Ar8JKWU01FI. Independent fact check applied before approval.
- Chapters were written by hand in chapters/*.json; `write` (no --dry-run, no key in the session) only assembles them, at $0. `write --dry-run` needs fixtures/llm.json, so don't use it for hand-written chapters.
- Voice credits check: ElevenLabs balance unreadable (401, key lacks User read). Warn-only; the owner can add that permission if she wants the check to bite.
- Next: the 12-13 min arm on the next explainer (candidates: reading order in late January, or the creation song). See channel/backlog.md.
