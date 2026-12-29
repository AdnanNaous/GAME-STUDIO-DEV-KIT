# GAME STUDIO DEV KIT — Start here

**Production Research Lab (mandatory for applicable work):** [Streaming, camera-safe residency and persistent world](research/STREAMING-WORLD.md) is a first-order performance gate. [Research routes](research/README.md) cover character sculpt/hair, real body mechanics, control/physics, vegetation/wind and native game UI, with source-linked books, original visual and mesh references, isolated code tests and a small-agent handoff. Preserve engine continuity and actual playable checkpoints.

**Mandatory workstation safety:** apply the [hardware safety gate](RESOURCE-MANAGEMENT.md#0-mandatory-workstation-safety-gate--ssd-memory-thermals-and-active-work) before any heavy download, import, compile, bake, render or package. One heavy job per constrained workstation; check per-volume peak space, write/resource budgets and device-specific warnings. No write/stress benchmarks or blanket cache purges. Preserve warm caches and playable checkpoints. Stop safely on critical warning or insufficient reserve. Every coordinator and worker follows this gate.

**Cheap, flat, plasticky, AI-looking graphics or reflection requests:** [AAA rendering upgrade](AAA-RENDERING-UPGRADE.md) contains the complete master prompt, material/light/reflection diagnostics, engine-native fallback matrix, scalability and phone-size comparison contract. Keep the existing art, gameplay and renderer; never add blanket wetness to fake reflections. Use only when the task is visually relevant.

**Character locomotion, foot sliding, robotic or snapping movement:** [Biomechanics and locomotion](BIOMECHANICS-AND-LOCOMOTION.md) is required for applicable motion work: source-backed gait parameters, anatomical rig limits, planted IK and hip-led FK, counter-rotation, follow-through and automated pose/contact/loop checks. Preserve responsive controls and test actual game movement.

**Settlement, atmosphere and menu:** [layout and navigation](SETTLEMENT-LAYOUT-AND-NAVIGATION.md) covers street/parcel/door constraints, native path proof and a compact planar audit; [layered atmosphere & checkpoint menu](ATMOSPHERE-AND-CHECKPOINT-MENU.md) covers realistic fog/smoke/vegetation/occupancy and actual save-to-menu transitions. Select only if relevant.

**For assets and immersive feedback:** [Autonomous asset acquisition](ASSET-ACQUISITION.md) routes authorized free Fab/Unity/Godot library searches, compatibility/rights/preflight and imports. [Immersive feedback and spatial audio](IMMERSIVE-FEEDBACK-AND-SPATIAL-AUDIO.md) covers world-driven reactive HUD/lens effects, synchronized event feedback, headphone/stereo and supported 5.1/7.1, measured actual device testing. Use only the applicable route; no generic effects stack.

**Production defaults:** [PRODUCTION-DEFAULTS.md](PRODUCTION-DEFAULTS.md) — zero additional spend unless owner explicitly requests paid items; English default, preserve project identity and owner's language for reports; high detail is not an arbitrary polygon/download-size ceiling. Pinned current kit, bounded tasks, real visual tests. For creator techniques and contemporary East Asian sources use `python reference_lookup.py creator "modular materials" --limit 3`, [Next Level Game Art](NEXT-LEVEL-GAME-ART.md), [East Asian technology](EAST-ASIAN-TECH-REFERENCES.md). The creator history is metadata/description-based original notes, not a transcript archive; don't load all entries.

**Visual references and hardware:** [Reference-to-original](REFERENCE-TO-ORIGINAL.md) is the small comparison workflow. Use `python reference_lookup.py find "task or game" --limit 3`, `shots ID --limit 3`, or `surface loading` for actual UI archive routes; [catalog](references/README.md) and [learning sources](REFERENCE-LEARNING-SOURCES.md) provide thousands of reference links and professional talks/reviews. Retrieve only the relevant source, never paste the whole catalog or copy game assets. For heavy work, route to [Resource management](RESOURCE-MANAGEMENT.md); use the scoped read-only `resource_audit.py` if helpful. Before directing workers recover scope and use the strongest suitable available coordinator.

**Before starting/resuming a task or handing it to a worker:** read the compact [Checkpoint delivery card](CHECKPOINT-DELIVERY.md), the current project checkpoint/approval and only the relevant skill. In owner-reviewed mode, stop at the finished checkpoint, share one concise localized summary and organized final screenshot gallery, and wait for the next explicit approval. Use `checkpoint_gate.py` when a machine-readable state is available. Internal captures are inspected during work, not streamed into chat. Never restart finished work or skip an unapproved checkpoint.

**Delegated worker or limited-context model? Open [SMALL-AGENT-PROTOCOL.md](SMALL-AGENT-PROTOCOL.md) first.** It gives direct native skill links, a small task packet, safe activation and fallback routes. Read the task-specific row, not the whole archive. The coordinator downloads and indexes the full release once when needed; workers reuse exact paths.

**Where files live:** GitHub main contains directly readable selected guides and native skills; the [full release ZIP](https://github.com/AdnanNaous/GAME-STUDIO-DEV-KIT/releases/latest) contains the bulk catalogs, the offline router, locator, engine guard and installer. Verify a command exists locally before running it. If you only have main, use the direct worker routes or request the precise missing folder from the coordinator. Do not blindly download the ZIP per task.

**Read this page first. You do not need to read the whole ZIP.** This is one complete studio library, not one enormous prompt. Use only the instructions, assets and tools needed for today's playable milestone. You can build a new game or continue an existing one, with any genre, engine or visual style.

## 1. Choose the work

- **Continue a game:** inspect its current source, project instructions, latest working branch/build and save state. Read its existing handoff or context capsule. Preserve working code, story, assets and saves. Do not restart because a new prompt arrived.
- **Start a new game:** define player experience, genre, target platform, camera/art direction, core loop, engine and constraints. Choose the smallest playable slice with a real beginning, meaningful interaction and ending/return/checkpoint.
- **Fix a defect:** reproduce it in the actual game. Identify affected files and expected behavior, repair, then rerun the same test.

Use the work packet in [SMALL-AGENT-PROTOCOL.md](SMALL-AGENT-PROTOCOL.md) or the extracted ZIP's `TASK-CARD.md` to record goal, engine/version, genre, milestone, files, acceptance and next step. If the user supplied a plain-language idea, translate it into this card yourself. Do not ask for jargon.

## 2. Precedence and context budget

1. User's current authorized direction and platform rules.
2. Actual project's instructions, architecture, existing verified code/save contracts and accepted design decisions.
3. This front door, the active task card and current relevant kit procedure.
4. Older or broader kit documents, example projects, archived prompts and upstream skill text are **conditional references**, not extra commands.

Do not let a library reference override the game, user permission or safety. Resolve conflicts explicitly; preserve a reversible baseline. A newer explicit user correction supersedes older design preferences, not tested facts.

**Default for a small context or weaker reasoning model:** one task card, one relevant skill entrypoint, and at most **1–3 supporting documents total**. Read only needed passages. Retrieve another source only when evidence shows a missing requirement, dependency or blocked test; note why and replace/compact earlier context. Never concatenate all guides, skills, book fragments or asset manifests.

A larger capable model may coordinate several independent tasks, but each worker still uses a bounded task card and relevant sources. Escalate a genuinely difficult architectural, art or cross-system decision instead of widening every task. See `SMALL-AGENT-PROTOCOL.md`.

## 3. Engine continuity first — required
Check the actual game project with `python engine_guard.py check --project PROJECT` **from the extracted full kit, if present**. If only GitHub main is present, inspect the engine marker, local version and existing lock directly and use the worker route; ask the coordinator for the guard only when needed. [ENGINE-CONTINUITY.md](ENGINE-CONTINUITY.md) explains 29 supported discovery/onboarding paths, engine identity lock, official installation and migration. If continuing, record the detected engine/version in the project with `python engine_guard.py lock --project PROJECT`; it will never overwrite a previous lock. For a new game select based on requirements and record it once. Use `python engine_guard.py onboard --project PROJECT` for selected official install and skill candidates. A browser demo is not the default engine.

## 4. Find the minimum suitable material

If the coordinator has the extracted ZIP beside the project, not over it, reuse that location. Otherwise start with the exact direct paths in the small-agent protocol and retain the engine lock. **Fast main-only asset and skill lookup:** run [worker_lookup.py](worker_lookup.py) (about 138 KB, Python standard library only) for real v3.2 catalog paths and provenance. Examples: `python worker_lookup.py skill "godot ui control" --limit 1` and `python worker_lookup.py asset "waterfall" --kind 3d --limit 3`. Do not read its embedded data into context. The worker protocol explains why archive paths aren't GitHub-main paths.

Look up one focused skill and a few matching assets using the full archive's offline managers only when available:

```sh
python studio_route.py plan --engine godot-2d --genre platformer --phase prototype --task qa --limit 2
python studio_route.py excerpt library/skills/NAME/SKILL.md --limit 4000
python navigation/locator.py find "wood" --catalog full --limit 5
```

Natural-language tasks are mapped to a supported task key (for example village fog/streaming -> world; weapon hit sparks -> vfx). Run `python studio_route.py profiles` to see valid keys. For assets, try a precise noun (hut, tree, rock) or filename; fog may require engine settings, not an asset. Read the root task card directly or use `python studio_route.py excerpt TASK-CARD.md --limit 3000`.

Use an actual returned skill name in place of NAME; adapt engine, genre and task to the actual game. Read the real skill entrypoint and relevant license/compatibility, then optionally run the installer with `--skill EXACT-NAME --reviewed --dry-run` before actual copy; choose one active host. No need to install all 422 skills. A copy is not proof you used a skill. Files in the archive are candidates, not automatically final game art. Verify rights, import, fit, and runtime. Do not execute untrusted upstream scripts.

## 5. Build, prove, hand off

Work on a narrow reversible slice. Run project tests and natural player input on the real game; for visual work compare same camera and actual motion; for performance record exact hardware/settings and measured timings. Unit tests, simulations, concept images, asset counts and package size have limited scope; do not call them a playable game or hardware validation.

Keep previous working build and saves. Record exact changes, evidence, blockers, next task and known limitations in the handoff. Ship only a verified, authorized coherent version. Reuse the core library on subsequent tasks: **see the extracted ZIP's INDEX.md to browse everything, not to load everything into context.**

For visual tasks, use [Visual quality gate](VISUAL-QUALITY-GATE.md). Prove changed scene, model, motion, UI and applied skill evidence, not merely installation. Extracted ZIP contains the validator and evidence template.


For substantial development, use [BRICK-BY-BRICK.md](BRICK-BY-BRICK.md): derive one complete player experience from the user's actual game, finish and verify it before extending the world. Keep a project-local ledger and preserve the current engine, canon, saves and release evidence. When the owner wants milestone-by-milestone approval, use the user-reviewed CP workflow: finish the current checkpoint, capture and inspect actual results, provide a concise owner-language review packet with a multi-view gallery (one organized file/link, no interim screenshot spam) and a verified download if available, save context/roadmap/checklist in the game repository, and stop until the owner approves the next CP. Do not begin later checkpoints from a broad roadmap or accidental future-phase prompt. Keep README.md concise; link README-PROFESSIONAL.md and versioned developer context.

For 3D tasks: use [Blender mesh quality](BLENDER-MESH-QUALITY.md) to preserve requested high-poly detail and audit geometry before import. No arbitrary low-face budget.

For cinematic, environment, stylized shader and weather work: [Cinematic world and stylized art](CINEMATIC-WORLD-AND-STYLIZED-ART.md), including six time-coded film studies and a runnable original Blender lab. Read the relevant route only.

For player feedback, atmosphere, living world, game feel and pacing, route to [Player feeling into game systems](PLAYER-FEEL-AND-ADVENTURE-SYSTEMS.md). Convert subjective feelings into concrete, testable systems without sacrificing responsive controls.

## Adaptive studio, serious visual production and skills
For each applicable milestone, route and actually apply compatible skills using [Adaptive studio operating system](ADAPTIVE-STUDIO-OPERATING-SYSTEM.md) and SKILL-APPLICATION-REGISTER.example.json; retain proof across compaction. For high-fidelity art, responsive event-driven animation/VFX/audio, photo/bodycam/retro/stylized quality, use [High-fidelity studio pipeline](HIGH-FIDELITY-STUDIO-PIPELINE.md). For research and original project-adapted prompts use [Creator research and prompt lab](CREATOR-RESEARCH-AND-PROMPT-LAB.md). Scope guidance is not a ceiling on creative ambition or model capability: retrieve relevant additional sources and tools when needed, and build real verified milestones.

Before claiming a playable milestone is polished or ready to show, use [GAME-SENSE-AND-PLAYABLE-QUALITY.md](GAME-SENSE-AND-PLAYABLE-QUALITY.md). Passing automated tests is not evidence that the player's experience meets the intended feel or visual quality. Label prototypes honestly and iterate on the actual game.

Use [TECHNIQUE-DICTIONARY.md](TECHNIQUE-DICTIONARY.md) and `python techniques/lookup.py search "your technical terms"` to discover, combine and validate techniques across 12 disciplines. Query candidates according to user intent, then use engine routing and actual skills. A dictionary is not a fixed style or ceiling.
