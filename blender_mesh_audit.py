"""Read-only Blender scene mesh inspection. Run with Blender, not system Python."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from collections import Counter

import bpy


def digest(path):
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def counts(mesh):
    mesh.calc_loop_triangles()
    edges = Counter()
    degenerate = 0
    for poly in mesh.polygons:
        degenerate += poly.area <= 1e-12
        edges.update(poly.edge_keys)
    loose = sum(edges[tuple(sorted(e.vertices))] == 0 for e in mesh.edges)
    return {
        "vertices": len(mesh.vertices),
        "edges": len(mesh.edges),
        "polygons": len(mesh.polygons),
        "triangles": len(mesh.loop_triangles),
        "ngons": sum(len(p.vertices) > 4 for p in mesh.polygons),
        "degenerate_polygons_local_area_threshold_1e-12": degenerate,
        "boundary_edges": sum(n == 1 for n in edges.values()),
        "edges_shared_by_more_than_two_faces": sum(n > 2 for n in edges.values()),
        "loose_edges": loose,
        "uv_layers": [uv.name for uv in mesh.uv_layers],
        "material_slots": len(mesh.materials),
        "custom_normals": bool(mesh.has_custom_normals),
    }


def snapshot(obj, depsgraph):
    raw = counts(obj.data)
    evaluated_obj = obj.evaluated_get(depsgraph)
    evaluated_mesh = evaluated_obj.to_mesh(preserve_all_data_layers=True, depsgraph=depsgraph)
    try:
        evaluated = counts(evaluated_mesh)
    finally:
        evaluated_obj.to_mesh_clear()
    return {
        "object": obj.name,
        "source_mesh": obj.data.name,
        "source_library": obj.data.library.filepath if obj.data.library else None,
        "source_mesh_users": obj.data.users,
        "raw": raw,
        "evaluated_viewport": evaluated,
        "world_dimensions": [float(v) for v in evaluated_obj.dimensions],
        "local_scale": [float(v) for v in obj.scale],
        "world_transform_determinant": obj.matrix_world.to_3x3().determinant(),
        "hidden_render": obj.hide_render,
        "visible_in_active_view_layer": obj.visible_get(),
        "modifiers": [{"name": m.name, "type": m.type, "viewport": m.show_viewport,
                       "render": m.show_render} for m in obj.modifiers],
        "armature_modifiers": [m.name for m in obj.modifiers if m.type == "ARMATURE"],
        "vertex_groups": len(obj.vertex_groups),
        "shape_keys": list(obj.data.shape_keys.key_blocks.keys()) if obj.data.shape_keys else [],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="New JSON report file")
    parser.add_argument("--collection", help="Limit to mesh objects in a named collection and its descendants")
    parser.add_argument("--object", action="append", help="Include named objects only; repeat as needed")
    parser.add_argument("--scene-triangle-reference", type=int,
                        help="Optional user-selected comparison reference (not a pass/fail limit)")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not bpy.data.filepath:
        parser.error("Open a saved .blend explicitly on Blender's command line")
    source = Path(bpy.data.filepath).resolve()
    output = args.output.resolve()
    if output == source or output.suffix.lower() != ".json" or output.exists():
        parser.error("Output must be a new .json file, never the source or an existing file")
    if args.scene_triangle_reference is not None and args.scene_triangle_reference <= 0:
        parser.error("scene triangle reference must be positive")
    source_hash = digest(source)
    if args.collection:
        col = bpy.data.collections.get(args.collection)
        if not col:
            parser.error("Collection not found")
        candidates = col.all_objects
    else:
        candidates = bpy.context.scene.objects
    requested = set(args.object or [])
    if requested - {obj.name for obj in candidates if obj.type == "MESH"}:
        parser.error("Requested mesh objects not in scope")
    view_layer_names = set(bpy.context.view_layer.objects.keys())
    objects = sorted((o for o in candidates if o.type == "MESH" and
                      (not requested or o.name in requested)), key=lambda o: o.name)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    records, skipped, errors = [], [], []
    for obj in objects:
        if obj.name not in view_layer_names:
            skipped.append({"object": obj.name, "reason": "excluded from active view layer"})
            continue
        try:
            records.append(snapshot(obj, dg))
        except Exception as exc:
            errors.append({"object": obj.name, "error": str(exc)})
    raw_unique = {}
    for record in records:
        raw_unique[(record["source_library"], record["source_mesh"])] = record["raw"]["triangles"]
    eval_total = sum(r["evaluated_viewport"]["triangles"] for r in records)
    report = {
        "schema": "game-studio.mesh-audit.v1",
        "blender_version": bpy.app.version_string,
        "source_filename": source.name,
        "source_sha256": source_hash,
        "scene": bpy.context.scene.name,
        "view_layer": bpy.context.view_layer.name,
        "frame": bpy.context.scene.frame_current,
        "scope": {"collection": args.collection, "objects": sorted(requested)},
        "counts": {
            "inspected_mesh_objects": len(records),
            "raw_triangles_unique_source_meshes": sum(raw_unique.values()),
            "raw_triangles_per_object_sum": sum(r["raw"]["triangles"] for r in records),
            "evaluated_viewport_triangles_per_object_sum": eval_total,
            "user_reference_triangles": args.scene_triangle_reference,
            "reference_ratio": eval_total / args.scene_triangle_reference if args.scene_triangle_reference else None,
        },
        "objects": records,
        "skipped": skipped,
        "errors": errors,
        "limitations": [
            "Object-sum counts are not camera-visible triangles or measured GPU work.",
            "Evaluated counts use the active viewport dependency graph and saved frame, not render subdivisions.",
            "Instances generated separately by geometry nodes or collection instancing may not be represented in mesh object sums.",
            "Does not certify UV overlap, topology aesthetics, material licensing, deformation, animation, collision, visual quality or engine runtime.",
            "Boundary, loose and complex edge counts are diagnostic only; open meshes and hair cards may be intentional.",
        ],
        "source_unchanged_on_disk": digest(source) == source_hash,
    }
    if not report["source_unchanged_on_disk"]:
        raise RuntimeError("Source changed on disk during audit; no report emitted")
    with output.open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2, allow_nan=False)
        out.write("\n")
    print(f"Mesh audit: {len(records)} inspected, {len(errors)} errors, {len(skipped)} skipped. Report: {output}")
    if errors:
        raise RuntimeError("Partial audit; inspect report errors")


if __name__ == "__main__":
    main()
