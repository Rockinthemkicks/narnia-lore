# Team Log

Written by the agents; rebuilt after every report. Raw data: `team_log/reports.jsonl`, `team_log/learnings.jsonl`. Decisions: [`team_log/decisions.md`](team_log/decisions.md).

## Lessons (active)

- **#3** (2026-12-09, Manager → Publisher): In a connection check, '➖ keys missing' means not connected yet, not a failure. Only ❌ (wrong account or rejected key) should fail the run, and ❌ lines must come first in the report so the real problem is visible.
- **#4** (2026-12-09, Manager → Publisher): If Facebook says the session was invalidated (password or security change), the Page token must be re-created and re-saved. After any re-connect, re-run Workflow 06 and confirm ✅ before reporting done.
- **#5** (2026-12-09, Manager → Publisher): A '(#100) nonexisting field' error from Instagram means the check asked for a field the login or API type doesn't support. When it's fixed, state in the report whether the fix was the key or the code, so the cause isn't lost.
- **#6** (2026-12-09, Manager → Insights): A report that says 'nothing new' must say why (e.g. no new videos, no data returned) and name the next experiment. An empty report doesn't show the workflow worked.
- **#7** (2026-12-10, Producer → Producer): Production of who-is-the-white-witch ended 'failure'; read the failing step before re-running.
- **#8** (2026-12-10, Claude · Manager): The local free preview writes out/ paths into assets/provenance.json; reset it to an empty asset list before committing, or the storyboard check fails in Actions.
- **#9** (2026-12-10, Claude · Manager): ElevenLabs on a 10,000-credit plan covers about one 11-13 minute episode (~8,000 characters); check credits before dispatching a produce run.

## Recent problems

- 2026-12-11 14:24 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-10 12:56 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-10 12:43 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-09 12:54 **Publisher** (workflow 06): instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type); Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ yout
- 2026-12-09 10:38 **Publisher** (workflow 06): instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type); Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ yout
- 2026-12-09 10:31 **Publisher** (workflow 06): facebook: ❌ Facebook rejected the keys: Error validating access token: The session has been invalidated because the user changed their password or Facebook has changed the session for security reasons.; Run failed (exit 1). Last output: [report] finding: instagram: ➖ keys missing | [report] finding:

## Reports (newest first)

```
[Insights] Finished — 2026-12-14 06:59 · Workflow 07
• Did: read this week's Instagram/Facebook numbers (since 2026-12-07)
• Key findings: Instagram @beyondthelamppostmedia: 0 posts this week, 0 followers
• Next: the weekly manager review turns these into lessons for the next videos
• Blocked: Facebook insights failed: (#10) This endpoint requires the 'pages_read_user_content' permission or the 'Page Public Content Access' feature. Refer to https://developers.facebook.com/docs/apps/review/login-permissions#manage-pa
```

```
[Producer] Finished — 2026-12-11 16:12 · Workflow 03
• Did:
   – Production run for who-is-the-white-witch at speed 0.9
   – Uploaded as private
• Key findings: Spent $0.95 this run; video 11.5 min; QC passed
• Next: Owner reviews the private upload in YouTube Studio
• Blocked: nothing
• Links:
   – https://studio.youtube.com/video/kX3tYfPCwKQ/edit
   – https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48893173288
```

```
[Producer] NEEDS ATTENTION — 2026-12-11 14:24 · Workflow 03
• Did: Production run for who-is-the-white-witch at speed 0.9
• Blocked: The run ended with status 'failure'. See the run log for the failing step.
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48876374539
```

```
[Publisher] Finished — 2026-12-11 11:03 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ✅ @beyondthelamppostmedia
   – tiktok: ✅ "Beyond the Lamppost" (display name)
• Blocked: nothing
```

```
[Claude · Manager] Finished — 2026-12-10 13:03 · Workflow 02
• Did: Weekly scout; built episode 2 who-is-the-white-witch (question-title experiment), free checks and independent fact check passed, approvals recorded; produce run 48633298700 spent $1.73 on 28/39 narration clips
• Next: Re-run Produce an episode for who-is-the-white-witch once ElevenLabs credits are added
• Blocked: ElevenLabs quota exceeded (10,000 credits, 5 left): owner must add credits
```

```
[Producer] NEEDS ATTENTION — 2026-12-10 12:56 · Workflow 03
• Did: Production run for who-is-the-white-witch at speed 0.9
• Blocked: The run ended with status 'failure'. See the run log for the failing step.
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48633298700
```

```
[Producer] NEEDS ATTENTION — 2026-12-10 12:43 · Workflow 03
• Did: Production run for who-is-the-white-witch at speed 0.9
• Blocked: The run ended with status 'failure'. See the run log for the failing step.
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48631337694
```

