#!/usr/bin/env python3
"""Validate notebook structure and hygiene for notebooks-gallery."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"


def validate_notebook(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]

    cells = data.get("cells", [])
    if data.get("nbformat") != 4:
        errors.append("nbformat must be 4")
    if not cells:
        errors.append("notebook must contain cells")
        return errors

    markdown_cells = [c for c in cells if c.get("cell_type") == "markdown"]
    code_cells = [c for c in cells if c.get("cell_type") == "code"]
    if not markdown_cells:
        errors.append("must contain at least one markdown cell")
    if not code_cells:
        errors.append("must contain at least one code cell")

    first_source = "".join(markdown_cells[0].get("source", [])) if markdown_cells else ""
    if not first_source.lstrip().startswith("# "):
        errors.append("first markdown cell must start with a top-level title")

    for i, cell in enumerate(code_cells, start=1):
        if cell.get("outputs"):
            errors.append(f"code cell {i} has committed outputs")
        if cell.get("execution_count") is not None:
            errors.append(f"code cell {i} has execution_count set")

    return errors


def main() -> int:
    paths = sorted(NOTEBOOKS.rglob("*.ipynb"))
    if not paths:
        print("No notebooks found.", file=sys.stderr)
        return 1

    failures = 0
    for path in paths:
        errors = validate_notebook(path)
        rel = path.relative_to(ROOT)
        if errors:
            failures += 1
            print(f"FAIL {rel}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"OK   {rel}")

    if failures:
        print(f"\n{failures} notebook(s) failed validation.", file=sys.stderr)
        return 1
    print(f"\nValidated {len(paths)} notebook(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
