# Biomechanics-driven character locomotion — better movement

Extended [embodied motion route](research/EMBODIED-MOTION.md): distinct body physics, grounded input, authored motion, arm counter-swing, forearm/wrist/fingers, load-aware muscle correctives, joint/ground constraints and jump/platform landing verification. Use the source-linked research and diagnostic tests without claiming anatomical simulation.

Use this route whenever an existing or new game needs walk, jog, sprint, crouch, strafe, climb, stair, turn, start/stop, landing or locomotion transitions. The goal is authored, responsive, believable motion, not a universal realistic animation preset. Keep the current engine, gameplay, rig and art direction. This is a production contract for the agent, not a claim that a game has already been animated.

## 1. Required original brief

1. Research locomotion biomechanics before generating keyframes.
2. Define gait parameters for each movement, including cadence, stride length and torso lean.
3. Set anatomical limits for joint rotation, wrist deviation and elbow flexion.
4. Use IK for foot planting and hip-driven FK for leg recovery.
5. Implement pelvis–torso counter-rotation and head stabilization.
6. Add timing offsets between shoulders, elbows and wrists for natural follow-through.
7. Require automated checks for foot sliding, joint snapping and animation loop continuity.

## 2. Copy-ready agent master prompt

> Act as a senior character animator, biomechanics researcher, technical animator, gameplay engineer and motion QA reviewer. Improve the actual character locomotion of the current game. Begin by inspecting its engine/version, controller and collision, skeleton/rest pose, bone axes, animation clips and state graph, root-motion policy, camera, body proportions, target hardware and existing intended movement feel. Record a reproducible baseline showing the same character, distance, speed, camera and input.
>
> Before authoring any keyframes, study relevant human or creature locomotion references that match the task, speed, terrain, build and load. Record the primary sources, observations and limitations; use original or rights-cleared references. For humanoids, identify ground-contact events, weight transfer, support/swing, center of mass, step width, pelvis and thorax rotations, arm swing and head behavior. A walk is not a slowed run; an injured, armored, crouched, carrying or stylized character needs a different parameter set. Research nonhuman anatomy separately and do not force human limits onto it.
>
> Define a parameter sheet per gait before animation. Specify controller speed range, cadence (steps/min), step and full stride lengths, cycle duration, stance/swing and contact events for each foot, base width, toe clearance, pelvis vertical/lateral displacement, torso lean and counter-rotation, arm swing amplitude, head stabilization, start/stop timing, turn strategy and allowed warp range. Use skeleton-scaled, measured values and document deliberate stylistic departures. Ensure the locomotion displacement matches gameplay speed: for a symmetric biped, speed = cadence × step length / 60; stride length = two step lengths; cycle duration = 120 / cadence. Use root displacement over a full cycle for asymmetric or unusual rigs. Never invent one gait for every speed.
>
> Establish joint limits in the rig's local anatomical frames using reference data and actual proportions: hip flexion/extension, ab/adduction and rotation; knee hinge and limited rotation; ankle/toe motion; spine segments; shoulder/scapular movement; elbow flexion and forearm pronation/supination; wrist flexion/extension and radial/ulnar deviation; neck and head. Set comfortable gait-specific ranges separately from absolute rig safety bounds, avoid hyperextension and unnatural axial twisting, test mirroring and retargeting, use quaternion shortest-path interpolation or a suitable swing/twist representation, and avoid hard Euler-clamping artifacts. Do not blindly copy medical range-of-motion numbers or impose a single numerical limit on all anatomies.
>
> Animate from the hips and weight shifts first. Key the root, pelvis, contact, loading, passing, push-off and lift/recovery phases. During support, pin a foot contact anchor in world space (or platform-local space on moving surfaces), adapt heel/toe pivot and terrain normal where appropriate, and solve bounded leg IK with a stable knee pole and pelvis reach correction. Release the pin gradually at toe-off; during swing, drive recovery through hip-led FK and knee/ankle flexion, with a curved trajectory and clearance. Blend FK/IK by contact phase, avoid impossible reaches, prevent sudden lock/unlock and avoid overcorrecting the base animation. Foot placement is not a substitute for the authored gait. Use the appropriate foot sole markers, not just the ankle bone.
>
> Build coordinated pelvis–torso counter-rotation, lateral weight shifts and controlled head stabilization; avoid gluing the head in space or freezing the spine. Build contralateral arm swing with small variable phase offsets shoulders -> elbows -> wrists/hands so acceleration flows along the chain; use eased follow-through, overlap, inertia and deceleration rather than simultaneous robotic motion. Keep weapons/tools held correctly and separate appropriate upper-body layers; test cloth, hair and equipment against body motion. Deliberate asymmetry and character personality are welcome if they do not break contacts or controls.
>
> Integrate the real controller and animation graph with accelerations, direction and gait blends, phase/contact synchronization, idle variants, pivots, quick reversals, slope/stair adaptation, airborne transitions and landing/pivot recovery. Preserve responsive input; don't delay control just to finish a decorative animation. Match root-motion or in-place animation to authoritative movement; only one system may own translation. Retarget onto each actual rig, verify scaled travel, support markers and bone axes, and handle teleport, resume and camera changes by resetting stale solver state. Profile native animation/IK costs; use measured LOD and reduced update rates for distant NPCs without degrading the player character.
>
> Automate motion QA before accepting a clip or checkpoint: sample actual evaluated skeletal poses, root transform, contact events and gameplay speed at timestamps; verify foot sliding, ground penetration/clearance, joint hard limits, quaternion angular speed/acceleration spikes, loop pose and velocity continuity, trajectory/speed mismatch and impossible IK reach. Test the same checks both near transition boundaries and over two or more cycles in the actual target build. Make intentionally broken test fixtures (sliding foot, flipped knee, loop discontinuity) and confirm the checker rejects them. Do not bypass failures through broad tolerances or rely solely on screenshots. Preserve style-specific, documented exceptions.
>
> Deliver the editable source clips/rig/parameters, engine-native state graph and IK implementation, a machine-readable QA report with actual values and thresholds, matched before/after runtime videos from front, side and gameplay camera, contact/pelvis/trajectory overlays, input and performance regression results, and a playable checkpoint. If the engine, capture or target device is unavailable, mark that evidence pending rather than claiming a visual or runtime pass. Keep the project's existing checkpoint and resource policy.

