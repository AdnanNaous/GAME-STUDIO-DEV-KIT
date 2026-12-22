# Engine identity and continuity (required before implementation)

**The kit is engine-neutral. Lantern Courier is a small browser test, NOT a required technology or a recommendation for every game.** Unity, Unreal, Godot, browser libraries, native frameworks and custom engines remain distinct. Electron and Tauri are app hosts, not replacement rendering/game engines; preserve the game runtime separately.

## 1. Resume versus start
- Existing game: inspect exact repo/subproject, engine marker, version, renderer, build instructions, lockfiles, actual known-good game and saves. Run `python engine_guard.py check --project PROJECT`. If unambiguous, write the project-local identity once with `python engine_guard.py lock --project PROJECT` (add `--dimension 2d|3d|hybrid` where known). Commit .studio/engine-lock.json with the project, not the kit, after review. A repeat call is read-only and never overwrites a lock. If multiple engines, use the actual game subdirectory; never select one by chance.
- New game: compare platform, scale, 2D/3D, developer skills, hardware, tools, networking, target distribution, budget and rights. `python engine_guard.py profiles` presents 29 engine/framework pathways. Choose using actual requirements; write decision rationale and explicit engine/version/dimension before creating source. Example: `python engine_guard.py lock --project PROJECT --engine unreal --version 5.6 --dimension 3d` only when that exact decision is made. Do not create a new engine on later invocations.
- Conflicts, unknown format, a changed dependency version or wrapper: stop engine modifications, diagnose without deleting anything. Other safe tasks can continue. Do not silently install the newest editor or invent an engine.
- User explicitly asks to migrate: `python engine_guard.py migration-plan --project PROJECT --engine unreal`. This prints a plan only. Preserve the old build/branch/saves, prove a small migration slice, check API/assets/physics/audio/save compatibility, agree on migration acceptance and only then change the new project's lock. Treat switching engine, renderer or major version as deliberate migration, not routine continuation.

## 2. Onboard the selected engine, not all engines
```
python engine_guard.py onboard --project PROJECT
python studio_route.py plan --project PROJECT --genre survival --phase production --task world --limit 2
```
Install the exact engine version and required components through the official vendor route when needed and authorized. Verify OS, free disk, licensing, hardware, existing installed tools and version. On cloud hosts without a GUI/editor/GPU, work on safe source/tests or provide missing prerequisite; don't claim engine runtime verified. Avoid admin installs, unsigned executables, paid services or account changes without user authorization. Engine documentation is official; catalog skills are third-party, not endorsed by engine vendors. If a profile has no existing native skill, use its official docs and generic production/QA skills; do not fake support or use Three.js in a native project.

- UE: retain UProject EngineAssociation, C++/Blueprints, plugin versions, build toolchain. Use Epic's official installed engine/source distribution. Profile has Unreal C++, Blueprints, Niagara, packaging and specialist candidate skills.
- Unity: retain ProjectVersion.txt, render pipeline (URP/HDRP/Built-in), manifest and lock; Unity Hub with appropriate target modules. Profile has C#, Input, animation, build, specialist skills.
- Godot: retain project.godot, engine version and GDScript/.NET, renderer, target exports; determine 2D/3D/hybrid from actual scene. Profile has GDScript, scenes, 3D and export.
- Electron/Tauri: retain package wrapper and renderer separately, e.g. Electron+Three.js or Electron+Phaser. Never treat Electron as a game engine. Plain Canvas or custom engine: identify as custom and retain build architecture.
- Other engines: consult engine_profiles.json and official docs. Explicitly mark profile coverage, reference-only paths and unavailable integrations. Exact detection is intentionally conservative and the list is extensible.

Review each candidate's SKILL.md, manifest, source license and project compatibility. Install only chosen skills using `python install_skills.py --project PROJECT --agent both --skill EXACT --reviewed --dry-run`, then omit dry-run only when installation is authorized and compatible. For Codex use .agents/skills/, Claude Code .claude/skills/; other runtimes may use different documented discovery locations. Read/use skills directly when native installation isn't supported; never claim universal agent integration. Do not execute upstream scripts merely because a skill is present. Actual editor binaries are not packaged.

## 3. Every handoff
Project-local lock plus engine version, wrapper, renderer, dependency hashes, editor/build steps, actual test outcome, and next milestone travel with the game. Every worker reads it. Preserve install state and saves. An AI switching providers does not change the game's engine. For engine changes, the old source and lock remain recoverable; never overwrite a working project with an engine template.

## Primary documentation: core engines
- Unreal: https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine and https://dev.epicgames.com/documentation/en-us/unreal-engine/opening-an-existing-unreal-engine-project
- Unity: https://unity.com/download and https://docs.unity3d.com/Manual/
- Godot: https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
- Three.js: https://threejs.org/manual/pages/installation.html
- Electron: https://www.electronjs.org/docs/latest/tutorial/installation and https://forge.electronjs.org/getting-started/
