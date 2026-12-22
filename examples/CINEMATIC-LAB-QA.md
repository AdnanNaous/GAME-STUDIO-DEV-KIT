# Cinematic diorama lab — tested evidence
This is an original **synthetic teaching fixture**, not an attempt to match the reference's finished artwork. No third-party footage, assets or map tiles are included.

Run in a disposable new directory:
```sh
blender -b --python-exit-code 1 --python examples/cinematic-diorama.py -- --output ./cinematic-lab --preview
```

Reopen and run the assertions:

```sh
blender -b ./cinematic-lab/synthetic-diorama.blend --python-exit-code 1 --python examples/test-cinematic-diorama.py
```

The script refuses existing named output paths. It creates a fresh scene, editable .blend and optional PNG. Do not run it inside an unsaved interactive Blender session: it resets the current in-memory scene. The example uses a non-physical ribbon for water and a simple stylized grid; production terrain, geometry, water simulation and shader implementation are separate tasks.

Verified in Blender 4.3.2 on CPU: actual creation of 125 linked building bodies, 125 linked roof objects, 320 regional trees, 4,096 terrain faces, two animated cameras and 120-frame timeline. Reopened the saved .blend and asserted linked mesh identity, tree counts, scene timeline/markers, landmark assembly and camera switching. Rendered and visually inspected frame 55 (640×480, 32 samples; CPU approximately 9s on this environment). First denoising attempt failed because the Blender build lacked OpenImageDenoise; fixture now explicitly disables denoising. This is not a runtime GPU benchmark or a finished cinematic. No full animation render was attempted. Test a new directory, then adapt the code rather than running this on a live game.

![Original lab preview](cinematic-diorama-preview.jpg)