## 3. Gait parameter contract

Store an explicit record per movement, not just a clip name. Use metres, seconds, radians/degrees and steps/min consistently; label engine-unit conversion. Example records below are illustrative starting hypotheses for a game character, not measurements or universal human norms. Research and tune for the actual rig.

| Movement | Example speed m/s | Cadence steps/min | Step / stride m | Cycle s | Support/air behavior | Torso |
|---|---:|---:|---:|---:|---|---|
| Walk | 1.4 | 112 | 0.75 / 1.50 | 1.071 | Alternate contacts; stance approximately 60% in typical walking | near-upright, subtle lean |
| Jog | 2.8 | 168 | 1.00 / 2.00 | 0.714 | Brief flight between contacts; verify on reference | modest lean |
| Sprint | 5.6 | 210 | 1.60 / 3.20 | 0.571 | Reduced contact duty, flight; verify on reference | deliberate forward lean |
| Crouch | 0.9 | 90 | 0.60 / 1.20 | 1.333 | Lowered pelvis, clearance/contact measured | task-specific lean |

These arithmetic examples are internally speed-consistent. For stairs, climbing, strafing, pivots and irregular gaits, replace periodic values with measured directional displacement and actual contact schedule; don't fabricate an airborne phase. Store gait-specific torso angle range and source, contact/pivot markers, swing clearance, reference skeleton scale, step width, pelvis offsets and per-joint limits as named fields. Set runtime speed ranges from controller design and warp only within a visually tested interval. If a clip cannot cover the interval, make a distinct gait or blend.

### Solver and state order

1. Evaluate state/phase and base FK, extract intended root motion; advance the authoritative controller exactly once.
2. Detect/retain stance anchors using explicit contact curves/events and ground/platform transform, with hysteresis. Keep heel and toe pivots appropriate to rockers; do not pin the entire sole when it is naturally rotating.
3. Solve pelvis/root height within limits; then planted legs with bounded IK, stable pole vectors and reach warnings. Keep swing FK hip-led; blend near plant/release, avoiding pole flips and singularities.
4. Apply coordinated spine, arms and head with separate aim/interaction layers and anatomically bounded corrections. Recompute relevant held object/hand constraints after spine motion.
5. Evaluate final bone transforms; emit contact/stride/QA telemetry after all modifiers, not from the unmodified animation asset. Sample on stable timestamps and reset anchors on discontinuous world movement.

## 4. Mandatory automated motion gate

Build a project-native exporter or headless sampler of final evaluated poses plus a repeatable runtime scenario. Emit timestamps; character scale; root/world transforms; per-foot sole/heel/toe position, intended anchor/contact and ground normal; local joint quaternions and anatomical coordinates; controller velocity, phase and IK reach; platform transform; clip/transition identity. Use actual engine-space to metre conversion. The same exporter may be driven by Blender at authoring time, but only actual game evaluation validates the final result.

