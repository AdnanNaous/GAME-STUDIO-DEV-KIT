#!/usr/bin/env python3
"""Read-only space audit of explicitly selected, project-relative paths.

Measures logical bytes, not allocated space, SSD writes, temperature, wear,
or deletion eligibility. Never deletes, modifies, or opens file contents.
"""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import stat
import time

GIB = 1 << 30
REPARSE = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)


def is_link(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & REPARSE)


def check_root(root):
    raw = Path(root).absolute()
    # Refuse a symlink/reparse-point anywhere in the selected root's ancestry.
    for component in reversed([raw, *raw.parents]):
        if is_link(component.lstat()):
            raise ValueError("project root or ancestor is a symlink/reparse point")
    root = raw.resolve(strict=True)
    if not root.is_dir() or root.parent == root:
        raise ValueError("choose a non-root project directory")
    # Home itself is not a game project; a dedicated subdirectory is fine.
    if root == Path.home().resolve():
        raise ValueError("choose a project subdirectory, not a user home")
    return root


def selected_path(root, relative):
    # Reject absolute Windows paths and backslashes on POSIX; callers may use
    # forward slashes on either platform for portable project-relative paths.
    if not isinstance(relative, str) or not relative.strip() or ":" in relative or "\\" in relative:
        raise ValueError("invalid path; use explicit project-relative slash paths")
    if any(c in relative for c in "*?[]"):
        raise ValueError("wildcards are not permitted")
    p = Path(relative)
    if p.is_absolute() or not p.parts or ".." in p.parts:
        raise ValueError("paths must be nonempty and project-relative, without ..")
    q = root
    try:
        for part in p.parts:
            q = q / part
            st = q.lstat()
            if is_link(st) or st.st_dev != root.stat().st_dev:
                raise ValueError("path crosses a symlink, reparse point or filesystem")
    except FileNotFoundError:
        return None
    if not q.resolve(strict=True).is_relative_to(root):
        raise ValueError("path is outside project")
    return q


def audit(root, paths, reserve_gib=20, planned_write_gib=0, max_entries=10000, max_seconds=15):
    if not 0 < max_entries <= 100000 or not 0 < max_seconds <= 120:
        raise ValueError("bounded scan requires 1–100000 entries and >0–120 seconds")
    if any(not math.isfinite(v) or v < 0 for v in (reserve_gib, planned_write_gib)):
        raise ValueError("size budgets must be finite and nonnegative")
    root = check_root(root)
    resolved = [(name, selected_path(root, name)) for name in paths]
    # Avoid overlapping observations (and misleading duplicate totals).
    real = [p for _, p in resolved if p is not None]
    if len(real) != len(set(real)) or any(
        a != b and a.is_relative_to(b) for a in real for b in real
    ):
        raise ValueError("selected paths overlap; choose disjoint paths")
    usage = shutil.disk_usage(root)
    device = root.stat().st_dev
    deadline = time.monotonic() + max_seconds
    entries = 0
    results = []
    for label, path in resolved:
        row = dict(path=label, logical_bytes=0, files=0, skipped_links_or_devices=0,
                   skipped_other=0, errors=0, complete=True, exists=path is not None)
        results.append(row)
        if path is None:
            continue
        stack = [path]
        # Directory iterators stay scoped to one directory at a time and are
        # closed on every exit; never walk the entire home or disk.
        while stack:
            if entries >= max_entries or time.monotonic() >= deadline:
                row["complete"] = False
                break
            current = stack.pop()
            entries += 1
            try:
                data = current.lstat()
                if is_link(data) or data.st_dev != device:
                    row["skipped_links_or_devices"] += 1
                    row["complete"] = False
                elif stat.S_ISREG(data.st_mode):
                    row["files"] += 1
                    row["logical_bytes"] += data.st_size
                elif stat.S_ISDIR(data.st_mode):
                    # Limit queued names too; a directory may have millions.
                    with os.scandir(current) as children:
                        for ent in children:
                            if entries + len(stack) >= max_entries or time.monotonic() >= deadline:
                                row["complete"] = False
                                break
                            stack.append(Path(ent.path))
                else:
                    row["skipped_other"] += 1
                    row["complete"] = False
            except OSError:
                row["errors"] += 1
                row["complete"] = False
    projected = usage.free - int(planned_write_gib * GIB)
    return dict(
        schema=1, read_only=True, scope="explicit paths on project filesystem",
        total_bytes=usage.total, free_bytes=usage.free,
        planned_additional_peak_bytes=int(planned_write_gib * GIB),
        reserve_bytes=int(reserve_gib * GIB), projected_free_bytes=projected,
        projected_space_ok=projected >= int(reserve_gib * GIB), entries_examined=entries,
        scan_complete=all(row["complete"] for row in results), paths=results,
        limitations="Logical bytes only; hardlinks or sparse files can distort apparent size. No deletion safety, reclaimable bytes, writes, temperatures, or wear measured. Time limit is soft if OS filesystem calls block."
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", required=True)
    p.add_argument("--path", action="append", default=[], help="explicit project-relative folder/file; repeat as needed")
    p.add_argument("--reserve-gib", type=float, default=20)
    p.add_argument("--planned-write-gib", type=float, default=0, help="conservative additional peak space estimate, not SSD write count")
    p.add_argument("--max-entries", type=int, default=10000)
    p.add_argument("--max-seconds", type=float, default=15)
    a = p.parse_args()
    try:
        r = audit(a.project, a.path, a.reserve_gib, a.planned_write_gib, a.max_entries, a.max_seconds)
    except (OSError, ValueError, TypeError) as e:
        print(json.dumps(dict(read_only=True, error=str(e), scan_complete=False)))
        return 2
    print(json.dumps(r, indent=2, ensure_ascii=False))
    return 0 if r["projected_space_ok"] and r["scan_complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
