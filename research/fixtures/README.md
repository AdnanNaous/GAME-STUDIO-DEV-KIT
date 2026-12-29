# Original, lightweight diagnostic fixtures

These are original kit-created educational models/diagrams, not a high-detail production character, engine-specific imported asset, or proven native performance. No third-party model, photo, video, book, or private game file is copied here. See the repository's existing license scope.

- **joint-rings.obj:** ten-segment quad rings around a tapered limb proxy with additional loops around a flexion landmark. Inspect wireframe in Blender, then add a test armature and deliberately bend 0/45/90 degrees; compare smooth weight deformation vs rigid split. No skinning/armature or anatomical claim.
- **hair-cards.obj:** curved layered ribbons with UVs and taper. Use to test card width, overdraw, root anchoring and atlas mapping. No opacity texture or finished hair groom.
- **grass-tufts.obj:** several curved tapered blades with UV root-to-tip coordinate. Assign weight from UV.v, test fixed roots and bounded wind. No texture, collision or shader embedded.
- **platform-course.obj:** separate ground boxes for stair and ledge/gap/capsule clearance tests. All lengths in meters, Z-up. Use native collision and nav; moving platform/animation must be implemented/tested separately, not inferred from this mesh.
- **control_math.h / control_math_test.cpp:** generic C++17 radial dead zone, time-based normalized motion, keyboard/controller arbitration; 40k+ checks including high-refresh invariance. Sample velocities are illustrative.
- **world_streaming.py / test_world_streaming.py:** deterministic synthetic state machine and small logical world scheduler. Demonstrates camera-independence, idempotent chronological events, bounded reservation and activation, cancellation generations, cooling/pinning/proxy coverage. No actual IO, frustum, GPU, engine thread or real NPC path solver.

Run from this directory:
```sh
c++ -std=c++17 -O2 -Wall -Wextra -Werror control_math_test.cpp -o /tmp/studio-control-test
/tmp/studio-control-test
python -m unittest -v test_world_streaming.py
```
 
Import one OBJ at a time as Wavefront OBJ (Z-up meters); confirm units in the target engine. The fixtures are intentionally compact and original. Use source links for high-quality art and approved assets. The native gate remains mandatory.
