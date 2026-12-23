# Workflow 03: Produce and upload

**Goal:** A QC-passed private upload inside the budget.

**Who:** Producer (`produce-episode.yml`).

**Schedule:** Run workflow with the episode folder.

## Steps
1. Budget gate.
2. Produce, package, thumbnail.
3. Rights check, private upload with AI disclosure.
4. Report: cost, length, QC, Studio link.

## Inputs and outputs
In: production.json. Out: video, ledger, report.

## How we know it worked
QC passed, within limits, report has cost and link.

## Improvement notes
- 2026-12-07: Workflow doc created with the Agent Handbook.
- 2026-12-22: Waits for a late episode push; refuses an already-uploaded episode before any paid step. (owner approved 2026-12-22)
- 2026-12-23: Pre-flight ElevenLabs credits check added before the paid steps. (owner approved 2026-12-22)
