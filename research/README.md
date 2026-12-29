# Studio Research Lab — use the right technical route

This is a reusable, engine-aware reference and verification layer for real games, not a new engine, an asset dump, or a claim of production quality. Start with the existing game's exact renderer, platform, art style, playable checkpoint and user feedback. Do not replace what works.

The most common failures are not isolated: weak character models, input/animation/physics that disagree, generic UI, and severe camera-turn/streaming hitches. Treat the last as a **mandatory architecture gate**, not a final optimization after content is complete.

| Problem | First route | Visual reference | Deliverable |
|---|---|---|---|
| Poor character geometry, hair, clothing | [Character craft](CHARACTER-CRAFT.md) | [Topology and hair](visuals/character-craft.svg) | authored sculpt, game mesh, LODs, stress poses, measured cost |
| Robotic bodies, hands, running, jump/landing | [Embodied motion](EMBODIED-MOTION.md) | [Motion layers](visuals/embodied-motion.svg) | contact/constraint measurements, actual control and gait tests |
| Fake vegetation, outdoor geography, weather | [Living environment](LIVING-ENVIRONMENT.md) | [Wind and contact](visuals/wind.svg) | rooted, coherent foliage and terrain, measured performance |
| Web-like HUD, unclear menus, map layout | [Native game UI](NATIVE-GAME-UI.md) | [HUD anatomy](visuals/game-ui.svg) | actual UI input and responsive screenshot QA |
| Camera hitch, late loading, inactive offscreen NPCs | [Streaming and persistent world](STREAMING-WORLD.md) | [Residency and visibility](visuals/streaming-world.svg) | profiled frame/memory budget and lifecycle invariants |

[Source and asset catalog](sources.json) includes directly linked technical documentation, public online books, attribution-aware licensed learning assets, and the reviewed AI Game Dev Course. The [fixture collection](fixtures/README.md) contains original small educational OBJ assets for topology/hair/grass/platform tests and deterministic reference code. They are diagnostic fixtures, **not finished game art**, realistic meshes, native engine integration, or substitute for a playable game.

## Mandatory execution order

1. Inspect the target and preserve the existing playable checkpoint. Lock engine/renderer and hardware limits. Apply [hardware safety](../RESOURCE-MANAGEMENT.md).
2. Profile one actual route: starting state, 180/360° turns, sprint, crossings, interior transition, two repeated loops. Separate GPU, CPU, I/O, allocation, shader, and UI costs. Set explicit p95/p99 frame and memory budgets. Do not force costly effects or add content before fixing a repeatable stutter.
3. Choose exactly one worker route. Producer assigns an input/expected output, named constraints, permitted files, dependency budget and real acceptance evidence using [small agent protocol](../SMALL-AGENT-PROTOCOL.md). Worker reads only the relevant guide, linked source and fixture.
4. Implement, compare same camera/route/time, verify integration and failure cases. Distinguish analytic/synthetic tests from native executable evidence. Give coordinator actual asset IDs, source, license, counts and measured cost. No unsolicited downloads, installs, assets from private projects, copied third-party images/books, needless new engines or other destructive changes.
5. Provide runnable checkpoint with evidence and pending limitations. Never claim the world simulation or render budget is fixed from an isolated mock.

## Learning resources, not bundled third-party works

The catalog deliberately links full official books and assets rather than dumping PDFs, photos or huge model packs. Per-asset attribution and rights must be checked at download; free access does not automatically mean free redistribution. All bundled visual diagrams and geometry fixtures are original educational references produced for this kit. See the existing repository license scope.

Small agents can run `python research/lookup.py streaming impostor --limit 3` or choose character, motion, environment, ui, streaming. The lookup is offline and returns the actual route plus a bounded source list; it does not download or install anything.

[Validation record](VALIDATION.md): actual isolated math/world tests, Blender geometry imports and rendered reference images; game-specific native acceptance still required.
