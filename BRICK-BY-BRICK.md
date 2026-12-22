# BRICK-BY-BRICK GAME DEVELOPMENT

Build the player's experience one **complete, small, connected production unit** at a time. A brick is not just a map chunk or a pile of assets. It has a playable goal, mechanics, art, audio, navigation, feedback, rewards or consequences, and a clear beginning/end appropriate to the game. The user's concept and approved engine determine its shape; this workflow is not a fixed genre, setting or visual template.

## 1. Translate the user's idea into their game
Capture the user's actual description, emotional intent, references (as inspiration, not copies), target audience, genre, controls, perspective, engine, platform/hardware, art identity, required systems, desired session length and current progress. Convert it into a short project-specific design contract, canonical story/character/world facts, and testable player goals. Distinguish confirmed requirements, reasonable reversible assumptions, and unresolved consequential choices. Preserve the current engine, source and saves; new project vs continuation must be explicit. Do not force an open world, RPG systems, cinematic style, or high-end hardware into a project that doesn't want them.

## 2. Build a foundation and choose one coherent brick
First stabilize launch, input, camera, core interaction/combat, state/save, UI navigation, build and performance baseline as applicable. Then choose the next smallest complete experience that proves the user's vision. Design connections to existing content: access conditions, transition, saved state, progression cost/reward, world continuity, and extensible systems. Reuse compatible reviewed skills and suitable assets; implement actual distinctive content instead of generic templates. The brick should feel intentionally populated and enjoyable, not empty or stuffed with irrelevant features. Use production QA and visual evidence gate before calling it done.

| Game type | Example brick (not a mandatory recipe) |
|---|---|
| Open-world, ARPG, survival RPG | One densely authored route/zone with landmarks, encounters, resources, secrets, quest, save and return/exit; meaningful traversal and future zone links. |
| Soulslike, horror | One coherent encounter/level loop, readable threats or tension, exploration, risk/reward, checkpoint and narrative payoff. |
| Shooter / action | One full encounter or mission with objectives, reactive enemies, satisfying feedback, route choice, checkpoint/end, performance and accessible controls. |
| Platformer / metroidvania | One complete level with movement challenge, teaching/test/payoff, optional secret, enemy/hazard, checkpoint and exit. |
| Puzzle / escape room | One complete puzzle chain with readable clues, recovery, progression and satisfying resolution; no softlocks. |
| Farming / cozy / management | One meaningful game-day or production loop, resources, decisions, visible change, character interactions, save and next objective. |
| Roguelike / deckbuilder | One run segment or floor with choices, readable enemies/cards, risk/reward, procedural rules, progression, end state and replay. |
| Narrative / visual novel | One authored scene/chapter with coherent choices, consequences, dialogue, narrative payoff, branching continuity and save. |
| Online / multiplayer | One validated bounded match/session with matchmaking or local lobby if applicable, action, fairness, disconnect recovery, result and progression contracts. |
| Bespoke / other | Derive a unit from the user's core loop; it may be a level, match, screen flow, story chapter, encounter, area, time slice, or feature integrated into an existing playable experience. |

## 3. Brick card (one per active production unit)
- ID, current release, branch/commit and user goal; connection to project story/vibe.
- Scope, out of scope, location or loop, entry/exit conditions, player purpose and intended emotion.
- Core actions, interesting decisions, authored content/variation, NPC/enemies/events where relevant, narrative/lore, resource or reward consequences.
- Art direction, audio palette, camera, coherent UI, accessibility and actual asset/skill selection. Keep engine lock intact.
- Dependencies and shared contracts; save/schema compatibility, transition/failure/retry, performance budgets, future expansion hooks.
- Completion checks: launch, natural input, core loop, failure/retry, save/reload, exit/integration, actual screenshots/motion, target performance; genre-appropriate tests only.
- Results: actual changed files, applied skill paths, evidence, known defects, next brick.

## 4. Finish, connect, then expand
The current brick isn't complete because geometry exists, code compiles, documentation is lengthy, or asset counts are high. Verify a complete playable loop and integration; resolve blocking bugs, preserve identity, and ship an incremental build only when authorized. If the active brick is incomplete, prioritize it before new scope. Do not remove previous content, reset the project, change genres, alter approved core systems or overwrite saves when adding new bricks. Include a meaningful provisional ending/checkpoint after each playable release so a player can stop and continue later. Future updates may deepen existing bricks with new events, NPCs, secrets, difficulty, side quests, interactions and optional content when compatible with canon and saves. They may also connect new bricks; avoid huge empty maps, arbitrary time gates, repetition or forced filler.

## 5. Versioned future roadmap
Keep a project-local ordered ledger: completed/verified, active, planned, later ideas, blocked and retired. Each brick records dependencies, connection points, canon facts, completion evidence and estimated effort based on actual scope, not promises. V1 is a playable meaningful baseline; V1.1/V1.2 improve and extend it; V2 adds substantial integrated content; version by actual changes, not by arbitrary count. A user may pause, test, pivot or continue. Preserve recoverable builds and document changes. When compacting context or switching AI, hand off active brick, current engine/version, actual branch/build, canonical design and story, tested evidence, next brick and unresolved decisions. Keep core routing short; consult detailed guides only for the task.

## 6. Use the v3.0 ledger

- Copy `verification/brick-ledger-template.json` to a project-local file such as `.studio/brick-ledger.json`. Fill it from the user's actual brief and the existing project; do not invent completion status. One active brick by default; collaborators may complete independent tasks within it. The user owns release decisions.
- `python brick_ledger.py check --project PROJECT --ledger PROJECT/.studio/brick-ledger.json` validates the structure and evidence for a verified/released brick. `python brick_ledger.py next --project PROJECT --ledger PROJECT/.studio/brick-ledger.json` returns a bounded next-work packet, not all documentation. It flags blocked work and never changes files or auto-publishes. Update the ledger explicitly after actual evidence and review.
- A separate gate validates visual evidence; the ledger checks file presence, dependency ordering, continuity and completion structure only. It cannot judge aesthetics, verify stakeholder acceptance, guarantee engine support or make a game good. See GENRE-BRICK-EXAMPLES.md for several independent simulated project designs.

### Templates for users and subsequent agents
For a new brief use `verification/project-brief-template.md` as a concise translation aid; keep actual user intent, approved design and technical facts separate. For any paused or handed-off workflow use `verification/brick-handoff-template.md`; reference the ledger, engine lock and evidence. The user can choose a milestone size, testing pace or future direction, and the plan changes without losing previously verified work.
