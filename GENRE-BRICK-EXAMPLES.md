# Genre brick examples: twelve design rehearsals

These examples are **simulated production decisions**, not shipped games, runtime tests or measured performance results. They demonstrate how to convert different user ideas into one complete, appropriately scoped playable production unit, and how to extend that unit without deleting prior work. The fictional studios, characters, names and quantities below are illustrative. Do not copy their content into an unrelated project. Start with the user's actual prompt, existing project, engine/version lock, art identity, platform and approved goals.

A brick is an intentionally dense player experience, not necessarily a physical map. It can instead be a chapter, mission, match, game-day, puzzle chain, complete mechanic or a meaningful update to an existing area. The point is to deliver an experience that is internally complete, naturally connected, and extensible. Quality means the player's experience meets its intended standard, not that every project is photorealistic or has an enormous download.

Each rehearsal follows **intent → brick → complete loop → connection → acceptance → failure/next update**. Apply only relevant disciplines and skills, record actual evidence, and update the project's brick ledger. Performance budgets, visual references, content ratings and localization should come from that particular project, not these examples.

## 01 — Tactical first-person shooter: one storm-bound relay mission

- **Hypothetical request:** “I want a tense single-player dystopian shooter with readable gunplay, vertical urban spaces and minimal HUD.” Existing Unreal project; retain its locked engine version, input bindings and rendering pipeline.
- **Brick:** A small storm-battered communications relay with a distinct street entrance, service corridor and rooftop terminal. One clear objective, two routes that fit the same geometry, cover and environmental storytelling; avoid creating a sprawling city or a multiplayer system the user did not request.
- **Loop:** Briefing → navigate → readable fictional enemy encounter → restore terminal → extraction. Ammo/health resources and optional exploration reward meaningful decisions. A restrained directional threat indicator, sound cues, reload animation and hit feedback support the intended feel.
- **Connection:** Terminal restoration unlocks a story flag and the extraction checkpoint, not an unfinished invisible exit. Shared objective, enemy and interaction contracts allow another mission to reuse the systems without copying the same encounter.
- **Acceptance:** Real-input start-to-extraction and restart from checkpoint; verify aim responsiveness, collision, objective states, failure recovery, subtitles and visibility in the storm. Compare identical scene captures on the target preset; record frame times on actual target hardware.
- **Fail/next:** If the rooftop encounter cannot be completed or a reload/input transition drops the player's action, fix it before adding the next district. A future update can add a different district or optional relay sabotage route while preserving completed mission flags.

## 02 — Soulslike: shrine, challenge and meaningful shortcut

- **Hypothetical request:** “A lonely third-person fantasy game with heavy, deliberate combat and a world that rewards curiosity.” Existing Unity project; the engine and current save format stay intact.
- **Brick:** A weathered cliff shrine, a winding courtyard with a short side path, one distinctive enemy type and a guardian encounter. A clearly authored player silhouette, environmental audio, debris, believable materials and landmark composition serve this particular aesthetic.
- **Loop:** Checkpoint → learn one readable attack pattern → explore a risky optional route → fight or withdraw → unlock a shortcut → recover a relic and rest. Author anticipation, contact and recovery with interrupt rules; reward mastery rather than repeated unavoidable damage.
- **Connection:** Shrine checkpoint integrates with persistent unlock and inventory data. The far gate may be visible but clearly sealed until a later release, rather than implying unexplorable finished content.
- **Acceptance:** Verify hit/defense feedback, dodge and stamina rules, enemy telegraphs, recovery after defeat, shortcut persistence and save/reload. Review character clips, camera clearance and the same combat sequence under real input.
- **Fail/next:** A guardian striking after obvious recovery, lost inventory or a shortcut that resets blocks release. Next, add a distinct connected district or deepen this courtyard with an optional encounter without changing canon or existing saves.

## 03 — First-person horror: one night of maintenance

