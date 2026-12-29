# SMALL-AGENT-PROTOCOL — one task, one route, real evidence

Production research worker: pick exactly one route from [Research Lab](research/README.md). For world-heavy work, streaming/persistent simulation is a mandatory upfront gate; keep camera visibility independent of logical world time. Use [worker packet](research/worker-packet.example.json), named sources and diagnostic fixtures; return actual evidence, never claim a mocked test is native production.

Rendering rescue worker: choose one scoped responsibility through [AAA rendering upgrade](AAA-RENDERING-UPGRADE.md) (lighting/materials, shadows/reflections, depth/atmosphere, temporal/post or measurement). Keep the locked renderer; coordinator owns shared settings and integration. Return matched before/after captures and actual profiling or clearly marked pending evidence. Never globally wet a street to demonstrate reflection quality.

Settlement worker: read [layout and navigation](SETTLEMENT-LAYOUT-AND-NAVIGATION.md), return exact scaled plan and audit findings, plus native collision/path evidence or label unavailable. Atmosphere/menu worker: [layered atmosphere and checkpoint menu](ATMOSPHERE-AND-CHECKPOINT-MENU.md); keep approved UI/sky, use actual game scene and save state; output only final native evidence. Build captain integrates; no falsely green native gate.

Asset worker: use [asset acquisition](ASSET-ACQUISITION.md), return shortlist and exact licenses/IDs, coordinator batches compatible authorized imports based on measured headroom. UI/audio/feedback worker: [immersive feedback](IMMERSIVE-FEEDBACK-AND-SPATIAL-AUDIO.md) — confirmed event sync, stable interaction targets, accessible motion/volume and actual device verification; no movie-only proof or fake 7.1.

Every worker uses [Production defaults](PRODUCTION-DEFAULTS.md). If selectively mounted files omit `START-HERE.md`, use the coordinator's active CP packet and matching compact guide or request only that missing exact file; do not read the full ZIP or invent access. Reference packet line: **references teach principles only; never import proprietary images/assets/transcripts into the game or final gallery.** Record actual source form (title-only, description/abstract, inspected slides/text/still, watched clip/timecode) and do not call metadata a watched video. Source route: `reference_lookup.py creator "task" --limit 3`, [professional Asian tech](EAST-ASIAN-TECH-REFERENCES.md).

Use the strongest suitable available coordinator as BC/build captain (when the host offers model choice) for creative direction, difficult comparisons, integration, resource budgets and owner review. Smaller workers receive exact scoped assignments, not the responsibility to choose the entire game. For visual tasks retrieve only the exact relevant [reference lookup](reference_lookup.py) results (2–3 titles and useful frames), use [reference-to-original](REFERENCE-TO-ORIGINAL.md) and return observed critique + original implementation + retest. Read [resource management](RESOURCE-MANAGEMENT.md) before heavy operations; coordinate a single heavy job on constrained hardware, share caches and downloads rather than duplicate them. Do not send owner-facing pictures or messages from worker tasks.

**First, recover the assigned CP, its permission boundary and pinned main revision.** [Checkpoint delivery](CHECKPOINT-DELIVERY.md) is the short shared contract. Do not act outside your task or advance a CP even if a later roadmap is loaded. Use the read-only `checkpoint_gate.py` if the coordinator provides state; never record owner approval yourself. Reuse the same selected skill/revision after context compaction; ask for only a missing path. Capture and view WIP internally, return evidence paths to the coordinator without sending unreviewed images to the owner.

**For delegated workers with limited context or capabilities.** The coordinator owns the design, package, integration, and owner's review gates. You own only your assigned task; the kit is the shared technical reference. Never restart the game, change engine or silently skip requirements. Read this entrypoint (not the whole archive), then the exact row below. Return to the same route after compaction or model handoff.

