# Game-ready high-fidelity 3D: preserve the detail
**Route:** asset creation, 3D art, character production, environment production, asset import, visual defects or Blender QA. Use this workflow together with the chosen project's own art direction and engine documentation. It does not change the engine, game design or visual identity.

## 1. Define the intended image before modelling
Record the asset role, reference sheet, scale, silhouette, distinctive details, intended camera distance, animation/interaction requirements, material response, lighting and target quality profile. For a hero character, capture front/side/back/three-quarter and close-ups. For architecture, specify interior versus exterior, trim/material hierarchy and projected distances. For props, define their actual gameplay visibility and interaction. Use original or properly licensed reference and assets; preserve source credits and license.

**High-fidelity is mandatory when requested.** Do not substitute faceless mannequins, generic capsules, disconnected limbs, arbitrary decimation, flat placeholder materials or procedural noise for authored visual detail. Never treat a fixed triangle number, file size or mesh density as proof of quality. The master may legitimately contain millions of faces. The shipped near-camera representation can also be dense if the real scene and hardware support it. A tiny distant object does not need the same representation as a close-up of the same object.

## 2. Model, review, then prepare runtime variants
1. Save the editable Blender master (including modifiers/sculpts, UVs and materials), and keep the authored reference set.
2. Build a recognizable, intentional silhouette and primary/secondary forms. Add focused geometry detail where silhouette, deformation, parallax, specular shape or interaction makes it matter. Use sculpting, curves, hair, trim sheets, layered materials or displacement where appropriate.
3. Review actual shaded images at intended viewing distance and extreme close-up. Inspect flat/material and wireframe views. Fix intersecting clothing and body, z-fighting, unintended seams, holes, duplicated components, overlaid faces, unexpected flipped normals, sliver faces and shading discontinuity. Open shells are valid for hair cards, cloth and leaves: assess intent instead of blindly making everything watertight.
4. Preserve the master. Create named runtime variants only when needed. For animation, prioritize reliable deformation topology, edge loops and appropriate bone weighting. Bake fine surface detail from the master into an appropriate runtime normal/displacement/material representation only when it preserves appearance for the actual camera. Test tangent convention, UV padding, color-space imports, mirrored islands and seam behavior. Don't bake silhouette geometry into flat textures if the silhouette must stay visible.
5. LODs: derive from screen coverage, projected error and actual target budget. Author near/mid/far variants or an engine-native virtual geometry path if appropriate to the engine and asset. Keep high-detail near-camera assets by default on requested high/ultra tiers. Tune transitions so that outlines, hair, fingers, materials and lighting do not pop. A distant architectural landmark may use an independently shaded impostor or proxy; verify parallax, view-angle coverage and transitions. Do not apply a universal LOD ratio to every asset.
6. Reimport exported assets into an isolated scene in the actual chosen engine; test units, axis, transforms, normal/tangent behavior, texture compression, material setup, skeleton, root motion, light reception and collision. Test detail retention under intended lighting, not just a Blender viewport.

## 3. Counts are measurements, not mandates
| Metric | Meaning |
|---|---|
| Authored vertices / polygons | Source topology, useful for editability and deformation review |
| Authored triangulated count | Mesh polygons resolved into triangles; not necessarily shipped geometry |
| Evaluated viewport triangles | Current frame's dependency graph with applicable viewport modifiers; render settings may differ |
| Imported asset triangles per LOD | Actual geometry after engine import, conversion and LOD generation |
| Visible scene triangles | Geometry submitted for a frame under the active camera and rendering system; may include repeated objects |
| GPU frame time | Measured execution cost, including passes, shading, skinning, overdraw and other work |
| CPU frame time | Submission, scripting, simulation, streaming, animation and other execution costs |

Avoid confusing file-level sums with screen-visible work. Instancing, material sections, shadow passes, tessellation, alpha overdraw and virtualized geometry can change the actual cost. Track residency, bandwidth, VRAM, RAM, streaming hitches and shader compile stalls separately from raw triangle counts.

For each quality tier, define target device(s), resolution, FPS target, frame-time objective and acceptable memory/visual tradeoffs. Use actual gameplay scenes rather than an isolated empty test and report median and tail frame time (e.g., P95/P99), CPU/GPU times, memory and any streaming stalls. Compare multiple representative scenes: dense environment, hero close-up, worst-case crowds/particles, transitions and intended camera motion. Learn which bottleneck actually dominates; if material shading is the bottleneck, polygon reduction may not help. Do not lower visual fidelity or resolution silently to make a benchmark pass. Record the settings and hardware tested. Unavailable hardware means **not tested**, never a claim of an FPS achieved.

