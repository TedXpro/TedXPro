"""Lay the 3D contribution graph on the marble slab.

The graph's colours come from scripts/marble-graph.json. The tool that draws it
can only fill the background with one colour, so this swaps in the marble.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from marble import marble_background

BACKGROUND = re.compile(r'<rect x="0" y="0" width="(\d+)" height="(\d+)" fill="[^"]+"></rect>')


def add_marble(svg: str) -> str:
    """Replace the plain background of the graph with marble."""
    result, count = BACKGROUND.subn(lambda m: marble_background(int(m[1]), int(m[2]), 18), svg, count=1)
    if count != 1:
        raise SystemExit("The graph has no plain background to replace. Did the tool change its format?")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    path = parser.parse_args().graph
    path.write_text(add_marble(path.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Laid {path} on marble ({path.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