## 0. Know what is available first
- **GitHub main / online:** directly readable guides and selected native skills. The following direct paths are available on main; don't use a directory listing when you already have the exact file. Do not assume every script named in older documentation is on main.
- **Full ZIP / local kit:** the release archive contains the bulk library, asset and skill catalog, and offline routing/installation tools (`studio_route.py`, `navigation/locator.py`, `engine_guard.py`, `install_skills.py`, indexes). The coordinator obtains and verifies the full kit **once** when needed, extracts beside (not over) the game, records archive/version/checksum and path and supplies workers with exact relevant paths or excerpts. [Full release](https://github.com/AdnanNaous/GAME-STUDIO-DEV-KIT/releases/latest). GitHub main may have newer guides than the released archive; use pinned current main guidance over stale instructions if compatible. Don't independently download the big ZIP, every asset, or every skill. Do not claim a path exists without checking it.
- If a command/file is missing, do not guess its content, install unrelated code or retry the same failed path several times. Use the direct route below, request the exact missing dependency from the coordinator, or use reviewed official engine documentation. Report the missing dependency rather than presenting hypothetical installation as success.

## 0A. Search the real archive catalog without downloading the archive

[worker_lookup.py](worker_lookup.py) is a small self-contained Python 3.8+ catalog tool (about 138 KB; no third-party libraries, network calls, asset extraction or installation). It contains an immutable compressed metadata snapshot generated from the verified public v3.2 ZIP: 13,531 asset/reference/dependency records and 422 exact skill names across 25 source repositories. All catalog paths were checked against that archive. The current main-only native skills are listed in the route table below. **Do not paste the compressed catalog into the model's context. Run the tool and read only its bounded JSON results.**

```sh
python worker_lookup.py asset "arch" --kind 3d --format glb --limit 3
python worker_lookup.py asset "waterfall" --kind 3d --limit 3
python worker_lookup.py asset "footstep" --kind audio --limit 3
python worker_lookup.py asset "alegreya" --kind font --limit 2
python worker_lookup.py skill "godot ui control" --limit 1
python worker_lookup.py skill "unreal packaging" --limit 1
python worker_lookup.py skill "blender clothing" --limit 1
python worker_lookup.py --self-test
```

These searches use names/pack metadata, not image similarity or quality certification. Use an exact name, short singular search word, format or kind rather than a long creative prompt. Result contains archive-relative path, source and recorded license; skills also include revision, SHA-256 and tier. The coordinator retrieves only the selected, verified folders and dependent files from the extracted archive or authorized original source. Example: an arch query found `library/full-assets/additional-cc0/kenney-medieval-collection/assets/kenney/castle-kit/Models/GLB format/tower-square-arch.glb` (catalog CC0 source Kenney). That is a stylized candidate, **not** evidence of a photorealistic ruined arch. For photorealism, inspect actual candidate preview and target renderer, and search compatible owned Fab/source assets if the kit doesn't meet the art target. For a worker without terminal access, ask coordinator for the literal search results (3–5 candidates), not the entire catalog.

Before import, assess role, target style, resolution/geometry and current renderer; verify author/license/entitlement and compatible format; check texture/material/rig/collider/animation dependencies, hash and attribution. Import one selected candidate into a scratch scene and inspect it at the actual game camera/motion. Preserve reusable editable masters and record accepted asset IDs in project context. Reject visual/style mismatch; never use "free" as a proxy for commercial rights or quality. Reference-only files are not production assets; review-only skills are excluded by default; do not install a framework merely because it exists. The small index does not certify individual safety, rights or compatibility.

### Fast release handoff for a delegated build worker
Use the exact engine-native production skill for the installed version and [BRICK-BY-BRICK.md §2A/2C](BRICK-BY-BRICK.md). Coordinator supplies the actual project/commit, target, build command/preset, artifact destination and permission. Build/cook/package the actual project, launch the actual target executable, test the scoped preview and prior working behavior, save logs/screens/video, compute file size and SHA-256, verify authorized pinned download URL and remote bytes, retain previous build/saves and rollback path. Do not publish automatically, invent a Windows build from a smoke test, or confuse a GitHub-generated source ZIP with a playable artifact. The coordinator delivers a short summary in the **owner's preferred language specified in the work packet**, including known limits, reviewed visual evidence and a direct verified download if available; stop for the next-checkpoint decision when required.

## 1. Route exactly the current task

| Task / actual engine | First actual SKILL or guide on main | One supporting guide when needed |
|---|---|---|
| Unreal 5 native game, Fab, UMG, animations, builds | [skills/unreal-native-production/SKILL.md](skills/unreal-native-production/SKILL.md) | [VISUAL-QUALITY-GATE.md](VISUAL-QUALITY-GATE.md) for visual work or [BRICK-BY-BRICK.md](BRICK-BY-BRICK.md) for delivery |
| Blender character, mesh, clothing, detailed props, rig, export | [skills/blender-native-production/SKILL.md](skills/blender-native-production/SKILL.md) | [BLENDER-MESH-QUALITY.md](BLENDER-MESH-QUALITY.md); `character_stage_gate.py` for verified evidence structure |
| Godot or Unity native UI, input, settings, scenes, assets or build | [skills/godot-unity-native-foundation/SKILL.md](skills/godot-unity-native-foundation/SKILL.md) (read your engine section only) | [VISUAL-QUALITY-GATE.md](VISUAL-QUALITY-GATE.md) |
| Any camera/lighting/shader/world/audio/VFX quality | [HIGH-FIDELITY-STUDIO-PIPELINE.md](HIGH-FIDELITY-STUDIO-PIPELINE.md) | [VISUAL-QUALITY-GATE.md](VISUAL-QUALITY-GATE.md) |
| Gameplay feel, encounter loop, rewards, progression | [GAME-SENSE-AND-PLAYABLE-QUALITY.md](GAME-SENSE-AND-PLAYABLE-QUALITY.md) | [PLAYER-FEEL-AND-ADVENTURE-SYSTEMS.md](PLAYER-FEEL-AND-ADVENTURE-SYSTEMS.md) |
| Other engine or specialized task | [ENGINE-CONTINUITY.md](ENGINE-CONTINUITY.md) for engine/version and official docs; [TECHNIQUE-DICTIONARY.md](TECHNIQUE-DICTIONARY.md) for keywords | Coordinator's exact catalog skill or relevant official docs; never substitute an unrelated engine |
| Reviewer / QA / checkpoint handoff | [VISUAL-QUALITY-GATE.md](VISUAL-QUALITY-GATE.md) for graphics; [BRICK-BY-BRICK.md](BRICK-BY-BRICK.md) for review/stop and release contracts | [character_stage_gate.py](character_stage_gate.py) or [brick_ledger.py](brick_ledger.py) if applicable and available (validate contracts, not aesthetics) |

Read just the relevant section of each supporting guide; one primary skill and 0–2 supporting references are usually enough per task, not a hard limit. When more information is warranted, retrieve it and record why. The coordinator can allocate independent research or higher-capability reviewers. Preserve fidelity and creative goals; a small context is not an excuse to lower visual quality.

### Readable online paths versus archive paths — do not confuse them

**Open the MAIN primary guide first; archive candidates returned by the catalog are optional additional material.** The archive paths start with `library/` and are *not* GitHub-main file URLs. For an archive skill or asset, ask the coordinator for its actual extracted folder or a selected relevant excerpt; do not try opening that archive path on GitHub or repeatedly click the skills directory. GitHub readers may not list directories or follow relative links, so these are the exact direct URLs:

- Unreal: https://github.com/AdnanNaous/GAME-STUDIO-DEV-KIT/blob/main/skills/unreal-native-production/SKILL.md
- Blender: https://github.com/AdnanNaous/GAME-STUDIO-DEV-KIT/blob/main/skills/blender-native-production/SKILL.md
- Godot and Unity: https://github.com/AdnanNaous/GAME-STUDIO-DEV-KIT/blob/main/skills/godot-unity-native-foundation/SKILL.md

The direct native skills have a small actionable workflow without the archive. The catalog's skill version/engine compatibility must be checked in the actual SKILL.md, and its tier/license/provenance is not a certification of review, compatibility or safety.

**Observed installer behavior (v3.2, isolated fixture):** selecting one archive upstream skill with the existing installer adds that one plus six first-party local studio skills, not all 422. A verified dry run of `godot-ui-control` on an isolated recognized Godot fixture reported 7 planned copies and 16,140 verified package files. The actual authorized disposable fixture install copied seven, the selected skill and its companion reference were byte-identical, the source and Apache-2.0 notice were present, and a repeat dry run reported 7 already present. No upstream scripts were executed or Godot runtime tested. Batch selected reviewed skills into a single coordinator installer call (repeat `--skill EXACT` where documented), so workers don't repeatedly scan the 0.5 GB archive or race writes. Keep integrity checks intact. If the worker only needs the direct main skill, it can read it immediately; copying the complete reviewed single-folder skill is sufficient when the host supports it and the coordinator authorizes it. Never open a giant list of skills in the worker model just to check an install.

## 2. Receive and use a compact work packet
The coordinator sends (or worker retrieves) these fields and keeps their canonical versions:
```text
task_id / current CP and approval state:
kit main revision + local archive path/revision, if available:
game branch / baseline commit / exact engine/version / renderer / platform:
owner's intent + preferred report language (English fallback), separate game language, style and reference IDs; default budget zero; reference-only, never proprietary assets:
bounded objective + assigned files, allowed interface changes:
do not change (engine/saves/identity, other worker paths, costs):
actual selected skill path/revision and already-installed status:
asset IDs/rights/paths or precise search keywords:
acceptance incl. actual visual captures, input/build tests, resource constraints:
return artifact paths, known issues and next action:
```
If the game or editor is unavailable, mark actual verification pending; do not invent source/paths or run a mockup and present it as real. Use read-only inspection, reuse existing project assets first, then request only the missing asset IDs. Do not open unrelated project folders or huge manuals.

## 3. Safe skill activation and tool use
1. Detect installed host/engine and project access. Read the selected skill's complete SKILL.md or the relevant engine section for task routing; review dependencies, license/provenance, scripts/hooks and permissions before installation/execution. An existing project skill from the same pinned revision can be reused; record its location. An upstream name, download or install is not evidence of tool safety or use.
2. If the full kit is locally present and the selected **exact** skill is listed by its router/manager, use the actual installer help then the documented dry run. Example for the extracted kit: `python install_skills.py --project PROJECT --agent codex --skill EXACT --reviewed --dry-run`; check supported host/name before running. Only after review and authorization, install selected folders using the supported route. Never blindly use `--reviewed` as a bypass of review. No global installs or duplicate bridges.
3. If on GitHub main only: the directly linked original native skills are text-only guidance in named folders. Read and pin the exact current blob/revision; if the host supports project-local skills and the coordinator authorizes it, copy the reviewed **complete skill folder**, not a random third-party script, into the documented project skill location (`.agents/skills/NAME/` for Codex or `.claude/skills/NAME/` for Claude Code when supported). Keep required dependencies intact for other skills. Verify the target file, exact revision/hash and host discovery. If no native installer/discovery exists, read/use the skill directly and label it read/applied, not installed. If install needs other code or permissions, obtain the missing authorization or ask coordinator; do not execute untrusted instructions.
4. Apply a concrete technique to the actual assigned artifact. Inspect output, fix errors, run appropriate tests. For visual tasks open actual images/clip and review the requested details; report missing vision/editor capability to the coordinator. Do not fake tests. Keep heavy workload within hardware constraints.

## 4. Return a concise result and retain context
Return: task ID, selected skill + revision and activation status, changed files/assets + their actual IDs, what technique was applied, test results and evidence paths (or pending reason), known defects and next action. Save a short task note referenced by coordinator's PROJECT-CONTEXT/skill register; no raw logs, secrets or duplicated whole guides. Before another task or compaction, recover the active packet and exact kit revision; use relevant skills again, not stale memory. Stop at the assigned task scope; the coordinator owns next-checkpoint approval and integration. No routine progress transcript or intermediate owner-facing screenshots. Use the short checkpoint card again before any new task.