- **Hypothetical request:** “An atmospheric, non-combat horror game set in an isolated observatory. Fear should come from sound, anticipation and the environment.” New project; compare the user's desired platforms and capabilities, then select and lock the appropriate engine. Example choice: Godot 3D for a modest scope.
- **Brick:** An observatory control floor with a small exterior walkway and a locked equipment room. Distinct acoustics, directional lighting, readable controls and a scripted escalation make a complete night shift; there is no need for a giant procedural horror maze.
- **Loop:** Check instruments → notice inconsistency → inspect the hallway → solve one coherent equipment problem → avoid a threatening event or recover after failure → reach a safe room. Clues and spatial audio build uncertainty; optional accessibility controls reduce flashing and sudden audio spikes.
- **Connection:** Resolve a log entry and durable night-completion flag. An intentionally malfunctioning lift foreshadows the next floor while leaving a satisfying conclusion to this shift.
- **Acceptance:** First-time playtest can infer the task without blind wandering; verify clue delivery, triggered threat states, checkpoint reload, safe-room completion, audio levels and readable darkness. Review night captures and actual motion/audio, not a concept illustration.
- **Fail/next:** A clue silently skipped, unreadable interaction or impossible recovery remains a blocking defect. Next, introduce another shift with a new environmental mechanism, retaining prior discovered clues.

## 04 — Cozy farm/idle hybrid: one functioning game day

- **Hypothetical request:** “I want a relaxing village game that I can play actively or leave for a while, with meaningful crops and neighbors, not a huge grind.” Existing Godot 2D project; retain tile pipeline and current gameplay clock.
- **Brick:** One small farm plot, watering source, village stall and one neighbor. Use a warm, intentional sprite palette, readable inventory and contextual interaction; create a complete day's rhythm.
- **Loop:** Choose a crop → plant/water → do one optional neighbor task → sell or retain harvest → purchase a useful upgrade → sleep. Limited offline progress, clear caps, predictable crop state and a no-loss save rule keep passive play optional rather than coercive.
- **Connection:** Inventory, time, friendships and farm tiles are persistent through sleep/reload, with expandable crop definitions. A closed workshop can be an honest later-update hook.
- **Acceptance:** Simulate normal and idle time, return after a save, change device time safely, verify no duplicate harvest/currency and recover a stalled crop task. Play one full day and verify the ending summary, controls, music and readable item feedback.
- **Fail/next:** Any duplication, negative timer or stranded daily task blocks completion. Add workshop crafting or a seasonal crop to the existing day; do not replace the farm when expanding.

## 05 — Logic puzzle: a complete investigation chain

- **Hypothetical request:** “Build a puzzle game where the player deciphers an antique signal machine. Minimal interaction, excellent feedback.” Existing browser TypeScript project; keep engine/library and packaging lock.
- **Brick:** One playable device investigation: a clue panel, a three-step symbolic deduction, an interactive dial and a short final confirmation. The art direction is tactile schematic instrumentation, not a recycled RPG HUD.
- **Loop:** Observe → infer rule → test hypothesis → receive clear feedback → correct or progress → unlock the final signal. Include a bounded hint ladder and accessible alternate presentation of clues; prevent progress from requiring unexplained guessing.
- **Connection:** The solved signal unlocks a durable chapter flag and optional replay without overwriting completed records. Puzzles use declarative state data so later devices can have different rules.
- **Acceptance:** Run valid, invalid, reset, hint and all reachable puzzle-state routes; test save/reload from each step and keyboard-only interaction. First-time test should explain the solution from the provided clues, not simply stumble into it.
- **Fail/next:** A reachable dead state or ambiguous clue blocks shipping. Next update introduces a new device rule and reuses the same clue journal and save contract, not the same exact puzzle.

## 06 — Precision platformer: one route with teaching and payoff

- **Hypothetical request:** “A fast 2D traversal game about a mountain courier, where movement is the joy.” New project; compare candidate engines, lock the selected one. Example choice: Godot 2D for its platformer workflow.
- **Brick:** A self-contained mountain pass with an accessible first jump, a safe lesson in wall-running, a combined challenge, an optional secret path and a finish shelter. Author visually distinct foreground hazards and parallax depth without obscuring collision edges.
- **Loop:** Learn → practice → combine → reach checkpoint → explore bonus route or take direct finish → see result/time → replay. Movement feel, input buffering, camera stability and clear collision matter more than a large tile count.
- **Connection:** Level and checkpoint IDs stay stable; route completion and optional medal are saved. A later mountain pass can connect through the level selector or an in-world doorway, depending on user's structure.
- **Acceptance:** Test keyboard/controller at supported frame rates; verify respawn, input buffering, no missed transitions and both routes under real input. Play beginner and fast routes; compare intended visual checkpoints and motion clips.
- **Fail/next:** An inconsistent collision or checkpoint trapping player movement blocks progression. Add a new region with a new traversal challenge, or enrich this pass with alternate paths compatible with existing completion data.

