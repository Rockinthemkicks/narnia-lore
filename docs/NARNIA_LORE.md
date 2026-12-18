# Making a Narnia lore episode

The engine is the Unplayed History documentary pipeline (`--mode gaming-lore`, name kept). Everything an episode
needs lives in `episodes/narnia/<slug>/`. A finished worked example from the other channel is in
`reference/episodes/gaming/every-3d-protagonist/` (research.json, outline.json, script.json, storyboard.json,
production.json): copy its structure, not its content.

```
python3 main.py --mode gaming-lore --production episodes/narnia/<slug>/production.json <command> [--dry-run] [--estimate-only]
```

## production.json

```jsonc
{
  "mode": "gaming-lore",
  "title": "The Magician's Nephew Explained: How Narnia Began",
  "franchise": "narnia",
  "games": ["nephew", "lww"],                 // works from config/franchises/narnia.json
  "continuity": "books",                      // or a list, e.g. ["books", "netflix"] for a comparison
  "documentary_format": "explainer | deep dive | roundup | book vs film",
  "target_minutes": [12, 16],
  "spoiler_level": "light",                   // none | light | full
  "chapter_looks": {"ch01": "new_creation", "ch02": "charn", "ch03": "wood_between_worlds"},
  "score": true,
  "thumbnail": {"bg": "<visual id>", "lines": ["HOW NARNIA", "BEGAN"], "tag": "BEFORE THE MOVIE"}
}
```

## Sources (research.json)

| Source type | For Narnia | Rules |
|---|---|---|
| `primary_game` | the seven books | `locator`: book title + chapter number (e.g. "The Magician's Nephew, ch. 9"). Put any wording you lean on in `excerpt` (short) so copying is caught. |
| `official` | C.S. Lewis Company, HarperCollins, Netflix/Tudum, studio press releases | URL required |
| `secondary` | Lewis's published letters and essays, biographies, scholarship, reputable press (Variety, The Hollywood Reporter, Deadline, BBC) | URL or full citation |
| `community` | fan wikis, Reddit | never enough alone; fan wikis repeating each other count once |

Claim statuses: `confirmed_canon` (the books say it), `interpretation` (symbolism, allegory, character reading —
hedge it and source it), `fan_theory`, `speculation`, `real_world_fact` (publication dates, Lewis's life, film
production news; needs a non-community source).

## Looks (config/looks.json)

`new_creation` (creation, endings, Aslan's country), `wood_between_worlds`, `charn`, `winter` (the hundred-year
winter), `golden_age` (kings and queens, festivals, the sea), `southern_desert` (the southern empire),
`underland`, `neutral`. Each brings a matching original score bed (`wonder`, `frost`, and the shared beds).

## Visual rules

- The storybook style (`config/style_narnia.txt`) is added to every image prompt. Don't fight it in prompts.
- Never name protected characters or places in a prompt: "a great golden lion with a kind, solemn face",
  "a tall, pale queen in white furs", "a faun with an umbrella and a red scarf", "a ruined red-lit city of a
  dead world". Original designs only — not the 2005 film's look, not Pauline Baynes's drawings, nothing from
  the Netflix film's marketing.
- Maps and timelines are drawn locally (motion graphics), not generated.
- Thumbnails: one bold figure or place + 2-3 words; the tag carries the hook ("BEFORE THE MOVIE",
  "BOOK VS FILM", "SPOILERS").
- Until the channel is phone-verified, YouTube refuses custom thumbnails, and the owner can only pick one of
  YouTube's own stills from the video (owner decision 2026-12-18). So every episode gets a "key frame": one strong,
  uncluttered, full-frame illustration (one bold figure or place, clear silhouette, high contrast, no on-image
  text) as a script visual in the opening chapter, shown for at least 5 s. Reuse it (kind "reuse", free) about
  halfway and near the end so more of YouTube's sampled frames land on it. Set production.json "thumbnail.bg" to
  that same visual's id instead of a separate "thumbnail_bg", so the custom thumbnail still uploads once
  verification works. Don't ask the owner to add thumbnails by hand; in the report, say which scene holds the key
  frame so she can choose it in Studio.

## Format notes

- Story-led opening of 30-40 s (no channel intro), then chapters of 2-4 minutes.
- 8-16 minutes for explainers; roundups ("every king and queen of Narnia") can run longer.
- Name the reading-order question once where relevant (publication vs chronological order) instead of
  taking sides as fact.
