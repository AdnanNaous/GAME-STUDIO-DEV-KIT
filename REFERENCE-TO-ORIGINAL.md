# Reference-to-original loop — art direction and visual judgment for any model

The project is the product, the references are teachers. Do not ship, trace, collage, texture-project, reconstruct or extract another game's images, UI, maps, characters, proprietary assets, distinctive animations, music, logos or story. Create original assets, layout, typography, motion and scenes using the project's approved identity and rights-cleared sources. Reference material stays separate from the game and from owner-facing deliverables. A public thumbnail, screenshot or trailer is not an asset-use license.

## Fast route (coordinator and small workers)

For creator-specific learning, `python reference_lookup.py creator "modular materials" --limit 3` searches [Next Level Game Art's indexed public history](NEXT-LEVEL-GAME-ART.md), with source-form labels and original experiments for reviewed descriptions. [East Asian technology](EAST-ASIAN-TECH-REFERENCES.md) adds current Japanese, Chinese and Korean studio sessions, papers and optional book pointers. Choose the free actual public source first. Never treat title/abstract/description as a watched transcript; references teach principles, not assets.

1. Read the project direction, current task and checkpoint; choose one player-facing problem. Match reference camera, art style, platform, screen role and player action. Don't compare a stylized low-poly scene against a photoreal close-up or a photo-mode promo against a gameplay HUD. Use a reference that serves the *same job* plus a contrasting example.
2. Run the offline lookup (the small script reads metadata shards; the model does not):
   - `python reference_lookup.py find "survival atmosphere Valheim" --category survival-crafting --limit 3`
   - `python reference_lookup.py find "dark fantasy isometric inventory" --category arpg-loot --limit 3`
   - `python reference_lookup.py shots 892970 --offset 0 --limit 3`
   - `python reference_lookup.py surface loading` for actual categorized game UI collections.
   The [learning sources](REFERENCE-LEARNING-SOURCES.md) carry specific UI/menu/loading links, developer talks, design breakdowns and review routes. The catalog links publisher stills, which **are not individually classified, necessarily gameplay, or proof of motion/performance**. Only selected images opened and seen become reviewed references. No mass downloading or whole transcript loading. If an image disappears, use its source page or another verified reference.
3. Pick 2–3 comparable games and a small number of useful frames or one short clip from authorized public source pages. For a specialist, expand as needed, not as a universal cap. Save links and original observations (source, title, exact frame/screen/context, version if known, date, view/clip type and limitations). Do not download full video/audio, bypass access controls, or copy protected transcripts. Read available official talk abstracts, relevant public slides/written notes and selected authorized captions where permitted; summarize in original words, link the exact source, distinguish abstract vs actually inspected passage vs watched clip. If review sites or player reviews identify friction, check recency/version/sample, separate subjective opinions from technical causes, and reproduce the concern in your own game. The more famous source is not automatically the right one.
4. Turn each observation into **one portable principle + one original experiment + one acceptance check**. For example, observe a warm refuge against blue fog and design your own shelter scene around a different geography, color script and focal prop. Never copy its architecture. See [reviewed sample comparisons](REFERENCE-SAMPLE-REVIEW.md).
5. Produce the real artifact in the actual engine/art tool; capture actual baseline/new results under matched camera, lighting, quality preset, render scale and input conditions. Keep unrelated variables stable; if one is the task, record it. Inspect at normal player resolution; use native-detail crops for seams, anatomy, typography and material defects. Compare purpose and quality—not pixel similarity to a protected screenshot. Use your own accepted baseline as the primary A/B comparison. For unfamiliar motion use native playback or short source clips (a still cannot show pacing). Observe intended timing, contact, transition, first/last loop frame, input responsiveness and actual frame times. [Visual gate](VISUAL-QUALITY-GATE.md), [Motion and presentation](MOTION-AND-PRESENTATION.md).
6. Review after each *meaningful* change; analyze privately, fix cause, recapture and inspect. If the same problem persists, switch technique or escalate to a vision-capable coordinator; do not call conceptual screenshots "done". If vision/editor/hardware is unavailable, record pending verification. Keep only useful original project evidence; reference links/notes suffice after analysis. [Resource management](RESOURCE-MANAGEMENT.md).

## Visual critique rubric (use applicable rows only; no arbitrary numerical beauty score)

| Check | Observable evidence | Typical fix if it fails |
|---|---|---|
| Intent and originality | Matches the player's desired mood, function, identity and camera; distinct silhouettes, interface, motifs and authored details; no borrowed proprietary art | Return to project-specific brief, design original shapes, palette, type and story |
| Composition and focus | Player, goal, hazards and interactive affordances readable at intended camera; clear focal hierarchy and near/mid/far separation | Adjust layout, value groups, light/fog hierarchy, camera framing; don't just add postprocessing |
| Materials and geometry | Intended silhouette, surface/material response consistent; close-up seams/face/hands/clothes/ground connections hold; no broken shapes | Repair topology, silhouette, normal/roughness/UV/material maps and rig; preserve high-detail master |
| UI / loading / menus | Clear action, typography, contrast, input focus, spacing, state feedback, accessibility and game-specific visual identity; real progress data | Build own system of components/state, improve text hierarchy, focus/escape, reduce clutter |
| Motion and game feel | Actual clip shows smooth transitions, stable loop seam, natural motion/contact and responsive input; no unintended clip, teleport, shimmer or hitch | Correct animation curves/blends/rig/IK/state, shader/streaming/cache or frame pacing; test again |
| Gameplay readability | Predictable visual cues for actions and state, coherent camera and feedback; meaningful areas, not simply decorative renders | Playtest intended route and loop; simplify visual noise and fix ambiguous cues or behavior |
| Target performance | Exact hardware/preset, measured frame times including spikes, memory/streaming and actual target runtime | Profile bottleneck and optimize selectively while preserving desired quality |
| Evidence integrity | Real project version and artifact ID, comparable actual captures, observed result and unresolved limits; no synthetic concept shown as gameplay | Capture correct build, inspect pixels/clip; report unverified if necessary |

For each applicable row mark PASS (specific evidence), FIX (specific defect and next action), or PENDING (reason/required verification). A single attractive view cannot substitute for missing visible details or motion. Don't average away a blocking defect. A score or all green boxes is not permission to advance. Never claim a pixel inspection based on filename, counts, logs, hashes, topology metrics or a model without image access.

## Small worker result (one record; no raw image spam)
```text
Task/CP + kit revision:
Reference 1–3 (actual source URLs, seen? kind/version, observed principle):
Original experiment / affected files:
Actual baseline + result paths (capture context):
Critique: [property, specific defect, planned repair, pass condition]
Retest: [actual view/clip/test or pending]; remaining risk:
Resource footprint / retained artifacts:
```
Only the coordinator integrates workers' evidence. The strongest available suitable coordinator owns intent, artistic judgment, cross-system decisions, actual verification, budget, checkpoint/approval and owner communication. Use smaller workers for well-bounded searches, tests and asset-specific tasks; do not make them read the whole catalog or flood the owner. Reuse the pinned kit and context across tasks. In owner-reviewed mode stop at the agreed checkpoint. In explicitly authorized continuous mode continue the bounded scope, with periodic compact updates. The final gallery contains only the accepted **actual project** captures and clips (no reference, concept, rough, side-by-side comparison or failed-experiment imagery unless the owner specifically asks). The model's comparisons and reference notes stay internal/project-local.
