"""Image-derived ASCII portrait and assembly animation for Satoru Gojo."""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps
from panda3d.core import TextNode


ASSET_PATH = Path(__file__).resolve().parents[2] / "Assets" / "Gojo-Attack.jpeg"
ASCII_ROWS = 180
with Image.open(ASSET_PATH) as _reference_image:
    ASCII_COLUMNS = max(
        1,
        round(ASCII_ROWS * (_reference_image.width / _reference_image.height) / 0.6),
    )
ASCII_RAMP = " .,:;irsXA253hMHGS#9B&@"
_GLYPHS = " .,:;+=*#%@"


@dataclass
class _Row:
    node: object
    target: str
    target_x: float
    target_z: float
    start_x: float
    start_z: float
    noise: str


def image_to_ascii(path: Path = ASSET_PATH) -> tuple[str, ...]:
    """Extract dark manga ink and strong subject contours, not the paper texture."""
    with Image.open(path) as source:
        source = ImageOps.exif_transpose(source).convert("RGB")
        sampled = source.resize((ASCII_COLUMNS, ASCII_ROWS), Image.Resampling.LANCZOS)
        gray = ImageOps.grayscale(sampled)
        # Median filtering removes the fine halftone grain that previously filled
        # the entire rectangular image area with ASCII noise.
        denoised = gray.filter(ImageFilter.MedianFilter(size=5))
        edges = denoised.filter(ImageFilter.FIND_EDGES)
        pixels = list(denoised.getdata())
        edge_pixels = list(edges.getdata())

    rows: list[str] = []
    for y in range(ASCII_ROWS):
        chars: list[str] = []
        for x in range(ASCII_COLUMNS):
            index = y * ASCII_COLUMNS + x
            brightness = pixels[index]
            edge = edge_pixels[index]

            # Keep dark ink regardless of fill; keep lighter pixels only when
            # they form a strong contour. Mid-grey page grain is discarded.
            if brightness <= 145:
                strength = (145 - brightness) / 145
            elif brightness <= 225 and edge >= 72:
                strength = min(0.72, (edge - 60) / 150)
            else:
                chars.append(" ")
                continue

            if strength < 0.12:
                chars.append(" ")
                continue

            ramp_index = max(
                1,
                min(
                    len(ASCII_RAMP) - 1,
                    round(strength * (len(ASCII_RAMP) - 1)),
                ),
            )
            chars.append(ASCII_RAMP[ramp_index])
        rows.append("".join(chars).rstrip())
    return tuple(rows)


# The reference is bundled in the repository; runtime does not need an upload.
GOJO_ART = image_to_ascii()


class GojoAssembly:
    """Low-node-count, deterministic ASCII assembly animation."""

    DURATION = 6.4
    VIEWPORT_HEIGHT = 1.88

    def __init__(self, parent) -> None:
        self.parent = parent
        self.rows: list[_Row] = []
        self.elapsed = 0.0
        self.active = False
        self.complete = False
        self._rng = random.Random(42)
        self._line_height = self.VIEWPORT_HEIGHT / len(GOJO_ART)
        self._text_scale = self._line_height * 1.04

    def start(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = True
        self.complete = False
        self._rng.seed(42)

        top_z = self.VIEWPORT_HEIGHT / 2 - self._line_height / 2
        estimated_width = max(map(len, GOJO_ART), default=1) * self._text_scale * 0.6
        left_x = -estimated_width / 2

        for index, line in enumerate(GOJO_ART):
            text = TextNode(f"gojo-ascii-row-{index}")
            noise = self._randomized(line)
            text.setText(noise)
            text.setAlign(TextNode.ALeft)
            text.setTextColor(*self._row_color(index))
            node = self.parent.attachNewNode(text)
            node.setScale(self._text_scale)

            target_z = top_z - index * self._line_height
            start_x = self._rng.uniform(-1.8, 1.8)
            start_z = self._rng.uniform(-1.0, 1.0)
            node.setPos(start_x, 0, start_z)
            self.rows.append(
                _Row(node, line, left_x, target_z, start_x, start_z, noise)
            )

    def update(self, dt: float) -> None:
        if not self.active:
            return

        self.elapsed = min(self.elapsed + max(0.0, dt), self.DURATION)
        t = self.elapsed
        for index, row in enumerate(self.rows):
            gather = self._smoothstep(0.0, 2.15, t)
            x = row.start_x + (row.target_x - row.start_x) * gather
            z = row.start_z + (row.target_z - row.start_z) * gather
            row.node.setPos(x, 0, z)

            reveal_start = 0.7 + (index / max(1, len(self.rows) - 1)) * 3.5
            reveal = self._smoothstep(reveal_start, reveal_start + 0.65, t)
            visible = int(len(row.target) * reveal)
            row.node.node().setText(row.target[:visible] + row.noise[visible:])

            settle = self._smoothstep(4.5, self.DURATION, t)
            row.node.setX(x + (1.0 - settle) * 0.005 * (1 if index % 2 else -1))

        if self.elapsed >= self.DURATION:
            self.active = False
            self.complete = True
            for row in self.rows:
                row.node.setPos(row.target_x, 0, row.target_z)
                row.node.node().setText(row.target)

    def reset(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = False
        self.complete = False

    def cancel(self) -> None:
        self.reset()

    def cleanup(self) -> None:
        for row in self.rows:
            if not row.node.isEmpty():
                row.node.removeNode()
        self.rows.clear()

    def is_complete(self) -> bool:
        return self.complete

    @staticmethod
    def _smoothstep(start: float, end: float, value: float) -> float:
        if end <= start:
            return 1.0 if value >= end else 0.0
        t = max(0.0, min(1.0, (value - start) / (end - start)))
        return t * t * (3.0 - 2.0 * t)

    def _randomized(self, source: str) -> str:
        return "".join(
            char if char == " " or self._rng.random() > 0.48
            else self._rng.choice(_GLYPHS)
            for char in source
        )

    @staticmethod
    def _row_color(index: int) -> tuple[float, float, float, float]:
        # Cyan is reserved for the eye region; remaining lines stay monochrome.
        eye_start = int(ASCII_ROWS * 0.37)
        eye_end = int(ASCII_ROWS * 0.53)
        if eye_start <= index <= eye_end:
            return (0.42, 0.82, 1.0, 1.0)
        return (0.91, 0.94, 0.98, 1.0)
