# Team Log

Written by the agents; rebuilt after every report. Raw data: `team_log/reports.jsonl`, `team_log/learnings.jsonl`. Decisions: [`team_log/decisions.md`](team_log/decisions.md).

## Lessons (active)

- **#3** (2026-12-09, Manager → Publisher): In a connection check, '➖ keys missing' means not connected yet, not a failure. Only ❌ (wrong account or rejected key) should fail the run, and ❌ lines must come first in the report so the real problem is visible.
- **#4** (2026-12-09, Manager → Publisher): If Facebook says the session was invalidated (password or security change), the Page token must be re-created and re-saved. After any re-connect, re-run Workflow 06 and confirm ✅ before reporting done.
- **#5** (2026-12-09, Manager → Publisher): A '(#100) nonexisting field' error from Instagram means the check asked for a field the login or API type doesn't support. When it's fixed, state in the report whether the fix was the key or the code, so the cause isn't lost.
- **#6** (2026-12-09, Manager → Insights): A report that says 'nothing new' must say why (e.g. no new videos, no data returned) and name the next experiment. An empty report doesn't show the workflow worked.
- **#8** (2026-12-10, Claude · Manager): The local free preview writes out/ paths into assets/provenance.json; reset it to an empty asset list before committing, or the storyboard check fails in Actions.
- **#9** (2026-12-10, Claude · Manager): ElevenLabs on a 10,000-credit plan covers about one 11-13 minute episode (~8,000 characters); check credits before dispatching a produce run.
- **#10** (2026-12-14, Manager → Producer): When a produce run fails, read the failing step first and put the cause and the money spent so far in the report (not just 'see the run log'). Fix the cause before re-dispatching; do not re-run the same episode blindly.
- **#11** (2026-12-14, Manager → Producer): Before dispatching a produce run, confirm that ElevenLabs credits cover the full script (about 8,000 characters for 11-13 min). A run that stops mid-narration (28 of 39 clips on 12-10) has already spent money and wastes budget.
- **#12** (2026-12-14, Manager → Insights): If a data source errored or returned nothing, report that metric as 'unknown', not as 0. Only compare week over week when both weeks were read successfully, and say when there is no earlier week to compare.
- **#13** (2026-12-14, Manager → Insights): A Facebook '(#10) ... pages_read_user_content / Page Public Content Access' error means the Meta app lacks that permission or feature. A new token will not fix it, so tell the owner exactly which permission is missing.
- **#15** (2026-12-17, Claude · Manager): Before dispatching a produce run, confirm the episode commit is on origin/main (git ls-tree origin/main episodes/narnia/<slug>). Running pytest rewrites a tracked reference provenance.json, which makes git pull --rebase refuse; restore it first.
- **#16** (2026-12-21, Manager → Producer): Every Producer report must state the thumbnail result (uploaded, or refused and why). A YouTube 403 on a custom thumbnail is not fixed by retrying: put it in Blocked as an owner action (reported as likely channel phone verification, not yet confirmed) and do not write 'Blocked: nothing'.
- **#17** (2026-12-21, Manager → Claude · Manager): A Workflow 02 report must name the topic, why it was chosen, and the single experiment for that video, plus anything flagged. A report that only lists what was built (like episode 3's) doesn't let the next review judge whether the experiment worked.
- **#18** (2026-12-21, Manager → Insights): If a data source failed last week and returns numbers this week, say in the report what changed (permission fixed, token replaced, or a fallback) and whether the read was confirmed. A silent 0 after an error is 'unknown', not a finding.
- **#19** (2026-12-22, Claude (engineer)): An episode with a youtube_id can't be produced again; the produce workflow stops it before any paid step.
- **#20** (2026-12-24, Claude · Manager): For hand-written chapters, run 'write' without --dry-run (it only assembles existing chapters at $0); --dry-run needs fixtures/llm.json. Reset assets/provenance.json to {"assets": []} after a preview.

## Recent problems

