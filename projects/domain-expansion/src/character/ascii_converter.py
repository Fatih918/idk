"""Pillow-based image preprocessing and grayscale-to-ASCII conversion."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps


DEFAULT_COLUMNS = 120
# Dark pixels map to dense glyphs; bright pixels map to whitespace.
_DENSITY_RAMP = "  .,:;irsXA253hMHGS#9B&@"
_CELL_ASPECT = 0.52  # terminal glyph width / height


def image_to_ascii(
    image_path: str | Path,
    *,
    columns: int = DEFAULT_COLUMNS,
    cell_aspect: float = _CELL_ASPECT,
) -> tuple[str, ...]:
    """Convert an image into a fixed-width ASCII portrait.

    Median filtering suppresses manga halftone dots before contrast stretching.
    The original aspect ratio is compensated for the tall shape of text cells.
    """
    if columns < 8:
        raise ValueError("columns must be at least 8")
    if not 0 < cell_aspect <= 1:
        raise ValueError("cell_aspect must be in the interval (0, 1]")

    with Image.open(image_path) as source:
        image = ImageOps.grayscale(source)
        image = image.filter(ImageFilter.MedianFilter(size=3))
        image = ImageOps.autocontrast(image, cutoff=1)
        image = ImageEnhance.Contrast(image).enhance(1.35)

        rows = max(1, round(columns * image.height / image.width * cell_aspect))
        image = image.resize((columns, rows), Image.Resampling.LANCZOS)
        pixels = list(image.getdata())

    ramp = _DENSITY_RAMP
    last = len(ramp) - 1
    lines = []
    for y in range(rows):
        start = y * columns
        line = "".join(
            ramp[(255 - pixels[x]) * last // 255]
            for x in range(start, start + columns)
        )
        lines.append(line)
    return tuple(lines)
