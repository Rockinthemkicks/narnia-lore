# Current state — Beyond the Lamppost (Narnia lore)

Updated 2026-12-24. Agents update this after significant work.

- Channel: Beyond the Lamppost (@beyondthelamppostmedia), on a different Google account from the owner's main one.
- Narrator: ElevenLabs voice H538pP1BbhodCGiYVMKD. Storybook look.
- Episode 1: magicians-nephew-explained, uploaded private 2026-12-07 (https://youtu.be/kvWOZMpYhwU), $5.26.
- Episode 2: who-is-the-white-witch, uploaded private 2026-12-11 (https://youtu.be/kX3tYfPCwKQ).
- Episode 3: true-story-magicians-nephew, uploaded private 2026-12-17 (https://youtu.be/peOTSqUqO44), 9.1 min, $3.98, automatic QC passed. The finished pictures were not viewed by the agent (artifact download blocked in its session).
- Episode 4: where-the-lamp-post-came-from, uploaded private 2026-12-24 (https://youtu.be/Ar8JKWU01FI), 8.4 min, $3.48, QC passed. Key frame: the lone lamp-post in the snowy forest (opening scene 1, reused around 4:30 and near the end).
- Custom thumbnails fail on upload (403): the channel isn't phone-verified, and the owner's number has already verified two accounts this year. From episode 4, each video carries a "key frame" illustration (opening, middle, end) for her to pick in Studio (docs/NARNIA_LORE.md, decision 2026-12-18).
- Spend this month (Dec 2026): $17.49 of $30 by the budget gate (episode 4 included).
- Experiments: opening length (ep1 vs ep2) and title pattern (ep2 question vs ep3 statement) both have their two arms; no conclusions until 5+ videos have data. Length experiment (length_minutes) started: episode 4 is the 8-10 min arm; the next comparable explainer gets 12-13 min. channel/agent_state.json tracks them.
- Profile image, banner and bios made (TikTok and Instagram planned).
- Agent Handbook and team log added 2026-12-07.
- 2026-12-22: The produce workflow waits up to 2 minutes for a late episode push, and stops before spending if the episode already has a youtube_id.
- 2026-12-23: The produce workflow checks ElevenLabs credits before any paid step.
- 2026-12-24: The voice credits check couldn't read the ElevenLabs balance (HTTP 401: the key lacks the User read permission), so it only warned; the run itself was fine.
