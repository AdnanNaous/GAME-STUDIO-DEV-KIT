# Game reference catalog — links, not game assets

Start with [Reference-to-original](../REFERENCE-TO-ORIGINAL.md) and run `python reference_lookup.py stats` from repository root; see [catalog-summary.json](catalog-summary.json) for the verified 2026-12-24 snapshot. **192 Steam game entries plus three other-platform reference entries, 2,713 unique publisher still URLs across 14 categories.** This is a large searchable metadata library, not 2,713 individually inspected files or a claim of 1,000 references in every category. The selected 16 stills that were actually inspected are identified in [sample review](../REFERENCE-SAMPLE-REVIEW.md). No image bytes, clips, transcripts or audio are bundled or redistributed.

| Task | First route |
|---|---|
| Find title or suitable genre | `python reference_lookup.py find "Valheim" --limit 3` |
| Browse category | `python reference_lookup.py find "" --category survival-crafting --limit 5` |
| Get up to 3 still links for an exact game | `python reference_lookup.py shots 892970 --limit 3` |
| Actual game UI, menus, loading, inventory | `python reference_lookup.py surface loading` |
| Learn from professional creators/reviews | [Learning sources](../REFERENCE-LEARNING-SOURCES.md) |
| Search a specific creator technique | `python reference_lookup.py creator "modular materials" --limit 3` ([94-entry public history](../NEXT-LEVEL-GAME-ART.md)) |
| Recent Japanese/Chinese/Korean professional methods | [East Asian technology](../EAST-ASIAN-TECH-REFERENCES.md) |
| Compare your own game's actual output | [Reference-to-original](../REFERENCE-TO-ORIGINAL.md) |

The `catalog/` category shards contain one compact record per game (source URL and public Steam store metadata endpoint, title-level study tags/question, exact screenshot URL strings). Tags identify research intent, not verified content in every frame. Source snapshots can change/expire. Publisher images may depict cinematic/promo/photo-mode or older builds: open only the specific relevant stills and identify what is actually shown. `other-platforms.json` points to verified official gallery pages; these entries have no individual still URLs in this snapshot. Cross-platform sources may overlap with a Steam title.

The [learning-source index](../REFERENCE-LEARNING-SOURCES.md) has separate filtered actual UI archives (the public Interface In Game site reported over 16,000 entries at verification), official game galleries, 40 task-routed developer talks/articles/docs, review sources and original transfer exercises. Counts are not added to this catalog and may overlap. Do not mass-scrape or download other sites. Respect access and image rights; references are study material only, never runtime content. Do not use a publisher screenshot to certify your game's real-time visual quality or FPS.

A small worker receives the exact title/source and 2–3 relevant candidate links from the coordinator. It need not fetch the full catalog—open one shard, or ask for exact lookup results. The large installed v3.2 archive is not needed for this lookup; retrieve current main files only.
