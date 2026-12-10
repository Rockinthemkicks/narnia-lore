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