## 07 — Anime-inspired 2D action: complete combat episode

- **Hypothetical request:** “I want a beautiful hand-drawn anime brawler with expressive characters and distinct combat animations.” Existing Unity 2D project; preserve animation pipeline and locked engine.
- **Brick:** One authored encounter episode: a sketched rooftop introduction, one short dialog exchange, two readable enemy roles, a decisive combat climax, and a victory beat. The visual design uses coherent character line work, distinct silhouettes, rhythmic motion and restrained hand-drawn effects rather than photorealistic 3D.
- **Loop:** Learn attack timings → choose simple move or skill → respond to enemy callout → manage risk/energy → trigger an earned signature move or win with core attacks → reach episode conclusion. An optional alternate combo challenge provides depth without fifty unfinished abilities.
- **Connection:** Combat, dialog and progression remain data-driven; solved episode unlocks the next chapter and preserves unlocked moves.
- **Acceptance:** Actual motion playback for idle, movement, hit, recovery and special; input and hitbox timing regression, readable enemy telegraph, both victory routes, audio synchronization and optional motion/flash reduction. Capture gameplay camera, not just sprite sheets.
- **Fail/next:** Glitches, impossible transitions, clipped sprites or unrewarded combo state block shipping. New episodes may introduce different visual identities and enemy roles without replacing established protagonists or animation state machines.

## 08 — Survival RPG: a living settlement edge

- **Hypothetical request:** “Design a vast wilderness RPG with a beautiful village, exploration, crafting, NPC relationships and a sense of history.” Existing custom engine project; preserve engine/renderer, terrain, inventory and quest contracts.
- **Brick:** One richly authored zone: walk from a village fire through nearby trees to a river crossing, discover a small ruin, meet two NPCs with specific activities, complete a meaningful request, and return to a safe shelter. Regions may be streamed; only the current finished route needs full playable detail.
- **Loop:** Explore → collect limited relevant resources → observe NPC request or landmark clue → navigate encounter or obstacle → craft/use reward → choose return route → save and end. Water, environmental sound, day/night, fog layers, material variation and character movement support the world rather than making it enormous on day one.
- **Connection:** Quest and relationship flags, resource/crafting definitions, map anchors, housing/stash and double-entry save handling preserve every previous player choice. Mark locked distant destinations and travel edges as planned, never fake their readiness.
- **Acceptance:** Real-input round trip in both directions; checkpoint/save/load test while NPC schedule or event is running; verify resource invariants, story coherence, character/model/UI visibility, atmospheric depth, quality presets and real target device profiling.
- **Fail/next:** Unreadable route, broken fog transition, duplicated reward, stranded NPC or incomplete quest blocks the brick. Add a nearby zone via the bridge, or deepen the village with an upgradeable building and changing resident activity without resetting it.

## 09 — Roguelite / deckbuilder: one repeatable expedition floor

- **Hypothetical request:** “A quick, replayable strategy game with strange relics, difficult decisions, and card synergies.” Existing browser or native project locked to its actual technology.
- **Brick:** One short, finishable expedition floor containing branching encounters, a reward choice, a shop or recovery choice, one boss pattern and a clear results panel. A tightly authored encounter pool and three coherent card archetypes are preferable to hundreds of unbalanced cards.
- **Loop:** Pick starting deck → choose encounter → spend/retain resources → select reward → face final challenge → win/lose → inspect results and choose a new run. Optional seeded replay enables reproducible bugs; progression does not punish normal failure.
- **Connection:** Run-state format, stable card/effect IDs and mastery records support new floor types and cards. New content joins the ability taxonomy and versioned saves rather than silently changing prior rules.
- **Acceptance:** Seeded win/loss, interrupted run save/load, reward exclusivity, resource invariants, turn ordering, controller/keyboard readability, and actual playtests of distinct strategies. Measure runtime on intended devices, not deterministic test speed alone.
- **Fail/next:** Infinite loops, unavailable inputs, invalid card choices or duplicated rewards must be fixed. Add new risk/reward encounters or later floors without breaking older completed runs or initial difficulty.

## 10 — Multiplayer team arena: one bounded match