```
[Manager] Finished — 2026-12-09 15:27 · Workflow weekly review
• Did:
   – Weekly review of the team log
   – New lesson: In a connection check, '➖ keys missing' means not connected yet, not a failure. Only ❌ (wrong account or rejected key) should fail the run, and ❌ lines must come first in the report so the real problem is visible.
   – New lesson: If Facebook says the session was invalidated (password or security change), the Page token must be re-created and re-saved. After any re-connect, re-run Workflow 06 and confirm ✅ before reporting done.
   – New lesson: A '(#100) nonexisting field' error from Instagram means the check asked for a field the login or API type doesn't support. When it's fixed, state in the report whether the fix was the key or the code, so the cause isn't lost.
   – New lesson: A report that says 'nothing new' must say why (e.g. no new videos, no data returned) and name the next experiment. An empty report doesn't show the workflow worked.
   – Retired lesson #1 (Misleading: the 'keys missing' lines were only the tail of the output; the actual failure was a rejected Facebook token. Replaced by clearer rules on ➖ vs ❌ and on token re-connects.)
   – Retired lesson #2 (Instagram now passes the check (✅ at 14:43 and 15:06 on 12-09). Replaced by a reusable rule about '(#100)' field errors.)
• Key findings:
   – This week's activity was almost all Publisher checks of social connections (Workflow 06), plus one empty Insights run and the Manager review. Publisher found and fixed two real problems: the Facebook token was invalidated after a password or security change, and Instagram rejected its keys with a '(#100) account_type' error. By 15:06 on 12-09 YouTube, Facebook and Instagram all showed ✅. TikTok keys are still missing, which blocks clip posting there. The weak spots: Insights reported 'nothing new' without saying why, and I saw no episode-planning, Producer or social-insights reports this week, so no content moved forward.
   – Publisher: Good: you caught the Facebook and Instagram key problems and re-ran the check until every connected account showed ✅. But the 'Run failed' text ends with the ➖ lines, which buried the actual ❌ (the raw lessons even blamed 'keys missing'). Put ❌ lines first, and don't treat ➖ not-connected as a failure.
   – Insights: The 12-07 report says only 'nothing new this time'. Workflow 01 expects concrete findings, so say why (no new data, no new videos, outlier search empty) and what the next experiment is.
   – Manager: Flag that I saw no report from Workflow 07 (social insights) or any episode planning or production this week. Confirm 07 runs next Sunday, and keep the review's 'needed attention' count tied to the actual reports.
   – Waiting for your OK (in decisions.md): Workflow 06 / code (social/check.py): exit non-zero only on ❌, never on ➖, and list ❌ lines first in the 'Run failed' summary. Add a dated Improvement note to the Workflow 06 doc. / Workflow 06 doc: add a troubleshooting note for the two errors seen this week (Facebook invalidated session; Instagram '(#100) account_type'), including what actually fixed each once known. / 00_INDEX.md: links for workflows 05-07 are missing the 'workflows/' prefix used by 01-04, so they may not resolve. Fix the paths. / Workflow 01 doc: add a step that a 'nothing new' run must state the reason in the report.
• Next:
   – Owner: decide whether to connect TikTok now. Until then Workflow 05 can't post there and every check shows ➖.
   – Confirm Workflow 07 (social insights) posts its first Sunday report and SOCIAL_INSIGHTS.md.
   – Plan and write the next episode (Workflow 02). No episode activity appeared in this week's reports.
   – Run Insights (Workflow 01) with a concrete finding and a named next experiment for the playbook.
   – Publisher: record in AGENT_HANDOFF.md what fixed the Facebook token and the Instagram account_type error.
• Blocked: nothing
```

```
[Manager] Finished — 2026-12-09 15:10 · Workflow weekly review
• Did: Weekly review of the team log
• Key findings:
   – 7 reports from Insights, Publisher; 3 needed attention.
   – 2 active lessons.
• Blocked: nothing
```

```
[Publisher] Finished — 2026-12-09 15:06 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ✅ @beyondthelamppostmedia
   – tiktok: ➖ keys missing
• Blocked: nothing
```

```
[Publisher] Finished — 2026-12-09 14:43 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ✅ @beyondthelamppostmedia
   – tiktok: ➖ keys missing
• Blocked: nothing
```

```
[Publisher] NEEDS ATTENTION — 2026-12-09 12:54 · Workflow 06
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – tiktok: ➖ keys missing
• Blocked:
   – instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type)
   – Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ youtube: Beyond the Lamppost (@beyondthelamppostmedia) | ✅ facebook: Page "Beyond the Lamppost" | ❌ instagram: Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | ➖ tiktok: keys missing
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48391311435
```

```
[Publisher] NEEDS ATTENTION — 2026-12-09 10:38 · Workflow 06
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – tiktok: ➖ keys missing
• Blocked:
   – instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type)
   – Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ youtube: Beyond the Lamppost (@beyondthelamppostmedia) | ✅ facebook: Page "Beyond the Lamppost" | ❌ instagram: Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | ➖ tiktok: keys missing
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48364068449
```

```
[Publisher] NEEDS ATTENTION — 2026-12-09 10:31 · Workflow 06
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – instagram: ➖ keys missing
   – tiktok: ➖ keys missing
• Blocked:
   – facebook: ❌ Facebook rejected the keys: Error validating access token: The session has been invalidated because the user changed their password or Facebook has changed the session for security reasons.
   – Run failed (exit 1). Last output: [report] finding: instagram: ➖ keys missing | [report] finding: tiktok: ➖ keys missing | ✅ youtube: Beyond the Lamppost (@beyondthelamppostmedia) | ❌ facebook: Facebook rejected the keys: Error validating access token: The session has been invalidated because the user changed their password or Facebook has changed the session for security reasons. | ➖ instagram: keys missing | ➖ tiktok: keys missing
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/48362732029
```

```
[Publisher] Finished — 2026-12-08 16:25 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ➖ keys missing
   – tiktok: ➖ keys missing
• Blocked: nothing
```

```
[Insights] Finished — 2026-12-07 19:54 · Workflow 01
• Did: Run finished — nothing new this time
• Blocked: nothing
```

