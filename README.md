# Beyond the Lamppost — autonomous Narnia lore YouTube agent

An AI agent that runs a long-form YouTube channel about the lore of **The Chronicles of Narnia**, and gets better
from its own results. Built on the Unplayed History documentary engine, as its own channel with its own
login, budget, storybook look and narrator.

**How it works:** every week it reads the channel's analytics (where viewers leave, what gets clicked),
scouts what's taking off in the niche, picks a topic, researches it with real sources (the books by chapter,
Lewis's letters, official film news), writes a fact-checked script, makes original storybook illustrations,
narration and music, renders the video and uploads it to YouTube as private for you to publish. It changes one
thing per video and keeps the lessons in `channel/playbook.md`.

Timing: Greta Gerwig's *Narnia: The Magician's Nephew* opens in theaters Feb 12, 2027 and on Netflix Apr 2,
2027 (per Netflix; re-verified before any video states it). `channel/backlog.md` front-loads "before the movie"
explainers.

## Start here
- `docs/AGENT.md`: the weekly loop, the hard limits, and the one-time setup (channel, voice, keys, YouTube login).
- `docs/NARNIA_LORE.md`: how an episode is built.
- `CLAUDE.md`: rules the agent follows (copyright, canon vs adaptations, sources, spending).
- `config/agent.json`: spending limits ($30/month, $10/episode, $8/run), scout searches, release calendar.

## Workflows (GitHub Actions)
- **Channel insights** (Mondays, free, read-only): analytics → `channel/playbook.md`.
- **Produce an episode** (paid, within limits): builds, packages and uploads one episode as private.
- **tests**: offline test suite on every push.

## Run locally
```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -q                      # needs ffmpeg; no paid calls
python3 main.py --mode gaming-lore --production episodes/narnia/<slug>/production.json status
```

`reference/episodes/` holds Unplayed History episodes used as worked examples and test fixtures.
The original historical (vertical shorts) mode still works: `python3 main.py --help`.