- **Hypothetical request:** “Make a co-op or competitive game for a small group, with short matches, clear roles and a fair result.” Existing Unity networking project; lock the exact engine, networking library, protocol and gameplay version.
- **Brick:** A single complete private/local test match on a compact arena with role selection, obvious objective, time/end condition, result panel and return to lobby. Limit team size, interactions and art appropriately; do not build full ranked matchmaking, global economy or social systems without a requirement.
- **Loop:** Establish session → select role → start simultaneously → coordinate or contest objective → resolve round → inspect result → rematch or leave. Distinct role feedback and accessible communication, authoritative game state and sensible spectator/leave behavior serve actual play.
- **Connection:** Session IDs, role data, map/rules versions and match results are explicit. New arenas and modes can be registered without affecting existing matches or protocol compatibility.
- **Acceptance:** Test actual multiple clients under normal and simulated latency, join/leave/disconnect, timeout, duplicate event handling, result agreement, cleanup, rematch, accessibility and measured host/client performance. Never claim production scalability from a local mock.
- **Fail/next:** Desync, stale session state, incorrect winner or impossible reconnect blocks the match. Add another map or a cooperative variant before attempting production matchmaking, security audits or scale testing.

## 11 — Visual novel: one chapter with consequential choices

- **Hypothetical request:** “A mystery with strong characters, intimate dialogue and choices that matter. No action combat.” Existing Ren'Py project; preserve version, script format, translations and save schema.
- **Brick:** One tightly authored chapter: establish a character's immediate goal, introduce a conflict, allow two meaningful choices, reveal new information and reach an emotionally resolved chapter ending while leaving the overarching mystery open.
- **Loop:** Read or listen → understand relationships → make a choice → see an appropriate immediate consequence → receive new evidence → enter the chapter end or choose replay. Character expression changes, scene transitions, type and sound serve the story without generic RPG stats.
- **Connection:** Choice flags and chapter anchors are stable; relationship/canon data distinguishes branches. Later chapters acknowledge earlier decisions, and already finished branches remain loadable.
- **Acceptance:** Traverse all chapter paths; verify flags, skip/backlog behavior, save/load at choice boundaries, subtitle/text wrapping and consistent character voice. Read the entire chapter for pacing/coherence; code tests alone do not establish narrative quality.
- **Fail/next:** A choice with impossible state, contradicting dialogue or unreadable text blocks release. Add a new chapter that honors prior choices rather than rewriting earlier story or duplicating routes as filler.

## 12 — Bespoke hybrid: a playable music-and-movement loop

- **Hypothetical request:** “A contemplative rhythm-exploration game where footsteps and the environment create music, accessible to players who aren't rhythm experts.” No project yet: choose and record an engine based on precise audio timing, portability and visual goals. Example: a lightweight audio-capable native or web engine, based on tested requirements.
- **Brick:** One visually authored route through a quiet abstract garden, three distinct sound surfaces, one optional beat interaction and a composed destination scene. No conventional combat, currency, or quest menu unless the user wants them.
- **Loop:** Move → hear contextual layers → discover a musical interaction → optionally adjust timing assist → complete a looping composition → reach rest/finish area → replay or continue. The arrangement must work both with rhythmic success and imperfect inputs; avoid presenting feedback as failure for the user's desired relaxing experience.
- **Connection:** Sound banks, tempo/transition rules, interaction IDs and accessibility options are isolated and reusable; completed compositions are saved as discoveries. Future routes offer new motifs and mechanics without changing the existing composition.
- **Acceptance:** Real-time audio/visual sync and device latency checks, control remapping, assist on/off, keyboard-only route, missed beats, end-state recovery and reload. Listen to the sequence on actual speakers/headphones; verify volume safety and target hardware latency.
- **Fail/next:** Stalled transport, distorted transitions, desynchronized cues or completion inaccessible to non-experts blocks delivery. Next update adds a contrasting region with its own musical identity and a purposeful transition.

## Quick adaptation check before implementation

Given the user's **real** brief, pick the example only as a decision aid. Replace the example's fantasy, scope, content, mechanics, dependencies, art direction, release count and performance target with actual project-specific ones. If none fits, define a novel brick around the user's desired core loop. Keep one active brick; parallelize bounded independent work only where ownership and integration are clear. Call the result verified only when the relevant actual playable tests and review pass. Keep future expansion concrete but revisable; preserve the completed game and record what is no longer planned rather than deleting it or quietly inventing new requirements.
