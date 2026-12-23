# Decisions and changes

The owner decides. Claude records approved changes here (newest at the bottom) and the Manager adds
proposals marked PROPOSED. To approve one, tell Claude (or edit it to APPROVED / REJECTED).

### 2026-12-07 — approved by the owner
- APPROVED: Set up the Agent Handbook, workflow docs, team log and I'm finished reports for this project.
- APPROVED: One AI-agnostic knowledge base: each repo's `handbook/` for the project, the private `agent-hq` repo for portfolio-wide rules, goals and the approval queue.
- APPROVED (2026-12-07): Build Instagram/Facebook/TikTok posting by reusing the reels agent's publisher. Every public post needs the owner (she runs it with action = post).
- APPROVED (2026-12-08): Instagram/Facebook stats are read weekly by the agent with the brand Page's own keys; Muse is not connected to the owner's personal Meta account.

### 2026-12-09 15:27 — proposed by the Manager (waiting for the owner)
- APPROVED (2026-12-09, owner): Workflow 06 / code (social/check.py): exit non-zero only on ❌, never on ➖, and list ❌ lines first in the 'Run failed' summary. Add a dated Improvement note to the Workflow 06 doc.
- APPROVED (2026-12-09, owner): Workflow 06 doc: add a troubleshooting note for the two errors seen this week (Facebook invalidated session; Instagram '(#100) account_type'), including what actually fixed each once known.
- APPROVED (2026-12-09, owner): 00_INDEX.md: links for workflows 05-07 are missing the 'workflows/' prefix used by 01-04, so they may not resolve. Fix the paths.
- APPROVED (2026-12-09, owner): Workflow 01 doc: add a step that a 'nothing new' run must state the reason in the report.

### 2026-12-09 — owner approved all 4 proposals above; Claude implemented them (see workflow docs' Improvement notes).

### 2026-12-18 — approved by the owner
- APPROVED (2026-12-18, owner): The channel can't be phone-verified for now (her number has already verified two accounts this year), so custom thumbnails are off. Each episode puts a strong, uncluttered full-frame "key frame" illustration in the opening and reuses it mid-video and near the end, so one of YouTube's auto-picked stills works as a thumbnail (rules in docs/NARNIA_LORE.md). Reports stop asking her to set thumbnails by hand.

### 2026-12-14 10:59 — proposed by the Manager (waiting for the owner)
- PROPOSED: Workflow 03 / code (`handbook.kit run` wrapper or produce workflow): on failure, the report must include the name of the failing step and the cost spent in that run, instead of the generic 'ended with status failure' message.
- PROPOSED: Workflow 03 doc: add a pre-flight step that checks remaining ElevenLabs credits against the script's character count before the budget gate passes. This is an extra safety check and does not skip any approval step. Add a dated Improvement note.
- PROPOSED: Workflow 07 doc: add a troubleshooting row for Facebook '(#10) pages_read_user_content / Page Public Content Access' (permission or app-feature needed on the Meta app, not a token problem). Also state that unreadable metrics are reported as 'unknown', never 0.
- PROPOSED: Workflow 07 / code (`social/insights.py`): when Facebook insights fail, mark the run NEEDS ATTENTION rather than 'Finished', so a blocked data source is not missed in the standup.

### 2026-12-21 02:39 — proposed by the Manager (waiting for the owner)
- PROPOSED: Handbook 'The team' section: add Publisher (Workflows 05 and 06, code in social/), which files reports but is not listed, so it can be counted in the weekly check for agents with 0 reports.
- PROPOSED: Workflow 03 doc: add 'thumbnail result (uploaded or refused, with reason)' to the report step, and a dated Improvement note.
- PROPOSED: Workflow 07 doc / code (social/insights.py): the report lists each source as 'read OK' or 'failed: reason'. A follower count is shown as 'unknown' unless the API returned the number explicitly, so a real 0 can be told from a failed read. The pending 'NEEDS ATTENTION on Facebook failure' change can be done together with this.
- PROPOSED: Still waiting for your OK from last week (not repeated here): the failing-step and cost message in failure reports, the ElevenLabs credit pre-flight in Workflow 03, and the Workflow 07 Facebook #10 troubleshooting row with the 'unknown, never 0' rule.

### 2026-12-22 — approved by the owner (health audit)
- APPROVED: The produce workflow waits up to 2 minutes for a late episode push, and refuses an episode that already has a youtube_id before any paid step.
- APPROVED: Secret redaction is back in handbook/kit.py: keys are stripped from reports, lessons and Telegram messages. It had been dropped by accident in the Dec 9 kit update. Keep it when syncing the kit between repos.

### 2026-12-22 — approved by the owner (voice credits check)
- APPROVED: Check ElevenLabs credits against the script before any paid step (the Dec 14 Workflow 03 proposal).
