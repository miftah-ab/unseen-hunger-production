#!/usr/bin/env python3
"""Validate the lightweight folder and artifact conventions of a video project.

Uses only the Python standard library. It never creates, moves, or deletes files.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RECOMMENDED_DIRS = (
    "brief", "preproduction", "assets", "blender", "renders",
    "edit", "output", "reports",
)
RECOMMENDED_ARTIFACTS = (
    "brief/story-brief.md",
    "brief/beat-sheet.md",
    "brief/production-plan.md",
    "preproduction/shot-list.csv",
    "assets/asset-manifest.csv",
    "reports/render-report.md",
    "reports/qc-report.md",
)


def validate_project(root: Path, strict: bool = False) -> dict:
    root = root.expanduser()
    errors: list[str] = []
    warnings: list[str] = []
    if not root.exists():
        return {"ok": False, "root": str(root), "errors": [f"Project folder does not exist: {root}"], "warnings": []}
    if not root.is_dir():
        return {"ok": False, "root": str(root), "errors": [f"Project path is not a directory: {root}"], "warnings": []}

    present_dirs = []
    for name in RECOMMENDED_DIRS:
        path = root / name
        if path.exists() and not path.is_dir():
            errors.append(f"Expected a directory but found another file type: {name}")
        elif path.is_dir():
            present_dirs.append(name)
        else:
            warnings.append(f"Recommended directory is missing (create it only when needed): {name}")

    present_artifacts = []
    for name in RECOMMENDED_ARTIFACTS:
        path = root / name
        if path.exists() and path.is_file():
            present_artifacts.append(name)
        elif path.exists():
            errors.append(f"Expected a file but found a directory: {name}")
        else:
            warnings.append(f"Recommended artifact is missing: {name}")

    output = root / "output"
    if output.is_dir():
        for item in output.iterdir():
            if item.is_file() and item.suffix.lower() == ".mp4" and item.stat().st_size == 0:
                errors.append(f"Empty MP4 found: output/{item.name}")

    if strict and warnings:
        errors.extend(f"Strict mode: {warning}" for warning in warnings)

    return {
        "ok": not errors,
        "root": str(root.resolve()),
        "present_directories": present_dirs,
        "present_artifacts": present_artifacts,
        "errors": errors,
        "warnings": warnings,
        "note": "This is a convention check, not proof that a Blender scene or video is valid.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Path to one video's project folder")
    parser.add_argument("--strict", action="store_true", help="Treat all recommended missing items as errors")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()
    result = validate_project(args.project, args.strict)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Project: {result['root']}")
        for item in result.get("present_directories", []):
            print(f"  DIR  {item}")
        for item in result.get("present_artifacts", []):
            print(f"  FILE {item}")
        for warning in result["warnings"]:
            print(f"WARNING: {warning}")
        for error in result["errors"]:
            print(f"ERROR: {error}")
        print("RESULT: " + ("PASS" if result["ok"] else "FAIL"))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
