#!/usr/bin/env python3
"""Write the entry image to the output directory.

The picture: a small round kitchen robot, dusted head to toe in flour
with flour handprints on its belly, proudly holding up a sourdough
loaf that leans at an impossible angle, one thumb raised in triumph.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def output_dir() -> Path:
    """Arg wins, then $OUTPUT_DIR, then the harness default /output."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