## 4. Character/art QA
- Test landmarks, proportions, material identity, facial expressions and eyes at multiple angles; intentionally stylized anatomy is valid when consistent with the art direction.
- Test bind pose, idle, walk, turn, crouch, jump, reach, bend, high articulation and task-specific animations; inspect skin weights, joint collapse, floating props, hand contact, foot contact, penetrations, hair and cloth. Curves, skinning and cloth simulation must be tested under actual animation speeds.
- Materials: distinguish cloth, skin, hair, wood, metal and stone with coherent roughness, normal response and scale. Avoid a plastic-look material shared across everything. Test in daylight/darkness or equivalent project lighting scenarios.
- For environments and props: inspect dimensions, repeated patterns, texture scale, seam continuity, interior/exterior transitions and contact shadows. Collision is a separate guide geometry representation; don't assume display geometry provides usable physics.
- Review contact sheets with timestamp, source revision, camera, lighting and quality tier. Compare against a visual target, and keep failing rows open with before/after evidence.

## 5. Read-only audit tool included
Use Blender 4.3.2 or a compatible release. The Python script audits saved scenes at their current frame, without saving or overwriting the .blend:
```sh
blender --background --disable-autoexec hero.blend --python-exit-code 1 --python blender_mesh_audit.py -- --output hero-audit.json
```
Optional: `--collection Characters`, repeated `--object Name`, or an explicit `--scene-triangle-reference 800000` for a user-defined comparison, never a pass/fail cap. Reports use the current view layer and dependency graph. Only run on trusted files; automatic embedded script execution is disabled in the example. The script's output is new JSON, and it refuses to overwrite existing paths. It does not modify on-disk source, render, inspect UV overlap or calculate engine performance.

Run integration test from this directory:
```sh
python test_blender_mesh_audit.py
```
Override executable with `BLENDER=/path/to/blender`. The test creates a harmless generic linked cube and a plane plus a subdivision modifier in a temporary file; measures source versus evaluated counts, verifies filtering and read-only source behavior. It does not establish render quality, LOD transitions or animation fitness.

## 6. Asset handoff and ship gate
Keep a small machine-readable manifest alongside the art (names below are suggested, not an engine prescription):

```json
{
  "asset_id": "environment.study_bookshelf",
  "art_revision": "r003",
  "source": {"path": "art/masters/study-bookshelf.blend", "sha256": "record-real-hash", "license": "record-verified-license"},
  "references": ["art/references/study-bookshelf.md"],
  "runtime": [{"quality": "ultra", "path": "assets/meshes/study-bookshelf.glb", "triangles": null}],
  "materials": [],
  "qa": {"audit": null, "turntable": null, "engine_import": "pending", "performance": "not tested"},
  "known_issues": []
}
```

Record actual export settings/engine version/import logs, evaluated metrics, LOD decisions, hashes, licenses, changed files, rig/animation checks, rendering captures, performance evidence, regression criteria and handoff. Keep source masters and original quality assets under version control or documented reproducible asset storage; don't commit huge generated caches blindly. No dummy textures or arbitrary polygon reduction for the purpose of claiming completion. Ship only the asset/scene that meets the visual and technical acceptance criteria, honestly label missing tests, and preserve a reversible revision.

### Primary technical references
- [Blender Mesh API](https://docs.blender.org/api/current/bpy.types.Mesh.html): polygon and loop triangle data.
- [Blender Object API](https://docs.blender.org/api/current/bpy.types.Object.html): evaluated meshes and temporary mesh cleanup.
- [Blender Dependency Graph API](https://docs.blender.org/api/current/bpy.types.Depsgraph.html): evaluated scene state and instancing.
- [Blender baking manual](https://docs.blender.org/manual/en/latest/render/cycles/baking.html): material maps and high-to-low bake workflow.
- [Blender glTF export manual](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html): supported export options and material caveats.
- [Khronos glTF standard](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html): portable asset representation, coordinate and material conventions.

## User-selectable high-detail prompt language

When the user requests higher fidelity, explicitly preserve their requested intent. These are valid brief phrases (not universal fixed face or triangle targets):

1. **Direct:** "Higher poly count and finer mesh detail"
2. **High-poly focus:** "High-poly geometry with dense surface detail"
3. **Asset quality target:** "Higher fidelity 3D models / higher triangle density"

Implement the requested level of detail in the actual near-camera model and master. Use the user's hardware/visual goals and measured scene performance to determine whether runtime LODs or selective bakes are needed. Do not deliberately degrade source detail to satisfy a software-rendered preview. Higher polygon density alone is not proof of improved fidelity; compare the intended image and actual runtime.