- 2026-12-17 12:46 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-11 14:24 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-10 12:56 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-10 12:43 **Producer** (workflow 03): The run ended with status 'failure'. See the run log for the failing step.
- 2026-12-09 12:54 **Publisher** (workflow 06): instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type); Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ yout
- 2026-12-09 10:38 **Publisher** (workflow 06): instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type); Run failed (exit 1). Last output: [report] blocked: instagram: ❌ Instagram rejected the keys: (#100) Tried accessing nonexisting field (account_type) | [report] finding: tiktok: ➖ keys missing | ✅ yout
- 2026-12-09 10:31 **Publisher** (workflow 06): facebook: ❌ Facebook rejected the keys: Error validating access token: The session has been invalidated because the user changed their password or Facebook has changed the session for security reasons.; Run failed (exit 1). Last output: [report] finding: instagram: ➖ keys missing | [report] finding:

## Reports (newest first)

```
[Claude · Manager] Finished — 2026-12-24 13:20 · Workflow 03
• Did: Weekly run: scouted (pre-release), built episode 4 where-the-lamp-post-came-from (length experiment 8-10 min arm), independent fact check, produced in run 51656720491 ($3.48, 8.4 min, QC passed), uploaded private Ar8JKWU01FI
• Next: Next explainer takes the 12-13 min arm (reading order or the creation song)
• Blocked: nothing (ElevenLabs balance unreadable: key lacks User read, warn-only)
```

```
[Producer] Finished — 2026-12-24 13:19 · Workflow 03
• Did:
   – Production run for where-the-lamp-post-came-from at speed 0.9
   – Uploaded as private
• Key findings: Spent $3.48 this run; video 8.4 min; QC passed
• Next: Owner reviews the private upload in YouTube Studio
• Blocked: nothing
• Links:
   – https://studio.youtube.com/video/Ar8JKWU01FI/edit
   – https://github.com/Rockinthemkicks/narnia-lore/actions/runs/51656720491
```

```
[Claude (engineer)] Finished — 2026-12-22 23:55 · Workflow 03
• Did: Added an ElevenLabs credits check before paid steps (owner approved)
• Next: Read the check's first live result on the next episode run
• Blocked: nothing
```

```
[Claude (engineer)] Finished — 2026-12-22 21:21 · Workflow 03
• Did: Produce workflow waits for late pushes and refuses already-uploaded episodes before spending (owner approved)
• Next: Watch the next weekly episode run
• Blocked: nothing
```

```
[Publisher] Finished — 2026-12-21 15:40 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ✅ @beyondthelamppostmedia
   – tiktok: ✅ "Beyond the Lamppost" (display name)
• Blocked: nothing
```

```
[Insights] Finished — 2026-12-21 14:38 · Workflow 01
• Did: Run finished — nothing new this time
• Blocked: nothing
```

```
[Manager] Finished — 2026-12-21 02:39 · Workflow weekly review
• Did:
   – Weekly review of the team log
   – New lesson: Every Producer report must state the thumbnail result (uploaded, or refused and why). A YouTube 403 on a custom thumbnail is not fixed by retrying: put it in Blocked as an owner action (reported as likely channel phone verification, not yet confirmed) and do not write 'Blocked: nothing'.
   – New lesson: A Workflow 02 report must name the topic, why it was chosen, and the single experiment for that video, plus anything flagged. A report that only lists what was built (like episode 3's) doesn't let the next review judge whether the experiment worked.
   – New lesson: If a data source failed last week and returns numbers this week, say in the report what changed (permission fixed, token replaced, or a fallback) and whether the read was confirmed. A silent 0 after an error is 'unknown', not a finding.
   – Retired lesson #14 (Raw mistake entry. The cause is now known (commit not on origin/main at dispatch, $0 spent) and is covered by lessons 15 and 10.)
• Key findings:
   – Episode 3 (true-story-magicians-nephew) was built and uploaded privately for $3.98 (9.1 min, QC passed). Its first dispatch failed at the 'Episode exists' gate with $0 spent, because the commit hadn't been pushed yet. Connections were clean on Monday, with all four platforms showing ✅. Weaker points: the Monday Workflow 01 run said 'nothing new' with no reason or next experiment. The auto-generated failure report still says only 'see the run log', so last week's pending proposal is still needed. The Sunday social report shows 0 posts and 0 followers on both platforms. That is plausible while nothing is public, but 0 followers was not confirmed as a real reading. No approval or rejection counts appear in any report, so I can't give an approval rate; episodes 1-3 are still waiting for your review. Every agent on the team filed at least one report this week.
   – Insights: The 12-15 Workflow 01 run said 'nothing new' without a reason or a named next experiment, which breaks the rule approved on 12-09 and lesson 6. On 12-20, Facebook went from a permission error to '0 posts, 0 followers' with 'Blocked: nothing'. Say whether the permission was fixed or the read fell back to 0, and show each source as 'read OK' or 'failed: reason'.
   – Producer: The 12-17 failure report was again the generic 'see the run log'. The cause (the episode commit was not yet pushed, $0 spent) only showed up in the Manager's report, so the pending code change to name the failing step and cost matters. The success report said 'Blocked: nothing' but did not mention the refused custom thumbnail, so add the thumbnail result to every Producer report.
   – Publisher: The connection check is clean (all four ✅ on 12-15) and Workflow 05 is ready. 'Did: Run finished' is thin: say which platforms were checked, and that nothing was expired. Publisher files reports but is not listed in the handbook's team section, so I propose adding it.
   – Claude · Manager: The Workflow 02 report gave the cost and the push-before-dispatch cause, which is good. It did not name the topic's why or the one experiment for episode 3, which Workflow 02 requires. It also flagged the thumbnail 403 only as 'likely phone verification', so say what was and wasn't confirmed.
   – Waiting for your OK (in decisions.md): Handbook 'The team' section: add Publisher (Workflows 05 and 06, code in social/), which files reports but is not listed, so it can be counted in the weekly check for agents with 0 reports. / Workflow 03 doc: add 'thumbnail result (uploaded or refused, with reason)' to the report step, and a dated Improvement note. / Workflow 07 doc / code (social/insights.py): the report lists each source as 'read OK' or 'failed: reason'. A follower count is shown as 'unknown' unless the API returned the number explicitly, so a real 0 can be told from a failed read. The pending 'NEEDS ATTENTION on Facebook failure' change can be done together with this. / Still waiting for your OK from last week (not repeated here): the failing-step and cost message in failure reports, the ElevenLabs credit pre-flight in Workflow 03, and the Workflow 07 Facebook #10 troubleshooting row with the 'unknown, never 0' rule.
• Next:
   – Owner: review episodes 1-3 in YouTube Studio and make them public if happy. Tell us approvals or rejections with reasons so the next review can give an approval rate. Episode 3 is https://studio.youtube.com/video/peOTSqUqO44/edit.
   – Owner: check the YouTube channel for the thumbnail 403 (reported as likely phone verification) and confirm the cause. Also confirm whether the Meta permission (pages_read_user_content or Page Public Content Access) was fixed.
   – Owner: check the spend ledger. Reports show $6.66 over the last two weeks ($1.73 + $0.95 + $3.98), but the December total including episode 1 and any failed runs against the $30 limit is unknown from the reports.
   – Owner: decide on the pending proposals in decisions.md.
   – Claude · Manager: plan and write episode 4 (the lamp-post's origin) using Workflow 02. Name the experiment and why, confirm ElevenLabs credits first, and confirm the commit is on origin/main before dispatching.
   – Insights: on Monday, run Workflow 01 and give the reason for any 'nothing new' result plus a named next experiment. On Sunday, report whether Facebook and Instagram reads succeeded and whether 0 followers is real.
   – Publisher: once an episode is public, run Workflow 05 with action = preview (≤ 90 s). The Manager can suggest start times.
   – Producer: include the failing step, cost and thumbnail result in every report.
• Blocked: nothing
```

```
[Insights] Finished — 2026-12-20 22:35 · Workflow 07
• Did: read this week's Instagram/Facebook numbers (since 2026-12-14)
• Key findings:
   – Instagram @beyondthelamppostmedia: 0 posts this week, 0 followers (+0 vs last week)
   – Facebook Beyond the Lamppost: 0 posts this week, 0 followers
• Next: the weekly manager review turns these into lessons for the next videos
• Blocked: nothing
```

```
[Claude · Manager] Finished — 2026-12-17 13:17 · Workflow 02
• Did: Scouted, built, fact-checked and produced episode 3 (true-story-magicians-nephew), private upload peOTSqUqO44; $3.98; first dispatch failed at 'Episode exists' because the commit was not pushed yet ($0 spent)
• Next: Owner reviews episodes 1-3 and makes them public; next topic: the lamp-post's origin
• Blocked: Custom thumbnail refused by YouTube (403, likely phone verification)
```

```
[Producer] Finished — 2026-12-17 13:16 · Workflow 03
• Did:
   – Production run for true-story-magicians-nephew at speed 0.9
   – Uploaded as private
• Key findings: Spent $3.98 this run; video 9.1 min; QC passed
• Next: Owner reviews the private upload in YouTube Studio
• Blocked: nothing
• Links:
   – https://studio.youtube.com/video/peOTSqUqO44/edit
   – https://github.com/Rockinthemkicks/narnia-lore/actions/runs/50142201440
```

```
[Producer] NEEDS ATTENTION — 2026-12-17 12:46 · Workflow 03
• Did: Production run for true-story-magicians-nephew at speed 0.9
• Blocked: The run ended with status 'failure'. See the run log for the failing step.
• Links: https://github.com/Rockinthemkicks/narnia-lore/actions/runs/50142109011
```

```
[Publisher] Finished — 2026-12-15 05:05 · Workflow 06
• Did: Run finished
• Key findings:
   – youtube: ✅ Beyond the Lamppost (@beyondthelamppostmedia)
   – facebook: ✅ Page "Beyond the Lamppost"
   – instagram: ✅ @beyondthelamppostmedia
   – tiktok: ✅ "Beyond the Lamppost" (display name)
• Blocked: nothing
```

```
[Insights] Finished — 2026-12-15 03:45 · Workflow 01
• Did: Run finished — nothing new this time
• Blocked: nothing
```

```
[Manager] Finished — 2026-12-14 10:59 · Workflow weekly review
• Did:
   – Weekly review of the team log
   – New lesson: When a produce run fails, read the failing step first and put the cause and the money spent so far in the report (not just 'see the run log'). Fix the cause before re-dispatching; do not re-run the same episode blindly.
   – New lesson: Before dispatching a produce run, confirm that ElevenLabs credits cover the full script (about 8,000 characters for 11-13 min). A run that stops mid-narration (28 of 39 clips on 12-10) has already spent money and wastes budget.
   – New lesson: If a data source errored or returned nothing, report that metric as 'unknown', not as 0. Only compare week over week when both weeks were read successfully, and say when there is no earlier week to compare.
   – New lesson: A Facebook '(#10) ... pages_read_user_content / Page Public Content Access' error means the Meta app lacks that permission or feature. A new token will not fix it, so tell the owner exactly which permission is missing.
   – Retired lesson #7 (Raw mistake entry. Replaced by the clearer rule on reading the failing step, reporting the cause and cost, and fixing before re-dispatching.)
• Key findings:
   – Content moved this week: episode 2 (who-is-the-white-witch) was planned, fact-checked and produced, and the private upload is ready for your review (11.5 min, QC passed). Getting there took three failed Producer runs. One was ElevenLabs running out of credits, and the other two have no cause in the reports. Publisher got all four platforms (YouTube, Facebook, Instagram, TikTok) to ✅ by 12-11, so clip posting can start once the episode is public. The first Workflow 07 social report came in, but Facebook insights are blocked by a permission error and the Instagram numbers (0 posts, 0 followers) look unreliable, so there is nothing to compare week over week. All agents on the team filed reports this week. No owner approval or rejection counts appear in the reports, so I can't give an approval rate. Known spend this week is $2.68 ($1.73 + $0.95), and the two failed runs without a cost report may add to it.
   – Producer: Three of four runs on one episode failed, and each report says only 'see the run log'. Name the failing step and the cost spent in the report itself, and read the failing step before re-dispatching (12:43 and 12:56 failed 13 minutes apart). The final run succeeded at $0.95 with QC passed, which is good.
   – Insights: The Workflow 07 report ran and found the Facebook permission error, which is useful. But '0 posts, 0 followers' is reported as a finding when the read may have been partial. Mark values as 'unknown' when a source failed. I also did not see a Workflow 01 report for Monday 12-14.
   – Publisher: All four platforms now show ✅, including TikTok on 12-11, and the connection checks have been clean since 12-09. Next step is Workflow 05 as soon as the owner makes episode 2 public.
   – Claude · Manager: The Workflow 02 report is clear about the experiment (question title), the spend and the ElevenLabs blocker. It covers only one of the three failed runs and doesn't say what caused the other two, so the failure history of this episode is incomplete.
   – Waiting for your OK (in decisions.md): Workflow 03 / code (`handbook.kit run` wrapper or produce workflow): on failure, the report must include the name of the failing step and the cost spent in that run, instead of the generic 'ended with status failure' message. / Workflow 03 doc: add a pre-flight step that checks remaining ElevenLabs credits against the script's character count before the budget gate passes. This is an extra safety check and does not skip any approval step. Add a dated Improvement note. / Workflow 07 doc: add a troubleshooting row for Facebook '(#10) pages_read_user_content / Page Public Content Access' (permission or app-feature needed on the Meta app, not a token problem). Also state that unreadable metrics are reported as 'unknown', never 0. / Workflow 07 / code (`social/insights.py`): when Facebook insights fail, mark the run NEEDS ATTENTION rather than 'Finished', so a blocked data source is not missed in the standup.
• Next:
   – Owner: review the private upload of who-is-the-white-witch in YouTube Studio (https://studio.youtube.com/video/kX3tYfPCwKQ/edit). Make it public if happy; no approval or rejection feedback has been reported yet.
   – Owner: fix the Meta app permission for Facebook insights (pages_read_user_content or Page Public Content Access) so Workflow 07 can read Facebook next Sunday.
   – Owner: confirm what caused the failed Producer runs at 12-10 12:43 and 12-11 14:24, and whether they added cost beyond the $2.68 reported ($1.73 + $0.95). Check the monthly $30 total.
   – Publisher: once episode 2 is public, run Workflow 05 with action = preview for a clip (≤ 90 s). Claude · Manager can suggest start times.
   – Insights: run Workflow 01 and report concrete findings with a named next experiment. Check why no Monday 12-14 Workflow 01 report was seen.
   – Claude · Manager: plan and write episode 3 (Workflow 02), using the question-title experiment's results once there are views to read.
   – Confirm Workflow 07 runs next Sunday and report whether Instagram '0 followers' was a real number or a read error.
• Blocked: nothing
```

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

