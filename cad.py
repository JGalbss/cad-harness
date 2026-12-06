"""Build parts headlessly: check each one, print measurements as JSON, export STEP and STL to out/.

uv run cad.py                    # every part in parts/
uv run cad.py example_bracket    # one part

Exits 1 if any part is not a valid solid with positive volume. Invalid parts are not exported.
"""

import argparse
import importlib
import json
import pkgutil
import sys
from pathlib import Path

from build123d import CenterOf, Part, export_step, export_stl

import parts

OUT = Path("out")


def part_names() -> list[str]:
    return sorted(module.name for module in pkgutil.iter_modules(parts.__path__))


def load_part(name: str) -> Part:
    return importlib.import_module(f"parts.{name}").build()


def is_sound(part: Part) -> bool:
    return part.is_valid and part.volume > 0


def measure(part: Part) -> dict:
    return {
        "sound": is_sound(part),
        "volume_mm3": round(part.volume, 3),
        "area_mm2": round(part.area, 3),
        "size_mm": [round(v, 3) for v in part.bounding_box().size],
        "center_of_mass_mm": [round(v, 3) for v in part.center(CenterOf.MASS)],
    }


def export(name: str, part: Part) -> None:
    OUT.mkdir(exist_ok=True)
    export_step(part, OUT / f"{name}.step")
    export_stl(part, OUT / f"{name}.stl")


def build(name: str) -> dict:
    part = load_part(name)
    report = measure(part)
    if report["sound"]:
        export(name, part)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="parts to build (default: all)")
    names = parser.parse_args().names or part_names()

    reports = {name: build(name) for name in names}
    print(json.dumps(reports, indent=2))
    return 0 if all(report["sound"] for report in reports.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
