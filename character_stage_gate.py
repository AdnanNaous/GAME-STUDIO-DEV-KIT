#!/usr/bin/env python3
"""Validate character-review evidence; never judge art from metadata.

Run --self-test for synthetic contract tests (not a rendering/asset quality test).
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

STAGES = {
    "blockout": (("front", "side", "back", "three_quarter"), ("silhouette", "proportions", "reference_identity")),
    "primary_sculpt": (("front", "side", "face_or_focal_closeup"), ("anatomy", "focal_features", "form")),
    "secondary_detail": (("three_quarter", "back", "face_or_focal_closeup", "detail_closeup"), ("hair_or_surface", "garment_or_shell", "accessories", "detail_retention")),
    "surfacing": (("front", "face_or_focal_closeup", "detail_closeup", "material_id"), ("uv_and_bake", "material_boundaries", "surface_fidelity", "reference_palette")),
    "deformation": (("neutral_pose", "stress_pose", "wireframe"), ("topology", "contact", "deformation", "clipping")),
    "runtime": (("gameplay_camera", "closeup", "motion_or_interaction"), ("import_parity", "lighting", "motion_or_interaction", "lod_and_performance")),
}
REVIEW_MODES = {"independent", "separate_self_pass"}

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def blank_manifest():
    def evidence():
        return {"path": "", "sha256": ""}
    return {
        "asset_id": "", "art_contract": "", "target_engine": "", "target_quality": "",
        "references": [evidence()], "known_issues": [],
        "stages": [
            {"stage": name, "revision": "", "source": evidence(),
             "captures": {view: evidence() for view in views},
             "review": {"mode": "", "reviewer": "", "observations": "",
                        "checks": {key: {"status": "pending", "observation": ""} for key in checks}},
             "status": "pending"} for name, (views, checks) in STAGES.items()
        ],
    }

def validate(root, manifest, through="runtime"):
    root = Path(root).resolve()
    errors, cache = [], {}
    def need(obj, field, label):
        value = obj.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}: missing {field}")
            return ""
        return value.strip()
    def obj(value, label):
        if not isinstance(value, dict):
            errors.append(f"{label}: expected an object")
            return {}
        return value
    def evidence(value, label):
        entry = obj(value, label)
        name = need(entry, "path", label)
        claimed = need(entry, "sha256", label).lower()
        if not name:
            return None
        try:
            rel = Path(name)
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError("must use a project-relative path")
            path = (root / rel).resolve()
            if not path.is_relative_to(root):
                raise ValueError("evidence escapes project")
            if not path.is_file() or not path.stat().st_size:
                raise ValueError("missing or empty evidence file")
            if path not in cache:
                cache[path] = digest(path)
            measured = cache[path]
            if claimed != measured:
                errors.append(f"{label}: SHA-256 mismatch")
            return measured
        except (ValueError, OSError, RuntimeError) as exc:
            errors.append(f"{label}: {exc}")
            return None
    m = obj(manifest, "manifest")
    for key in ("asset_id", "art_contract", "target_engine", "target_quality"):
        need(m, key, "manifest")
    refs = m.get("references")
    if not isinstance(refs, list) or not refs:
        errors.append("manifest: reference evidence required")
        refs = []
    reference_hashes = {evidence(ref, "reference") for ref in refs}
    issues = m.get("known_issues")
    if not isinstance(issues, list) or issues:
        errors.append("manifest: unresolved issues or missing explicit empty known_issues list")
    stages = m.get("stages")
    if not isinstance(stages, list) or len(stages) != len(STAGES):
        errors.append("manifest: exactly six ordered stage records required")
        return errors
    seen_revisions = set()
    all_capture_hashes = set()
    stage_count = list(STAGES).index(through) + 1
    for record, (name, (views, checks)) in list(zip(stages, STAGES.items()))[:stage_count]:
        row = obj(record, name)
        if row.get("stage") != name:
            errors.append(f"{name}: incorrect stage order or name")
        if row.get("status") != "accepted":
            errors.append(f"{name}: stage not accepted")
        revision = need(row, "revision", name)
        if revision in seen_revisions:
            errors.append(f"{name}: revision reused")
        seen_revisions.add(revision)
        evidence(row.get("source"), f"{name}/source")
        captures = obj(row.get("captures"), f"{name}/captures")
        for view in views:
            capture = obj(captures.get(view), f"{name}/{view}")
            capture_hash = evidence(capture, f"{name}/{view}")
            if capture_hash:
                if capture_hash in reference_hashes:
                    errors.append(f"{name}/{view}: reference used as output evidence")
                if capture_hash in all_capture_hashes:
                    errors.append(f"{name}/{view}: identical capture reused; capture the actual stage and view")
                all_capture_hashes.add(capture_hash)
        review = obj(row.get("review"), f"{name}/review")
        if review.get("mode") not in REVIEW_MODES:
            errors.append(f"{name}: actual visual review mode required")
        need(review, "reviewer", f"{name}/review")
        need(review, "observations", f"{name}/review")
        results = obj(review.get("checks"), f"{name}/checks")
        for key in checks:
            result = obj(results.get(key), f"{name}/{key}")
            if result.get("status") != "pass":
                errors.append(f"{name}/{key}: unresolved visual or technical check")
            need(result, "observation", f"{name}/{key}")
    return errors

class ContractTests(unittest.TestCase):
    # These synthetic byte files test the contract, NOT whether images look good.
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.m = blank_manifest()
        self.m.update(asset_id="synthetic", art_contract="reference test only", target_engine="test", target_quality="test")
        def file(name):
            p = self.root / (name + ".fixture")
            p.write_text(name, encoding="utf-8")
            return {"path": p.name, "sha256": digest(p)}
        self.m["references"] = [file("ref")]
        for row in self.m["stages"]:
            name = row["stage"]
            row.update(revision=name, source=file(name + "-source"), status="accepted")
            row["captures"] = {view: file(name + "-" + view) for view in row["captures"]}
            row["review"].update(mode="separate_self_pass", reviewer="fixture-review", observations="synthetic test")
            for check in row["review"]["checks"].values():
                check.update(status="pass", observation="synthetic test")
    def fails(self):
        self.assertTrue(validate(self.root, self.m))
    def test_complete_contract(self):
        self.assertEqual(validate(self.root, self.m), [])
    def test_green_bars_without_face(self):
        self.m["stages"][1]["review"]["checks"]["focal_features"]["status"] = "fail"
        self.fails()
    def test_hair_lump(self):
        self.m["stages"][2]["review"]["checks"]["hair_or_surface"]["status"] = "fail"
        self.fails()
    def test_paint_spill(self):
        self.m["stages"][3]["review"]["checks"]["material_boundaries"]["status"] = "fail"
        self.fails()
    def test_missing_view(self):
        del self.m["stages"][1]["captures"]["face_or_focal_closeup"]
        self.fails()
    def test_stale_hash(self):
        (self.root / self.m["stages"][0]["source"]["path"]).write_text("changed")
        self.fails()
    def test_reference_as_output(self):
        self.m["stages"][0]["captures"]["front"] = self.m["references"][0]
        self.fails()
    def test_reused_capture(self):
        self.m["stages"][1]["captures"]["front"] = copy.deepcopy(self.m["stages"][0]["captures"]["front"])
        self.fails()
    def test_escape_path(self):
        self.m["references"][0]["path"] = "../private"
        self.fails()
    def test_no_runtime(self):
        self.m["stages"].pop()
        self.fails()
    def test_unresolved_issue(self):
        self.m["known_issues"] = ["unresolved clipping"]
        self.fails()
    def test_no_review(self):
        self.m["stages"][4]["review"]["mode"] = ""
        self.fails()
    def test_wrong_stage_order(self):
        self.m["stages"][0], self.m["stages"][1] = self.m["stages"][1], self.m["stages"][0]
        self.fails()
    def test_partial_stage(self):
        self.m["stages"][1]["status"] = "pending"
        self.assertEqual(validate(self.root, self.m, "blockout"), [])
        self.fails()
    def test_blank_template_fails(self):
        self.assertTrue(validate(self.root, blank_manifest()))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--template", action="store_true", help="print a blank, intentionally non-passing JSON template")
    p.add_argument("--project", type=Path)
    p.add_argument("--manifest", type=Path)
    p.add_argument("--through", choices=list(STAGES), default="runtime", help="validate all stages up to this checkpoint")
    args = p.parse_args()
    if args.self_test:
        result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ContractTests))
        return 0 if result.wasSuccessful() else 1
    if args.template:
        print(json.dumps(blank_manifest(), indent=2))
        return 0
    if args.project is None or args.manifest is None:
        p.error("provide --project and --manifest, or --template/--self-test")
    try:
        if not args.project.is_dir():
            raise ValueError("project directory not found")
        m = json.loads(args.manifest.read_text(encoding="utf-8"))
        errors = validate(args.project, m, args.through)
    except (ValueError, OSError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    for error in errors:
        print("BLOCKED:", error, file=sys.stderr)
    if errors:
        return 1
    print(f"Evidence contract complete through {args.through}. Art quality needs actual image-based review; this tool cannot certify it.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
