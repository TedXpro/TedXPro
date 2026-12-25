"""The marble and gold look shared by the contribution snake and the 3D graph."""

from __future__ import annotations

import base64
from pathlib import Path

SLAB = Path(__file__).resolve().parent.parent / "assets" / "marble.jpg"
GOLD_EDGE = "#c5a059"


def marble_background(width: float, height: float, radius: float = 12) -> str:
    """Return SVG for a white marble slab with a thin gold edge.

    The picture is written into the SVG itself, because GitHub does not load
    files that an SVG links to.
    """
    picture = base64.b64encode(SLAB.read_bytes()).decode("ascii")
    return (
        f'<clipPath id="slab"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath>'
        f'<image width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice" clip-path="url(#slab)" '
        f'href="data:image/jpeg;base64,{picture}"/>'
        f'<rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="{radius}" '
        f'fill="none" stroke="{GOLD_EDGE}" stroke-width="1.5"/>'
    )
