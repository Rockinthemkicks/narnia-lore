# Narnia lore channel — notes for Claude

Autonomous YouTube channel agent for long-form lore documentaries about **The Chronicles of Narnia**.
Built 2026-12-06 from the Unplayed History engine (`Rockinthemkicks/unplayedhistory`), as a separate repo
with its own YouTube login, budget, playbook, look and narrator. Channel: **Beyond the Lamppost**
(@beyondthelamppostmedia, `config/brand.json`).

Read next: `docs/AGENT.md` (the loop and hard limits), `docs/NARNIA_LORE.md` (how an episode is made),
`config/agent.json` (limits, scout, release calendar, content plan), `channel/playbook.md`, `channel/backlog.md`.

## Ground rules
- Never commit `.env`, API keys, tokens or generated media (`out/`, images, mp3/mp4).
- Tests run offline with placeholder media and never call paid APIs: `pip install -r requirements.txt -r requirements-dev.txt && pytest -q` (needs ffmpeg).
- Every paid call goes through `modules/costs.CostLedger`. In Actions the overall ledger is
  `channel/spend_ledger.jsonl`, committed after every paid run (never cached, so it can't expire).
- Never fabricate sources, claims or story events; missing evidence is flagged, never filled in.
- The books are the only canon. The 1979 animation, the BBC series, the Walden films (2005-2010) and the
  Netflix/Gerwig films (2027-) are separate continuities (`config/franchises/narnia.json`); an adaptation's
  change is named as a change, never presented as book canon.
- Copyright (everything is in copyright; see the franchise file's `publisher_policy`):
  no film/TV footage, stills, trailer frames, posters or soundtrack; no scans or imitations of Pauline Baynes's
  or any published illustrations or covers; quotes from the books are a few words for discussion, never
  read-aloud passages (the script check blocks 12+ words copied from a source excerpt — put book passages
  you rely on in the source's `excerpt`). Image prompts never name protected characters, places, actors,
  studios or the illustrator (franchise `protected_terms`); describe an original, unnamed figure instead.
- Religious themes: present Christian allegory and symbolism as interpretation, sourced (Lewis's own letters
  and essays, scholarship), respectfully — never mock, never preach.
- Film news (cast, plot, dates) only from official Netflix sources or reputable trade press, labelled as
  reported. Release dates in `config/agent.json` are a planning calendar; re-verify before stating them.
- Spoilers: anything from the new film's story (once out) gets a clear spoiler warning in the title or
  thumbnail and the first seconds. Book endings in a deep dive get the production's `spoiler_level`.
- Narration: the channel's own ElevenLabs voice (`config/brand.json` narrator_voice_id), not Unplayed
  History's "Todd". Never pick or create a voice that imitates a real, identifiable person (no Liam Neeson-
  style Aslan, no actor impressions).

## Autonomy (owner decision, 2026-12-06)
Same standing authorization as Unplayed History: the agent plans, writes, produces and uploads on its own as
long as it keeps learning (weekly `Channel insights` -> `channel/playbook.md`). Only within these limits, which
it never raises: $30/calendar month, $10/episode, $8/run (`config/agent.json`); every claim sourced and the claim
check passing; rights checks passing; no protected names in image prompts; AI disclosure set on upload. Until
the YouTube API project passes YouTube's audit, uploads are private and the owner makes them public.
Anything outside these limits needs the owner.

## Commands
- Engine: `python3 main.py --mode gaming-lore --production episodes/narnia/<slug>/production.json <command>`
  (the mode keeps its engine name; commands: status, check-research, outline, write, storyboard, estimate,
  preview, produce, package, approve <stage>). Add `--dry-run` for a free offline run.
- Free dry run of the whole pipeline: copy `tests/fixtures/gaming_synthetic/` and run with `--dry-run`.
- Weekly insights locally: `python3 -m modules.agent weekly` (needs the YT_* env vars).

## Layout
- `episodes/narnia/<slug>/`: this channel's episodes.
- `config/`: franchise, looks (per Narnian setting), storybook style (`style_narnia.txt`), brand, agent settings.
- `modules/gaming/`: the documentary engine (name kept from Unplayed History). `modules/agent/`: insights, scout,
  budget gate, thumbnail, upload.
- `reference/episodes/`: Unplayed History episodes kept as worked examples and test fixtures. Don't produce
  or upload them from this repo.

## Agent Handbook (read first)

Every agent (Claude, Claude Code, ChatGPT, Codex or any other) reads `handbook/AGENT_HANDBOOK.md` before any work,
then `handbook/CURRENT_STATE.md`, `handbook/TASK_BACKLOG.md`, `handbook/AGENT_HANDOFF.md` and the lessons in
`handbook/TEAM_LOG.md`. Before finishing:
- write an I'm finished report: `python3 -m handbook.kit report --agent "<your role>" --workflow <nn> --did "..." --next "..." --blocked "..."`
- add anything learned the hard way: `python3 -m handbook.kit learn --agent "<your role>" "<lesson>"`
- update CURRENT_STATE.md and AGENT_HANDOFF.md; claim tasks in TASK_BACKLOG.md before starting them.
Only APPROVED lines in `handbook/team_log/decisions.md` are rules; put conflicts in `handbook/OPEN_QUESTIONS.md`.
