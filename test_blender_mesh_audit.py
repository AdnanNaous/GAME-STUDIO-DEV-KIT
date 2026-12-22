"""Integration smoke test with harmless synthetic objects. python test_blender_mesh_audit.py"""
import json
import os
from pathlib import Path
import subprocess
import tempfile

BLENDER = os.environ.get("BLENDER", "blender")
SCRIPT = Path(__file__).with_name("blender_mesh_audit.py")


def run(*args):
    return subprocess.run([BLENDER, "--background", *map(str, args)], check=True, capture_output=True, text=True)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene = root / "fixture.blend"
        report = root / "audit.json"
        fixture = root / "create.py"
        fixture.write_text(
            "import bpy\n"
            "bpy.ops.object.select_all(action='SELECT')\n"
            "bpy.ops.object.delete(use_global=False)\n"
            "bpy.ops.mesh.primitive_cube_add()\n"
            "obj=bpy.context.object; obj.name='TablePrototype'\n"
            "obj.modifiers.new('Rounded preview','SUBSURF').levels=1\n"
            "copy=bpy.data.objects.new('LinkedTable', obj.data)\n"
            "bpy.context.collection.objects.link(copy)\n"
            "bpy.ops.mesh.primitive_plane_add()\n"
            "bpy.context.object.name='FabricSwatch'\n"
            f"bpy.ops.wm.save_as_mainfile(filepath={str(scene)!r})\n"
        )
        run("--python-exit-code", 1, "--python", fixture)
        before = scene.read_bytes()
        run(scene, "--python-exit-code", 1, "--python", SCRIPT, "--", "--output", report)
        assert scene.read_bytes() == before
        data = json.loads(report.read_text())
        assert data["source_unchanged_on_disk"]
        assert data["counts"]["inspected_mesh_objects"] == 3
        assert data["counts"]["raw_triangles_unique_source_meshes"] == 14
        assert data["counts"]["raw_triangles_per_object_sum"] == 26
        record = {row["object"]: row for row in data["objects"]}
        assert record["TablePrototype"]["raw"]["triangles"] == 12
        assert record["TablePrototype"]["evaluated_viewport"]["triangles"] > 12
        assert record["FabricSwatch"]["raw"]["boundary_edges"] == 4
        assert record["TablePrototype"]["raw"]["boundary_edges"] == 0
        assert not data["errors"]
        second = root / "filtered.json"
        run(scene, "--python-exit-code", 1, "--python", SCRIPT, "--", "--output", second,
            "--object", "FabricSwatch", "--scene-triangle-reference", 4)
        selected = json.loads(second.read_text())
        assert selected["counts"]["inspected_mesh_objects"] == 1
        assert selected["counts"]["reference_ratio"] == 0.5
        check = subprocess.run([BLENDER, "--background", str(scene), "--python-exit-code", "1",
                                "--python", str(SCRIPT), "--", "--output", str(scene)],
                               capture_output=True, text=True)
        assert check.returncode != 0
        assert scene.read_bytes() == before
        print("PASS: evaluated counts, linked data, boundaries, filter, optional reference, no overwrite, unchanged .blend")


if __name__ == "__main__":
    main()