| Check | Computation / method | Example provisional acceptance (adult-sized humanoid; calibrate per project) |
|---|---|---|
| Foot sliding | For stable planted interval, transform sole anchor into the support frame. Compare tangential displacement to anchor and accumulated drift; exclude intentional heel/toe roll, explicit slides and release ramps. | Max planted drift ≤ 2 cm; report maximum and p95. |
| Ground contact | Signed distance of relevant contact marker to terrain/support plane, with sole thickness; compare swing clearance and collision. | No sustained penetration > 1 cm; no unintentional hovering. |
| Joint safety | Convert rest-relative local motion to documented anatomical coordinates; inspect flexion, deviation and twist; track out-of-range samples and worst excess. | Zero hard-limit breaches; soft-limit warnings reviewed. |
| Snapping | Normalize quaternions; shortest angle = 2 acos(clamp(abs(dot(q0,q1)),0,1)); divide by elapsed seconds; inspect angular acceleration and unexpected transitions. | No unexpected discontinuities; per-joint measured speed/acceleration thresholds defined before acceptance. |
| Loop continuity | Remove expected root cycle displacement/yaw from final vs first pose, compare local quaternions/root-normalized endpoint positions, derivative estimates across seam and contact/phase state. | ≤ 1 cm pose marker residual and ≤ 2° angular residual for intended seamless loops; velocity tolerances configured per gait. |
| Travel consistency | Compare planar root/controller displacement and direction per complete cycle; for in-place clips validate actual runtime movement against contacts. | Example ≤ 5% speed deviation, with zero-speed absolute tolerance. |
| IK reach | Check chain length/stretch, pole stability, contact solver residual and pelvis compensation bounds. | Zero unexplained unreachable planted goals or knee flips. |

Treat numerical thresholds above as proposed engineering defaults, not medical facts or all-game requirements. Scale by rig size, actual sampling frequency, stylization and movement context; choose and record BEFORE running tests. Never measure foot sliding from local ankle motion alone, and never assume a moving platform is world-static. Quaternions q and -q describe the same rotation. For non-looping transitions, test entry/exit continuity instead of forcing start/end equality. For intentional slides, pivots and displacements use explicit event annotations and separate constraints.

Require:
- Positive fixtures: known planted foot, moving-platform-relative anchor, sign-flipped equivalent quaternion and continuous loop with expected root translation.
- Negative fixtures: visibly sliding support foot, inside-ground foot, joint hard-limit violation, one-frame rotation spike, mismatched loop pose/velocity, unreachable goal and speed/stride mismatch. Confirm each fails the correct check.
- Runtime scenarios: idle/walk/jog/sprint, stop/start, acceleration, diagonal/strafe, turn/reverse, slopes/stairs, landing, collision, mixed frame times, lower frame rate, multiple consecutive loops and character retarget.
- Machine-readable report with sample counts and coverage, actual metrics, criteria, fail/warn/pass and exact time/bone/clip for defects. Missing samples/metrics are pending/fail, never silent pass. Attach matched actual motion video, not just still images. Make fixes, recapture and rerun.

## 5. Engine-native routes and research starting points

Choose installed version and confirmed native APIs; do not migrate. Read only the relevant source before implementation.
- Unreal: Animation Blueprint/state machines, Sync Markers, root-motion policy, IK Rig/Retargeter, Control Rig, Foot Placement and Stride/Orientation Warping when supported; verify actual animation and capsule movement. [Pose Warping](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine), [fix foot sliding](https://dev.epicgames.com/documentation/en-us/unreal-engine/fix-foot-sliding-with-ik-retargeter-in-unreal-engine).
- Godot: AnimationPlayer/AnimationTree, Skeleton3D and compatible SkeletonModifier3D/IK modifiers or a custom constrained solver. Evaluate after modifiers. [SkeletonModifier3D](https://docs.godotengine.org/en/stable/classes/class_skeletonmodifier3d.html).
- Unity: Animator blend tree and root-motion policy; Animation Rigging/Two Bone IK or the project's existing constraints, contact curves and final evaluated pose sampling. Check installed package/version via [Unity package docs](https://docs.unity3d.com/Manual/AnimationSection.html).
- Blender: rig with correctly oriented local bones and IK constraints, FK actions, pose curves and NLA; bake/export and inspect imported evaluated poses in the native game. [Blender manual animation and rigging](https://docs.blender.org/manual/en/latest/animation/index.html).
- Three.js/web: existing skeleton, AnimationMixer and controller; apply compatible constrained IK after mixer evaluation, then update world transforms, sample final poses and profile. Do not add a new renderer merely for movement.
- Biomechanics: [AAPM&R, Biomechanics of Normal Gait](https://now.aapmr.org/biomechanics-normal-gait/) and [Biomechanic of Gait and Treatment of Abnormal Gait Patterns](https://now.aapmr.org/biomechanic-of-gait-and-treatment-of-abnormal-gait-patterns/) for clinical gait-cycle definitions and walking reference ranges. Source appropriate activity-specific primary biomechanics measurements for running, load, uneven ground and joint range as needed. Record source and relevance rather than pretending this page covers all movement.

## 6. Delivery scope

Apply [Motion and presentation](MOTION-AND-PRESENTATION.md), [visual quality gate](VISUAL-QUALITY-GATE.md), [engine continuity](ENGINE-CONTINUITY.md), [checkpoint delivery](CHECKPOINT-DELIVERY.md) and [resource management](RESOURCE-MANAGEMENT.md) only as relevant. Deliver tested actual movement; an implementation cannot pass merely because it uses IK, looks good in a still, or has a parameter sheet. This kit provides workflow and acceptance specifications; it does not ship a universal animation rig, gait data collection or automatically certify a game's motion.
