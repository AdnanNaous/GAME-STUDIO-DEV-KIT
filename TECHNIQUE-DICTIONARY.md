# Technique dictionary — select, combine, build

For "looks cheap", "AAA rendering", "better reflections" or "more depth", use [AAA rendering upgrade](AAA-RENDERING-UPGRADE.md) for a complete implementation/diagnosis and evidence route. The technique dictionary remains a discovery tool, not a preset.
127 distinct technique records, 12 domains. This is **not a set of styles to choose once and stay locked into**, a model-specific instruction list or a claim that every technique was implemented. It is an optional searchable vocabulary of game production building blocks: combine them creatively based on the actual player's desired experience. A massive open world and a small portrait-based visual novel may need completely different subsets. A technique may apply across genres and visual styles; selection should be justified by a concrete benefit, not counts.

Each row has an ID, domain, name, search aliases, use case and an observable verification criterion. Use the dictionary to translate informal descriptions ("looks cheap", "feel like I live there", "more atmospheric", "motion feels wrong") into candidate production work. Translate non-English natural language into meaningful English technical search terms; lookup is lexical, not semantic AI. The AI model is responsible for context and choosing the right techniques; exact keyword ranking is discovery only.

```sh
python techniques/lookup.py domains
python techniques/lookup.py search "high poly LOD distance mesh" --domain mesh --limit 5
python techniques/lookup.py search "wet weather fog atmosphere" --limit 8
python techniques/lookup.py search "responsive contact animation sound" --json
python techniques/lookup.py get anim.cadence
```

## Workflow
1. Understand the actual user intention, existing engine and game. Read START-HERE.md. Describe the game-specific art/experience goal; derive tech terms and query multiple domains. Read only matching rows plus relevant official docs.
2. Compare candidates' tradeoffs, test prerequisites and choose a small set to solve the current problem. Combine techniques from different domains; e.g. photorealistic high-detail bodycam combines mesh/sculpt, material/PBR, camera/bodycam, rendering/exposure, runtime/input, audio/spatial and level/rhythm. A cel-shaded adventure might use detailed character meshes, toon material, a held pose cadence, 2D hybrid VFX, high-refresh input/render, biome masks and adaptive music. This does not require those exact combinations.
3. Run studio_route.py for engine/genre/task, review and actually apply compatible skill(s); keep the application/evidence register referenced from ADAPTIVE-STUDIO-OPERATING-SYSTEM.md. Look beyond the kit for new official tools or resources if needed. Do not install all skills blindly or limit a strong model to these entries. 
4. Implement in actual game code/assets, inspect performance and real gameplay, record results and test outcomes. If no available technique gives desired result, research/create a new solution and add it to project-local notes. Never claim a dictionary term is an implemented feature.
5. Use BRICK-BY-BRICK.md and GAME-SENSE-AND-PLAYABLE-QUALITY.md to combine the right blocks into a full roadmap and actual enjoyable player experience. Do not maximize feature counts; prioritize quality and coherent style.

## Domain entrypoints
- design/level/world: GAME-SENSE-AND-PLAYABLE-QUALITY.md, PLAYER-FEEL-AND-ADVENTURE-SYSTEMS.md, BRICK-BY-BRICK.md, CINEMATIC-WORLD-AND-STYLIZED-ART.md.
- mesh/render/animation/VFX/audio/camera: HIGH-FIDELITY-STUDIO-PIPELINE.md, BLENDER-MESH-QUALITY.md, CINEMATIC-WORLD-AND-STYLIZED-ART.md, VISUAL-QUALITY-GATE.md.
- UI/runtime/build: ENGINE-CONTINUITY.md, ADAPTIVE-STUDIO-OPERATING-SYSTEM.md, appropriate engine docs and existing project tests; the kit's existing role/task/genre routes and skill catalog are separate, practical retrieval sources.

## Official research starting points
Choose current version-specific docs for actual engine: [Blender](https://docs.blender.org/manual/en/latest/), [Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/), [Unity](https://docs.unity3d.com/Manual/), [Godot](https://docs.godotengine.org/en/stable/), [Three.js](https://threejs.org/docs/), [Khronos glTF](https://www.khronos.org/gltf/). See creator research and domain-specific guides for more direct sources. The dictionary provides general design/technical vocabulary, not a version-specific implementation guarantee.

## Verified lookup
Run `cd techniques && python -m unittest -v test_lookup.py`. Nine tests passed: schema and unique IDs, domain, high-poly LOD, bodycam, camera, music, persistence, case-insensitive ranking and no-match/limits. These test search behavior, not game implementations. 
